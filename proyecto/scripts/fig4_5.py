import csv, statistics, matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.3})
def st(p, k1, k2, idx):
    d = {}
    for r in list(csv.reader(open(p)))[1:]:
        if len(r) > idx: d.setdefault((int(r[k1]), int(r[k2])), []).append(float(r[idx]))
    return {k: statistics.mean(v) for k, v in d.items()}

m1, m2, m3 = st("results/v1_secuencial.csv", 1, 2, 4), st("results/v2_openmp.csv", 1, 2, 4), st("results/v3_cuda.csv", 1, 2, 4)
Ns, lbls, cfgs = [10_000_000, 100_000_000, 500_000_000, 1_000_000_000], ["10M", "100M", "500M", "1,000M"], [8192, 65536, 262144, 1048576]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.7))
for n, l in zip(Ns, lbls):
    ax1.plot([str(c) for c in cfgs], [m3[(n,c)]*1000 for c in cfgs], "-o", label=f"N={l}")
    ax2.plot([str(c) for c in cfgs], [(n/1e9)/m3[(n,c)] for c in cfgs], "-s", label=f"N={l}")
ax1.set_yscale("log"); ax1.set_title("Tiempo GPU Tesla T4 [ms]"); ax1.set_xlabel("Hilos CUDA"); ax1.set_ylabel("Tiempo [ms]"); ax1.legend(fontsize=8)
ax2.set_title("Throughput GPU Tesla T4 [GSamples/s]"); ax2.set_xlabel("Hilos CUDA"); ax2.set_ylabel("GSamples/s"); ax2.legend(fontsize=8)
plt.tight_layout(); plt.savefig("results/graficas/fig4_v3_cuda.png", dpi=220); plt.close()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.7))
x, w = range(4), 0.26
ax1.bar([i-w for i in x], [m1[(n,1)] for n in Ns], w, label="V1 Secuencial", color="#7f8c8d")
ax1.bar(x, [m2[(n,12)] for n in Ns], w, label="V2 OpenMP (12T)", color="#2980b9")
ax1.bar([i+w for i in x], [m3[(n,1048576)] for n in Ns], w, label="V3 CUDA (T4)", color="#27ae60")
ax1.set_yscale("log"); ax1.set_xticks(list(x)); ax1.set_xticklabels(lbls); ax1.set_title("Comparativa de Tiempos (Log)"); ax1.set_ylabel("Segundos [s]"); ax1.legend(fontsize=8)
ax2.plot(lbls, [m1[(n,1)]/m2[(n,12)] for n in Ns], "-o", color="#2980b9", lw=2, label="Speedup V2 (12T)")
ax2.plot(lbls, [m1[(n,1)]/m3[(n,1048576)] for n in Ns], "-s", color="#27ae60", lw=2, label="Speedup V3 (T4)")
ax2.set_title("Speedup Máximo vs. Tamaño N"); ax2.set_ylabel("Speedup Sp"); ax2.legend(fontsize=8)
plt.tight_layout(); plt.savefig("results/graficas/fig5_comparativa_global.png", dpi=220); plt.close()
print("Figs 4 y 5 listas")
