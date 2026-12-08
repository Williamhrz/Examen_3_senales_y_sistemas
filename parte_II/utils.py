"""Utilidades compartidas para la Parte II del taller."""
import numpy as np
import matplotlib.pyplot as plt


def plot_pz_continuous(poles, zeros, title="Diagrama polo-cero"):
    fig, ax = plt.subplots(figsize=(6, 6))
    # Ejes
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    # Semiplano izquierdo sombreado (estable)
    ax.axvspan(-10, 0, alpha=0.05, color="green")
    zeros = np.atleast_1d(zeros)
    poles = np.atleast_1d(poles)
    ax.scatter(zeros.real, zeros.imag, marker="o", s=80, facecolors="none",
               edgecolors="b", label="Ceros", zorder=3)
    ax.scatter(poles.real, poles.imag, marker="x", s=80, color="r",
               label="Polos", zorder=3)
    ax.set_title(title)
    ax.set_xlabel("Re(s)")
    ax.set_ylabel("Im(s)")
    ax.grid(True, ls=":")
    ax.legend()
    ax.set_aspect("equal", adjustable="datalim")
    return fig, ax


def plot_pz_discrete(poles, zeros, title="Diagrama polo-cero (plano Z)"):
    fig, ax = plt.subplots(figsize=(6, 6))
    # Circulo unitario
    theta = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(theta), np.sin(theta), "k--", lw=1, label="Circulo unitario")
    ax.axhline(0, color="k", lw=0.5)
    ax.axvline(0, color="k", lw=0.5)
    zeros = np.atleast_1d(zeros)
    poles = np.atleast_1d(poles)
    ax.scatter(zeros.real, zeros.imag, marker="o", s=80, facecolors="none",
               edgecolors="b", label="Ceros", zorder=3)
    ax.scatter(poles.real, poles.imag, marker="x", s=80, color="r",
               label="Polos", zorder=3)
    ax.set_title(title)
    ax.set_xlabel("Re(z)")
    ax.set_ylabel("Im(z)")
    ax.grid(True, ls=":")
    ax.legend()
    ax.set_aspect("equal", adjustable="datalim")
    lim = max(1.5, np.max(np.abs(np.concatenate([poles, zeros])))+0.3)
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    return fig, ax


def save(fig, name):
    fig.savefig(f"figuras/{name}", dpi=120, bbox_inches="tight")
    print(f"  -> figura guardada: figuras/{name}")
