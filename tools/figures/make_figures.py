#!/usr/bin/env python3
"""Redraw the key course figures as SVG into wiki/assets/ (no slide images are published).

Run: ../.venv/bin/python -I tools/figures/make_figures.py
Each figure says which slide it redraws. Numbers come from the cited example.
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

# EERT-GIF example [LPR p26-34]: max 3x1 + 4x2 (profit / 10)
# s.t. 2x1 + x2 <= 18 (silicone, slack x3), x1 + 2x2 <= 15 (machine, slack x4),
#      x1 <= 8 (robot 1, slack x5), x2 <= 6 (robot 2, slack x6), x1, x2 >= 0
CORNERS = {"A": (0, 0), "B": (0, 6), "C": (3, 6), "D": (7, 4), "E": (8, 2), "F": (8, 0)}


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), format="svg", bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def region(ax, labels=True):
    xs = [CORNERS[k][0] for k in "ABCDEF"]
    ys = [CORNERS[k][1] for k in "ABCDEF"]
    ax.fill(xs, ys, color=ORANGE, alpha=0.22, zorder=1)
    x = np.linspace(0, 10, 200)
    ax.plot(x, 18 - 2 * x, color=BLUE, lw=1.4)
    ax.plot(x, (15 - x) / 2, color=PURPLE, lw=1.4)
    ax.axvline(8, color=GREEN, lw=1.4)
    ax.axhline(6, color=RED, lw=1.4)
    if labels:
        ax.text(8.75, 0.9, "2x₁ + x₂ = 18\nsilicone (x₃ = 0)", color=BLUE, fontsize=8.5)
        ax.text(0.15, 7.75, "x₁ + 2x₂ = 15  machine (x₄ = 0)", color=PURPLE, fontsize=8.5)
        ax.text(8.1, 8.3, "x₁ = 8\nrobot 1\n(x₅ = 0)", color=GREEN, fontsize=8.5)
        ax.text(3.9, 6.15, "x₂ = 6  robot 2 (x₆ = 0)", color=RED, fontsize=8.5)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 9)
    ax.set_xlabel("x₁ (Model 1 implants per day)")
    ax.set_ylabel("x₂ (Model 2 implants per day)")
    ax.set_xticks(range(0, 11))
    ax.set_yticks(range(0, 10))
    ax.grid(color="#dddddd", lw=0.6)


def lp_corners():
    """Redraws LPR p28 and p30: feasible region, corners A-F, infeasible intersections (G and others)."""
    fig, ax = plt.subplots(figsize=(6.6, 5.4))
    region(ax)
    z = {k: 3 * x + 4 * y for k, (x, y) in CORNERS.items()}
    offs = {"A": (0.2, 0.25), "B": (0.2, -0.6), "C": (-0.2, -0.65), "D": (0.25, 0.1), "E": (0.2, 0.1), "F": (-1.3, 0.25)}
    for k, (x, y) in CORNERS.items():
        ax.plot(x, y, "o", color="black", ms=6, zorder=3)
        dx, dy = offs[k]
        ax.text(x + dx, y + dy, f"{k} ({x}, {y})\nz = {z[k]}", fontsize=8.5, zorder=4)
    infeasible = [(8, 6, "G"), (6, 6, ""), (9, 0, ""), (8, 3.5, ""), (0, 7.5, "")]
    for x, y, lab in infeasible:
        ax.plot(x, y, "o", mfc="white", mec=RED, mew=1.6, ms=7, zorder=3)
        if lab:
            ax.text(x + 0.2, y + 0.2, "G (8, 6)\ninfeasible", color=RED, fontsize=8.5)
    save(fig, "lp-corners.svg")


def simplex_path():
    """Redraws LPR p34 and p31: the simplex path A -> B -> C -> D with objective lines."""
    fig, ax = plt.subplots(figsize=(6.6, 5.4))
    region(ax, labels=False)
    x = np.linspace(0, 10.5, 50)
    for val, lx in [(24, 4.2), (33, 5.4), (37, 9.2)]:
        ax.plot(x, (val - 3 * x) / 4, ls="--", color=GREY, lw=1)
        ly = (val - 3 * lx) / 4 - 0.42
        ang = ax.transData.transform_angles(np.array([np.degrees(np.arctan2(-3, 4))]), np.array([[lx, ly]]))[0]
        ax.text(lx, ly, f"z = {val}", color=GREY, fontsize=8.5, rotation=ang, rotation_mode="anchor")
    path = ["A", "B", "C", "D"]
    for a, b in zip(path, path[1:]):
        (x0, y0), (x1, y1) = CORNERS[a], CORNERS[b]
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=2.2, shrinkA=4, shrinkB=4), zorder=5)
    labels = {"A": "A: start, z = 0", "B": "B: after raising x₂, z = 24", "C": "C: after raising x₁, z = 33", "D": "D: optimum, z = 37"}
    pos = {"A": (0.25, 0.3), "B": (0.25, 6.3), "C": (3.2, 6.35), "D": (7.25, 4.25)}
    for k, (x0, y0) in CORNERS.items():
        ax.plot(x0, y0, "o", color="black" if k in path else GREY, ms=6, zorder=6)
    for k in path:
        ax.text(*pos[k], labels[k], fontsize=8.5, zorder=6, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
    ax.annotate("", xy=(1.2, 1.6), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2))
    ax.text(1.25, 1.0, "direction of\nfastest increase\n(3, 4)", color=ORANGE, fontsize=8)
    save(fig, "simplex-path.svg")


if __name__ == "__main__":
    lp_corners()
    simplex_path()
