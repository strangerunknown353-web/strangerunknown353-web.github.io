# CarbodiumMc.github.io

Live at https://strangerunknown353-web.github.io/

Website for **CarbodiumMc**: free Minecraft Bedrock addons, maps and skins.
Plain HTML + CSS + a little JavaScript. No build step: edit a file, push, and GitHub Pages updates.

## How the site is built
The HTML pages, `script.js`, `sitemap.xml` and `images/thumbs/` are **generated**. Don't edit them by hand: the next build overwrites them.

```
pip install pillow
python tools/site/build.py
```

| Edit this | To change |
|---|---|
| `tools/site/projects.py` | Projects, featured picks, homepage guides and development notes |
| `tools/site/build.py` | Page layouts and text on About, Contact, FAQ, Install and Privacy |
| `tools/site/script_template.js` | Browser code: menu, search, filters, stats, ad unit ID (`ADS.slot`) |
| `style.css` | All styling (colors at the top in `:root`) |

GitHub Pages serves the generated files directly, so it needs no build step.

## Add a project
1. Add images to `images/projects/`: `<slug>-cover.webp` (up to 1280px wide), `<slug>-card.webp` (640px) and `<slug>-og.jpg`.
2. Copy an entry in `PROJECTS` in `tools/site/projects.py` and edit it. Only state versions and features the project's own description confirms.
3. Run the build, check the page, then commit.

If the cover is wide, set a square crop for it in `THUMB_CROPS`. To add a tutorial to the homepage, add a line to `GUIDES`.

## Search
The search panel (header button, home page box, `/` or Ctrl+K) searches everything in `PROJECTS` plus the pages
listed in `PAGES` in `script.js`. New projects show up in search automatically.

## Download counts and ratings
`data/stats.json` holds each project's downloads, MCPEDL star rating and last-update date.
`.github/workflows/update-stats.yml` refreshes it every 3 hours by running `tools/update_stats.py`,
which reads the MCPEDL link on each project page (new pages are tracked automatically).
It also keeps 40 days of daily download history, used for the "+N this week" numbers and the Trending row.
Run it by hand any time: GitHub → Actions → "Update download stats" → Run workflow.
