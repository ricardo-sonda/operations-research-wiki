#!/usr/bin/env python3
"""Lint the wiki: broken wikilinks/anchors, orphans, frontmatter, money-dollars, images.

Usage: python3 tools/check_links.py        (exit code 1 if any problem)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(ROOT, "wiki")
LINK = re.compile(r"(!?)\[\[([^\]|#\\]*)(#[^\]|\\]*)?(?:\\?\|[^\]]*)?\]\]")
HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*$", re.M)
REQUIRED = {"title", "type", "tags", "updated"}


def slug(s):
    """github-slugger, as used by Quartz for heading anchors."""
    s = s.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s, flags=re.U)
    return s.replace(" ", "-")


def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


pages, problems = {}, []
for dp, dn, fn in os.walk(WIKI):
    for f in fn:
        if f.endswith(".md"):
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, WIKI)[:-3]
            pages[rel] = open(p, encoding="utf-8").read()

by_name = {}
for rel in pages:
    by_name.setdefault(os.path.basename(rel), []).append(rel)
for name, rels in by_name.items():
    if len(rels) > 1 and name != "index":
        problems.append(f"duplicate file name '{name}': {rels}")

anchors = {rel: {slug(h) for _, h in HEAD.findall(strip_code(t))} for rel, t in pages.items()}
inbound = {rel: 0 for rel in pages}


def resolve(target, src):
    t = target.strip().rstrip("/")
    if t == "":
        return src
    if t in pages:
        return t
    if t + "/index" in pages:
        return t + "/index"
    cands = by_name.get(os.path.basename(t), [])
    cands = [c for c in cands if c.endswith(t)]
    return cands[0] if len(cands) == 1 else None


for rel, text in pages.items():
    body = strip_code(text)
    # frontmatter
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        problems.append(f"{rel}: missing frontmatter")
    else:
        keys = set(re.findall(r"^(\w+):", m.group(1), re.M))
        miss = REQUIRED - keys
        if miss:
            problems.append(f"{rel}: frontmatter missing {sorted(miss)}")
        if re.search(r"^# [^#]", body[m.end():], re.M):
            problems.append(f"{rel}: H1 in body (Quartz already prints the frontmatter title)")
    for bang, target, anchor in LINK.findall(body):
        if bang and re.search(r"\.(png|jpe?g|svg|gif)$", target):
            if not os.path.exists(os.path.join(WIKI, target)) and not any(
                f.endswith(os.path.basename(target)) for f in os.listdir(os.path.join(WIKI, "assets")) if os.path.isdir(os.path.join(WIKI, "assets"))
            ):
                problems.append(f"{rel}: missing image {target}")
            continue
        dest = resolve(target, rel)
        if dest is None:
            problems.append(f"{rel}: broken link [[{target}{anchor}]]")
            continue
        if dest != rel:
            inbound[dest] += 1
        if anchor and slug(anchor[1:]) not in anchors[dest]:
            problems.append(f"{rel}: broken anchor [[{target}{anchor}]]")
    for line_no, line in enumerate(body.split("\n"), 1):
        if re.match(r"^> \[!\w+\][+-]? .*[\[\]]", line):
            problems.append(f"{rel}:{line_no}: square brackets in a callout title (Quartz drops title and fold)")
        if re.search(r"(?<![\\$])\$\d[\d.,]*\s*(?:per|each|million|billion|k\b)", line):
            problems.append(f"{rel}:{line_no}: '$' used for money (use € / EUR / \\$)")
        if "raw/" in line and "](" in line:
            problems.append(f"{rel}:{line_no}: links into raw/ (not published)")

for rel, n in inbound.items():
    if n == 0 and rel != "index":
        problems.append(f"{rel}: orphan (no inbound links)")

for p in sorted(problems):
    print(p)
print(f"\n{len(pages)} pages, {len(problems)} problems")
sys.exit(1 if problems else 0)
