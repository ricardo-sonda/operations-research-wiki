#!/usr/bin/env python3
"""Figures for Chapter 10 (branch-and-bound), redrawn as SVG into wiki/assets/.

Run: ../.venv/bin/python -I tools/figures/l10-branch-and-bound.py
Style copied from make_figures.py. Numbers come from the cited examples and were
re-solved exactly (fractions, corner enumeration) before drawing.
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
    """Black dots for the feasible integer points."""
    for i in range(int(xmax) + 1):
        for j in range(int(ymax) + 1):
            if feasible(i, j):
                ax.plot(i, j, "o", color="black", ms=ms, zorder=5)


# ---- The course example [W78 p10-23]: max 2x1 + x2, 3x1 - 5x2 <= 0, 3x1 + 5x2 <= 15, x integer >= 0
def slides_feasible(x1, x2):
    return 3 * x1 - 5 * x2 <= 0 and 3 * x1 + 5 * x2 <= 15


def slides_lines(ax, xmax=4.2, labels=True):
    x = np.linspace(0, xmax, 200)
    ax.plot(x, 0.6 * x, color=BLUE, lw=1.4)
    ax.plot(x, (15 - 3 * x) / 5, color=PURPLE, lw=1.4)
    if labels:
        ax.text(3.15, 1.55, "3x₁ − 5x₂ = 0", color=BLUE, fontsize=9)
        ax.text(0.1, 3.25, "3x₁ + 5x₂ = 15", color=PURPLE, fontsize=9)


def relaxation():
    """W78 p12-16: the LP and integer feasible sets, the LP optimum, the four roundings."""
    fig, ax = plt.subplots(figsize=(6.4, 4.8))
    ax.fill([0, 2.5, 0], [0, 1.5, 3], color=ORANGE, alpha=0.25, zorder=1)
    slides_lines(ax)
    integer_points(ax, slides_feasible, 4, 4)
    x = np.linspace(0, 4.2, 50)
    ax.plot(x, 6.5 - 2 * x, color=GREY, lw=1.1, ls="--")
    ax.plot(x, 4 - 2 * x, color=GREY, lw=1.1, ls=":")
    ax.plot(2.5, 1.5, "o", mfc="white", mec=RED, mew=1.8, ms=9, zorder=6)
    ax.text(2.62, 1.12, "LP optimum (2.5, 1.5)\nz = 6.5", fontsize=8.5)
    for (px, py) in [(2, 1), (2, 2), (3, 1), (3, 2)]:
        ax.plot(px, py, "x", color=RED, mew=2.0, ms=9, zorder=6)
    ax.text(3.08, 2.15, "roundings: all\ninfeasible", color=RED, fontsize=8.5)
    ax.plot(1, 2, "o", color=GREEN, ms=9, zorder=6)
    ax.text(1.12, 2.12, "integer optimum (1, 2)\nz = 4", color=GREEN, fontsize=8.5)
    ax.text(0.12, 0.55, "LP region X\n(orange)", fontsize=8.5, color=GREY)
    ax.text(3.28, 0.08, "z = 6.5", color=GREY, fontsize=8.5)
    ax.text(2.03, 0.08, "z = 4", color=GREY, fontsize=8.5)
    axes_setup(ax, 4.2, 4)
    save(fig, "l10-relaxation.svg")


def branch_x1():
    """W78 p18-19: P2 adds x1 <= 2, P3 adds x1 >= 3; the strip 2 < x1 < 3 holds no integer point."""
    fig, ax = plt.subplots(figsize=(6.4, 4.8))
    ax.fill([0, 2.5, 0], [0, 1.5, 3], color=GREY, alpha=0.15, zorder=1)
    ax.fill([0, 2, 2, 0], [0, 1.2, 1.8, 3], color=ORANGE, alpha=0.32, zorder=2)
    ax.axvspan(2, 3, color=RED, alpha=0.06, zorder=0)
    slides_lines(ax)
    ax.axvline(2, color=RED, lw=1.6, ls="--")
    ax.axvline(3, color=GREEN, lw=1.6, ls="--")
    integer_points(ax, slides_feasible, 4, 4)
    ax.text(0.85, 3.65, "P2: x₁ ≤ 2", color=RED, fontsize=9)
    ax.text(3.08, 3.65, "P3: x₁ ≥ 3\n(empty)", color=GREEN, fontsize=9)
    ax.text(2.07, 0.25, "cut away:\nno integer\npoint here", color=RED, fontsize=8)
    ax.plot(2.5, 1.5, "o", mfc="white", mec=RED, mew=1.8, ms=8, zorder=6)
    ax.text(2.55, 1.1, "(2.5, 1.5)", fontsize=8.5)
    ax.plot(2, 1.8, "o", color="black", mfc=ORANGE, mec="black", ms=8, zorder=6)
    ax.text(0.95, 2.15, "P2 optimum (2, 1.8)\nz = 5.8", fontsize=8.5)
    axes_setup(ax, 4.2, 4)
    save(fig, "l10-branch-x1.svg")


def branch_x2():
    """W78 p20-23: inside P2, P4 adds x2 <= 1 and P5 adds x2 >= 2; inside P5, P6 adds x1 <= 1."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 4.4))
    for ax in (a1, a2):
        ax.fill([0, 2, 2, 0], [0, 1.2, 1.8, 3], color=GREY, alpha=0.15, zorder=1)
        slides_lines(ax, labels=False)
        ax.axvline(2, color=RED, lw=1.0, ls="--")
        integer_points(ax, lambda i, j: slides_feasible(i, j) and i <= 2, 3, 3.5)
    # left: P4 and P5
    a1.fill([0, 5 / 3, 0], [0, 1, 1], color=ORANGE, alpha=0.35, zorder=2)
    a1.fill([0, 5 / 3, 0], [2, 2, 3], color=PURPLE, alpha=0.25, zorder=2)
    a1.axhline(1, color=ORANGE, lw=1.4, ls="--")
    a1.axhline(2, color=PURPLE, lw=1.4, ls="--")
    a1.plot(5 / 3, 1, "o", mfc=ORANGE, mec="black", ms=8, zorder=6)
    a1.text(1.75, 0.72, "P4 (x₂ ≤ 1)\n(5/3, 1), z = 13/3", fontsize=8.5)
    a1.plot(5 / 3, 2, "o", mfc=PURPLE, mec="black", ms=8, zorder=6)
    a1.text(1.75, 2.1, "P5 (x₂ ≥ 2)\n(5/3, 2), z = 16/3", fontsize=8.5)
    a1.plot(2, 1.8, "o", mfc="white", mec=RED, mew=1.6, ms=7, zorder=6)
    a1.text(2.08, 1.55, "(2, 1.8)", fontsize=8, color=RED)
    a1.set_title("Branching P2 on x₂ = 1.8", fontsize=10)
    axes_setup(a1, 3, 3.5)
    # right: P6 inside P5, and its children P8 (x2 <= 2) and P9 (x2 >= 3)
    a2.fill([0, 5 / 3, 0], [2, 2, 3], color=PURPLE, alpha=0.12, zorder=2)
    a2.fill([0, 1, 1, 0], [2, 2, 2.4, 3], color=PURPLE, alpha=0.35, zorder=3)
    a2.axhline(2, color=PURPLE, lw=1.0, ls="--")
    a2.axvline(1, color=GREEN, lw=1.4, ls="--")
    a2.plot(1, 2.4, "o", mfc=PURPLE, mec="black", ms=8, zorder=6)
    a2.text(1.08, 2.45, "P6 (x₁ ≤ 1)\n(1, 2.4), z = 4.4", fontsize=8.5)
    a2.plot(1, 2, "o", color=GREEN, ms=9, zorder=7)
    a2.text(1.08, 1.6, "P8 (x₂ ≤ 2): (1, 2)\nz = 4, integer", fontsize=8.5, color=GREEN)
    a2.text(0.08, 3.12, "P9 (x₂ ≥ 3): (0, 3), z = 3", fontsize=8.5)
    a2.text(1.75, 0.5, "P7 (x₁ ≥ 2):\nno point of P5", fontsize=8.5, color=GREY)
    a2.set_title("Branching P5 on x₁ = 5/3, then P6 on x₂ = 2.4", fontsize=10)
    axes_setup(a2, 3, 3.5)
    save(fig, "l10-branch-x2.svg")


def map_2025_redo():
    """EXAMS p293-294: max 3x1 + 2x2, 3x1 + 2x2 <= 7, 4x1 + 4x2 <= 11; P4 = x1 <= 2, x2 >= 1."""
    fig, ax = plt.subplots(figsize=(6.4, 4.8))
    ax.fill([0, 7 / 3, 1.5, 0], [0, 0, 1.25, 2.75], color=GREY, alpha=0.15, zorder=1)
    ax.fill([0, 5 / 3, 1.5, 0], [1, 1, 1.25, 2.75], color=ORANGE, alpha=0.25, zorder=2)
    ax.fill([0, 1, 1, 0], [1, 1, 1.75, 2.75], color=ORANGE, alpha=0.45, zorder=3)
    x = np.linspace(0, 3.8, 200)
    ax.plot(x, (7 - 3 * x) / 2, color=BLUE, lw=1.4)
    ax.plot(x, 11 / 4 - x, color=PURPLE, lw=1.4)
    ax.plot([7 / 3, 1.5], [0, 1.25], color="black", lw=3, zorder=4)
    ax.axvline(2, color=RED, lw=1.2, ls="--")
    ax.axhline(1, color=ORANGE, lw=1.2, ls="--")
    ax.axvline(1, color=GREEN, lw=1.4, ls="--")
    ax.text(0.27, 3.25, "3x₁ + 2x₂ = 7", color=BLUE, fontsize=8.5)
    ax.text(2.12, 0.62, "black: optimal\nedge of P1", fontsize=8.5)
    ax.text(2.8, 0.1, "4x₁ + 4x₂ = 11", color=PURPLE, fontsize=8.5)
    ax.text(2.05, 2.6, "x₁ = 2\n(P3's bound)", color=RED, fontsize=8.5)
    ax.text(1.05, 2.6, "x₁ = 1", color=GREEN, fontsize=8.5)
    integer_points(ax, lambda i, j: 3 * i + 2 * j <= 7 and 4 * i + 4 * j <= 11, 3, 3)
    ax.plot(5 / 3, 1, "o", mfc="white", mec=RED, mew=1.6, ms=8, zorder=6)
    ax.text(1.72, 1.12, "P4 optimum (5/3, 1)", fontsize=8.5, color=RED)
    ax.plot(1, 1.75, "o", mfc=ORANGE, mec="black", ms=8, zorder=6)
    ax.text(0.15, 1.95, "x₁ ≤ 1: (1, 7/4)\nz = 13/2", fontsize=8.5)
    ax.text(0.12, 0.45, "P4 (orange):\nx₁ ≤ 2, x₂ ≥ 1", fontsize=8.5, color=GREY)
    axes_setup(ax, 3.8, 3.5)
    save(fig, "l10-map-2025-redo.svg")


def exam_2013():
    """EXAMS p34-35: max 5x1 + 5x2, -2x1 + 4x2 <= 14, 2x1 + 6x2 <= 30, 7x1 - 3x2 <= 23."""
    def feas(a, b):
        return -2 * a + 4 * b <= 14 and 2 * a + 6 * b <= 30 and 7 * a - 3 * b <= 23

    fig, ax = plt.subplots(figsize=(6.4, 4.8))
    root = [(0, 0), (23 / 7, 0), (19 / 4, 41 / 12), (9 / 5, 22 / 5), (0, 3.5)]
    ax.fill(*zip(*root), color=GREY, alpha=0.15, zorder=1)
    # P3 (x1 <= 4) split into x2 <= 3 and x2 >= 4
    low = [(0, 0), (23 / 7, 0), (4, 5 / 3), (4, 3), (0, 3)]
    high = [(1, 4), (3, 4), (9 / 5, 22 / 5)]
    ax.fill(*zip(*low), color=ORANGE, alpha=0.32, zorder=2)
    ax.fill(*zip(*high), color=PURPLE, alpha=0.30, zorder=2)
    x = np.linspace(0, 6.5, 200)
    ax.plot(x, (14 + 2 * x) / 4, color=BLUE, lw=1.3)
    ax.plot(x, (30 - 2 * x) / 6, color=PURPLE, lw=1.3)
    ax.plot(x, (7 * x - 23) / 3, color=GREEN, lw=1.3)
    ax.axvline(4, color=RED, lw=1.4, ls="--")
    ax.axvline(5, color=RED, lw=1.0, ls=":")
    ax.plot(x, 7 - x, color=GREY, lw=1.1, ls="--")
    ax.text(5.05, 5.4, "x₁ ≥ 5: empty", color=RED, fontsize=8.5)
    ax.text(5.15, 1.05, "5x₁ + 5x₂ = 35", color=GREY, fontsize=8.5)
    integer_points(ax, feas, 6, 6)
    ax.plot(19 / 4, 41 / 12, "o", mfc="white", mec=RED, mew=1.6, ms=8, zorder=6)
    ax.text(4.85, 3.55, "root (4.75, 3.42)", fontsize=8.5, color=RED)
    ax.plot(4, 11 / 3, "o", mfc="white", mec="black", mew=1.4, ms=7, zorder=6)
    ax.text(3.15, 4.45, "x₁ ≤ 4: (4, 11/3)", fontsize=8.5)
    for (px, py) in [(4, 3), (3, 4)]:
        ax.plot(px, py, "o", color=GREEN, ms=9, zorder=7)
    ax.text(4.1, 2.55, "(4, 3), z = 35", color=GREEN, fontsize=8.5)
    ax.text(1.55, 4.75, "(3, 4), z = 35", color=GREEN, fontsize=8.5)
    ax.text(0.15, 1.0, "x₂ ≤ 3 (orange)\nx₂ ≥ 4 (purple)", fontsize=8.5, color=GREY)
    axes_setup(ax, 6.5, 6)
    save(fig, "l10-exam-2013.svg")


if __name__ == "__main__":
    relaxation()
    branch_x1()
    branch_x2()
    map_2025_redo()
    exam_2013()
