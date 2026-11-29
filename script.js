/* =========================================================================
   CarbodiumMc — shared script
   ========================================================================= */

/* =========================================================================
   PROJECTS — THE ONE PLACE TO ADD / EDIT YOUR ADDONS, MAPS AND SKINS
   -------------------------------------------------------------------------
   Every card on the home page (and the "More addons" cards and footer
   links) is built from this list. To add something new:

     1. Copy one { ... } block below and change the values.
        type:  "addon" -> shows in "Mods & Addons", page lives in /addons/
               "map"   -> shows in "Maps",          page lives in /maps/
               "skin"  -> shows in "Skins",         page lives in /skins/
        slug:  the page's file name without ".html"
               (e.g. slug "smart-miner" + type "addon" = addons/smart-miner.html)
     2. Make the page: copy an existing page (e.g. addons/smart-miner.html)
        into the right folder, rename it to <slug>.html and edit the text.
        If you make a /maps/ or /skins/ page, the "../" links inside still work.
     3. Add the new page's URL to sitemap.xml.

   Order here = order on the website. Maps and Skins show
   "Coming soon" until they have at least one entry.
   ========================================================================= */
const PROJECTS = [
  {
    type: "addon",
    slug: "java-craft",              // page file: addons/java-craft.html
    name: "Java Craft",
    version: "1.0.0",
    bedrock: "1.26+",
    badge: "NEW",               // "NEW", "FINAL" or "" for none
    category: "Combat",
    image: "images/addons/java-craft-cover.svg",
    description: "Java Edition combat for Bedrock: attack cooldown, sweep attacks, critical hits and shields."
  },
  {
    type: "addon",
    slug: "better-minimap",              // page file: addons/better-minimap.html
    name: "Better Minimap",
    version: "1.0.0",
    bedrock: "1.26+",
    badge: "NEW",               // "NEW", "FINAL" or "" for none
    category: "Utility",
    image: "images/addons/better-minimap-cover.svg",
    description: "A terrain minimap with themes, fog of war, waypoints and multiplayer support."
  },
  {
    type: "addon",
    slug: "smart-miner",              // page file: addons/smart-miner.html
    name: "Smart Miner",
    version: "1.3.0",
    bedrock: "1.21.60+",
    badge: "",               // "NEW", "FINAL" or "" for none
    category: "Technology",
    image: "images/addons/smart-miner-cover.svg",
    description: "Automated mining with tools, machine blocks, drone tiers, new ores, upgrades and an in-game guide."
  },
  {
    type: "addon",
    slug: "smart-storage",              // page file: addons/smart-storage.html
    name: "Smart Storage",
    version: "Final release",
    bedrock: "1.26+",
    badge: "FINAL",               // "NEW", "FINAL" or "" for none
    category: "Storage",
    image: "images/addons/smart-storage-cover.svg",
    description: "Tiered storage, specialized drawers, automation pipelines, portable wireless access and upgrade modules."
  },
  {
    type: "addon",
    slug: "smart-builder",              // page file: addons/smart-builder.html
    name: "Smart Builder",
    version: "Latest",
    bedrock: "1.26+",
    badge: "",               // "NEW", "FINAL" or "" for none
    category: "Building",
    image: "images/addons/smart-builder-cover.svg",
    description: "A build wand with a 65-tool menu. Survival-safe, multiplayer-safe and doesn't freeze the game."
  },
  {
    type: "addon",
    slug: "better-farming",              // page file: addons/better-farming.html
    name: "Better Farming",
    version: "Latest",
    bedrock: "1.26+",
    badge: "",               // "NEW", "FINAL" or "" for none
    category: "Farming",
    image: "images/addons/better-farming-cover.svg",
    description: "35 crops, machines, a food chain system, automation, a farm-area plougher, drones and solar energy."
  }

  /* ---- EXAMPLE MAP (remove the slash-star and star-slash around it to use it) ----
  ,{
    type: "map",
    slug: "my-adventure-map",            // page file: maps/my-adventure-map.html
    name: "My Adventure Map",
    version: "1.0.0",
    bedrock: "1.26+",
    badge: "NEW",
    category: "Adventure",
    image: "images/maps/my-adventure-map-cover.jpg",
    description: "A short one-line description of the map."
  }
  ---- */

  /* ---- EXAMPLE SKIN PACK ----
  ,{
    type: "skin",
    slug: "cyber-skin-pack",             // page file: skins/cyber-skin-pack.html
    name: "Cyber Skin Pack",
    version: "1.0.0",
    bedrock: "1.26+",
    badge: "NEW",
    category: "Skin Pack",
    image: "images/skins/cyber-skin-pack-cover.jpg",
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
    var badge = p.badge
      ? '<span class="badge' + (p.badge === "FINAL" ? " final" : "") + '">' + esc(p.badge) + "</span>"
      : "";
    var version = /^\d/.test(p.version) ? "v" + p.version : p.version;
    return (
      '<article class="panel addon-card glow-hover reveal">' +
        '<a class="card-link" href="' + pageUrl(p) + '">' +
          '<div class="thumb">' + badge +
            '<img src="' + ROOT + esc(p.image) + '" width="1280" height="720" loading="lazy" alt="' +
              esc(p.name) + " Minecraft Bedrock " + info.label + '">' +
          "</div>" +
          '<div class="card-body">' +
            "<h3>" + esc(p.name) + "</h3>" +
            "<p>" + esc(p.description) + "</p>" +
            '<div class="card-meta">' +
              '<span class="chip">' + esc(p.category) + "</span>" +
              '<span class="chip">' + esc(version) + "</span>" +
              '<span class="chip">MC ' + esc(p.bedrock) + "</span>" +
            "</div>" +
            '<span class="card-cta">' + info.cta + " →</span>" +
          "</div>" +
        "</a>" +
      "</article>"
    );
  }

  function comingSoon(type) {
    var info = TYPE_INFO[type] || TYPE_INFO.addon;
    return (
      '<div class="panel coming-soon reveal">' +
        "<h3>" + info.label.charAt(0).toUpperCase() + info.label.slice(1) + "s coming soon</h3>" +
        "<p>I'm working on new " + info.label + "s. Subscribe or join the Discord to hear first when they drop.</p>" +
        '<div class="btn-row center">' +
          '<a class="btn btn-yt" href="' + SITE_LINKS.youtube + '" target="_blank" rel="noopener">Subscribe</a>' +
          '<a class="btn btn-outline" href="' + SITE_LINKS.discord + '" target="_blank" rel="noopener">Join Discord</a>' +
        "</div>" +
      "</div>"
    );
  }

  document.querySelectorAll("[data-project-grid]").forEach(function (grid) {
    var type = grid.getAttribute("data-type") || "addon";
    var exclude = grid.getAttribute("data-exclude");
    var limit = parseInt(grid.getAttribute("data-limit"), 10) || Infinity;
    var list = PROJECTS.filter(function (p) {
      return p.type === type && p.slug !== exclude;
    });
    if (limit !== Infinity) {
      // Show a different selection of "more" items on each visit
      list = list.sort(function () { return Math.random() - 0.5; }).slice(0, limit);
    }
    grid.innerHTML = list.length ? list.map(card).join("") : comingSoon(type);
  });

  /* ---------- Footer addon links ---------- */
  document.querySelectorAll("[data-addon-links]").forEach(function (ul) {
    ul.innerHTML = PROJECTS.filter(function (p) { return p.type === "addon"; }).map(function (p) {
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

  /* ---------- Screenshot lightbox ---------- */
  var gallery = document.querySelector(".gallery");
  if (gallery && typeof HTMLDialogElement === "function") {
    var dlg = document.createElement("dialog");
    dlg.className = "lightbox";
    dlg.innerHTML = '<img alt=""><button type="button" aria-label="Close">×</button>';
    document.body.appendChild(dlg);
    var big = dlg.querySelector("img");
    dlg.querySelector("button").addEventListener("click", function () { dlg.close(); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    gallery.addEventListener("click", function (e) {
      var btn = e.target.closest("button[data-full]");
      if (!btn) return;
      big.src = btn.getAttribute("data-full");
      big.alt = btn.querySelector("img").alt;
      dlg.showModal();
    });
  }
})();
