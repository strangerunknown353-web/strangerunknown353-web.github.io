#!/usr/bin/env python3
"""
Reads a .mcaddon, .mcpack or .mcworld file and prints the facts a project page needs.

    python tools/inspect_pack.py MyAddon.mcaddon

It only reads the file and never runs anything in it. Copy what you need into tools/site/docs.py.
"""
import io, json, os, re, sys, zipfile

# First Minecraft version for each stable script version. Source: Microsoft's list and the labels of the npm packages.
SERVER = {"1.8": "1.20.60", "1.9": "1.20.70", "1.10": "1.20.80", "1.11": "1.21.0", "1.13": "1.21.20", "1.14": "1.21.30", "1.15": "1.21.40", "1.16": "1.21.50", "1.17": "1.21.60",
          "2.0": "1.21.90", "2.1": "1.21.100", "2.2": "1.21.110", "2.3": "1.21.120", "2.4": "1.21.130", "2.5": "1.26.0", "2.6": "1.26.10", "2.7": "1.26.20",
          "2.8": "1.26.30", "2.9": "1.26.40", "2.10": "1.26.50", "2.11": "1.26.60", "2.12": "1.26.70"}
UI = {"1.1": "1.20.10", "1.2": "1.21.20", "1.3": "1.21.30", "2.0": "1.21.90", "2.1": "1.26.30", "2.2": "1.26.50", "2.3": "1.26.60", "2.4": "1.26.70"}
key = lambda v: [int(x) for x in re.findall(r"\d+", v)]
ver = lambda v: ".".join(map(str, v)) if isinstance(v, list) else str(v)


def walk(z, prefix=""):
    for i in z.infolist():
        if i.is_dir() or i.file_size > 50_000_000: continue
        data = z.read(i)
        if i.filename.endswith((".mcpack", ".mcaddon")): yield from walk(zipfile.ZipFile(io.BytesIO(data)), prefix + i.filename + "/")
        else: yield prefix + i.filename, data


def load_json(b):
    t = b.decode("utf-8-sig", "replace")
    try: return json.loads(t)
    except ValueError: return json.loads(re.sub(r"(?m)^\s*//.*$", "", t))


def main(path):
    files = dict(walk(zipfile.ZipFile(path))); warn = []; need = []
    size = os.path.getsize(path)
    print(f"{os.path.basename(path)}  {size / 1048576:.1f} MB" if size > 1048576 else f"{os.path.basename(path)}  {round(size / 1024)} KB")
    seen = {}
    for name, data in files.items():
        if not name.endswith("manifest.json"): continue
        try: m = load_json(data)
        except ValueError as e: warn.append(f"{name} isn't valid JSON: {e}"); continue
        h = m.get("header", {}); kinds = [x.get("type") for x in m.get("modules", [])]; low = ver(h["min_engine_version"]) if h.get("min_engine_version") else None
        print(f"\n{name}\n  version {ver(h.get('version'))}, minimum {low or 'not stated'}, {', '.join(map(str, kinds))}")
        for x in [h] + m.get("modules", []):
            if x.get("uuid") in seen: warn.append(f"the same UUID in {seen[x['uuid']]} and {name}")
            seen[x.get("uuid")] = name
        if low: need.append((low, "manifest"))
        for d in m.get("dependencies", []):
            if "module_name" not in d: continue
            v = ver(d["version"]); print(f"  uses {d['module_name']} {v}")
            if "beta" in v: warn.append(f"{d['module_name']} {v} needs the Beta APIs experiment")
            t = {"@minecraft/server": SERVER, "@minecraft/server-ui": UI}.get(d["module_name"], {})
            mc = t.get(".".join(v.split(".")[:2]))
            if mc: need.append((mc, f"{d['module_name']} {v}"))
        meta = m.get("metadata", {})
        print(f"  license: {meta.get('license', 'not stated')}   authors: {', '.join(meta.get('authors', [])) or 'not stated'}")
        if meta.get("license") and "replace" in meta["license"].lower(): warn.append("the license is still a placeholder")
        if any(a in ("YourNameHere", "Your Name") for a in meta.get("authors", [])): warn.append("the author is still a placeholder")
        if meta.get("authors") and meta["authors"] != ["CarbodiumMc"]: warn.append("the author isn't CarbodiumMc. Check that no private name is published")
    if need:
        real = max(need, key=lambda x: key(x[0])); stated = [n for n in need if n[1] == "manifest"]
        print(f"\nminimum Minecraft version for the page: {real[0]} (because of the {real[1]})" if real[1] == "manifest" else f"\nminimum Minecraft version for the page: {real[0]} (because of {real[1]})")
        if stated and key(real[0]) > max(key(s[0]) for s in stated): warn.append(f"the manifest promises {max(stated, key=lambda s: key(s[0]))[0]}, but the scripts probably need {real[0]}")
    js = "\n".join(d.decode("utf-8", "replace") for n, d in files.items() if n.endswith(".js"))
    cmds = sorted(set(re.findall(r'name:\s*["\'`]([a-z0-9_]+:[a-z0-9_]+)["\'`]\s*,\s*description', js)))
    if cmds: print("commands:", ", ".join("/" + c for c in cmds))
    print("\nrecipes:"); n = 0
    for name, data in sorted(files.items()):
        if "/recipes/" not in "/" + name or not name.endswith(".json"): continue
        try: r = load_json(data)
        except ValueError as e: warn.append(f"{name} isn't valid JSON: {e}"); continue
        for t, v in r.items():
            if not t.startswith("minecraft:recipe_sha"): continue
            item = lambda x: (x.get("item") or x.get("tag") or "?") if isinstance(x, dict) else str(x)
            res = v.get("result"); res = res[0] if isinstance(res, list) else res
            parts = " / ".join(v["pattern"]) + "  " + ", ".join(f"{k}={item(x)}" for k, x in v.get("key", {}).items()) if "pattern" in v else " + ".join(item(x) for x in v.get("ingredients", []))
            print(f"  {item(res)}: {parts}"); n += 1
    if not n: print("  none")
    print("\nWarnings:" if warn else "\nNo warnings."); [print("  !", w) for w in dict.fromkeys(warn)]


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    main(sys.argv[1])
