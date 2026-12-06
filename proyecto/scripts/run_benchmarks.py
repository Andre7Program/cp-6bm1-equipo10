import subprocess, csv, os, statistics
os.makedirs("results", exist_ok=True)
Ns = [10_000_000, 100_000_000, 500_000_000, 1_000_000_000]
threads_list = [1, 2, 4, 6, 8, 12, 16]
v1_rows, ref_hits, v1_means = [], {}, {}

for n in Ns:
    out = subprocess.check_output(["./src/V1_secuencial", str(n), "5"], text=True)
    times = [float(l.split(",")[4]) for l in out.strip().splitlines()]
    for l in out.strip().splitlines():
        p = l.split(",")
        v1_rows.append(p)
        ref_hits[n] = int(p[7])
    v1_means[n] = statistics.mean(times)
    print(f"V1 N={n:,} | t={v1_means[n]:.4f}s | hits={ref_hits[n]}")

with open("results/v1_secuencial.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["variant","N","workers","rep","time_s","pi_est","rel_err","hits","msamples_s","gflops"])
    w.writerows(v1_rows)

v2_rows = []
for n in Ns:
    for p in threads_list:
        out = subprocess.check_output(["./src/V2_openmp", str(n), str(p), "5"], text=True)
        times = []
        for l in out.strip().splitlines():
            parts = l.split(",")
            assert int(parts[7]) == ref_hits[n]
            v2_rows.append(parts + ["True"])
            times.append(float(parts[4]))
        m = statistics.mean(times)
        print(f"V2 N={n:,} p={p:>2} | t={m:.4f}s | Speedup={v1_means[n]/m:.2f}x")

with open("results/v2_openmp.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["variant","N","workers","rep","time_s","pi_est","rel_err","hits","msamples_s","gflops","verificado_v1"])
    w.writerows(v2_rows)
