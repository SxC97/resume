# resume

Single source of truth for Shrey Choudhary's resume. `resume.md` in; the site at [hire.shreyc.me](https://hire.shreyc.me), a print-perfect PDF and a link-preview card out.

## Edit

Edit `resume.md`. The frontmatter carries name, headline, contact links and the metric strip; the body is Markdown. Entry sublines use the form `*Role* :: Dates`, which renders as a role/dates row.

Two conventions worth knowing:

- **`## Summary`** is peeled out of the document and set as the lede under the name (it is also the page description and the card's thesis), so it should stand alone as one paragraph.
- **`metrics: 150+ | automation tools; 17K+ | projects audited`** is the four-cell strip under the lede. `value | label`, separated by `;`. It is screen-only, since the bullets already carry those numbers in the PDF.

## Build locally

```sh
python3 -m pip install markdown
python3 build.py          # writes dist/index.html, dist/og.html, dist/favicon.svg
python3 build.py --pdf    # also renders dist/resume.pdf (needs Chrome)
```

`og.png` (the 1200x630 link card) is a screenshot of `dist/og.html`, taken by CI with Chrome. To check it locally:

```sh
google-chrome --headless=new --hide-scrollbars \
  --screenshot=dist/og.png --window-size=1200,630 "file://$PWD/dist/og.html"
```

## Reader features

The page is a document first: everything below is progressive enhancement, and none of it reaches the PDF.

- **Sections collapse** from the chevron on each heading, and the collapsed set is remembered in `localStorage`. They ship expanded in the HTML and are only hidden once the script runs, so no-JS readers, crawlers and the print pass see every word; `@media print` forces them open regardless.
- **Text size** with `A−` / `A+` sets a `--scale` multiplier on `:root` (0.9–1.25), remembered between visits. Print resets it to 100% so the PDF is unaffected.
- **Section nav**: at ≥1160px the rail hangs in the page margin so the document column keeps its width and alignment; below that the same links are a wrapping row of chips. The current section is marked as you scroll.
- **The `#` on a heading** copies a deep link to that section (falls back to setting the hash when the clipboard is unavailable).
- **A 2px ochre progress hairline** tracks reading position.
- **Hover**: entries take a warm tint and an ochre edge, chips and nav items respond. All of it sits under `prefers-reduced-motion`, which switches transitions off.
- **Source** in the footer links back to this repo.

The `facts:` frontmatter field is the screening counterpart to `metrics:`: `facts: <statement>; <statement>; …` renders as one dotted italic line under the lede. It answers what a recruiter screens on before reading a bullet — role families, relocation, work authorization — so keep each clause short and concrete.

## Deploy

Push to `main`. GitHub Actions builds the site, the PDF and the link card, and deploys to GitHub Pages. Custom domain `hire.shreyc.me` (Cloudflare CNAME to `sxc97.github.io`, DNS-only).

## Design notes

One paper, one ink, one accent: parchment `#f4efe7`, iron ink `#1e1e1e`, red ochre `#933a16`, set entirely in **Literata** (self-hosted from `assets/fonts`, SIL OFL, licence beside the files). Double rules carry the sections instead of heavy borders, and the metric strip sits between two of them. Screen and print are one file: `@media print` drops to a plain white letter page, which is the artifact that gets forwarded. The link card in `templates/og.template.html` uses the same type and rules so a pasted link and the page it opens look like one document.

The palette and type come from the Symbolics brief (`Projects/youtube-channel/symbolics-brand.md`), used with two deliberate departures: no gold and no teal (the brief forbids gold and the cross-channel guide would allow ≤10% linework; red ochre leads alone), and the eye mark stays with the channel, because it turns to mush at favicon size. The tab icon is the Literata `S` extracted as a vector path, so it needs no webfont.
