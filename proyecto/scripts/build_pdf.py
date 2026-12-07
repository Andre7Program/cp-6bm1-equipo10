import matplotlib.pyplot as plt, matplotlib.image as mpimg
from matplotlib.backends.backend_pdf import PdfPages

with PdfPages("Reporte_Final_Proyecto_Equipo10.pdf") as pdf:
    # Pagina 1: Portada, Resumen y Foster
    fig = plt.figure(figsize=(8.5, 11)); fig.patch.set_facecolor("white")
    fig.text(0.5, 0.94, "INSTITUTO POLITÉCNICO NACIONAL\nESCUELA SUPERIOR DE CÓMPUTO (ESCOM)", ha="center", fontsize=13, fontweight="bold", color="#6C1D45")
    fig.text(0.5, 0.87, "Proyecto Integrador — Cómputo Paralelo (6BM1)\nTema 9: Simulación Monte Carlo Masiva (Secuencial -> OpenMP -> CUDA)", ha="center", fontsize=11, fontweight="bold")
    fig.text(0.1, 0.77, "Equipo 10:\n• Herrera Monroy Abraham Andre (2024630788) - Andre7Program\n• Marcelino Lopez Jessica (2024630374) - Jessica-Marcelino\n• Lobato Ramirez Ulises Uriel (2024630651) - UlisesLR2\nRepositorio: https://github.com/Andre7Program/cp-6bm1-equipo10", fontsize=9.5)
    txt1 = (
        "1. RESUMEN EJECUTIVO\n"
        "Se implementó un benchmark de alto rendimiento para la estimación estocástica de pi mediante Monte Carlo\n"
        "hasta N = 10^9 muestras en tres variantes: V1 (Secuencial C11), V2 (OpenMP en Intel Core i7-13620H, 10C/16T)\n"
        "y V3 (CUDA en NVIDIA Tesla T4). Con SplitMix64 determinista por índice, las tres versiones obtuvieron\n"
        "exactamente 785,400,587 aciertos (pi = 3.141602348), logrando 5.89x en OpenMP y 31.37x en CUDA (79.44 GFLOP/s).\n\n"
        "2. DISEÑO PARALELO CON EL MÉTODO DE FOSTER (PCAM)\n"
        "• Particionamiento: Descomposición de grano fino en N ensayos independientes usando splitmix64(seed ^ 2i).\n"
        "• Comunicación: Nula durante el muestreo; reducción colectiva por suma (+) al finalizar.\n"
        "• Aglomeración: Bloques estáticos N/p en OpenMP (schedule(static)) y reducción en árbol en __shared__ en CUDA.\n"
        "• Mapeo: Núcleos híbridos P/E del i7-13620H en V2 y 40 Streaming Multiprocessors de Tesla T4 en V3."
    )
    fig.text(0.1, 0.35, txt1, fontsize=9.2, va="top", linespacing=1.45)
    pdf.savefig(fig); plt.close(fig)

    # Paginas 2 a 4: Graficas 1 a 6 en pares
    pares = [
        ("3. Resultados Experimentales: Tiempos y Escalabilidad OpenMP", "results/graficas/01_comparativa_tiempos.png", "results/graficas/02_speedup_eficiencia_omp.png"),
        ("4. Leyes de Escalamiento (Amdahl / Gustafson) y Métrica de Karp-Flatt", "results/graficas/03_amdahl_gustafson.png", "results/graficas/04_karp_flatt.png"),
        ("5. Escalado en GPU Tesla T4 y Modelo Roofline (Punto Extra)", "results/graficas/05_cuda_grid_scaling.png", "results/graficas/06_modelo_roofline.png"),
    ]
    for titulo, img1, img2 in pares:
        fig = plt.figure(figsize=(8.5, 11))
        fig.text(0.5, 0.95, titulo, ha="center", fontsize=11.5, fontweight="bold", color="#6C1D45")
        ax1 = fig.add_axes([0.08, 0.51, 0.84, 0.39]); ax1.imshow(mpimg.imread(img1)); ax1.axis("off")
        ax2 = fig.add_axes([0.08, 0.07, 0.84, 0.39]); ax2.imshow(mpimg.imread(img2)); ax2.axis("off")
        pdf.savefig(fig); plt.close(fig)

    # Pagina 5: Conclusiones y Aportes
    fig = plt.figure(figsize=(8.5, 11))
    fig.text(0.1, 0.92, "6. TABLA COMPARATIVA FINAL Y CONCLUSIONES", fontsize=12, fontweight="bold", color="#6C1D45")
    txt2 = (
        "Resultados para N = 1,000,000,000 muestras (hits exactos = 785,400,587 | pi = 3.141602348):\n"
        "• V1 Secuencial (C11 -O3):      1.9793 s  |  Speedup:  1.00x  |  Throughput:    505.23 MSamples/s\n"
        "• V2 OpenMP (12 hilos CPU):     0.3361 s  |  Speedup:  5.89x  |  Throughput:  2,975.30 MSamples/s\n"
        "• V3 CUDA (Tesla T4, 1M hilos): 0.0631 s  |  Speedup: 31.37x  |  Throughput: 15,848.36 MSamples/s\n\n"
        "Aportes del Equipo 10:\n"
        "• Herrera Monroy Abraham Andre (Andre7Program): Kernel CUDA V3, notebook Colab, Roofline y edición PDF.\n"
        "• Lobato Ramirez Ulises Uriel (UlisesLR2): Diseño Foster PCAM, V1 secuencial, SplitMix64 y benchmarks.\n"
        "• Marcelino Lopez Jessica (Jessica-Marcelino): V2 OpenMP, validación cruzada contra V1 y gráficas.\n\n"
        "Conclusiones:\n"
        "1. SplitMix64 por índice garantiza reproducibilidad exacta entre CPU y GPU sin contención de memoria.\n"
        "2. En el i7-13620H, Karp-Flatt evidencia la transición entre P-cores y E-cores a partir de p > 6 hilos.\n"
        "3. Con AI ~ 150 FLOP/B (> 0.79 FLOP/B Ridge Point de T4), el kernel es compute-bound y alcanza 31.37x."
    )
    fig.text(0.1, 0.86, txt2, fontsize=9.3, va="top", linespacing=1.5)
    pdf.savefig(fig); plt.close(fig)
print("PDF generado: Reporte_Final_Proyecto_Equipo10.pdf")
