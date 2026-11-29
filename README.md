# Intermediate Operations Research: study wiki

A self-study wiki for the IST course *Intermediate Operations Research* (CIO, MEGI), 2026/27. It's built to replace the lectures for a student who sits the MAP re-dos in January and works on the group project remotely.

- `wiki/`: the content (Markdown, Obsidian/Quartz flavoured). Start at `wiki/index.md`.
- `site/`: Quartz configuration and build script.
- `tools/`: helpers for extracting course PDFs, checking links and readability, and redrawing figures.
- Course files (`raw/`) are kept locally and are **not** published. The slides forbid redistribution, so every figure is redrawn.

## Build locally

Needs Node 22+.

```bash
bash site/build.sh --serve   # http://localhost:8080
```

Checks:

```bash
python3 tools/check_links.py
python3 tools/readability.py
```
