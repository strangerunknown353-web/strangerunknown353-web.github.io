# CarbodiumMc.github.io

Live at https://strangerunknown353-web.github.io/

Website for **CarbodiumMc**: free Minecraft Bedrock addons, maps and skins.
Plain HTML + CSS + a little JavaScript. No build step: edit a file, push, and GitHub Pages updates.

## Files
| File | What it is |
|---|---|
| `index.html` | Home: banner, stats, **Mods & Addons / Maps / Skins** sections, Why, YouTube + Discord |
| `addons/`, `maps/`, `skins/` | One page per project |
| `images/projects/` | Project images (`-card.webp` for cards, `-cover.webp` for pages, `-og.jpg` for social previews) |
| `about.html`, `install.html`, `contact.html`, `privacy.html`, `404.html` | Other pages |
| `style.css` | All styling (colors at the top in `:root`) |
| `script.js` | Menu, animations and the **`PROJECTS` list** |
| `sitemap.xml`, `robots.txt`, `ads.txt` | Google Search and AdSense |

## Add a new addon, map or skin pack
1. Open `script.js` and copy a block in the `PROJECTS` list. Set `type` to `"addon"`, `"map"` or `"skin"`.
2. Copy an existing page in the same folder (e.g. `addons/smart-miner.html`) to `<slug>.html` and edit the title,
   meta description, structured data (JSON-LD), download links and text.
3. Add images to `images/projects/` and the page URL to `sitemap.xml`.

## Optional extras
- Videos: search for `YOUTUBE VIDEO` in a project page.
- Screenshots gallery: search for `SCREENSHOTS` in a project page.
- AdSense: the script is in every page's `<head>` (Auto ads). For manual ad units, put your ad unit ID in
  `ADS.slot` at the top of `script.js`; every ad space on every page (2–3 per page, never on the 404) fills automatically.

## Search
The search panel (header button, home page box, `/` or Ctrl+K) searches everything in `PROJECTS` plus the pages
listed in `PAGES` in `script.js`. New projects show up in search automatically.

## Download counts and ratings
`data/stats.json` holds each project's downloads, MCPEDL star rating and last-update date.
`.github/workflows/update-stats.yml` refreshes it every 3 hours by running `tools/update_stats.py`,
which reads the MCPEDL link on each project page (new pages are tracked automatically).
It also keeps 40 days of daily download history, used for the "+N this week" numbers and the Trending row.
Run it by hand any time: GitHub → Actions → "Update download stats" → Run workflow.
`tools/sync_html.py` copies those numbers into the pages' built-in text (downloads, ratings, dates, home total),
so search engines and visitors without JavaScript see current numbers too. Run it after `update_stats.py`.
