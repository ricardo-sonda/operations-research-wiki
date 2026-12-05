#!/usr/bin/env python3
"""Figures for Chapter 9 (the knapsack problem by enumeration and dynamic programming),
redrawn as SVG into wiki/assets/.

Run: ../.venv/bin/python -I tools/figures/l09-knapsack-and-dynamic-programming.py
Style copied from make_figures.py. Every number is computed here (exact fractions) and
checked against the cited slide or official answer before anything is drawn.
"""
import os
from fractions import Fraction as F
from itertools import product

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "wiki", "assets")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({
    "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
    "svg.fonttype": "none", "figure.facecolor": "white", "axes.facecolor": "white",
})
BLUE, RED, GREEN, ORANGE, GREY, PURPLE = "#2f6db5", "#c0392b", "#2e8b57", "#d4801f", "#7f7f7f", "#7d3c98"
SUP = str.maketrans("0123456789.", "⁰¹²³⁴⁵⁶⁷⁸⁹·")

# The slides' instance [W56 p19]: max 4x1 + x2 + 5x3 + 6x4, 3x1 + 2x2 + x3 + 4x4 <= 5
SLIDES = ((4, 1, 5, 6), (3, 2, 1, 4), 5)
# 2025 MAP 1 re-do, question 5 [EXAMS p291]: max 10x1 + 3x2 + 7x3 + 6x4 + 5x5, 3x1 + 3x2 + 2x3 + 2x4 + x5 <= 6
MAP25R = ((10, 3, 7, 6, 5), (3, 3, 2, 2, 1), 6)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), format="svg", bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def num(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else str(float(x))


def state(j, k):
    return "s" if j == 0 else f"{j}{num(k).translate(SUP)}"


def dp(values, weights, cap):
    """Course DP [W56 p23-24]: layer j = items 1..j decided, state j^k = k units used.
    Returns labels {(j, k): (pred_state_or_None, value, candidates)}, t's label, the path and x."""
    v = [F(str(a)) for a in values]
    w = [F(str(a)) for a in weights]
    cap = F(str(cap))
    n = len(v)
    lab = {(0, F(0)): (None, F(0), [])}
    for j in range(1, n + 1):
        cand = {}
        for (jj, k), (_, val, _) in sorted(lab.items()):
            if jj != j - 1:
                continue
            cand.setdefault(k, []).append(((j - 1, k), val, "skip"))
            if k + w[j - 1] <= cap:
                cand.setdefault(k + w[j - 1], []).append(((j - 1, k), val + v[j - 1], "take"))
        for k, lst in cand.items():
            best = max(c[1] for c in lst)
            win = next(c for c in lst if c[1] == best)
            lab[(j, k)] = (win[0], best, lst)
    last = {k: lab[(n, k)][1] for (j, k) in lab if j == n}
    zt = max(last.values())
    kt = min(k for k, val in last.items() if val == zt)
    path, x, node = [(n, kt)], [0] * n, (n, kt)
    while node[0] > 0:
        pred = lab[node][0]
        if pred[1] != node[1]:
            x[node[0] - 1] = 1
        path.append(pred)
        node = pred
    return lab, (kt, zt), path[::-1], x


def brute(values, weights, cap):
    best = None
    for xs in product((0, 1), repeat=len(values)):
        if sum(a * b for a, b in zip(weights, xs)) <= cap:
            z = sum(a * b for a, b in zip(values, xs))
            if best is None or z > best[0]:
                best = (z, xs)
    return best


def check_slides():
    """Every label printed on W56 p24, and the tree counts of W56 p20-22."""
    lab, (kt, zt), path, x = dp(*SLIDES)
    printed = {  # (layer, k): (pred, value) as on W56 p24
        (1, 0): ((0, 0), 0), (1, 3): ((0, 0), 4),
        (2, 0): ((1, 0), 0), (2, 2): ((1, 0), 1), (2, 3): ((1, 3), 4), (2, 5): ((1, 3), 5),
        (3, 0): ((2, 0), 0), (3, 1): ((2, 0), 5), (3, 2): ((2, 2), 1), (3, 3): ((2, 2), 6),
        (3, 4): ((2, 3), 9), (3, 5): ((2, 5), 5),
        (4, 0): ((3, 0), 0), (4, 1): ((3, 1), 5), (4, 2): ((3, 2), 1), (4, 3): ((3, 3), 6),
        (4, 4): ((3, 4), 9), (4, 5): ((3, 1), 11),
    }
    for key, (pred, val) in printed.items():
        got = lab[(key[0], F(key[1]))]
        assert got[0] == (pred[0], F(pred[1])) and got[1] == val, (key, got)
    assert (kt, zt) == (5, 11) and x == [0, 0, 1, 1]
    assert brute(*SLIDES) == (11, (0, 0, 1, 1))
    # enumeration tree: 31 nodes, 16 leaves, 9 feasible; pruned tree keeps 23 nodes
    v, w, cap = SLIDES
    feasible = [xs for xs in product((0, 1), repeat=4) if sum(a * b for a, b in zip(w, xs)) <= cap]
    assert len(feasible) == 9
    kept = 1 + sum(1 for d in range(1, 5) for xs in product((0, 1), repeat=d)
                   if sum(a * b for a, b in zip(w, xs)) <= cap)
    assert kept == 23, kept


def check_map():
    lab, (kt, zt), path, x = dp(*MAP25R)
    assert (kt, zt) == (6, 22) and x == [1, 0, 1, 0, 1]  # option (c), official C [EXAMS p289]
    assert brute(*MAP25R) == (22, (1, 0, 1, 0, 1))


def enumeration_tree():
    """Redraws W56 p20-22: the binary enumeration tree of the slides' instance, pruned by feasibility.
    Left branch = item out (0), right branch = item in (1), as on W56 p21."""
    v, w, cap = SLIDES
    fig, ax = plt.subplots(figsize=(7.6, 4.4))
    ax.axis("off")
    pos = {(): (7.5, 4.0)}
    for d in range(1, 5):
        for xs in product((0, 1), repeat=d):
            idx = int("".join(map(str, xs)), 2)
            span = 16 / 2 ** d
            pos[xs] = (idx * span + span / 2 - 0.5, 4.0 - d)
    def weight(xs):
        return sum(a * b for a, b in zip(w, xs))
    def cut_ancestor(xs):
        return any(weight(xs[:d]) > cap for d in range(1, len(xs)))
    for xs, (px, py) in pos.items():
        if not xs:
            continue
        parent = xs[:-1]
        qx, qy = pos[parent]
        faded = cut_ancestor(xs)
        over = weight(xs) > cap
        colour = "#d0d0d0" if faded else (RED if over else "black")
        ax.plot([qx, px], [qy, py], color=colour, lw=1.0, ls="--" if faded or over else "-", zorder=1)
        if len(xs) == 1:
            ax.text((qx + px) / 2 + (-0.55 if xs[-1] == 0 else 0.55), (qy + py) / 2 + 0.1,
                    f"x₁ = {xs[-1]}", ha="center", fontsize=8.5, color=GREY)
    best = (0, 0, 1, 1)
    for xs, (px, py) in pos.items():
        wt = weight(xs)
        faded = bool(xs) and cut_ancestor(xs)
        over = wt > cap
        if faded:
            ax.plot(px, py, "o", ms=5, mfc="white", mec="#d0d0d0", zorder=2)
            continue
        if over:
            ax.text(px, py, "✗", ha="center", va="center", color=RED, fontsize=13, fontweight="bold", zorder=3)
            ax.text(px, py - 0.32, f"w {wt}", ha="center", va="top", color=RED, fontsize=8)
            continue
        if len(xs) < 4:
            ax.plot(px, py, "o", ms=17, mfc="#fff6d6", mec="black", zorder=2)
            ax.text(px, py, str(wt), ha="center", va="center", fontsize=8.5, zorder=3)
        else:
            z = sum(a * b for a, b in zip(v, xs))
            good = xs == best
            ax.plot(px, py, "s", ms=8, mfc=GREEN if good else "#cfe8d8", mec=GREEN, zorder=2)
            ax.text(px, py - 0.25, "".join(map(str, xs)), ha="center", va="top", fontsize=8,
                    fontweight="bold" if good else "normal")
            ax.text(px, py - 0.55, f"w {wt}\nv {z}", ha="center", va="top", fontsize=8,
                    color=GREEN if good else "black", fontweight="bold" if good else "normal", linespacing=1.1)
    for d in range(1, 5):
        ax.text(-1.6, 4.0 - d + 0.5, f"item {d}", fontsize=9, color=GREY, va="center")
    ax.text(-1.6, 4.0, "start", fontsize=9, color=GREY, va="center")
    ax.set_xlim(-1.8, 15.6)
    ax.set_ylim(-1.35, 4.35)
    save(fig, "l09-enumeration-tree.svg")


def _seg_y(seg, xq):
    """Height of a straight arc at x = xq."""
    (x0, y0), (x1, y1) = seg
    return y0 + (xq - x0) * (y1 - y0) / (x1 - x0)


def network(values, weights, cap, name, labels, size, highlight=True):
    """The course's layered network [W56 p24]: x = layer, y = capacity used (top = 0)."""
    lab, (kt, zt), path, x = dp(values, weights, cap)
    n = len(values)
    w = [F(str(a)) for a in weights]
    fig, ax = plt.subplots(figsize=size)
    ax.axis("off")
    ys = lambda k: -float(k)
    tx, ty = n + 1, -float(cap) / 2
    on_path = set(zip(path[:-1], path[1:])) if highlight else set()
    nodes_on_path = set(path) if highlight else set()
    takes = [((j, ys(k)), (j + 1, ys(k + w[j]))) for (j, k) in lab
             if j < n and (j + 1, k + w[j]) in lab]
    # arcs
    for (j, k), (_, _, _) in lab.items():
        if j == n:
            hot = highlight and (j, k) == path[-1]
            ax.annotate("", xy=(tx, ty), xytext=(j, ys(k)),
                        arrowprops=dict(arrowstyle="-|>", color=GREEN if hot else "#9a9a9a",
                                        lw=2.6 if hot else 0.8, shrinkA=9, shrinkB=10))
            continue
        for take in (0, 1):
            k2 = k + (w[j] if take else 0)
            if (j + 1, k2) not in lab:
                continue
            hot = ((j, k), (j + 1, k2)) in on_path
            ax.annotate("", xy=(j + 1, ys(k2)), xytext=(j, ys(k)),
                        arrowprops=dict(arrowstyle="-|>", color=GREEN if hot else ("black" if take else "#555555"),
                                        lw=2.6 if hot else 0.9, shrinkA=9, shrinkB=9))
            val = values[j] if take else 0
            drop = float(w[j]) if take else 0.0
            f = 0.5 if not take else (0.28 if drop <= 2 else 0.35 if drop <= 3 else 0.62)
            if not take:  # move a "0" off any take arc that crosses it
                f = next((g for g in (0.5, 0.32, 0.68, 0.22, 0.78)
                          if all(abs(_seg_y(seg, j + g) - (ys(k) - 0.22)) > 0.3
                                 for seg in takes if seg[0][0] == j)), 0.5)
            mx, my = j + f, ys(k) + f * (ys(k2) - ys(k))
            ax.text(mx, my - (0.1 if not take else 0.0), num(val), ha="center", va="top" if not take else "center",
                    fontsize=8.5, color=BLUE if take else GREY,
                    bbox=None if not take else dict(boxstyle="round,pad=0.12", fc="white", ec="none"))
    # nodes
    for (j, k), (pred, val, cand) in lab.items():
        hot = (j, k) in nodes_on_path
        ax.plot(j, ys(k), "o", ms=19, mfc=GREEN if hot else "#e8e8e8", mec="black", zorder=3)
        ax.text(j, ys(k), state(j, k), ha="center", va="center", fontsize=9, zorder=4,
                color="white" if hot else "black", fontweight="bold" if hot else "normal")
        if labels:
            txt = f"[{'−' if pred is None else state(*pred)}, {num(val)}]"
            ax.text(j - 0.04, ys(k) + 0.22, txt, ha="left", va="bottom", fontsize=8, color=RED, zorder=4,
                    bbox=dict(boxstyle="round,pad=0.08", fc="white", ec="none", alpha=0.9))
    ax.plot(tx, ty, "o", ms=19, mfc=GREEN if highlight else "#e8e8e8", mec="black", zorder=3)
    ax.text(tx, ty, "t", ha="center", va="center", fontsize=10, zorder=4,
            color="white" if highlight else "black", fontweight="bold")
    if labels:
        ax.text(tx, ty + 0.3, f"[{state(n, kt)}, {num(zt)}]", ha="center", va="bottom", fontsize=8.5, color=RED,
                zorder=5, bbox=dict(boxstyle="round,pad=0.08", fc="white", ec="none", alpha=0.9))
    ax.text(tx + 0.12, ty - 0.35, "every arc\ninto t\nhas value 0", fontsize=8, color=GREY, ha="left", va="top")
    for j in range(1, n + 1):
        ax.text(j, 0.95, f"item {j}\n(w {num(weights[j - 1])})", ha="center", fontsize=8.5, color=GREY)
    for k in range(int(cap) + 1):
        ax.text(-0.55, ys(k), f"used {k}", ha="right", va="center", fontsize=8, color=GREY)
    ax.set_xlim(-1.3, n + 2.0)
    ax.set_ylim(-float(cap) - 0.6, 1.6)
    save(fig, name)


if __name__ == "__main__":
    check_slides()
    check_map()
    enumeration_tree()
    network(*SLIDES, "l09-dp-network.svg", labels=False, size=(6.6, 4.4), highlight=False)
    network(*SLIDES, "l09-dp-labels.svg", labels=True, size=(6.8, 4.8))
    network(*MAP25R, "l09-map-2025-redo.svg", labels=True, size=(6.9, 5.6))
