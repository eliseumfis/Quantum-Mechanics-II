# Mecánica Cuántica II

Material de estudio para el curso de **Mecánica Cuántica II**: apuntes, guías, formularios, solucionarios de pruebas anteriores y visualizaciones (Python, Mathematica y HTML). El texto base del curso es Zettili, *Quantum Mechanics: Concepts and Applications*, y como apoyo se usan Griffiths y Sakurai.

El repositorio está organizado según las tres evaluaciones del curso. Cada carpeta `Prueba N/` incluye un archivo `contsN.txt` con la lista oficial de contenidos de esa prueba.

## Contenidos por prueba

### Prueba 1 — Momento angular y rotaciones

**Contenidos** ([`conts1.txt`](Prueba%201/conts1.txt)):

1. Momento angular
2. Ecuación de Schrödinger en 3D
3. Efecto de campos magnéticos sobre potenciales centrales
4. Efecto Zeeman y estados de Landau
5. Momento angular orbital y rotaciones en mecánica cuántica
6. Formalismo general del momento angular
7. Representación matricial del momento angular y las rotaciones
8. Adición de momento angular
9. Operadores tensoriales y teorema de Wigner–Eckart

**Material:**

- Teoría y problemas resueltos de momento angular y rotaciones (Zettili, caps. 5–7), en inglés y en español.
- Polinomios de Legendre y armónicos esféricos.
- Formulario de los capítulos 5, 6 y 7, y resumen de la materia de la prueba.
- Solucionarios de pruebas anteriores (2022, 2023 y la recuperativa de 2023).

> El material de **operadores tensoriales y Wigner–Eckart** (último tema de esta prueba) está en [`Prueba 2/Tensores Irreducibles/`](Prueba%202/Tensores%20Irreducibles/).

### Prueba 2 — Partículas idénticas y métodos de aproximación

**Contenidos** ([`conts2.txt`](Prueba%202/conts2.txt)):

1. Partículas idénticas
2. Métodos de aproximación en mecánica cuántica
3. Teoría de perturbaciones (caso no degenerado)
4. Teoría de perturbaciones (caso degenerado)
5. Métodos variacionales
6. Método WKB

**Material:**

| Carpeta | Tema | Material |
|---------|------|----------|
| `Partículas idénticas/` | Zettili, cap. 8 | Resumen del capítulo, guía de estudio, `cap8_visualizaciones.py` y figuras |
| `Métodos de aproximación/` | Zettili, cap. 9: variacional y WKB | Apunte, solucionario, `cap9_visualizaciones.py` y figuras |
| `Tensores Irreducibles/` | Operadores tensoriales y teorema de Wigner–Eckart | Guía y formulario (`.tex` y PDF), ejercicios de átomos y del hidrógeno con n = 2, y visualizaciones |

En la raíz de la carpeta están además los apuntes de clase, la pauta de corrección de la prueba y `Problemas_Combinados_Identicas_Perturbaciones` (`.tex` y PDF): el problema de la evaluación anterior (dos espín ½ en orbitales distintos con $\hat H_p=\hat S_{1x}\hat S_{2y}+\hat S_{2x}\hat S_{1y}$) resuelto en detalle, más cinco problemas que combinan partículas idénticas y perturbaciones. Como paso previo, `Calentamiento_Zettili_Identicas_Perturbaciones` (`.tex` y PDF) resuelve los problemas del Zettili de ambos temas (8.1–8.5 y 9.1–9.5, 9.11, 9.12, 9.16, 9.17). Para practicar con tiempo, `Practica_45min_Identicas_Perturbaciones` (`.tex` y PDF) trae cuatro problemas tipo prueba de 45 minutos con solución, sin interacción espacial entre partículas: perturbaciones de espín, de un cuerpo y de espín-órbita en un gradiente de campo.

### Prueba 3 — Perturbaciones dependientes del tiempo y aplicaciones

**Contenidos** ([`conts3.txt`](Prueba%203/conts3.txt)):

1. Teoría de perturbaciones dependiente del tiempo
2. Esquemas de la mecánica cuántica (Schrödinger, Heisenberg e interacción)
3. Probabilidades de transición: perturbación constante
4. Probabilidades de transición: perturbación armónica
5. Aproximaciones súbita y adiabática
6. Interacción de átomos con radiación
7. Oscilaciones de neutrinos
8. Espectroscopía hadrónica
9. Mecánica cuántica supersimétrica

**Material:**

- Guía de estudio de teoría de perturbaciones dependiente del tiempo.
- Guía de estudio de teoría de perturbaciones independiente del tiempo (repaso).
- Guía de estudio de teoría de dispersión.
- Examen de teoría de perturbaciones.
- Erratas de la guía de perturbaciones y del examen (`Erratas_Teoria_de_Perturbaciones.tex` y PDF): Stark lineal en n = 2, nota del problema 5 y oscilador con λx³.

## Otras carpetas

- **`Bibliografías/`**: textos de referencia (Zettili, Griffiths, Sakurai) y sus solucionarios.
- **`Wolfram scripts/`**: notebook de Mathematica con visualizaciones de los capítulos 8 y 9.
- **`extra/`**: espín, polinomios de Legendre, tablas de Clebsch–Gordan y formulario de la Prueba 2.

## Estructura

```
.
├── Bibliografías/
├── Prueba 1/
│   └── conts1.txt
├── Prueba 2/
│   ├── conts2.txt
│   ├── Partículas idénticas/
│   ├── Métodos de aproximación/
│   └── Tensores Irreducibles/
│       └── Visualizaciones/
│           └── figuras_tensores/
├── Prueba 3/
│   └── conts3.txt
├── Wolfram scripts/
└── extra/
```

## Visualizaciones

### Scripts de Python

Necesitan Python 3 y estas dependencias (Pillow se usa para exportar los GIF):

```bash
pip install numpy matplotlib scipy pillow
```

| Script | Contenido | Salida |
|--------|-----------|--------|
| `Prueba 2/Partículas idénticas/cap8_visualizaciones.py` | Partículas idénticas (Zettili, cap. 8) | `8_*.png` |
| `Prueba 2/Métodos de aproximación/cap9_visualizaciones.py` | Método variacional y WKB (Zettili, cap. 9) | `9_*.png` |
| `Prueba 2/Tensores Irreducibles/Visualizaciones/tensores_visualizaciones.py` | Armónicos esféricos, Clebsch–Gordan, Wigner–Eckart, reglas de selección, rotaciones, efecto Zeeman y factor de Landé, cuadrupolo, intensidades dipolares | `figuras_tensores/` (PNG y GIF) |

Cada script se ejecuta desde su propia carpeta. Por ejemplo:

```bash
cd "Prueba 2/Tensores Irreducibles/Visualizaciones"
python tensores_visualizaciones.py
```

### Mathematica

- `Wolfram scripts/Visualizaciones cap 8 y 9.nb`
- `Prueba 2/Tensores Irreducibles/Visualizaciones/Tensores_Visualizaciones.nb`

### Laboratorio interactivo

`Prueba 2/Tensores Irreducibles/Visualizaciones/Laboratorio_Wigner_Eckart.html` se abre directamente en el navegador. Carga three.js desde un CDN, así que necesita conexión a internet.

## Bibliografía

- N. Zettili, *Quantum Mechanics: Concepts and Applications*.
- D. J. Griffiths, *Introduction to Quantum Mechanics*, 2.ª ed.
- D. J. Griffiths, *Introduction to Elementary Particles*.
- J. J. Sakurai, *Modern Quantum Mechanics*.
