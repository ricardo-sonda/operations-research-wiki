#!/usr/bin/env python3
"""Figure for the two 2022 MAP 1 past-paper pages, redrawn as SVG into wiki/assets/.

Run: ../.venv/bin/python -I tools/figures/practice-map1-2022.py
Style copied from make_figures.py. The instance (max x1 + 8x2, 2x1 + x2 <= 4, x1 + 2x2 <= 3,
x1, x2 non-negative integers) is in the 2022 MAP 1 and its re-do [EXAMS p216, p228].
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


def map1_2022_instance():
    xmax, ymax = 3.4, 4.2
    fig, ax = plt.subplots(figsize=(6.0, 4.8))
    feas = lambda a, b: 2 * a + b <= 4 and a + 2 * b <= 3
    # LP relaxation = blue part plus the orange sliver above x2 = 1: corners (0,0), (2,0), (5/3,2/3), (0,3/2)
    ax.fill([0, 1, 0], [1, 1, 1.5], color=ORANGE, alpha=0.30, zorder=1)
    # branch x2 <= 1 (blue): corners (0,0), (2,0), (5/3,2/3), (1,1), (0,1)
    ax.fill([0, 2, 5 / 3, 1, 0], [0, 0, 2 / 3, 1, 1], color=BLUE, alpha=0.22, zorder=2)
    x = np.linspace(0, xmax, 300)
    ax.plot(x, 4 - 2 * x, color=PURPLE, lw=1.4)
    ax.plot(x, (3 - x) / 2, color=BLUE, lw=1.4, ls="--")
    ax.plot(x, (12 - x) / 8, color=GREY, lw=1.2, ls=":")
    ax.text(0.62, 3.0, "2x₁ + x₂ = 4", color=PURPLE, fontsize=9)
    ax.text(2.3, 0.5, "x₁ + 2x₂ = 3", color=BLUE, fontsize=9)
    ax.text(1.7, 1.42, "x₁ + 8x₂ = 12 (best objective line)", color=GREY, fontsize=8.5)
    ax.plot([0, xmax], [1, 1], color=GREEN, lw=1.2, ls="-.")
    ax.text(2.4, 0.86, "x₂ = 1 (branch)", color=GREEN, fontsize=9)
    for i in range(int(xmax) + 1):
        for j in range(int(ymax) + 1):
            if feas(i, j):
                ax.plot(i, j, "o", color="black", ms=4.5, zorder=5)
    ax.plot(0, 1.5, "o", mfc="white", mec=RED, mew=1.8, ms=9, zorder=6, clip_on=False)
    ax.annotate("LP optimum (0, 3/2), z = 12", xy=(0.05, 1.52), xytext=(0.35, 2.15), color=RED,
                fontsize=9, arrowprops=dict(arrowstyle="->", color=RED, lw=0.9))
    ax.plot(5 / 3, 2 / 3, "o", mfc="white", mec=PURPLE, mew=1.4, ms=6, zorder=6)
    ax.text(1.72, 0.72, "(5/3, 2/3), z = 7", color=PURPLE, fontsize=8.5)
    ax.plot(1, 1, "o", color=GREEN, ms=9, zorder=6)
    ax.text(0.55, 0.78, "(1, 1), z = 9", color=GREEN, fontsize=9)
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.set_xlabel("x₁")
    ax.set_ylabel("x₂")
    ax.set_xticks(range(0, int(xmax) + 1))
    ax.set_yticks(range(0, int(ymax) + 1))
    ax.grid(color="#dddddd", lw=0.6)
    save(fig, "map1-2022-instance.svg")


if __name__ == "__main__":
    map1_2022_instance()
