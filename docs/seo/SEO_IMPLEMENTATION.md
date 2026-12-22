# SEO implementation (stage 6)

22 December 2026. Baseline: `SEO_AUDIT.md`.

## Changes
- **Titles and descriptions:** FAQ and install page shortened. The install page now says that it is the short version for every device, so that it doesn't compete with the Android tutorial. All 53 titles are at most 60 characters, all descriptions at most 160, none repeated.
- **Home address:** menus, logo and breadcrumbs link to `/`, the canonical address, no longer to `index.html`.
- **Sitemap:** each date changes only when the text of that page changes. `tools/site/lastmod.json` stores a fingerprint per page, without download counts, ratings and lists that change by themselves. Now lists 62 project pictures. Removed `priority` and `changefreq`, which Google ignores.
- **robots.txt:** unchanged, it was correct.
- **Structured data:** maps and skin packs are `CreativeWork` now, addons stay `SoftwareApplication`. MCPEDL ratings are deliberately not marked up: they were collected on another site. `VideoObject` is built in but inactive until real upload dates are entered.
- **Preview pictures:** 19 articles have their own, drawn from the title. All pages have an `og:image:alt`.
- **Breadcrumbs:** now also visible on About, FAQ and Install.
- **Content:** comparison table on the skin packs page. FAQ answers link to the full guides. Links between file types, behavior packs, entities, performance and skin packs.

## Decisions
- No `noindex` except on the 404 page, nothing removed or merged.
- `HowTo` and `FAQPage` data stay. They're valid, but Google no longer shows special results for a site like this.
- Addresses with and without `index.html` both work. The canonical names the one without.

## Test results
| Test | Result |
|---|---|
| Canonical, og:url, titles, robots on 53 pages | No problems |
| Structured data: valid JSON, FAQ and breadcrumb texts visible on the page, no ratings | No problems |
| Sitemap: valid XML, 52 pages, equals the set of indexable pages, 62 pictures exist | Passed |
| HTML validation, internal links and anchors, console errors, accessibility, widths from 320 to 1366 px | Passed |
| Download links compared with the live site | Unchanged |

Not tested: Google's Rich Results Test and Search Console (they need a browser with an account), real rankings.

## Remaining
- Upload dates for the 11 videos: `video_date` in `projects.py`.
- Real gameplay screenshots for most projects.
