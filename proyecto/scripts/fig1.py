import os, matplotlib.pyplot as plt, matplotlib.patches as patches
os.makedirs("results/graficas", exist_ok=True)
fig, ax = plt.subplots(figsize=(10, 3.2)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 3.6)
cajas = [
    (0.2, 2.8, 9.6, 0.55, "#ebf5fb", "#2874a6", "Fase Serial Inicial (Host): Parámetros N, semilla, reserva de memoria y línea base V1"),
    (0.2, 2.05, 9.6, 0.55, "#fef9e7", "#b7950b", "Particionamiento de Grano Fino (Foster): N ensayos independientes i ∈ [0, N-1] vía SplitMix64(seed ⊕ 2i)"),
    (0.2, 0.95, 4.55, 0.85, "#eafaf1", "#1e8449", "V2 Memoria Compartida (OpenMP CPU)\nschedule(static) en 16 hilos • reduction(+:hits)"),
    (5.25, 0.95, 4.55, 0.85, "#eafaf1", "#1e8449", "V3 Masivamente Paralelo (CUDA GPU)\nGrid-Stride en 40 SMs • Árbol __shared__ + atomicAdd"),
    (0.2, 0.15, 9.6, 0.55, "#f5eef8", "#6c3483", "Barrera Global y Reducción (+): π_est = 4·hits/N • Verificación exacta contra V1 (Δhits = 0)")
]
for x, y, w, h, fc, ec, t in cajas:
    ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06", facecolor=fc, edgecolor=ec, lw=1.5))
    ax.text(x+w/2, y+h/2, t, ha="center", va="center", fontsize=8.6, fontweight="bold", color="#1c2833")
for x1, y1, x2, y2 in [(5,2.8,5,2.63),(2.5,2.05,2.5,1.83),(7.5,2.05,7.5,1.83),(2.5,0.95,2.5,0.73),(7.5,0.95,7.5,0.73)]:
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", lw=1.4, color="#566573"))
plt.tight_layout(); plt.savefig("results/graficas/fig1_foster_pcam.png", dpi=220); plt.close()
print("Fig 1 lista")
