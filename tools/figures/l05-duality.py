#!/usr/bin/env python3
"""Figures for Chapter 5 (duality) as SVG into wiki/assets/ (no slide images are published).

Run: ../.venv/bin/python -I tools/figures/l05-duality.py
Same colours and style as make_figures.py. Numbers are checked in the chapter's exact-fraction script.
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
LABEL_BOX = dict(fc="white", ec="none", pad=0.4)  # keeps the dashed line at 37 from crossing labels


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), format="svg", bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def duality_bounds():
    """Claude's figure for the EERT-GIF example [LPR p79-82]: primal values below, dual values above, meeting at 37."""
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    ax.axhline(0, color="black", lw=1)
    ax.set_xlim(20, 64)
    ax.set_ylim(-1.6, 1.6)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xticks(range(20, 65, 5))
    ax.set_xlabel("objective value (tens of euros)")
    primal = [(24, "F (8, 0)"), (32, "E (8, 2)"), (33, "C (3, 6)"), (37, "D (7, 4)")]
    dual = [(37, "(2/3, 5/3, 0, 0)"), (45, "(1, 1, 0, 2)"), (48, "(0, 0, 3, 4)"), (60, "(3, 0, 0, 1)")]
    for i, (v, lab) in enumerate(primal):
        ax.plot(v, 0, "o", color=BLUE, ms=8, zorder=3)
        ax.text(v, -0.35 - 0.38 * (i % 2), f"{lab}\nz = {v}", color=BLUE, fontsize=8, ha="center", va="top", bbox=LABEL_BOX)
    for i, (v, lab) in enumerate(dual):
        ax.plot(v, 0, "s", color=RED, ms=7, zorder=4, mfc="white" if v == 37 else RED, mew=1.6)
        ax.text(v, 0.35 + 0.38 * (i % 2), f"y = {lab}\nw = {v}", color=RED, fontsize=8, ha="center", va="bottom", bbox=LABEL_BOX)
    ax.axvline(37, color=GREY, ls="--", lw=1)
    ax.annotate("", xy=(21, -1.45), xytext=(36.4, -1.45), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4))
    ax.text(21, -1.4, "production plans (primal): never above 37", color=BLUE, fontsize=8, va="bottom")
    ax.annotate("", xy=(63.5, 1.45), xytext=(37.6, 1.45), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.4))
    ax.text(63.5, 1.4, "rent offers (dual): never below 37", color=RED, fontsize=8, va="top", ha="right")
    save(fig, "duality-bounds.svg")


def r1a_region():
    """Redraws the graphical solution of exercise R1(a) [LPSOL p1]: max 3x1 + 2x2."""
    fig, ax = plt.subplots(figsize=(6.2, 5.2))
    corners = [(0, 0), (5, 0), (11 / 3, 10 / 3), (10 / 3, 11 / 3), (0, 5)]
    ax.fill([p[0] for p in corners], [p[1] for p in corners], color=ORANGE, alpha=0.22, zorder=1)
    x = np.linspace(0, 8, 200)
    ax.plot(x, (25 - 2 * x) / 5, color=BLUE, lw=1.4)
    ax.plot(x, (25 - 5 * x) / 2, color=PURPLE, lw=1.4)
    ax.plot(x, 7 - x, color=GREEN, lw=1.4)
    ax.plot(x, (53 / 3 - 3 * x) / 2, color=GREY, ls="--", lw=1)
    ax.text(5.6, 2.55, "2x₁ + 5x₂ = 25\n(constraint 1: slack 1)", color=BLUE, fontsize=8.5)
    ax.text(5.1, 0.25, "5x₁ + 2x₂ = 25\n(constraint 2)", color=PURPLE, fontsize=8.5)
    ax.text(0.2, 6.4, "x₁ + x₂ = 7 (constraint 3)", color=GREEN, fontsize=8.5)
    ax.text(5.15, 1.25, "3x₁ + 2x₂ = 53/3", color=GREY, fontsize=8, rotation=-48)
    labels = {(0, 0): "(0, 0)\nz = 0", (5, 0): "(5, 0)\nz = 15", (0, 5): "(0, 5)\nz = 10",
              (10 / 3, 11 / 3): "(10/3, 11/3)\nz = 52/3"}
    offs = {(0, 0): (0.15, 0.2), (5, 0): (-0.95, 0.25), (0, 5): (0.15, -0.75), (10 / 3, 11 / 3): (-2.2, 0.15)}
    for p, lab in labels.items():
        ax.plot(*p, "o", color="black", ms=5, zorder=3)
        ax.text(p[0] + offs[p][0], p[1] + offs[p][1], lab, fontsize=8.5)
    opt = (11 / 3, 10 / 3)
    ax.plot(*opt, "o", color=RED, ms=8, zorder=4)
    ax.text(opt[0] + 0.25, opt[1] + 0.15, "optimum (11/3, 10/3)\nz = 53/3", color=RED, fontsize=8.5)
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 7.5)
    ax.set_xticks(range(0, 9))
    ax.set_yticks(range(0, 8))
    ax.set_xlabel("x₁")
    ax.set_ylabel("x₂")
    ax.grid(color="#dddddd", lw=0.6)
    save(fig, "r1a-region.svg")


if __name__ == "__main__":
    duality_bounds()
    r1a_region()
