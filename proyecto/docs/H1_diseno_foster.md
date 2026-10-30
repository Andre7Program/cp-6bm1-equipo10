# H1 — Diseño Paralelo con el Método de Foster (PCAM)
1. **Particionamiento:** Descomposición de datos de grano fino en $N$ ensayos independientes $T_i$.
2. **Comunicación:** Nula durante el cálculo; reducción global por suma (`+`) al final.
3. **Aglomeración:** Bloques estáticos $N/p$ en OpenMP (`schedule(static)`) y reducción en árbol en `__shared__` por bloque en CUDA.
4. **Mapeo:** Mapeo estático en núcleos de CPU (i7-13620H) y malla 2D (`gridDim` x `blockDim`) en GPU.
