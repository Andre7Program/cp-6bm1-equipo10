# PROYECTO INTEGRADOR — CÓMPUTO PARALELO (6BM1)
## Tema 9: Simulación Monte Carlo Masiva para Estimación de $\pi$ (Secuencial $\rightarrow$ OpenMP $\rightarrow$ CUDA)

- **Institución:** Escuela Superior de Cómputo (ESCOM) — Instituto Politécnico Nacional (IPN)
- **Equipo 10:**
  - **Herrera Monroy Abraham Andre** — Boleta: `2024630788` (`Andre7Program`)
  - **Marcelino Lopez Jessica** — Boleta: `2024630374` (`Jessica-Marcelino`)
  - **Lobato Ramirez Ulises Uriel** — Boleta: `2024630651` (`UlisesLR2`)
- **Repositorio GitHub:** `https://github.com/Andre7Program/cp-6bm1-equipo10`
- **Fecha:** 7 de diciembre de 2026

## 1. Resumen Ejecutivo
Se diseñó e implementó un benchmark de alto rendimiento para la simulación estocástica por el método de Monte Carlo orientado a la estimación de $\pi$ hasta $N = 10^9$ muestras independientes en tres variantes: **V1 (Secuencial en C11)**, **V2 (Memoria compartida con OpenMP)** sobre un procesador híbrido **Intel Core i7-13620H** (10 núcleos / 16 hilos) y **V3 (Aceleración masiva en GPU con CUDA)** sobre una tarjeta **NVIDIA Tesla T4**. Mediante el generador pseudoaleatorio determinista basado en contador **SplitMix64**, las tres versiones produjeron exactamente los mismos aciertos (`785,400,587` para $N=10^9$, $\hat{\pi} = 3.141602348$), alcanzando un **Speedup de $5.89\times$ en OpenMP (12 hilos)** y de **$31.37\times$ en CUDA ($1,048,576$ hilos)** con un throughput de **$15,880.83 \text{ MSamples/s}$ ($79.44 \text{ GFLOP/s}$ FP64)**.

## 2. Diseño Paralelo con el Método de Foster (PCAM)
1. **Particionamiento:** Descomposición de datos de grano fino en $N$ ensayos independientes $T_i$, evaluando $(x_i, y_i)$ mediante `splitmix64(seed ^ 2i)` y `splitmix64(seed ^ (2i+1))`.
2. **Comunicación:** Nula durante el cómputo; operación colectiva de reducción por suma (`+`) al finalizar.
3. **Aglomeración:** Bloques estáticos $N/p$ en OpenMP (`schedule(static)`) con acumuladores privados (`reduction(+:hits)`), y bucles *grid-stride* con reducción en árbol en memoria compartida (`__shared__`) por bloque en CUDA (`atomicAdd` único por bloque).
4. **Mapeo:** Mapeo estático sobre los núcleos P/E del Intel Core i7-13620H en V2 y planificación por hardware sobre los 40 *Streaming Multiprocessors* de la NVIDIA Tesla T4 en V3.

## 3. Resultados Experimentales y Verificación de Exactitud

| $N$ (Muestras) | Aciertos (`hits`) | $\hat{\pi}$ Estimado | V1 Secuencial (s) | V2 OpenMP 12T (s) | Speedup V2 | V3 CUDA T4 (s) | Speedup V3 vs V1 | Throughput V3 (MSamples/s) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $10,000,000$ | `7,854,048` | `3.141619200` | $0.0201$ | $0.0039$ | $5.15\times$ | $0.000667$ | **$30.13\times$** | $14,986.42$ |
| $100,000,000$ | `78,539,082` | `3.141563280` | $0.1964$ | $0.0332$ | $5.92\times$ | $0.006364$ | **$30.86\times$** | $15,713.91$ |
| $500,000,000$ | `392,709,724` | `3.141677792` | $1.0026$ | $0.1667$ | $6.01\times$ | $0.031705$ | **$31.62\times$** | $15,770.89$ |
| $1,000,000,000$ | `785,400,587` | `3.141602348` | $1.9793$ | $0.3361$ | $5.89\times$ | $0.063099$ | **$31.37\times$** | $15,848.36$ |

![Comparativa de Tiempos](results/graficas/01_comparativa_tiempos.png)
![Speedup y Eficiencia OpenMP](results/graficas/02_speedup_eficiencia_omp.png)

## 4. Análisis Teórico: Amdahl, Gustafson, Karp-Flatt y Modelo Roofline
- **Amdahl vs. Gustafson-Barsis:** Bajo escalamiento fuerte ($N=10^9$), la Ley de Amdahl con fracción serial efectiva $f_{s,\text{eff}}=9.4\%$ predice $S(12)=5.90\times$ (vs. $5.89\times$ medido). Bajo escalamiento débil (Gustafson-Barsis, $f_{s,\text{alg}}\approx 0.05\%$), el rendimiento crece linealmente con las unidades de cómputo activas, explicando el salto a $31.37\times$ en GPU.
- **Métrica de Karp-Flatt:** $e(p)$ se mantiene $<1.72\%$ hasta $p=4$ (P-cores físicos) y sube a $9.43\%$ en $p=12$ y $12.05\%$ en $p=16$, diagnosticando la heterogeneidad entre P-cores y E-cores del i7-13620H y la saturación por *Hyper-Threading*.
- **Modelo Roofline (Punto Extra):** Con 5 FLOP FP64 por muestra y solo $32\text{ KB}$ transferidos en la reducción final ($AI \approx 150\text{ FLOP/B} \gg 0.79\text{ FLOP/B}$ *Ridge Point* de la Tesla T4), el kernel es estrictamente **compute-bound**, alcanzando **$79.44\text{ GFLOP/s}$**.

![Amdahl vs Gustafson](results/graficas/03_amdahl_gustafson.png)
![Karp-Flatt](results/graficas/04_karp_flatt.png)
![Escalado CUDA](results/graficas/05_cuda_grid_scaling.png)
![Modelo Roofline](results/graficas/06_modelo_roofline.png)

## 5. Aportes del Equipo y Conclusiones
- **Herrera Monroy Abraham Andre (`Andre7Program`):** Kernel CUDA (`V3_cuda.cu`), integración en Colab, análisis Roofline y edición del reporte final.
- **Lobato Ramirez Ulises Uriel (`UlisesLR2`):** Diseño PCAM de Foster, línea base secuencial (`V1_secuencial.c`), PRNG `SplitMix64` y automatización de benchmarks.
- **Marcelino Lopez Jessica (`Jessica-Marcelino`):** Paralelización en memoria compartida (`V2_openmp.c`), verificación de exactitud y generación de gráficas.

En conclusión, el uso de `SplitMix64` determinista garantiza exactitud bit a bit entre CPU y GPU, mientras que la reducción en `__shared__` permite aprovechar el paralelismo masivo de CUDA con una aceleración superior a $31\times$.
