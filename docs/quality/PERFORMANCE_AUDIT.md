# Performance audit (stage 7)

22 December 2026. Lighthouse, simulated phone (slow 4G, 4x CPU slowdown), headless Chromium, one run per page on the live site.
**The AdSense script couldn't load in the test environment, so real visits with ads will score lower.**

| Page | Score before → after | LCP before → after | CLS before → after | Size before → after |
|---|---|---|---|---|
| Home | 91 → 100 | 2.8 s → 1.6 s | 0 → 0 | 359 → 339 KB |
| Addons | 93 → 100 | 2.6 s → 1.4 s | 0.032 → 0 | 381 → 361 KB |
| Smart Builder | 93 → 100 | 2.6 s → 1.4 s | 0 → 0 | 266 → 222 KB |
| Fix a failed import | 92 → 100 | 2.7 s → 1.3 s | 0 → 0 | 222 → 202 KB |

Blocking time: 0 to 21 ms before, 0 to 6 ms after. INP needs real visitors and wasn't measured. "Best practices" is 96 because the blocked AdSense script logs an error.

## Cause and changes
- **Fonts (about 1.8 s):** they came from Google through two extra servers. Now in `/fonts/` (2 files, 48 KB, preloaded). Fallback fonts have matched widths, so text doesn't move.
- **Pictures:** 800px covers for phones on 20 project pages. The blurred background uses a 128px picture. Header logo 114px instead of 256px. App icon 535 → 141 KB.
- **JavaScript:** project cards refresh only their numbers instead of being rebuilt with their pictures. Removed the code that rebuilt the footer links.
- **CSS:** checked all 446 selectors on 53 pages. Removed 6 rules and 3 selectors that nothing uses.

## Left as it is
- Minifying CSS and JavaScript would save about 6 KB, but makes the files hard to edit by hand.
- GitHub Pages fixes caching at 10 minutes.
- `images/logo.png`, `banner.png` and two banner versions (5.6 MB) are originals that no page loads. They cost visitors nothing.
