"""
Visualizaciones — Capítulo 8 de Zettili
Quantum Mechanics: Concepts and Applications

Capítulo 8: Partículas Idénticas

Requisitos: numpy, matplotlib
Ejecución: python cap8_visualizaciones.py
"""

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    "figure.dpi": 120,
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
})

# =============================================================================
# CAPÍTULO 8 — PARTÍCULAS IDÉNTICAS
# =============================================================================

def pozo_infinito_1d(n, x, L=1.0):
    """Autoestados del pozo infinito 1D: ψ_n(x) = sqrt(2/L) sin(nπx/L)"""
    return np.sqrt(2.0 / L) * np.sin(n * np.pi * x / L)


def demo_8_1_onda_particulas_distinguidas():
    """
    Figura 8.1 — Funciones de onda individuales para 2 partículas
    distinguibles en un pozo infinito de largo L.
    Muestra los primeros 3 estados n = 1, 2, 3.
    """
    L = 1.0
    x = np.linspace(0, L, 500)
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.2), sharey=True)
    fig.suptitle("Cap. 8 — Autoestados del pozo infinito 1D", fontsize=12, y=1.02)

    for i, n in enumerate([1, 2, 3]):
        ax = axes[i]
        psi = pozo_infinito_1d(n, x, L)
        ax.plot(x, psi, "C0", linewidth=1.8)
        ax.fill_between(x, psi, alpha=0.15, color="C0")
        ax.axhline(0, color="gray", linewidth=0.5)
        ax.set_title(f"n = {n}")
        ax.set_xlabel("x / L")
        if i == 0:
            ax.set_ylabel("ψₙ(x)")
        ax.set_xlim(0, L)

    fig.tight_layout()
    return fig


def demo_8_2_fermiones_vs_bosones():
    """
    Figura 8.2 — Densidad de probabilidad conjunta |ψ(x₁, x₂)|²
    para dos partículas idénticas (no interaccionantes) en pozo infinito.

    Fermiones (antisimétrico): ψ ∝ sin(πx₁/L)sin(2πx₂/L) - sin(2πx₁/L)sin(πx₂/L)
    Bosones (simétrico):      ψ ∝ sin(πx₁/L)sin(2πx₂/L) + sin(2πx₁/L)sin(πx₂/L)
    """
    L = 1.0
    N = 200
    x1 = np.linspace(0, L, N)
    x2 = np.linspace(0, L, N)
    X1, X2 = np.meshgrid(x1, x2)

    psi1 = pozo_infinito_1d(1, X1, L) * pozo_infinito_1d(2, X2, L)
    psi2 = pozo_infinito_1d(2, X1, L) * pozo_infinito_1d(1, X2, L)

    psi_fermion = (psi1 - psi2) / np.sqrt(2)
    psi_boson = (psi1 + psi2) / np.sqrt(2)

    prob_fermion = psi_fermion**2
    prob_boson = psi_boson**2

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    fig.suptitle("Cap. 8 — Densidad de probabilidad |ψ(x₁, x₂)|²  [2 partículas, n=1 y n=2]", fontsize=12)

    vmax = max(prob_fermion.max(), prob_boson.max())

    im0 = axes[0].pcolormesh(X1, X2, prob_fermion, cmap="inferno", vmin=0, vmax=vmax)
    axes[0].set_title("Fermiones (antisimétrico)")
    axes[0].set_xlabel("x₁ / L")
    axes[0].set_ylabel("x₂ / L")
    axes[0].set_aspect("equal")

    im1 = axes[1].pcolormesh(X1, X2, prob_boson, cmap="inferno", vmin=0, vmax=vmax)
    axes[1].set_title("Bosones (simétrico)")
    axes[1].set_xlabel("x₁ / L")
    axes[1].set_ylabel("x₂ / L")
    axes[1].set_aspect("equal")

    fig.colorbar(im1, ax=axes, shrink=0.85, label="|ψ|²")

    for ax in axes:
        ax.plot([0, L], [0, L], "--", color="cyan", linewidth=0.8, alpha=0.5, label="x₁ = x₂")
        ax.legend(loc="upper left", fontsize=8)

    fig.tight_layout()
    return fig


def demo_8_3_slater_determinant():
    """
    Figura 8.3 — Determinante de Slater para 2 fermiones en pozo infinito.
    Muestra la función de onda antisimétrica ψ(x₁, x₂) y su cuadrado.
    """
    L = 1.0
    N = 300
    x1 = np.linspace(0, L, N)
    x2 = np.linspace(0, L, N)
    X1, X2 = np.meshgrid(x1, x2)

    psi = (pozo_infinito_1d(1, X1, L) * pozo_infinito_1d(2, X2, L)
           - pozo_infinito_1d(2, X1, L) * pozo_infinito_1d(1, X2, L)) / np.sqrt(2)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    fig.suptitle("Cap. 8 — Determinante de Slater (2 fermiones, n₁=1, n₂=2)", fontsize=12)

    v = np.max(np.abs(psi))
    im0 = axes[0].pcolormesh(X1, X2, psi, cmap="RdBu_r", vmin=-v, vmax=v)
    axes[0].set_title("ψ(x₁, x₂)")
    axes[0].set_xlabel("x₁ / L")
    axes[0].set_ylabel("x₂ / L")
    axes[0].set_aspect("equal")

    im1 = axes[1].pcolormesh(X1, X2, psi**2, cmap="inferno")
    axes[1].set_title("|ψ(x₁, x₂)|²")
    axes[1].set_xlabel("x₁ / L")
    axes[1].set_ylabel("x₂ / L")
    axes[1].set_aspect("equal")

    fig.colorbar(im0, ax=axes[0], shrink=0.8, label="ψ")
    fig.colorbar(im1, ax=axes[1], shrink=0.8, label="|ψ|²")

    for ax in axes:
        ax.plot([0, L], [0, L], "--", color="lime", linewidth=0.8, alpha=0.7)

    fig.tight_layout()
    return fig


def demo_8_4_n_fermiones_pozo():
    """
    Figura 8.4 — Densidad de probabilidad total ρ(x) para N fermiones
    no interaccionantes en un pozo infinito 1D (principio de exclusión).
    """
    L = 1.0
    x = np.linspace(0, L, 500)

    fig, axes = plt.subplots(2, 2, figsize=(9, 7))
    fig.suptitle("Cap. 8 — Densidad de probabilidad para N fermiones en pozo infinito", fontsize=12)

    for ax, N in zip(axes.flat, [1, 2, 3, 4]):
        rho = np.zeros_like(x)
        for n in range(1, N + 1):
            rho += pozo_infinito_1d(n, x, L) ** 2
        rho /= N  # densidad normalizada por partícula

        ax.plot(x, rho, "C0", linewidth=1.8)
        ax.fill_between(x, rho, alpha=0.15, color="C0")
        ax.set_title(f"N = {N} fermione{'s' if N > 1 else ''}")
        ax.set_xlabel("x / L")
        ax.set_ylabel("ρ(x) / N")
        ax.set_xlim(0, L)
        ax.axhline(1.0 / L, color="gray", linestyle="--", linewidth=0.8, alpha=0.6,
                   label="Clásico (uniforme)")
        ax.legend(fontsize=8)

    fig.tight_layout()
    return fig


# =============================================================================
# EJECUCIÓN PRINCIPAL
# =============================================================================

if __name__ == "__main__":
    print("Generando visualizaciones del Capítulo 8 de Zettili...")
    print("=" * 60)

    figuras = [
        ("8.1 — Autoestados del pozo infinito", demo_8_1_onda_particulas_distinguidas),
        ("8.2 — Fermiones vs Bosones", demo_8_2_fermiones_vs_bosones),
        ("8.3 — Determinante de Slater", demo_8_3_slater_determinant),
        ("8.4 — N fermiones en pozo infinito", demo_8_4_n_fermiones_pozo),
    ]

    for titulo, demo_func in figuras:
        print(f"  -> {titulo}")
        try:
            fig = demo_func()
            filename = titulo.split("—")[0].strip().replace(".", "_").replace(" ", "_")
            fig.savefig(f"{filename}.png", dpi=150, bbox_inches="tight")
            plt.close(fig)
        except Exception as e:
            print(f"    [!] Error: {e}")

    print("=" * 60)
    print("Listo. Archivos .png guardados en el directorio de ejecución.")
