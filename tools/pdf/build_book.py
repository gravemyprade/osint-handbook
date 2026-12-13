#!/usr/bin/env python3
"""Build a printable HTML of the handbook, one language at a time.

Usage (from the repository root):
    python3 tools/pdf/build_book.py en tools/pdf/.build/book-en.html
    python3 tools/pdf/build_book.py ua tools/pdf/.build/book-ua.html

Mermaid diagrams are rendered to PNG with `mmdc` (Mermaid CLI) if it is
installed. Without it, the diagram source is kept as a code block and a
warning is printed. See tools/pdf/README.md.
"""
import datetime
import hashlib
import html
import pathlib
import re
import shutil
import subprocess
import sys

import markdown

REPO = pathlib.Path(__file__).resolve().parents[2]
LANG = sys.argv[1]            # en | ua
OUT = pathlib.Path(sys.argv[2]).resolve()
ROOT = REPO if LANG == "en" else REPO / "uk"
BUILD = REPO / "tools" / "pdf" / ".build" / "diagrams"
BUILD.mkdir(parents=True, exist_ok=True)

ORDER = [
    "README.md", "STATUS.md",
    "method/flow.md", "method/verification.md", "method/sources.md",
    "method/attribution.md", "method/hypotheses.md", "method/admissibility.md",
    "method/ai-workflow.md",
    "checklists/identification.md", "checklists/person.md", "checklists/legal-entity.md",
    "registries/ukraine.md", "registries/ukraine-index.md", "registries/international.md",
    "templates/case.md", "cases/README.md", "references.md",
]

STR = {
    "en": dict(title="OSINT Handbook",
               sub="Working method for open-source research and due diligence",
               toc="Contents", snap="Printed snapshot"),
    "ua": dict(title="OSINT Handbook",
               sub="Робочий метод дослідження у відкритих джерелах і due diligence",
               toc="Зміст", snap="Друкований зріз"),
}[LANG]

LINK = re.compile(r"\[([^\]]+)\]\((?!https?://|mailto:)[^)]+\)")
MERMAID = re.compile(r"```mermaid\n(.*?)```", re.S)
MMDC = shutil.which("mmdc")
if not MMDC:
    print("warning: mmdc not found, diagrams stay as source code", file=sys.stderr)


def render_diagram(src: str) -> str:
    """Render one Mermaid block to PNG; return an <img> tag or the source as code."""
    if not MMDC:
        return f"```\n{src}```"
    name = hashlib.sha1(src.encode()).hexdigest()[:12]
    mmd, png = BUILD / f"{name}.mmd", BUILD / f"{name}.png"
    if not png.exists():
        mmd.write_text(src)
        subprocess.run([MMDC, "-i", str(mmd), "-o", str(png), "-b", "white", "-s", "2", "-w", "1100"],
                       check=True, capture_output=True)
    return f'<p class="dia"><img src="file://{png}"></p>'


def convert(path: pathlib.Path, idx: int):
    text = path.read_text()
    title = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), path.stem)
    body = "\n".join(l for l in text.splitlines() if not l.startswith("# "))
    # internal links become plain text: a printed page has nothing to click
    body = LINK.sub(lambda m: m.group(1), body)
    # diagrams: swap the source for the rendered picture
    body = MERMAID.sub(lambda m: render_diagram(m.group(1)), body)
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])
    return title, (f'<section id="sec{idx}"><p class="path">{html.escape(str(path.relative_to(ROOT)))}</p>'
                   f'<h1>{html.escape(title)}</h1>{md.convert(body)}</section>')


CSS = """
@page { size:A4; margin:18mm 18mm 16mm; }
body { font-family:"DejaVu Serif",Georgia,serif; font-size:10pt; line-height:1.5; color:#17202e; margin:0; }
h1 { font-family:"DejaVu Sans",Arial,sans-serif; font-size:17pt; margin:0 0 4mm; letter-spacing:-.3px; }
h2 { font-family:"DejaVu Sans",Arial,sans-serif; font-size:12pt; margin:7mm 0 2.5mm; color:#2b3a52; }
h3 { font-family:"DejaVu Sans",Arial,sans-serif; font-size:10.5pt; margin:5mm 0 2mm; color:#2b3a52; }
p,li { orphans:2; widows:2; }
p { margin:0 0 2.8mm; }
ul,ol { margin:0 0 3mm; padding-left:6mm; }
li { margin-bottom:1.2mm; }
code { font-family:"DejaVu Sans Mono",monospace; font-size:8.8pt; background:#eef1f6; padding:.3mm 1mm; }
pre { background:#f4f6fa; padding:3mm; font-size:8.5pt; white-space:pre-wrap; overflow-wrap:anywhere; }
table { border-collapse:collapse; width:100%; font-size:8.8pt; margin:0 0 4mm; }
th,td { border:.5px solid #c3ccda; padding:1.6mm 2mm; vertical-align:top; text-align:left; }
th { background:#eef1f6; font-family:"DejaVu Sans",Arial,sans-serif; }
blockquote { margin:0 0 3mm; padding-left:3mm; border-left:2px solid #b9c3d4; color:#4a5568; }
a { color:#17202e; text-decoration:none; }
section { page-break-before:always; }
.path { font-family:"DejaVu Sans Mono",monospace; font-size:8pt; color:#7a869a; margin:0 0 1mm; letter-spacing:.3px; }
.cover { page-break-after:always; }
.cover h1 { font-size:26pt; margin-top:55mm; }
.cover .sub { font-size:11pt; color:#4a5568; margin-bottom:3mm; }
.cover .meta { font-size:9pt; color:#7a869a; }
.toc ol { list-style:none; padding:0; }
.toc li { margin-bottom:2mm; }
.toc .t { font-family:"DejaVu Sans",Arial,sans-serif; font-size:10pt; }
.toc .p { display:block; font-family:"DejaVu Sans Mono",monospace; font-size:8pt; color:#7a869a; }
.dia { text-align:center; page-break-inside:avoid; margin:4mm 0; }
.dia img { max-width:100%; max-height:225mm; }
"""

secs, toc = [], []
for i, rel in enumerate(ORDER):
    p = ROOT / rel
    if not p.exists():
        print(f"warning: {rel} not found in {ROOT.relative_to(REPO.parent)}", file=sys.stderr)
        continue
    t, h = convert(p, i)
    secs.append(h)
    toc.append(f'<li><a href="#sec{i}"><span class="t">{html.escape(t)}</span>'
               f'<span class="p">{html.escape(rel)}</span></a></li>')

today = datetime.date.today().isoformat()
doc = (f'<!doctype html><html lang="{"uk" if LANG == "ua" else "en"}"><head><meta charset="utf-8">'
       f'<title>{STR["title"]}</title><style>{CSS}</style></head><body>'
       f'<div class="cover"><h1>{STR["title"]}</h1><p class="sub">{STR["sub"]}</p>'
       f'<p class="meta">Yaroslav Hlushko &middot; github.com/gravemyprade/osint-handbook<br>'
       f'{STR["snap"]}, {today}</p></div>'
       f'<section id="toc" class="toc"><h1>{STR["toc"]}</h1><ol>{"".join(toc)}</ol></section>'
       + "".join(secs) + "</body></html>")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(doc)
print(OUT, len(secs), "sections")
