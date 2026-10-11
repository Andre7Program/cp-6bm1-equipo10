## 1. Propósito y Resultados de Aprendizaje

> **Principio fundamental:** Antes de paralelizar, es indispensable saber medir. Todo *speedup* futuro se calculará contra esta línea base secuencial. Una métrica errónea en esta etapa invalida la evaluación de rendimiento posterior.

Al finalizar esta práctica, el equipo cuenta con las competencias para:

* **Configurar y validar entornos de desarrollo:** Preparación de un entorno Linux funcional con `gcc`/`g++` (soporte nativo para OpenMP), `Python 3` y control de versiones integrado con `Git`.
* **Caracterizar el hardware de experimentación:** Documentación técnica exhaustiva del hardware de pruebas, abarcando núcleos físicos y lógicos, jerarquía de caché, memoria RAM, extensiones vectoriales y unidades GPU.
* **Ejecutar mediciones reproducibles:** Implementación de protocolos de medición rigurosos, aplicando relojes de alta resolución, ciclos de calentamiento (*warm-up*), repeticiones sistemáticas y análisis estadístico (promedio y desviación estándar).
* **Establecer líneas base secuenciales:** Cuantificación del desempeño en **GFLOPS** y evaluación analítica del impacto de las banderas de optimización del compilador y el uso de librerías especializadas como `NumPy`.
* **Instrumentar código en aceleradores (GPU):** Despliegue y ejecución de código en entornos de nube (Google Colab / Kaggle), aplicando técnicas precisas de sincronización para hardware asíncrono.
* **Estandarizar el flujo de trabajo:** Organización de un repositorio de código limpio, reproducible y estructurado para soportar el desarrollo colaborativo durante todo el ciclo del proyecto.
