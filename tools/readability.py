#!/usr/bin/env python3
"""Readability lint for lecture pages (CLAUDE.md §3 and §9, WRITING-BRIEF.md §B3).

Checks every wiki page with `type: lecture` (or the files given as arguments):
  - citations per 100 prose words <= 1 (Sources: lines and the Slide map count too)
  - no prose paragraph or list item over 90 words
  - every **bold term** is listed in the page's "Words to know" section
    (bold run-in labels ending in "." or ":" are ignored)
  - every numbered teaching section (## 1. ...) has a worked example, figure, table,
    display maths or check question
  - no slide ranges in headings, no "the slides ..." narration outside callouts
Also prints words, estimated study time and the longest paragraph.

Usage: python3 tools/readability.py [wiki/lectures/l03-simplex-method.md ...]
Exit code 1 if any page has problems.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(ROOT, "wiki")
CITE = re.compile(r"\[[A-Z][A-Z0-9-]* [pQ][^\]]*\]")
MAX_PARA = 90
MAX_CITES_PER_100 = 1.0


def lecture_pages():
    for dp, _, fn in os.walk(WIKI):
        for f in sorted(fn):
            if f.endswith(".md"):
                p = os.path.join(dp, f)
                if re.search(r"^type:\s*lecture\s*$", open(p, encoding="utf-8").read(), re.M):
                    yield p


def sections(body):
    """Split body into (heading, text) pairs on ## headings."""
    parts = re.split(r"^(## .*)$", body, flags=re.M)
    out = [("", parts[0])]
    for i in range(1, len(parts), 2):
        out.append((parts[i], parts[i + 1]))
    return out


def prose_blocks(text):
    """Paragraphs and list items, without code, maths, tables and headings."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"\$\$.*?\$\$", "", text, flags=re.S)
    text = re.sub(r"^>\s*$", "", text, flags=re.M)  # a bare ">" line separates paragraphs in callouts
    blocks = []
    for para in re.split(r"\n\s*\n", text):
        lines = [l for l in para.split("\n") if l.strip()]
        lines = [re.sub(r"^>\s?", "", l) for l in lines]
        lines = [l for l in lines if l.strip() and not l.lstrip().startswith(("|", "#", "[!", "!["))]
        lines = [l for l in lines if not re.match(r"^\[!\w+\]", l.strip())]
        cur = []
        for l in lines:
            if re.match(r"^\s*([-*]|\d+\.)\s", l):
                if cur:
                    blocks.append(" ".join(cur))
                cur = [l]
            else:
                cur.append(l)
        if cur:
            blocks.append(" ".join(cur))
    return [b for b in blocks if b.strip()]


def words(s):
    s = re.sub(r"\$[^$]*\$", " x ", s)  # inline maths counts as one word
    s = CITE.sub("", s)
    return re.findall(r"[A-Za-zÀ-ÿ0-9][\w'’-]*", s)


def check(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n.*?\n---\n", text, re.S)
    body = text[m.end():] if m else text
    probs = []
    secs = sections(body)

    prose_words = sum(len(words(b)) for b in prose_blocks(body))
    cites = len(CITE.findall(body))
    rate = 100 * cites / max(prose_words, 1)
    if rate > MAX_CITES_PER_100:
        probs.append(f"citations: {cites} for {prose_words} prose words = {rate:.1f} per 100 (max {MAX_CITES_PER_100})")

    longest = 0
    for b in prose_blocks(body):
        n = len(words(b))
        longest = max(longest, n)
        if n > MAX_PARA:
            probs.append(f"paragraph of {n} words: '{b[:70]}…'")

    wtk = next((t for h, t in secs if h.lower().startswith("## words to know")), None)
    bold = set()
    for h, t in secs:
        if h.lower().startswith("## words to know"):
            continue
        for term in re.findall(r"\*\*([^*]+)\*\*", t):
            term = term.strip()
            if re.fullmatch(r"\(?[\d/.−-]+\)?", term):  # marked pivot elements like (1)
                continue
            if term.endswith((":", ".")) or re.match(r"^(answer|step|iteration|t ?=|check)", term, re.I):
                continue
            bold.add(term)
    if bold and wtk is None:
        probs.append("bold terms but no '## Words to know' section")
    elif wtk is not None:
        listed = wtk.lower()
        for term in sorted(bold):
            if term.lower() not in listed:
                probs.append(f"bold term not in Words to know: '{term}'")

    for h, t in secs:
        if re.match(r"^## \d+\.", h):
            has = (re.search(r"^\|.*\|\s*$", t, re.M) or "$$" in t or "![[" in t or "```mermaid" in t
                   or re.search(r"\[!(question|example)\]", t))
            if not has:
                probs.append(f"section without example/figure/table/check question: {h}")
        if re.search(r"\bpp?\.? ?\d+\s*[–-]\s*\d+|\(p\d", h):
            probs.append(f"slide range in heading: {h}")

    for i, line in enumerate(body.split("\n"), 1):
        if not line.lstrip().startswith(">") and re.search(r"\bthe slides?\b\s+(then\s+)?(show|discuss|present|cover|say|give|use|introduce)", line, re.I):
            probs.append(f"line {i}: slide narration: '{line.strip()[:70]}'")

    minutes = prose_words / 200 * 1.0
    print(f"{os.path.relpath(path, ROOT)}: {prose_words} prose words (~{minutes:.0f} min reading), "
          f"{cites} citations ({rate:.2f}/100 words), longest paragraph {longest} words, {len(bold)} bold terms")
    for p in probs:
        print("  - " + p)
    return probs


def main(argv):
    files = [os.path.abspath(a) for a in argv] or list(lecture_pages())
    total = sum(len(check(f)) for f in files)
    print(f"\n{len(files)} pages, {total} problems")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
