#!/usr/bin/env python3
"""
Checks the built site. Uses only Python's standard library.

    python tools/check_site.py              links, titles, pictures, structured data, sitemap
    python tools/check_site.py --projects   also compares every project with MCPEDL (needs internet)

Prints each problem and ends with an error if there is one, so GitHub can report it.
"""
import collections, glob, html, json, os, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://strangerunknown353-web.github.io/"
MCPEDL_USER = 5499727      # number of the CarbodiumMc profile
problems = []
bad = lambda where, what: problems.append(f"{where}: {what}")


def pages():
    os.chdir(ROOT)
    files = glob.glob("*.html") + [f for d in ("addons", "maps", "skins", "tutorials", "development") for f in glob.glob(d + "/*.html")]
    return sorted(f.replace(os.sep, "/") for f in files if not f.startswith("google"))


def check_pages():
    files = pages()
    text = {f: open(f, encoding="utf-8").read() for f in files}
    ids = {f: re.findall(r'\sid="([^"]+)"', t) for f, t in text.items()}
    seen = {"title": collections.defaultdict(list), "description": collections.defaultdict(list)}
    for f, t in text.items():
        get = lambda pattern: (lambda m: html.unescape(m.group(1)).strip() if m else "")(re.search(pattern, t, re.S))
        title, desc = get(r"<title>(.*?)</title>"), get(r'name="description" content="(.*?)"')
        seen["title"][title].append(f); seen["description"][desc].append(f)
        if not 10 <= len(title) <= 60: bad(f, f"title has {len(title)} characters (10 to 60)")
        if not 50 <= len(desc) <= 160: bad(f, f"description has {len(desc)} characters (50 to 160)")
        if get(r'rel="canonical" href="(.*?)"') != BASE + re.sub(r"index\.html$", "", f): bad(f, "wrong canonical address")
        if ("noindex" in get(r'name="robots" content="(.*?)"')) != (f == "404.html"): bad(f, "wrong robots tag")
        if len(re.findall(r"<h1[\s>]", t)) != 1: bad(f, "needs exactly one h1")
        levels = [int(x) for x in re.findall(r"<h([1-6])[\s>]", t)]
        for a, b in zip(levels, levels[1:]):
            if b > a + 1: bad(f, f"heading jumps from h{a} to h{b}"); break
        for i, n in collections.Counter(ids[f]).items():
            if n > 1: bad(f, f'id "{i}" is used {n} times')
        for tag in re.findall(r"<img\s[^>]*>", t):
            if " alt=" not in tag: bad(f, "picture without alt: " + tag[:90])
            if " width=" not in tag or " height=" not in tag: bad(f, "picture without width and height: " + tag[:90])
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            try: json.loads(block)
            except ValueError as e: bad(f, f"structured data isn't valid JSON: {e}")
        # everything the page links to or loads from this site
        refs = [html.unescape(x) for x in re.findall(r'\s(?:href|src)="([^"]+)"', t)]
        refs += [p.strip().split(" ")[0] for s in re.findall(r'\ssrcset="([^"]+)"', t) for p in s.split(",")]
        refs += re.findall(r'og:image" content="([^"]+)"', t)
        for ref in refs:
            ref = ref.replace(BASE, "/")
            if re.match(r"[a-z]+:", ref): continue
            path, _, anchor = ref.partition("#"); path = path.partition("?")[0]
            target = path.lstrip("/") if path.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(f), path)) if path else f
            target = target.replace(os.sep, "/")
            if target in ("", ".") or os.path.isdir(target): target = (target.rstrip("/") + "/index.html").lstrip("/.")
            target = "index.html" if target == "" else target
            if not os.path.exists(target): bad(f, f"broken link or missing file: {ref}")
            elif anchor and target in ids and anchor not in ids[target]: bad(f, f"missing section: {ref}")
    for kind, values in seen.items():
        for v, where in values.items():
            if len(where) > 1: bad(", ".join(where), f"same {kind}")
    listed = [e.text for e in ET.parse("sitemap.xml").iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
    wanted = {BASE + re.sub(r"index\.html$", "", f) for f in files if f != "404.html"}
    for u in wanted - set(listed): bad("sitemap.xml", "missing " + u)
    for u in set(listed) - wanted: bad("sitemap.xml", "lists a page that doesn't exist: " + u)
    return len(files)


def check_projects():
    """New file or missing page on MCPEDL? Then the project page here needs an update."""
    sys.path.insert(0, os.path.join(ROOT, "tools", "site"))
    from projects import PROJECTS
    from docs import DOCS, OLD_FILES
    for p in PROJECTS:
        try:
            req = urllib.request.Request(p["pe"], headers={"User-Agent": "Mozilla/5.0 (compatible; CarbodiumMc-site-check/1.0)"})
            page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace").replace("\\u002F", "/")
        except Exception as e:
            bad(p["slug"], f"MCPEDL page can't be opened: {e}"); continue
        files = {urllib.parse.unquote(x) for x in re.findall(r'edge\.mcpedl\.com/files/\d+/\d+/([^"\\ ]+)', page)}
        ours = {n for n, _, _ in DOCS[p["slug"]]["files"]}
        if not files: bad(p["slug"], "no files found on MCPEDL (did the page change?)")
        for n in ours - files: bad(p["slug"], f"{n} is no longer on MCPEDL")
        whole = r"\.(?:mcaddon|mcworld)$" if p["type"] != "skin" else r"\.mcpack$"
        for n in sorted(files - ours - set(OLD_FILES)):
            if re.search(whole, n): bad(p["slug"], f"MCPEDL has a file this site doesn't know: {n}")
        time.sleep(1.5)
    # Projects on the creator's MCPEDL profile that this site doesn't have yet
    known = {p["pe"].rstrip("/").split("/")[-1] for p in PROJECTS}
    try:
        for n in range(1, 20):
            url = f"https://api.mcpedl.com/api/search/advanced?user_id={MCPEDL_USER}&per_page=20&page={n}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; CarbodiumMc-site-check/1.0)", "Accept": "application/json"})
            found = json.load(urllib.request.urlopen(req, timeout=30)).get("results") or []
            if n == 1 and not found: bad("MCPEDL profile", "the project list is empty (did MCPEDL change it?)")
            for x in found:
                if x["slug"] not in known: bad("MCPEDL profile", f"new project: https://mcpedl.com/{x['slug']}/")
            if len(found) < 20: break
    except Exception as e:
        bad("MCPEDL profile", f"the project list can't be read: {e}")
    return len(PROJECTS)


if __name__ == "__main__":
    print(check_pages(), "pages checked")
    if "--projects" in sys.argv: print(check_projects(), "projects compared with MCPEDL")
    for x in problems: print("PROBLEM ", x)
    print("No problems." if not problems else f"{len(problems)} problem(s).")
    sys.exit(1 if problems else 0)
