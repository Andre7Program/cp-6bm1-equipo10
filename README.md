# cp - 6bm1 - equipo10 - Cómputo Paralelo 6BM1 27/1

Repositorio de  equipo 10 para las practicas 1 - 6 y el proyecto integrador.

## Integrantes

| Nombre | Boleta | Usuario Github |
|   ---  |   ---  |       ---      |
| Herrera Monroy Abraham Andre | 2024630788 | Andre7Program |
| Marcelino Lopez Jessica | 2024630651 | Jessica-Marcelino |
| Lobato Ramírez Ulises Uriel | 2024630374 | UlisesLR2 |

## Fichas técnicas de hardware
### Herrera Monroy Abraham Andre
| Campo | Valor |
| :--- | :--- |
| **Modelo de CPU** | 13th Gen Intel(R) Core(TM) i7-13620H |
| **Núcleos físicos / hilos lógicos** | 10 físicos / 16 hilos (WSL mapea 8 / 16) |
| **Frecuencia base / turbo** | 2.40 GHz / 4.90 GHz |
| **Caché L1/L2/L3** | L1: 640 KiB total / L2: 10 MiB / L3: 24 MiB |
| **Memoria RAM** | [16 GB] |
| **Extensiones vectoriales** | AVX, AVX2, FMA, SSE4_1, SSE4_2 |
| **Sistema operativo y kernel** | Ubuntu 24.04.1 LTS (vía WSL2 en Windows) |
| **Compilador** | gcc (Ubuntu 13.3.0) / OpenMP 201511 |
| **Python/NumPy / BLAS** | Python: 3.12.3 / NumPy: 2.5.3 |
| **GPU (si hay)** | NVIDIA GeForce RTX 4050 Laptop GPU |
| **Condiciones** | Ejecutado en WSL2 bajo entorno virtual de Python. |


### Marcelino Lopez Jessica
| Campo | Valor |
| :--- | :--- |
| **Modelo de CPU** |  AMD Ryzen 5 4600H con Radeon Graphics  |
| **Núcleos físicos / hilos lógicos** | 6 / 12 |
| **Frecuencia base / turbo** | 3 GHz / 4 GHz  |
| **Caché L1/L2/L3** |  32 KB por núcleo / 512 KB por núcleo / 4MB compartida |
| **Memoria RAM** | 7.4 GiB (es la cantidad de memoria física que Windows le tiene asignada a WSL2) |
| **Extensiones vectoriales** | AVX, AVX2, FMA, SSE4_2 |
| **Sistema operativo y kernel** | Ubuntu en WSL2  |
| **Compilador** | gcc 13.3.0 |
| **Python/NumPy / BLAS** | Python 3.12.3 / Numpy 2.5.3 / OpenBLAS 0.3.34.106.0 |
| **GPU (si hay)** | Gráficos integrados Radeon |
| **Condiciones** |  Laptop en modo ahorro de energía, con aplicaciones abiertas como WhatsApp, Brave y Explorador de archivos.  |

### Lobato Ramírez Ulises Uriel
| Campo | Valor |
| :--- | :--- |
| **Modelo de CPU** | Intel Core i5-8365U |
| **Núcleos físicos / hilos lógicos** | 4 / 8 |
| **Frecuencia base / turbo** | 1.60 GHz (Base reportada: 1.90 GHz) / ~4.10 GHz (Turbo) |
| **Caché L1/L2/L3** | 256 KB total / 1.0 MB / 6.0 MB compartida |
| **Memoria RAM** | 16.0 GB DDR4 (2400 MT/s) |
| **Extensiones vectoriales** | AVX2, FMA, SSE4.2 (Arquitectura Whiskey Lake) |
| **Sistema operativo y kernel** | Windows 11 (Host) / [Ubuntu 24.04 en VirtualBox] |
| **Compilador** | gcc (Ubuntu 13.3.0) |
| **Python/NumPy / BLAS** | Python 3.12.3 / Numpy 2.5.3 |
| **GPU (si hay)** | Intel UHD Graphics 620 (Local, sin soporte CUDA) / Colab T4 (16 GB) para Parte E |
| **Condiciones** | Laptop conectada a la corriente, modo rendimiento, sin otras aplicaciones pesadas abiertas |
