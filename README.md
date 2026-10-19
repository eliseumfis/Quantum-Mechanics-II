# Mecánica Cuántica II

Material de estudio para el curso de **Mecánica Cuántica II**: apuntes, guías, formularios, solucionarios de pruebas anteriores y visualizaciones (Python, Mathematica y HTML). El texto base del curso es Zettili, *Quantum Mechanics: Concepts and Applications*, y como apoyo se usan Griffiths y Sakurai.

El repositorio está organizado según las evaluaciones del curso.

## Contenidos

### Prueba 1 — Momento angular y rotaciones (Zettili, caps. 5–7)

- Teoría y problemas resueltos de momento angular y rotaciones, en inglés y en español.
- Polinomios de Legendre y armónicos esféricos.
- Formulario de los capítulos 5, 6 y 7.
- Solucionarios de pruebas anteriores (2022, 2023 y la recuperativa de 2023).

### Prueba 2

| Tema | Material |
|------|----------|
| **Partículas idénticas** (Zettili, cap. 8) | Resumen del capítulo, guía de estudio, `cap8_visualizaciones.py` y figuras |
| **Métodos de aproximación** (Zettili, cap. 9): variacional y WKB | Apunte, solucionario, `cap9_visualizaciones.py` y figuras |
| **Tensores irreducibles y teorema de Wigner–Eckart** | Guía y formulario (fuente `.tex` y PDF), ejercicios de átomos y del hidrógeno con n = 2, y visualizaciones |

En esta carpeta también están los apuntes de clase y la pauta de corrección de la prueba.

### Prueba 3 — Perturbaciones y dispersión

- Guía de estudio de teoría de perturbaciones independiente del tiempo.
- Guía de estudio de teoría de perturbaciones dependiente del tiempo.
- Guía de estudio de teoría de dispersión.
- Examen de teoría de perturbaciones.

### Otras carpetas

- **`Bibliografías/`**: textos de referencia (Zettili, Griffiths, Sakurai) y sus solucionarios.
- **`Wolfram scripts/`**: notebook de Mathematica con visualizaciones de los capítulos 8 y 9.
- **`extra/`**: espín, polinomios de Legendre, tablas de Clebsch–Gordan y formulario para la Prueba 2.

## Estructura

```
.
├── Bibliografías/
├── Prueba 1/
├── Prueba 2/
│   ├── Partículas idénticas/
│   ├── Métodos de aproximación/
│   └── Tensores Irreducibles/
│       └── Visualizaciones/
│           └── figuras_tensores/
├── Prueba 3/
├── Wolfram scripts/
└── extra/
```

## Visualizaciones

### Scripts de Python

Necesitan Python 3 y las siguientes dependencias:

```bash
pip install numpy matplotlib scipy pillow
```

| Script | Contenido | Salida |
|--------|-----------|--------|
| `Prueba 2/Partículas idénticas/cap8_visualizaciones.py` | Partículas idénticas (Zettili, cap. 8) | `8_*.png` |
| `Prueba 2/Métodos de aproximación/cap9_visualizaciones.py` | Método variacional y WKB (Zettili, cap. 9) | `9_*.png` |
| `Prueba 2/Tensores Irreducibles/Visualizaciones/tensores_visualizaciones.py` | Armónicos esféricos, coeficientes de Clebsch–Gordan, Wigner–Eckart, reglas de selección, rotaciones, efecto Zeeman y factor de Landé, cuadrupolo, intensidades dipolares | `figuras_tensores/` (PNG y GIF) |

Cada script se ejecuta desde su propia carpeta. Por ejemplo:

```bash
cd "Prueba 2/Tensores Irreducibles/Visualizaciones"
python tensores_visualizaciones.py
```

### Mathematica

- `Wolfram scripts/Visualizaciones cap 8 y 9.nb`
- `Prueba 2/Tensores Irreducibles/Visualizaciones/Tensores_Visualizaciones.nb`

### Laboratorio interactivo

`Prueba 2/Tensores Irreducibles/Visualizaciones/Laboratorio_Wigner_Eckart.html` se abre directamente en el navegador. Usa three.js desde un CDN, así que necesita conexión a internet.

## Bibliografía

- N. Zettili, *Quantum Mechanics: Concepts and Applications*.
- D. J. Griffiths, *Introduction to Quantum Mechanics*, 2.ª ed.
- D. J. Griffiths, *Introduction to Elementary Particles*.
- J. J. Sakurai, *Modern Quantum Mechanics*.
