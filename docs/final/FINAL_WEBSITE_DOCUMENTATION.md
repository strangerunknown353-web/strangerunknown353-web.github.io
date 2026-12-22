# How the website works

- **Hosting:** GitHub Pages from the branch `main`. Every push publishes in about a minute. Reports and prompts (`docs/`, `AUDIT_REPORT.md`) stay on the working branch, because everything on `main` is public on the site.
- **Build:** `python tools/site/build.py` writes all HTML, `script.js`, the sitemap and preview pictures. How to add projects, tutorials, articles and pictures: `README.md`.

| Address | Content | Edit in |
|---|---|---|
| `/` | Home | `build.py`, `projects.py` |
| `/addons/`, `/maps/`, `/skins/` | Lists and 21 project pages | `projects.py`, `docs.py` |
| `/tutorials/` | 12 tutorials and map guides | `tutorials.py` |
| `/development/` | 9 articles | `dev.py`, `examples/` |
| `about`, `contact`, `privacy`, `terms`, `faq`, `install` | Information | `build.py` |

- **Numbers:** `.github/workflows/update-stats.yml` reads downloads and ratings from MCPEDL into `data/stats.json`.
- **SEO:** see `docs/seo/`. **Quality:** see `docs/quality/`.

## Maintenance
- After releasing a version: update `projects.py` and `docs.py`, build, push.
- Change `TESTED` in `build.py` when you test on a newer Minecraft version.
- Every three months: check whether tutorials still match the game.
- When a service is added or removed: update the privacy policy.

## Content strategy
Quality before quantity: one good page a month is enough. Best sources: questions players ask on Discord and MCPEDL, new versions, and problems solved while making an addon.
