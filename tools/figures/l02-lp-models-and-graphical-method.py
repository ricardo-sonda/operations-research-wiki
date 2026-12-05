#!/usr/bin/env python3
"""Figures for Chapter 2 (LP models and the graphical method), as SVG into wiki/assets/.

Run: ../.venv/bin/python -I tools/figures/l02-lp-models-and-graphical-method.py
Same colours and style as make_figures.py. Each figure says which slide or exam page it redraws.
All coordinates were checked with exact fractions (corner enumeration) before drawing.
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


def grid(ax, xmax, ymax, xmin=0, ymin=0, step=1):
    """Axes, grid and labels. Equal scales on both axes, so the gradient looks perpendicular
    to the objective function lines and slopes look as steep as they are."""
    ax.set_aspect("equal")
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)
    ax.set_xticks(np.arange(np.ceil(xmin), xmax + 0.01, step))
    ax.set_yticks(np.arange(np.ceil(ymin), ymax + 0.01, step))
    ax.grid(color="#dddddd", lw=0.6)
    ax.set_xlabel("x₁")
    ax.set_ylabel("x₂")


def line_label(ax, x, a1, a2, b, text, color, above=0.18, fontsize=9.5):
    """Write `text` along the line a1 x1 + a2 x2 = b (a2 != 0), starting at x1 = x, just above it."""
    y = (b - a1 * x) / a2 + above
    ang = ax.transData.transform_angles(np.array([np.degrees(np.arctan(-a1 / a2))]), np.array([[x, y]]))[0]
    ax.text(x, y, text, color=color, fontsize=fontsize, rotation=ang, rotation_mode="anchor")


def side_arrow(ax, x, y, dx, dy, color):
    """Short arrow from a point on a boundary line towards the feasible side."""
    ax.annotate("", xy=(x + dx, y + dy), xytext=(x, y),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.3), zorder=4)


def half_plane():
    """Redraws LPR p13 / W12 p59: the half-plane x1 - 2x2 >= 0 and the slope of its boundary."""
    fig, ax = plt.subplots(figsize=(5.6, 3.9))
    x = np.linspace(0, 4.2, 50)
    ax.fill_between(x, 0, x / 2, color=ORANGE, alpha=0.22, zorder=1)
    ax.plot(x, x / 2, color=BLUE, lw=1.6)
    ax.text(0.25, 1.45, "boundary line x₁ − 2x₂ = 0\n(that is, x₂ = 0.5 x₁)", color=BLUE, fontsize=9)
    ax.text(1.0, 0.12, "feasible side:\nx₁ − 2x₂ ≥ 0", color=ORANGE, fontsize=9)
    # slope triangle between x1 = 1 and x1 = 2
    ax.plot([1, 2], [0.5, 0.5], ls="--", color=RED, lw=1)
    ax.plot([2, 2], [0.5, 1.0], ls="--", color=RED, lw=1)
    ax.text(1.4, 0.38, "Δx₁ = 1", color=RED, fontsize=8.5)
    ax.text(2.05, 0.7, "Δx₂ = 0.5", color=RED, fontsize=8.5)
    # test points
    ax.plot(3, 1, "o", color=GREEN, ms=7, zorder=5)
    ax.text(3.1, 0.62, "test (3, 1):\n3 − 2 ≥ 0 ✓", color=GREEN, fontsize=8)
    ax.plot(0.5, 1.0, "X", color=RED, ms=8, zorder=5)
    ax.text(0.6, 0.98, "test (0.5, 1): 0.5 − 2 ≥ 0 ✗", color=RED, fontsize=8)
    grid(ax, 4.2, 2.2, step=1)
    save(fig, "l02-half-plane.svg")


WYNDOR = [(0, 0), (4, 0), (4, 3), (2, 6), (0, 6)]


def wyndor_lines(ax, labels=True):
    ax.fill([p[0] for p in WYNDOR], [p[1] for p in WYNDOR], color=ORANGE, alpha=0.22, zorder=1)
    x = np.linspace(0, 8, 100)
    ax.axvline(4, color=GREEN, lw=1.5)
    ax.axhline(6, color=RED, lw=1.5)
    ax.plot(x, (18 - 3 * x) / 2, color=BLUE, lw=1.5)
    if labels:
        ax.text(4.1, 9.3, "Plant 1: x₁ = 4", color=GREEN, fontsize=8.5)
        ax.text(5.5, 6.2, "Plant 2: 2x₂ = 12", color=RED, fontsize=8.5)
        ax.text(5.1, 2.6, "Plant 3:\n3x₁ + 2x₂ = 18", color=BLUE, fontsize=8.5)
        side_arrow(ax, 4, 8.3, -0.6, 0, GREEN)
        side_arrow(ax, 6.6, 6, 0, -0.6, RED)
        side_arrow(ax, 5.0, 1.5, -0.5, -0.33, BLUE)


def wyndor_region():
    """Redraws the Wyndor example of W12 p50-51 with the corner method of W12 p61 / LPR p29-30."""
    fig, ax = plt.subplots(figsize=(5.6, 6.4))
    wyndor_lines(ax)
    z = {p: 3 * p[0] + 5 * p[1] for p in WYNDOR}
    offs = {(0, 0): (0.15, 0.25), (4, 0): (0.15, 0.25), (4, 3): (0.15, 0.1), (2, 6): (0.2, 0.25), (0, 6): (0.15, -0.75)}
    for p in WYNDOR:
        ax.plot(*p, "o", color="black", ms=6, zorder=5)
        dx, dy = offs[p]
        ax.text(p[0] + dx, p[1] + dy, f"({p[0]}, {p[1]})\nz = {z[p]}", fontsize=8.5, zorder=6)
    for p in [(4, 6), (0, 9), (6, 0)]:
        ax.plot(*p, "o", mfc="white", mec=RED, mew=1.6, ms=7, zorder=5)
    ax.text(4.15, 5.55, "(4, 6) infeasible", color=RED, fontsize=8)
    ax.text(0.15, 9.15, "(0, 9) infeasible", color=RED, fontsize=8)
    ax.text(6.1, 0.3, "(6, 0)\ninfeasible", color=RED, fontsize=8)
    grid(ax, 8, 10)
    ax.set_xlabel("x₁ (batches of doors per week)")
    ax.set_ylabel("x₂ (batches of windows per week)")
    save(fig, "l02-wyndor-region.svg")


def wyndor_gradient():
    """Redraws the gradient method of W12 p63-64 / LPR p31-32 on the Wyndor example."""
    fig, ax = plt.subplots(figsize=(5.6, 6.4))
    wyndor_lines(ax, labels=False)
    x = np.linspace(-1, 8, 50)
    for k, lx in [(15, 3.4), (30, 6.0), (36, 6.0)]:
        ax.plot(x, (k - 3 * x) / 5, ls="--", color=GREY, lw=1)
        ly = (k - 3 * lx) / 5 + 0.15
        ang = ax.transData.transform_angles(np.array([np.degrees(np.arctan2(-3, 5))]), np.array([[lx, ly]]))[0]
        ax.text(lx, ly, f"z = {k}", color=GREY, fontsize=8.5, rotation=ang, rotation_mode="anchor")
    ax.annotate("", xy=(1.5, 2.5), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.2), zorder=6)
    ax.text(1.05, 2.75, "gradient (3, 5)", color=ORANGE, fontsize=8.5)
    ax.plot(2, 6, "o", color="black", ms=8, zorder=7)
    ax.text(2.2, 6.3, "last point touched:\n(2, 6), z = 36", fontsize=8.5, zorder=7,
            bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
    grid(ax, 8, 10)
    save(fig, "l02-wyndor-gradient.svg")


def infeasible():
    """Claude's example: Wyndor plus x2 >= 7 has no feasible point."""
    fig, ax = plt.subplots(figsize=(4.8, 5.6))
    wyndor_lines(ax, labels=False)
    ax.axhline(7, color=PURPLE, lw=1.5)
    ax.fill_between([0, 8], 7, 10, color=PURPLE, alpha=0.12)
    ax.text(4.3, 8.4, "x₂ ≥ 7 keeps\nthis side", color=PURPLE, fontsize=9.5)
    ax.text(0.2, 3.0, "the three plants\nkeep this side", color=ORANGE, fontsize=9.5)
    ax.text(4.2, 6.3, "no point in both", color="black", fontsize=9.5)
    grid(ax, 8, 10)
    save(fig, "l02-infeasible.svg")


def unbounded():
    """EXAMS p292 Q6a as printed: max 2x1 + 5x2, 2x1 + 3x2 >= 6, x1 - x2 <= -1, x >= 0."""
    fig, ax = plt.subplots(figsize=(5.0, 5.6))
    top = 6
    poly = [(0, 2), (0.6, 1.6), (top - 1, top), (0, top)]
    ax.fill([p[0] for p in poly], [p[1] for p in poly], color=ORANGE, alpha=0.22, zorder=1)
    x = np.linspace(-1, 5, 50)
    ax.plot(x, (6 - 2 * x) / 3, color=BLUE, lw=1.5)
    ax.plot(x, x + 1, color=GREEN, lw=1.5)
    for k in [0, 10, 20]:
        ax.plot(x, (k - 2 * x) / 5, ls=":" if k == 0 else "--", color=GREY, lw=1.1)
    grid(ax, 5, top, xmin=-1, ymin=-1)
    line_label(ax, 2.55, 2, 3, 6, "2x₁ + 3x₂ = 6", BLUE, above=-0.5)
    line_label(ax, 3.2, 1, -1, -1, "x₁ − x₂ = −1", GREEN, above=-0.8)
    line_label(ax, 0.3, 2, 5, 0, "z = 0", GREY, above=-0.45, fontsize=9)
    line_label(ax, 3.3, 2, 5, 10, "z = 10", GREY, fontsize=9)
    line_label(ax, 3.3, 2, 5, 20, "z = 20", GREY, fontsize=9)
    for p in [(0, 2), (0.6, 1.6)]:
        ax.plot(*p, "o", color="black", ms=5, zorder=5)
    ax.text(0.1, 2.15, "(0, 2)", fontsize=9)
    ax.text(0.75, 1.15, "(3/5, 8/5)", fontsize=9, zorder=6, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
    ax.annotate("", xy=(0.9, 5.6), xytext=(0.9, 3.6), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2))
    ax.text(0.97, 4.3, "z grows\nforever", color=ORANGE, fontsize=9.5)
    save(fig, "l02-unbounded.svg")


def multiple_optima():
    """LP relaxation of EXAMS p293 Q7: max 3x1 + 2x2, 3x1 + 2x2 <= 7, 4x1 + 4x2 <= 11, x >= 0."""
    fig, ax = plt.subplots(figsize=(5.2, 5.2))
    poly = [(0, 0), (7 / 3, 0), (1.5, 1.25), (0, 2.75)]
    ax.fill([p[0] for p in poly], [p[1] for p in poly], color=ORANGE, alpha=0.22, zorder=1)
    x = np.linspace(-1, 5, 50)
    ax.plot(x, (7 - 3 * x) / 2, color=BLUE, lw=1.5)
    ax.plot(x, (11 - 4 * x) / 4, color=GREEN, lw=1.5, ls="-.")
    ax.plot(x, -1.5 * x, ls=":", color=GREY, lw=1.2)
    ax.plot([1.5, 7 / 3], [1.25, 0], color=RED, lw=4, solid_capstyle="round", zorder=4)
    ax.text(2.0, 1.2, "every point of this\nred edge has z = 7", color=RED, fontsize=9.5)
    ax.text(0.3, 4.0, "3x₁ + 2x₂ = 7", color=BLUE, fontsize=9.5)
    ax.text(2.9, 0.15, "4x₁ + 4x₂ = 11", color=GREEN, fontsize=9.5)
    ax.text(-0.9, 1.9, "z = 0", color=GREY, fontsize=9)
    for p, lab, d in [((1.5, 1.25), "(3/2, 5/4)", (-1.0, -0.38)), ((7 / 3, 0), "(7/3, 0)", (0.05, -0.55))]:
        ax.plot(*p, "o", color="black", ms=5, zorder=5)
        ax.text(p[0] + d[0], p[1] + d[1], lab, fontsize=9)
    grid(ax, 5, 5, xmin=-1, ymin=-1)
    save(fig, "l02-multiple-optima.svg")


def exam_2013():
    """Redraws the LP relaxation of the 2013 1st partial, question 2.1 (EXAMS p34-35)."""
    fig, ax = plt.subplots(figsize=(6.4, 5.4))
    poly = [(0, 0), (23 / 7, 0), (19 / 4, 41 / 12), (9 / 5, 22 / 5), (0, 3.5)]
    ax.fill([p[0] for p in poly], [p[1] for p in poly], color=ORANGE, alpha=0.22, zorder=1)
    x = np.linspace(0, 10, 100)
    ax.plot(x, (14 + 2 * x) / 4, color=GREEN, lw=1.5)
    ax.plot(x, (30 - 2 * x) / 6, color=BLUE, lw=1.5)
    ax.plot(x, (7 * x - 23) / 3, color=PURPLE, lw=1.5)
    ax.text(6.4, 6.0, "(1) −2x₁ + 4x₂ = 14", color=GREEN, fontsize=8.5)
    ax.text(6.6, 1.45, "(2) 2x₁ + 6x₂ = 30", color=BLUE, fontsize=8.5)
    ax.text(5.6, 5.3, "(3) 7x₁ − 3x₂ = 23", color=PURPLE, fontsize=8.5)
    for k in [20, 245 / 6]:
        ax.plot(x, k / 5 - x, ls="--", color=GREY, lw=1)
    ax.text(2.3, 1.85, "z = 20", color=GREY, fontsize=8)
    ax.text(7.2, 0.6, "z = 245/6", color=GREY, fontsize=8)
    ax.annotate("", xy=(1.3, 1.3), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.2), zorder=6)
    ax.text(0.15, 1.45, "gradient (5, 5)", color=ORANGE, fontsize=8.5)
    labels = {(0, 0): "", (23 / 7, 0): "(23/7, 0)\nz ≈ 16.4", (19 / 4, 41 / 12): "(19/4, 41/12)\nz = 245/6 ≈ 40.8",
              (9 / 5, 22 / 5): "(9/5, 22/5)\nz = 31", (0, 3.5): "(0, 7/2)\nz = 17.5"}
    offs = {(23 / 7, 0): (0.15, 0.25), (19 / 4, 41 / 12): (0.2, 0.05), (9 / 5, 22 / 5): (-0.5, 0.35), (0, 3.5): (0.15, -0.85)}
    for p in poly:
        ax.plot(*p, "o", color="black", ms=6 if p != (19 / 4, 41 / 12) else 8, zorder=5)
        if labels[p]:
            dx, dy = offs[p]
            ax.text(p[0] + dx, p[1] + dy, labels[p], fontsize=8.5, zorder=6,
                    bbox=dict(fc="white", ec="none", alpha=0.8, pad=1))
    grid(ax, 10, 8)
    save(fig, "l02-exam-2013-relaxation.svg")


if __name__ == "__main__":
    half_plane()
    wyndor_region()
    wyndor_gradient()
    infeasible()
    unbounded()
    multiple_optima()
    exam_2013()
