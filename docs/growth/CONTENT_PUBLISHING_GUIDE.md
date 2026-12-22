# Publishing guide

## New project
1. Upload it to CurseForge and MCPEDL first.
2. Send Claude the MCPEDL link and 2 to 5 screenshots, or say "Refresh". That's all you have to do.
3. By hand: `python tools/inspect_pack.py <file>`, then follow "Add a project" in `README.md` and `PROJECT_PAGE_CHECKLIST.md`.

## New version of a project
Say "Refresh" and write one or two sentences about what changed. Without them, the changelog says that no notes were published.

## New tutorial or development article
Add an entry to `tutorials.py` or `dev.py`. One page answers one question. Before writing, check whether an existing page can be extended.
Each needs: the problem in the first two sentences, steps, one real example, common mistakes, and an honest note on how it was checked.

## Where shared things live
| What | File |
|---|---|
| Menu and footer | `NAV` and `footer()` in `build.py` |
| Groups of addons | `GROUPS`, `GROUP_OF` in `docs.py` |
| Topics of tutorials and articles | `CATS` in `tutorials.py` and `dev.py` |
| Tested Minecraft version | `TESTED` in `build.py` |
| Titles, descriptions, sitemap, structured data | made by the build from the entries above |
