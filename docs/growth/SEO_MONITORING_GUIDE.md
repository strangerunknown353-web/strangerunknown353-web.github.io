# Watching Google Search

Search Console needs your Google account, so nobody can do this for you. First-time setup: `docs/seo/SEARCH_CONSOLE_SETUP.md`. There's no search data in this repository, and none is made up.

## Every week in the first month, then once a month (10 minutes)
1. **Pages:** is the number of indexed pages rising towards 54? Open every reason that isn't "Crawled" or "Discovered, currently not indexed".
2. **Sitemaps:** does it say "Success"?
3. **Performance**, last 28 days: note clicks and impressions, and send Claude a screenshot of the Queries and Pages tabs.

## What the numbers tell you
| You see | Do this |
|---|---|
| Many impressions, few clicks | Improve the title and description of that page |
| Position 8 to 20 for a useful search | Extend that page: an example, a screenshot, an answer |
| Searches for something you don't have | Idea for the next tutorial |
| A page without impressions after three months | Link to it from related pages, or merge it |
| A sudden drop | Check Pages for errors and the "Check site" run on GitHub |

Don't buy links or visitors, and don't rewrite pages every week. Google needs weeks to react.

## Analytics
None is installed. Search Console and the download numbers are enough for now. If you want more later:
| Tool | Good | Costs you |
|---|---|---|
| Cloudflare Web Analytics | Free, no cookies | One more outside service, privacy page update |
| GoatCounter | Free for small sites, no cookies | The same |
| Google Analytics | Very detailed | Cookies, needs consent in Europe |
