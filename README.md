# cp-6bm1-equipo10 — Cómputo Paralelo · 6BM1 · Tema 9

Repositorio del **Equipo 10** para la asignatura de **Cómputo Paralelo** (Grupo `6BM1`, ESCOM — IPN), impartida por el profesor **Rodrigo Ojeda Santillan**.

## Integrantes

| Nombre | Boleta | Usuario GitHub |
| :--- | :--- | :--- |
| Herrera Monroy Abraham Andre | `2024630788` | `Andre7Program` |
| Lobato Ramirez Ulises Uriel | `2024630651` | — |
| Marcelino Lopez Jessica | `2024630374` | — |

## Estructura del Repositorio

* `proyecto/`: Código fuente, scripts de experimentación, resultados y reporte final en PDF (`proyecto/Reporte_Final_Proyecto_Equipo10.pdf`).
* `proyecto/scripts/`: Scripts de generación de figuras y análisis de rendimiento (`fig1.py`, `fig2_3.py`, `fig4_5.py`, `fig6_7.py`).
* `proyecto/results/graficas/`: Gráficas editoriales multipanel en alta resolución (Foster PCAM, tiempos, speedup, CUDA, comparativa global, leyes de rendimiento y modelo Roofline).
* `requirements.txt`: Dependencias de Python para análisis, graficación y generación documental.

## Versiones Implementadas

1. **V1 (Secuencial):** Implementación base en CPU como referencia determinista y validación de exactitud (`hits`).
2. **V2 (OpenMP):** Paralelización en memoria compartida sobre CPU evaluando escalamiento y tiempos de ejecución.
3. **V3 (CUDA):** Ejecución paralela acelerada en GPU (NVIDIA Tesla T4), analizando transferencia Host–Device, organización de hilos/bloques/malla, speedup y límite Roofline.

## Reproducción y Entorno

1. Clonar el repositorio y entrar al directorio:
   ```bash
   git clone [https://github.com/Andre7Program/cp-6bm1-equipo10.git](https://github.com/Andre7Program/cp-6bm1-equipo10.git)
   cd cp-6bm1-equipo10
