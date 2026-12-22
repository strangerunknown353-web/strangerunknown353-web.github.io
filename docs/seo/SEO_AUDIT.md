# SEO baseline audit (before stage 6)

22 December 2026. 53 pages: 52 indexable plus the 404 page. Measured from the built files and the live server.

| Area | Finding | Verdict |
|---|---|---|
| Titles | All unique. 2 longer than 60 characters: `faq.html` (76), `install.html` (89) | Fix |
| Descriptions | All unique. 1 longer than 160: `install.html` (166) | Fix |
| Canonicals | Present and correct on all pages | OK |
| Home address | Menus and breadcrumbs link to `index.html`, the canonical is `/` | Fix |
| Sitemap | 52 URLs, none missing, all return 200. The same date for every page | Fix the dates |
| robots.txt | Allows everything, names the sitemap | OK |
| Server | HTTP redirects to HTTPS, `/addons` to `/addons/`, unknown addresses return 404 | OK |
| Structured data | Valid JSON everywhere. Maps and skin packs are marked as software, which they aren't | Fix |
| Videos | 12 project pages show a video, without VideoObject data | Needs upload dates |
| Social pictures | 29 pages share one banner | Improve |
| Headings | One h1 per page, no skipped levels | OK |
| Images | All have alt text or are marked decorative, all have width and height, lazy below the fold | OK |
| Link text | No "click here" or similar | OK |
| Internal links | No orphans. Fewest links from page content: FAQ (2), entities (4), skin tutorial (4) | Improve |

## Page classification
1. **Keep:** home, 21 project pages (617 to 1,208 words), 10 tutorials, 9 development articles, addons, tutorials and development lists, about, contact, terms, privacy.
2. **Improve:** `skins/index.html` (141 words, no comparison), `faq.html` (answers without links to details), `install.html` (title).
3. **Consolidate:** nothing. `install.html` and the Android tutorial overlap in topic, but one is a short overview of all devices and the other a full guide for one. Their titles must show that.
4. **Noindex or remove:** nothing. The 404 page is already `noindex`.

No page is empty, a placeholder or a duplicate.
