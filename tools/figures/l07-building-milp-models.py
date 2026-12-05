#!/usr/bin/env python3
"""Figures for Chapter 7 (building a MILP model), redrawn as SVG into wiki/assets/.

Run: ../.venv/bin/python -I tools/figures/l07-building-milp-models.py
Style copied from make_figures.py. Numbers come from the cited examples.
"""
import os
from itertools import product

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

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


def patterns(length=70, pieces=(22, 20, 12)):
    """All maximal cutting patterns: no further piece fits in the leftover."""
    out = []
    for counts in product(*(range(length // p + 1) for p in pieces)):
        used = sum(c * p for c, p in zip(counts, pieces))
        if 0 < used <= length and all(used + p > length for p in pieces):
            out.append(counts)
    return out


def cutting_patterns():
    """Redraws the patterns of the grilling-planks exercise [WOOD p1], [RES p1]:
    70 cm planks cut into pieces of 22, 20 and 12 cm. Pattern order and names M1-M10 as in RES p1."""
    official = [(3, 0, 0), (2, 1, 0), (1, 2, 0), (0, 3, 0), (0, 2, 2),
                (2, 0, 2), (1, 1, 2), (0, 0, 5), (1, 0, 4), (0, 1, 4)]
    assert sorted(official) == sorted(patterns()), "RES p1 should list every maximal pattern"
    colours = {22: BLUE, 20: ORANGE, 12: GREEN}
    fig, ax = plt.subplots(figsize=(7.6, 5.2))
    for row, counts in enumerate(official):
        y = len(official) - 1 - row
        x = 0
        for size, n in zip((22, 20, 12), counts):
            for _ in range(n):
                ax.add_patch(Rectangle((x, y + 0.12), size, 0.76, facecolor=colours[size],
                                       edgecolor="white", lw=1.5, alpha=0.85))
                ax.text(x + size / 2, y + 0.5, str(size), ha="center", va="center", color="white", fontsize=9)
                x += size
        waste = 70 - x
        if waste:
            ax.add_patch(Rectangle((x, y + 0.12), waste, 0.76, facecolor="white", edgecolor=GREY,
                                   hatch="///", lw=0.8))
        ax.text(-1.5, y + 0.5, f"M{row + 1}", ha="right", va="center", fontsize=10)
        ax.text(72, y + 0.5, f"waste {waste} cm", ha="left", va="center", fontsize=9, color=GREY)
    ax.set_xlim(-6, 88)
    ax.set_ylim(-0.2, len(official) + 0.1)
    ax.set_yticks([])
    ax.set_xticks([0, 10, 20, 30, 40, 50, 60, 70])
    ax.set_xlabel("position along the 70 cm plank (cm)")
    ax.spines["left"].set_visible(False)
    ax.set_title("The ten ways to cut a 70 cm plank into 22, 20 and 12 cm pieces", fontsize=11)
    save(fig, "l07-cutting-patterns.svg")


if __name__ == "__main__":
    cutting_patterns()
