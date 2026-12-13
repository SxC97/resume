#!/usr/bin/env python3
"""Build the resume site: resume.md -> dist/index.html (+ optional PDF via Chrome)."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
DIST = ROOT / "dist"


def parse_frontmatter(text: str):
    if not text.startswith("---"):
        return {}, text
    end = text.index("\n---", 3)
    fm_raw = text[3:end].strip("\n")
    body = text[end + 4:].lstrip("\n")
    fm = {}
    for line in fm_raw.splitlines():
        if ":" in line and not line.strip().startswith("#"):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm, body


def contact_html(fm):
    parts = []
    if fm.get("location"):
        parts.append(fm["location"])
    if fm.get("email"):
        parts.append(f'<a href="mailto:{fm["email"]}">{fm["email"]}</a>')
    if fm.get("phone"):
        parts.append(f'<a href="tel:{re.sub(r"[^0-9+]", "", fm["phone"])}">{fm["phone"]}</a>')
    if fm.get("linkedin"):
        parts.append(f'<a href="{fm["linkedin"]}">LinkedIn</a>')
    if fm.get("github"):
        parts.append(f'<a href="{fm["github"]}">GitHub</a>')
    if fm.get("website"):
        parts.append(f'<a href="{fm["website"]}">{fm["website"].replace("https://", "")}</a>')
    return " · ".join(parts)


def preprocess(body: str) -> str:
    """`*Role* :: Dates` lines become a role/dates flex row."""
    out = []
    for line in body.splitlines():
        m = None if line.lstrip().startswith("-") else re.match(r"^(.*?) :: (.+)$", line)
        if m:
            left, right = m.group(1).strip(), m.group(2).strip()
            left = re.sub(r"^\*(.+)\*$", r"\1", left)
            right = re.sub(r"^\*(.+)\*$", r"\1", right)
            out.append(
                f'<p class="entry-meta"><span class="entry-role">{left}</span>'
                f'<span class="entry-dates">{right}</span></p>'
            )
        else:
            out.append(line)
    return "\n".join(out)


def main():
    import markdown

    fm, body = parse_frontmatter((ROOT / "resume.md").read_text())
    content = markdown.markdown(preprocess(body), extensions=["extra", "sane_lists"])
    css = (ROOT / "styles" / "resume.css").read_text()
    tpl = (ROOT / "templates" / "index.template.html").read_text()
    html = (
        tpl.replace("{{name}}", fm.get("name", "Resume"))
        .replace("{{headline}}", fm.get("headline", ""))
        .replace("{{contact}}", contact_html(fm))
        .replace("{{styles}}", css)
        .replace("{{content}}", content)
    )
    DIST.mkdir(exist_ok=True)
    (DIST / "index.html").write_text(html)
    (DIST / "CNAME").write_text("hire.shreyc.me\n")
    print(f"wrote {DIST / 'index.html'} ({len(html)} bytes)")

    if "--pdf" in sys.argv:
        chrome = (
            shutil.which("google-chrome")
            or shutil.which("chromium")
            or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        )
        subprocess.run(
            [
                chrome,
                "--headless=new",
                "--no-sandbox",
                "--no-pdf-header-footer",
                f"--print-to-pdf={DIST / 'resume.pdf'}",
                f"file://{DIST / 'index.html'}",
            ],
            check=True,
        )
        print(f"wrote {DIST / 'resume.pdf'}")


if __name__ == "__main__":
    main()
