#!/usr/bin/env python3
"""
Copies the numbers in data/stats.json into the HTML itself (download counts,
star ratings, "Updated" dates and the home page total), so visitors without
JavaScript and search engines see current numbers too. script.js still loads
stats.json in the browser; this only refreshes the built-in fallback text.

Run after tools/update_stats.py:  python tools/sync_html.py
Uses only the Python standard library. Prints the files it changed.
"""
import glob, json, os, re
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
stats = json.load(open(os.path.join(ROOT, "data", "stats.json"), encoding="utf-8"))
projects = stats["projects"]


def stars(r):
    pct = round(r / 5 * 100)
    return ('<span class="stars" role="img" aria-label="Rated {0:.1f} out of 5">'
            '<span class="stars-bg">★★★★★</span><span class="stars-fg" style="width:{1}%">★★★★★</span>'
            '</span> <b>{0:.1f}</b> / 5').format(r, pct)


def nice_date(iso):
    d = date.fromisoformat(iso)
    return d.strftime("%b ") + str(d.day) + d.strftime(", %Y")


def sync(html):
    # Lazy (.*?) stops at the first matching close tag; the rating cell's inner
    # <span>s are fine because the cell itself is a <dd>.
    html = re.sub(r'<(dd|span|b)\b([^>]*?)data-stat="([\w-]+):(\w+)"([^>]*)>(.*?)</\1>',
                  fill, html, flags=re.S)
    html = re.sub(r'(<b data-total-downloads>)[\d,]+(</b>)',
                  lambda m: f"{m.group(1)}{stats['total_downloads']:,}{m.group(2)}", html)
    html = re.sub(r'(<span data-count-total>)\d+(</span>)',
                  lambda m: f"{m.group(1)}{len(projects)}{m.group(2)}", html)
    return html


def fill(m):
    tag, before, slug, field, after, inner = m.groups()
    p = projects.get(slug)
    if not p:
        return m.group(0)
    if field == "downloads" and p.get("downloads") is not None:
        inner = f"{p['downloads']:,}"
    elif field == "rating" and p.get("rating"):
        inner = stars(p["rating"])
    elif field == "updated" and p.get("updated"):
        inner = nice_date(p["updated"])
    return f'<{tag}{before}data-stat="{slug}:{field}"{after}>{inner}</{tag}>'


changed = []
for path in sorted(glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "*", "*.html"))):
    old = open(path, encoding="utf-8").read()
    new = sync(old)
    if new != old:
        open(path, "w", encoding="utf-8").write(new)
        changed.append(os.path.relpath(path, ROOT))
print("\n".join(changed) if changed else "HTML already up to date.")
