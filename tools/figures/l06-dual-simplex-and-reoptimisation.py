#!/usr/bin/env python3
"""Figures for Chapter 6 (re-optimising and the dual simplex), redrawn as SVG into wiki/assets/.

Run: ../.venv/bin/python -I tools/figures/l06-dual-simplex-and-reoptimisation.py
Style copied from make_figures.py. Numbers come from the cited examples.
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


def new_constraint():
    """Redraws LPR p111-112 / W12 p74-75: max x1 + 2x2, x1 + x2 <= 6, x2 <= 3, then add x1 + 2x2 <= 8."""
    fig, ax = plt.subplots(figsize=(6.4, 4.8))
    old = [(0, 0), (6, 0), (3, 3), (0, 3)]
    new = [(0, 0), (6, 0), (4, 2), (2, 3), (0, 3)]
    ax.fill(*zip(*old), color=GREY, alpha=0.18, zorder=1)
    ax.fill(*zip(*new), color=ORANGE, alpha=0.30, zorder=2)
    x = np.linspace(0, 7.5, 200)
    ax.plot(x, 6 - x, color=BLUE, lw=1.4)
    ax.axhline(3, color=GREEN, lw=1.4)
    ax.plot(x, (8 - x) / 2, color=RED, lw=1.8, ls="--")
    ax.text(6.1, 0.3, "x₁ + x₂ = 6", color=BLUE, fontsize=9)
    ax.text(5.6, 3.15, "x₂ = 3", color=GREEN, fontsize=9)
    ax.text(5.3, 1.55, "new: x₁ + 2x₂ = 8\n(parallel to the objective)", color=RED, fontsize=9)
    ax.plot(3, 3, "o", mfc="white", mec=RED, mew=1.8, ms=8, zorder=4)
    ax.text(3.15, 3.25, "old optimum (3, 3), z = 9\ncut off: x₅ = −1", color=RED, fontsize=8.5)
    ax.plot([2, 4], [3, 2], color="black", lw=3, zorder=3)
    for (px, py) in [(2, 3), (4, 2)]:
        ax.plot(px, py, "o", color="black", ms=6, zorder=4)
    ax.text(1.0, 2.45, "(2, 3)", fontsize=8.5)
    ax.text(3.3, 1.35, "(4, 2), z = 8", fontsize=8.5)
    ax.text(0.4, 0.9, "old region: grey + orange\nnew region: orange", fontsize=8.5, color=GREY)
    ax.set_xlim(0, 7.5)
    ax.set_ylim(0, 5)
    ax.set_xlabel("x₁")
    ax.set_ylabel("x₂")
    ax.set_xticks(range(0, 8))
    ax.set_yticks(range(0, 6))
    ax.grid(color="#dddddd", lw=0.6)
    save(fig, "l06-new-constraint.svg")


def branch_reopt():
    """Redraws W78 p22-27: P1 = max 2x1 + x2, 3x1 - 5x2 <= 0, 3x1 + 5x2 <= 15; branches x1 <= 2 and x1 >= 3."""
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    p1 = [(0, 0), (2.5, 1.5), (0, 3)]
    ax.fill(*zip(*p1), color=GREY, alpha=0.18, zorder=1)
    p2 = [(0, 0), (2, 1.2), (2, 1.8), (0, 3)]
    ax.fill(*zip(*p2), color=ORANGE, alpha=0.30, zorder=2)
    x = np.linspace(0, 4.5, 200)
    ax.plot(x, 0.6 * x, color=BLUE, lw=1.4)
    ax.plot(x, (15 - 3 * x) / 5, color=PURPLE, lw=1.4)
    ax.axvline(2, color=RED, lw=1.6, ls="--")
    ax.axvspan(3, 4.5, color=GREEN, alpha=0.10)
    ax.axvline(3, color=GREEN, lw=1.6, ls="--")
    ax.text(3.3, 1.5, "3x₁ − 5x₂ = 0", color=BLUE, fontsize=9)
    ax.text(0.15, 3.15, "3x₁ + 5x₂ = 15", color=PURPLE, fontsize=9)
    ax.text(1.05, 3.4, "P2 adds x₁ ≤ 2", color=RED, fontsize=9)
    ax.text(3.08, 3.4, "P3 adds x₁ ≥ 3:\nno point of P1 here", color=GREEN, fontsize=9)
    ax.plot(2.5, 1.5, "o", mfc="white", mec=RED, mew=1.8, ms=8, zorder=4)
    ax.text(2.6, 1.05, "P1 optimum (2.5, 1.5)\nz = 6.5", fontsize=8.5)
    ax.plot(2, 1.8, "o", color="black", ms=6, zorder=4)
    ax.text(0.75, 2.15, "P2 optimum (2, 1.8)\nz = 5.8", fontsize=8.5)
    ax.set_xlim(0, 4.5)
    ax.set_ylim(0, 4)
    ax.set_xlabel("x₁")
    ax.set_ylabel("x₂")
    ax.set_xticks(range(0, 5))
    ax.set_yticks(range(0, 5))
    ax.grid(color="#dddddd", lw=0.6)
    save(fig, "l06-branch-reopt.svg")


if __name__ == "__main__":
    new_constraint()
    branch_reopt()
