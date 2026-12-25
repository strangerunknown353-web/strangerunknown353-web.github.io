/* =========================================================================
   CarbodiumMc — shared script
   ========================================================================= */

/* =========================================================================
   PROJECTS
   -------------------------------------------------------------------------
   Cards, search, filters and counts are built from this list. It is written
   by tools/site/build.py from projects.py and docs.py, so add or change
   projects there (see README.md). Order here = order on the website.
   ========================================================================= */
const PROJECTS = [
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "smart-builder",
    name: "Smart Builder",
    version: "3.1.0",
    mc: "Bedrock 1.21.90+",
    badge: "UPDATED",
    category: "Building",
    group: "Building",
    min: "1.21.90",
    image: "images/projects/smart-builder-card.webp",
    description: "Advanced construction and world editing: shapes, patterns, structures, blueprints and undo/redo."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "java-craft",
    name: "Java Craft",
    version: "1.0.1",
    mc: "Bedrock 1.21.0+",
    badge: "NEW",
    category: "Combat",
    group: "Combat",
    min: "1.21.0",
    image: "images/projects/java-craft-card.webp",
    description: "Java Edition gameplay for Bedrock: Java combat, shields, HUD, inventory, mob mechanics, advancements and more."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "smart-miner",
    name: "Smart Miner",
    version: "1.4.0",
    mc: "Bedrock 1.21.60+",
    badge: "",
    category: "Mining and gathering",
    group: "Mining and gathering",
    min: "1.21.60",
    image: "images/projects/smart-miner-card.webp",
    description: "A complete mining overhaul: multi-block tools, ore scanner, machines, drones, new ores and progression."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "smart-storage-remastered",
    name: "Smart Storage Remastered",
    version: "2.4.0",
    mc: "Bedrock 1.21.100+",
    badge: "UPDATED",
    category: "Storage",
    group: "Storage",
    min: "1.21.100",
    image: "images/projects/smart-storage-remastered-card.webp",
    description: "Tiered smart chests, drawers, searchable storage networks, wireless access, backpacks and automation."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "smart-rail-builder",
    name: "Smart Rail Builder",
    version: "2.0.0",
    mc: "Bedrock 1.26.30+",
    badge: "",
    category: "Building",
    group: "Building",
    min: "1.26.30",
    image: "images/projects/smart-rail-builder-card.webp",
    description: "Automatically build railways: straight tracks, bridges and tunnels, with inventory and safety checks."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-dynamic-lights",
    name: "Ryzen Dynamic Lights",
    version: "2.0.1",
    mc: "Bedrock 1.26.30+",
    badge: "",
    category: "Lighting and visuals",
    group: "Lighting and visuals",
    min: "1.26.30",
    image: "images/projects/ryzen-dynamic-lights-card.webp",
    description: "Hold a torch, lantern or other light source and the light follows you. Includes 5 miner helmets."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-glowing-ores",
    name: "Ryzen Glowing Ores",
    version: "4.1",
    mc: "Bedrock 1.21.100+",
    badge: "",
    category: "Lighting and visuals",
    group: "Lighting and visuals",
    min: "1.21.100",
    image: "images/projects/ryzen-glowing-ores-card.webp",
    description: "Every exposed ore emits real light, so you can spot veins across a cave. 19 ore types supported."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "better-minimap",
    name: "Better Minimap",
    version: "1.0.0",
    mc: "Bedrock 1.21.120+",
    badge: "NEW",
    category: "HUD and navigation",
    group: "HUD and navigation",
    min: "1.21.120",
    image: "images/projects/better-minimap-card.webp",
    description: "A round minimap that shows the real terrain, with waypoints, mobs, structures and a full map."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-map-plus",
    name: "Ryzen Map+",
    version: "2.0",
    mc: "Bedrock 1.26.20+",
    badge: "",
    category: "HUD and navigation",
    group: "HUD and navigation",
    min: "1.26.20",
    image: "images/projects/ryzen-map-plus-card.webp",
    description: "A round radar with colored waypoints, coordinates and a marker where you last died."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-backpacks",
    name: "Ryzen Backpacks",
    version: "2",
    mc: "Bedrock 1.26.30+",
    badge: "",
    category: "Storage",
    group: "Storage",
    min: "1.26.30",
    image: "images/projects/ryzen-backpacks-card.webp",
    description: "Simple portable storage with 12 craftable backpack tiers, from 9 to 54 slots."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-hud-plus",
    name: "Ryzen HUD+",
    version: "1.1.1",
    mc: "Bedrock 1.26.30+",
    badge: "",
    category: "HUD and navigation",
    group: "HUD and navigation",
    min: "1.26.30",
    image: "images/projects/ryzen-hud-plus-card.webp",
    description: "A customizable HUD: coordinates, compass, biome, weather, vitals, durability and active effects."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "custom-swords",
    name: "Custom Swords",
    version: "2.0.0",
    mc: "Bedrock 1.21.120+",
    badge: "",
    category: "Combat",
    group: "Combat",
    min: "1.21.120",
    image: "images/projects/custom-swords-card.webp",
    description: "20 swords with castable powers, each with its own recipe, rarity and effects."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "wayfinder-hud-plus",
    name: "Wayfinder HUD+",
    version: "1.6.0",
    mc: "Bedrock 1.26.30+",
    badge: "",
    category: "HUD and navigation",
    group: "HUD and navigation",
    min: "1.26.30",
    image: "images/projects/wayfinder-hud-plus-card.webp",
    description: "A private text HUD with coordinates, waypoints, home, death tracking and a player radar."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-vein-miner",
    name: "Ryzen Vein Miner",
    version: "1.0.0",
    mc: "Bedrock 1.26.30+",
    badge: "",
    category: "Mining and gathering",
    group: "Mining and gathering",
    min: "1.26.30",
    image: "images/projects/ryzen-vein-miner-card.webp",
    description: "Break one ore block and the whole connected vein comes with it, just like vanilla, only faster."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-miner-helmets",
    name: "Ryzen Miner Helmets",
    version: "1.0.0",
    mc: "Bedrock 1.26.0+",
    badge: "",
    category: "Lighting and visuals",
    group: "Lighting and visuals",
    min: "1.26.0",
    image: "images/projects/ryzen-miner-helmets-card.webp",
    description: "Six miner helmets, Leather to Netherite, that work like vanilla armor and light your way."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-tree-capitator",
    name: "Ryzen Tree Capitator",
    version: "1.0.0",
    mc: "Bedrock 1.21.80+",
    badge: "",
    category: "Mining and gathering",
    group: "Mining and gathering",
    min: "1.21.80",
    image: "images/projects/ryzen-tree-capitator-card.webp",
    description: "Break one log and the whole tree comes down. It checks for leaves and ground, so most log builds are left alone."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "health-bar",
    name: "Health Bar",
    version: "3",
    mc: "Bedrock 1.26.30+",
    badge: "",
    category: "Combat",
    group: "Combat",
    min: "1.26.30",
    image: "images/projects/health-bar-card.webp",
    description: "A color-coded health display above every mob and player within 64 blocks."
  },
  {
    type: "map",     // "addon", "map" or "skin"
    slug: "one-chunk-all-dimensions",
    name: "One Chunk: All Dimensions",
    version: "1.0.0",
    mc: "Bedrock 1.21.100+",
    badge: "NEW",
    category: "One Chunk map",
    group: "Survival challenge",
    min: "1.21.100",
    image: "images/projects/one-chunk-all-dimensions-card.webp",
    description: "One Chunk survival in all three dimensions: a single chunk each in the Overworld, the Nether and the End."
  },
  {
    type: "map",     // "addon", "map" or "skin"
    slug: "oneblock-beyond",
    name: "ONEBLOCK: BEYOND",
    version: "1.0.0",
    mc: "Bedrock 1.21.100+",
    badge: "",
    category: "OneBlock map",
    group: "Survival challenge",
    min: "1.21.100",
    image: "images/projects/oneblock-beyond-card.webp",
    description: "Start on a single block in the void, break it for resources and progress through 35 phases."
  },
  {
    type: "map",     // "addon", "map" or "skin"
    slug: "skyblock-survival",
    name: "Skyblock Survival",
    version: "Latest",
    mc: "Bedrock 1.21.0+",
    badge: "",
    category: "Survival map",
    group: "Survival challenge",
    min: "1.21.0",
    image: "images/projects/skyblock-survival-card.webp",
    description: "Start on a tiny floating island and expand into Forest, Desert, Snow, Jungle, Nether and End islands."
  },
  {
    type: "skin",    // "addon", "map" or "skin"
    slug: "creepypasta-dimensions",
    name: "Creepypasta Dimensions",
    version: "100 skins",
    mc: "Bedrock",
    badge: "NEW",
    category: "Skin pack",
    group: "Horror characters",
    min: "",
    image: "images/projects/creepypasta-dimensions-card.webp",
    description: "100 horror skins inspired by popular Creepypasta characters and internet horror legends."
  },
  {
    type: "skin",    // "addon", "map" or "skin"
    slug: "modern-fits-skinpack",
    name: "Modern Fits Skin Pack",
    version: "100 skins",
    mc: "Bedrock",
    badge: "",
    category: "Skin pack",
    group: "Fashion",
    min: "",
    image: "images/projects/modern-fits-skinpack-card.webp",
    description: "100 modern fashion skins: streetwear, aesthetic, formal, sports, gothic and matching couple skins."
  }
];

/* Folder for each type, and labels used on cards */
const TYPE_INFO = {
  addon: { folder: "addons", label: "addon", cta: "View addon" },
  map:   { folder: "maps",   label: "map",   cta: "View map" },
  skin:  { folder: "skins",  label: "skin",  cta: "View skins" }
};

/* =========================================================================
   GOOGLE ADSENSE — manual ad units
   -------------------------------------------------------------------------
   Every page has ad spaces (<div class="ad-slot">). This fills all of them.
   1. In AdSense: Ads → By ad unit → Display ads → create a "Responsive"
      ad unit, then copy its data-ad-slot number (10 digits).
   2. Paste it below as slot: "1234567890". That's it — every page updates.
   Leave slot empty ("") and the spaces stay hidden (Auto ads still work).
   Ads never appear on the 404 page or next to download buttons.
   ========================================================================= */
const ADS = {
  client: "ca-pub-5325010627215936",
  slot: ""            // ← PUT YOUR AD UNIT ID HERE, e.g. "1234567890"
};

/* Social links used by the "Coming soon" boxes */
const SITE_LINKS = {
  youtube: "https://www.youtube.com/@carbodiummc?sub_confirmation=1",
  discord: "https://discord.gg/WPtJEaTDR"
};

/* ========================================================================= */

(function () {
  "use strict";

  // Path back to the site root ("" on root pages, "../" inside /addons/, "/" on the 404 page)
  var ROOT = document.body.getAttribute("data-root") || "";

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function pageUrl(p) {
    var info = TYPE_INFO[p.type] || TYPE_INFO.addon;
    return ROOT + info.folder + "/" + p.slug + ".html";
  }

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var menu = document.getElementById("site-menu");
  if (toggle && menu) {
    var setOpen = function (open) {
      menu.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    };
    toggle.addEventListener("click", function () {
      setOpen(!menu.classList.contains("open"));
    });
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) setOpen(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.classList.contains("open")) { setOpen(false); toggle.focus(); }
    });
    // Close when keyboard focus or a tap leaves the open menu
    document.addEventListener("focusin", function (e) {
      if (menu.classList.contains("open") && !menu.contains(e.target) && !toggle.contains(e.target)) setOpen(false);
    });
    document.addEventListener("click", function (e) {
      if (menu.classList.contains("open") && !menu.contains(e.target) && !toggle.contains(e.target)) setOpen(false);
    });
  }

  /* ---------- Download stats + ratings (data/stats.json) ----------
     data/stats.json is refreshed from MCPEDL every few hours by
     .github/workflows/update-stats.yml. Pages show the last known numbers. */
  var STATS = {}, HISTORY = {};
  function fmtCount(n) {
    if (n == null) return "";
    if (n >= 1000000) return (n / 1000000).toFixed(1).replace(/\.0$/, "") + "M";
    if (n >= 1000) return (n / 1000).toFixed(1).replace(/\.0$/, "") + "k";
    return String(n);
  }
  function fmtDate(iso) {
    if (!iso) return "";
    var d = new Date(iso + "T12:00:00Z");
    return d.toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" });
  }
  function stars(r) {
    if (r == null) return "";
    var pct = Math.max(0, Math.min(100, r / 5 * 100));
    return '<span class="stars" role="img" aria-label="Rated ' + r + ' out of 5">' +
      '<span class="stars-bg">★★★★★</span><span class="stars-fg" style="width:' + pct + '%">★★★★★</span></span>';
  }

  /* ---------- Project cards ---------- */
  function card(p) {
    var info = TYPE_INFO[p.type] || TYPE_INFO.addon;
    var st = STATS[p.slug] || {};
    var img = ROOT + esc(p.image);
    var version = /^\d[\d.]*$/.test(p.version) ? "v" + p.version : p.version;
    var facts = [];
    if (/\d/.test(p.mc)) facts.push('<span class="mcv">Minecraft ' + esc(p.mc.replace("Bedrock ", "")) + "</span>");
    if (st.downloads != null) facts.push('<span class="dl">' + fmtCount(st.downloads) + " downloads</span>");
    if (st.rating != null) facts.push('<span class="rt">' + stars(st.rating) + " " + st.rating.toFixed(1) + "</span>");
    var tag = p.badge ? '<span class="tag">' + esc(p.badge.charAt(0) + p.badge.slice(1).toLowerCase()) + "</span>" : "";
    return (
      '<a class="card" href="' + pageUrl(p) + '"><div class="media">' + tag +
        '<picture><source media="(max-width: 639px)" srcset="' + ROOT + "images/thumbs/" + p.slug + '-256.webp">' +
        '<img src="' + img + '" width="640" height="360" loading="lazy" alt="' + esc(p.name) + ", Minecraft Bedrock " + info.label + '"></picture></div>' +
        '<div class="card-body"><h3 class="card-title">' + esc(p.name) + "</h3>" +
        "<p>" + esc(p.description) + "</p>" +
        '<div class="card-facts">' + facts.join("") + "</div>" +
        '<div class="card-foot"><span>' + esc(p.category) + ", " + esc(version) + "</span>" +
        (st.updated ? "<span>Updated " + fmtDate(st.updated) + "</span>" : "") + "</div></div></a>"
    );
  }

  function comingSoon(type) {
    var info = TYPE_INFO[type] || TYPE_INFO.addon;
    return '<div class="panel coming-soon"><h3>New ' + info.label + "s are on the way</h3>" +
      "<p>Subscribe or join the Discord to hear about them first.</p></div>";
  }

  var SORTS = {
    featured: function () { return 0; },
    downloads: function (a, b) { return ((STATS[b.slug] || {}).downloads || 0) - ((STATS[a.slug] || {}).downloads || 0); },
    updated: function (a, b) { return ((STATS[b.slug] || {}).updated || "").localeCompare((STATS[a.slug] || {}).updated || ""); },
    rating: function (a, b) { return ((STATS[b.slug] || {}).rating || 0) - ((STATS[a.slug] || {}).rating || 0); },
    name: function (a, b) { return a.name.localeCompare(b.name); },
    trending: function (a, b) { return ((STATS[b.slug] || {}).gain || 0) - ((STATS[a.slug] || {}).gain || 0); }
  };

  function renderGrid(grid) {
    var type = grid.getAttribute("data-type") || "addon";
    var exclude = grid.getAttribute("data-exclude");
    var limit = parseInt(grid.getAttribute("data-limit"), 10) || Infinity;
    var cat = grid.getAttribute("data-filter") || "";
    var group = grid.getAttribute("data-group");
    var slugs = (grid.getAttribute("data-slugs") || "").split(",").filter(Boolean);   // a fixed list, e.g. related projects
    var sort = grid.getAttribute("data-sort") || "featured";
    var list = slugs.length
      ? slugs.map(function (s) { return PROJECTS.filter(function (p) { return p.slug === s; })[0]; }).filter(Boolean)
      : PROJECTS.filter(function (p) {
          return (type === "any" || p.type === type) && p.slug !== exclude && (!cat || p.category === cat) && (!group || p.group === group);
        });
    list = list.map(function (p, n) { return [p, n]; })
               .sort(function (a, b) { return SORTS[sort](a[0], b[0]) || a[1] - b[1]; })
               .map(function (x) { return x[0]; });
    if (limit !== Infinity) list = list.slice(0, limit);
    // Same cards in the same order: only refresh the numbers, so that pictures don't reload
    var old = grid.querySelectorAll(".card");
    var same = old.length === list.length && list.every(function (p, n) { return old[n].getAttribute("href").split("/").pop() === p.slug + ".html"; });
    if (same && list.length) {
      var fresh = document.createElement("div");
      fresh.innerHTML = list.map(card).join("");
      fresh.querySelectorAll(".card").forEach(function (c, n) {
        [".card-facts", ".card-foot"].forEach(function (part) {
          var a = old[n].querySelector(part), b = c.querySelector(part);
          if (a.innerHTML !== b.innerHTML) a.innerHTML = b.innerHTML;
        });
      });
      return;
    }
    grid.innerHTML = list.length ? list.map(card).join("") : comingSoon(type);
  }
  function renderAll() {
    document.querySelectorAll("[data-project-grid]").forEach(function (grid) {
      // grids that only make sense with stats (e.g. Trending) wait for data/stats.json
      if (grid.hasAttribute("data-needs-stats") && !Object.keys(STATS).length) return;
      // Cards already in the page are only redrawn once fresh stats arrive
      if (!Object.keys(STATS).length && grid.querySelector(".card")) return;
      renderGrid(grid);
      applyFinder();
      var wrap = grid.closest("[data-reveal-with-stats]");
      if (wrap) wrap.hidden = false;
    });
  }

  // Filter chips + sort menu above the addon grid on the home page
  document.querySelectorAll("[data-toolbar]").forEach(function (bar) {
    var grid = document.getElementById(bar.getAttribute("data-toolbar"));
    var type = grid.getAttribute("data-type");
    var cats = [];
    PROJECTS.forEach(function (p) { if (p.type === type && cats.indexOf(p.category) < 0) cats.push(p.category); });
    var chips = bar.querySelector(".chips");
    chips.innerHTML = ['<button type="button" class="chip on" aria-pressed="true" data-cat="">All</button>'].concat(cats.sort().map(function (c) {
      return '<button type="button" class="chip" aria-pressed="false" data-cat="' + esc(c) + '">' + esc(c) + "</button>";
    })).join("");
    chips.addEventListener("click", function (e) {
      var b = e.target.closest(".chip");
      if (!b) return;
      chips.querySelectorAll(".chip").forEach(function (c) { c.classList.toggle("on", c === b); });
      chips.querySelectorAll(".chip").forEach(function (c) { c.setAttribute("aria-pressed", c === b ? "true" : "false"); });
      grid.setAttribute("data-filter", b.getAttribute("data-cat"));
      expand(grid);
      renderGrid(grid);
    });
    bar.querySelector("select").addEventListener("change", function (e) {
      grid.setAttribute("data-sort", e.target.value);
      expand(grid);
      renderGrid(grid);
    });
  });

  // Addons and tutorials pages: search box and filters (addons also filter by Minecraft version)
  var finder = document.querySelector("[data-finder]");
  function versionKey(v) { return v.split(".").map(function (n) { return ("0000" + n).slice(-4); }).join("."); }
  function applyFinder() {
    if (!finder) return;
    var words = norm(finder.elements.find.value).split(/\s+/).filter(Boolean);
    var mc = finder.elements.mc ? finder.elements.mc.value : "";
    var unit = finder.getAttribute("data-unit") || "addon";
    var on = finder.querySelector(".chip.on"), group = on ? on.getAttribute("data-group") : "";
    var shown = 0;
    document.querySelectorAll("[data-group-block]").forEach(function (block) {
      var n = 0;
      block.querySelectorAll("[data-find]").forEach(function (el) {
        var hay = el.getAttribute("data-find");
        var ok = (!group || el.getAttribute("data-cat") === group) && words.every(function (w) { return hay.indexOf(w) >= 0; });
        el.hidden = !ok;
        if (ok) n++;
      });
      block.querySelectorAll(".card").forEach(function (el) {
        var slug = el.getAttribute("href").split("/").pop().replace(".html", "");
        var p = PROJECTS.filter(function (x) { return x.slug === slug; })[0];
        var hay = norm([p.name, p.group, p.description].join(" "));
        var ok = (!group || p.group === group) && (!mc || !p.min || versionKey(p.min) <= versionKey(mc)) &&
          words.every(function (w) { return hay.indexOf(w) >= 0; });
        el.hidden = !ok;
        if (ok) n++;
      });
      block.hidden = !n;
      shown += n;
    });
    document.querySelector("[data-find-count]").textContent = shown + " " + unit + (shown === 1 ? "" : "s");
    document.querySelector("[data-find-empty]").hidden = shown > 0;
  }
  if (finder) {
    var pick = function (chip) {
      finder.querySelectorAll(".chip").forEach(function (c) {
        c.classList.toggle("on", c === chip);
        c.setAttribute("aria-pressed", c === chip ? "true" : "false");
      });
      applyFinder();
    };
    finder.addEventListener("submit", function (e) { e.preventDefault(); });
    finder.addEventListener("input", applyFinder);
    finder.addEventListener("change", applyFinder);
    finder.addEventListener("click", function (e) { var c = e.target.closest(".chip"); if (c) pick(c); });
    document.querySelector("[data-find-reset]").addEventListener("click", function () {
      finder.reset();
      pick(finder.querySelector(".chip"));
      finder.elements.find.focus();
    });
    applyFinder();                                        // the browser may restore typed text after going back
  }

  // "Show all" button under a shortened grid
  function expand(grid) {
    grid.classList.remove("collapsed");
    document.querySelectorAll('[data-show-all="' + grid.id + '"]').forEach(function (b) { b.hidden = true; });
  }
  document.querySelectorAll("[data-show-all]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var grid = document.getElementById(btn.getAttribute("data-show-all"));
      var next = grid.querySelectorAll(".card")[6];
      expand(grid);
      if (next) next.focus({ preventScroll: true });
    });
  });

  // Inventory grid: the title shows the name of the slot you point at or tab to
  document.querySelectorAll("[data-inv-title]").forEach(function (title) {
    var box = title.parentNode, rest = title.textContent;
    var show = function (e) { var a = e.target.closest("a[data-name]"); title.textContent = a ? a.getAttribute("data-name") : rest; };
    box.addEventListener("pointerover", show);
    box.addEventListener("focusin", show);
    box.addEventListener("pointerleave", function () { title.textContent = rest; });
    box.addEventListener("focusout", function () { title.textContent = rest; });
  });

  // One line in the Latest / Most downloaded lists (same markup as row() in build.py)
  var KIND = { addon: "Addon", map: "Map", skin: "Skin pack" };
  function row(p, side) {
    return '<li><a href="' + pageUrl(p) + '"><img src="' + ROOT + "images/thumbs/" + p.slug + '.webp" width="48" height="48" alt="" loading="lazy">' +
      "<span><b>" + esc(p.name) + "</b><small>" + KIND[p.type] + "</small></span><em>" + side + "</em></a></li>";
  }

  // Fill numbers that live outside the cards
  function fillStats(data) {
    document.querySelectorAll("[data-stat]").forEach(function (el) {
      var parts = el.getAttribute("data-stat").split(":"), st = STATS[parts[0]] || {};
      var key = parts[1];
      if (key === "downloads" && st.downloads != null) el.textContent = st.downloads.toLocaleString("en-US");
      if (key === "rating" && st.rating != null) el.innerHTML = stars(st.rating) + " <b>" + st.rating.toFixed(1) + "</b> / 5";
      if (key === "updated" && st.updated) el.textContent = fmtDate(st.updated);
    });
    if (data && data.total_downloads) {
      document.querySelectorAll("[data-total-downloads]").forEach(function (el) {
        el.textContent = data.total_downloads.toLocaleString("en-US");
      });
    }
    if (data && data.checked) {
      document.querySelectorAll("[data-checked]").forEach(function (el) {
        var d = new Date(data.checked.replace("Z", ":00Z"));
        el.textContent = d.toLocaleString("en-US", { month: "short", day: "numeric", hour: "numeric", minute: "2-digit" });
      });
    }
    // Latest and Most downloaded lists on the home page
    document.querySelectorAll("[data-latest-list]").forEach(function (ol) {
      ol.innerHTML = PROJECTS.filter(function (p) { return (STATS[p.slug] || {}).updated; }).sort(SORTS.updated).slice(0, 5)
        .map(function (p) { return row(p, fmtDate(STATS[p.slug].updated)); }).join("");
    });
    document.querySelectorAll("[data-trending-list]").forEach(function (ol) {
      var top = PROJECTS.filter(function (p) { return (STATS[p.slug] || {}).gain > 0; }).sort(SORTS.trending).slice(0, 5);
      if (top.length) ol.innerHTML = top.map(function (p) { return row(p, "+" + STATS[p.slug].gain.toLocaleString("en-US")); }).join("");
    });
    // Download history chart on project pages
    document.querySelectorAll("[data-chart]").forEach(function (box) {
      var h = HISTORY[box.getAttribute("data-chart")] || {};
      var days = Object.keys(h).sort();
      if (days.length < 3) return;                     // not enough history yet
      var sec = box.closest("[data-chart-section]");
      if (sec) sec.hidden = false;                     // show first, so the width can be measured
      var vals = days.map(function (d) { return h[d]; });
      var W = Math.max(280, Math.round(box.clientWidth - 20)), H = 200, P = { l: 52, r: 14, t: 14, b: 28 };
      var min = Math.min.apply(null, vals), max = Math.max.apply(null, vals);
      if (max === min) max = min + 1;
      var x = function (i) { return P.l + i * (W - P.l - P.r) / (days.length - 1); };
      var y = function (v) { return P.t + (1 - (v - min) / (max - min)) * (H - P.t - P.b); };
      var line = vals.map(function (v, i) { return (i ? "L" : "M") + x(i).toFixed(1) + " " + y(v).toFixed(1); }).join(" ");
      var area = line + " L" + x(days.length - 1).toFixed(1) + " " + (H - P.b) + " L" + P.l + " " + (H - P.b) + " Z";
      var dots = vals.map(function (v, i) {
        return '<circle cx="' + x(i).toFixed(1) + '" cy="' + y(v).toFixed(1) + '" r="3"><title>' + fmtDate(days[i]) + ": " + v.toLocaleString("en-US") + " downloads</title></circle>";
      }).join("");
      var short = function (d) { return fmtDate(d).replace(/, \d{4}$/, ""); };
      box.innerHTML = '<svg viewBox="0 0 ' + W + " " + H + '">' +
        '<defs><linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22e4ff" stop-opacity=".35"/><stop offset="1" stop-color="#22e4ff" stop-opacity="0"/></linearGradient></defs>' +
        '<line class="grid" x1="' + P.l + '" x2="' + (W - P.r) + '" y1="' + y(max) + '" y2="' + y(max) + '"/>' +
        '<line class="grid" x1="' + P.l + '" x2="' + (W - P.r) + '" y1="' + (H - P.b) + '" y2="' + (H - P.b) + '"/>' +
        '<text x="' + (P.l - 8) + '" y="' + (y(max) + 4) + '" text-anchor="end">' + fmtCount(max) + "</text>" +
        '<text x="' + (P.l - 8) + '" y="' + (H - P.b + 4) + '" text-anchor="end">' + fmtCount(min) + "</text>" +
        '<text x="' + P.l + '" y="' + (H - 8) + '">' + short(days[0]) + "</text>" +
        '<text x="' + (W - P.r) + '" y="' + (H - 8) + '" text-anchor="end">' + short(days[days.length - 1]) + "</text>" +
        '<path class="area" d="' + area + '"/><path class="line" d="' + line + '"/>' + dots + "</svg>";
      if (sec) {
        var g = sec.querySelector("[data-chart-gain]");
        if (g) g.textContent = "+" + (vals[vals.length - 1] - vals[0]).toLocaleString("en-US") + " since " + short(days[0]);
      }
    });
  }

  renderAll();
  if (window.fetch) {
    fetch(ROOT + "data/stats.json", { cache: "no-cache" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (data) {
        if (!data || !data.projects) return;
        STATS = data.projects;
        HISTORY = data.history || {};
        renderAll();
        fillStats(data);
      })
      .catch(function () {});
  }

  /* ---------- Project counts ---------- */
  document.querySelectorAll("[data-count]").forEach(function (el) {
    var t = el.getAttribute("data-count");
    var n = PROJECTS.filter(function (p) { return p.type === t; }).length;
    el.textContent = n + (n === 1 ? " project" : " projects");
  });
  document.querySelectorAll("[data-count-total]").forEach(function (el) { el.textContent = PROJECTS.length; });

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  /* ---------- AdSense ad spaces ---------- */
  if (ADS.slot && ADS.client) {
    document.querySelectorAll(".ad-slot").forEach(function (box) {
      box.classList.add("ad-on");
      box.innerHTML =
        '<span class="ad-label">Advertisement</span>' +
        '<ins class="adsbygoogle" style="display:block" data-ad-client="' + ADS.client + '" data-ad-slot="' + ADS.slot +
        '" data-ad-format="auto" data-full-width-responsive="true"></ins>';
      try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {}
      // Collapse the space again if Google has no ad to show
      var ins = box.querySelector("ins");
      if ("MutationObserver" in window) {
        new MutationObserver(function () {
          if (ins.getAttribute("data-ad-status") === "unfilled") box.classList.add("ad-unfilled");
        }).observe(ins, { attributes: true, attributeFilter: ["data-ad-status"] });
      }
    });
  }

  var REDUCED = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- YouTube: load the player only when the thumbnail is clicked ---------- */
  document.querySelectorAll(".yt-facade").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + btn.getAttribute("data-yt") + "?autoplay=1";
      f.title = btn.getAttribute("data-title");
      f.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
      f.referrerPolicy = "strict-origin-when-cross-origin";
      f.allowFullscreen = true;
      btn.replaceWith(f);
    });
  });

  /* ---------- Small pop-up message ---------- */
  var toastEl = null, toastTimer;
  function toast(msg) {
    if (!toastEl) { toastEl = document.createElement("div"); toastEl.className = "toast"; toastEl.setAttribute("role", "status"); document.body.appendChild(toastEl); }
    toastEl.textContent = msg;
    toastEl.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove("show"); }, 2200);
  }

  /* ---------- Bug report helper on the contact page (prepares text, sends nothing) ---------- */
  var report = document.querySelector("[data-report]");
  if (report) {
    var out = document.querySelector("[data-report-out]"), outText = out.querySelector("textarea");
    var asked = new URLSearchParams(window.location.search), wanted = asked.get("project");
    if (wanted && PROJECTS.some(function (p) { return p.slug === wanted; })) report.elements.project.value = wanted;
    if (asked.get("page")) report.elements.page.value = asked.get("page").slice(0, 120);
    if (/^(bug|download|mistake|idea)$/.test(asked.get("kind") || "")) report.elements.kind.value = asked.get("kind");
    var QUESTION = { bug: "What happened, and what did you expect?", download: "What happens when you download or open it?",
                     mistake: "What is wrong, and what would be right?", idea: "What would you like to see, and what would it help you with?" };
    // Show only the fields that fit the topic. Hidden fields are never required.
    var showFields = function () {
      var kind = report.elements.kind.value;
      report.querySelectorAll("[data-for]").forEach(function (box) {
        box.hidden = box.getAttribute("data-for").split(" ").indexOf(kind) < 0;
      });
      report.querySelector("[data-what]").textContent = QUESTION[kind];
    };
    showFields();
    report.elements.kind.addEventListener("change", showFields);
    var checkField = function (el) {
      var bad = el.required && !el.closest("[hidden]") && !el.value.trim(), msg = document.getElementById("e-" + el.name);
      if (bad) el.setAttribute("aria-invalid", "true"); else el.removeAttribute("aria-invalid");
      if (msg) msg.hidden = !bad;
      return !bad;
    };
    report.addEventListener("input", function (e) {
      if (e.target.getAttribute("aria-invalid")) checkField(e.target);
      out.hidden = true;                                   // the text below would be out of date
    });
    report.addEventListener("submit", function (e) {
      e.preventDefault();
      var f = report.elements;
      var bad = [f.project, f.mc, f.what].filter(function (el) { return !checkField(el); });
      if (bad.length) { bad[0].focus(); return; }
      var kind = f.kind.value, opt = f.project.options[f.project.selectedIndex];
      var about = kind === "bug" || kind === "download" ? opt.text : kind === "mistake" ? "website" : "idea";
      var subject = { bug: "Bug report: ", download: "Download problem: ", mistake: "Mistake on the ", idea: "New " }[kind] + about;
      var line = function (label, el, none) { return el.closest("[hidden]") ? null : label + (el.value.trim() || none); };
      outText.value = [
        subject,
        kind === "bug" || kind === "download" ? "Newest version on the website: " + opt.getAttribute("data-version") : null,
        line("Page: ", f.page, "not given"),
        line("Minecraft version: ", f.mc),
        line("Device: ", f.device, "not given"),
        line("Other addons: ", f.other, "none"),
        "",
        QUESTION[kind],
        f.what.value.trim()
      ].filter(function (x) { return x !== null; }).join("\n");
      var mail = out.querySelector("[data-report-mail]");
      mail.href = mail.href.split("?")[0] + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(outText.value);
      var link = out.querySelector("[data-report-page]");
      link.hidden = !opt.getAttribute("data-page") || !(kind === "bug" || kind === "download");
      if (!link.hidden) link.href = opt.getAttribute("data-page");
      out.hidden = false;
      document.getElementById("out-title").focus();
    });
    out.querySelector("[data-report-copy]").addEventListener("click", function () {
      var manual = function () { outText.focus(); outText.select(); toast("Press copy on your keyboard or phone"); };
      if (!navigator.clipboard) { manual(); return; }
      navigator.clipboard.writeText(outText.value).then(function () { toast("Message copied"); }, manual);
    });
  }

  /* ---------- Copy buttons on code examples ---------- */
  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    if (!navigator.clipboard) { btn.hidden = true; return; }
    btn.addEventListener("click", function () {
      var code = btn.closest(".code").querySelector("code").textContent;
      navigator.clipboard.writeText(code).then(function () { toast("Code copied"); }, function () { toast("Copying isn't allowed here"); });
    });
  });

  /* ---------- Share button on project pages ---------- */
  document.querySelectorAll("[data-share]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var data = { title: document.title, url: location.href.split("#")[0] };
      if (navigator.share) { navigator.share(data).catch(function () {}); return; }
      if (navigator.clipboard) {
        navigator.clipboard.writeText(data.url).then(function () { toast("Link copied"); }, function () { toast(data.url); });
      } else { toast(data.url); }
    });
  });

  /* ---------- Back to top (ring fills as you scroll) ---------- */
  var topBtn = document.createElement("button");
  topBtn.type = "button";
  topBtn.className = "to-top";
  topBtn.setAttribute("aria-label", "Back to top");
  topBtn.innerHTML = '<svg viewBox="0 0 44 44" aria-hidden="true"><circle class="ring-bg" cx="22" cy="22" r="20"/><circle class="ring" cx="22" cy="22" r="20"/><path d="M22 29V15m-6 6 6-6 6 6"/></svg>';
  document.body.appendChild(topBtn);
  var ring = topBtn.querySelector(".ring"), RING = 2 * Math.PI * 20;
  ring.style.strokeDasharray = RING;
  topBtn.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: REDUCED ? "auto" : "smooth" }); });
  function onScroll2() {
    var h = document.documentElement, max = h.scrollHeight - h.clientHeight, y = h.scrollTop;
    topBtn.classList.toggle("show", y > 600);
    ring.style.strokeDashoffset = RING * (1 - (max > 0 ? y / max : 0));
  }
  window.addEventListener("scroll", function () { requestAnimationFrame(onScroll2); }, { passive: true });
  onScroll2();

  /* =======================================================================
     SITE SEARCH
     Searches everything in PROJECTS plus the pages below. Open it with the
     search button, the box on the home page, "/" or Ctrl+K.
     ======================================================================= */
  var PAGES = [
    { name: "All addons", url: "addons/", meta: "Page", description: "Every addon by type, with a filter for your Minecraft version." },
    { name: "All maps", url: "maps/", meta: "Page", description: "One Chunk, OneBlock and Skyblock survival maps compared." },
    { name: "All skin packs", url: "skins/", meta: "Page", description: "Horror and fashion skin packs." },
    { name: "Install Guide", url: "install.html", meta: "Guide", description: "How to install .mcaddon, .mcpack and .mcworld files on Android, iOS and Windows." },
    { name: "About CarbodiumMc", url: "about.html", meta: "Page", description: "About the creator, plus YouTube, CurseForge, MCPEDL and Discord links." },
    { name: "FAQ", url: "faq.html", meta: "Help", description: "Achievements, Realms, consoles, updating addons and more." },
    { name: "Contact and support", url: "contact.html", meta: "Page", description: "Prepare a bug report, ask a question or report a mistake." },
    { name: "Privacy policy", url: "privacy.html", meta: "Page", description: "Which services load, cookies, ads and your choices." },
    { name: "Terms and disclaimer", url: "terms.html", meta: "Page", description: "Reuse, credit, copyright and what isn't guaranteed." },
    { name: "All development articles", url: "development/", meta: "Page", description: "How Bedrock packs and scripts work, for addon makers." },
    { name: "All tutorials", url: "tutorials/", meta: "Page", description: "Help with installing, fixing and organizing addons, maps and skins." },
    {"name": "How to install Minecraft Bedrock addons on Android", "url": "tutorials/install-addons-android.html", "meta": "Tutorial", "description": "From the download to a working addon, with a quick test at the end.", "keys": "mcaddon mcpack phone tablet download files by google open with mcpe"},
    {"name": "How to install Minecraft Bedrock maps on Android", "url": "tutorials/install-maps-android.html", "meta": "Tutorial", "description": "Import a .mcworld file, and start a map over without losing progress.", "keys": "mcworld world skyblock oneblock one chunk import worlds list"},
    {"name": "How to install Minecraft Bedrock skin packs", "url": "tutorials/install-skin-packs.html", "meta": "Tutorial", "description": "Find an imported pack in the Dressing Room, and fix skins others can't see.", "keys": "skins dressing room classic skins steve alex trusted skins 4d 5d custom model"},
    {"name": "MCAddon, MCPack and MCWorld files: what's the difference?", "url": "tutorials/file-types.html", "meta": "Tutorial", "description": "What's inside each file, and where it ends up in the game.", "keys": "zip rename extension manifest behavior pack resource pack mctemplate"},
    {"name": "How to turn on behavior packs and resource packs", "url": "tutorials/activate-packs.html", "meta": "Tutorial", "description": "Switch packs on for a world, and know what that changes for good.", "keys": "activate enable experiments beta apis achievements global resources remove addon"},
    {"name": "How to fix a failed addon import in Minecraft Bedrock", "url": "tutorials/fix-import-failed.html", "meta": "Tutorial", "description": "What each error message means, and the quickest fix for it.", "keys": "failed to import duplicate pack detected not a valid zip archive unknown pack name error"},
    {"name": "How to fix missing textures in Bedrock addons", "url": "tutorials/fix-missing-textures.html", "meta": "Tutorial", "description": "No icons, purple blocks or odd item names: find the cause by what you see.", "keys": "purple black invisible no icon missing texture resource pack names tile item"},
    {"name": "How to fix resource pack and addon conflicts", "url": "tutorials/fix-pack-conflicts.html", "meta": "Tutorial", "description": "How pack order decides who wins, with real examples from my own addons.", "keys": "order priority stack overlap incompatible two addons hud same recipe"},
    {"name": "How to fix addon problems in Bedrock multiplayer", "url": "tutorials/multiplayer-addon-problems.html", "meta": "Tutorial", "description": "Who needs the addon, stuck downloads, Realms, servers and consoles.", "keys": "friends join realms server console xbox playstation switch download packs stuck host lan"},
    {"name": "How to manage Minecraft Bedrock storage and addon files", "url": "tutorials/manage-storage.html", "meta": "Tutorial", "description": "Clean up packs in the right order, and back up worlds before you do.", "keys": "delete packs space cache backup world export com.mojang folder uninstall android data update"},
    {"name": "ONEBLOCK: BEYOND: all 35 phases, guardians and upgrades", "url": "tutorials/oneblock-beyond-phases.html", "meta": "Tutorial", "description": "How long each phase takes, what it gives you, and which guardians to prepare for.", "keys": "oneblock one block phase list guardian boss upgrades prestige chapters loot map"},
    {"name": "Skyblock Survival walkthrough: all 7 islands", "url": "tutorials/skyblock-walkthrough.html", "meta": "Tutorial", "description": "Where to build next, what each island gives you, and how to reach the dragon.", "keys": "skyblock islands coordinates portal ender dragon music discs starter chest challenges map"},
    {"name": "How a Minecraft Bedrock behavior pack is built", "url": "development/behavior-packs.html", "meta": "Development", "description": "Folders, the manifest, a recipe and a loot table, explained with one small pack.", "keys": "manifest uuid recipes loot tables functions folder structure data module"},
    {"name": "Resource pack structure in Minecraft Bedrock", "url": "development/resource-packs.html", "meta": "Development", "description": "Follow the names from an item to its icon, and from a mob to its model.", "keys": "item_texture lang geometry render controller attachable client entity materials textures"},
    {"name": "How to create a custom item in Minecraft Bedrock", "url": "development/custom-item.html", "meta": "Development", "description": "A craftable charm with its own ability, in five complete files.", "keys": "custom component item json icon display name cooldown onUse registerCustomComponent"},
    {"name": "Understanding Minecraft Bedrock entities", "url": "development/entities.html", "meta": "Development", "description": "Components, groups and events, with one simple mob and one invisible one.", "keys": "mob components component groups events behavior priority summon inventory"},
    {"name": "How the Minecraft Bedrock Script API works", "url": "development/script-api.html", "meta": "Development", "description": "When your code runs, why some calls fail, and your first slash command.", "keys": "javascript events beforeEvents afterEvents system.run startup custom command privilege"},
    {"name": "Which Script API version needs which Minecraft version?", "url": "development/api-versions.html", "meta": "Development", "description": "Two lookup tables, and a quick way to test your code against a version.", "keys": "compatibility min_engine_version semver 2.0.0 isValid worldInitialize npm typescript test minecraft versions table"},
    {"name": "Script patterns for menus, saved data and clean-up", "url": "development/script-patterns.html", "meta": "Development", "description": "Four problems nearly every addon runs into, with code from real solutions.", "keys": "forms ui UserBusy dynamic property itemstack copy inventory setItem uninstall light blocks settings"},
    {"name": "How to keep Bedrock addons fast on low-end phones", "url": "development/performance.html", "meta": "Development", "description": "Spread the work, scan less and set limits, with numbers from real addons.", "keys": "lag runJob runInterval budget tick optimization low-end android generator scan"},
    {"name": "How to debug a Minecraft Bedrock addon", "url": "development/debugging.html", "meta": "Development", "description": "The content log, a validator, and the errors they do and don't find.", "keys": "content log error json invalid manifest validator mct common errors script not loading"}
  ];
  var TYPE_LABEL = { addon: "Addon", map: "Map", skin: "Skin pack" };

  var overlay = document.createElement("div");
  overlay.className = "search-overlay";
  overlay.hidden = true;
  overlay.innerHTML =
    '<div class="search-panel" role="dialog" aria-modal="true" aria-label="Search">' +
      '<div class="search-field">' +
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>' +
        '<input type="search" placeholder="Search addons, maps, skins…" aria-label="Search the site" autocomplete="off" spellcheck="false" aria-describedby="search-count">' +
        '<button type="button" class="search-close" aria-label="Close search">Esc</button>' +
      "</div>" +
      '<p class="vh" id="search-count" role="status"></p>' +
      '<div class="search-results" id="search-results"></div>' +
      '<div class="search-hint"><span><kbd>↑</kbd><kbd>↓</kbd> to move</span><span><kbd>Enter</kbd> to open</span><span><kbd>Esc</kbd> to close</span></div>' +
    "</div>";
  document.body.appendChild(overlay);
  var sInput = overlay.querySelector("input");
  var sResults = overlay.querySelector(".search-results");
  var active = 0, current = [];

  function norm(t) { return String(t).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }

  function search(q) {
    var words = norm(q).split(/\s+/).filter(Boolean);
    var pool = PROJECTS.map(function (p) {
      return { name: p.name, url: pageUrl(p), img: ROOT + p.image,
               meta: (TYPE_LABEL[p.type] || "Addon") + " · " + p.category, description: p.description,
               hay: norm([p.name, p.category, p.type, TYPE_LABEL[p.type], p.description, p.mc].join(" ")) };
    }).concat(PAGES.map(function (p) {
      return { name: p.name, url: ROOT + p.url, meta: p.meta, description: p.description,
               hay: norm([p.name, p.meta, p.description, p.keys || ""].join(" ")) };
    }));
    if (!words.length) return pool.slice(0, 8);
    return pool.map(function (it) {
      var name = norm(it.name), score = 0;
      for (var w = 0; w < words.length; w++) {
        var word = words[w];
        if (it.hay.indexOf(word) < 0) return null;          // every word must match
        if (name.indexOf(word) === 0) score += 6;
        else if (name.indexOf(" " + word) >= 0) score += 4;
        else if (name.indexOf(word) >= 0) score += 3;
        else score += 1;
      }
      it.score = score;
      return it;
    }).filter(Boolean).sort(function (a, b) { return b.score - a.score; });
  }

  function mark(text, q) {
    var out = esc(text);
    norm(q).split(/\s+/).filter(Boolean).forEach(function (w) {
      out = out.replace(new RegExp("(" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig"), "<mark>$1</mark>");
    });
    return out;
  }

  function render() {
    var q = sInput.value.trim();
    current = search(q);
    overlay.querySelector("#search-count").textContent = q ? current.length + (current.length === 1 ? " result" : " results") : "";
    active = 0;
    if (!current.length) {
      sResults.innerHTML = '<p class="search-empty">No results for “' + esc(q) + '”. Try “miner”, “textures” or “map”.</p>';
      return;
    }
    sResults.innerHTML = (q ? "" : '<p class="search-label">Popular</p>') + current.map(function (it, n) {
      return '<a class="search-item' + (n === 0 ? " active" : "") + '" href="' + it.url + '">' +
        (it.img ? '<img src="' + esc(it.img) + '" alt="" width="64" height="36" loading="lazy">'
                : '<span class="search-icon" aria-hidden="true">→</span>') +
        '<span class="search-text"><b>' + mark(it.name, q) + "</b><small>" + esc(it.meta) + " — " + mark(it.description, q) + "</small></span>" +
      "</a>";
    }).join("");
  }

  function setActive(n) {
    var els = sResults.querySelectorAll(".search-item");
    if (!els.length) return;
    active = (n + els.length) % els.length;
    els.forEach(function (el, k) { el.classList.toggle("active", k === active); });
    els[active].scrollIntoView({ block: "nearest" });
  }

  var lastFocus = null;
  function openSearch(text) {
    lastFocus = document.activeElement;
    overlay.hidden = false;
    document.documentElement.classList.add("search-open");
    sInput.value = text || "";
    render();
    sInput.focus();
    requestAnimationFrame(function () { overlay.classList.add("show"); });
  }
  function closeSearch() {
    overlay.classList.remove("show");
    document.documentElement.classList.remove("search-open");
    setTimeout(function () { overlay.hidden = true; }, 160);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  sInput.addEventListener("input", render);
  sInput.addEventListener("keydown", function (e) {
    if (e.key === "ArrowDown") { e.preventDefault(); setActive(active + 1); }
    else if (e.key === "ArrowUp") { e.preventDefault(); setActive(active - 1); }
    else if (e.key === "Enter") {
      var el = sResults.querySelectorAll(".search-item")[active];
      if (el) { e.preventDefault(); window.location.href = el.href; }
    }
  });
  overlay.addEventListener("click", function (e) { if (e.target === overlay) closeSearch(); });
  // Keep the Tab key inside the open search panel
  overlay.addEventListener("keydown", function (e) {
    if (e.key !== "Tab") return;
    var f = overlay.querySelectorAll("input, button, a[href]"), first = f[0], last = f[f.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  });
  overlay.querySelector(".search-close").addEventListener("click", closeSearch);
  document.addEventListener("keydown", function (e) {
    var typing = /input|textarea|select/i.test((e.target.tagName || "")) || e.target.isContentEditable;
    if (!overlay.hidden && e.key === "Escape") { closeSearch(); return; }
    if (overlay.hidden && ((e.key === "/" && !typing) || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k"))) {
      e.preventDefault();
      openSearch("");
    }
  });
  document.querySelectorAll("[data-search-open]").forEach(function (btn) {
    btn.addEventListener("click", function () { openSearch(""); });
  });
  // Home page search box: typing in it opens the search panel
  document.querySelectorAll("[data-search-form]").forEach(function (form) {
    var inp = form.querySelector("input");
    form.addEventListener("submit", function (e) { e.preventDefault(); openSearch(inp.value); });
    // Only a click or typing opens the panel. Tabbing onto the box must not.
    var hand = function () { var t = inp.value; inp.value = ""; openSearch(t); };
    inp.addEventListener("click", hand);
    inp.addEventListener("input", hand);
  });
  // Support links like index.html?q=miner (used by Google's sitelinks search box)
  var qParam = new URLSearchParams(window.location.search).get("q");
  if (qParam) openSearch(qParam);

})();
