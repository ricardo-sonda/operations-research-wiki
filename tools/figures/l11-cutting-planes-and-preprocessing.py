#!/usr/bin/env python3
"""Figures for Chapter 11 (cutting planes and preprocessing), redrawn as SVG into wiki/assets/.

Run: ../.venv/bin/python -I tools/figures/l11-cutting-planes-and-preprocessing.py
Style copied from make_figures.py. Every number was re-solved exactly (fractions,
integer-point enumeration, dual simplex) before drawing.
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "wiki", "assets")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({
    "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
    "svg.fonttype": "none", "figure.facecolor": "white", "axes.facecolor": "white",
})
BLUE, RED, GREEN, ORANGE, GREY, PURPLE = "#2f6db5", "#c0392b", "#2e8b57", "#d4801f", "#7f7f7f", "#7d3c98"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), format="svg", bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def axes_setup(ax, xmax, ymax):
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.set_xlabel("x₁")
    ax.set_ylabel("x₂")
    ax.set_xticks(range(0, int(xmax) + 1))
    ax.set_yticks(range(0, int(ymax) + 1))
    ax.grid(color="#dddddd", lw=0.6)


def integer_points(ax, feasible, xmax, ymax, ms=4.5):
    for i in range(int(xmax) + 1):
        for j in range(int(ymax) + 1):
            if feasible(i, j):
                ax.plot(i, j, "o", color="black", ms=ms, zorder=5)


# ---- The course example [W78 p37-55]: max 2x1 + x2, 3x1 - 5x2 <= 0, 3x1 + 5x2 <= 15, x integer >= 0
def slides_feasible(x1, x2):
    return 3 * x1 - 5 * x2 <= 0 and 3 * x1 + 5 * x2 <= 15


def slides_base(ax, xmax=4.2, ymax=3.8):
    ax.fill([0, 2.5, 0], [0, 1.5, 3], color=ORANGE, alpha=0.18, zorder=1)
    x = np.linspace(0, xmax, 200)
    ax.plot(x, 0.6 * x, color=BLUE, lw=1.4)
    ax.plot(x, (15 - 3 * x) / 5, color=PURPLE, lw=1.4)
    ax.text(3.0, 1.95, "3x₁ − 5x₂ = 0", color=BLUE, fontsize=9)
    ax.text(2.75, 0.45, "3x₁ + 5x₂ = 15", color=PURPLE, fontsize=9)
    integer_points(ax, slides_feasible, xmax, ymax)
    axes_setup(ax, xmax, ymax)


def hull_and_cut():
    """Redraws W78 p38: LP region, integer points, convex hull, the cut 3x1 - 4x2 <= 1."""
    fig, ax = plt.subplots(figsize=(5.6, 4.8))
    slides_base(ax)
    ax.fill([0, 1, 1, 0], [0, 1, 2, 3], color=BLUE, alpha=0.25, zorder=2)
    ax.text(0.2, 1.55, "conv(X_I)", color=BLUE, fontsize=9.5)
    x = np.linspace(0, 4.2, 200)
    ax.plot(x, (3 * x - 1) / 4, color=GREEN, lw=1.8, ls="--", zorder=3)
    ax.text(2.95, 3.0, "cut 3x₁ − 4x₂ = 1", color=GREEN, fontsize=9)
    ax.plot(2.5, 1.5, "o", mfc="white", mec=RED, mew=1.8, ms=9, zorder=6)
    ax.text(2.6, 1.15, "LP optimum (2.5, 1.5)", color=RED, fontsize=9)
    ax.plot(1, 2, "o", color=GREEN, ms=9, zorder=6)
    ax.text(1.1, 2.15, "integer optimum (1, 2)", color=GREEN, fontsize=9)
    save(fig, "l11-hull-and-cut.svg")


def cutting_plane_run():
    """Redraws W78 p48-55: the three cuts x1 <= 2, x1 + x2 <= 3, x1 <= 1 and the LP optimum after each."""
    fig, ax = plt.subplots(figsize=(5.6, 4.8))
    slides_base(ax)
    ax.axvline(2, color=GREEN, lw=1.6, ls="--", zorder=3)
    ax.text(2.05, 3.45, "cut 1: x₁ ≤ 2", color=GREEN, fontsize=9)
    x = np.linspace(0, 4.2, 200)
    ax.plot(x, 3 - x, color=ORANGE, lw=1.6, ls="--", zorder=3)
    ax.text(0.15, 3.35, "cut 2: x₁ + x₂ ≤ 3", color=ORANGE, fontsize=9)
    ax.axvline(1, color=RED, lw=1.6, ls="--", zorder=3)
    ax.text(1.05, 0.25, "cut 3: x₁ ≤ 1", color=RED, fontsize=9)
    pts = [(2.5, 1.5, "0"), (2, 1.8, "1"), (15 / 8, 9 / 8, "2"), (1, 2, "3")]
    for i, (a, b, lab) in enumerate(pts):
        if i < 3:
            ax.plot(a, b, "o", mfc="white", mec="black", mew=1.4, ms=8, zorder=6)
        else:
            ax.plot(a, b, "o", color=GREEN, ms=9, zorder=6)
        ax.text(a + 0.08, b + 0.1, lab, fontsize=10, fontweight="bold", zorder=7)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    ax.plot(xs, ys, color=GREY, lw=1, ls=":", zorder=4)
    save(fig, "l11-cutting-plane-run.svg")


# ---- 2024 MAP 2 and 2025 MAP 1 [EXAMS p267-268, p280]: max 2x1 + 5x2, 2x1 + 3x2 <= 6, x1 - x2 >= -1
def map_instance():
    fig, ax = plt.subplots(figsize=(5.6, 4.4))
    feas = lambda a, b: 2 * a + 3 * b <= 6 and -a + b <= 1
    ax.fill([0, 3, 0.6, 0], [0, 0, 1.6, 1], color=ORANGE, alpha=0.18, zorder=1)
    ax.fill([0, 3, 1, 0], [0, 0, 1, 1], color=BLUE, alpha=0.25, zorder=2)
    x = np.linspace(0, 4.2, 200)
    ax.plot(x, (6 - 2 * x) / 3, color=PURPLE, lw=1.4)
    ax.plot(x, x + 1, color=BLUE, lw=1.4)
    ax.text(2.6, 0.55, "2x₁ + 3x₂ = 6", color=PURPLE, fontsize=9)
    ax.text(1.35, 2.75, "x₁ − x₂ = −1", color=BLUE, fontsize=9)
    ax.axhline(1, color=GREEN, lw=1.8, ls="--", zorder=3)
    ax.text(3.1, 1.08, "cut x₂ ≤ 1", color=GREEN, fontsize=9)
    ax.plot(x, (7 - x) / 4, color=GREY, lw=1.3, ls=":", zorder=3)
    ax.text(1.9, 1.35, "x₁ + 4x₂ = 7", color=GREY, fontsize=9)
    integer_points(ax, feas, 4.2, 3.2)
    ax.plot(0.6, 1.6, "o", mfc="white", mec=RED, mew=1.8, ms=9, zorder=6)
    ax.text(0.75, 1.75, "LP optimum (3/5, 8/5)", color=RED, fontsize=9)
    ax.plot(1, 1, "o", color=GREEN, ms=9, zorder=6)
    ax.text(0.15, 0.55, "conv(X_I)", color=BLUE, fontsize=9.5)
    axes_setup(ax, 4.2, 3.2)
    save(fig, "l11-map-instance.svg")


if __name__ == "__main__":
    hull_and_cut()
    cutting_plane_run()
    map_instance()
