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
    version: "2.2.1",
    mc: "Bedrock 26.10 – 26.30",
    badge: "UPDATED",
    category: "Building",
    image: "images/projects/smart-builder-card.webp",
    description: "Advanced construction and world editing: shapes, patterns, structures, blueprints and undo/redo."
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
    version: "Latest",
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
    slug: "skyblock-survival",
    name: "Skyblock Survival",
    version: "Latest",
    mc: "Bedrock",
    badge: "NEW",
    category: "Survival map",
    image: "images/projects/skyblock-survival-card.webp",
    description: "Start on a tiny floating island and expand into Forest, Desert, Snow, Jungle, Nether and End islands."
  },
  {
    type: "skin",    // "addon", "map" or "skin"
    slug: "modern-fits-skinpack",
    name: "Modern Fits Skin Pack",
    version: "100 skins",
    mc: "Bedrock",
    badge: "NEW",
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

  /* ---------- Project cards ---------- */
  function card(p) {
    var info = TYPE_INFO[p.type] || TYPE_INFO.addon;
    var img = ROOT + esc(p.image);
    var version = /^\d/.test(p.version) ? "v" + p.version : p.version;
    return (
      '<a class="card reveal" href="' + pageUrl(p) + '">' +
        '<div class="media">' +
          (p.badge ? '<span class="tag">' + esc(p.badge) + "</span>" : "") +
          '<img class="blur" src="' + img + '" alt="" aria-hidden="true" loading="lazy">' +
          '<img class="fg" src="' + img + '" width="640" height="360" loading="lazy" alt="' +
            esc(p.name) + " – Minecraft Bedrock " + info.label + '">' +
        "</div>" +
        '<div class="card-body">' +
          '<div class="card-meta">' + esc(p.category) + '<span class="sep">/</span>' + esc(version) + "</div>" +
          '<h3 class="card-title">' + esc(p.name) + "</h3>" +
          "<p>" + esc(p.description) + "</p>" +
          '<div class="card-foot">' + info.cta + " →</div>" +
        "</div>" +
      "</a>"
    );
  }

  function comingSoon(type) {
    var info = TYPE_INFO[type] || TYPE_INFO.addon;
    return (
      '<div class="panel coming-soon">' +
        "<h3>New " + info.label + "s are in development</h3>" +
        "<p>Subscribe or join the Discord to hear about new releases first.</p>" +
        '<div class="btn-row">' +
          '<a class="btn btn-yt" href="' + SITE_LINKS.youtube + '" target="_blank" rel="noopener">Subscribe</a>' +
          '<a class="btn btn-secondary" href="' + SITE_LINKS.discord + '" target="_blank" rel="noopener">Join Discord</a>' +
        "</div>" +
      "</div>"
    );
  }

  document.querySelectorAll("[data-project-grid]").forEach(function (grid) {
    var type = grid.getAttribute("data-type") || "addon";
    var exclude = grid.getAttribute("data-exclude");
    var limit = parseInt(grid.getAttribute("data-limit"), 10) || Infinity;
    var list = PROJECTS.filter(function (p) { return p.type === type && p.slug !== exclude; });
    if (limit !== Infinity) {
      // "More from CarbodiumMc": a different selection on each visit
      list = list.sort(function () { return Math.random() - 0.5; }).slice(0, limit);
    }
    grid.innerHTML = list.length ? list.map(card).join("") : comingSoon(type);
  });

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

  /* ---------- Fade-in on scroll ---------- */
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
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

})();
