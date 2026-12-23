# Clase 06 — Cómo aprende una red neuronal

| Archivo | Uso | Tiempo |
|---|---|---|
| [`clase06_como_aprende_una_red.ipynb`](clase06_como_aprende_una_red.ipynb) | Demos para la teoría (recta, descenso por gradiente, retropropagación). Laboratorio 1: `crear_modelo`, `paso` y `exactitud` para entrenar una red con MNIST. Laboratorio 2 (recortable): la misma red con lengua de señas, y `mejor_epoca` | 40 + 20 min |
| [`ejercicios/ejercicios_clase06.ipynb`](ejercicios/ejercicios_clase06.ipynb) | Tarea: `red_dos_capas`, `entropia_cruzada`, `paso_neurona`. Pruebas públicas incluidas; se califica con pruebas ocultas | ~45 min |

Todo el código está en PyTorch. Conviene una GPU de Colab, pero también corre en CPU.

Diapositivas: [clase06.html](https://eafit-ia.github.io/si3003-artificial-intelligence/slides/clase06.html) · Lecturas: Russell & Norvig cap. 21.1, 21.2 y 21.4.

## Créditos

Laboratorios adaptados de los notebooks 01 y 02 de [Fundamentals of Deep Learning](https://github.com/NVDLI/fundamentals-of-deep-learning), © 2026 NVIDIA CORPORATION & AFFILIATES: texto bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), código bajo [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: traducido al español, acortado y reorganizado, con ejercicios y pruebas propias.

Datos: MNIST (LeCun, Cortes y Burges) y [ASL-HG](https://doi.org/10.17632/j4y5w2c8w9.1) (Pranto et al., CC BY 4.0). Se descargan al correr el notebook; no están en el repositorio.
