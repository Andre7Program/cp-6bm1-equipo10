#define _POSIX_C_SOURCE 199309L
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#include <omp.h>
#include "common_rng.h"

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec + (double)ts.tv_nsec * 1e-9;
}

uint64_t monte_carlo_pi_omp(uint64_t N, uint64_t seed, int num_threads) {
    uint64_t hits = 0;
    #pragma omp parallel for num_threads(num_threads) reduction(+:hits) schedule(static)
    for (uint64_t i = 0; i < N; i++) {
        uint64_t h1 = splitmix64(seed ^ (i * 2ULL));
        uint64_t h2 = splitmix64(seed ^ (i * 2ULL + 1ULL));
        double x = u64_to_double(h1);
        double y = u64_to_double(h2);
        if (x * x + y * y <= 1.0) {
            hits++;
        }
    }
    return hits;
}

int main(int argc, char **argv) {
    uint64_t N   = (argc > 1) ? strtoull(argv[1], NULL, 10) : 100000000ULL;
    int threads  = (argc > 2) ? atoi(argv[2]) : 6;
    int reps     = (argc > 3) ? atoi(argv[3]) : 5;
    uint64_t seed = 42ULL;

    volatile uint64_t warmup = monte_carlo_pi_omp(N / 10 > 0 ? N / 10 : 1000, seed, threads);
    (void)warmup;

    for (int r = 1; r <= reps; r++) {
        double t0 = now_sec();
        uint64_t hits = monte_carlo_pi_omp(N, seed, threads);
        double t1 = now_sec();

        double dt = t1 - t0;
        double pi_est = 4.0 * (double)hits / (double)N;
        double rel_err = fabs(pi_est - M_PI) / M_PI;
        double msamples = ((double)N / 1e6) / dt;
        double gflops = (5.0 * (double)N / 1e9) / dt;

        printf("V2_omp,%llu,%d,%d,%.6f,%.15f,%.6e,%llu,%.2f,%.2f\n",
               (unsigned long long)N, threads, r, dt, pi_est, rel_err,
               (unsigned long long)hits, msamples, gflops);
    }
    return 0;
}
