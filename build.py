#!/usr/bin/env python3
"""Build the resume site: resume.md -> dist/index.html, dist/og.html (+ optional PDF via Chrome)."""
import datetime
import re
import shutil
import subprocess
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
SITE = "https://hire.shreyc.me/"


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
        parts.append(f"<span>{fm['location']}</span>")
    if fm.get("email"):
        parts.append(f'<span><a href="mailto:{fm["email"]}">{fm["email"]}</a></span>')
    if fm.get("phone"):
        parts.append(
            f'<span><a href="tel:{re.sub(r"[^0-9+]", "", fm["phone"])}">{fm["phone"]}</a></span>'
        )
    if fm.get("linkedin"):
        parts.append(f'<span><a href="{fm["linkedin"]}">LinkedIn</a></span>')
    if fm.get("github"):
        parts.append(f'<span><a href="{fm["github"]}">GitHub</a></span>')
    if fm.get("website"):
        parts.append(
            f'<span><a href="{fm["website"]}">{fm["website"].replace("https://", "")}</a></span>'
        )
    return '<span class="sep">·</span>'.join(parts)


def contact_plain(fm):
    """The same line for the link card, where links are not clickable."""
    parts = []
    if fm.get("location"):
        parts.append(fm["location"])
    if fm.get("email"):
        parts.append(fm["email"])
    for key in ("linkedin", "github", "website"):
        if fm.get(key):
            parts.append(re.sub(r"^https?://(www\.)?", "", fm[key]).rstrip("/"))
    return "   ·   ".join(parts)


def split_summary(body):
    """Peel the Summary section out of the document; it becomes the lede under the name."""
    m = re.search(r"^## Summary[ \t]*\n(.*?)(?=^## )", body, re.S | re.M)
    if not m:
        return "", body
    return m.group(1).strip(), body[: m.start()] + body[m.end():]


def plain(text):
    text = re.sub(r"[*_`]", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def inline(md_text):
    """Markdown paragraph -> inline HTML with the outer <p> removed."""
    html = markdown.markdown(md_text).strip()
    m = re.fullmatch(r"<p>(.*)</p>", html, re.S)
    return m.group(1).strip() if m else html


def metrics(fm):
    """`metrics: 150+ | automation tools; 17K+ | projects audited` -> [(value, label)]."""
    out = []
    for chunk in fm.get("metrics", "").split(";"):
        chunk = chunk.strip()
        if not chunk:
            continue
        value, sep, label = chunk.partition("|")
        out.append((value.strip(), label.strip()))
    return out


def facts_html(fm) -> str:
    """`facts: a; b; c` in frontmatter becomes one scannable line of screening answers."""
    raw = (fm.get("facts") or "").strip()
    if not raw:
        return ""
    parts = [p.strip() for p in raw.split(";") if p.strip()]
    out = []
    for i, part in enumerate(parts):
        if i:
            out.append('<span class="sep">·</span>')
        out.append(f"<span>{inline(part)}</span>")
    return "".join(out)


def chips_html(cells, cls="chip"):
    return "".join(
        f'<div class="{cls}"><b>{v}</b><span>{l}</span></div>' for v, l in cells
    )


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


NAV_LABELS = {
    "Selected Projects": "Projects",
    "Certifications and Education": "Education",
}


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", text).lower()).strip("-")


def wrap_entries(html: str) -> str:
    """Group each <h3> and everything under it into a hoverable block."""
    parts = re.split(r"(?=<h3>)", html)
    return "".join(
        f'<div class="entry">{part}</div>' if part.lstrip().startswith("<h3>") else part
        for part in parts
    )


def split_sections(html: str):
    """Split the body on <h2> and return (nav links, section markup).

    Sections arrive expanded and are only collapsed by the script, so a reader
    without JavaScript (or a crawler, or the printer) still gets every word.
    """
    nav, sections = [], []
    for chunk in re.split(r"(?=<h2>)", html):
        if not chunk.strip():
            continue
        match = re.match(r"<h2>(.*?)</h2>", chunk, re.S)
        if not match:
            sections.append(chunk)
            continue
        title = re.sub(r"<[^>]+>", "", match.group(1)).strip()
        label = NAV_LABELS.get(title, title)
        sid = slugify(label)
        nav.append(f'<a class="toc-link" href="#{sid}">{label}</a>')
        sections.append(
            f'<section class="sec" id="{sid}">'
            f'<h2><span class="sec-label">{title}</span>'
            f'<button class="sec-toggle" type="button" aria-expanded="true" '
            f'aria-controls="{sid}-body"><span class="chev" aria-hidden="true"></span>'
            f'<span class="sr-only">Collapse {title}</span></button>'
            f'<a class="anchor" href="#{sid}" aria-label="Link to {title}">#</a></h2>'
            f'<div class="sec-body" id="{sid}-body">{wrap_entries(chunk[match.end():])}</div>'
            f"</section>"
        )
    return "".join(nav), "".join(sections)


def main():
    fm, body = parse_frontmatter((ROOT / "resume.md").read_text())
    summary_md, rest_md = split_summary(body)
    rendered = markdown.markdown(preprocess(rest_md), extensions=["extra", "sane_lists"])
    nav, content = split_sections(rendered)
    css = (ROOT / "styles" / "resume.css").read_text()
    updated = datetime.date.today().strftime("%B %Y")
    cells = metrics(fm)
    description = plain(summary_md)

    html = (
        (ROOT / "templates" / "index.template.html")
        .read_text()
        .replace("{{name}}", fm.get("name", "Resume"))
        .replace("{{headline}}", fm.get("headline", ""))
        .replace("{{description}}", description)
        .replace("{{contact}}", contact_html(fm))
        .replace("{{thesis}}", inline(summary_md))
        .replace("{{chips}}", chips_html(cells))
        .replace("{{nav}}", nav)
        .replace("{{facts}}", facts_html(fm))
        .replace("{{email}}", fm.get("email", ""))
        .replace("{{styles}}", css)
        .replace("{{content}}", content)
        .replace("{{updated}}", updated)
        .replace("{{site}}", SITE)
    )

    og_html = (
        (ROOT / "templates" / "og.template.html")
        .read_text()
        .replace("{{name}}", fm.get("name", "Resume"))
        .replace("{{headline}}", fm.get("headline", ""))
        .replace("{{contact_plain}}", contact_plain(fm))
        .replace("{{thesis}}", plain(summary_md))
        .replace("{{chips}}", chips_html(cells, "metric"))
        .replace("{{site_short}}", re.sub(r"^https?://", "", SITE).rstrip("/"))
        .replace("{{updated}}", updated)
    )

    DIST.mkdir(exist_ok=True)
    (DIST / "index.html").write_text(html)
    (DIST / "og.html").write_text(og_html)
    (DIST / "CNAME").write_text("hire.shreyc.me\n")
    shutil.copyfile(ROOT / "assets" / "favicon.svg", DIST / "favicon.svg")
    fonts_dst = DIST / "fonts"
    fonts_dst.mkdir(exist_ok=True)
    for font in (ROOT / "assets" / "fonts").iterdir():
        shutil.copyfile(font, fonts_dst / font.name)
    print(f"wrote {DIST / 'index.html'} ({len(html)} bytes)")
    print(f"wrote {DIST / 'og.html'} ({len(og_html)} bytes)")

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
