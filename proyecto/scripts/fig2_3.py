import csv, statistics, matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.3})
def st(p, k1, k2, idx):
    d = {}
    for r in list(csv.reader(open(p)))[1:]:
        if len(r) > idx: d.setdefault((int(r[k1]), int(r[k2])), []).append(float(r[idx]))
    return {k: (statistics.mean(v), statistics.stdev(v) if len(v)>1 else 0.0) for k, v in d.items()}

m1, m2 = st("results/v1_secuencial.csv", 1, 2, 4), st("results/v2_openmp.csv", 1, 2, 4)
Ns, lbls, ps = [10_000_000, 100_000_000, 500_000_000, 1_000_000_000], ["10M", "100M", "500M", "1,000M"], [1,2,4,6,8,12,16]
fig, axes = plt.subplots(1, 3, figsize=(11.5, 3.5))
for ax, n, l in zip(axes, [10_000_000, 100_000_000, 1_000_000_000], ["N = 10M", "N = 100M", "N = 1,000M"]):
    ax.axhline(m1[(n,1)][0], color="k", ls="--", lw=1.2, label=f"V1 ({m1[(n,1)][0]:.3f}s)")
    ax.axvline(6, color="gray", ls=":", label="6 P-cores físicos")
    ax.errorbar(ps, [m2[(n,p)][0] for p in ps], yerr=[m2[(n,p)][1] for p in ps], fmt="-o", color="#1f618d", capsize=3, label="V2 OpenMP")
    ax.set_title(l); ax.set_xlabel("Hilos (p)"); ax.legend(fontsize=7.5)
axes[0].set_ylabel("Tiempo [s]"); plt.tight_layout(); plt.savefig("results/graficas/fig2_v2_tiempos.png", dpi=220); plt.close()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.7))
for n, l in zip(Ns, lbls):
    sp = [m1[(n,1)][0]/m2[(n,p)][0] for p in ps]
    ax1.plot(ps, sp, "-o", label=f"N={l}"); ax2.plot(ps, [s/p*100 for s,p in zip(sp,ps)], "-s", label=f"N={l}")
ax1.plot(ps, ps, "--k", alpha=0.5, label="Ideal"); ax1.axvline(6, color="gray", ls=":"); ax1.set_title("Speedup OpenMP"); ax1.set_xlabel("Hilos (p)"); ax1.set_ylabel("Speedup Sp"); ax1.legend(fontsize=8)
ax2.axhline(100, ls="--", color="k", alpha=0.5); ax2.axvline(6, color="gray", ls=":"); ax2.set_title("Eficiencia (%)"); ax2.set_xlabel("Hilos (p)"); ax2.set_ylabel("Eficiencia Ep [%]"); ax2.legend(fontsize=8)
plt.tight_layout(); plt.savefig("results/graficas/fig3_v2_speedup.png", dpi=220); plt.close()
print("Figs 2 y 3 listas")
