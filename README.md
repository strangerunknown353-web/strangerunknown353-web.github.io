# CarbodiumMc.github.io

Live at https://strangerunknown353-web.github.io/CarbodiumMc.github.io/

Website for **CarbodiumMc**: free Minecraft Bedrock addons, maps and skins.
Plain HTML + CSS + a little JavaScript. No build step: edit a file, push, and GitHub Pages updates.

## Files
| File | What it is |
|---|---|
| `index.html` | Home: banner, intro, **Mods & Addons / Maps / Skins** sections, Why my addons, Subscribe + Discord |
| `addons/*.html` | One page per addon |
| `about.html`, `install.html`, `contact.html`, `privacy.html`, `404.html` | Other pages |
| `style.css` | All styling (colors are at the top in `:root`) |
| `script.js` | Menu, animations and the **`PROJECTS` list** |
| `sitemap.xml`, `robots.txt` | For Google |
| `ads.txt` | For Google AdSense (fill in after approval) |

## Add a new addon, map or skin pack
1. Open `script.js` and copy a block in the `PROJECTS` list. Set `type` to `"addon"`, `"map"` or `"skin"`.
2. Copy an existing page (e.g. `addons/smart-miner.html`) to `addons/`, `maps/` or `skins/` as `<slug>.html`, then edit the title, meta description, JSON-LD, text and links.
3. Add the page URL to `sitemap.xml`.

Maps and Skins show "Coming soon" until they have an entry.

## Placeholders to fill in
- Download links: search for `PUT LINK HERE` in `addons/*.html`.
- Images: replace the SVGs in `images/addons/` with real screenshots/thumbnails (if you use `.jpg`/`.png`, update the file names in the page and in `script.js`).
- YouTube videos: search for `YOUTUBE VIDEO` in `addons/*.html`.
- AdSense: search for `GOOGLE ADSENSE` (in `<head>`) and `AD SLOT` (in the page body).
