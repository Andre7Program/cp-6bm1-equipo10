#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <cuda_runtime.h>
#include "common_rng.h"

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

#define CUDA_CHECK(call) do { \
    cudaError_t err = (call); \
    if (err != cudaSuccess) { \
        fprintf(stderr, "CUDA Error %s:%d: %s\n", __FILE__, __LINE__, cudaGetErrorString(err)); \
        exit(EXIT_FAILURE); \
    } \
} while (0)

__global__ void monte_carlo_pi_kernel(uint64_t N, uint64_t seed, unsigned long long *d_hits) {
    extern __shared__ uint64_t sdata[];
    uint64_t tid = threadIdx.x;
    uint64_t idx = (uint64_t)blockIdx.x * blockDim.x + threadIdx.x;
    uint64_t stride = (uint64_t)gridDim.x * blockDim.x;

    uint64_t local_hits = 0;
    for (uint64_t i = idx; i < N; i += stride) {
        uint64_t h1 = splitmix64(seed ^ (i * 2ULL));
        uint64_t h2 = splitmix64(seed ^ (i * 2ULL + 1ULL));
        double x = u64_to_double(h1);
        double y = u64_to_double(h2);
        if (x * x + y * y <= 1.0) {
            local_hits++;
        }
    }

    sdata[tid] = local_hits;
    __syncthreads();

    for (unsigned int s = blockDim.x / 2; s > 0; s >>= 1) {
        if (tid < s) {
            sdata[tid] += sdata[tid + s];
        }
        __syncthreads();
    }

    if (tid == 0) {
        atomicAdd(d_hits, (unsigned long long)sdata[0]);
    }
}

int main(int argc, char **argv) {
    uint64_t N      = (argc > 1) ? strtoull(argv[1], NULL, 10) : 100000000ULL;
    int block_size  = (argc > 2) ? atoi(argv[2]) : 256;
    int grid_blocks = (argc > 3) ? atoi(argv[3]) : 1024;
    int reps        = (argc > 4) ? atoi(argv[4]) : 5;
    uint64_t seed   = 42ULL;

    unsigned long long *d_hits = NULL;
    CUDA_CHECK(cudaMalloc(&d_hits, sizeof(unsigned long long)));

    cudaEvent_t ev_start, ev_k_start, ev_k_end, ev_end;
    CUDA_CHECK(cudaEventCreate(&ev_start));
    CUDA_CHECK(cudaEventCreate(&ev_k_start));
    CUDA_CHECK(cudaEventCreate(&ev_k_end));
    CUDA_CHECK(cudaEventCreate(&ev_end));

    size_t smem_bytes = (size_t)block_size * sizeof(uint64_t);

    CUDA_CHECK(cudaMemset(d_hits, 0, sizeof(unsigned long long)));
    monte_carlo_pi_kernel<<<grid_blocks, block_size, smem_bytes>>>(N / 10 > 0 ? N / 10 : 1000, seed, d_hits);
    CUDA_CHECK(cudaDeviceSynchronize());

    for (int r = 1; r <= reps; r++) {
        unsigned long long h_hits = 0;

        CUDA_CHECK(cudaEventRecord(ev_start));
        CUDA_CHECK(cudaMemset(d_hits, 0, sizeof(unsigned long long)));

        CUDA_CHECK(cudaEventRecord(ev_k_start));
        monte_carlo_pi_kernel<<<grid_blocks, block_size, smem_bytes>>>(N, seed, d_hits);
        CUDA_CHECK(cudaGetLastError());
        CUDA_CHECK(cudaEventRecord(ev_k_end));

        CUDA_CHECK(cudaMemcpy(&h_hits, d_hits, sizeof(unsigned long long), cudaMemcpyDeviceToHost));
        CUDA_CHECK(cudaEventRecord(ev_end));
        CUDA_CHECK(cudaEventSynchronize(ev_end));

        float ms_total = 0.0f, ms_kernel = 0.0f;
        CUDA_CHECK(cudaEventElapsedTime(&ms_total, ev_start, ev_end));
        CUDA_CHECK(cudaEventElapsedTime(&ms_kernel, ev_k_start, ev_k_end));

        double dt_total  = (double)ms_total * 1e-3;
        double dt_kernel = (double)ms_kernel * 1e-3;
        double pi_est    = 4.0 * (double)h_hits / (double)N;
        double rel_err   = fabs(pi_est - M_PI) / M_PI;
        double msamples  = ((double)N / 1e6) / dt_total;
        double gflops    = (5.0 * (double)N / 1e9) / dt_kernel;

        printf("V3_cuda,%llu,%d,%d,%.6f,%.6f,%.15f,%.6e,%llu,%.2f,%.2f\n",
               (unsigned long long)N, grid_blocks * block_size, r,
               dt_total, dt_kernel, pi_est, rel_err,
               h_hits, msamples, gflops);
    }

    CUDA_CHECK(cudaEventDestroy(ev_start));
    CUDA_CHECK(cudaEventDestroy(ev_k_start));
    CUDA_CHECK(cudaEventDestroy(ev_k_end));
    CUDA_CHECK(cudaEventDestroy(ev_end));
    CUDA_CHECK(cudaFree(d_hits));
    return 0;
}
