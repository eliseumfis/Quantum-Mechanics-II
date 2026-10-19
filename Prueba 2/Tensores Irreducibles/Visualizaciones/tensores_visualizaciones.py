"""
Visualizaciones — Tensores irreducibles, Clebsch–Gordan, Wigner–Eckart
Acompaña la "Guía de estudio: Tensores irreducibles y Teorema de Wigner–Eckart"
(Sakurai Sec. 3.11 · Zettili Sec. 7.4)

Figuras (PNG):
  T1  Armónicos esféricos reales l = 0..3 como superficies 3D
  T2  Matrices de Clebsch–Gordan (diagonales por bloques en M)
  T3  Wigner–Eckart con Y_2: elementos <2m'|Y_2^q|2m> por integración directa
      y el cociente (integral / CG), que resulta constante = elemento reducido
  T4  Reglas de selección para <l'|Y_k|l>: triángulo + paridad
  T5  Rotar |2,0>: probabilidades |d^(2)_{m'0}(β)|² (Sakurai 3.20) y la
      identidad Σ m'²|d_{m'm}|² (Sakurai 3.25 / Zettili 7.19)
  T6  Teorema de proyección: niveles Zeeman (factor de Landé) para l = 1 y 2
  T7  Perturbaciones cuadrupolares: nivel 2p (Zettili 9.10, Sakurai 5.9)
      y núcleo de espín 3/2 (Sakurai 3.33)
  T8  Intensidades relativas 3d → 2p (dipolo): sólo cocientes de CG

Animaciones (GIF):
  A1  Rotación de |l=2, m=0> alrededor de y con las probabilidades P(m')
  A2  Modelo vectorial del teorema de proyección: L, S precesan en torno a J

Requisitos: numpy, matplotlib, scipy (sólo scipy.special.lpmv), pillow (GIF)
Ejecución:  python tensores_visualizaciones.py            -> todo
            python tensores_visualizaciones.py T3 A1      -> sólo esas
Salida:     carpeta ./figuras_tensores/
"""

import os
import sys
from math import factorial, sqrt, pi

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import animation, cm, colors
from scipy.special import lpmv

plt.rcParams.update({
    "figure.dpi": 120,
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "mathtext.fontset": "cm",
})

OUT = "figuras_tensores"
POS, NEG, MID = "#2a63c9", "#c8413a", "#eceae6"     # azul = +, rojo = −
DIV = colors.LinearSegmentedColormap.from_list("div", [NEG, MID, POS])


# =============================================================================
# HERRAMIENTAS: CG, d de Wigner, armónicos esféricos
# =============================================================================

def _f(x):
    return factorial(int(round(x)))


def cg(j1, m1, j2, m2, J, M):
    """<j1 j2; m1 m2 | J M> con la fórmula de Racah (fase de Condon–Shortley)."""
    if abs(m1 + m2 - M) > 1e-9 or not (abs(j1 - j2) - 1e-9 <= J <= j1 + j2 + 1e-9):
        return 0.0
    if abs(m1) > j1 + 1e-9 or abs(m2) > j2 + 1e-9 or abs(M) > J + 1e-9:
        return 0.0
    pre = sqrt((2 * J + 1) * _f(J + j1 - j2) * _f(J - j1 + j2) * _f(j1 + j2 - J) / _f(j1 + j2 + J + 1))
    pre *= sqrt(_f(J + M) * _f(J - M) * _f(j1 - m1) * _f(j1 + m1) * _f(j2 - m2) * _f(j2 + m2))
    s = 0.0
    for k in range(0, 60):
        a = [k, j1 + j2 - J - k, j1 - m1 - k, j2 + m2 - k, J - j2 + m1 + k, J - j1 - m2 + k]
        a = [int(round(v)) for v in a]
        if a[1] < 0 or a[2] < 0 or a[3] < 0:
            break
        if min(a) < 0:
            continue
        s += (-1) ** k / np.prod([factorial(v) for v in a])
    return pre * s


def wigner_d(j, mp, m, beta):
    """d^(j)_{m'm}(β) = <j m'| exp(-i J_y β/ħ) |j m>  (Sakurai ec. 3.5.50)."""
    beta = np.asarray(beta, dtype=float)
    c, s = np.cos(beta / 2), np.sin(beta / 2)
    pre = sqrt(_f(j + m) * _f(j - m) * _f(j + mp) * _f(j - mp))
    out = np.zeros_like(beta)
    for k in range(0, int(round(2 * j)) + 1):
        a = [j + m - k, k, j - k - mp, k - m + mp]
        if min(a) < -1e-9:
            continue
        out += ((-1) ** int(round(k - m + mp)) * c ** int(round(2 * j - 2 * k + m - mp))
                * s ** int(round(2 * k - m + mp)) / np.prod([_f(v) for v in a]))
    return pre * out


def Ylm(l, m, th, ph):
    """Armónico esférico complejo con fase de Condon–Shortley (lpmv ya la incluye)."""
    am = abs(m)
    N = sqrt((2 * l + 1) / (4 * pi) * factorial(l - am) / factorial(l + am))
    Y = N * lpmv(am, l, np.cos(th)) * np.exp(1j * am * ph)
    if m < 0:
        Y = (-1) ** am * np.conj(Y)
    return Y


def Yreal(l, m, th, ph):
    """Combinación real (orbitales p_x, d_xy, ...)."""
    if m == 0:
        return Ylm(l, 0, th, ph).real
    Y = Ylm(l, abs(m), th, ph)
    return sqrt(2) * (-1) ** m * (Y.real if m > 0 else Y.imag)


def mlist(j):
    return [j - k for k in range(int(round(2 * j)) + 1)]


def fr(x):
    t = int(round(2 * x))
    return str(t // 2) if t % 2 == 0 else f"{t}/2"


def malla(n_t=120, n_p=240):
    th = np.linspace(0, pi, n_t)
    ph = np.linspace(0, 2 * pi, n_p)
    return np.meshgrid(th, ph, indexing="ij")


def integral_tres_Y(lp, mp, k, q, l, m, n_t=200, n_p=64):
    """∫ Y_{l'}^{m'*} Y_k^q Y_l^m dΩ por cuadratura (Gauss–Legendre en cosθ)."""
    x, w = np.polynomial.legendre.leggauss(n_t)
    th = np.arccos(x)
    ph = np.linspace(0, 2 * pi, n_p, endpoint=False)
    TH, PH = np.meshgrid(th, ph, indexing="ij")
    f = np.conj(Ylm(lp, mp, TH, PH)) * Ylm(k, q, TH, PH) * Ylm(l, m, TH, PH)
    return np.sum(f * w[:, None]) * (2 * pi / n_p)


def guardar(fig, nombre):
    os.makedirs(OUT, exist_ok=True)
    ruta = os.path.join(OUT, nombre)
    fig.savefig(ruta, bbox_inches="tight", dpi=150)
    plt.close(fig)
    print("  ->", ruta)


# =============================================================================
# T1 — Armónicos esféricos reales
# =============================================================================

def fig_T1_armonicos():
    """Superficies r = |Y_lm^real|, azul = positivo, rojo = negativo."""
    TH, PH = malla(90, 180)
    nombres = {(0, 0): "s", (1, -1): "p_y", (1, 0): "p_z", (1, 1): "p_x",
               (2, -2): "d_{xy}", (2, -1): "d_{yz}", (2, 0): "d_{z^2}", (2, 1): "d_{xz}", (2, 2): "d_{x^2-y^2}"}
    fig = plt.figure(figsize=(14, 8.5))
    fig.suptitle(r"T1 — Armónicos esféricos reales: componentes de tensores de rango $l$"
                 "\n(radio $=|Y|$, azul $>0$, rojo $<0$)", y=0.99)
    for l in range(4):
        for j, m in enumerate(range(-l, l + 1)):
            ax = fig.add_subplot(4, 7, l * 7 + (3 - l) + j + 1, projection="3d")
            Y = Yreal(l, m, TH, PH)
            r = np.abs(Y)
            X, Yc, Z = r * np.sin(TH) * np.cos(PH), r * np.sin(TH) * np.sin(PH), r * np.cos(TH)
            col = np.where(Y >= 0, 1.0, 0.0)
            ax.plot_surface(X, Yc, Z, facecolors=DIV(0.08 + 0.84 * col), rstride=2, cstride=2,
                            linewidth=0, antialiased=True, shade=True)
            lim = r.max()
            ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(-lim, lim)
            ax.set_box_aspect((1, 1, 1)); ax.set_axis_off()
            etiqueta = nombres.get((l, m), "")
            ax.set_title(rf"$l={l},\ m={m}$" + (rf"  $\;{etiqueta}$" if etiqueta else ""), fontsize=8.5)
    guardar(fig, "T1_armonicos_esfericos.png")


# =============================================================================
# T2 — Matrices de Clebsch–Gordan
# =============================================================================

def matriz_cg(j1, j2):
    filas, cols = [], []
    for M in mlist(j1 + j2):
        for m1 in mlist(j1):
            if abs(M - m1) <= j2 + 1e-9:
                cols.append((m1, M - m1))
        J = j1 + j2
        while J >= abs(j1 - j2) - 1e-9:
            if abs(M) <= J + 1e-9:
                filas.append((J, M))
            J -= 1
    C = np.array([[cg(j1, c[0], j2, c[1], f[0], f[1]) for c in cols] for f in filas])
    return C, filas, cols


def fig_T2_clebsch_gordan():
    casos = [(1, 0.5), (1, 1), (1.5, 1), (2, 1)]
    fig, axs = plt.subplots(1, 4, figsize=(16, 4.8))
    fig.suptitle(r"T2 — Matrices de Clebsch–Gordan $\langle j_1 j_2; m_1 m_2|J M\rangle$ "
                 r"(filas $|JM\rangle$, columnas $|m_1 m_2\rangle$, ordenadas por $M$): bloques diagonales y ortogonalidad",
                 y=1.03)
    for ax, (j1, j2) in zip(axs, casos):
        C, filas, cols = matriz_cg(j1, j2)
        C_mask = np.ma.masked_where(np.abs(C) < 1e-12, C)
        ax.set_facecolor("#e6e9ee")
        ax.imshow(C_mask, cmap=DIV, vmin=-1, vmax=1)
        n = len(filas)
        if n <= 9:
            for i in range(n):
                for k in range(n):
                    if abs(C[i, k]) > 1e-12:
                        ax.text(k, i, f"{C[i, k]:.2f}", ha="center", va="center", fontsize=6.5)
        paso = 1 if n <= 9 else 2
        ax.set_xticks(range(0, n, paso))
        ax.set_xticklabels([f"{fr(c[0])},{fr(c[1])}" for c in cols][::paso], rotation=70, fontsize=7)
        ax.set_yticks(range(0, n, paso))
        ax.set_yticklabels([f"{fr(f[0])},{fr(f[1])}" for f in filas][::paso], fontsize=7)
        err = np.abs(C @ C.T - np.eye(n)).max()
        ax.set_title(rf"${fr(j1)}\otimes{fr(j2)}$   (máx $|CC^T-1|$ = {err:.0e})", fontsize=10)
        ax.set_xlabel(r"$m_1,m_2$"); ax.set_ylabel(r"$J,M$")
    guardar(fig, "T2_clebsch_gordan.png")


# =============================================================================
# T3 — Wigner–Eckart con Y_2 entre l = 2
# =============================================================================

def fig_T3_wigner_eckart():
    """
    Calcula <2 m'|Y_2^q|2 m> por integración numérica (sin usar el teorema) y
    muestra que (integral) / <2 2; m q|2 m'> es la MISMA constante para todos
    los elementos no nulos: el elemento reducido de Zettili.
    """
    l, k, lp = 2, 2, 2
    red_Z = sqrt((2 * l + 1) * (2 * k + 1) / (4 * pi * (2 * lp + 1))) * cg(l, 0, k, 0, lp, 0)
    fig = plt.figure(figsize=(15, 6.6))
    gs = fig.add_gridspec(2, 5, height_ratios=[1, 0.9], hspace=0.45, wspace=0.25)
    fig.suptitle(r"T3 — Wigner–Eckart: $\langle 2m'|Y_2^q|2m\rangle=\langle 2\,2;m\,q|2\,m'\rangle\,"
                 r"\langle 2\|Y_2\|2\rangle$   (arriba: integrales directas; abajo: cociente integral/CG)", y=1.0)
    ratios, etiquetas = [], []
    vmax = 0.0
    datos = {}
    for q in range(-2, 3):
        M = np.zeros((5, 5))
        for i, mp in enumerate(mlist(lp)):
            for j, m in enumerate(mlist(l)):
                if mp == m + q:
                    M[i, j] = integral_tres_Y(lp, mp, k, q, l, m).real
        datos[q] = M
        vmax = max(vmax, np.abs(M).max())
    for col, q in enumerate(range(2, -3, -1)):
        ax = fig.add_subplot(gs[0, col])
        M = datos[q]
        ax.set_facecolor("#e6e9ee")
        ax.imshow(np.ma.masked_where(np.abs(M) < 1e-12, M), cmap=DIV, vmin=-vmax, vmax=vmax)
        for i, mp in enumerate(mlist(lp)):
            for j, m in enumerate(mlist(l)):
                if abs(M[i, j]) > 1e-12:
                    ax.text(j, i, f"{M[i, j]:.3f}", ha="center", va="center", fontsize=6.5)
                    c = cg(l, m, k, q, lp, mp)
                    ratios.append(M[i, j] / c)
                    etiquetas.append(f"({mp},{q},{m})")
        ax.set_xticks(range(5)); ax.set_xticklabels([str(int(m)) for m in mlist(l)])
        ax.set_yticks(range(5)); ax.set_yticklabels([str(int(m)) for m in mlist(lp)])
        ax.set_title(rf"$q={q:+d}$" if q else r"$q=0$")
        ax.set_xlabel(r"$m$"); ax.set_ylabel(r"$m'$" if col == 0 else "")
    ax = fig.add_subplot(gs[1, :])
    ax.axhline(red_Z, color="0.5", lw=1, ls="--", label=rf"fórmula: $\langle2\|Y_2\|2\rangle_Z=-\sqrt{{5/14\pi}}={red_Z:.5f}$")
    ax.plot(range(len(ratios)), ratios, "o", color=POS, ms=6, label="integral / CG para cada elemento no nulo")
    ax.set_xticks(range(len(ratios))); ax.set_xticklabels(etiquetas, rotation=90, fontsize=7)
    ax.set_xlabel(r"$(m',q,m)$"); ax.set_ylabel("cociente")
    ax.set_ylim(red_Z - 0.05, red_Z + 0.05)
    ax.legend(loc="upper right", fontsize=9)
    ax.set_title(f"{len(ratios)} elementos no nulos, un solo número: dispersión del cociente = {np.ptp(ratios):.1e}")
    guardar(fig, "T3_wigner_eckart_Y2.png")


# =============================================================================
# T4 — Reglas de selección
# =============================================================================

def fig_T4_reglas_seleccion():
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.4))
    fig.suptitle(r"T4 — ¿Es posible $\langle l'\|Y_k\|l\rangle\neq0$?  triángulo $|l-k|\leq l'\leq l+k$ y paridad $l+k+l'$ par", y=1.03)
    L = 6
    cmap = colors.ListedColormap(["#e6e9ee", "#f2c7c2", POS])
    for ax, k in zip(axs, [1, 2, 3]):
        A = np.zeros((L + 1, L + 1))
        for l in range(L + 1):
            for lp in range(L + 1):
                tri = abs(l - k) <= lp <= l + k
                par = (l + k + lp) % 2 == 0
                A[lp, l] = 2 if (tri and par) else (1 if tri else 0)
                if tri and par:
                    assert abs(cg(l, 0, k, 0, lp, 0)) > 1e-12
        ax.imshow(A, cmap=cmap, vmin=0, vmax=2, origin="lower")
        ax.set_xticks(range(L + 1)); ax.set_yticks(range(L + 1))
        ax.set_xlabel(r"$l$ (ket)"); ax.set_ylabel(r"$l'$ (bra)")
        nombre = {1: "dipolo", 2: "cuadrupolo", 3: "octupolo"}[k]
        ax.set_title(rf"$k={k}$ ({nombre})")
        for s in np.arange(-0.5, L + 1, 1):
            ax.axhline(s, color="white", lw=1); ax.axvline(s, color="white", lw=1)
    from matplotlib.patches import Patch
    fig.legend(handles=[Patch(color=POS, label="permitido"), Patch(color="#f2c7c2", label="triángulo sí, paridad no"),
                        Patch(color="#e6e9ee", label="viola el triángulo")], loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.06))
    guardar(fig, "T4_reglas_seleccion.png")


# =============================================================================
# T5 — Rotaciones: Sakurai 3.20 y 3.25
# =============================================================================

def fig_T5_rotaciones():
    b = np.linspace(0, pi, 400)
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.5))
    ax = axs[0]
    estilos = {0: ("-", "#18202d"), 1: ("-", POS), 2: ("-", NEG)}
    for m in [0, 1, 2]:
        P = wigner_d(2, m, 0, b) ** 2
        ls, c = estilos[m]
        ax.plot(np.degrees(b), P, ls, color=c, lw=2, label=rf"$P(m'=\pm{m})$" if m else r"$P(m'=0)$")
    ax.plot(np.degrees(b)[::25], (0.25 * (3 * np.cos(b) ** 2 - 1) ** 2)[::25], "o", ms=4, color="#18202d", mfc="none",
            label=r"$\frac{1}{4}(3\cos^2\beta-1)^2$")
    ax.plot(np.degrees(b)[::25], (1.5 * np.sin(b) ** 2 * np.cos(b) ** 2)[::25], "o", ms=4, color=POS, mfc="none",
            label=r"$\frac{3}{2}\sin^2\beta\cos^2\beta$")
    ax.plot(np.degrees(b)[::25], (0.375 * np.sin(b) ** 4)[::25], "o", ms=4, color=NEG, mfc="none", label=r"$\frac{3}{8}\sin^4\beta$")
    ax.set_xlabel(r"$\beta$ (grados)"); ax.set_ylabel("probabilidad")
    ax.set_title(r"Sakurai 3.20: rotar $|2,0\rangle$ en torno a $y$;  $P(m')=\frac{4\pi}{5}|Y_2^{m'}(\beta,0)|^2$")
    ax.legend(fontsize=8, ncol=2); ax.grid(alpha=0.3)
    ax = axs[1]
    j = 1.5
    for mp, c in zip(mlist(j)[:2], [POS, NEG]):
        suma = sum(m * m * wigner_d(j, mp, m, b) ** 2 for m in mlist(j))
        teo = 0.5 * j * (j + 1) * np.sin(b) ** 2 + mp ** 2 * 0.5 * (3 * np.cos(b) ** 2 - 1)
        ax.plot(np.degrees(b), suma, color=c, lw=2, label=rf"$\sum_m m^2|d^{{(3/2)}}_{{{fr(mp)},m}}|^2$")
        ax.plot(np.degrees(b)[::25], teo[::25], "o", color=c, mfc="none", ms=5, label="fórmula (escalar + rango 2)")
    ax.set_xlabel(r"$\beta$ (grados)")
    ax.set_title(r"Sakurai 3.25(b) / Zettili 7.19:  $\frac{1}{2} j(j+1)\sin^2\beta+m'^2\,\frac{1}{2}(3\cos^2\beta-1)$")
    ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(1.01, 1)); ax.grid(alpha=0.3)
    fig.suptitle("T5 — Rotación de multipletos y de operadores tensoriales", y=1.02)
    guardar(fig, "T5_rotaciones.png")


# =============================================================================
# T6 — Teorema de proyección: Zeeman débil
# =============================================================================

def gj(l, j, s=0.5):
    return 1 + (j * (j + 1) + s * (s + 1) - l * (l + 1)) / (2 * j * (j + 1))


def fig_T6_zeeman():
    B = np.linspace(0, 1, 50)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6), sharey=False)
    for ax, l in zip(axs, [1, 2]):
        for j, E0, c in [(l + 0.5, 0.5 + 0.2 * l, POS), (l - 0.5, -0.5 - 0.2 * l, NEG)]:
            g = gj(l, j)
            for mj in mlist(j):
                ax.plot(B, E0 + g * mj * B * 0.3, color=c, lw=1.8)
                ax.text(1.02, E0 + g * mj * 0.3, rf"${fr(mj)}$", fontsize=8, va="center", color=c)
            ax.text(-0.02, E0, rf"$j={fr(j)}$" + "\n" + rf"$g_j={g:.3f}$", ha="right", va="center", fontsize=9, color=c)
        ax.set_xlim(-0.25, 1.12)
        ax.set_xlabel(r"$\mu_B B$ (unidades arbitrarias, campo débil)")
        ax.set_yticks([])
        nombre = {1: r"$^2P_{1/2},\ ^2P_{3/2}$", 2: r"$^2D_{3/2},\ ^2D_{5/2}$"}[l]
        ax.set_title(rf"$l={l}$: {nombre}")
        for s in ["top", "right", "left"]:
            ax.spines[s].set_visible(False)
    fig.suptitle(r"T6 — Teorema de proyección: $\langle\mu_z\rangle=-g_j\mu_B m_j$,  "
                 r"$g_j=1+\frac{j(j+1)+s(s+1)-l(l+1)}{2j(j+1)}$ (pendientes $g_j m_j$)", y=1.02)
    guardar(fig, "T6_zeeman_lande.png")


# =============================================================================
# T7 — Perturbaciones cuadrupolares
# =============================================================================

def fig_T7_cuadrupolo():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.6))
    ax = axs[0]
    r = np.linspace(-2, 2, 300)            # r = Q2/Q0 con Q0 = 1
    a = -1 / (2 * sqrt(5 * pi))
    bq = -r * sqrt(3 / (10 * pi))
    ax.plot(r, np.full_like(r, 1 / sqrt(5 * pi)), color="#18202d", lw=2, label=r"$p_z=|0\rangle$")
    ax.plot(r, a - bq, color=NEG, lw=2, label=r"$p_x\propto|1\rangle-|{-1}\rangle$")
    ax.plot(r, a + bq, color=POS, lw=2, label=r"$p_y\propto|1\rangle+|{-1}\rangle$")
    ax.axvline(0, color="0.6", lw=0.8, ls=":")
    ax.set_xlabel(r"$Q_2/Q_0$"); ax.set_ylabel(r"$\Delta E\ /\ (30a_0^2 Q_0)$")
    ax.set_title("Nivel 2p del H en campo cuadrupolar (Zettili 9.10)\n"
                 r"$Q_2=0$: degeneración $m=\pm1$ (simetría axial)")
    ax.legend(fontsize=8); ax.grid(alpha=0.3)
    ax = axs[1]
    x = np.linspace(-2, 2, 300)            # x = B/A
    E = np.sqrt(9 + 12 * x ** 2)
    ax.plot(x, E, color=POS, lw=4, alpha=0.35); ax.plot(x, E, color=POS, lw=1.5, ls="--")
    ax.plot(x, -E, color=NEG, lw=4, alpha=0.35); ax.plot(x, -E, color=NEG, lw=1.5, ls="--")
    ax.text(1.0, np.sqrt(9 + 12) + 0.4, r"$\{|\frac{3}{2}\rangle,|-\frac{1}{2}\rangle\}$ y $\{|-\frac{3}{2}\rangle,|\frac{1}{2}\rangle\}$", fontsize=8, ha="center")
    ax.set_xlabel(r"$B/A$"); ax.set_ylabel(r"$E\ /\ (A\hbar^2)$")
    ax.set_title("Núcleo de espín 3/2 (Sakurai 3.33): $E_\\pm=\\pm\\hbar^2\\sqrt{9A^2+12B^2}$\n"
                 "cada curva es doble (degeneración de Kramers)")
    ax.grid(alpha=0.3)
    fig.suptitle(r"T7 — Perturbaciones de rango 2: sólo conectan $m'=m+q$", y=1.03)
    guardar(fig, "T7_cuadrupolo.png")


# =============================================================================
# T8 — Intensidades dipolares 3d → 2p
# =============================================================================

def fig_T8_dipolo():
    """|<2 1 m_f| r_q |3 2 m_i>|² ∝ |<2 1; m_i q | 1 m_f>|²: la parte radial es común."""
    fig, ax = plt.subplots(figsize=(10, 5))
    xi = {m: m for m in range(-2, 3)}
    xf = {m: m * 1.6 for m in range(-1, 2)}
    yi, yf = 1.0, 0.0
    for m in xi:
        ax.plot([xi[m] - 0.3, xi[m] + 0.3], [yi, yi], color="#18202d", lw=3)
        ax.text(xi[m], yi + 0.06, rf"$m={m}$", ha="center", fontsize=9)
    for m in xf:
        ax.plot([xf[m] - 0.3, xf[m] + 0.3], [yf, yf], color="#18202d", lw=3)
        ax.text(xf[m], yf - 0.1, rf"$m={m}$", ha="center", fontsize=9)
    col = {1: NEG, 0: "#18202d", -1: POS}
    tot = {}
    for mi in xi:
        for q in (-1, 0, 1):
            mf = mi + q
            if abs(mf) > 1:
                continue
            I = cg(2, mi, 1, q, 1, mf) ** 2
            tot[mi] = tot.get(mi, 0) + I
            ax.annotate("", xy=(xf[mf], yf + 0.03), xytext=(xi[mi], yi - 0.03),
                        arrowprops=dict(arrowstyle="-|>", color=col[q], lw=0.6 + 6 * I, alpha=0.85))
    ax.text(-3.2, yi, r"$3d\ (l=2)$", fontsize=12, va="center")
    ax.text(-3.2, yf, r"$2p\ (l=1)$", fontsize=12, va="center")
    ax.set_xlim(-3.4, 3.2); ax.set_ylim(-0.3, 1.25); ax.axis("off")
    from matplotlib.lines import Line2D
    ax.legend(handles=[Line2D([], [], color=NEG, lw=2, label=r"$q=+1$"), Line2D([], [], color="#18202d", lw=2, label=r"$q=0$ ($\pi$)"),
                       Line2D([], [], color=POS, lw=2, label=r"$q=-1$")], loc="upper right", fontsize=9)
    ax.set_title("T8 — Transiciones dipolares $3d\\to2p$: grosor $\\propto|\\langle 2\\,1; m_i\\,q|1\\,m_f\\rangle|^2$\n"
                 f"(regla de suma: cada $m_i$ suma {list(tot.values())[0]:.3f} — independiente de $m_i$, como exige la isotropía)")
    guardar(fig, "T8_intensidades_dipolares.png")


# =============================================================================
# A1 — Animación: rotación de |2,0>
# =============================================================================

def anim_A1_rotacion(l=2, m=0, frames=72):
    TH, PH = malla(60, 120)
    fig = plt.figure(figsize=(10, 4.6))
    ax3 = fig.add_subplot(1, 2, 1, projection="3d")
    axb = fig.add_subplot(1, 2, 2)
    ms = mlist(l)
    betas = np.concatenate([np.linspace(0, pi, frames // 2), np.linspace(pi, 0, frames // 2)])

    def psi(beta):
        """ψ_rotado(θ,φ) = Σ_{m'} d_{m'm}(β) Y_l^{m'} (rotación en torno a y)."""
        return sum(wigner_d(l, mp, m, beta) * Ylm(l, int(mp), TH, PH) for mp in ms)

    def dibujar(i):
        b = betas[i]
        ax3.cla(); axb.cla()
        d = np.abs(psi(b)) ** 2
        r = d / d.max()
        X, Y, Z = r * np.sin(TH) * np.cos(PH), r * np.sin(TH) * np.sin(PH), r * np.cos(TH)
        ax3.plot_surface(X, Y, Z, facecolors=cm.Blues(0.35 + 0.6 * r), rstride=1, cstride=1, linewidth=0, shade=True)
        for v in [(1.2, 0, 0), (0, 1.2, 0), (0, 0, 1.2)]:
            ax3.plot([0, v[0]], [0, v[1]], [0, v[2]], color="0.4", lw=0.8)
        ax3.text(1.3, 0, 0, "x"); ax3.text(0, 1.3, 0, "y"); ax3.text(0, 0, 1.3, "z")
        ax3.set_xlim(-1, 1); ax3.set_ylim(-1, 1); ax3.set_zlim(-1, 1); ax3.set_box_aspect((1, 1, 1)); ax3.set_axis_off()
        ax3.view_init(elev=18, azim=-60)
        ax3.set_title(rf"$|\psi|^2$ de $\mathcal{{D}}(0,\beta,0)|{l},{m}\rangle$,  $\beta={np.degrees(b):.0f}^\circ$")
        P = [wigner_d(l, mp, m, b) ** 2 for mp in ms]
        axb.bar([str(int(mp)) for mp in ms][::-1], P[::-1], color=[POS if mp != m else "#18202d" for mp in ms][::-1])
        axb.set_ylim(0, 1); axb.set_xlabel(r"$m'$"); axb.set_ylabel(r"$|d^{(2)}_{m'0}(\beta)|^2$")
        jz2 = sum(mp * mp * p for mp, p in zip(ms, P))
        axb.set_title(rf"$\langle J_z^2\rangle/\hbar^2={jz2:.3f}$ $\;=3\sin^2\beta$")
        axb.grid(axis="y", alpha=0.3)
        return []

    ani = animation.FuncAnimation(fig, dibujar, frames=len(betas), interval=90)
    os.makedirs(OUT, exist_ok=True)
    ruta = os.path.join(OUT, "A1_rotacion_Y20.gif")
    ani.save(ruta, writer=animation.PillowWriter(fps=12))
    plt.close(fig)
    print("  ->", ruta)


# =============================================================================
# A2 — Animación: modelo vectorial del teorema de proyección
# =============================================================================

def anim_A2_proyeccion(l=1, j=1.5, mj=0.5, frames=120):
    Jm, Lm, Sm = sqrt(j * (j + 1)), sqrt(l * (l + 1)), sqrt(0.75)
    cJ = mj / Jm; sJ = sqrt(1 - cJ ** 2)
    cLJ = (Jm ** 2 + Lm ** 2 - Sm ** 2) / (2 * Jm * Lm)
    Lpar, Lperp = Lm * cLJ, Lm * sqrt(max(0, 1 - cLJ ** 2))
    fig = plt.figure(figsize=(9.5, 4.8))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    axz = fig.add_subplot(1, 2, 2)
    hist_t, hist_S = [], []
    g = gj(l, j)
    Sz_proj = mj * (j * (j + 1) + 0.75 - l * (l + 1)) / (2 * j * (j + 1))

    def vecs(t):
        pJ, pL = 0.35 * t, 2.2 * t
        J = np.array([Jm * sJ * np.cos(pJ), Jm * sJ * np.sin(pJ), Jm * cJ])
        u = J / Jm
        e1 = np.cross(u, [0, 0, 1]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
        L = Lpar * u + Lperp * (np.cos(pL) * e1 + np.sin(pL) * e2)
        return J, L, J - L, u

    ts = np.linspace(0, 2 * pi / 0.35, frames)

    def dibujar(i):
        t = ts[i]
        J, L, S, u = vecs(t)
        ax.cla()
        ax.quiver(0, 0, 0, *J, color="#18202d", lw=2.5, arrow_length_ratio=0.08)
        ax.quiver(0, 0, 0, *L, color=POS, lw=2.2, arrow_length_ratio=0.1)
        ax.quiver(*L, *S, color=NEG, lw=2.2, arrow_length_ratio=0.15)
        Sp = np.dot(S, u) * u
        ax.plot([0, Sp[0]], [0, Sp[1]], [0, Sp[2]], "--", color=NEG, lw=1.5)
        ax.plot([0, 0], [0, 0], [-0.3, Jm + 0.4], ":", color="0.5")
        a = np.linspace(0, 2 * pi, 80)
        ax.plot(Jm * sJ * np.cos(a), Jm * sJ * np.sin(a), np.full_like(a, Jm * cJ), color="0.75", lw=0.8)
        ax.text(*(J * 1.08), "J"); ax.text(*(L * 1.1), "L", color=POS); ax.text(*(L + 0.55 * S + 0.08), "S", color=NEG)
        ax.text(0, 0, Jm + 0.45, "B", color="0.4")
        lim = 0.62 * (Jm + 0.6)
        ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(-0.3, 2 * lim - 0.3); ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off(); ax.view_init(elev=14, azim=-50)
        ax.set_title(rf"$l={l},\ j={fr(j)},\ m_j={fr(mj)}$")
        hist_t.append(t); hist_S.append(S[2])
        axz.cla()
        axz.plot(hist_t, hist_S, color=NEG, lw=1.4, label=r"$S_z(t)$ clásico")
        axz.axhline(np.mean(hist_S), color=NEG, ls=":", lw=1, label=rf"promedio acumulado = {np.mean(hist_S):.3f}")
        axz.axhline(Sz_proj, color="#18202d", ls="--", lw=1.4,
                    label=rf"proyección: $m_j\frac{{\langle J\cdot S\rangle}}{{j(j+1)}}={Sz_proj:.3f}$")
        axz.set_xlim(0, ts[-1]); axz.set_ylim(-1, 1)
        axz.set_xlabel("t"); axz.set_ylabel(r"$S_z$")
        axz.set_title(rf"$g_j={g:.4f}$: sólo sobrevive la componente de S a lo largo de J")
        axz.legend(fontsize=7.5, loc="lower right")
        return []

    ani = animation.FuncAnimation(fig, dibujar, frames=frames, interval=70)
    os.makedirs(OUT, exist_ok=True)
    ruta = os.path.join(OUT, "A2_proyeccion_precesion.gif")
    ani.save(ruta, writer=animation.PillowWriter(fps=15))
    plt.close(fig)
    print("  ->", ruta)


# =============================================================================
# CHEQUEOS NUMÉRICOS (los mismos valores de la guía)
# =============================================================================

def chequeos():
    print("Chequeos numéricos:")
    v = integral_tres_Y(2, 0, 1, 0, 1, 0).real
    print(f"  Zettili P7.7  <20|Y10|10> = {v:.6f}  (1/sqrt(5π) = {1/sqrt(5*pi):.6f})")
    v = integral_tres_Y(1, 1, 2, 2, 1, -1).real * sqrt(8 * pi / 15)
    print(f"  Zettili E7.18 <11|(x²-y²)/r²|1-1> = {v:.6f}  (−2/5)")
    v = integral_tres_Y(2, -1, 2, -2, 2, 1).real * sqrt(8 * pi / 15)
    print(f"  Zettili E7.25 <2-1|sin²θcos2φ|21> = {v:.6f}  (−2/7)")
    print(f"  CG <j2;j,−2|j,j−2> con j=3/2: {cg(1.5,1.5,2,-2,1.5,-0.5):.6f}  (sqrt(6/((j+1)(2j+3))) = {sqrt(6/(2.5*6)):.6f})")


# =============================================================================
TAREAS = {"T1": fig_T1_armonicos, "T2": fig_T2_clebsch_gordan, "T3": fig_T3_wigner_eckart,
          "T4": fig_T4_reglas_seleccion, "T5": fig_T5_rotaciones, "T6": fig_T6_zeeman,
          "T7": fig_T7_cuadrupolo, "T8": fig_T8_dipolo, "A1": anim_A1_rotacion, "A2": anim_A2_proyeccion}

if __name__ == "__main__":
    pedidas = sys.argv[1:] or list(TAREAS)
    chequeos()
    for k in pedidas:
        print(k, TAREAS[k].__name__)
        TAREAS[k]()
