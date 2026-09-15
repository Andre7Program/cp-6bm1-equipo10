# H0 — Propuesta de Proyecto Integrador (Equipo 10)
- **Integrantes:** Herrera Monroy Abraham Andre, Marcelino Jessica, Ulises Uriel
- **Tema 9:** Simulación Monte Carlo masiva (estimación de $\pi$): Secuencial -> OpenMP -> CUDA.
- **Paralelización:** Cada muestra $(x_i, y_i) \in [0,1)^2$ es independiente usando SplitMix64 por índice, combinando aciertos mediante reducción por suma.
