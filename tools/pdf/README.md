# Printable PDF

Builds a printable snapshot of the handbook in both languages: a cover, a
contents page and the sections in a fixed order (`ORDER` in `build_book.py`).
Internal links become plain text, and Mermaid diagrams become pictures.

```
tools/pdf/build.sh
```

Output: `dist/OSINT_Handbook.pdf` and `dist/OSINT_Handbook_UA.pdf`. Neither
`dist/` nor `tools/pdf/.build/` is committed.

## Requirements

- Python 3 with `markdown` (`pip install markdown`)
- Node with Playwright and Chromium
- DejaVu fonts
- Mermaid CLI (`mmdc`) for the diagrams. Without it the build still runs, but
  diagrams stay as source code.

## When a file is added

A new section appears in the PDF only after it is added to `ORDER` in
`build_book.py`. The Ukrainian build reads the same paths under `uk/`.
