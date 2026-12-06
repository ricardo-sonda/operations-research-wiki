#!/usr/bin/env python3
"""Figures for Chapter 16 (heuristics and metaheuristics), written by Claude (not redrawn from slides).

Run: ../.venv/bin/python -I tools/figures/l16-heuristics-and-metaheuristics.py
- l16-landscape.svg: a made-up cost landscape (minimisation) showing a local and a global optimum.
- l16-sa-acceptance.svg: the simulated-annealing acceptance probability e^((zc - zp)/T) for the
  five temperatures of the course's TSP example [W1314 p35-36, p39]: T1 = 0.2 * 69 = 13.8, then halved.
"""
import math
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


def landscape():
    x = np.linspace(0, 10, 400)
    y = 6 + 1.6 * np.sin(1.3 * x) + 0.9 * np.sin(3.1 * x + 1) - 0.25 * x
    fig, ax = plt.subplots(figsize=(7, 3.2))
    ax.plot(x, y, color=BLUE, lw=2)
    i_loc = np.argmin(np.where(x < 4, y, 99))
    i_glob = np.argmin(y)
    ax.scatter([x[i_loc]], [y[i_loc]], color=ORANGE, zorder=3, s=50)
    ax.scatter([x[i_glob]], [y[i_glob]], color=GREEN, zorder=3, s=50)
    ax.annotate("local optimum:\nevery neighbour is worse", (x[i_loc], y[i_loc]), xytext=(x[i_loc] - 1.0, y[i_loc] - 2.3),
                arrowprops=dict(arrowstyle="->", color=GREY), color=ORANGE, ha="center")
    ax.annotate("global optimum", (x[i_glob], y[i_glob]), xytext=(x[i_glob] - 0.4, y[i_glob] - 1.8),
                arrowprops=dict(arrowstyle="->", color=GREY), color=GREEN, ha="center")
    j = i_loc + 40
    ax.annotate("", (x[j], y[j]), xytext=(x[i_loc], y[i_loc]),
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.5, connectionstyle="arc3,rad=-0.4"))
    ax.text(x[j] + 0.15, y[j] + 0.3, "a worse move a\nmetaheuristic may accept", color=RED, fontsize=10)
    ax.set_xlabel("solutions, neighbours next to each other")
    ax.set_ylabel("cost (minimise)")
    ax.set_xticks([])
    ax.set_ylim(min(y) - 2.6, max(y) + 1.2)
    save(fig, "l16-landscape.svg")


def acceptance():
    temps = [13.8 * 0.5 ** k for k in range(5)]
    d = np.linspace(0, 10, 200)
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    for T, col in zip(temps, [RED, ORANGE, GREEN, BLUE, PURPLE]):
        ax.plot(d, np.exp(-d / T), color=col, lw=1.8, label=f"T = {T:g}")
    ax.scatter([2], [math.exp(-2 / 13.8)], color=RED, zorder=3)
    ax.annotate("zp - zc = 2 at T = 13.8:\nP = 0.865", (2, math.exp(-2 / 13.8)), xytext=(3.2, 0.93), color=RED,
                arrowprops=dict(arrowstyle="->", color=GREY))
    ax.set_xlabel("how much worse the candidate is, zp - zc")
    ax.set_ylabel("P(accept)")
    ax.set_ylim(0, 1.05)
    ax.legend(frameon=False, fontsize=9, loc="upper right", bbox_to_anchor=(1.0, 0.8))
    save(fig, "l16-sa-acceptance.svg")


if __name__ == "__main__":
    landscape()
    acceptance()
