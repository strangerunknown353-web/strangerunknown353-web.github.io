# Working on this website

Static site for the Minecraft Bedrock creator CarbodiumMc, published by GitHub Pages from `main`. Everything on `main` is public. How to edit: `README.md`.

## Rules
- Edit `tools/site/*`, then run `python tools/site/build.py` and `python tools/check_site.py`. Never edit generated HTML.
- Facts come from the pack files or the creator, never from guesses. No invented tests, reviews, numbers or experiences.
- Only the name "CarbodiumMc" may appear. Pack files and MCPEDL pictures sometimes contain a private name: check before publishing.
- Label pictures: "shot" only for real in-game screenshots, "art" for everything else.
- Don't change page addresses or download links, and don't remove projects without asking.
- No analytics or new outside services without approval. If one is added or removed, update the privacy page.
- Tested version: `TESTED` in `build.py`. The creator tests on MCPE.
- Reports and plans are in `docs/` on the working branch, not on `main`.

## When the creator says "Refresh"
1. Pull. Check that the last runs of "Update download stats" and "Check site" succeeded.
2. `python tools/check_site.py --projects` shows new files on MCPEDL. Also look at https://mcpedl.com/user/carbodiummc/ for new projects.
3. For each new file: download it, run `python tools/inspect_pack.py <file>`, update `projects.py` and `docs.py`, and add a changelog line with the real date.
4. Build, check, publish, look at the live site, and report what changed.
