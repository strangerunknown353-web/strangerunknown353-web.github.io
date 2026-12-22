# Google Search Console: checklist for the owner

The verification file `googleae98b81fa2a6632b.html` and the matching meta tag are on the site. Keep both. This list can only be done with your Google account.

1. Open https://search.google.com/search-console and choose the property `https://strangerunknown353-web.github.io/`. It must be a **URL prefix** property. A domain property needs DNS access, which github.io addresses don't have.
2. If it says that the property isn't verified, choose "HTML file" or "HTML tag" and press Verify.
3. Go to **Sitemaps**, enter `sitemap.xml` and press Submit. The status should become "Success" with 52 pages. It can take a few days.
4. Go to **URL inspection** and paste these addresses one by one. Press "Request indexing" for each. There's a daily limit.
   - `https://strangerunknown353-web.github.io/`
   - `https://strangerunknown353-web.github.io/addons/`
   - `https://strangerunknown353-web.github.io/tutorials/`
   - `https://strangerunknown353-web.github.io/tutorials/fix-import-failed.html`
   - `https://strangerunknown353-web.github.io/development/`
   - `https://strangerunknown353-web.github.io/development/api-versions.html`
   - `https://strangerunknown353-web.github.io/addons/smart-builder.html`
5. After one or two weeks, open **Pages** (indexing report). "Crawled, currently not indexed" and "Discovered, currently not indexed" are normal for new pages. "Not found (404)" or "Blocked" are not: send me a screenshot.
6. Once a month, open **Performance**. Look at which searches show your site. Pages with many impressions and few clicks may need a better title.

Nothing here guarantees that Google lists or ranks a page.
