# resume

Single source of truth for Shrey Choudhary's resume. `resume.md` in; the site at [hire.shreyc.me](https://hire.shreyc.me) and a print-perfect PDF out.

## Edit

Edit `resume.md`. The frontmatter carries name, headline and contact links; the body is Markdown. Entry sublines use the form `*Role* :: Dates`, which renders as a role/dates row.

## Build locally

```sh
python3 -m pip install markdown
python3 build.py          # writes dist/index.html
python3 build.py --pdf    # also renders dist/resume.pdf (needs Chrome)
```

## Deploy

Push to `main`. GitHub Actions builds the site and the PDF and deploys to GitHub Pages. Custom domain `hire.shreyc.me` (Cloudflare CNAME to `sxc97.github.io`, DNS-only).
