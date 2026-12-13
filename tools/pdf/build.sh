#!/usr/bin/env bash
# Build both PDFs into dist/. Run from anywhere.
set -euo pipefail
cd "$(dirname "$0")/../.."
mkdir -p dist tools/pdf/.build
python3 tools/pdf/build_book.py en tools/pdf/.build/book-en.html
python3 tools/pdf/build_book.py ua tools/pdf/.build/book-ua.html
node tools/pdf/render.js tools/pdf/.build/book-en.html dist/OSINT_Handbook.pdf
node tools/pdf/render.js tools/pdf/.build/book-ua.html dist/OSINT_Handbook_UA.pdf
echo "done: dist/OSINT_Handbook.pdf, dist/OSINT_Handbook_UA.pdf"
