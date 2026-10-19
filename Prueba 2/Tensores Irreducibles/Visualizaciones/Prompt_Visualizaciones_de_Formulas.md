# Prompt: visualizaciones interactivas y animaciones a partir de las fórmulas de un documento

> **Cómo usarlo:** copia todo lo que está bajo la línea, pégalo en el otro proyecto y adjunta el documento (o indica su ruta). Completa los campos entre `[corchetes]` (puedes dejar los opcionales vacíos).

---

## Rol y objetivo

Actúa como físico-matemático y diseñador de visualizaciones científicas. Tu trabajo es convertir las fórmulas del documento **[NOMBRE O RUTA DEL DOCUMENTO]** (tema: **[TEMA]**) en un conjunto de visualizaciones que **muestren el mecanismo detrás de cada fórmula**, no que la decoren. El estándar de calidad es el de un instrumento de laboratorio: todo lo que se dibuja está calculado, verificado y etiquetado con su fuente.

- Idioma de todo el material: **[español]**
- Bibliografía o convenciones que mandan: **[p. ej. Sakurai 2.ª ed., Zettili 2.ª ed. / unidades, signos, fases]**
- Nivel del público: **[licenciatura / posgrado]**
- Opcional — fórmulas o secciones prioritarias: **[...]**
- Opcional — dónde guardar los archivos: **[carpeta]**

## Entregables

1. **Página web interactiva** (un solo archivo `.html`, autocontenido): un "banco de instrumentos", una sección por concepto.
2. **Script de Python** (`visualizaciones_[tema].py`) que genera figuras PNG de calidad publicación y **animaciones GIF + MP4**.
3. **Notebook de Mathematica** (`.nb`) con `Manipulate` y celdas de verificación simbólica. *(Si no tengo Mathematica, dilo y entrégalo igual, avisando que no fue ejecutado.)*
4. Un **resumen breve** con la lista de visualizaciones, qué fórmula muestra cada una y qué se verificó.

## Proceso obligatorio (en este orden)

### Paso 1 — Inventario de fórmulas
Lee el documento completo y haz una tabla: `n.º | fórmula (LaTeX) | sección/ecuación del documento | qué afirma físicamente | parámetros | ¿qué se vería?`. Agrupa las fórmulas por concepto. Marca cuáles **ganan** con una visualización (dependen de parámetros, tienen geometría, simetrías, reglas de selección, límites, evolución temporal) y cuáles no (definiciones triviales).

### Paso 2 — Plan de visualizaciones (pídeme confirmación)
Para cada concepto propone: tipo (instrumento interactivo, figura estática, animación), la **pregunta que responde** ("¿por qué la matriz es diagonal por bloques?", "¿qué sobrevive al promediar?"), y la **verificación en vivo** que incluirá. Prefiere visualizaciones que hagan visible algo no obvio: patrones, reglas de selección, que un cociente sea constante, que una suma no dependa de un parámetro, un límite clásico. Muéstrame el plan en una tabla corta y espera mi visto bueno (si no respondo, sigue con tu mejor criterio y dilo).

### Paso 3 — Verificar ANTES de dibujar
- Implementa cada fórmula de forma independiente y compruébala numérica o simbólicamente (sympy/numpy): casos límite, identidades, normalización, comparación con un cálculo directo (integral numérica, diagonalización, MatrixExp, etc.).
- Fija y declara las convenciones (fases, signos, normalizaciones, unidades). Si el documento tiene una **errata** o mezcla convenciones, señálalo explícitamente con la versión correcta verificada.
- Ningún número aparece en una figura sin haber sido comprobado.

### Paso 4 — Construir (especificaciones abajo)

### Paso 5 — Mirar el resultado y corregir
Renderiza todo (capturas de la página en escritorio ~1280 px y móvil ~400 px, en tema claro y oscuro; abre cada PNG y un fotograma de cada GIF). Busca: etiquetas que se pisan, texto cortado, leyendas tapando datos, ejes sin unidades, desbordes horizontales, errores de consola. Corrige en una pasada y vuelve a mirar sólo lo que cambió.

## Especificaciones: página web interactiva

**Estructura**
- Título corto con nombre propio (no "Visualizaciones de X"), un párrafo introductorio y una barra de navegación fija con anclas a cada sección.
- Cada sección = **nota teórica** (izquierda, ~330 px: etiqueta superior, título, 1–2 párrafos, la fórmula en un recuadro, referencias "Libro ec. X.Y") + **instrumento** (derecha: controles arriba, visualización, y una **lectura numérica** abajo). En móvil se apilan.
- La página debe abrir en un estado de trabajo realista: cada instrumento precargado con un ejemplo del documento (no vacío).

**Interacción con sentido físico**
- Controles (selects, sliders, botón "Animar") con rangos válidos; si una combinación de parámetros no es física, no la ofrezcas o corrígela automáticamente.
- **Click para descomponer:** al tocar un elemento (celda, nivel, barra) se muestra cómo se arma el número (p. ej. "= coeficiente × elemento reducido / √(2j+1)").
- **Verificación en vivo:** la lectura numérica muestra la identidad comprobándose con los parámetros actuales (p. ej. "Σ P = 1.000000", "integral directa ≈ fórmula", "fórmula: 2.25000 · numérico: 2.25000").
- Lo que una regla prohíbe se ve prohibido: celdas en gris, chips ✓/✕ para condiciones (triángulo, paridad, conservación…).
- Aritmética **exacta** cuando sea posible (fracciones con `BigInt`, raíces en forma √(p/q)), y numérica sólo donde corresponde.
- 3D con three.js (desde cdnjs, versión fija) con rotación por arrastre; gráficos 2D en `<canvas>` dibujados a escala, con ejes, rejilla tenue y etiquetas que no se superpongan (implementa un desplazamiento anti-colisión para etiquetas).

**Diseño**
- Sistema de tokens CSS (colores y fuentes) definido una vez en `:root`, con **tema claro y oscuro** (`prefers-color-scheme` + `[data-theme]`) y fondo explícito en `body`.
- Paleta: neutros con un leve sesgo de tono; **divergente de dos polos** (p. ej. azul = positivo, rojo = negativo, gris al centro) para magnitudes con signo; colores apto daltónicos; el texto nunca va en el color de la serie.
- Tipografía: una serif con carácter para títulos y fórmulas, una sans para el cuerpo, una mono con `tabular-nums` para números (Google Fonts con fallbacks). Evita Inter y los "looks" genéricos de IA.
- Sin desborde horizontal a 400 px, foco de teclado visible, respeta `prefers-reduced-motion`, todo el contenido visible sin interacción.
- Las fórmulas en HTML/Unicode legible (⟨j′m′|T⁽ᵏ⁾_q|jm⟩, sub/sup). Si el entorno permite KaTeX, úsalo.

## Especificaciones: Python (figuras y animaciones)

- Un archivo, sólo `numpy`, `matplotlib`, `scipy`, `pillow` (y `ffmpeg` si está). Cabecera con la lista de figuras y cómo ejecutar (`python script.py` → todo; `python script.py T3 A1` → sólo esas). Salida en una subcarpeta.
- **Una función por figura**, numeradas (`fig_T1_...`, `anim_A1_...`), cada una con docstring que cite la ecuación del documento. Funciones auxiliares propias (no dependas de librerías exóticas para las funciones especiales; si usas scipy, verifica la convención de fase).
- Una función `chequeos()` que imprima los valores clave contra el resultado esperado del documento.
- **Cada figura lleva su verificación visible**: curvas numéricas con marcadores de la fórmula analítica superpuestos, matrices con el valor en cada celda, títulos con "dispersión = 1e-14", "máx |CCᵀ − 1| = 2e-16", etc.
- Estilo único en todas las figuras: misma paleta divergente que la web, `mathtext.fontset = "cm"`, títulos que dicen qué se ve, leyendas fuera de los datos, ejes con símbolo y unidad, `dpi=150`, `bbox_inches="tight"`.
- Cuidado con mathtext: usa `\leq` (no `\le`), `\frac{1}{4}` (no `\frac14`).
- **Animaciones**: geometría a la izquierda + panel cuantitativo a la derecha (barras de probabilidad, promedio acumulado que converge a la predicción, etc.); 60–120 fotogramas, 12–15 fps, ida y vuelta para que el loop no salte, cámara fija, ejes coherentes entre fotogramas. Exporta **GIF y MP4** (< 3 MB cada uno). Incluye al menos una animación donde se vea **un promedio temporal convergiendo** a la fórmula y otra donde **un parámetro barre** y los observables cambian.

## Especificaciones: Mathematica

- Sección 0 con todas las definiciones; funciones "seguras" que devuelvan 0 o corrijan parámetros fuera de rango (para que `Manipulate` nunca muestre errores).
- Por concepto: un `Manipulate` visual + celdas de **verificación simbólica** (`Simplify[... - fórmula] == 0`, `Integrate` exacto, `Eigensystem`).
- Si generas el `.nb` como texto: celdas `Cell["código", "Input"]`, escapa comillas y barras invertidas, y convierte caracteres no ASCII a `\:XXXX`. Revisa que paréntesis, corchetes y llaves estén balanceados.

## Criterios de calidad (revísalos antes de entregar)

- [ ] Cada visualización responde una pregunta concreta sobre una fórmula del documento y cita su ecuación.
- [ ] Todas las fórmulas fueron verificadas independientemente; convenciones declaradas; erratas señaladas.
- [ ] La web muestra verificaciones en vivo y descomposiciones al hacer click.
- [ ] Mismo sistema visual (paleta, tipografía, notación) en web, PNG y animaciones.
- [ ] Revisé capturas en claro/oscuro y escritorio/móvil, y fotogramas de cada animación; sin texto cortado ni superpuesto.
- [ ] Resumen final corto: qué hay, dónde está, qué se verificó y qué no pude ejecutar.

**Para superar el nivel base**, cuando aporte: un recorrido guiado ("paso 1, 2, 3") en la web para la derivación central del documento; comparaciones lado a lado clásico/cuántico o exacto/aproximado; modo "predice antes de mover el slider" (el usuario adivina y luego se revela el resultado); y una figura resumen tipo póster que conecte todos los conceptos.
