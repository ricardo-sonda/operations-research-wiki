#!/usr/bin/env python3
"""Extract course PDFs in raw/ into raw/_extracted/ for reading by Claude.

For every PDF under raw/ (except raw/_extracted) this writes:
  raw/_extracted/<relpath>.txt          text of every page, with "=== p<N>" markers
  raw/_extracted/<relpath>/sheet-NN.png contact sheets: 6 pages per image (3x2), page numbers stamped
  raw/_extracted/<relpath>/pages.tsv    per page: chars of text, number of images, "scan" flag

Single pages at readable resolution:  python tools/extract.py --page <pdf> <N> [<N> ...]
  -> raw/_extracted/<relpath>/p<N>.png  (use for figures and scanned pages)

Chosen pages on one sheet:  python tools/extract.py --pick <pdf> <N> [<N> ...]
  -> raw/_extracted/<relpath>/pick-<N1>-<N2>....png  (3 columns; for image-only slides)

Page numbers are always the PDF page index starting at 1 (what citations use),
not the number printed on the slide.

Run with the shared venv:  ../.venv/bin/python -I tools/extract.py
"""
import os
import sys

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "raw")
OUT = os.path.join(RAW, "_extracted")
COLS, ROWS = 3, 2
SHEET_W = 1800  # px width of a contact sheet


def out_dir(pdf_path):
    rel = os.path.relpath(pdf_path, RAW)
    return os.path.join(OUT, rel[:-4])


def render_page(pdf_path, pno, dpi=110):
    d = pymupdf.open(pdf_path)
    od = out_dir(pdf_path)
    os.makedirs(od, exist_ok=True)
    target = os.path.join(od, f"p{pno}.png")
    d[pno - 1].get_pixmap(dpi=dpi).save(target)
    return target


def pick_sheet(pdf_path, pnos):
    doc = pymupdf.open(pdf_path)
    od = out_dir(pdf_path)
    os.makedirs(od, exist_ok=True)
    rows = (len(pnos) + COLS - 1) // COLS
    first = doc[0].rect
    cell_w = SHEET_W / COLS
    cell_h = cell_w * first.height / first.width
    sheet = pymupdf.open()
    page = sheet.new_page(width=SHEET_W, height=cell_h * rows)
    for k, pno in enumerate(pnos):
        r, c = divmod(k, COLS)
        rect = pymupdf.Rect(c * cell_w, r * cell_h, (c + 1) * cell_w, (r + 1) * cell_h)
        page.show_pdf_page(rect + (4, 4, -4, -4), doc, pno - 1)
        page.draw_rect(rect + (2, 2, -2, -2), color=(0.6, 0.6, 0.6), width=1)
        page.insert_text((rect.x0 + 8, rect.y0 + 22), f"p{pno}", fontsize=20, color=(0.85, 0, 0))
    target = os.path.join(od, "pick-" + "-".join(map(str, pnos)) + ".png")
    page.get_pixmap(dpi=72).save(target)
    return target


def contact_sheets(doc, od):
    n = doc.page_count
    per = COLS * ROWS
    first = doc[0].rect
    cell_w = SHEET_W / COLS
    cell_h = cell_w * first.height / first.width
    for s in range(0, n, per):
        sheet = pymupdf.open()
        page = sheet.new_page(width=SHEET_W, height=cell_h * ROWS)
        for k, pno in enumerate(range(s, min(s + per, n))):
            r, c = divmod(k, COLS)
            rect = pymupdf.Rect(c * cell_w, r * cell_h, (c + 1) * cell_w, (r + 1) * cell_h)
            page.show_pdf_page(rect + (4, 4, -4, -4), doc, pno)
            page.draw_rect(rect + (2, 2, -2, -2), color=(0.6, 0.6, 0.6), width=1)
            page.insert_text((rect.x0 + 8, rect.y0 + 22), f"p{pno + 1}", fontsize=20, color=(0.85, 0, 0))
        page.get_pixmap(dpi=72).save(os.path.join(od, f"sheet-{s // per + 1:02d}.png"))


def extract(pdf_path):
    od = out_dir(pdf_path)
    os.makedirs(od, exist_ok=True)
    doc = pymupdf.open(pdf_path)
    rows, chunks = [], []
    for i, pg in enumerate(doc):
        t = pg.get_text().strip()
        chunks.append(f"=== p{i + 1}\n{t}\n")
        scan = "scan" if len(t) < 80 and pg.get_images() else ""
        rows.append(f"{i + 1}\t{len(t)}\t{len(pg.get_images())}\t{scan}")
    with open(od + ".txt", "w", encoding="utf-8") as f:
        f.write("\n".join(chunks))
    with open(os.path.join(od, "pages.tsv"), "w") as f:
        f.write("page\tchars\timages\tflag\n" + "\n".join(rows) + "\n")
    contact_sheets(doc, od)
    print(f"{doc.page_count:4d}p  {os.path.relpath(pdf_path, ROOT)}")


def main(argv):
    if argv and argv[0] == "--pick":
        print(pick_sheet(os.path.abspath(argv[1]), [int(n) for n in argv[2:]]))
        return
    if argv and argv[0] == "--page":
        pdf = os.path.abspath(argv[1])
        for n in argv[2:]:
            print(render_page(pdf, int(n)))
        return
    for dp, dn, fn in os.walk(RAW):
        dn[:] = [d for d in dn if d != "_extracted"]
        for f in sorted(fn):
            if f.lower().endswith(".pdf"):
                p = os.path.join(dp, f)
                if argv and not any(a in p for a in argv):
                    continue
                try:
                    extract(p)
                except Exception as e:  # keep going; report broken files
                    print(f"ERROR {p}: {e}")


if __name__ == "__main__":
    main(sys.argv[1:])
