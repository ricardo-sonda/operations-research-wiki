#!/usr/bin/env python3
"""Figure for the two 2023 MAP 1 past-paper pages, redrawn as SVG into wiki/assets/.

Run: ../.venv/bin/python -I tools/figures/practice-map1-2023.py
Style copied from make_figures.py. The instance (max x1 + 4x2, 2x1 + 3x2 <= 11, x1 + x2 <= 5,
x1, x2 non-negative integers) is in the 2023 MAP 1 and its re-do [EXAMS p240, p245].
Every number was re-solved exactly (fractions, integer-point enumeration) before drawing.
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


def map1_2023_instance():
    xmax, ymax = 6.2, 5.2
    fig, ax = plt.subplots(figsize=(6.0, 4.8))
    feas = lambda a, b: 2 * a + 3 * b <= 11 and a + b <= 5
    # LP relaxation (orange): corners (0,0), (5,0), (4,1), (0,11/3)
    ax.fill([0, 5, 4, 0], [0, 0, 1, 11 / 3], color=ORANGE, alpha=0.18, zorder=1)
    # convex hull of the integer points (blue): (0,0), (5,0), (4,1), (1,3), (0,3)
    ax.fill([0, 5, 4, 1, 0], [0, 0, 1, 3, 3], color=BLUE, alpha=0.25, zorder=2)
    x = np.linspace(0, xmax, 300)
    ax.plot(x, (11 - 2 * x) / 3, color=PURPLE, lw=1.4)
    ax.plot(x, 5 - x, color=BLUE, lw=1.4, ls="-.")
    ax.text(4.55, 0.55, "2x₁ + 3x₂ = 11", color=PURPLE, fontsize=9)
    ax.text(2.55, 2.75, "x₁ + x₂ = 5", color=BLUE, fontsize=9)
    # the October 2023 inequality -3x1 + x2 <= 3 (green) and the version-B one -2x1 + x2 <= 2 (grey)
    xs = np.linspace(0, 0.75, 50)
    ax.plot(xs, 3 + 3 * xs, color=GREEN, lw=1.8, ls="--", zorder=3, label="−3x₁ + x₂ = 3 (October 2023)")
    xs = np.linspace(0, 1.6, 50)
    ax.plot(xs, 2 + 2 * xs, color=GREY, lw=1.3, ls=":", zorder=3, label="−2x₁ + x₂ = 2 (version B)")
    ax.legend(loc="upper right", fontsize=9, frameon=False)
    for i in range(int(xmax) + 1):
        for j in range(int(ymax) + 1):
            if feas(i, j):
                ax.plot(i, j, "o", color="black", ms=4.5, zorder=5)
    ax.plot(0, 11 / 3, "o", mfc="white", mec=RED, mew=1.8, ms=9, zorder=6, clip_on=False)
    ax.annotate("LP optimum (0, 11/3), z = 44/3", xy=(0.05, 11 / 3), xytext=(1.5, 3.95), color=RED,
                fontsize=9, arrowprops=dict(arrowstyle="->", color=RED, lw=0.9))
    ax.plot(1, 3, "o", color=GREEN, ms=9, zorder=6)
    ax.text(1.12, 3.1, "integer optimum (1, 3), z = 13", color=GREEN, fontsize=9)
    ax.text(1.4, 0.9, "conv(X_I)", color=BLUE, fontsize=9.5)
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.set_xlabel("x₁")
    ax.set_ylabel("x₂")
    ax.set_xticks(range(0, int(xmax) + 1))
    ax.set_yticks(range(0, int(ymax) + 1))
    ax.grid(color="#dddddd", lw=0.6)
    save(fig, "map1-2023-instance.svg")


if __name__ == "__main__":
    map1_2023_instance()
