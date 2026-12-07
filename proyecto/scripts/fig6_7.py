import csv, statistics, matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.3})
def st(p, k1, k2, idx):
    d = {}
    for r in list(csv.reader(open(p)))[1:]:
        if len(r) > idx: d.setdefault((int(r[k1]), int(r[k2])), []).append(float(r[idx]))
    return {k: statistics.mean(v) for k, v in d.items()}

m1, m2 = st("results/v1_secuencial.csv", 1, 2, 4), st("results/v2_openmp.csv", 1, 2, 4)
Ns, lbls, ps, pg = [10_000_000, 100_000_000, 500_000_000, 1_000_000_000], ["10M", "100M", "500M", "1,000M"], [1,2,4,6,8,12,16], [1+i*0.5 for i in range(63)]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.7))
ax1.plot(pg, [p - 0.0005*(p-1) for p in pg], "--", color="#27ae60", lw=1.8, label="Gustafson-Barsis (s=0.05%)")
ax1.plot(pg, [1/(0.094 + 0.906/p) for p in pg], "-.", color="#e67e22", lw=1.8, label="Amdahl ajustado (fs=9.4%)")
ax1.scatter(ps, [m1[(10**9,1)]/m2[(10**9,p)] for p in ps], color="#1f618d", zorder=5, label="Medido OpenMP (N=10^9)")
ax1.set_title("Amdahl y Gustafson vs. Medido"); ax1.set_xlabel("Hilos (p)"); ax1.set_ylabel("Speedup Sp"); ax1.legend(fontsize=7.8)
for n, l in zip(Ns[1:], lbls[1:]):
    ax2.plot(ps[1:], [max(0.0, ((m2[(n,p)]/m1[(n,1)]) - 1/p)/(1 - 1/p)) for p in ps[1:]], "-D", label=f"N={l}")
ax2.axvline(6, color="r", ls=":", label="6 P-cores físicos"); ax2.set_title("Métrica de Karp-Flatt (p ≥ 2)"); ax2.set_xlabel("Hilos (p)"); ax2.set_ylabel("ep"); ax2.legend(fontsize=8)
plt.tight_layout(); plt.savefig("results/graficas/fig6_leyes_rendimiento.png", dpi=220); plt.close()

ai = [10**(-2 + i*0.1) for i in range(51)]
fig, ax = plt.subplots(figsize=(10, 4.0))
ax.axvspan(0.01, 0.79, color="#fdf2e9", alpha=0.85); ax.axvspan(0.79, 1000, color="#eafaf1", alpha=0.75)
ax.text(0.05, 130, "Zona Memory / Latency-Bound", color="#a04000", fontweight="bold", fontsize=9)
ax.text(4.5, 130, "Zona Compute-Bound", color="#1e8449", fontweight="bold", fontsize=9)
ax.loglog(ai, [min(254.0, 320.0*a) for a in ai], color="#1e8449", lw=2.2, label="Techo NVIDIA Tesla T4 (254 GFLOP/s FP64, 320 GB/s)")
ax.loglog(ai, [min(180.0, 68.0*a) for a in ai], "--", color="#2874a6", lw=2, label="Techo Intel i7-13620H (180 GFLOP/s FP64, 68 GB/s)")
ax.axvline(0.79, color="#1e8449", ls=":", lw=1.2, label="Ridge Point T4 (I* = 0.79 FLOP/B)")
ax.scatter([156, 156, 156], [79.44, 14.88, 2.53], c=["#145a32", "#1b4f72", "#566573"], s=85, zorder=6)
ax.annotate("V3 CUDA Tesla T4 (79.44 GFLOP/s, I≈156)", (156, 79.44), xytext=(13, 95), arrowprops=dict(arrowstyle="->"), fontweight="bold", fontsize=8.5)
ax.annotate("V2 OpenMP 12T (14.88 GFLOP/s)", (156, 14.88), xytext=(13, 19), arrowprops=dict(arrowstyle="->"), fontsize=8.5)
ax.annotate("V1 Secuencial (2.53 GFLOP/s)", (156, 2.53), xytext=(13, 3.5), arrowprops=dict(arrowstyle="->"), fontsize=8.5)
ax.set_xlim(0.01, 1000); ax.set_ylim(0.5, 400); ax.set_title("Modelo Roofline (FP64) — NVIDIA Tesla T4 vs. Intel Core i7-13620H")
ax.set_xlabel("Intensidad Aritmética I [FLOP / Byte]"); ax.set_ylabel("Rendimiento P [GFLOP/s FP64]"); ax.legend(loc="lower left", fontsize=8)
plt.tight_layout(); plt.savefig("results/graficas/fig7_modelo_roofline.png", dpi=220); plt.close()
print("Figs 6 y 7 listas")
