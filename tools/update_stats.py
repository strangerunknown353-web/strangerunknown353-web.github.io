#!/usr/bin/env python3
"""
Updates data/stats.json with each project's download count, star rating and
last-update date, read from its MCPEDL page (MCPEDL's download count is synced
from CurseForge).

Which projects are tracked: every page in addons/, maps/ and skins/ that has a
"Download on MCPEDL" link. New pages are picked up automatically.

Run by .github/workflows/update-stats.yml every 6 hours. Uses only the Python
standard library. If a page can't be read, its previous numbers are kept.
"""
import json, os, re, sys, time, urllib.request
from datetime import date, datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "stats.json")
HISTORY_DAYS = 40
UA = "Mozilla/5.0 (compatible; CarbodiumMc-site-stats/1.0)"


def tracked_pages():
    for folder in ("addons", "maps", "skins"):
        d = os.path.join(ROOT, folder)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if not name.endswith(".html"):
                continue
            html = open(os.path.join(d, name), encoding="utf-8").read()
            m = re.search(r'href="(https://mcpedl\.com/[\w-]+/)"', html)
            if m:
                yield name[:-5], m.group(1)


def read_mcpedl(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read().decode("utf-8", "replace")
    nuxt = html[html.find("__NUXT__"):]
    rating = re.search(r'submission-header__rating">.*?</svg>\s*([\d.]+)\s*</div>', html, re.S)
    updated = re.search(r'update_date:"(\d{4}-\d\d-\d\d)', nuxt)
    downloads = None
    dl = re.search(r"download_count:(\d+)", nuxt)          # exact number, when MCPEDL includes it
    if dl:
        downloads = int(dl.group(1))
    else:                                                   # otherwise the visible "5.1k downloads" label
        badge = re.search(r'submission-header__downloads">.*?</svg>\s*([\d.]+)\s*([kKmM]?)\s*downloads', html, re.S)
        if badge:
            mult = {"": 1, "k": 1000, "m": 1000000}[badge.group(2).lower()]
            downloads = int(round(float(badge.group(1)) * mult))
    if downloads is None:
        raise ValueError("download count not found")
    return {
        "downloads": downloads,
        "rating": float(rating.group(1)) if rating else None,
        "updated": updated.group(1) if updated else None,
    }


def read_with_retry(url, tries=3):
    for n in range(tries):
        try:
            return read_mcpedl(url)
        except Exception:
            if n == tries - 1:
                raise
            time.sleep(5 * (n + 1))


def main():
    try:
        old_data = json.load(open(OUT, encoding="utf-8"))
    except (OSError, ValueError):
        old_data = {}
    old = old_data.get("projects", {})
    projects, failed = {}, []
    for slug, url in tracked_pages():
        try:
            projects[slug] = dict(read_with_retry(url), source=url)
            print(f"ok   {slug}: {projects[slug]['downloads']} downloads, rating {projects[slug]['rating']}")
        except Exception as e:  # keep the last known numbers
            failed.append(slug)
            if slug in old:
                projects[slug] = old[slug]
            print(f"FAIL {slug}: {e}", file=sys.stderr)
        time.sleep(1.5)  # be polite to MCPEDL
    if not projects or len(failed) == len(projects):
        print("Nothing could be read; keeping the existing file.", file=sys.stderr)
        return 1
    # Daily download history (kept for HISTORY_DAYS) -> "gained this week" numbers
    today = datetime.now(timezone.utc).date()
    history = old_data.get("history", {})
    for slug, p in projects.items():
        h = history.setdefault(slug, {})
        h[today.isoformat()] = p["downloads"]
        for day in list(h):
            if (today - date.fromisoformat(day)).days > HISTORY_DAYS:
                del h[day]
        # baseline: the newest snapshot that is at least 7 days old, else the oldest one
        days = sorted(h)
        older = [d for d in days if (today - date.fromisoformat(d)).days >= 7]
        base = older[-1] if older else days[0]
        if base != today.isoformat():
            p["gain"] = max(0, p["downloads"] - h[base])
            p["gain_since"] = base
    history = {k: v for k, v in history.items() if k in projects}

    data = {
        "checked": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "total_downloads": sum(p["downloads"] for p in projects.values()),
        "projects": projects,
        "history": history,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, sort_keys=True)
        f.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
