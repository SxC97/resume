#!/usr/bin/env python3
"""Verify the built resume PDF: page count, asterisk leakage, and page-2 extraction for review."""
import re
from pathlib import Path

from pypdf import PdfReader, PdfWriter

DIST = Path(__file__).resolve().parent.parent / "dist"
SCRATCH = Path("/opt/data/cache/scratch")

reader = PdfReader(DIST / "resume.pdf")
text = "".join((page.extract_text() or "") for page in reader.pages)
asterisks = re.findall(r"\*[^*\n]{0,80}\*", text)
print(f"pages: {len(reader.pages)}")
print(f"page size: {reader.pages[0].mediabox}")
print(f"asterisk pairs: {len(asterisks)}")
for hit in asterisks[:8]:
    print("  leaked:", hit[:90])

if len(reader.pages) > 1:
    writer = PdfWriter()
    writer.add_page(reader.pages[1])
    out = SCRATCH / "resume-p2.pdf"
    with open(out, "wb") as fh:
        writer.write(fh)
    print(f"page-2 extracted -> {out}")

html = (DIST / "index.html").read_text()
html_asterisks = re.findall(r"\*[^*\n]{0,50}\*", html)
print(f"asterisk pairs in html: {len(html_asterisks)}")
