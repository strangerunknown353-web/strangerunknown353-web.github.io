# CarbodiumMc website audit

Audited 22 December 2026 at commit `8e1db92`, which was identical to the live site. Nothing on the website was changed.

## 1. Verdict

The site is technically healthy: it deploys, renders and links correctly. **The weak point is content.** Most project pages are shorter versions of your own MCPEDL listings, there are no screenshots of gameplay, and some facts are wrong. More pages will not fix that. First-hand material from you will.

## 2. Architecture and functionality

- Static HTML, one `style.css`, one `script.js`. No framework, database or dependencies. Hosted on GitHub Pages from `main` with `.nojekyll`.
- 28 pages: home, about, contact, install, FAQ, privacy, 404, and 21 projects (16 addons, 3 maps, 2 skin packs).
- `script.js` holds the `PROJECTS` list and builds cards, search, filters, sorting, Trending, charts and share buttons.
- `tools/update_stats.py`, run by GitHub Actions, reads MCPEDL and saves `data/stats.json`. It is scheduled every 3 hours; GitHub actually runs it a few times a day.
- AdSense script on every page except 404. The 1-3 reserved ad spaces per page stay hidden because `ADS.slot` is empty.
- Downloads are hosted on CurseForge and MCPEDL. The repository holds no addon files.

## 3. Problems by severity

### Critical

**C1. Wrong or unsupported facts on project pages.** These were introduced when the pages were written, by relying on MCPEDL's version tags instead of the requirements in your descriptions.

| Page | Site says | Your MCPEDL description says |
|---|---|---|
| Ryzen Glowing Ores | Bedrock 1.21 - 26.30 | 1.26.20 or newer |
| Ryzen Backpacks | 26.10 - 26.30; experiments "see install steps" | 1.21.80+; no experimental toggle |
| Ryzen Tree Capitator | Experiments "see install steps" | No toggles needed for the core mechanic |
| Custom Swords | Bedrock 26.30 | Targets 1.21.120 |
| Smart Storage Remastered | 26.0 - 26.30 | Minimum declared version 1.21.0 |
| Smart Miner | "tested to 26.30"; experiments "see install steps" | MCPEDL only tags versions; no test is documented. Your cover art says no toggles are required |
| ONEBLOCK: BEYOND, One Chunk | Version 1.0 | No version stated |
| Smart Builder | 26.30 | v3.1.0 lists no version |

Descriptions may themselves be out of date, so you need to confirm the correct values. The two numbering styles (1.26.x and 26.x) are also mixed.

**C2. Unsupported first-person claims.** You never supplied these statements, and they should be confirmed or removed:
- FAQ: "The questions I get most often on Discord and in comments"
- FAQ: "Most of my addons work on Realms". Home: most "work on phones, PC and Realms"
- Home: Discord is "where most updates start"
- About and home: most or all projects use the official Script API
- Privacy: EEA/UK visitors "will be asked for consent". This is true only if a consent message is enabled in AdSense.

**C3. The page source is not in the repository.** Pages are produced by a generator that exists only in the temporary Claude workspace, while `README.md` says to copy pages by hand. If that workspace is lost, every site-wide change means editing 28 files, and hand edits can be overwritten by the next regeneration.

### High

**H1. Project pages add little beyond MCPEDL.**
- Main content is 292-552 words. Roughly 15-40% is wording shared with other project pages.
- For 9 of 21 projects, the MCPEDL description is longer than the *whole* page here. Ryzen Dynamic Lights: about 1,490 words there, 418 here.
- Useful details were left out: recipes, commands, known issues, compatibility notes, and the Glowing Ores FAQ and changelog.

**H2. No gameplay evidence.** Every project page has exactly one image, its promotional cover. None has a screenshot. 9 of 21 have no project video: Smart Builder, Smart Miner, Smart Storage, Java Craft, all three maps and both skin packs.

**H3. No tutorials or development content.** The only guides are one install page and one FAQ. The site has no article showing your own expertise.

**H4. Thin trust pages.** About has about 105 words and Contact about 90. Discord is the only support route: no email, no licence or reuse terms, no statement on how projects are made, tested or supported.

### Medium

- **M1. Internal linking.** Without JavaScript, 10 project pages have no inbound link except the home page's `noscript` list. Related-project cards are generic, not related.
- **M2. Generic install steps** repeat across the 16 addon pages, and troubleshooting is the same answer each time.
- **M3. Search titles and descriptions.** 25 of 28 titles exceed 60 characters (longest 89) and 13 descriptions exceed 160, so Google may cut them. None are duplicated.
- **M4. Sitemap dates** all say 2026-11-29, although pages have changed since. Google ignores dates it finds unreliable.
- **M5. Baked numbers go stale.** The updater refreshes `stats.json` but not the numbers inside the HTML.
- **M6. Third-party characters.** Creepypasta Dimensions names characters that may be owned by others, such as Siren Head. Check that you are comfortable with this on a site carrying ads.

### Low

- Home page is 8 px too wide on 320 px screens.
- Contact page skips from h1 to h3. Contact and About have 16 HTML errors of one kind: headings and paragraphs inside `<span>`.
- 20 text links on two pages (including Privacy) are distinguished by colour alone.
- Google Fonts and CSS delay first paint. `icon-512.png` is 535 KB, `apple-touch-icon.png` 78 KB.
- `banner.png` and `logo.png` (5.4 MB) are not used by any page. Keep as originals; no speed effect.
- A few unused CSS rules. HowTo and FAQ structured data is valid but no longer earns special Google results for a site like this.

## 4. Why the content may look low-value

1. Much of it already exists, in more detail, on MCPEDL and CurseForge.
2. All project pages follow one template with repeated steps and answers.
3. Nothing proves first-hand use: no screenshots, test notes or development stories.
4. A visitor who does not want to download something has almost nothing to read.
5. Little information about who runs the site.

These are the likely reasons, not Google's stated ones. I have not seen your AdSense account or any rejection message.

## 5. Baseline test results

| Check | Result |
|---|---|
| Live files vs `main` | 113 of 113 served and identical |
| Latest GitHub Pages deployment | Success |
| Missing URL on live site | Correct 404 page |
| Internal links and anchors, 28 pages | No broken links |
| Sitemap, canonicals, robots.txt, ads.txt | All 27 indexable pages listed; canonicals correct; files live |
| Structured data | All blocks are valid JSON |
| MCPEDL project pages | 21 of 21 load |
| CurseForge links | 21 of 21 match the link MCPEDL records |
| Videos and thumbnails | 12 of 12 available; 11 on your channel, 1 credited tutorial |
| Image alt text, one h1 per page | Pass on all pages |
| HTML validation | 26 of 28 pages clean |
| axe accessibility, 375 and 1366 px | 2 rule types failed (see Low) |
| Layout at 320, 375, 768, 1366 px | Only failure: home page at 320 px |
| JavaScript errors | None |

Lighthouse, simulated mobile, one run each on a local copy:

| Page | Performance | Accessibility | Best practices | SEO | LCP |
|---|---|---|---|---|---|
| Home | 90 | 100 | 96 | 100 | 2.9 s |
| Smart Rail Builder | 87 | 100 | 96 | 100 | 3.9 s |
| Install | 92 | 100 | 96 | 100 | 3.0 s |

The ad script was blocked, so real scores with ads will be lower. There is no build process or test suite in the repository to run.

**Not checked:** CurseForge pages directly (they block automated visitors); downloading or running any addon; ads and the consent message; the HTTP to HTTPS redirect; whether the Discord invite is still valid (it redirects correctly); privacy-page outbound links; Safari, Firefox and real phones; Search Console and AdSense accounts.

## 6. GitHub Pages limits

- No server code, database or form handling, so on-site votes, comments and email forms need an outside service.
- Cache time is fixed at 10 minutes and response headers cannot be set.
- GitHub's Pages terms do not allow it to be used mainly as a commercial or online-business host. An addon portfolio with ads should be checked against them.
- AdSense approval of a `github.io` address is uncertain. A custom domain is the safer route and costs money each year.

## 7. Recommended order

| Step | Work | Main files |
|---|---|---|
| 0 | Correct C1 and C2; put the generator in the repository (C3) | project pages, `faq.html`, `index.html`, `about.html`, `README.md` |
| 1 | Homepage and navigation: 320 px fix, Guides entry, plain links to every project | `index.html`, `script.js` |
| 2 | Project documentation, five first: Smart Builder, Java Craft, Smart Miner, Smart Storage, Custom Swords. Recipes, commands, settings, known issues, screenshots, changelog | `addons/` |
| 3 | A small set of tested tutorials and troubleshooting guides | new `guides/` |
| 4 | Development articles from your real work | new `guides/` |
| 5 | About, Contact, licence and support policy, privacy accuracy | `about.html`, `contact.html`, `privacy.html` |
| 6 | Titles, descriptions, sitemap dates, related links | all pages |
| 7 | Fonts, icons, markup and link styling | `style.css`, `images/` |
| 8 | Full retest, then AdSense review request | - |

Do steps 2-5 before requesting an AdSense review. All existing URLs and download links stay as they are.

## 8. Needed from you

1. **Correct facts for the C1 table**, and which statements in C2 are true.
2. **Screenshots:** 3-5 in-game per project, starting with the five above. For addons, include the menu or item, it in use, and the result.
3. **Testing details:** devices and Minecraft versions you really tested, and whether you tried Realms, servers or consoles.
4. **Recipes, commands and known bugs** not already on MCPEDL.
5. **Development stories:** problems you solved, e.g. avoiding lag in Smart Builder, or what Bedrock would not allow in Java Craft.
6. **About you:** what you are happy to publish, a contact email if any, and reuse terms (videos, modpacks, reuploads).
7. **AdSense:** the exact message or status you see, and whether the consent message is on.
