#!/usr/bin/env python3
"""
Builds every page of the CarbodiumMc website from projects.py.

    pip install pillow
    python tools/site/build.py

Edit content in projects.py, docs.py, tutorials.py and dev.py, page layouts here, and browser code in
script_template.js. The HTML files, script.js, sitemap.xml and images/thumbs/
are generated: changes made to them by hand are lost on the next build.
style.css is a normal file and is edited directly.
"""
import json, os, sys, html, re
sys.path.insert(0, os.path.dirname(__file__))
from projects import (ABS, BASE, LINKS, PROJECTS, THUMB_CROPS, FEATURED,
                      GUIDES, DEV_NOTES, DEV_LINKS)
from docs import DOCS, GROUPS, GROUP_OF, CATALOG, BOTH_PACKS
from tutorials import TUTORIALS, CATS as TUT_CATS
import dev
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
E = html.escape
for _p in PROJECTS:
    _p["group"] = GROUP_OF[_p["slug"]]
    if _p["type"] == "addon":
        _p["category"] = _p["group"]
TYPES = {"addon": ("addons", "Addons", "addon"), "map": ("maps", "Maps", "map"), "skin": ("skins", "Skins", "skin pack")}

I = {
 "yt": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg>',
 "discord": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.3 4.4A19.8 19.8 0 0 0 15.4 3l-.6 1.3a18.4 18.4 0 0 0-5.6 0L8.6 3a19.7 19.7 0 0 0-4.9 1.4C.6 9-.2 13.6.1 18.1a19.9 19.9 0 0 0 6 3l1.3-2.1a13 13 0 0 1-2-1l.5-.4a14.2 14.2 0 0 0 12.2 0l.5.4c-.6.4-1.3.7-2 1l1.3 2.1a19.8 19.8 0 0 0 6-3c.5-5.2-.8-9.7-3.6-13.7zM8.5 15.4c-1.2 0-2.2-1.1-2.2-2.4s1-2.4 2.2-2.4 2.2 1.1 2.2 2.4-1 2.4-2.2 2.4zm7 0c-1.2 0-2.2-1.1-2.2-2.4s1-2.4 2.2-2.4 2.2 1.1 2.2 2.4-1 2.4-2.2 2.4z"/></svg>',
 "cf": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 7h14.5c.4 2.3 2.4 3.6 5.5 3.8v1.6c-2.6.4-4.3 1.6-5 3.6h-1.2l.8 2H18v2H6v-2h1.6l.9-2.2C5.2 15 3.4 12.6 2 7z"/></svg>',
 "cube": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M12 2 3 7v10l9 5 9-5V7z"/><path d="M3 7l9 5 9-5M12 12v10"/></svg>',
 "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
 "share": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/></svg>',
 "dl": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m0 0-5-5m5 5 5-5M4 20h16"/></svg>',
 "map": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M3 6.5 9 4l6 2.5L21 4v13.5L15 20l-6-2.5L3 20z"/><path d="M9 4v13.5M15 6.5V20"/></svg>',
 "skin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="7" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/></svg>',
 "free": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12v9H4v-9M2 7h20v5H2zM12 21V7m0 0H7.5a2.5 2.5 0 1 1 0-5C11 2 12 7 12 7zm0 0h4.5a2.5 2.5 0 1 0 0-5C13 2 12 7 12 7z"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M12 2 4 5v6c0 5 3.4 9.3 8 11 4.6-1.7 8-6 8-11V5z"/><path d="m9 12 2 2 4-4" stroke-linecap="round"/></svg>',
 "users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.6 3.1-6 7-6s7 2.4 7 6M16 4.5a3.5 3.5 0 0 1 0 7M18 14c2.4.6 4 2.8 4 6"/></svg>',
 "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>',
 "code": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m8 6-6 6 6 6m8-12 6 6-6 6"/></svg>',
 "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h6a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4zM20 4h-6a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h6z"/></svg>',
 "android": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.6 9.5 19.4 6.4a.4.4 0 0 0-.7-.4l-1.8 3.2A11 11 0 0 0 12 8.2c-1.8 0-3.4.4-4.9 1L5.3 6a.4.4 0 0 0-.7.4l1.8 3.1A9.6 9.6 0 0 0 1.5 17h21a9.6 9.6 0 0 0-4.9-7.5zM7 14.4a1 1 0 1 1 0-2 1 1 0 0 1 0 2zm10 0a1 1 0 1 1 0-2 1 1 0 0 1 0 2z"/></svg>',
 "apple": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9a4.8 4.8 0 0 0-3.8-2c-1.6-.2-3.1.9-3.9.9s-2-.9-3.4-.9a5 5 0 0 0-4.2 2.6c-1.8 3.1-.5 7.7 1.3 10.2.8 1.2 1.8 2.6 3.1 2.6s1.7-.8 3.3-.8 2 .8 3.3.8 2.2-1.3 3-2.5a10 10 0 0 0 1.4-2.8 4.4 4.4 0 0 1-2.3-4.2zM13.9 5c.7-.8 1.2-2 1-3.1-1 0-2.2.7-2.9 1.5-.6.7-1.2 1.9-1 3 1.1.1 2.2-.6 2.9-1.4z"/></svg>',
 "windows": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 4.5 10 3.4v7.8H2zm9-1.2L22 2v9.2H11zM2 12.4h8v7.8L2 19.1zm9 0h11V22l-11-1.5z"/></svg>',
}
I["addon"] = I["cube"]
I["mcpedl"] = I["cube"]

# Google AdSense (not added to the 404 page: ads aren't allowed on error pages)
ADSENSE = """  <!-- Google AdSense -->
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5325010627215936"
          crossorigin="anonymous"></script>
"""

ORG = {"@type": "Person", "@id": BASE + "#person", "name": "CarbodiumMc", "url": BASE, "image": BASE + "images/logo-512.webp", "email": "carbodiummc@gmail.com",
       "description": "Creator of free Minecraft Bedrock addons, maps and skins.",
       "sameAs": [LINKS["youtube"], LINKS["curseforge"], LINKS["mcpedl"], LINKS["discord"]]}

def page_of(p, root=""):
    return f'{root}{TYPES[p["type"]][0]}/{p["slug"]}.html'

def img_size(rel):
    with Image.open(os.path.join(OUT, rel)) as im:
        return im.size

def plural(n):
    return f"{n} project" if n == 1 else f"{n} projects"

def social_card(slug, kind, title):
    """A 1200x630 preview picture for an article, drawn from its title."""
    from PIL import ImageDraw, ImageFont
    rel = f"images/social/{slug}.png"
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
    im = Image.new("RGB", (1200, 630), "#040b16"); d = ImageDraw.Draw(im)
    size = 76
    while True:
        f = ImageFont.truetype(os.path.join(here, "RussoOne.ttf"), size); lines = [""]
        for w in title.split():
            t = (lines[-1] + " " + w).strip()
            if d.textlength(t, font=f) <= 1040: lines[-1] = t
            else: lines.append(w)
        if len(lines) <= 4 and max(d.textlength(l, font=f) for l in lines) <= 1040: break
        size -= 4
    small = ImageFont.truetype(os.path.join(here, "Exo2-SemiBold.ttf"), 34)
    d.text((80, 84), kind, font=small, fill="#22e4ff")
    for i, l in enumerate(lines): d.text((80, 156 + i * size * 1.22), l, font=f, fill="#ffffff")
    d.line((80, 520, 1120, 520), fill="#1f3a5a", width=2)
    with Image.open(os.path.join(OUT, "images/logo-256.webp")) as lg: lg = lg.convert("RGBA").resize((60, 60), Image.LANCZOS)
    im.paste(lg, (80, 542), lg); d.text((158, 552), "CarbodiumMc", font=small, fill="#dbe7f3")
    os.makedirs(os.path.join(OUT, "images/social"), exist_ok=True)
    im.quantize(64).save(os.path.join(OUT, rel), optimize=True)
    return rel

def head(title, desc, path, root, jsonld, og_type="website", noindex=False, abs_root=False, og=None, og_alt="CarbodiumMc, Minecraft Bedrock addons, maps and skins"):
    canon = BASE + path
    r = ABS if abs_root else root
    og = og or "images/og-banner.jpg"
    ow, oh = img_size(og)
    ld = "".join('  <script type="application/ld+json">\n' + json.dumps(b, ensure_ascii=False, indent=2) + "\n  </script>\n" for b in jsonld)
    robots = "noindex" if noindex else "index, follow, max-image-preview:large"
    adsense = "" if noindex else ADSENSE
    verify = '  <meta name="google-site-verification" content="MWd-mrnQ2uNu3rXZ2YW6CQMHBP5GQPGEYqljM_ZGht0">\n' if path == "" else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{E(title)}</title>
  <meta name="description" content="{E(desc)}">
  <meta name="robots" content="{robots}">
  <meta name="author" content="CarbodiumMc">
  <meta name="theme-color" content="#040b16">
  <link rel="canonical" href="{canon}">
{verify}  <link rel="icon" href="{r}favicon.ico" sizes="any">
  <link rel="icon" type="image/png" href="{r}images/favicon.png">
  <link rel="apple-touch-icon" href="{r}images/apple-touch-icon.png">
  <link rel="manifest" href="{r}site.webmanifest">

  <!-- Open Graph / social previews -->
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="CarbodiumMc">
  <meta property="og:title" content="{E(title)}">
  <meta property="og:description" content="{E(desc)}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{BASE}{og}">
  <meta property="og:image:width" content="{ow}">
  <meta property="og:image:height" content="{oh}">
  <meta property="og:image:alt" content="{E(og_alt)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{E(title)}">
  <meta name="twitter:description" content="{E(desc)}">
  <meta name="twitter:image" content="{BASE}{og}">

  <link rel="preload" href="{r}fonts/exo2.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{r}fonts/russo-one.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{r}style.css">
  <script>document.documentElement.classList.add("js")</script>

{adsense}
{ld}</head>
'''

NAV = [("", "Home", "home"), ("addons/", "Addons", "addon"), ("maps/", "Maps", "map"),
       ("skins/", "Skins", "skin"), ("tutorials/", "Tutorials", "guides"),
       ("development/", "Development", "dev"), ("about.html", "About", "about"), ("contact.html", "Contact", "contact")]

def navbar(root, active, abs_root=False):
    r = ABS if abs_root else root
    items = []
    for href, label, key in NAV:
        cur = ' aria-current="page"' if key == active else ""
        items.append(f'          <li><a href="{(r + href) or "./"}"{cur}>{label}</a></li>')
    return f'''<body data-root="{r}">
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="container nav-inner">
      <a class="brand" href="{r or "./"}" aria-label="CarbodiumMc home">
        <img src="{r}images/logo-114.webp" width="38" height="38" alt="CarbodiumMc logo">
        <span class="brand-name">Carbodium<span>Mc</span></span>
      </a>
      <div class="nav-actions">
        <button class="search-btn" type="button" data-search-open aria-label="Search the site">{I["search"]}<span>Search</span><kbd>/</kbd></button>
        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-menu" aria-label="Open menu">
        <span></span><span></span><span></span>
        </button>
      </div>
      <nav class="site-nav" id="site-menu" aria-label="Main">
        <ul>
{chr(10).join(items)}
          <li class="nav-cta"><a class="btn btn-yt" href="{LINKS["subscribe"]}" target="_blank" rel="noopener">{I["yt"]} Subscribe</a></li>
        </ul>
      </nav>
    </div>
  </header>
'''

def footer(root, abs_root=False):
    r = ABS if abs_root else root
    fallback = "\n".join(f'            <li><a href="{page_of(p, r)}">{E(p["name"])}</a></li>' for p in [p for p in PROJECTS if p["type"] == "addon"][:6])
    return f'''
  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <a class="brand" href="{r or "./"}">
            <img src="{r}images/logo-114.webp" width="38" height="38" alt="CarbodiumMc logo" loading="lazy">
            <span class="brand-name">Carbodium<span>Mc</span></span>
          </a>
          <p>Create • Develop • Innovate. Free addons, maps and skin packs for Minecraft Bedrock Edition.</p>
          <div class="footer-social">
            <a href="{LINKS["youtube"]}" target="_blank" rel="noopener" aria-label="YouTube">{I["yt"]}</a>
            <a href="{LINKS["discord"]}" target="_blank" rel="noopener" aria-label="Discord">{I["discord"]}</a>
            <a href="{LINKS["curseforge"]}" target="_blank" rel="noopener" aria-label="CurseForge">{I["cf"]}</a>
            <a href="{LINKS["mcpedl"]}" target="_blank" rel="noopener" aria-label="MCPEDL">{I["mcpedl"]}</a>
          </div>
        </div>
        <div class="footer-col">
          <h2>Popular addons</h2>
          <ul>
{fallback}
          </ul>
        </div>
        <div class="footer-col">
          <h2>Browse</h2>
          <ul>
            <li><a href="{r}addons/">Addons</a></li>
            <li><a href="{r}maps/">Maps</a></li>
            <li><a href="{r}skins/">Skin packs</a></li>
            <li><a href="{r}tutorials/">Tutorials</a></li>
            <li><a href="{r}development/">Development</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h2>Help and info</h2>
          <ul>
            <li><a href="{r}install.html">Install guide</a></li>
            <li><a href="{r}faq.html">FAQ</a></li>
            <li><a href="{r}about.html">About</a></li>
            <li><a href="{r}contact.html">Contact</a></li>
            <li><a href="mailto:carbodiummc@gmail.com">carbodiummc@gmail.com</a></li>
            <li><a href="{r}privacy.html">Privacy policy</a></li>
            <li><a href="{r}terms.html">Terms and disclaimer</a></li>
          </ul>
        </div>
      </div>
      <div class="disclaimer">
        <strong>NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.</strong>
        <span>© <span data-year>2026</span> CarbodiumMc. All rights reserved.</span>
      </div>
    </div>
  </footer>
  <script src="{r}script.js" defer></script>
</body>
</html>
'''

def ad(n, where):
    return f'''
    <!-- AD SLOT {n} ({where}): filled automatically by script.js (see ADS at the top of script.js) -->
    <div class="ad-slot container" data-ad="{n}"></div>
'''

def write(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}

def media(p, alt):
    """Main picture of a project page. Phones get an 800px version, and the blurred background a tiny one."""
    slug = p["slug"]; cover = f"images/projects/{slug}-cover.webp"; mid = f"images/projects/{slug}-cover-800.webp"
    w, h = img_size(cover)
    srcset = ""
    if w > 900:
        if not os.path.exists(os.path.join(OUT, mid)):
            with Image.open(os.path.join(OUT, cover)) as im:
                im.convert("RGB").resize((800, round(h * 800 / w)), Image.LANCZOS).save(os.path.join(OUT, mid), quality=80, method=6)
        srcset = f' srcset="../{mid} 800w, ../{cover} {w}w" sizes="(min-width: 960px) 560px, 92vw"'
    return (f'<div class="media"><img class="blur" src="../images/thumbs/{slug}.webp" width="128" height="128" alt="" aria-hidden="true">'
            f'<img class="fg" src="../{cover}"{srcset} width="{w}" height="{h}" alt="{E(alt)}" fetchpriority="high"></div>')

def mc_label(p):
    return p["mc"] if p["mc"] == "Bedrock" else f'Bedrock {p["mc"]}'

count = {t: sum(1 for p in PROJECTS if p["type"] == t) for t in TYPES}

# Download counts / ratings baked into the HTML (script.js refreshes them from data/stats.json)
try:
    STATS_DATA = json.load(open(os.path.join(OUT, "data", "stats.json"), encoding="utf-8"))
except (OSError, ValueError):
    STATS_DATA = {"projects": {}}
ST = STATS_DATA.get("projects", {})
TOTAL_DL = STATS_DATA.get("total_downloads") or sum(v.get("downloads", 0) for v in ST.values())

def fmt_date(iso):
    import datetime
    if not iso:
        return ""
    d = datetime.date.fromisoformat(iso)
    return d.strftime("%b ") + str(d.day) + d.strftime(", %Y")

def stars_html(r):
    if r is None:
        return ""
    return (f'<span class="stars" role="img" aria-label="Rated {r} out of 5"><span class="stars-bg">★★★★★</span>'
            f'<span class="stars-fg" style="width:{r / 5 * 100:.0f}%">★★★★★</span></span>')

def card(p, root=""):
    """Project card. Keep the markup identical to card() in script_template.js."""
    st = ST.get(p["slug"], {}); img = f'{root}images/projects/{p["slug"]}-card.webp'
    kind = {"addon": "addon", "map": "map", "skin": "skin"}[p["type"]]
    short = lambda n: str(n) if n < 1000 else f"{n / 1000:.1f}".replace(".0", "") + "k"
    facts = [f'<span class="mcv">Minecraft {E(p["mc"])}</span>'] if p["mc"] != "Bedrock" else []
    if st.get("downloads") is not None: facts.append(f'<span class="dl">{short(st["downloads"])} downloads</span>')
    if st.get("rating") is not None: facts.append(f'<span class="rt">{stars_html(st["rating"])} {st["rating"]:.1f}</span>')
    ver = "v" + p["version"] if p["version"][0].isdigit() and "skin" not in p["version"] else p["version"]
    tag = f'<span class="tag">{p["badge"].capitalize()}</span>' if p["badge"] else ""
    upd = f'<span>Updated {fmt_date(st["updated"])}</span>' if st.get("updated") else ""
    return (f'          <a class="card" href="{page_of(p, root)}"><div class="media">{tag}<picture><source media="(max-width: 639px)" srcset="{root}images/thumbs/{p["slug"]}-256.webp"><img src="{img}" width="640" height="360" loading="lazy" '
            f'alt="{E(p["name"])}, Minecraft Bedrock {kind}"></picture></div><div class="card-body"><h3 class="card-title">{E(p["name"])}</h3>'
            f'<p>{E(p["short"])}</p><div class="card-facts">{"".join(facts)}</div>'
            f'<div class="card-foot"><span>{E(p["category"])}, {E(ver)}</span>{upd}</div></div></a>')

# ================================================================ HOME
home_ld = [
  {"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "#website", "name": "CarbodiumMc", "url": BASE,
   "description": "Free Minecraft Bedrock addons, maps and skin packs by CarbodiumMc.", "publisher": {"@id": BASE + "#person"},
   "potentialAction": {"@type": "SearchAction", "target": {"@type": "EntryPoint", "urlTemplate": BASE + "?q={search_term_string}"},
                       "query-input": "required name=search_term_string"}},
  dict({"@context": "https://schema.org"}, **ORG),
  {"@context": "https://schema.org", "@type": "ItemList", "name": "CarbodiumMc Minecraft Bedrock projects",
   "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": BASE + page_of(p), "name": p["name"]} for i, p in enumerate(PROJECTS)]},
]
BY = {p["slug"]: p for p in PROJECTS}
KIND = {"addon": "Addon", "map": "Map", "skin": "Skin pack"}

def make_thumb(p):
    """Square covers: 128px for the inventory and lists, 256px for cards on phones."""
    rel = f'images/thumbs/{p["slug"]}.webp'
    with Image.open(os.path.join(OUT, f'images/projects/{p["slug"]}-cover.webp')) as im:
        im = im.convert("RGB"); w, h = im.size
        cx, cy, sz = THUMB_CROPS.get(p["slug"], (w // 2, h // 2, min(w, h)))
        x = max(0, min(w - sz, cx - sz // 2)); y = max(0, min(h - sz, cy - sz // 2))
        im = im.crop((x, y, x + sz, y + sz))
    os.makedirs(os.path.join(OUT, "images/thumbs"), exist_ok=True)
    im.resize((128, 128), Image.LANCZOS).save(os.path.join(OUT, rel), quality=78, method=6)
    im.resize((256, 256), Image.LANCZOS).save(os.path.join(OUT, rel.replace(".webp", "-256.webp")), quality=76, method=6)
    return rel

COLS = 7
slots = [f'''            <li><a href="{page_of(p)}" data-name="{E(p["name"])}"><img src="{make_thumb(p)}" width="128" height="128" alt="{E(p["name"])}"></a></li>''' for p in PROJECTS]
slots += ['            <li class="empty" aria-hidden="true"></li>'] * (-len(slots) % COLS)
slots_html = "\n".join(slots)

def row(p, side):
    """One line in the Latest / Most downloaded lists (same markup as row() in script.js)."""
    return (f'            <li><a href="{page_of(p)}"><img src="images/thumbs/{p["slug"]}.webp" width="48" height="48" alt="" loading="lazy">'
            f'<span><b>{E(p["name"])}</b><small>{KIND[p["type"]]}</small></span><em>{side}</em></a></li>')

_dated = sorted((p for p in PROJECTS if ST.get(p["slug"], {}).get("updated")), key=lambda p: ST[p["slug"]]["updated"], reverse=True)
latest_html = "\n".join(row(p, fmt_date(ST[p["slug"]]["updated"])) for p in _dated[:5])
_gain = sorted((p for p in PROJECTS if ST.get(p["slug"], {}).get("gain", 0) > 0), key=lambda p: -ST[p["slug"]]["gain"])
trend_html = "\n".join(row(p, f'+{ST[p["slug"]]["gain"]:,}') for p in _gain[:5])

def feature(p, big):
    s = p["slug"]
    w, h = img_size(f'images/projects/{s}-{"cover" if big else "card"}.webp')
    text = p["description"][0] if big else p["short"]
    cls = "feature big" if big else "feature"
    return f'''          <article class="{cls}">
            <a class="feature-img" href="{page_of(p)}" tabindex="-1" aria-hidden="true"><picture>{"" if big else f'<source media="(max-width: 639px)" srcset="images/thumbs/{s}-256.webp">'}<img src="images/projects/{s}-{"cover" if big else "card"}.webp" width="{w}" height="{h}" alt="" loading="lazy"></picture></a>
            <div>
              <p class="kind">{KIND[p["type"]]}</p>
              <h3><a href="{page_of(p)}">{E(p["name"])}</a></h3>
              <p>{E(text)}</p>
            </div>
          </article>'''
featured_html = "\n".join(feature(BY[s], i == 0) for i, s in enumerate(FEATURED))

CATS = [("addons/", "addon", "Addons", f'{count["addon"]} for building, mining, storage and combat'),
        ("maps/", "map", "Maps", f'{count["map"]} survival worlds to download'),
        ("skins/", "skin", "Skin packs", f'{count["skin"]} packs with 100 skins each'),
        ("tutorials/", "book", "Tutorials", "Installing, updating and fixing addons"),
        ("development/", "code", "Development", "Notes and references for addon makers")]
cats_html = "\n".join(f'''          <li><a href="{h}">{I[ic]}<b>{n}</b><span>{d}</span></a></li>''' for h, ic, n, d in CATS)
guides_html = "\n".join(f'          <li><a href="tutorials/{t["slug"]}.html"><b>{E(t["h1"])}</b><span>{E(t["card"])}</span></a></li>' for t in (next(x for x in TUTORIALS if x["slug"] == g) for g in GUIDES))
notes_html = "\n".join(f'''          <li><h3>{E(t)}</h3><p>{E(d)}</p><a href="{u}">More about {E(n)}</a></li>''' for t, u, n, d in DEV_NOTES)
devhome_html = "\n".join(f'          <li><a href="development/{t["slug"]}.html"><b>{E(t["h1"])}</b><span>{E(t["card"])}</span></a></li>' for t in dev.ARTICLES if t["slug"] in ("custom-item", "script-api", "api-versions", "debugging"))
devlinks_html = "\n".join(f'''          <li><a href="{u}" target="_blank" rel="noopener">{E(t)}</a> <span>{E(d)}</span></li>''' for t, u, d in DEV_LINKS)

def grid(t, extra=""):
    cards = "\n".join(card(p) for p in PROJECTS if p["type"] == t)
    return f'''        <div class="card-grid{" collapsed" if extra else ""}" id="grid-{t}" data-project-grid data-type="{t}">
{cards}
        </div>'''

n_video = sum(1 for p in PROJECTS if p.get("video"))
home = head("Minecraft Bedrock Addons, Maps & Skin Packs | CarbodiumMc",
            "Free Minecraft Bedrock and MCPE addons, survival maps and skin packs by CarbodiumMc, with version requirements, install guides and fixes for common problems.",
            "", "", home_ld) + navbar("", "home") + f'''
  <main id="main">
    <section class="hero">
      <div class="container hero-grid">
        <div class="hero-copy">
          <h1>CarbodiumMc makes addons, maps and skins for Minecraft Bedrock</h1>
          <p class="hero-text">Download them free, see what each one needs to run, and get help installing it on Android, iPhone, iPad or Windows.</p>
          <div class="btn-row">
            <a class="btn btn-primary" href="addons/">Browse addons</a>
            <a class="btn btn-secondary" href="maps/">Browse maps</a>
            <a class="btn btn-secondary" href="tutorials/">Read tutorials</a>
          </div>
          <form class="hero-search" role="search" action="./" data-search-form>
            {I["search"]}
            <input type="search" name="q" placeholder="Search projects and guides" aria-label="Search projects and guides" autocomplete="off">
          </form>
        </div>
        <!-- INVENTORY: one slot per project, in the order of tools/site/projects.py -->
        <nav class="inventory" aria-label="All projects">
          <p class="inv-title" aria-hidden="true" data-inv-title>All {len(PROJECTS)} projects</p>
          <ul>
{slots_html}
          </ul>
        </nav>
      </div>
    </section>

    <section class="section browse" aria-labelledby="browse-title">
      <div class="container">
        <h2 id="browse-title">What you'll find here</h2>
        <p class="lead">CarbodiumMc is a home for original projects made for Minecraft Bedrock Edition, the version that runs on phones, tablets and Windows. Every project has its own page with features, requirements, install steps and official download links. Alongside them are guides for players and notes for people who build addons.</p>
        <ul class="cats">
{cats_html}
        </ul>
      </div>
    </section>

    <section class="section" aria-labelledby="featured-title">
      <div class="container">
        <h2 id="featured-title">Featured projects</h2>
        <div class="features">
{featured_html}
        </div>
      </div>
    </section>

    <section class="section" aria-label="Latest and most downloaded projects">
      <div class="container two-lists">
        <div>
          <h2 id="latest-title">Latest projects</h2>
          <p class="sub">New releases and updates, by date on MCPEDL.</p>
          <ol class="rows" data-latest-list aria-labelledby="latest-title">
{latest_html}
          </ol>
        </div>
        <div>
          <h2 id="trend-title">Most downloaded this week</h2>
          <p class="sub">Downloads gained in the last 7 days. All projects together have <span data-total-downloads>{TOTAL_DL:,}</span>.</p>
          <ol class="rows" data-trending-list aria-labelledby="trend-title">
{trend_html}
          </ol>
        </div>
      </div>
    </section>
{ad(1, "home, before the project library")}
    <!-- PROJECT LIBRARY: cards are written by the page builder and kept fresh by script.js -->
    <section class="section" id="addons" aria-labelledby="addons-title">
      <div class="container">
        <h2 id="addons-title">Minecraft addons</h2>
        <p class="sub">Looking for something specific? <a href="addons/">Browse addons by type</a> and filter them by your Minecraft version.</p>
        <div class="toolbar" data-toolbar="grid-addon">
          <div class="chips" role="group" aria-label="Filter addons by category"></div>
          <label class="sort">Sort by
            <select>
              <option value="featured">Featured</option>
              <option value="trending">Trending this week</option>
              <option value="downloads">Most downloaded</option>
              <option value="updated">Recently updated</option>
              <option value="rating">Top rated</option>
              <option value="name">Name (A–Z)</option>
            </select>
          </label>
        </div>
{grid("addon", "collapsed")}
        <button type="button" class="btn btn-secondary show-all" data-show-all="grid-addon" aria-controls="grid-addon">Show all {count["addon"]} addons</button>
      </div>
    </section>
{ad(2, "home, between addons and maps")}
    <section class="section" id="maps" aria-labelledby="maps-title">
      <div class="container">
        <h2 id="maps-title">Minecraft maps</h2>
        <p class="sub">Each map is a .mcworld file that opens straight into your worlds list.</p>
{grid("map")}
      </div>
    </section>

    <section class="section" id="skins" aria-labelledby="skins-title">
      <div class="container">
        <h2 id="skins-title">Skin packs</h2>
        <p class="sub">Import the .mcpack file, then choose a skin in the Dressing Room.</p>
{grid("skin")}
      </div>
    </section>

    <!-- TUTORIALS: chosen in GUIDES (tools/site/projects.py), written in tools/site/tutorials.py -->
    <section class="section" id="guides" aria-labelledby="guides-title">
      <div class="container">
        <h2 id="guides-title">Tutorials and guides</h2>
        <p class="sub">Start here if you're new to addons, or if something didn't import.</p>
        <ul class="guides">
{guides_html}
        </ul>
        <p class="see-all"><a href="tutorials/">See all {len(TUTORIALS)} tutorials</a></p>
      </div>
    </section>

    <!-- DEVELOPMENT: edit DEV_NOTES and DEV_LINKS in tools/site/projects.py to add more -->
    <section class="section" id="development" aria-labelledby="dev-title">
      <div class="container">
        <h2 id="dev-title">Addon development</h2>
        <p class="sub">How Bedrock packs and scripts work, with examples from these addons.</p>
        <ul class="guides">
{devhome_html}
        </ul>
        <p class="see-all"><a href="development/">See all {len(dev.ARTICLES)} development articles</a></p>
        <h3 class="refs-title notes-title">From the workshop</h3>
        <ul class="notes">
{notes_html}
        </ul>
        <h3 class="refs-title">Useful references</h3>
        <ul class="refs">
{devlinks_html}
        </ul>
      </div>
    </section>
{ad(3, "home, before Why CarbodiumMc")}
    <section class="section" aria-label="About this website">
      <div class="container why-about">
        <div>
          <h2 id="why-title">Why CarbodiumMc?</h2>
          <dl class="why">
            <dt>Requirements before you download</dt>
            <dd>Addon pages show the Minecraft version needed, when it's known, and whether experiments must be on.</dd>
            <dt>Steps for your device</dt>
            <dd>Install guides cover Android, iOS and Windows separately.</dd>
            <dt>Official downloads only</dt>
            <dd>Buttons go to the project's own CurseForge and MCPEDL pages. No reuploads or link shorteners.</dd>
          </dl>
        </div>
        <div>
          <h2 id="me-title">About the creator</h2>
          <div class="me">
            <img src="images/logo-256.webp" width="96" height="96" alt="CarbodiumMc logo" loading="lazy">
            <p>I'm CarbodiumMc. I make Bedrock addons, maps and skin packs, mostly tools and quality-of-life features for survival, and publish them free on CurseForge and MCPEDL. {n_video} of the projects here have a showcase video on my <a href="{LINKS["youtube"]}" target="_blank" rel="noopener">YouTube channel</a>.</p>
          </div>
          <p><a href="about.html">More about CarbodiumMc</a></p>
        </div>
      </div>
    </section>

    <section class="section contact-strip" id="contact" aria-labelledby="contact-title">
      <div class="container">
        <div>
          <h2 id="contact-title">Need help with a project?</h2>
          <p>Ask on Discord. Include the project name, your device and your Minecraft version.</p>
        </div>
        <div class="btn-row">
          <a class="btn btn-primary" href="{LINKS["discord"]}" target="_blank" rel="noopener">{I["discord"]} Join the Discord</a>
          <a class="btn btn-secondary" href="contact.html">Other ways to reach me</a>
        </div>
      </div>
    </section>
  </main>
''' + footer("")
# Visitors arrive at "/", so "index.html#maps" would reload the page: use in-page links here
write("index.html", home.replace('href="index.html#', 'href="#'))

# ================================================================ PROJECT PAGES
# Each section below is one function that returns "" when docs.py has nothing for it.
def sec(id, title, body, wide=False, cls=""):
    return f'''
    <section class="section{cls}" id="{id}" aria-labelledby="{id}-title">
      <div class="container{"" if wide else " narrow"}">
        <h2 id="{id}-title">{title}</h2>
{body}
      </div>
    </section>
'''

def li(items, cls="", tag="ul"):
    c = f' class="{cls}"' if cls else ""
    return f"        <{tag}{c}>\n" + "\n".join(f"          <li>{x}</li>" for x in items) + f"\n        </{tag}>"

def table(caption, cols, rows, show_caption=True):
    th = "".join(f'<th scope="col">{c}</th>' for c in cols)
    tr = "\n".join("            <tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    cap = f'<caption{"" if show_caption else " class=" + chr(34) + "vh" + chr(34)}>{caption}</caption>'
    return f'''        <table class="data cols-{len(cols)}">
          {cap}
          <thead><tr>{th}</tr></thead>
          <tbody>
{tr}
          </tbody>
        </table>'''

def usage_block(b):
    kind = b[0]
    if kind == "p":
        return f"        <p>{b[1]}</p>"
    if kind == "table":
        return table(b[1], b[2], b[3])
    if kind == "names":
        return (f'        <div class="faq"><details><summary>{b[1]}</summary><div><ol class="names">' + "".join(f"<li>{E(x)}</li>" for x in b[2]) + "</ol></div></details></div>")
    return f"        <h3>{b[1]}</h3>\n" + li(b[2], "plain-steps" if kind == "ol" else "plain", kind)

def details(items):
    return '        <div class="faq">\n' + "\n".join(f'''          <details>
            <summary>{q}</summary>
            <div><p>{a}</p></div>
          </details>''' for q, a in items) + "\n        </div>"

def gallery(p, images):
    out = []
    for key, kind, cap in images:
        rel = f"images/gallery/{key}.webp"
        w, h = img_size(rel)
        sw, _ = img_size(f"images/gallery/{key}-s.webp")
        label = "Screenshot" if kind == "shot" else "Artwork"
        out.append(f'''          <figure>
            <a href="../{rel}" aria-label="Open full size: {E(cap)}"><img src="../{rel}" srcset="../images/gallery/{key}-s.webp {sw}w, ../{rel} {w}w" sizes="(min-width: 700px) 560px, 92vw" width="{w}" height="{h}" loading="lazy" alt="{E(p["name"])}: {E(cap[0].lower() + cap[1:].rstrip("."))}"></a>
            <figcaption><span class="pic-kind">{label}</span> {E(cap)}</figcaption>
          </figure>''')
    return f'        <div class="gallery{" one" if len(out) == 1 else ""}">\n' + "\n".join(out) + "\n        </div>"

FILETYPE = {"addon": ".mcaddon", "map": ".mcworld", "skin": ".mcpack"}

def install_steps(p, d):
    n = E(p["name"]); ft = FILETYPE[p["type"]]
    get = ("Download", f"the <code>{ft}</code> file from CurseForge or MCPEDL.")
    if p["type"] == "map":
        return [get, ("Open the file", "and choose Minecraft when prompted. Wait for the import to finish."),
                ("Play:", f"find {n} in your worlds list and open it.")]
    if p["type"] == "skin":
        return [get, ("Open the file", "with Minecraft and wait for the import to finish."),
                ("Open the Dressing Room,", f"go to Classic Skins and select {n}."), ("Choose a skin", "and you're done.")]
    if d.get("packs"):
        imp, act = "with Minecraft and wait for the import to finish.", f"create or edit a world and turn on {n} under <em>Behavior Packs</em>."
    else:
        imp, act = "with Minecraft. It imports the behavior pack and the resource pack together.", f"create or edit a world and turn on {n} under <em>Behavior Packs</em> and <em>Resource Packs</em>."
    return [get, ("Open the file", imp), ("Activate it:", act), ("Play:", "load the world.")]

TESTED = "Minecraft 26.60 on a phone or tablet, by the creator. Other versions haven't been confirmed."  # change when you test on a newer version

def compat(p, d):
    rows = []
    if d.get("min"):
        rows.append(("Minimum version", f'Minecraft Bedrock {d["min"]}' + (f'. {d["mc_note"]}' if d.get("mc_note") else "")))
    else:
        rows.append(("Edition", "Minecraft Bedrock Edition. The file doesn't state a minimum version."))
    if p["type"] == "addon":
        rows.append(("Packs", d.get("packs", "Behavior pack and resource pack") if p["slug"] != "health-bar" else "Behavior pack, with an optional resource pack"))
    if d.get("api"):
        note = ("Not needed." if p["noexp"] else "The file only asks for stable script modules, so Beta APIs shouldn't be needed.")
        if p["slug"] == "java-craft":
            note += " One optional feature, skeleton strafing, needs experimental features."
        rows += [("Experiments", note), ("Script modules", f'<code>{d["api"].replace(", ", "</code> and <code>")}</code>')]
    if p["type"] == "addon":
        rows.append(("Tested on", TESTED))
    if d.get("multi"):
        rows.append(("Multiplayer", d["multi"]))
    body = '        <dl class="facts">\n' + "\n".join(f"          <div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows) + "\n        </dl>"
    if d.get("min"):
        body += '\n        <p class="note">The minimum version comes from the newest file and the script version it uses. Versions below it aren\'t supported by that file.</p>'
    return body

def changelog(d):
    out = []
    for date, ver, text in d["history"]:
        name = ("Version " + ver) if ver[0].isdigit() else ver
        out.append(f'          <li><h3>{E(name)}</h3> <time datetime="{date}">{fmt_date(date)}</time><p>{E(text) or "No release notes were published for this file."}</p></li>')
    return ('        <ol class="changelog">\n' + "\n".join(out) + "\n        </ol>\n"
            '        <p class="note">Dates show when each file was published on MCPEDL.</p>')

def video_html(p, kind):
    return f'''        <div class="video-wrap">
          <!-- The YouTube player loads only when the thumbnail is clicked (keeps the page fast) -->
          <button type="button" class="yt-facade" data-yt="{p["video"]}" data-title="{E(p["name"])} Minecraft Bedrock {kind} video" aria-label="Play video: {E(p["name"])}">
            <img src="https://i.ytimg.com/vi/{p["video"]}/hqdefault.jpg" width="480" height="360" alt="{E(p["name"])} video thumbnail" loading="lazy">
            <span class="yt-play" aria-hidden="true">{I["yt"]}</span>
          </button>
          <noscript><a href="https://www.youtube.com/watch?v={p["video"]}">Watch the {E(p["name"])} video on YouTube</a></noscript>
        </div>'''

def dl_buttons(p):
    return f'''<a class="btn btn-primary" href="{p["cf"]}" target="_blank" rel="noopener">{I["dl"]} Download on CurseForge</a>
            <a class="btn btn-secondary" href="{p["pe"]}" target="_blank" rel="noopener">{I["dl"]} Download on MCPEDL</a>'''

MORE_HELP = {
  "addon": 'New to this? See <a href="../tutorials/install-addons-android.html">installing addons on Android</a>, <a href="../install.html">iOS and Windows steps</a> or <a href="../tutorials/fix-import-failed.html">fixing a failed import</a>.',
  "map": 'New to this? See <a href="../tutorials/install-maps-android.html">installing maps on Android</a> or the <a href="../install.html">iOS and Windows steps</a>.',
  "skin": 'New to this? See <a href="../tutorials/install-skin-packs.html">installing skin packs</a>, also if friends can\'t see your skin.'}
FIX_HELP = ('General fixes: <a href="../tutorials/fix-missing-textures.html">missing textures</a>, <a href="../tutorials/fix-pack-conflicts.html">pack conflicts</a> and '
            '<a href="../tutorials/multiplayer-addon-problems.html">multiplayer problems</a>. ')

USAGE_TITLE = {"addon": "How to use it", "map": "How it plays", "skin": "What's inside"}

for p in PROJECTS:
    s, t, d = p["slug"], p["type"], DOCS[p["slug"]]
    st = ST.get(s, {})
    folder, label, kind = TYPES[t]
    path = page_of(p)
    strip = lambda x: re.sub("<[^>]+>", "", x)
    fixes = list(d.get("fixes", []))
    if t == "addon":
        packs = "the behavior pack is active" if d.get("packs") else "the behavior pack and the resource pack are active"
        fixes.append((BOTH_PACKS[0], BOTH_PACKS[1].replace("{packs}", packs)))

    sw = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": f'{p["name"]} – Minecraft Bedrock {kind.title()}',
          "alternateName": p["name"], "url": BASE + path, "description": p["meta"],
          "applicationCategory": "GameApplication", "applicationSubCategory": f"Minecraft Bedrock {kind}",
          "operatingSystem": "Android, iOS, Windows", "image": BASE + f"images/projects/{s}-og.jpg",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
          "author": {"@type": "Person", "name": "CarbodiumMc", "url": BASE},
          "featureList": [f for f, _ in p["features"]], "softwareRequirements": f'Minecraft {mc_label(p)}',
          "downloadUrl": [p["cf"], p["pe"]]}
    if t != "addon":           # maps and skin packs are content, not software
        sw = {"@context": "https://schema.org", "@type": "CreativeWork", "name": p["name"], "genre": f"Minecraft Bedrock {kind}", "url": BASE + path,
              "description": p["meta"], "image": BASE + f"images/projects/{s}-og.jpg", "isAccessibleForFree": True,
              "author": {"@type": "Person", "name": "CarbodiumMc", "url": BASE}, "sameAs": [p["cf"], p["pe"]]}
    elif re.fullmatch(r"\d+(\.\d+)*", p["version"]):
        sw["softwareVersion"] = p["version"]
    sw["dateModified"] = d["history"][0][0]; sw["datePublished"] = d["history"][-1][0]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in p["faq"]]}
    ld = [sw, crumbs_ld([("Home", ""), (label, folder + "/"), (p["name"], path)]), faq_ld]
    if p.get("video") and p.get("video_date"):      # Google requires the real upload date, so there's no data without it
        ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": f'{p["name"]} for Minecraft Bedrock', "description": p["short"],
                   "thumbnailUrl": f'https://i.ytimg.com/vi/{p["video"]}/hqdefault.jpg', "uploadDate": p["video_date"],
                   "embedUrl": f'https://www.youtube.com/embed/{p["video"]}'})

    feats = "\n".join(f'          <li><strong>{E(a)}</strong><span>{E(b)}</span></li>' for a, b in p["features"])
    made = "".join(f'<a href="../development/{a}.html">{x}</a>' + (" and " if n == 0 and len(dev.FOR_PROJECT[s]) == 2 else "") for n, (a, x) in enumerate(dev.FOR_PROJECT.get(s, [])))
    made = f'\n        <p class="note">Make addons yourself? Read {made}.</p>' if made else ""
    parts = [("overview", "Overview", sec("overview", f'About {E(p["name"])}', "\n".join(f"        <p>{E(x)}</p>" for x in p["description"]) + f'\n        <p class="who">{d["who"]}</p>')),
             ("features", "Features", sec("features", "Features", f'        <ul class="feature-list">\n{feats}\n        </ul>{made}', wide=True)),
             ("usage", USAGE_TITLE[t], sec("usage", USAGE_TITLE[t], "\n".join(usage_block(b) for b in d["usage"])))]
    if d.get("images"):
        title = "Screenshots" if any(k == "shot" for _, k, _ in d["images"]) else "Pictures"
        parts.append(("gallery", title, sec("gallery", title, gallery(p, d["images"]), wide=True)))
    if p.get("video"):
        parts.append(("video", "Video", sec("video", "Video", video_html(p, kind))))
    steps = "\n".join(f"          <li><strong>{a}</strong> {b}</li>" for a, b in install_steps(p, d))
    parts.append(("install", "Install", sec("install", "How to install", f'        <ol class="steps">\n{steps}\n        </ol>\n        <p class="note">{MORE_HELP[t]}</p>')))
    parts.append(("compatibility", "Compatibility", sec("compatibility", "Compatibility", compat(p, d))))
    help_body = ""
    if d.get("limits"):
        help_body += '        <h3>Known limits</h3>\n' + li(d["limits"], "plain") + "\n"
    if fixes:
        help_body += ('        <h3>Troubleshooting</h3>\n' if d.get("limits") else "") + details(fixes)
    help_title = "Known limits and fixes" if d.get("limits") else "Troubleshooting"
    help_body += f'\n        <p class="note">{FIX_HELP if t == "addon" else ""}Found something else? <a href="../contact.html?project={s}#report">Prepare a bug report</a>.</p>'
    parts.append(("help", help_title, sec("help", help_title, help_body)))
    parts.append(("faq", "FAQ", sec("faq", "FAQ", details([(E(q), a) for q, a in p["faq"]]))))
    parts.append(("changelog", "Changelog", sec("changelog", "Changelog", changelog(d))))
    files = "\n".join(f'          <li><code>{E(n)}</code><span>{E(w)}{" (" + sz + ")" if sz else ""}</span></li>' for n, sz, w in d["files"])
    parts.append(("files", "Download", sec("files", f'Download {E(p["name"])}', f'''        <p>The buttons open the project's own page on CurseForge or MCPEDL, where you pick the file. {"These are the newest files:" if len(d["files"]) > 1 else "This is the newest file:"}</p>
        <ul class="files">
{files}
        </ul>
        <div class="downloads">
            {dl_buttons(p)}
        </div>''')))
    toc = "\n".join(f'          <li><a href="#{i}">{n}</a></li>' for i, n, _ in parts)
    html_of = {i: h for i, _, h in parts}
    before = "".join(html_of.get(i, "") for i in ("overview",))
    middle = "".join(html_of.get(i, "") for i in ("features", "usage", "gallery", "video", "install", "compatibility"))
    after = "".join(html_of.get(i, "") for i in ("help", "faq", "changelog"))
    tag = f'<span class="tag">{p["badge"].capitalize()}</span>' if p["badge"] else ""
    exp = ""
    if t == "addon":
        exp = "Experiments: not needed · " if p["noexp"] else ""
    related = "\n".join(card(BY[x], "../") for x in d["related"])
    has_num = p["version"][0].isdigit() and t != "skin"

    page = head(p["title"], p["meta"], path, "../", ld, og_type="article", og=f"images/projects/{s}-og.jpg", og_alt=f'{p["name"]}, a Minecraft Bedrock {kind}') + navbar("../", t) + f'''
  <main id="main" class="project">
    <nav class="breadcrumb container" aria-label="Breadcrumb">
      <ol>
        <li><a href="../">Home</a></li>
        <li><a href="../{folder}/">{E(label)}</a></li>
        <li aria-current="page">{E(p["name"])}</li>
      </ol>
    </nav>

    <section class="project-hero" aria-label="{E(p["name"])}">
      <div class="container project-hero-grid">
        <div style="position:relative">
          {tag}
          {media(p, f'{p["name"]} – Minecraft Bedrock {kind}')}
        </div>
        <div>
          <span class="label">{E(p["category"] if kind.split()[0] in p["category"].lower() else p["category"] + " " + kind)}</span>
          <h1>{E(p["name"])}</h1>
          <p class="lead">{E(p["short"])}</p>
          <dl class="specs">
            <div><dt>Downloads</dt><dd data-stat="{s}:downloads">{(f'{st.get("downloads"):,}' if st.get("downloads") is not None else "–")}</dd></div>
            <div><dt>Rating</dt><dd class="rating-cell" data-stat="{s}:rating">{(stars_html(st.get("rating")) + f' <b>{st["rating"]:.1f}</b> / 5') if st.get("rating") is not None else "Not rated yet"}</dd></div>
            <div><dt>{"Version" if has_num else ("Includes" if t == "skin" else "Version")}</dt><dd>{E(p["version"])}</dd></div>
            <div><dt>Minecraft</dt><dd>{E(mc_label(p))}</dd></div>
          </dl>
          <p class="meta-line">{("Updated <span data-stat=\"" + s + ":updated\">" + fmt_date(st.get("updated")) + "</span> · ") if st.get("updated") else ""}{exp}File type: {FILETYPE[t]} · Free</p>
          <div class="downloads" id="download">
            {dl_buttons(p)}
          </div>
          <p class="note">Liked it? <a href="{p["pe"]}" target="_blank" rel="noopener">Rate it on MCPEDL</a>. Ratings and downloads here come from MCPEDL.</p>
          <div class="share-row">
            <button type="button" class="share-btn" data-share>{I["share"]} Share</button>
            <a class="share-btn" href="https://wa.me/?text={E(p["name"])}%20%E2%80%93%20{BASE}{path}" target="_blank" rel="noopener" aria-label="Share on WhatsApp">WhatsApp</a>
            <a class="share-btn" href="https://twitter.com/intent/tweet?text={E(p["name"])}%20for%20Minecraft%20Bedrock&amp;url={BASE}{path}" target="_blank" rel="noopener" aria-label="Share on X">X</a>
            <a class="share-btn bug" href="../contact.html?project={s}#report">Report a bug</a>
          </div>
        </div>
      </div>
    </section>

    <nav class="page-toc container" aria-labelledby="toc-title">
      <h2 id="toc-title">On this page</h2>
      <ul>
{toc}
      </ul>
    </nav>
{before}{ad(1, "project page, after overview")}{middle}{ad(2, "project page, before known limits")}{after}
    <section class="section" aria-labelledby="chart-title" data-chart-section hidden>
      <div class="container narrow">
        <div class="section-head"><h2 id="chart-title">Downloads over time</h2><span class="count" data-chart-gain></span></div>
        <div class="chart" data-chart="{s}" role="img" aria-label="Downloads of {E(p["name"])} over time"></div>
        <p class="note">Total downloads per day, read from MCPEDL (synced with CurseForge).</p>
      </div>
    </section>
{html_of["files"]}
    <section class="section" aria-labelledby="related-title">
      <div class="container">
        <h2 id="related-title">Related projects</h2>
        <div class="card-grid" data-project-grid data-slugs="{",".join(d["related"])}">
{related}
        </div>
        <p class="see-all"><a href="./">See all {TYPES[t][1].lower() if t != "skin" else "skin packs"}</a></p>
      </div>
    </section>
{ad(3, "project page, after related projects")}
  </main>
''' + footer("../")
    write(path, page)

# ================================================================ CATEGORY PAGES (/addons/, /maps/, /skins/)
def vkey(v):
    return [int(x) for x in v.split(".")]

for t, c in CATALOG.items():
    folder, label, kind = TYPES[t]
    items = [p for p in PROJECTS if p["type"] == t]
    groups = [(g, txt, [p for p in items if p["group"] == g]) for g, txt in GROUPS[t]]
    groups = [g for g in groups if g[2]]
    if t == "addon":
        chips = '<button type="button" class="chip on" aria-pressed="true" data-group="">All</button>' + "".join(
            f'<button type="button" class="chip" aria-pressed="false" data-group="{E(g)}">{E(g)}</button>' for g, _, _ in groups)
        vers = sorted({DOCS[p["slug"]]["min"] for p in items}, key=vkey)
        opts = "".join(f'<option value="{v}">{v}{" or newer" if v == vers[-1] else ""}</option>' for v in reversed(vers))
        body = f'''
    <section class="section catalog" aria-label="All addons" data-catalog>
      <div class="container">
        <form class="finder" role="search" data-finder>
          <label class="find-text">Search addons <input type="search" name="find" placeholder="For example: chest, ore, HUD" autocomplete="off"></label>
          <label class="find-mc">Your Minecraft version <select name="mc"><option value="">Any version</option>{opts}</select></label>
          <div class="chips" role="group" aria-label="Addon type">{chips}</div>
          <p class="find-count" role="status" data-find-count>{len(items)} addons</p>
        </form>
        <div class="panel find-empty" data-find-empty hidden>
          <h2>No addons match</h2>
          <p>Try a shorter word, another type or a newer Minecraft version.</p>
          <button type="button" class="btn btn-secondary" data-find-reset>Clear filters</button>
        </div>
''' + "".join(f'''
        <div class="group" data-group-block>
          <h2 id="{g.lower().replace(" ", "-")}">{E(g)}</h2>
          <p class="sub">{E(txt)}</p>
          <div class="card-grid" data-project-grid data-type="{t}" data-group="{E(g)}">
{chr(10).join(card(p, "../") for p in ps)}
          </div>
        </div>
''' for g, txt, ps in groups) + '''
      </div>
    </section>
'''
        steps_link, steps_text = "install.html", "Every addon here installs the same way: download the .mcaddon file, open it with Minecraft, then turn it on for a world."
    else:
        body = f'''
    <section class="section catalog" aria-labelledby="all-title">
      <div class="container">
        <h2 id="all-title">{"All maps" if t == "map" else "All skin packs"}</h2>
        <div class="card-grid" data-project-grid data-type="{t}">
{chr(10).join(card(p, "../") for p in items)}
        </div>
      </div>
    </section>
'''
        steps_link = "install.html#maps-skins"
        steps_text = ("Open the .mcworld file with Minecraft and the map appears in your worlds list." if t == "map"
                      else "Open the .mcpack file with Minecraft, then choose a skin under Classic Skins in the Dressing Room.")
    if c.get("table"):
        ttl, cols, rows = c["table"]
        rows = [[f'<a href="{r[0]}.html">{E(BY[r[0]]["name"])}</a>'] + r[1:] for r in rows]
        body += sec("compare", ttl, table(ttl, cols, rows, show_caption=False))
    others = [x for x in TYPES if x != t]
    body += ad(1, f"{folder} page, after the list") + sec("installing", "Installing", f'''        <p>{steps_text} <a href="../{steps_link}">Read the install guide</a> for steps on Android, iOS and Windows, or see the <a href="../tutorials/{ {"addon": "install-addons-android", "map": "install-maps-android", "skin": "install-skin-packs"}[t] }.html">full tutorial</a>. Import not working? <a href="../tutorials/fix-import-failed.html">Fix it here</a>.</p>
        <p>Looking for something else? See the {" and the ".join(f'<a href="../{TYPES[x][0]}/">{"skin packs" if x == "skin" else TYPES[x][1].lower()}</a>' for x in others)}.</p>''')
    ld = [crumbs_ld([("Home", ""), (label, folder + "/")]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": c["h1"], "url": BASE + folder + "/", "description": c["meta"],
           "isPartOf": {"@id": BASE + "#website"},
           "mainEntity": {"@type": "ItemList", "numberOfItems": len(items),
                          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": BASE + page_of(p), "name": p["name"]} for i, p in enumerate(items)]}}]
    write(f"{folder}/index.html", head(c["title"], c["meta"], folder + "/", "../", ld) + navbar("../", t) + f'''
  <main id="main">
    <nav class="breadcrumb container" aria-label="Breadcrumb">
      <ol>
        <li><a href="../">Home</a></li>
        <li aria-current="page">{E(label)}</li>
      </ol>
    </nav>
    <section class="page-hero">
      <div class="container">
        <h1>{E(c["h1"])}</h1>
        <p>{E(c["intro"])}</p>
      </div>
    </section>
{body}
  </main>
''' + footer("../"))

# ================================================================ ARTICLES (/tutorials/ and /development/)
EXAMPLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "examples")
_uuids = {}

def example_file(rel):
    """An example file, with its UUIDs replaced so that nobody copies the same ones."""
    text = open(os.path.join(EXAMPLES, rel), encoding="utf-8").read().rstrip("\n")
    return re.sub(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}",
                  lambda m: _uuids.setdefault(m.group(0), f"NEW-UUID-{len(_uuids) + 1}"), text)

JS_WORDS = "import|from|export|const|let|function|return|if|for|of|while|new|try|catch|async|await|yield|instanceof|true|false|null|undefined"
TOKEN = {
  "js": re.compile(r"(?P<c>//[^\n]*|/\*.*?\*/)|(?P<s>\"(?:[^\"\\\n]|\\.)*\"|`[^`]*`)|(?P<n>\b\d+(?:\.\d+)?\b)|(?P<k>\b(?:" + JS_WORDS + r")\b)", re.S),
  "json": re.compile(r"(?P<p>\"(?:[^\"\\]|\\.)*\"(?=\s*:))|(?P<s>\"(?:[^\"\\]|\\.)*\")|(?P<n>-?\b\d+(?:\.\d+)?\b)|(?P<k>\b(?:true|false|null)\b)"),
}

def code_block(lang, title, text):
    """Code with colors added at build time, so no highlighting script is needed."""
    out, pos = [], 0
    if lang in TOKEN:
        for m in TOKEN[lang].finditer(text):
            out.append(E(text[pos:m.start()])); out.append(f'<span class="t-{m.lastgroup}">{E(m.group(0))}</span>'); pos = m.end()
    out.append(E(text[pos:]))
    copy = '<button type="button" class="copy" data-copy>Copy</button>' if lang in TOKEN else ""
    return (f'        <figure class="code"><figcaption><span>{E(title)}</span>{copy}</figcaption>'
            f'<pre tabindex="0"><code>{"".join(out)}</code></pre></figure>')

CAT_ICON = {"Installing": "dl", "Fixing problems": "bolt", "Multiplayer": "users", "Storage and backups": "shield", "Map guides": "map",
            "Pack basics": "cube", "Items and entities": "skin", "Script API": "code", "Testing and performance": "bolt"}

def tut_card(t, root=""):
    hay = " ".join([t["h1"], t["card"], t["cat"], t["keys"]]).lower()
    return (f'          <a class="tut-card" href="{root}{t["slug"]}.html" data-find="{E(hay)}" data-cat="{E(t["cat"])}">{I[CAT_ICON[t["cat"]]]}'
            f'<span><b>{E(t["h1"])}</b><span>{E(t["card"])}</span></span></a>')

def tut_block(b):
    k = b[0]
    if k == "p": return f"        <p>{b[1]}</p>"
    if k == "h3": return f"        <h3>{b[1]}</h3>"
    if k == "steps": return li(b[1], "steps", "ol")
    if k == "list": return li(b[1], "plain")
    if k == "table": return table(b[1], b[2], b[3])
    if k == "pre": return f'        <pre tabindex="0"><code>{E(b[1])}</code></pre>'
    if k == "code": return code_block(b[1], b[2], b[3])
    if k == "file":
        lang = {"json": "json", "js": "js"}.get(b[1].rsplit(".", 1)[-1], "text")
        return code_block(lang, b[1].split("/", 1)[1], example_file(b[1]))
    if k == "tip": return f'        <div class="callout"><strong>Tip.</strong> {b[1]}</div>'
    if k == "warn": return f'        <div class="callout warn"><strong>Important.</strong> {b[1]}</div>'
    if k == "img":
        w, h = img_size(f"images/gallery/{b[1]}.webp"); sw, _ = img_size(f"images/gallery/{b[1]}-s.webp")
        return f'''        <figure class="tut-fig"><img src="../images/gallery/{b[1]}.webp" srcset="../images/gallery/{b[1]}-s.webp {sw}w, ../images/gallery/{b[1]}.webp {w}w" sizes="(min-width: 860px) 820px, 92vw" width="{w}" height="{h}" loading="lazy" alt="{E(b[3])}">
          <figcaption><span class="pic-kind">{"Screenshot" if b[2] == "shot" else "Artwork"}</span> {E(b[3])}</figcaption></figure>'''
    raise ValueError(k)

def article_page(t, S):
    BYSLUG = {x["slug"]: x for x in S["items"]}
    path = f'{S["dir"]}/{t["slug"]}.html'
    heads = [(i, n) for i, n, _ in t["body"]] + ([("faq", "Questions")] if t["faq"] else [])
    toc = "\n".join(f'          <li><a href="#{i}">{E(n)}</a></li>' for i, n in heads)
    secs = []
    for n, (i, name, blocks) in enumerate(t["body"]):
        secs.append(f'      <section aria-labelledby="{i}">\n        <h2 id="{i}">{E(name)}</h2>\n' + "\n".join(tut_block(b) for b in blocks) + "\n      </section>")
    half = (len(secs) + 1) // 2
    upd = f' · Updated <time datetime="{t["updated"]}">{fmt_date(t["updated"])}</time>' if t.get("updated") else ""
    ld = [{"@context": "https://schema.org", "@type": S["ld"], "headline": t["h1"], "description": t["meta"], "url": BASE + path, "mainEntityOfPage": BASE + path,
           "datePublished": t["date"], "dateModified": t.get("updated", t["date"]), "image": BASE + "images/og-banner.jpg",
           "author": {"@type": "Person", "name": "CarbodiumMc", "url": BASE + "about.html"}, "publisher": {"@id": BASE + "#person"}, "inLanguage": "en"},
          crumbs_ld([("Home", ""), (S["name"], S["dir"] + "/"), (t["h1"], path)])]
    if t["faq"]:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in t["faq"]]})
    needs = ""
    if t.get("needs"):
        needs = ('      <dl class="needs"><div><dt>You need</dt><dd>' + "; ".join(E(x[0].lower() + x[1:]) if not x.startswith(("A ", "Node", "Minecraft", "You", "Basic", "Your", "The")) else E(x) for x in t["needs"])
                 + f'</dd></div><div><dt>Applies to</dt><dd>{E(t["applies"])}</dd></div></dl>\n')
    faq = f'      <section aria-labelledby="faq">\n        <h2 id="faq">Questions</h2>\n{details([(E(q), a) for q, a in t["faq"]])}\n      </section>' if t["faq"] else ""
    src = ", ".join(f'<a href="{u}" target="_blank" rel="noopener">{E(n)}</a>' for n, u in t["sources"])
    og = social_card(S["dir"] + "-" + t["slug"], S["name"], t["h1"])
    ld[0]["image"] = BASE + og
    page = head(t["title"], t["meta"], path, "../", ld, og_type="article", og=og, og_alt=t["h1"]) + navbar("../", S["nav"]) + f'''
  <main id="main" class="tutorial">
    <nav class="breadcrumb container" aria-label="Breadcrumb">
      <ol>
        <li><a href="../">Home</a></li>
        <li><a href="./">{S["name"]}</a></li>
        <li aria-current="page">{E(t["h1"])}</li>
      </ol>
    </nav>
    <article class="container narrow">
      <header>
        <h1>{E(t["h1"])}</h1>
        <p class="by">By <a href="../about.html">CarbodiumMc</a> · <time datetime="{t["date"]}">{fmt_date(t["date"])}</time>{upd} · {E(t["cat"])}{(" · " + t["level"]) if t.get("level") else ""}</p>
{chr(10).join(f'        <p class="lead">{x}</p>' for x in t["intro"])}
      </header>
{needs}      <nav class="page-toc" aria-labelledby="toc-title">
        <h2 id="toc-title">In this {S["unit"]}</h2>
        <ul>
{toc}
        </ul>
      </nav>
{chr(10).join(secs[:half])}
{ad(1, "tutorial, middle")}
{chr(10).join(secs[half:])}
{faq}
      <aside class="checked" aria-label="How this was checked">
        <p><strong>How this was checked.</strong> {t["checked"]}</p>
        <p>Sources: {src}.</p>
        <p>Something doesn't match your game? <a href="../contact.html?kind=mistake&amp;page={S["dir"]}/{t["slug"]}#report">Tell me</a> so I can correct it.</p>
      </aside>
    </article>
    <section class="section" aria-labelledby="related-title">
      <div class="container">
        <h2 id="related-title">Related {S["unit"]}s</h2>
        <div class="tut-grid">
{chr(10).join(tut_card(BYSLUG[r]) for r in t["related"])}
        </div>
        <p class="see-all"><a href="./">{S["all"]}</a></p>
      </div>
    </section>
{ad(2, "tutorial, bottom")}
  </main>
''' + footer("../")
    write(path, page)

def article_index(S):
    tut_groups = [(c, txt, [t for t in S["items"] if t["cat"] == c]) for c, txt in S["cats"]]
    tut_groups = [g for g in tut_groups if g[2]]
    chips = '<button type="button" class="chip on" aria-pressed="true" data-group="">All</button>' + "".join(
        f'<button type="button" class="chip" aria-pressed="false" data-group="{E(g)}">{E(g)}</button>' for g, _, _ in tut_groups)
    write(S["dir"] + "/index.html", head(S["title"], S["meta"],
        S["dir"] + "/", "../", [crumbs_ld([("Home", ""), (S["name"], S["dir"] + "/")]),
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": S["h1"], "url": BASE + S["dir"] + "/", "isPartOf": {"@id": BASE + "#website"},
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(S["items"]), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": BASE + f'{S["dir"]}/{t["slug"]}.html', "name": t["h1"]} for i, t in enumerate(S["items"])]}}]) + navbar("../", S["nav"]) + f'''
  <main id="main">
    <nav class="breadcrumb container" aria-label="Breadcrumb">
      <ol>
        <li><a href="../">Home</a></li>
        <li aria-current="page">{S["name"]}</li>
      </ol>
    </nav>
    <section class="page-hero">
      <div class="container">
        <h1>{S["h1"]}</h1>
        <p>{S["intro"]}</p>
      </div>
    </section>
    <section class="section catalog" aria-label="{S["all"]}">
      <div class="container">
        <form class="finder" role="search" data-finder data-unit="{S["unit"]}">
          <label class="find-text wide">Search {S["unit"]}s <input type="search" name="find" placeholder="{S["ph"]}" autocomplete="off"></label>
          <div class="chips" role="group" aria-label="Topic">{chips}</div>
          <p class="find-count" role="status" data-find-count>{len(S["items"])} {S["unit"]}s</p>
        </form>
        <div class="panel find-empty" data-find-empty hidden>
          <h2>No {S["unit"]}s match</h2>
          <p>Try a shorter word or another topic. You can also ask on <a href="{LINKS["discord"]}" target="_blank" rel="noopener">Discord</a>.</p>
          <button type="button" class="btn btn-secondary" data-find-reset>Clear filters</button>
        </div>
''' + "".join(f'''
        <div class="group" data-group-block>
          <h2 id="{c.lower().replace(" ", "-")}">{E(c)}</h2>
          <p class="sub">{E(txt)}</p>
          <div class="tut-grid">
{chr(10).join(tut_card(t) for t in ts)}
          </div>
        </div>
''' for c, txt, ts in tut_groups) + f'''
      </div>
    </section>
{S["extra"]}
{ad(1, "article list, bottom")}
  </main>
''' + footer("../"))

TUTORIAL_SECTION = {
  "dir": "tutorials", "name": "Tutorials", "nav": "guides", "unit": "tutorial", "all": "All tutorials", "ld": "Article", "items": TUTORIALS, "cats": TUT_CATS,
  "title": "Minecraft Bedrock Tutorials & Fixes | CarbodiumMc", "h1": "Minecraft Bedrock tutorials", "ph": "For example: duplicate, purple, backup",
  "meta": "Tutorials for Minecraft Bedrock and MCPE: install addons, maps and skins, fix failed imports and missing textures, play together and back up your worlds.",
  "intro": "Help with installing, fixing and organizing addons, maps and skins on phones and PC. The examples come from real addon files, and every tutorial says how it was checked.",
  "extra": '''    <section class="section" aria-labelledby="quick-title">
      <div class="container narrow">
        <h2 id="quick-title">Just need the short version?</h2>
        <p>The <a href="../install.html">install guide</a> has the steps for Android, iPhone and Windows on one page. The <a href="../faq.html">FAQ</a> answers quick questions about my projects. Making your own addon? Go to <a href="../development/">development</a>.</p>
      </div>
    </section>'''}
_res = "\n".join(f'          <li><a href="{u}" target="_blank" rel="noopener">{E(n)}</a> <span>{E(d)}</span></li>' for n, u, d in dev.RESOURCES)
DEV_SECTION = {
  "dir": "development", "name": "Development", "nav": "dev", "unit": "article", "all": "All articles", "ld": "TechArticle", "items": dev.ARTICLES, "cats": dev.CATS,
  "title": "Minecraft Bedrock Addon Development | CarbodiumMc", "h1": "Minecraft Bedrock addon development", "ph": "For example: uuid, forms, runJob",
  "meta": "Learn Bedrock addon development from working code: behavior and resource packs, custom items, entities, the Script API, debugging and performance.",
  "intro": "How Bedrock addons work, from the first manifest to scripts that stay fast on a phone. Most articles use one small example addon that you can follow file by file, and show how the addons on this site solve the same problem.",
  "extra": f'''    <section class="section" aria-labelledby="order-title">
      <div class="container narrow">
        <h2 id="order-title">New to this? Read in this order</h2>
        <ol class="plain-steps">
          <li><a href="behavior-packs.html">Behavior packs</a>, then <a href="resource-packs.html">resource packs</a></li>
          <li><a href="custom-item.html">Make a custom item</a> with both</li>
          <li><a href="script-api.html">How scripts run</a></li>
          <li><a href="debugging.html">Find out why it doesn't work</a>. You'll need it sooner than you think.</li>
        </ol>
      </div>
    </section>
    <section class="section" aria-labelledby="tools-title">
      <div class="container narrow">
        <h2 id="tools-title">Tools and references</h2>
        <p>These are made by others. I link them because they're useful.</p>
        <ul class="refs">
{_res}
        </ul>
      </div>
    </section>'''}
for S in (TUTORIAL_SECTION, DEV_SECTION):
    for t in S["items"]:
        article_page(t, S)
    article_index(S)

# ================================================================ ABOUT / CONTACT / TERMS
socials = [("ic-discord", "discord", "Discord", "Questions, bug reports and ideas", LINKS["discord"]),
           ("ic-mcpedl", "mcpedl", "MCPEDL", "Projects, ratings and comments", LINKS["mcpedl"]),
           ("ic-cf", "cf", "CurseForge", "Projects and downloads", LINKS["curseforge"]),
           ("ic-yt", "yt", "YouTube", "Showcase videos", LINKS["youtube"])]
def social_cards(h="h3"):
    return "\n".join(f'''          <a class="social-card" href="{u}" target="_blank" rel="noopener">
            <span class="icon {c}">{I[ic]}</span>
            <div><{h}>{n}</{h}><p>{d}</p></div>
          </a>''' for c, ic, n, d, u in socials)

EMAIL = "carbodiummc@gmail.com"
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
DISCORD = f'<a href="{LINKS["discord"]}" target="_blank" rel="noopener">Discord</a>'

def page_top(crumb, h1, intro, label=""):
    return f'''
  <main id="main">
    <nav class="breadcrumb container" aria-label="Breadcrumb">
      <ol>
        <li><a href="./">Home</a></li>
        <li aria-current="page">{crumb}</li>
      </ol>
    </nav>
    <section class="page-hero">
      <div class="container">
        <h1>{h1}</h1>
        <p>{intro}</p>
      </div>
    </section>
'''

about = head("About CarbodiumMc | Minecraft Bedrock Creator",
             "Who runs CarbodiumMc, what you'll find on this site, how project information is checked, and what happens when you report a mistake or a bug.",
             "about.html", "", [dict({"@context": "https://schema.org"}, **ORG), crumbs_ld([("Home", ""), ("About", "about.html")]),
             {"@context": "https://schema.org", "@type": "AboutPage", "url": BASE + "about.html", "name": "About CarbodiumMc", "mainEntity": {"@id": BASE + "#person"}}]) + navbar("", "about") + f'''
  <main id="main">
    <nav class="breadcrumb container" aria-label="Breadcrumb">
      <ol>
        <li><a href="./">Home</a></li>
        <li aria-current="page">About</li>
      </ol>
    </nav>
    <section class="section">
      <div class="container about-grid">
        <img class="about-logo" src="images/logo-512.webp" width="512" height="512" alt="CarbodiumMc logo">
        <div>
          <h1>About CarbodiumMc</h1>
          <p class="lead">CarbodiumMc is the name I publish under. I make free addons, maps and skin packs for Minecraft Bedrock Edition, the version that runs on phones, tablets, consoles and Windows. Many players still call it MCPE.</p>
          <p>Most of my projects are about automation and saving time in Survival: building faster, mining smarter, finding things again. I also work on gaming, software and digital projects outside Minecraft.</p>
          <div class="btn-row">
            <a class="btn btn-primary" href="addons/">Browse addons</a>
            <a class="btn btn-secondary" href="contact.html">Contact me</a>
          </div>
        </div>
      </div>
    </section>
    <section class="section prose" aria-labelledby="here-title">
      <div class="container narrow">
        <h2 id="here-title">What you'll find here</h2>
        <ul>
          <li><a href="addons/">{count["addon"]} addons</a> for building, mining, storage, combat, lighting and navigation. All of them use Minecraft's official Script API.</li>
          <li><a href="maps/">{count["map"]} survival maps</a> and <a href="skins/">{count["skin"]} skin packs</a> with 100 skins each.</li>
          <li><a href="tutorials/">{len(TUTORIALS)} tutorials</a> for players, mostly about installing addons and fixing them.</li>
          <li><a href="development/">{len(dev.ARTICLES)} development articles</a> for people who make addons themselves.</li>
        </ul>
        <p>The oldest project on this site went up on MCPEDL in July 2026. The files themselves are on CurseForge and MCPEDL, not here.</p>
        <h2 id="why-title">Why this site exists</h2>
        <p>A download page tells you what an addon can do. It rarely tells you which Minecraft version it needs, what it can't do, or why it isn't working. That's what I want this site to answer, before you download and after.</p>
        <h2 id="info-title">How project information is checked</h2>
        <ul>
          <li><strong>Versions</strong> come from the newest file: its manifest, and the script version it asks for. Where that differs from the text on MCPEDL, the project page says so.</li>
          <li><strong>Recipes, commands and settings</strong> are taken from the files, not from memory.</li>
          <li><strong>Tests</strong> are listed separately from the minimum version. The minimum tells you what a file was made for, not that it was tried on every version or phone.</li>
          <li><strong>Pictures</strong> are labelled “Screenshot” only if they were taken in the game. Everything else is marked “Artwork”.</li>
          <li><strong>Downloads and ratings</strong> are read from MCPEDL every few hours. Low ratings are shown like any others.</li>
          <li><strong>Tutorials</strong> end with a note on how they were checked and which sources they use.</li>
        </ul>
        <h2 id="make-title">How I make addons</h2>
        <p>I make my addons with the help of AI tools and test them in Minecraft on a phone or tablet, most recently on version 26.60. AI speeds up the writing of code, but it also makes mistakes that look convincing. So what counts is whether an addon works in the game.</p>
        <p>I can't try every device and every combination of addons. That's why reports from players matter, and why each page tells you which version was tested.</p>
        <h2 id="fix-title">When something is wrong</h2>
        <p>Every project page lists its known limits. If you find a bug that isn't there, <a href="contact.html#report">send a report</a>. Confirmed problems are added to the project page, and fixes come out as a new file on CurseForge and MCPEDL with an entry in the changelog.</p>
        <p>Mistakes on this website count too. If a version, a recipe or a step is wrong, tell me and I'll correct the page.</p>
        <h2 id="who-title">Who runs this site</h2>
        <p>This is a personal, independent website, run by me as CarbodiumMc. It isn't an official Minecraft site and isn't approved by or associated with Mojang or Microsoft.</p>
        <p>All downloads are free. The site may show ads from Google. They don't influence what I write. The ad spaces I place myself are never next to a download button, but Google can also place ads automatically. More in the <a href="privacy.html">privacy policy</a> and the <a href="terms.html">terms</a>.</p>
      </div>
    </section>
{ad(1, "about page")}
    <section class="section" aria-labelledby="find-title">
      <div class="container">
        <h2 id="find-title">Find me online</h2>
        <div class="social-grid">
{social_cards()}
        </div>
      </div>
    </section>
  </main>
''' + footer("")
write("about.html", about)

_opts = "\n".join(f'                <optgroup label="{lab}">\n' + "\n".join(f'                  <option value="{p["slug"]}" data-version="{E(p["version"])}" data-page="{p["pe"]}">{E(p["name"])}</option>' for p in PROJECTS if p["type"] == t) + "\n                </optgroup>"
                  for t, lab in (("addon", "Addons"), ("map", "Maps"), ("skin", "Skin packs")))
contact = head("Contact and Support | CarbodiumMc",
               "Contact CarbodiumMc about a bug, a download, compatibility, an idea or a copyright concern. Includes a form that prepares a complete bug report.",
               "contact.html", "", [{"@context": "https://schema.org", "@type": "ContactPage", "url": BASE + "contact.html", "name": "Contact CarbodiumMc"},
               crumbs_ld([("Home", ""), ("Contact", "contact.html")])]) + navbar("", "contact") + page_top("Contact", "Contact and support",
               f"Join me on Discord, or write to {MAIL}. You can also leave a comment on the project's MCPEDL page.") + f'''
    <section class="section prose" style="border-top:0;padding-top:20px" aria-labelledby="topic-title">
      <div class="container narrow">
        <h2 id="topic-title" style="margin-top:0">What is it about?</h2>
{table("Contact topics", ["Topic", "Try this first", "Then"], [
  ["Something doesn't work", '<a href="tutorials/">Tutorials</a>, and the known limits on the project page', '<a href="#report">Prepare a bug report</a>'],
  ["A download fails", '<a href="tutorials/fix-import-failed.html">Fix a failed import</a>', '<a href="?kind=download#report">Report it</a>'],
  ["Will it run on my version?", 'The version filter on the <a href="addons/">addons page</a>', DISCORD],
  ["An idea or a question", '<a href="faq.html">FAQ</a>', f'<a href="?kind=idea#report">Send your idea</a>, or ask on {DISCORD}'],
  ["A mistake on this website", "Copy the link of the page", '<a href="?kind=mistake#report">Report it</a>'],
  ["Copyright or content", '<a href="terms.html#copyright">What to include</a>', MAIL.replace(EMAIL + "</a>", "Email</a>")]], show_caption=False)}
        <p class="note">I read messages myself and can't promise a reply within a certain time. Discord and MCPEDL need an account, and Discord has its own minimum age. Email works without either.</p>
      </div>
    </section>

    <!-- BUG REPORT: runs only in the browser. It prepares text to copy and sends nothing. -->
    <section class="section" id="report" aria-labelledby="report-title">
      <div class="container narrow">
        <h2 id="report-title">Report a problem or send an idea</h2>
        <p>Fill this in and you get a complete message to send by email or paste into Discord or an MCPEDL comment. <strong>Nothing is sent or saved by this page.</strong></p>
        <form class="report-form" data-report novalidate>
          <div class="field">
            <label for="r-kind">What is it about?</label>
            <select id="r-kind" name="kind">
              <option value="bug">A bug in a project</option>
              <option value="download">A download that doesn't work</option>
              <option value="mistake">A mistake on this website</option>
              <option value="idea">An idea for a tutorial or project</option>
            </select>
          </div>
          <div class="field" data-for="bug download">
            <label for="r-project">Project <span class="req">(required)</span></label>
            <select id="r-project" name="project" required aria-describedby="e-project">
                <option value="">Choose a project</option>
{_opts}
            </select>
            <p class="error" id="e-project" hidden>Choose the project.</p>
          </div>
          <div class="field" data-for="mistake">
            <label for="r-page">Which page?</label>
            <input id="r-page" name="page" autocomplete="off" placeholder="The address or the title">
          </div>
          <div class="field half" data-for="bug">
            <label for="r-mc">Minecraft version <span class="req">(required)</span></label>
            <input id="r-mc" name="mc" required autocomplete="off" placeholder="For example 1.26.30" aria-describedby="e-mc">
            <p class="error" id="e-mc" hidden>Enter the version shown on Minecraft's main menu.</p>
          </div>
          <div class="field half" data-for="bug download">
            <label for="r-device">Device</label>
            <input id="r-device" name="device" autocomplete="off" placeholder="For example Redmi Note 12, Android 14">
          </div>
          <div class="field">
            <label for="r-what"><span data-what>What happened, and what did you expect?</span> <span class="req">(required)</span></label>
            <textarea id="r-what" name="what" rows="4" required aria-describedby="e-what"></textarea>
            <p class="error" id="e-what" hidden>Write a sentence or two.</p>
          </div>
          <div class="field" data-for="bug">
            <label for="r-other">Other addons in the same world</label>
            <input id="r-other" name="other" autocomplete="off">
          </div>
          <button type="submit" class="btn btn-primary">Create the message</button>
        </form>
        <div class="report-out" data-report-out hidden>
          <h3 id="out-title" tabindex="-1">Your message</h3>
          <textarea rows="9" readonly aria-labelledby="out-title"></textarea>
          <div class="btn-row">
            <button type="button" class="btn btn-primary" data-report-copy>Copy the message</button>
            <a class="btn btn-secondary" href="{LINKS["discord"]}" target="_blank" rel="noopener">Open Discord</a>
            <a class="btn btn-secondary" data-report-mail href="mailto:{EMAIL}">Write an email</a>
            <a class="btn btn-secondary" data-report-page href="{LINKS["mcpedl"]}" target="_blank" rel="noopener">Open the MCPEDL page</a>
          </div>
          <p class="note">The email button opens your own mail app with the report filled in. For the others, copy the text first and paste it there. A screenshot or a short video helps a lot.</p>
        </div>
        <noscript><p class="callout">This form needs JavaScript. Without it, send me the project name, your Minecraft version, your device and what happened.</p></noscript>
      </div>
    </section>
{ad(1, "contact page")}
    <section class="section" aria-labelledby="where-title">
      <div class="container">
        <h2 id="where-title">Where to find me</h2>
        <div class="social-grid">
{social_cards()}
        </div>
      </div>
    </section>
  </main>
''' + footer("")
write("contact.html", contact)

terms = head("Terms, Disclaimer and Copyright | CarbodiumMc",
             "The rules for using this site and its downloads, what isn't guaranteed, when you may reuse a project, and how to report a copyright concern.",
             "terms.html", "", [crumbs_ld([("Home", ""), ("Terms and disclaimer", "terms.html")])]) + navbar("", "") + page_top("Terms and disclaimer", "Terms, disclaimer and copyright",
             'In plain language. Last updated: <time datetime="2026-12-22">December 22, 2026</time>') + f'''
    <section class="section prose" style="border-top:0;padding-top:16px">
      <div class="container narrow">
        <h2 id="use" style="margin-top:0">Using this website</h2>
        <p>You can read, link to and share any page. Short quotes with a link are fine too. Please don't copy whole articles or pages to another site, and don't present this site or its projects as your own.</p>
        <h2 id="downloads">Downloads</h2>
        <ul>
          <li>The files are on CurseForge and MCPEDL. Their own terms apply when you use those sites.</li>
          <li>Only use the links on the project pages. I can't say what's inside a copy from somewhere else.</li>
          <li><strong>Make a copy of your world before you add, update or remove an addon.</strong> Addons change worlds, and some changes can't be undone. <a href="tutorials/manage-storage.html">How to back up a world</a></li>
          <li>You use the files at your own risk. I'm careful, but I can't promise that they're free of errors, and I can't restore a lost world.</li>
        </ul>
        <h2 id="compatibility">Compatibility and availability</h2>
        <p>Each page lists the oldest Minecraft version a file was made for. Minecraft changes often, and an update can break an addon at any time. I may update, replace or retire projects, and I can't promise support for a certain device or version.</p>
        <h2 id="links">Links to other sites</h2>
        <p>This site links to services and tools run by others, such as CurseForge, MCPEDL, YouTube, Discord and Microsoft's documentation. I choose the links, but I don't control those sites.</p>
        <h2 id="feedback">Your feedback</h2>
        <p>If you send me an idea or a bug report, I may use it to improve a project or a page, without payment. I won't publish your name or your message with it unless you agree.</p>
        <h2 id="minecraft">Minecraft and trademarks</h2>
        <p>This is not an official Minecraft product and it isn't approved by or associated with Mojang or Microsoft. Minecraft and its logo, blocks, mobs and textures belong to them. Other product names and logos belong to their owners and are only used to name the service.</p>

        <h2 id="ownership">Who owns what</h2>
        <p>I own the texts and the design of this site, and my own code, maps and artwork. Some parts belong to others:</p>
        <ul>
          <li><strong>Minecraft.</strong> Screenshots and some artwork show Minecraft's own content. The ore textures in Ryzen Glowing Ores are based on the look of the originals.</li>
          <li><strong>Known characters.</strong> <a href="skins/creepypasta-dimensions.html">Creepypasta Dimensions</a> is a fan-made pack. The characters belong to their creators.</li>
          <li><strong>Fonts.</strong> Exo 2 and Russo One, used under the SIL Open Font License.</li>
          <li><strong>A video.</strong> The tutorial for 4D and 5D skins was made by another YouTube channel and is only linked.</li>
        </ul>
        <h2 id="licences">May I reuse a project?</h2>
        <ul>
          <li><strong>Yes, without asking:</strong> play with it, use it on your server or Realm, and show it in videos or streams. Please give credit to CarbodiumMc and link to the project page.</li>
          <li><strong>Ask me first:</strong> uploading the files to another site, putting them in a modpack, or publishing a changed version.</li>
          <li><strong>Please don't:</strong> present a project as your own work, or sell it.</li>
        </ul>
        <p>Some files released so far contain their own license note. Where a file states a license, that license applies to that file.</p>
        <h2 id="copyright">Report a copyright concern</h2>
        <p>If something here or in one of my projects uses your work without permission, write to {MAIL}. Please include:</p>
        <ul>
          <li>what your work is, and a link to the original</li>
          <li>where it's used: the page, or the project and file</li>
          <li>what you'd like to happen, such as credit or removal</li>
        </ul>
        <p>I'll look into it and add credit or remove the content if you're right. For files on CurseForge or MCPEDL, you can also use the report function there.</p>
        <h2 id="changes">Changes</h2>
        <p>If these terms change, the date at the top changes too. Questions? Use the <a href="contact.html">contact page</a>.</p>
      </div>
    </section>
{ad(1, "terms page")}
  </main>
''' + footer("")
write("terms.html", terms)

# ================================================================ FAQ
GENERAL_FAQ = [
  ("Are your addons free?", "Yes. Every addon, map and skin pack is free on CurseForge and MCPEDL."),
  ("Which Minecraft versions are supported?", "It differs per project. Each project page lists the Minecraft Bedrock version it needs, taken from its own description. The CurseForge and MCPEDL pages show the newest files."),
  ("Do addons turn off achievements?", "Yes. Only add-ons from the Minecraft Marketplace allow achievements. Free addons from other sites, including mine, turn them off in that world. That's Mojang's rule. Skin packs don't affect achievements. <a href='tutorials/activate-packs.html#permanent'>What switching on a pack changes</a>."),
  ("Can I use more than one addon at a time?", "Usually, yes. Problems only happen when two addons change the same thing, for example two minimaps or two vein miners. If something acts strangely, try turning one off. <a href='tutorials/fix-pack-conflicts.html'>Which of my addons clash, and how to fix it</a>."),
  ("Do they work on Realms and servers?", "It depends on the project, so check its page for multiplayer notes. To use an addon on a Realm, add the packs to the world before uploading it, or through the Realm's world settings. On servers, the server owner installs the packs. <a href='tutorials/multiplayer-addon-problems.html'>More about playing together</a>."),
  ("Can I play them on Xbox, PlayStation or Switch?", "Consoles can't import addon files directly. The usual way is to create the world with the addon on a phone or PC and share it through Realms."),
  ("How do I update an addon to a new version?", "Copy your world first, then import the new file. If Minecraft reports a duplicate, remove the old version under Settings → Storage and import again. <a href='tutorials/manage-storage.html#update'>See the full steps</a>."),
  ("Where do the download numbers and ratings come from?", "From each project's MCPEDL page, which syncs downloads with CurseForge. The site checks them automatically every few hours."),
  ("How can I report a bug or suggest a feature?", 'Join the <a href="' + LINKS["discord"] + '" target="_blank" rel="noopener">Discord</a> and post the project name, your device and your Minecraft version. Screenshots help a lot.'),
]
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in GENERAL_FAQ]}
faq_items = "\n".join(f"""        <details>
          <summary>{E(q)}</summary>
          <div><p>{a}</p></div>
        </details>""" for q, a in GENERAL_FAQ)
faqp = head("FAQ: Achievements, Realms and Addon Updates | CarbodiumMc",
            "Answers about CarbodiumMc's Minecraft Bedrock addons: supported versions, achievements, Realms and servers, consoles, updating addons and reporting bugs.",
            "faq.html", "", [faq_ld, crumbs_ld([("Home", ""), ("FAQ", "faq.html")])]) + navbar("", "guides") + f"""
  <main id="main">
    <nav class="breadcrumb container" aria-label="Breadcrumb">
      <ol>
        <li><a href="./">Home</a></li>
        <li aria-current="page">FAQ</li>
      </ol>
    </nav>
    <section class="page-hero">
      <div class="container">
        <span class="label">Help</span>
        <h1>Frequently asked questions</h1>
        <p>Short answers about using these addons, maps and skins. For install steps, see the <a href="install.html">install guide</a>.</p>
      </div>
    </section>
    <section class="section faq" style="border-top:0;padding-top:24px">
      <div class="container narrow">
{faq_items}
        <p class="note">Didn't find your answer? Ask on <a href="{LINKS["discord"]}" target="_blank" rel="noopener">Discord</a>.</p>
      </div>
    </section>
{ad(1, "faq page, bottom")}
  </main>
""" + footer("")
write("faq.html", faqp)


# ================================================================ INSTALL
howto = {"@context": "https://schema.org", "@type": "HowTo", "name": "How to install a .mcaddon file in Minecraft Bedrock",
         "description": "Install Minecraft Bedrock addons (.mcaddon / .mcpack), maps (.mcworld) and skin packs on Android, iOS and Windows.",
         "step": [{"@type": "HowToStep", "name": n, "text": t} for n, t in [
            ("Download the file", "Download the .mcaddon, .mcworld or .mcpack file from CurseForge or MCPEDL."),
            ("Open the file", "Open the file with Minecraft. It imports automatically."),
            ("Activate the packs", "For addons, create or edit a world and activate the behavior and resource packs."),
            ("Enable experiments if needed", "Turn on Beta APIs under Experiments only if the project page says so."),
            ("Play", "Load the world and play.")]]}
install = head("Install Bedrock Addons on Android, iOS and Windows",
               "The short version for every device: how to open .mcaddon, .mcpack and .mcworld files on Android, iPhone, iPad and Windows, and what to do if it fails.",
               "install.html", "", [howto, crumbs_ld([("Home", ""), ("Install guide", "install.html")])]) + navbar("", "guides") + f'''
  <main id="main">
    <nav class="breadcrumb container" aria-label="Breadcrumb">
      <ol>
        <li><a href="./">Home</a></li>
        <li aria-current="page">Install guide</li>
      </ol>
    </nav>
    <section class="page-hero">
      <div class="container reveal">
        <span class="label">Install guide</span>
        <h1>How to install Minecraft Bedrock addons</h1>
        <p>Installing an addon, map or skin pack takes about a minute. Choose your device.</p>
        <nav class="toc" aria-label="Choose your device">
          <a class="btn btn-secondary" href="#android">{I["android"]} Android</a>
          <a class="btn btn-secondary" href="#ios">{I["apple"]} iOS</a>
          <a class="btn btn-secondary" href="#windows">{I["windows"]} Windows</a>
        </nav>
      </div>
    </section>

    <section class="section prose" style="border-top:0;padding-top:24px">
      <div class="container narrow reveal">
        <div class="callout"><strong>File types.</strong> <code>.mcaddon</code> contains a behavior pack and a resource pack. <code>.mcpack</code> is a single pack or a skin pack. <code>.mcworld</code> is a map. All of them install the same way: open the file with Minecraft.</div>
      </div>
    </section>

    <section class="section prose" id="android" aria-labelledby="android-title">
      <div class="container narrow reveal">
        <div class="platform-head">{I["android"]}<h2 id="android-title">Android</h2></div>
        <ol class="steps">
          <li><strong>Download the file</strong> from the project's CurseForge or MCPEDL page. It's saved to <em>Downloads</em>.</li>
          <li><strong>Open your Files app</strong> (for example <em>Files by Google</em>) and go to <em>Downloads</em>.</li>
          <li><strong>Tap the file</strong> and choose <strong>Minecraft</strong> if asked. Minecraft shows "Import started" and then "Successfully imported".</li>
          <li><strong>Addons:</strong> create or edit a world, then activate the addon under <em>Behavior Packs</em> and <em>Resource Packs</em>.</li>
          <li><strong>Experiments:</strong> only if the project page says so, turn on <em>Beta APIs</em> under <em>Experiments</em>.</li>
        </ol>
        <div class="callout"><strong>Minecraft isn't listed under "Open with"?</strong> Try a different file manager, or open the file from your browser's downloads list. Make sure the file ends in <code>.mcaddon</code>, <code>.mcpack</code> or <code>.mcworld</code>, not <code>.zip</code>.</div>
      </div>
    </section>
{ad(1, "install page, after Android")}
    <section class="section prose" id="ios" aria-labelledby="ios-title">
      <div class="container narrow reveal">
        <div class="platform-head">{I["apple"]}<h2 id="ios-title">iOS (iPhone &amp; iPad)</h2></div>
        <ol class="steps">
          <li><strong>Download the file in Safari.</strong> It goes to the <em>Files</em> app under <em>Downloads</em>.</li>
          <li><strong>Open Files</strong> and find the downloaded file.</li>
          <li><strong>Long-press the file</strong>, tap <em>Share</em> and choose <strong>Minecraft</strong> (tap <em>More</em> if it isn't shown).</li>
          <li><strong>Wait for "Successfully imported"</strong>, then activate the addon in your world settings.</li>
        </ol>
        <div class="callout"><strong>Safari opened the file as text?</strong> Long-press the download button and choose <em>Download Linked File</em>.</div>
      </div>
    </section>

    <section class="section prose" id="windows" aria-labelledby="windows-title">
      <div class="container narrow reveal">
        <div class="platform-head">{I["windows"]}<h2 id="windows-title">Windows 10 / 11</h2></div>
        <ol class="steps">
          <li><strong>Download the file</strong> to your PC.</li>
          <li><strong>Double-click it.</strong> Minecraft for Windows opens and imports it automatically.</li>
          <li><strong>Activate the addon</strong> in your world's <em>Behavior Packs</em> and <em>Resource Packs</em>.</li>
        </ol>
        <div class="callout"><strong>Double-click does nothing?</strong> Right-click → <em>Open with</em> → <em>Minecraft</em>. To install manually, rename <code>.mcaddon</code> to <code>.zip</code>, extract it and copy the folders into <code>behavior_packs</code> and <code>resource_packs</code> in <code>%APPDATA%\\Minecraft Bedrock\\Users\\Shared\\games\\com.mojang</code>.</div>
      </div>
    </section>

    <section class="section prose" id="maps-skins" aria-labelledby="ms-title">
      <div class="container narrow reveal">
        <h2 id="ms-title">Maps and skin packs</h2>
        <p><strong>Maps (.mcworld):</strong> open the file with Minecraft and the world appears in your worlds list.</p>
        <p><strong>Skin packs (.mcpack):</strong> open the file with Minecraft, then go to the <em>Dressing Room</em> → <em>Classic Skins</em> and select the pack.</p>
      </div>
    </section>
{ad(2, "install page, before troubleshooting")}
    <section class="section faq" aria-labelledby="trouble-title">
      <div class="container narrow reveal">
        <div class="section-head"><h2 id="trouble-title">Troubleshooting</h2></div>
        <p>Short answers are below. For step-by-step help, see <a href="tutorials/fix-import-failed.html">failed imports</a>, <a href="tutorials/fix-missing-textures.html">missing textures</a> and <a href="tutorials/multiplayer-addon-problems.html">multiplayer problems</a>.</p>
        <details><summary>"Import failed" or "Duplicate pack"</summary><div><p>Delete the older version in <em>Settings → Storage</em>, then import the new file again.</p></div></details>
        <details><summary>Items have no icons or textures</summary><div><p>The resource pack isn't active. Turn on both the behavior pack and the resource pack for the world.</p></div></details>
        <details><summary>The addon is installed but nothing happens</summary><div><p>Check the behavior pack is active on the world. If the project page mentions it, turn on <em>Beta APIs</em> under <em>Experiments</em>.</p></div></details>
        <details><summary>Does it work on Realms or servers?</summary><div><p>Addons can be added to Realms worlds through world settings. On servers, the server owner installs the packs. Check each project's page for multiplayer notes.</p></div></details>
        <details><summary>Can I use addons on Xbox, PlayStation or Switch?</summary><div><p>Consoles can't import files directly. A common approach is to create the world with the addon on a phone or PC and share it through Realms.</p></div></details>
        <details><summary>Still stuck?</summary><div><p>Ask on <a href="{LINKS["discord"]}" target="_blank" rel="noopener">Discord</a> with your device and Minecraft version.</p></div></details>
      </div>
    </section>
{ad(3, "install page, bottom")}
  </main>
''' + footer("")
write("install.html", install)

# ================================================================ PRIVACY
# Checked against the real site: which hosts pages contact, cookies and browser storage. Update this text when that changes.
EXT = lambda u, n: f'<a href="{u}" target="_blank" rel="noopener">{n}</a>'
privacy = head("Privacy Policy | CarbodiumMc",
               "What happens to your data on the CarbodiumMc website: which services load, what Google AdSense does, what isn't collected, and your choices.",
               "privacy.html", "", [crumbs_ld([("Home", ""), ("Privacy policy", "privacy.html")])]) + navbar("", "") + page_top("Privacy policy", "Privacy policy",
               'Last updated: <time datetime="2026-12-22">December 22, 2026</time>') + f'''
    <section class="section prose" style="border-top:0;padding-top:16px">
      <div class="container narrow">
        <h2 id="short" style="margin-top:0">The short version</h2>
        <ul>
          <li>This website has no accounts, no comments and no analytics. It sets no cookies of its own and stores nothing in your browser.</li>
          <li>It loads files from a few other services, and those can see your IP address. The most important one is Google AdSense, which may use cookies.</li>
          <li>The site is run by CarbodiumMc. For privacy questions, write to {MAIL}.</li>
        </ul>
        <h2 id="services">Services that load with a page</h2>
        <p>To load a file from another server, your browser sends it your IP address, your browser type and usually the address of this site.</p>
{table("Services", ["Service", "When", "Why"], [
  [EXT("https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement", "GitHub Pages"), "Every page", "Hosts this website. GitHub may keep technical logs for security."],
  [EXT("https://policies.google.com/technologies/partner-sites", "Google AdSense"), "Every page except the error page", "Shows ads. It may set cookies or use similar technology."],
  [EXT("https://policies.google.com/privacy", "YouTube pictures"), "Project pages with a video, when you scroll to it", "Shows the preview picture of the video"],
  [EXT("https://policies.google.com/privacy", "YouTube player"), "Only after you press play", "Plays the video, from youtube-nocookie.com"]], show_caption=False)}
        <p>Download numbers and ratings are loaded from this website itself, so MCPEDL doesn't learn about your visit.</p>
        <h2 id="ads">Google AdSense and cookies</h2>
        <ul>
          <li>Third-party vendors, including Google, use cookies to serve ads based on your earlier visits to this website or other websites.</li>
          <li>Google's advertising cookies let Google and its partners show you ads based on your visits to this and other sites.</li>
          <li>You can turn off personalized ads in {EXT("https://adssettings.google.com/", "Google's ad settings")}. For other vendors, use {EXT("https://www.aboutads.info/choices/", "aboutads.info")} or, in Europe, {EXT("https://www.youronlinechoices.eu/", "youronlinechoices.eu")}.</li>
          <li>In the European Economic Area, the UK and Switzerland, Google requires your consent before ads can be personalized.</li>
        </ul>
        <p>You can block or delete cookies in your browser at any time. Everything on this site except ads and videos works without them.</p>
        <h2 id="tools">Search, filters and the message form</h2>
        <p>They run entirely in your browser. What you type isn't sent to me or anyone else, and it's gone when you close the page. The message form only prepares a text. You decide whether and where to post it.</p>
        <h2 id="contacting">If you contact me</h2>
        <p>If you write an email, I see your address and your message. Google's Gmail stores them for me. Messages on Discord, MCPEDL, CurseForge or YouTube go through those services, so their privacy policies apply, and I see your name there and what you write. I use it to answer you and to fix problems, and I don't copy it into a separate list. If you want an email or message deleted, just ask. Comments are public, so don't include private details.</p>
        <h2 id="links">Links and downloads</h2>
        <p>Downloads open CurseForge or MCPEDL. The share buttons open WhatsApp or X only when you press them. Once you're on another site, its rules apply.</p>
        <h2 id="rights">Your rights</h2>
        <p>Depending on where you live, you can ask to see, correct or delete personal data, object to its use, or complain to a data protection authority. I hold very little: at most, messages that you sent me. For data held by Google or GitHub, please contact them. I don't sell personal data. Google's use of data for ads may count as “selling” or “sharing” under some US state laws, and you can opt out with the links above.</p>
        <h2 id="children">Children</h2>
        <p>Many Minecraft players are young. This site doesn't ask anyone for personal information. If you're under 13, or under the minimum age in your country, please ask a parent before you use Discord or other services linked here. If a child has sent me personal information, tell me and I'll delete it.</p>
        <h2 id="changes">Changes</h2>
        <p>If the site starts using something new, I'll update this page and the date at the top. Questions? Use the <a href="contact.html">contact page</a>.</p>
      </div>
    </section>
{ad(1, "privacy page")}
  </main>
''' + footer("")
write("privacy.html", privacy)

# ================================================================ 404
nf = head("Page Not Found | CarbodiumMc", "This page doesn't exist. Browse free Minecraft Bedrock addons, maps and skins by CarbodiumMc.",
          "404.html", ABS, [], noindex=True, abs_root=True) + navbar(ABS, "", abs_root=True) + f'''
  <main id="main">
    <section class="notfound">
      <div class="container narrow">
        <div class="code" aria-hidden="true">404</div>
        <h1>Page not found</h1>
        <p class="lead muted">The page you're looking for doesn't exist or has moved.</p>
        <div class="btn-row" style="margin-top:20px">
          <a class="btn btn-primary" href="{ABS}">Back to home</a>
          <a class="btn btn-secondary" href="{ABS}addons/">Browse addons</a>
        </div>
      </div>
    </section>
  </main>
''' + footer(ABS, abs_root=True)
write("404.html", nf)

# ================================================================ sitemap / robots / ads.txt
pages = [("", "1.0", "weekly")] + [(TYPES[t][0] + "/", "0.9", "weekly") for t in CATALOG] + [("tutorials/", "0.8", "weekly")] + [(f'tutorials/{t["slug"]}.html', "0.7", "monthly") for t in TUTORIALS] + [("development/", "0.8", "weekly")] + [(f'development/{t["slug"]}.html', "0.7", "monthly") for t in dev.ARTICLES] + [(page_of(p), "0.9", "monthly") for p in PROJECTS] + \
        [("install.html", "0.7", "monthly"), ("faq.html", "0.6", "monthly"), ("about.html", "0.6", "monthly"), ("contact.html", "0.5", "yearly"), ("privacy.html", "0.3", "yearly"), ("terms.html", "0.3", "yearly")]
import datetime, hashlib
def page_text(html_text):
    """What visitors read on a page, without numbers that change by themselves."""
    t = re.sub(r"(?s)^.*?<main", "<main", html_text); t = re.sub(r"(?s)</main>.*$", "", t)
    t = re.sub(r'(?s)<(\w+)[^>]*data-(?:stat|total-downloads|chart-gain|checked)[^>]*>.*?</\1>', "", t)
    t = re.sub(r'(?s)<ol class="rows".*?</ol>', "", t)
    t = re.sub(r'(?s)<div class="card-facts">.*?</div>|<div class="card-foot">.*?</div>', "", t)
    imgs = " ".join(re.findall(r'<img[^>]*src="([^"]*)"', t))
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)) + imgs

# lastmod.json remembers when the text of each page last changed. The sitemap date moves only then.
LM = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lastmod.json")
old = json.load(open(LM)) if os.path.exists(LM) else {}
new, today = {}, datetime.date.today().isoformat()
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
pics = {page_of(p): [f'images/projects/{p["slug"]}-cover.webp'] + [f"images/gallery/{k}.webp" for k, _, _ in DOCS[p["slug"]].get("images", [])] for p in PROJECTS}
for pth, _, _ in pages:
    f = pth + "index.html" if pth.endswith("/") or not pth else pth
    h = hashlib.sha256(page_text(open(os.path.join(OUT, f), encoding="utf-8").read()).encode()).hexdigest()[:16]
    new[pth or "/"] = old[pth or "/"] if old.get(pth or "/", {}).get("hash") == h else {"hash": h, "date": today}
    sm += f'  <url>\n    <loc>{BASE}{pth}</loc>\n    <lastmod>{new[pth or "/"]["date"]}</lastmod>\n' + "".join(f"    <image:image><image:loc>{BASE}{i}</image:loc></image:image>\n" for i in pics.get(pth, [])) + "  </url>\n"
json.dump(new, open(LM, "w"), indent=1)
write("sitemap.xml", sm + "</urlset>\n")
write("site.webmanifest", json.dumps({
    "name": "CarbodiumMc – Minecraft Bedrock Addons", "short_name": "CarbodiumMc", "start_url": "./index.html", "scope": "./",
    "display": "standalone", "background_color": "#040b16", "theme_color": "#040b16",
    "icons": [{"src": "images/icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "images/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1) + "\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
write("ads.txt", "google.com, pub-5325010627215936, DIRECT, f08c47fec0942fa0\n")

# ================================================================ script.js
js = []
for p in PROJECTS:
    js.append(f'''  {{
    type: {json.dumps(p["type"])},{" " * (8 - len(p["type"]))}// "addon", "map" or "skin"
    slug: {json.dumps(p["slug"])},
    name: {json.dumps(p["name"])},
    version: {json.dumps(p["version"])},
    mc: {json.dumps(mc_label(p), ensure_ascii=False)},
    badge: {json.dumps(p["badge"])},
    category: {json.dumps(p["category"])},
    group: {json.dumps(p["group"])},
    min: {json.dumps(DOCS[p["slug"]].get("min", ""))},
    image: "images/projects/{p["slug"]}-card.webp",
    description: {json.dumps(p["short"], ensure_ascii=False)}
  }}''')
with open(os.path.join(os.path.dirname(__file__), "script_template.js"), encoding="utf-8") as f:
    tpl = f.read()
tuts = ",\n".join("    " + json.dumps({"name": t["h1"], "url": f'tutorials/{t["slug"]}.html', "meta": "Tutorial", "description": t["card"], "keys": t["keys"]}, ensure_ascii=False) for t in TUTORIALS)
tuts += ",\n" + ",\n".join("    " + json.dumps({"name": t["h1"], "url": f'development/{t["slug"]}.html', "meta": "Development", "description": t["card"], "keys": t["keys"]}, ensure_ascii=False) for t in dev.ARTICLES)
write("script.js", tpl.replace("/*PROJECTS*/", ",\n".join(js)).replace("/*TUTORIALS*/", tuts))
print("done", len(PROJECTS))
