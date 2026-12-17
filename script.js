/* =========================================================================
   CarbodiumMc — shared script
   ========================================================================= */

/* =========================================================================
   PROJECTS — THE ONE PLACE TO ADD / EDIT YOUR ADDONS, MAPS AND SKINS
   -------------------------------------------------------------------------
   Every card on the home page, the "More from CarbodiumMc" cards, the
   project counts and the footer links are built from this list. To add something new:

     1. Copy one { ... } block below and change the values.
        type:  "addon" -> shows in "Mods & Addons", page lives in /addons/
               "map"   -> shows in "Maps",          page lives in /maps/
               "skin"  -> shows in "Skins",         page lives in /skins/
        slug:  the page's file name without ".html"
               (e.g. slug "smart-miner" + type "addon" = addons/smart-miner.html)
        image: a 640px-wide picture in images/projects/ (webp, jpg or png)
     2. Make the page: copy an existing page in the same folder
        (e.g. addons/smart-miner.html), rename it to <slug>.html and edit
        the title, description, download links and text.
     3. Add the new page's URL to sitemap.xml.

   Order here = order on the website.
   ========================================================================= */
const PROJECTS = [
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "smart-builder",
    name: "Smart Builder",
    version: "3.0.0",
    mc: "Bedrock 26.30",
    badge: "UPDATED",
    category: "Building",
    image: "images/projects/smart-builder-card.webp",
    description: "Advanced construction and world editing: shapes, patterns, structures, blueprints and undo/redo."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "java-craft",
    name: "Java Craft",
    version: "1.0.0",
    mc: "Bedrock 1.21.0+",
    badge: "NEW",
    category: "Combat",
    image: "images/projects/java-craft-card.webp",
    description: "Java Edition gameplay for Bedrock: Java combat, shields, HUD, inventory, mob mechanics, advancements and more."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "smart-miner",
    name: "Smart Miner",
    version: "1.3.0",
    mc: "Bedrock 1.21.60+ (tested to 26.30)",
    badge: "NEW",
    category: "Mining",
    image: "images/projects/smart-miner-card.webp",
    description: "A complete mining overhaul: multi-block tools, ore scanner, machines, drones, new ores and progression."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "smart-storage-remastered",
    name: "Smart Storage Remastered",
    version: "Final",
    mc: "Bedrock 26.0 – 26.30",
    badge: "",
    category: "Storage",
    image: "images/projects/smart-storage-remastered-card.webp",
    description: "Tiered smart chests, drawers, searchable storage networks, wireless access, backpacks and automation."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "smart-rail-builder",
    name: "Smart Rail Builder",
    version: "2.0.0",
    mc: "Bedrock 1.21.132 – 26.30",
    badge: "",
    category: "Building",
    image: "images/projects/smart-rail-builder-card.webp",
    description: "Automatically build railways: straight tracks, bridges and tunnels, with inventory and safety checks."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-dynamic-lights",
    name: "Ryzen Dynamic Lights",
    version: "2",
    mc: "Bedrock 26.30",
    badge: "",
    category: "Lighting",
    image: "images/projects/ryzen-dynamic-lights-card.webp",
    description: "Hold a torch, lantern or other light source and the light follows you. Includes 5 miner helmets."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-glowing-ores",
    name: "Ryzen Glowing Ores",
    version: "4.1",
    mc: "Bedrock 1.21 – 26.30",
    badge: "",
    category: "Visual",
    image: "images/projects/ryzen-glowing-ores-card.webp",
    description: "Every exposed ore emits real light, so you can spot veins across a cave. 19 ore types supported."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-map-plus",
    name: "Ryzen Map+",
    version: "2.0",
    mc: "Bedrock 26.30",
    badge: "",
    category: "Navigation",
    image: "images/projects/ryzen-map-plus-card.webp",
    description: "A live compass, coordinates and colored waypoints HUD, with an automatic death marker."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-backpacks",
    name: "Ryzen Backpacks",
    version: "2",
    mc: "Bedrock 26.10 – 26.30",
    badge: "",
    category: "Storage",
    image: "images/projects/ryzen-backpacks-card.webp",
    description: "Simple portable storage with 12 craftable backpack tiers, from 9 to 54 slots."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-hud-plus",
    name: "Ryzen HUD+",
    version: "Latest",
    mc: "Bedrock 26.30",
    badge: "",
    category: "Interface",
    image: "images/projects/ryzen-hud-plus-card.webp",
    description: "A customizable HUD: coordinates, compass, biome, weather, vitals, durability and active effects."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "custom-swords",
    name: "Custom Swords",
    version: "2.0.0",
    mc: "Bedrock 26.30",
    badge: "",
    category: "Combat",
    image: "images/projects/custom-swords-card.webp",
    description: "16 unique swords, each with its own active ability, on-hit effect, recipe and visual effects."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "wayfinder-hud-plus",
    name: "Wayfinder HUD+",
    version: "1.0.0",
    mc: "Bedrock 26.10 – 26.30",
    badge: "",
    category: "Navigation",
    image: "images/projects/wayfinder-hud-plus-card.webp",
    description: "A lightweight circular minimap with real-time terrain, compass, coordinates and biome display."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-vein-miner",
    name: "Ryzen Vein Miner",
    version: "Latest",
    mc: "Bedrock 26.3 – 26.30",
    badge: "",
    category: "Mining",
    image: "images/projects/ryzen-vein-miner-card.webp",
    description: "Break one ore block and the whole connected vein comes with it, just like vanilla, only faster."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-miner-helmets",
    name: "Ryzen Miner Helmets",
    version: "Latest",
    mc: "Bedrock 26.0 – 26.30",
    badge: "",
    category: "Equipment",
    image: "images/projects/ryzen-miner-helmets-card.webp",
    description: "Six miner helmets, Leather to Netherite, that work like vanilla armor and light your way."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "ryzen-tree-capitator",
    name: "Ryzen Tree Capitator",
    version: "Latest",
    mc: "Bedrock 1.21.132 – 26.30",
    badge: "",
    category: "Utility",
    image: "images/projects/ryzen-tree-capitator-card.webp",
    description: "Break one log and the whole tree comes down. Player-built structures are left alone."
  },
  {
    type: "addon",   // "addon", "map" or "skin"
    slug: "health-bar",
    name: "Health Bar",
    version: "3",
    mc: "Bedrock 26.30",
    badge: "",
    category: "Interface",
    image: "images/projects/health-bar-card.webp",
    description: "A color-coded health display above every mob and player within 64 blocks."
  },
  {
    type: "map",     // "addon", "map" or "skin"
    slug: "one-chunk-all-dimensions",
    name: "One Chunk: All Dimensions",
    version: "1.0",
    mc: "Bedrock",
    badge: "NEW",
    category: "One Chunk map",
    image: "images/projects/one-chunk-all-dimensions-card.webp",
    description: "One Chunk survival in all three dimensions: a single chunk each in the Overworld, the Nether and the End."
  },
  {
    type: "map",     // "addon", "map" or "skin"
    slug: "oneblock-beyond",
    name: "ONEBLOCK: BEYOND",
    version: "1.0",
    mc: "Bedrock",
    badge: "",
    category: "OneBlock map",
    image: "images/projects/oneblock-beyond-card.webp",
    description: "Start on a single block in the void, break it for resources and progress through 30+ unique phases."
  },
  {
    type: "map",     // "addon", "map" or "skin"
    slug: "skyblock-survival",
    name: "Skyblock Survival",
    version: "Latest",
    mc: "Bedrock",
    badge: "",
    category: "Survival map",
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
    image: "images/projects/modern-fits-skinpack-card.webp",
    description: "100 modern fashion skins: streetwear, aesthetic, formal, sports, gothic and matching couple skins."
  }

  /* ---- EXAMPLE MAP (remove the slash-star and star-slash around it to use it) ----
  ,{
    type: "map",
    slug: "my-adventure-map",            // page file: maps/my-adventure-map.html
    name: "My Adventure Map",
    version: "1.0.0",
    badge: "NEW",
    category: "Adventure",
    mc: "Bedrock 26.30",
    image: "images/projects/my-adventure-map-card.webp",
    description: "A short one-line description of the map."
  }
  ---- */

  /* ---- EXAMPLE SKIN PACK ----
  ,{
    type: "skin",
    slug: "cyber-skin-pack",             // page file: skins/cyber-skin-pack.html
    name: "Cyber Skin Pack",
    version: "1.0.0",
    badge: "NEW",
    category: "Skin Pack",
    mc: "Bedrock 26.30",
    image: "images/projects/cyber-skin-pack-card.webp",
    description: "A short one-line description of the skins."
  }
  ---- */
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
      if (e.key === "Escape") setOpen(false);
    });
  }

  /* ---------- Download stats + ratings (data/stats.json) ----------
     data/stats.json is refreshed from MCPEDL every 6 hours by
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
  function gainLabel(st) {
    var days = (Date.now() - new Date(st.gain_since + "T12:00:00Z")) / 864e5;
    return days >= 6 ? "this week" : "since " + fmtDate(st.gain_since).replace(/, \d{4}$/, "");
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
    var version = /^\d/.test(p.version) ? "v" + p.version : p.version;
    var facts = [];
    if (st.downloads != null) facts.push('<span class="dl">' + fmtCount(st.downloads) + " downloads</span>");
    if (st.rating != null) facts.push('<span class="rt">' + stars(st.rating) + " " + st.rating.toFixed(1) + "</span>");
    if (st.gain > 0) facts.push('<span class="gain" title="Downloads gained since ' + fmtDate(st.gain_since) + '">+' + fmtCount(st.gain) + " " + gainLabel(st) + "</span>");
    return (
      '<a class="card" href="' + pageUrl(p) + '">' +
        '<div class="media">' +
          (p.badge ? '<span class="tag">' + esc(p.badge) + "</span>" : "") +
          '<img class="blur" src="' + img + '" alt="" aria-hidden="true" loading="lazy">' +
          '<img class="fg" src="' + img + '" width="640" height="360" loading="lazy" alt="' +
            esc(p.name) + " – Minecraft Bedrock " + info.label + '">' +
        "</div>" +
        '<div class="card-body">' +
          '<h3 class="card-title">' + esc(p.name) + "</h3>" +
          "<p>" + esc(p.description) + "</p>" +
          '<div class="card-facts">' + facts.join("") + "</div>" +
          '<div class="card-foot"><span>' + esc(p.category) + " · " + esc(version) + "</span>" +
            (st.updated ? "<span>Updated " + fmtDate(st.updated) + "</span>" : "") + "</div>" +
        "</div>" +
      "</a>"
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
    var sort = grid.getAttribute("data-sort") || "featured";
    var list = PROJECTS.filter(function (p) {
      return (type === "any" || p.type === type) && p.slug !== exclude && (!cat || p.category === cat);
    });
    list = list.map(function (p, n) { return [p, n]; })
               .sort(function (a, b) { return SORTS[sort](a[0], b[0]) || a[1] - b[1]; })
               .map(function (x) { return x[0]; });
    if (limit !== Infinity) list = list.slice(0, limit);
    grid.innerHTML = list.length ? list.map(card).join("") : comingSoon(type);
  }
  function renderAll() {
    document.querySelectorAll("[data-project-grid]").forEach(function (grid) {
      // grids that only make sense with stats (e.g. Trending) wait for data/stats.json
      if (grid.hasAttribute("data-needs-stats") && !Object.keys(STATS).length) return;
      renderGrid(grid);
      var wrap = grid.closest("[data-reveal-with-stats]");
      if (wrap) wrap.hidden = false;
    });
  }

  // Filter chips + sort menu above the addon grid
  document.querySelectorAll("[data-toolbar]").forEach(function (bar) {
    var grid = document.getElementById(bar.getAttribute("data-toolbar"));
    var type = grid.getAttribute("data-type");
    var cats = [];
    PROJECTS.forEach(function (p) { if (p.type === type && cats.indexOf(p.category) < 0) cats.push(p.category); });
    var chips = bar.querySelector(".chips");
    chips.innerHTML = ['<button type="button" class="chip on" data-cat="">All</button>'].concat(cats.sort().map(function (c) {
      return '<button type="button" class="chip" data-cat="' + esc(c) + '">' + esc(c) + "</button>";
    })).join("");
    chips.addEventListener("click", function (e) {
      var b = e.target.closest(".chip");
      if (!b) return;
      chips.querySelectorAll(".chip").forEach(function (c) { c.classList.toggle("on", c === b); });
      grid.setAttribute("data-filter", b.getAttribute("data-cat"));
      renderGrid(grid);
    });
    bar.querySelector("select").addEventListener("change", function (e) {
      grid.setAttribute("data-sort", e.target.value);
      renderGrid(grid);
    });
  });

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
        if (window.__countUp) window.__countUp(el, data.total_downloads); else el.textContent = data.total_downloads.toLocaleString("en-US");
      });
    }
    if (data && data.checked) {
      document.querySelectorAll("[data-checked]").forEach(function (el) {
        var d = new Date(data.checked.replace("Z", ":00Z"));
        el.textContent = d.toLocaleString("en-US", { month: "short", day: "numeric", hour: "numeric", minute: "2-digit" });
      });
    }
    // "Recently updated" list under the spotlight (2nd to 5th most recent)
    document.querySelectorAll("[data-recent]").forEach(function (ul) {
      ul.innerHTML = PROJECTS.slice().sort(SORTS.updated).slice(1, 5).filter(function (p) {
        return (STATS[p.slug] || {}).updated;
      }).map(function (p) {
        return '<li><a href="' + pageUrl(p) + '">' + esc(p.name) + "</a><span>" + fmtDate(STATS[p.slug].updated) + "</span></li>";
      }).join("");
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
    // "Latest update" spotlight on the home page: most recently updated project
    document.querySelectorAll("[data-latest]").forEach(function (box) {
      var best = PROJECTS.slice().sort(SORTS.updated)[0];
      if (!best || !(STATS[best.slug] || {}).updated) return;
      box.querySelector("[data-latest-link]").href = pageUrl(best);
      box.querySelector("[data-latest-name]").textContent = best.name;
      box.querySelector("[data-latest-date]").textContent = fmtDate(STATS[best.slug].updated);
      box.querySelector("[data-latest-desc]").textContent = best.description;
      var im = box.querySelector("[data-latest-img]");
      im.src = ROOT + best.image; im.alt = best.name;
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

  /* ---------- Footer links (first 6 addons) ---------- */
  document.querySelectorAll("[data-footer-links]").forEach(function (ul) {
    ul.innerHTML = PROJECTS.filter(function (p) { return p.type === "addon"; }).slice(0, 6).map(function (p) {
      return '<li><a href="' + pageUrl(p) + '">' + esc(p.name) + "</a></li>";
    }).join("");
  });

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
  var FINE = window.matchMedia && window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* ---------- Fade-in on scroll (cards appear one after another) ---------- */
  document.querySelectorAll(".cat-links").forEach(function (group) {
    Array.prototype.forEach.call(group.querySelectorAll(".cat-link"), function (el, n) {
      el.style.transitionDelay = Math.min(n, 8) * 70 + "ms";
    });
  });
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !REDUCED) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* ---------- Header + scroll progress bar ---------- */
  var header = document.querySelector(".site-header");
  var bar = document.createElement("div");
  bar.className = "scroll-progress";
  document.body.appendChild(bar);
  var ticking = false;
  function onScroll() {
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    bar.style.transform = "scaleX(" + (max > 0 ? h.scrollTop / max : 0) + ")";
    if (header) header.classList.toggle("scrolled", h.scrollTop > 10);
    ticking = false;
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
  }, { passive: true });
  onScroll();

  /* ---------- Card spotlight + tilt (mouse/trackpad only) ---------- */
  if (FINE && !REDUCED) {
    document.addEventListener("pointermove", function (e) {
      var card = e.target.closest && e.target.closest(".card, .cat-link, .panel, .social-card");
      if (!card) return;
      var r = card.getBoundingClientRect();
      var x = e.clientX - r.left, y = e.clientY - r.top;
      card.style.setProperty("--mx", x + "px");
      card.style.setProperty("--my", y + "px");
      if (card.classList.contains("card")) {
        var rx = ((y / r.height) - 0.5) * -5, ry = ((x / r.width) - 0.5) * 5;
        card.style.transform = "perspective(900px) rotateX(" + rx + "deg) rotateY(" + ry + "deg) translateY(-3px)";
      }
    }, { passive: true });
    document.addEventListener("pointerout", function (e) {
      var card = e.target.closest && e.target.closest(".card");
      if (card && !card.contains(e.relatedTarget)) card.style.transform = "";
    });
  }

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
  var banner = document.querySelector(".hero-banner img");
  function onScroll2() {
    var h = document.documentElement, max = h.scrollHeight - h.clientHeight, y = h.scrollTop;
    topBtn.classList.toggle("show", y > 600);
    ring.style.strokeDashoffset = RING * (1 - (max > 0 ? y / max : 0));
    if (banner && !REDUCED && y < 900) banner.style.transform = "translateY(" + (y * 0.12) + "px) scale(1.04)";
  }
  window.addEventListener("scroll", function () { requestAnimationFrame(onScroll2); }, { passive: true });
  onScroll2();

  /* ---------- Count up the download total once it's on screen ---------- */
  function countUp(el, end) {
    if (REDUCED || !("IntersectionObserver" in window)) { el.textContent = end.toLocaleString("en-US"); return; }
    var io2 = new IntersectionObserver(function (entries) {
      if (!entries[0].isIntersecting) return;
      io2.disconnect();
      var t0 = null;
      (function step(t) {
        if (!t0) t0 = t;
        var p = Math.min((t - t0) / 1200, 1);
        el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))).toLocaleString("en-US");
        if (p < 1) requestAnimationFrame(step);
      })(performance.now());
    }, { threshold: 0.5 });
    io2.observe(el);
  }
  window.__countUp = countUp;

  /* =======================================================================
     SITE SEARCH
     Searches everything in PROJECTS plus the pages below. Open it with the
     search button, the box on the home page, "/" or Ctrl+K.
     ======================================================================= */
  var PAGES = [
    { name: "Install Guide", url: "install.html", meta: "Guide", description: "How to install .mcaddon, .mcpack and .mcworld files on Android, iOS and Windows." },
    { name: "About CarbodiumMc", url: "about.html", meta: "Page", description: "About the creator, plus YouTube, CurseForge, MCPEDL and Discord links." },
    { name: "FAQ", url: "faq.html", meta: "Help", description: "Achievements, Realms, consoles, updating addons and more." },
    { name: "Contact", url: "contact.html", meta: "Page", description: "Support, bug reports and social links." },
    { name: "Privacy Policy", url: "privacy.html", meta: "Page", description: "Cookies, AdSense and analytics." }
  ];
  var TYPE_LABEL = { addon: "Addon", map: "Map", skin: "Skin pack" };

  var overlay = document.createElement("div");
  overlay.className = "search-overlay";
  overlay.hidden = true;
  overlay.innerHTML =
    '<div class="search-panel" role="dialog" aria-modal="true" aria-label="Search">' +
      '<div class="search-field">' +
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>' +
        '<input type="search" placeholder="Search addons, maps, skins…" aria-label="Search the site" autocomplete="off" spellcheck="false">' +
        '<button type="button" class="search-close" aria-label="Close search">Esc</button>' +
      "</div>" +
      '<div class="search-results" role="listbox"></div>' +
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
               hay: norm([p.name, p.meta, p.description].join(" ")) };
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
    active = 0;
    if (!current.length) {
      sResults.innerHTML = '<p class="search-empty">No results for “' + esc(q) + '”. Try “miner”, “storage” or “map”.</p>';
      return;
    }
    sResults.innerHTML = (q ? "" : '<p class="search-label">Popular</p>') + current.map(function (it, n) {
      return '<a class="search-item' + (n === 0 ? " active" : "") + '" role="option" href="' + it.url + '">' +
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
    inp.addEventListener("focus", function () { inp.blur(); openSearch(inp.value); });
  });
  // Support links like index.html?q=miner (used by Google's sitelinks search box)
  var qParam = new URLSearchParams(window.location.search).get("q");
  if (qParam) openSearch(qParam);

})();
