#!/usr/bin/env python3
"""Print text that sits under yellow highlight fills (how official answers are marked).

Usage: ../.venv/bin/python -I tools/highlights.py <pdf> [<pdf> ...]
"""
import sys

import pymupdf


def is_yellow(c):
    return c and len(c) == 3 and c[0] > 0.85 and c[1] > 0.85 and c[2] < 0.35


for path in sys.argv[1:]:
    doc = pymupdf.open(path)
    print(f"##### {path}")
    for pg in doc:
        rects = [d["rect"] for d in pg.get_drawings() if is_yellow(d.get("fill"))]
        for a in pg.annots() or []:
            if a.type[1] == "Highlight":
                rects.append(a.rect)
        if not rects:
            continue
        words = pg.get_text("words")
        hits = []
        for w in words:
            wr = pymupdf.Rect(w[:4])
            if any(wr.intersects(r) and (wr & r).get_area() > 0.4 * wr.get_area() for r in rects):
                hits.append(w)
        # group into lines
        lines, last = [], None
        for w in hits:
            key = (w[5], w[6])
            if key != last:
                lines.append([])
                last = key
            lines[-1].append(w[4])
        print(f"--- p{pg.number + 1}: " + " | ".join(" ".join(l) for l in lines))
