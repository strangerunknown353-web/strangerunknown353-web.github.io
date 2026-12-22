# Audit after stage 8

22 December 2026.

**Healthy:** 55 pages, no known errors, download statistics are updated automatically, no analytics, no secrets.

| Gap | Done in stage 9 |
|---|---|
| Nobody noticed when a new file on MCPEDL made a page outdated | Weekly comparison, email if something is new |
| Mistakes in links or titles were found only by hand | `tools/check_site.py`, runs after every change |
| Collecting facts for a new project took hours | `tools/inspect_pack.py` reads version, minimum, commands, recipes, license and author from the file |
| The contact form was only for bugs | Four topics: bug, download, mistake, idea. Tutorials link to it with the page filled in |
| Questions from players weren't answered on the pages | Four answers added (below) |

## What players write (public comments on MCPEDL)
- "Add gameplay images", and two comments that make fun of an AI thumbnail → **real screenshots are the most requested improvement**
- Two people looked for a minimap in Wayfinder → answered on the page. The MCPEDL text still promises one
- The rail menu opened when placing rails by hand → fixed in 2.0, now explained
- Ores glow only nearby → scan range explained
- Will Health Bar slow down my server? → honest answer added
