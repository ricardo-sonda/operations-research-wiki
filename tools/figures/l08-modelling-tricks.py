#!/usr/bin/env python3
"""Figures for Chapter 8 (modelling tricks), redrawn as SVG into wiki/assets/.

Run: ../.venv/bin/python -I tools/figures/l08-modelling-tricks.py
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


def either_or():
    """Redraws W56 p15: two jobs on one machine. s1 in [0, 6], s2 in [1, 5], integer;
    either s2 >= s1 + 3 (job 1 first) or s1 >= s2 + 2 (job 2 first). Optimum (0, 3)."""
    fig, ax = plt.subplots(figsize=(6.4, 4.8))
    ax.fill([0, 0, 2], [3, 5, 5], color=BLUE, alpha=0.16, zorder=1)
    ax.fill([3, 6, 6], [1, 1, 4], color=ORANGE, alpha=0.22, zorder=1)
    ax.plot([0, 6, 6, 0, 0], [1, 1, 5, 5, 1], color=GREY, lw=1.0, ls="--", zorder=2)
    x = np.linspace(-0.3, 7, 50)
    ax.plot(x, x + 3, color=BLUE, lw=1.4)
    ax.plot(x, x - 2, color=ORANGE, lw=1.4)
    for s1 in range(0, 7):
        for s2 in range(1, 6):
            if s2 >= s1 + 3 or s1 >= s2 + 2:
                ax.plot(s1, s2, "o", color="black", ms=6, zorder=4)
            else:
                ax.plot(s1, s2, "o", mfc="white", mec=GREY, ms=5, zorder=3)
    ax.plot(0, 3, "o", mfc="white", mec=RED, mew=2, ms=11, zorder=5)
    ax.text(0.25, 2.45, "best: (0, 3)\ntotal completion 8", color=RED, fontsize=8.5)
    ax.text(0.15, 5.55, "job 1 first: σ₂ ≥ σ₁ + 3", color=BLUE, fontsize=9)
    ax.text(3.6, 0.35, "job 2 first: σ₁ ≥ σ₂ + 2", color=ORANGE, fontsize=9)
    ax.text(4.2, 5.25, "box: 0 ≤ σ₁ ≤ 6, 1 ≤ σ₂ ≤ 5", color=GREY, fontsize=8.5)
    ax.set_xlim(-0.3, 7.2)
    ax.set_ylim(0, 6.3)
    ax.set_xlabel("σ₁ (start of job 1)")
    ax.set_ylabel("σ₂ (start of job 2)")
    ax.set_xticks(range(0, 8))
    ax.set_yticks(range(0, 7))
    ax.grid(color="#dddddd", lw=0.6)
    save(fig, "l08-either-or.svg")


def min_max():
    """Claude's example in the spirit of W34 p42-43: minimise max{10 - 2x, 1 + x, 3x - 11}, 0 <= x <= 8.
    The 'rubber band' alpha sits on the upper envelope; its lowest point is x = 3, alpha = 4."""
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    x = np.linspace(0, 8, 400)
    f1, f2, f3 = 10 - 2 * x, 1 + x, 3 * x - 11
    ax.plot(x, f1, color=BLUE, lw=1.2)
    ax.plot(x, f2, color=PURPLE, lw=1.2)
    ax.plot(x, f3, color=ORANGE, lw=1.2)
    env = np.maximum(np.maximum(f1, f2), f3)
    ax.plot(x, env, color=GREEN, lw=5, alpha=0.45, zorder=2)
    ax.text(0.15, 10.4, "10 − 2x", color=BLUE, fontsize=9)
    ax.text(6.9, 6.6, "1 + x", color=PURPLE, fontsize=9)
    ax.text(6.3, 11.6, "3x − 11", color=ORANGE, fontsize=9)
    ax.text(6.0, 2.6, "green: max of the three\n(the 'rubber band' α)", color=GREEN, fontsize=8.5)
    ax.plot(3, 4, "o", color="black", ms=7, zorder=4)
    ax.annotate("lowest point: x = 3, α = 4", xy=(3, 4), xytext=(0.4, 0.8), fontsize=8.5,
                arrowprops=dict(arrowstyle="->", color="black", lw=0.8))
    ax.set_xlim(0, 8.3)
    ax.set_ylim(-1, 14)
    ax.set_xlabel("x")
    ax.set_ylabel("value")
    ax.set_xticks(range(0, 9))
    ax.grid(color="#dddddd", lw=0.6)
    save(fig, "l08-min-max.svg")


def piecewise():
    """Redraws W34 p75-78: f(x) = 3 + 4x on [0, 2], 15 - 2x on [2, 3], 6 + x on [3, 7];
    breakpoints (0, 3), (2, 11), (3, 9), (7, 13). The dashed chord is what non-consecutive weights would give."""
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    bx, by = [0, 2, 3, 7], [3, 11, 9, 13]
    ax.plot([0, 7], [3, 13], color=RED, lw=1.2, ls="--")
    ax.plot(bx, by, color=BLUE, lw=2.2, zorder=3)
    for i, (px, py) in enumerate(zip(bx, by), 1):
        ax.plot(px, py, "o", color="black", ms=6, zorder=4)
        dx, dy = {1: (0.15, -0.9), 2: (-0.35, 0.45), 3: (0.15, -0.95), 4: (-0.6, 0.45)}[i]
        ax.text(px + dx, py + dy, f"l{'₁₂₃₄'[i - 1]} = {px}, f = {py}", fontsize=8.5)
    ax.plot(5, 11, "o", mfc="white", mec=BLUE, mew=2, ms=8, zorder=5)
    ax.annotate("x = 5 = ½·3 + ½·7\nf = ½·9 + ½·13 = 11", xy=(5, 11), xytext=(2.9, 12.9), fontsize=8.5,
                color=BLUE, arrowprops=dict(arrowstyle="->", color=BLUE, lw=0.8))
    ax.plot(5.25, 10.5, "o", mfc="white", mec=RED, mew=2, ms=7, zorder=5)
    ax.annotate("λ₁ = ¼, λ₄ = ¾ would give\n(5.25, 10.5): off the graph", xy=(5.25, 10.5), xytext=(4.6, 6.6),
                fontsize=8.5, color=RED, arrowprops=dict(arrowstyle="->", color=RED, lw=0.8))
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 15)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_xticks(range(0, 9))
    ax.grid(color="#dddddd", lw=0.6)
    save(fig, "l08-piecewise.svg")


if __name__ == "__main__":
    either_or()
    min_max()
    piecewise()
