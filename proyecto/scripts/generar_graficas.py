import os, csv, statistics
import matplotlib.pyplot as plt

os.makedirs("results/graficas", exist_ok=True)
plt.rcParams.update({"font.size": 10, "axes.grid": True, "grid.alpha": 0.3})

def load_means(path, k1, k2, val_idx):
    d = {}
    with open(path) as f:
        for r in list(csv.reader(f))[1:]:
            if len(r) > val_idx:
                d.setdefault((int(r[k1]), int(r[k2])), []).append(float(r[val_idx]))
    return {k: statistics.mean(v) for k, v in d.items()}

m1 = load_means("results/v1_secuencial.csv", 1, 2, 4)
m2 = load_means("results/v2_openmp.csv", 1, 2, 4)
m3 = load_means("results/v3_cuda.csv", 1, 2, 4)
Ns = [10_000_000, 100_000_000, 500_000_000, 1_000_000_000]
lbls = ["10M", "100M", "500M", "1,000M"]

fig, ax = plt.subplots(figsize=(8, 4.6))
x = range(len(Ns)); w = 0.26
ax.bar([i - w for i in x], [m1[(n,1)] for n in Ns], w, label="V1 Secuencial (C11)", color="#7f8c8d")
ax.bar(x, [m2[(n,12)] for n in Ns], w, label="V2 OpenMP (12 hilos)", color="#2980b9")
ax.bar([i + w for i in x], [m3[(n,1048576)] for n in Ns], w, label="V3 CUDA (Tesla T4)", color="#27ae60")
ax.set_yscale("log"); ax.set_xticks(list(x)); ax.set_xticklabels(lbls)
ax.set_ylabel("Tiempo (s) [Escala Log]"); ax.set_title("Comparativa de Tiempo: V1 vs V2 vs V3")
ax.legend(); plt.tight_layout(); plt.savefig("results/graficas/01_comparativa_tiempos.png", dpi=200); plt.close()
ps = [1, 2, 4, 6, 8, 12, 16]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.3))
for n, l in zip(Ns, lbls):
    sp = [m1[(n,1)] / m2[(n,p)] for p in ps]
    ax1.plot(ps, sp, marker="o", label=f"N={l}")
    ax2.plot(ps, [s/p*100 for s,p in zip(sp,ps)], marker="s", label=f"N={l}")
ax1.plot(ps, ps, "--", color="k", alpha=0.5, label="Ideal"); ax1.set_title("Speedup OpenMP"); ax1.legend()
ax2.axhline(100, ls="--", color="k", alpha=0.5); ax2.set_title("Eficiencia OpenMP (%)"); ax2.legend()
plt.tight_layout(); plt.savefig("results/graficas/02_speedup_eficiencia_omp.png", dpi=200); plt.close()

pg = [1 + i*0.5 for i in range(63)]
fig, ax = plt.subplots(figsize=(8, 4.4))
ax.plot(pg, [p - 0.0005*(p-1) for p in pg], label="Gustafson-Barsis (fs=0.05%)", color="#27ae60", lw=2)
ax.plot(pg, [1/(0.094 + 0.906/p) for p in pg], label="Amdahl (fs_eff=9.4%)", color="#e67e22", lw=2)
ax.scatter(ps, [m1[(10**9,1)]/m2[(10**9,p)] for p in ps], color="#2980b9", zorder=5, label="Medido OpenMP (N=10^9)")
ax.set_title("Leyes de Escalamiento: Amdahl vs Gustafson-Barsis"); ax.legend()
plt.tight_layout(); plt.savefig("results/graficas/03_amdahl_gustafson.png", dpi=200); plt.close()

fig, ax = plt.subplots(figsize=(7.5, 4.2))
for n, l in zip(Ns[1:], lbls[1:]):
    ef = [max(0.0, ((m2[(n,p)]/m1[(n,1)]) - 1/p)/(1 - 1/p))*100 for p in ps[1:]]
    ax.plot(ps[1:], ef, marker="D", label=f"N={l}")
ax.axvline(6, color="r", ls=":", label="Limite P-cores fisicos (6)")
ax.set_title("Metrica de Karp-Flatt e(p) [%]"); ax.legend()
plt.tight_layout(); plt.savefig("results/graficas/04_karp_flatt.png", dpi=200); plt.close()

cfgs = [8192, 65536, 262144, 1048576]
fig, ax = plt.subplots(figsize=(8, 4.3))
for n, l in zip(Ns, lbls):
    ax.plot([str(c) for c in cfgs], [(n/1e9)/m3[(n,c)] for c in cfgs], marker="o", label=f"N={l}")
ax.set_title("Throughput GPU Tesla T4 segun Hilos CUDA (GSamples/s)"); ax.legend()
plt.tight_layout(); plt.savefig("results/graficas/05_cuda_grid_scaling.png", dpi=200); plt.close()

ai = [10**(-2 + i*0.1) for i in range(51)]
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.loglog(ai, [min(254.0, 320.0*a) for a in ai], label="Techo Tesla T4 (254 GFLOP/s FP64, 320 GB/s)", color="#27ae60", lw=2)
ax.loglog(ai, [min(180.0, 68.0*a) for a in ai], label="Techo CPU i7-13620H (180 GFLOP/s, 68 GB/s)", color="#2980b9", lw=2)
ax.scatter([150, 150, 150], [79.44, 14.88, 2.53], c=["#145a32", "#1b4f72", "#7f8c8d"], s=80, zorder=5)
ax.annotate("V3 CUDA (79.4 GFLOP/s)", (150, 79.44), xytext=(25, 110), arrowprops=dict(arrowstyle="->"))
ax.annotate("V2 OpenMP (14.9 GFLOP/s)", (150, 14.88), xytext=(20, 22), arrowprops=dict(arrowstyle="->"))
ax.annotate("V1 Seq (2.5 GFLOP/s)", (150, 2.53), xytext=(20, 3.8), arrowprops=dict(arrowstyle="->"))
ax.set_title("Modelo Roofline (FP64): Simulacion Monte Carlo"); ax.set_xlabel("Intensidad Aritmetica (FLOP/B)"); ax.set_ylabel("GFLOP/s")
ax.legend(); plt.tight_layout(); plt.savefig("results/graficas/06_modelo_roofline.png", dpi=200); plt.close()
print("6 graficas creadas exitosamente en results/graficas/")
