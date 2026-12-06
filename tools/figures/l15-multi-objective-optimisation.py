#!/usr/bin/env python3
"""Figures for Chapter 15 (multi-objective optimisation), redrawn as SVG into wiki/assets/.

Run: ../.venv/bin/python -I tools/figures/l15-multi-objective-optimisation.py
Style copied from make_figures.py. Every point is computed here from the cited model
and checked against the slide before anything is drawn.
"""
import os
from fractions import Fraction as F
from itertools import product

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "wiki", "assets")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({
    "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
    "svg.fonttype": "none", "figure.facecolor": "white", "axes.facecolor": "white",
})
BLUE, RED, GREEN, ORANGE, GREY, PURPLE = "#2f6db5", "#c0392b", "#2e8b57", "#d4801f", "#7f7f7f", "#7d3c98"
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), format="svg", bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def dominates(a, b):
    """a dominates b, both objectives maximised."""
    return all(x >= y for x, y in zip(a, b)) and a != b


# Steuer's example [W1112 p6-8, p16]: max z1 = -3x1 - x2, max z2 = x1 + 2x2,
# s.t. x2 <= 3, 3x1 - x2 <= 6, x >= 0. Corners x1..x4 as on the slide.
X = [(0, 0), (0, 3), (3, 3), (2, 0)]
C1, C2 = (-3, -1), (1, 2)


def f(x):
    return (C1[0] * x[0] + C1[1] * x[1], C2[0] * x[0] + C2[1] * x[1])


Zc = [f(x) for x in X]
assert Zc == [(0, 0), (-3, 6), (-12, 9), (-6, 2)]  # matches [W1112 p8]
# Rays of the dominating cone {d : C1.d >= 0, C2.d >= 0}: (-1, 3) and (-2, 1)
RAYS = [(-1, 3), (-2, 1)]
for r in RAYS:
    assert C1[0] * r[0] + C1[1] * r[1] >= 0 and C2[0] * r[0] + C2[1] * r[1] >= 0


def decision_criterion():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 4.6))
    # decision space
    a.add_patch(Polygon(X, closed=True, color=ORANGE, alpha=0.22, zorder=1))
    a.plot([0, 0, 3], [0, 3, 3], color=GREEN, lw=4, zorder=2, label="efficient set E")
    a.plot([3, 2, 0], [3, 0, 0], color=GREY, lw=1.2, zorder=2)
    for (px, py), name in [((2, 0), "x⁴"), ((0, 3), "x²")]:
        t = 1.0
        wedge = [(px, py), (px + t * RAYS[0][0], py + t * RAYS[0][1]), (px + t * RAYS[1][0], py + t * RAYS[1][1])]
        a.add_patch(Polygon(wedge, closed=True, color=BLUE, alpha=0.25, zorder=3))
        for r in RAYS:
            a.plot([px, px + t * r[0]], [py, py + t * r[1]], color=BLUE, lw=1)
    for i, (px, py) in enumerate(X):
        a.plot(px, py, "o", color=RED, zorder=4)
        a.annotate(f"x{str(i + 1).translate(SUP)} = ({px}, {py})", (px, py), textcoords="offset points",
                   xytext=(6, -14) if py == 0 else (6, 5), color=RED, fontsize=9)
    a.text(2.25, 1.9, "X", fontsize=14)
    a.text(0.25, 2.3, "cone at x⁴\nreaches into X", color=BLUE, fontsize=8.5)
    a.text(-2.4, 4.15, "cone at x²\nleaves X", color=BLUE, fontsize=8.5)
    a.set_xlim(-2.6, 4.2)
    a.set_ylim(-0.6, 4.8)
    a.set_xlabel("x₁")
    a.set_ylabel("x₂")
    a.set_title("Decision space", fontsize=11)
    a.grid(color="#dddddd", lw=0.6)
    a.legend(loc="upper right", fontsize=8.5, frameon=False)
    # criterion space
    b.add_patch(Polygon(Zc, closed=True, color=ORANGE, alpha=0.22, zorder=1))
    b.plot([0, -3, -12], [0, 6, 9], color=GREEN, lw=4, zorder=2, label="non-dominated set N")
    b.plot([-12, -6, 0], [9, 2, 0], color=GREY, lw=1.2, zorder=2)
    b.add_patch(Polygon([(-6, 2), (0.8, 2), (0.8, 9.8), (-6, 9.8)], closed=True, color=BLUE, alpha=0.12, zorder=1))
    b.plot([-6, 0.8], [2, 2], color=BLUE, lw=1, ls="--")
    b.plot([-6, -6], [2, 9.8], color=BLUE, lw=1, ls="--")
    for i, (px, py) in enumerate(Zc):
        b.plot(px, py, "o", color=RED, zorder=4)
        off = {0: (-58, -14), 1: (6, 4), 2: (4, 6), 3: (-30, -16)}[i]
        b.annotate(f"z{str(i + 1).translate(SUP)} = ({px}, {py})", (px, py), textcoords="offset points",
                   xytext=off, color=RED, fontsize=9)
    b.text(-7.6, 4.0, "Z = f(X)", fontsize=12)
    b.text(-5.7, 8.6, "vectors that dominate z⁴", color=BLUE, fontsize=8.5)
    b.set_xlim(-13, 1)
    b.set_ylim(-0.8, 10)
    b.set_xlabel("z₁ = −3x₁ − x₂  (maximise)")
    b.set_ylabel("z₂ = x₁ + 2x₂  (maximise)")
    b.set_title("Criterion space", fontsize=11)
    b.grid(color="#dddddd", lw=0.6)
    b.legend(loc="lower left", fontsize=8.5, frameon=False)
    save(fig, "l15-decision-criterion-space.svg")


# Bi-objective knapsack [W1112 p34-46, p50-52]: items (z1 value, z2 value, weight), capacity 5.
ITEMS = [(4, 5, 3), (1, 7, 2), (5, 2, 1), (6, 1, 4)]
Zk = sorted({(sum(x[i] * ITEMS[i][0] for i in range(4)), sum(x[i] * ITEMS[i][1] for i in range(4)))
             for x in product((0, 1), repeat=4) if sum(x[i] * ITEMS[i][2] for i in range(4)) <= 5})
NAMES = {(0, 0): 1, (6, 1): 2, (5, 2): 3, (11, 3): 4, (1, 7): 5, (6, 9): 6, (4, 5): 7, (9, 7): 8, (5, 12): 9}
assert set(Zk) == set(NAMES)  # the nine vectors of [W1112 p36]
N = [z for z in Zk if not any(dominates(w, z) for w in Zk)]
assert sorted(N) == [(5, 12), (6, 9), (9, 7), (11, 3)]
# (6, 9) lies below the segment from (9, 7) to (5, 12): unsupported
assert F(7) + F(12 - 7, 5 - 9) * (6 - 9) > 9


def knapsack_space():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 4.8))
    for ax in (a, b):
        for z in Zk:
            col = RED if z in N else GREY
            ax.plot(*z, "o", color=col, zorder=4, ms=6)
            ax.annotate(f"z{str(NAMES[z]).translate(SUP)}", z, textcoords="offset points", xytext=(5, 4),
                        color=col, fontsize=9)
        ax.set_xlim(-0.5, 14)
        ax.set_ylim(-0.5, 14)
        ax.set_xticks(range(0, 15, 2))
        ax.set_yticks(range(0, 15, 2))
        ax.set_xlabel("z₁ (maximise)")
        ax.set_ylabel("z₂ (maximise)")
        ax.grid(color="#dddddd", lw=0.6)
    # left: the region Z<= and its boundary
    bd = [(-0.5, 12), (5, 12), (9, 7), (11, 3), (11, -0.5)]
    a.add_patch(Polygon(bd + [(-0.5, -0.5)], closed=True, color=ORANGE, alpha=0.18, zorder=1))
    a.plot(*zip(*bd), color=ORANGE, lw=2.2, zorder=2)
    a.annotate("unsupported:\ninside the region", (6, 9), xytext=(6.6, 10.6), fontsize=8.5, color=RED,
               arrowprops=dict(arrowstyle="->", color=RED, lw=0.8))
    a.text(9.4, 9.0, "boundary:\nsupported", fontsize=8.5, color=ORANGE)
    a.set_title("Supported and unsupported vectors", fontsize=11)
    # right: one weighted sum (through z8) and the epsilon-constraint levels
    xs = [3.5, 12.2]
    b.plot(xs, [20.5 - 1.5 * x for x in xs], color=PURPLE, lw=1.4, ls="--")
    b.text(10.6, 0.4, "1.5z₁ + z₂ = 20.5", color=PURPLE, fontsize=8.5)
    for eps in (3.5, 7.5, 9.5):
        b.axhline(eps, color=BLUE, lw=1, ls=":")
        b.text(11.9, eps + 0.2, f"z₂ ≥ {eps}", color=BLUE, fontsize=8.5)
    b.set_title("A weighted sum and the ε-constraint levels", fontsize=11)
    save(fig, "l15-knapsack-criterion-space.svg")


if __name__ == "__main__":
    decision_criterion()
    knapsack_space()
