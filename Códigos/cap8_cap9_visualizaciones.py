"""
Visualizaciones — Capítulos 8 y 9 de Zettili
Quantum Mechanics: Concepts and Applications

Capítulo 8: Partículas Idénticas
Capítulo 9: Métodos de Aproximación para Estados Estacionarios

Requisitos: numpy, matplotlib
Ejecución: python cap8_cap9_visualizaciones.py
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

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
# CAPÍTULO 9 — MÉTODOS DE APROXIMACIÓN
# =============================================================================

def demo_9_1_perturbacion_no_degenerada():
    """
    Figura 9.1 — Teoría de perturbaciones no degeneradas.
    Pozo infinito con perturbación lineal V'(x) = λ·x.
    Compara niveles exactos (numéricos) con correcciones perturbativas.
    """
    L = 1.0
    hbar = 1.0
    m = 1.0
    lam = 0.5  # intensidad de perturbación (en unidades de E_1)

    x = np.linspace(0, L, 500)

    # Autoestados y autoenergías no perturbados
    def E_n_pert(n):
        return (n * np.pi * hbar) ** 2 / (2 * m * L ** 2)

    # Corrección de primer orden: E_n^(1) = <n|V'|n>
    # V'(x) = lam * E_1 * (x/L - 0.5)  (centrada para que <1|V'|1> = 0)
    E1 = E_n_pert(1)

    def V_pert(x_):
        return lam * E1 * (x_ / L - 0.5)

    def correccion_energia(n):
        integrand = (pozo_infinito_1d(n, x, L) ** 2) * V_pert(x)
        return np.trapezoid(integrand, x)

    # Corrección de segundo orden (aproximada por suma sobre otros estados)
    def correccion_segundo_orden(n, n_max=50):
        delta_E = 0.0
        En = E_n_pert(n)
        for k in range(1, n_max + 1):
            if k == n:
                continue
            Ek = E_n_pert(k)
            integrand = pozo_infinito_1d(n, x, L) * V_pert(x) * pozo_infinito_1d(k, x, L)
            vk = np.trapezoid(integrand, x)
            delta_E += vk ** 2 / (En - Ek)
        return delta_E

    n_max_plot = 6
    ns = np.arange(1, n_max_plot + 1)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    fig.suptitle("Cap. 9 — Perturbación no degenerada: pozo infinito + V'(x) = λ·(x/L − ½)·E₁", fontsize=12)

    # Panel izquierdo: niveles de energía
    ax = axes[0]
    E0 = np.array([E_n_pert(n) for n in ns])
    E1_corr = np.array([correccion_energia(n) for n in ns])
    E2_corr = np.array([correccion_segundo_orden(n) for n in ns])

    E_exact_approx = E0 + E1_corr + E2_corr

    width = 0.25
    ax.bar(ns - width, E0 / E1, width, label="E⁽⁰⁾ (no perturbado)", color="C0", alpha=0.7)
    ax.bar(ns, (E0 + E1_corr) / E1, width, label="+ 1er orden", color="C1", alpha=0.7)
    ax.bar(ns + width, E_exact_approx / E1, width, label="+ 2do orden", color="C2", alpha=0.7)
    ax.set_xlabel("n")
    ax.set_ylabel("E / E₁")
    ax.set_title("Niveles de energía")
    ax.set_xticks(ns)
    ax.legend(fontsize=8)

    # Panel derecho: función de onda corregida del estadoground state
    ax = axes[1]
    psi_0 = pozo_infinito_1d(1, x, L)
    psi_corr = np.zeros_like(x)
    n_max_corr = 20
    V_matrix = np.zeros((n_max_corr + 1, n_max_corr + 1))
    for n in range(1, n_max_corr + 1):
        for k in range(1, n_max_corr + 1):
            integrand = pozo_infinito_1d(n, x, L) * V_pert(x) * pozo_infinito_1d(k, x, L)
            V_matrix[n, k] = np.trapezoid(integrand, x)

    E1_base = E_n_pert(1)
    for k in range(2, n_max_corr + 1):
        Ek = E_n_pert(k)
        c_k = V_matrix[1, k] / (E1_base - Ek)
        psi_corr += c_k * pozo_infinito_1d(k, x, L)

    psi_total = psi_0 + psi_corr
    norm = np.sqrt(np.trapezoid(psi_total ** 2, x))
    psi_total /= norm

    ax.plot(x, psi_0, "C0", linewidth=1.8, label="ψ₀ (no perturbado)")
    ax.plot(x, psi_total, "C3", linewidth=1.8, label="ψ₀ (corregido)")
    ax.fill_between(x, psi_0 ** 2, alpha=0.1, color="C0")
    ax.fill_between(x, psi_total ** 2, alpha=0.1, color="C3")
    ax.set_xlabel("x / L")
    ax.set_ylabel("ψ(x)")
    ax.set_title("Estadoground state corregido")
    ax.legend(fontsize=8)
    ax.set_xlim(0, L)

    fig.tight_layout()
    return fig


def demo_9_2_perturbacion_degenerada():
    """
    Figura 9.2 — Teoría de perturbaciones degeneradas.
    Pozo infinito 2D cuadrado: niveles degenerados (n_x, n_y) con n_x² + n_y² = mismo valor.
    Perturbación que rompe la degeneración.
    """
    L = 1.0
    hbar = 1.0
    m = 1.0

    # Estados degenerados con E ∝ n_x² + n_y² = 5: (1,2) y (2,1)
    E0 = (np.pi * hbar / L) ** 2 / (2 * m)  # E_1 en unidades donde E_1 = π²/(2mL²)

    N = 300
    x = np.linspace(0, L, N)
    y = np.linspace(0, L, N)
    X, Y = np.meshgrid(x, y)

    psi_12 = pozo_infinito_1d(1, X, L) * pozo_infinito_1d(2, Y, L)
    psi_21 = pozo_infinito_1d(2, X, L) * pozo_infinito_1d(1, Y, L)

    # Perturbación: V'(x,y) = V₀·x·y (rompe degeneración)
    V0 = 2.0 * E0

    def V_pert_2d(x_, y_):
        return V0 * (x_ / L) * (y_ / L)

    # Elementos de matriz en base {|1,2>, |2,1>}
    V_11 = np.trapezoid(np.trapezoid(np.abs(psi_12) ** 2 * V_pert_2d(X, Y), x, axis=1), y)
    V_22 = np.trapezoid(np.trapezoid(np.abs(psi_21) ** 2 * V_pert_2d(X, Y), x, axis=1), y)
    V_12 = np.trapezoid(np.trapezoid(psi_12 * psi_21 * V_pert_2d(X, Y), x, axis=1), y)

    V_matrix = np.array([[V_11, V_12], [V_12, V_22]])
    eigvals, eigvecs = np.linalg.eigh(V_matrix)

    E_plus = 5 * E0 + eigvals[1]
    E_minus = 5 * E0 + eigvals[0]

    # Autoestados de la matriz de perturbación
    psi_plus = eigvecs[0, 0] * psi_12 + eigvecs[1, 0] * psi_21
    psi_minus = eigvecs[0, 1] * psi_12 + eigvecs[1, 1] * psi_21

    fig = plt.figure(figsize=(11, 8))
    gs = GridSpec(2, 3, figure=fig, hspace=0.35, wspace=0.3)
    fig.suptitle("Cap. 9 — Perturbación degenerada: pozo 2D cuadrado, degeneración nₓ²+nᵧ²=5", fontsize=12)

    # Estados sin perturbar
    ax = fig.add_subplot(gs[0, 0])
    ax.pcolormesh(X, Y, psi_12 ** 2, cmap="Blues")
    ax.set_title("|ψ₁₂|²  (E = 5E₁)")
    ax.set_xlabel("x/L")
    ax.set_ylabel("y/L")
    ax.set_aspect("equal")

    ax = fig.add_subplot(gs[0, 1])
    ax.pcolormesh(X, Y, psi_21 ** 2, cmap="Reds")
    ax.set_title("|ψ₂₁|²  (E = 5E₁)")
    ax.set_xlabel("x/L")
    ax.set_ylabel("y/L")
    ax.set_aspect("equal")

    # Niveles de energía
    ax = fig.add_subplot(gs[0, 2])
    ax.barh(1, E_plus / E0, height=0.4, color="C2", label=f"E₊ = {E_plus/E0:.3f} E₁")
    ax.barh(0, E_minus / E0, height=0.4, color="C3", label=f"E₋ = {E_minus/E0:.3f} E₁")
    ax.axvline(5, color="gray", linestyle="--", linewidth=0.8, label="Degenerado (5E₁)")
    ax.set_xlabel("E / E₁")
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["E₋", "E₊"])
    ax.set_title("Niveles (con perturbación)")
    ax.legend(fontsize=8)

    # Autoestados perturbados
    ax = fig.add_subplot(gs[1, 0])
    ax.pcolormesh(X, Y, psi_plus ** 2, cmap="Greens")
    ax.set_title("|ψ₊|² (autoestado)")
    ax.set_xlabel("x/L")
    ax.set_ylabel("y/L")
    ax.set_aspect("equal")

    ax = fig.add_subplot(gs[1, 1])
    ax.pcolormesh(X, Y, psi_minus ** 2, cmap="Purples")
    ax.set_title("|ψ₋|² (autoestado)")
    ax.set_xlabel("x/L")
    ax.set_ylabel("y/L")
    ax.set_aspect("equal")

    # Diagrama esquemático
    ax = fig.add_subplot(gs[1, 2])
    levels = [1, 2, 4, 5, 8, 9, 10]
    for i, lev in enumerate(levels):
        if lev == 5:
            ax.barh(i, 0.4, left=-0.2, height=0.3, color="C1", alpha=0.7)
            ax.barh(i, 0.4, left=0.2, height=0.3, color="C1", alpha=0.7)
            ax.annotate("Degenerado\n(rompido por V')", xy=(0.5, i), fontsize=7, color="C1")
        else:
            ax.barh(i, 0.8, left=-0.4, height=0.3, color="steelblue", alpha=0.5)
        ax.text(-0.7, i, f"{lev}E₁", fontsize=8, va="center")
    ax.set_xlim(-1, 1.5)
    ax.set_ylim(-0.5, len(levels) - 0.5)
    ax.set_title("Esquema de niveles")
    ax.axis("off")

    return fig


def demo_9_3_variacional():
    """
    Figura 9.3 — Método variacional.
    Estimación de la energíaground state del pozo asimétrico
    V(x) = 0 para x>0, V(x) = ∞ para x<0, y potencial armónico V(x) = ½mω²x².
    (Oscilador armónico en semiespacio, con función de prueba gaussiana).
    """
    # Oscilador armónico: E₀ = ½ℏω (exacto)
    # Función de prueba: ψ_trial(x) = (2α/π)^(1/4) exp(-α x²), x > 0
    # Energía variacional como función de α

    hbar = 1.0
    m = 1.0
    omega = 1.0

    alpha_vals = np.linspace(0.1, 5.0, 300)
    E_trial = np.zeros_like(alpha_vals)

    for i, alpha in enumerate(alpha_vals):
        # <T> = ℏ²α/(2m) * (2 - 4/√π * √α * ... )  — simplificado
        # Usamos integración numérica
        x = np.linspace(0, 8, 2000)
        norm = (2 * alpha / np.pi) ** 0.25
        psi = norm * np.exp(-alpha * x ** 2)
        psi[0] = psi[1]  # evitar issues en x=0

        # Derivada numérica para <T>
        dx = x[1] - x[0]
        dpsi = np.gradient(psi, dx)
        T_integrand = -0.5 * hbar ** 2 / m * psi * dpsi
        T = np.trapezoid(T_integrand, x)

        # <V> = ½mω²<x²>
        V_integrand = 0.5 * m * omega ** 2 * x ** 2 * psi ** 2
        V = np.trapezoid(V_integrand, x)

        E_trial[i] = T + V

    E_exact = 0.5 * hbar * omega
    idx_min = np.argmin(E_trial)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    fig.suptitle("Cap. 9 — Método variacional: oscilador armónico (semi-espacio, x > 0)", fontsize=12)

    # Panel izquierdo: E(α)
    ax = axes[0]
    ax.plot(alpha_vals, E_trial, "C0", linewidth=2)
    ax.axhline(E_exact, color="C3", linestyle="--", linewidth=1.5, label=f"E₀ exacto = {E_exact:.3f}")
    ax.axvline(alpha_vals[idx_min], color="gray", linestyle=":", linewidth=1)
    ax.plot(alpha_vals[idx_min], E_trial[idx_min], "ro", markersize=8,
            label=f"α óptimo = {alpha_vals[idx_min]:.3f}\nE ≈ {E_trial[idx_min]:.4f}")
    ax.set_xlabel("α (parámetro variacional)")
    ax.set_ylabel("E(α) / (ℏω)")
    ax.set_title("Energía vs. parámetro variacional")
    ax.legend(fontsize=8)

    # Panel derecho: ψ óptima
    ax = axes[1]
    x = np.linspace(-3, 5, 1000)
    alpha_opt = alpha_vals[idx_min]
    psi_opt = np.where(x > 0, (2 * alpha_opt / np.pi) ** 0.25 * np.exp(-alpha_opt * x ** 2), 0)

    # Estadoground state exacto del oscilador armónico (referencia)
    psi_exact = np.where(x > 0, (m * omega / (np.pi * hbar)) ** 0.25 * np.exp(-m * omega * x ** 2 / (2 * hbar)), 0)

    ax.plot(x, psi_opt, "C0", linewidth=2, label="ψ variacional")
    ax.plot(x, psi_exact, "C3--", linewidth=1.5, label="ψ exacto (HO)")
    ax.fill_between(x, psi_opt ** 2, alpha=0.1, color="C0")
    ax.set_xlabel("x / x₀")
    ax.set_ylabel("ψ(x)")
    ax.set_title("Función de ondaground state")
    ax.legend(fontsize=8)
    ax.set_xlim(-1, 4)

    fig.tight_layout()
    return fig


def demo_9_4_wkb():
    """
    Figura 9.4 — Aproximación WKB.
    Comparación de la solución exacta con WKB para el pozo infinito asimétrico
    (pozo de pozo triangular: V(x) = Fx para 0 < x < a, V = ∞ otherwise).
    """
    hbar = 1.0
    m = 1.0
    F = 2.0  # fuerza del campo
    a = 3.0  # ancho del pozo

    x = np.linspace(0, a, 500)

    # Energías WKB para pozo triangular (Airy function zeros)
    # E_n ≈ (3πℏF/2√(2m))^{2/3} (a_n)^(2/3), donde a_n son ceros de Airy
    from scipy.special import ai_zeros
    a_n_neg, _, _, _ = ai_zeros(20)
    a_n = -a_n_neg  # valores positivos de los ceros de Airy

    E_WKB = []
    for n in range(1, 11):
        En = (3 * np.pi * hbar * F * (n - 0.25) / (2 * np.sqrt(2 * m))) ** (2 / 3)
        E_WKB.append(En)
    E_WKB = np.array(E_WKB)

    # Solución "exacta" (numérica por disparo)
    from scipy.integrate import solve_ivp

    def shoot(E_val, x_eval):
        """Disparo para encontrar la función de onda."""
        def schrodinger(t, y):
            psi, dpsi = y
            d2psi = 2 * m / hbar ** 2 * (Fx(t) - E_val) * psi
            return [dpsi, d2psi]

        def Fx(t):
            return F * t

        sol = solve_ivp(schrodinger, [0, a], [0, 1e-5], t_eval=x_eval, method="RK45", rtol=1e-8)
        return sol.y[0]

    # Para las primeras energías, graficar WKB vs exacto
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    fig.suptitle("Cap. 9 — Aproximación WKB: pozo triangular V(x) = Fx", fontsize=12)

    # Panel 0: Niveles de energía
    ax = axes[0, 0]
    n_levels = min(8, len(E_WKB))
    for n in range(n_levels):
        ax.barh(n, E_WKB[n], height=0.4, color=f"C{n % 10}", alpha=0.7)
        ax.text(E_WKB[n] + 0.05, n, f"E{n+1} = {E_WKB[n]:.3f}", fontsize=7, va="center")
    ax.set_xlabel("E")
    ax.set_ylabel("n")
    ax.set_title("Energías WKB")

    # Panel 1: Potencial y regiones clásicas
    ax = axes[0, 1]
    V = F * x
    ax.fill_between(x, 0, V, alpha=0.15, color="C0")
    ax.plot(x, V, "C0", linewidth=1.5, label="V(x) = Fx")
    colors = ["C1", "C2", "C3", "C4"]
    for n in range(min(4, n_levels)):
        ax.axhline(E_WKB[n], color=colors[n], linestyle="--", linewidth=1, alpha=0.7)
        # Puntos clásicos de retorno
        x_turn = E_WKB[n] / F
        ax.plot(x_turn, E_WKB[n], "o", color=colors[n], markersize=5)
    ax.set_xlabel("x")
    ax.set_ylabel("V(x)")
    ax.set_title("Potencial y niveles")
    ax.legend(fontsize=8)

    # Panel 2: Función de onda WKB para n=1,2
    ax = axes[1, 0]
    for n in range(min(3, n_levels)):
        En = E_WKB[n]
        x_turn = En / F
        x_plot = np.linspace(0.01, x_turn - 0.01, 300)
        # WKB: ψ ∝ 1/√p · sin(∫p dx + φ)
        # Para V = Fx: p(x) = √(2m(E - Fx))
        p = np.sqrt(2 * m * np.maximum(En - F * x_plot, 0))
        p = np.maximum(p, 1e-10)
        # Integral de momento
        S = np.cumsum(p) * (x_plot[1] - x_plot[0])
        psi_wkb = (1.0 / np.sqrt(p)) * np.sin(S + np.pi / 4)
        psi_wkb /= np.sqrt(np.trapezoid(psi_wkb ** 2, x_plot))  # normalizar
        ax.plot(x_plot, psi_wkb + n * 3, color=colors[n], linewidth=1.2, label=f"n={n+1}")
    ax.set_xlabel("x")
    ax.set_ylabel("ψ(x) + offset")
    ax.set_title("Funciones de onda WKB")
    ax.legend(fontsize=8)

    # Panel 3: Error relativo de las energías
    ax = axes[1, 1]
    n_arr = np.arange(1, n_levels + 1)
    # Energías "exactas" del pozo triangular (raíces de Airy)
    # E_n ≈ (F² ℏ² / 2m)^{1/3} a_n, donde a_n son ceros de Airy
    prefactor = (F ** 2 * hbar ** 2 / (2 * m)) ** (1 / 3)
    E_exact_airy = prefactor * a_n[:n_levels]

    error = np.abs((E_WKB[:n_levels] - E_exact_airy) / E_exact_airy) * 100
    ax.bar(n_arr, error, color="C5", alpha=0.7)
    ax.set_xlabel("n")
    ax.set_ylabel("Error relativo (%)")
    ax.set_title("Precisión WKB vs. raíces de Airy")
    ax.set_xticks(n_arr)

    fig.tight_layout()
    return fig


def demo_9_5_tunnel_wkb():
    """
    Figura 9.5 — Túnel cuántico con WKB.
    Coeficiente de transmisión T(E) para una barrera triangular.
    """
    hbar = 1.0
    m = 1.0
    V0 = 5.0  # altura de la barrera
    a = 2.0   # ancho de la barrera

    E = np.linspace(0.1, V0 - 0.01, 500)

    # Barrera triangular: V(x) = V0(1 - x/a) para 0 < x < a
    # WKB: T ≈ exp(-2 ∫|p| dx / ℏ)
    T_wkb = np.zeros_like(E)
    for i, Ei in enumerate(E):
        # Punto clásico de retorno: Ei = V0(1 - x/a) → x = a(1 - Ei/V0)
        x_turn = a * (1 - Ei / V0)
        x_int = np.linspace(0, x_turn, 200)
        p = np.sqrt(2 * m * np.maximum(V0 * (1 - x_int / a) - Ei, 0))
        integral = np.trapezoid(p, x_int)
        T_wkb[i] = np.exp(-2 * integral / hbar)

    # Para E > V0 (transmisión clásica + oscilaciones cuánticas)
    E_above = np.linspace(V0 + 0.01, V0 + 3.0, 300)
    T_above = np.zeros_like(E_above)
    for i, Ei in enumerate(E_above):
        x_int = np.linspace(0, a, 200)
        p = np.sqrt(2 * m * np.maximum(Ei - V0 * (1 - x_int / a), 0))
        integral = np.trapezoid(p, x_int)
        # Fórmula de transmisión para E > V (oscilatoria)
        theta = integral / hbar
        T_above[i] = 1.0 / (1.0 + (V0 ** 2 / (4 * Ei * (Ei - V0))) * np.sin(theta) ** 2)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    fig.suptitle("Cap. 9 — Túnel cuántico: barrera triangular V(x) = V₀(1 − x/a)", fontsize=12)

    # Panel izquierdo: T(E)
    ax = axes[0]
    ax.semilogy(E / V0, T_wkb, "C0", linewidth=2, label="WKB (E < V₀)")
    ax.semilogy(E_above / V0, T_above, "C3", linewidth=2, label="Exacto (E > V₀)")
    ax.axvline(1.0, color="gray", linestyle="--", linewidth=0.8, alpha=0.5)
    ax.set_xlabel("E / V₀")
    ax.set_ylabel("T(E)")
    ax.set_title("Coeficiente de transmisión")
    ax.set_ylim(1e-8, 1.5)
    ax.legend(fontsize=8)
    ax.text(0.5, 1e-1, "Región\nde túnel", fontsize=9, ha="center", color="gray")
    ax.text(1.3, 0.5, "Región\nclásica", fontsize=9, ha="center", color="gray")

    # Panel derecho: barrera y función de onda esquemática
    ax = axes[1]
    x_plot = np.linspace(-1, a + 1, 500)
    V_plot = np.where((x_plot >= 0) & (x_plot <= a), V0 * (1 - x_plot / a), 0)
    ax.fill_between(x_plot, 0, V_plot, alpha=0.2, color="C0")
    ax.plot(x_plot, V_plot, "C0", linewidth=1.5)

    # Función de onda esquemática
    E_ex = 0.4 * V0
    x_left = np.linspace(-1, 0, 100)
    psi_left = 0.8 * np.sin(8 * x_left + 1)
    x_barrier = np.linspace(0, a, 200)
    decay = np.exp(-3 * x_barrier)
    psi_barrier = 0.8 * decay * np.sin(8 * a * 0.3 + 1)
    x_right = np.linspace(a, a + 1, 100)
    psi_right = 0.8 * 0.15 * np.sin(8 * (x_right - a) + 1)

    ax.plot(x_left, psi_left + E_ex / V0, "C3", linewidth=1.5)
    ax.plot(x_barrier, psi_barrier + E_ex / V0, "C3", linewidth=1.5)
    ax.plot(x_right, psi_right + E_ex / V0, "C3", linewidth=1.5, label="ψ (esquemática)")
    ax.axhline(E_ex / V0, color="C1", linestyle="--", linewidth=0.8)
    ax.text(-0.8, E_ex / V0 + 0.05, f"E = {E_ex/V0:.1f}V₀", fontsize=8, color="C1")

    ax.set_xlabel("x / a")
    ax.set_ylabel("V(x) / V₀")
    ax.set_title("Barrera triangular y túnel")
    ax.set_ylim(-0.3, 1.3)
    ax.legend(fontsize=8)

    fig.tight_layout()
    return fig


# =============================================================================
# EJECUCIÓN PRINCIPAL
# =============================================================================

if __name__ == "__main__":
    print("Generando visualizaciones de los Capítulos 8 y 9 de Zettili...")
    print("=" * 60)

    figuras = [
        ("8.1 — Autoestados del pozo infinito", demo_8_1_onda_particulas_distinguidas),
        ("8.2 — Fermiones vs Bosones", demo_8_2_fermiones_vs_bosones),
        ("8.3 — Determinante de Slater", demo_8_3_slater_determinant),
        ("8.4 — N fermiones en pozo infinito", demo_8_4_n_fermiones_pozo),
        ("9.1 — Perturbación no degenerada", demo_9_1_perturbacion_no_degenerada),
        ("9.2 — Perturbación degenerada", demo_9_2_perturbacion_degenerada),
        ("9.3 — Método variacional", demo_9_3_variacional),
        ("9.4 — Aproximación WKB", demo_9_4_wkb),
        ("9.5 — Túnel cuántico WKB", demo_9_5_tunnel_wkb),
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
