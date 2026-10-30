CC      = gcc
NVCC    = nvcc
CFLAGS  = -O3 -march=native -std=c11 -Wall -Wextra
LDFLAGS = -lm

all: cpu cuda

cpu: src/V1_secuencial src/V2_openmp

src/V1_secuencial: src/V1_secuencial.c src/common_rng.h
	$(CC) $(CFLAGS) $< -o $@ $(LDFLAGS)

src/V2_openmp: src/V2_openmp.c src/common_rng.h
	$(CC) $(CFLAGS) -fopenmp $< -o $@ $(LDFLAGS)

cuda: src/V3_cuda

src/V3_cuda: src/V3_cuda.cu src/common_rng.h
	$(NVCC) -O3 $< -o $@

clean:
	rm -f src/V1_secuencial src/V2_openmp src/V3_cuda
