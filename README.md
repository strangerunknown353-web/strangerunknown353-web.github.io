# CarbodiumMc.github.io

Live at https://strangerunknown353-web.github.io/

Website for **CarbodiumMc**: free Minecraft Bedrock addons, maps and skins.
Plain HTML, CSS and a little JavaScript, with no frameworks.

## How the site is built
The HTML pages, `script.js`, `sitemap.xml` and `images/thumbs/` are **generated**. Don't edit them by hand: the next build overwrites them.

```
pip install pillow
python tools/site/build.py
```

| Edit this | To change |
|---|---|
| `tools/site/projects.py` | Projects, featured picks, homepage guides and development notes |
| `tools/site/docs.py` | Project page details (how to use, pictures, limits, fixes, changelog, files, related) and the addons, maps and skins pages |
| `tools/site/tutorials.py` | Tutorials: text, topics, search words, related links, sources |
| `tools/site/dev.py` | Development articles, tool links, and which project links to which article |
| `tools/site/examples/` | The example addon shown in the development articles |
| `tools/site/build.py` | Page layouts and text on About, Contact, FAQ, Install and Privacy |
| `tools/site/script_template.js` | Browser code: menu, search, filters, stats, ad unit ID (`ADS.slot`) |
| `style.css` | All styling (colors at the top in `:root`) |
| `fonts/` | The two fonts and their licences |

GitHub Pages serves the generated files directly, so it needs no build step.

## Add a project
1. Add images to `images/projects/`: `<slug>-cover.webp` (up to 1280px wide), `<slug>-card.webp` (640px) and `<slug>-og.jpg`.
2. Copy an entry in `PROJECTS` in `tools/site/projects.py` and edit it.
3. Add the same slug to `DOCS` and `GROUP_OF` in `tools/site/docs.py`. The top of that file explains every field. Leave out what you don't know: the page skips that section.
4. Run the build, check the page, then commit.

Only state versions, features and limits that the project's files or description confirm. The minimum version is `min_engine_version` in the pack's `manifest.json`.

If the cover is wide, set a square crop for it in `THUMB_CROPS`.

## Add pictures to a project page
Save each picture twice in `images/gallery/`: `<slug>-1.webp` (up to 1400px wide) and `<slug>-1-s.webp` (700px).
Then add it to `images` in `docs.py`. Use `"shot"` only for real in-game screenshots and `"art"` for anything drawn or edited.

## Add a tutorial
Add an entry to `TUTORIALS` in `tools/site/tutorials.py`; the top of the file explains the fields. Say in `checked` how you checked it. Set `updated` only when the content really changes. The tutorials page, search, sitemap and related links follow from the build. To show it on the homepage, add its slug to `GUIDES` in `projects.py`.

## Add a development article
Add an entry to `ARTICLES` in `tools/site/dev.py`. It has the fields of a tutorial plus `level`, `needs` and `applies`. Show code with `("file", "ember_charm_bp/...")` so the page always contains the file that was checked. After changing an example, check it again:

```
npx tsc                                  # scripts, with the type definitions for the versions in the manifest
npx mct validate all -i <folder> -o report   # packs, from @minecraft/creator-tools
```

## Release a new version
Update `version` (and `mc`) in `projects.py`, then `min`, `files` and a new line at the top of `history` in `docs.py`. Then build.

## Sitemap dates and preview pictures
The build compares each page's text with `tools/site/lastmod.json` and changes its date in the sitemap only when the text really changed. Commit that file. Preview pictures for articles (`images/social/`) are drawn from their titles.

To publish data about a project's video, add `"video_date": "YYYY-MM-DD"` (the real upload date on YouTube) next to `"video"` in `projects.py`.

## Check the site
```
python tools/check_site.py              # links, titles, pictures, structured data, sitemap
python tools/check_site.py --projects   # also: does MCPEDL have newer files?
python tools/inspect_pack.py <file>     # version, minimum, commands, recipes, license of a pack
```
GitHub runs the first one after every change and the second one every Monday (`.github/workflows/check-site.yml`). If something is wrong, the run fails and the owner gets an email. When you add a new version, move the old file name to `OLD_FILES` in `docs.py`.

## Search
The search panel (header button, home page box, `/` or Ctrl+K) searches everything in `PROJECTS` plus the pages
listed in `PAGES` in `script.js`. New projects show up in search automatically.

## Download counts and ratings
`data/stats.json` holds each project's downloads, MCPEDL star rating and last-update date.
`.github/workflows/update-stats.yml` refreshes it every 3 hours by running `tools/update_stats.py`,
which reads the MCPEDL link on each project page (new pages are tracked automatically).
It also keeps 40 days of daily download history, used for the "+N this week" numbers and the Trending row.
Run it by hand any time: GitHub → Actions → "Update download stats" → Run workflow.
