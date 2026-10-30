#ifndef COMMON_RNG_H
#define COMMON_RNG_H

#include <stdint.h>

#ifdef __CUDACC__
__host__ __device__
#endif
static inline uint64_t splitmix64(uint64_t x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

#ifdef __CUDACC__
__host__ __device__
#endif
static inline double u64_to_double(uint64_t x) {
    return (double)(x >> 11) * (1.0 / 9007199254740992.0);
}

#endif
