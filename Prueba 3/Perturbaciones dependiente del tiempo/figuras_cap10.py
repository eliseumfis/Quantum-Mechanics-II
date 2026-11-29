"""Figuras para la teoría de perturbaciones dependientes del tiempo (Zettili cap. 10)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})

# 1) Factor sen^2(w t/2)/w^2 para varios tiempos
w = np.linspace(-6 * np.pi, 6 * np.pi, 4000)
fig, ax = plt.subplots(figsize=(6.4, 3.2))
for tt, col in ((2.0, "#1c4587"), (4.0, "#1e6e46"), (6.0, "#962828")):
    f = np.sin(w * tt / 2) ** 2 / np.where(w == 0, 1e-12, w) ** 2
    ax.plot(w, f, color=col, lw=1.5, label=f"$t={tt:g}$  (altura $t^2/4={tt**2/4:g}$)")
ax.set_xlabel(r"$\omega_{fi}$")
ax.set_ylabel(r"$\sin^2(\omega_{fi}t/2)/\omega_{fi}^2$")
ax.set_xticks([-4 * np.pi, -2 * np.pi, 0, 2 * np.pi, 4 * np.pi])
ax.set_xticklabels([r"$-4\pi$", r"$-2\pi$", "0", r"$2\pi$", r"$4\pi$"])
ax.legend(frameon=False, fontsize=9)
ax.set_title("Pico central: alto $\\propto t^2$, ancho $\\propto 1/t$, área $\\propto t$", fontsize=10)
fig.tight_layout()
fig.savefig(os.path.join(AQUI, "fig_sinc_constante.png"), dpi=200)

# 2) Perturbación armónica: dos resonancias en w_fi = -w y w_fi = +w
w0, tt = 8.0, 3.0
wf = np.linspace(-16, 16, 4000)
g = lambda d: np.sin(d * tt / 2) ** 2 / np.where(d == 0, 1e-12, d) ** 2
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.plot(wf, g(wf + w0), color="#962828", lw=1.5, label=r"emisión estimulada ($\omega_{fi}=-\omega$)")
ax.plot(wf, g(wf - w0), color="#1c4587", lw=1.5, label=r"absorción ($\omega_{fi}=+\omega$)")
ax.set_xlabel(r"$\omega_{fi}$")
ax.set_xticks([-w0, 0, w0])
ax.set_xticklabels([r"$-\omega$", "0", r"$+\omega$"])
ax.set_yticks([])
ax.legend(frameon=False, fontsize=9, loc="upper center")
fig.tight_layout()
fig.savefig(os.path.join(AQUI, "fig_armonica.png"), dpi=200)

# 3) Repentino vs adiabático: pozo infinito a -> 8a (Ejemplo 10.2), probabilidades |<phi'_n|phi_1>|^2
x = np.linspace(0, 1, 20001)
phi1 = np.sqrt(2) * np.sin(np.pi * x)
n = np.arange(1, 25)
P = [np.trapezoid(np.sqrt(2 / 8) * np.sin(k * np.pi * x / 8) * phi1, x) ** 2 for k in n]
fig, ax = plt.subplots(figsize=(6.4, 2.8))
ax.bar(n, P, color="#1c4587")
ax.set_xlabel(r"$n$ (nivel de la caja nueva de ancho $8a$)")
ax.set_ylabel(r"$P_{1\to n}$")
ax.set_title(r"Cambio repentino $a\to 8a$: máximo en $n=8$ ($P=1/8$); $\sum_n P_n=1$", fontsize=10)
fig.tight_layout()
fig.savefig(os.path.join(AQUI, "fig_repentino.png"), dpi=200)
print("suma P (n<=24):", sum(P))
