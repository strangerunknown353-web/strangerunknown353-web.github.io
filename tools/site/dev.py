"""
Development centre: one entry per page in /development/. Same fields as tutorials.py, plus

  level     Beginner, Intermediate or Advanced
  needs     [what the reader needs first]
  applies   Minecraft and API versions the article is about
  blocks    all blocks from tutorials.py, and
            ("code", language, title, text)       language: js, json or text
            ("file", path)                        a file in tools/site/examples/, shown exactly as validated
  POSTPONED topics are listed in docs/prompts, not here.
"""
from tutorials import C, S_COOP, S_EXP, S_MANIFEST, S_SKIN, S_STACK, S_WIN, MS
P = lambda slug, name: f'<a href="../{slug}.html">{name}</a>'
D = lambda slug, name: f'<a href="{slug}.html">{name}</a>'
T = lambda slug, name: f'<a href="../tutorials/{slug}.html">{name}</a>'

CATS = [("Pack basics", "What goes in each pack and how Minecraft puts them together."),
        ("Items and entities", "Add your own things to the game, file by file."),
        ("Script API", "Events, versions, menus, commands and saved data."),
        ("Testing and performance", "Find mistakes early and keep the game smooth on phones.")]

S_VER = ("Microsoft: script module versioning", MS + "documents/scripting/versioning")
S_V2 = ("Microsoft: Scripting API version 2", MS + "documents/scripting/v2-overview")
S_CMD = ("Microsoft: custom commands", MS + "documents/scripting/custom-commands")
S_API = ("Microsoft: Script API reference", MS + "scriptapi/")
S_ITEMS = ("Microsoft: item components", MS + "reference/content/itemreference/examples/itemcomponentlist")
S_ENT = ("Microsoft: entity behavior", MS + "documents/entitybehaviorintroduction")
S_BP = ("Microsoft: behavior packs", MS + "documents/behaviorpack")
S_MCT = ("Microsoft: Minecraft Creator Tools", MS + "documents/mctoolsoverview")
S_NPM = ("npm: @minecraft/server type definitions", "https://www.npmjs.com/package/@minecraft/server")

VALID = "The example files were checked with Minecraft Creator Tools 0.23.1, which reported no errors, and the scripts with TypeScript against @minecraft/server 2.1.0. They weren't run inside the game, so test them in a new world first."

RESOURCES = [
  ("Minecraft creator documentation", MS, "Microsoft's official guides and references for packs and scripts."),
  ("Script API reference", MS + "scriptapi/", "Every class, method and event, by module."),
  ("Visual Studio Code", "https://code.visualstudio.com/", "A free code editor. It marks broken JSON while you type and completes Script API names once the type definitions are installed."),
  ("Blockbench", "https://blockbench.net/", "A free editor for models, textures and animations that exports Bedrock files."),
  ("Minecraft Creator Tools", "https://mctools.dev/", "Checks a pack for mistakes, in the browser or on the command line. Published by Mojang."),
  ("JSONLint", "https://jsonlint.com/", "Paste a JSON file to find a missing comma or bracket."),
  ("Mojang's Bedrock samples", "https://github.com/Mojang/bedrock-samples", "The vanilla behavior and resource packs. The best place to see how the game's own files are written."),
  ("Bedrock Wiki", "https://wiki.bedrock.dev/", "Community guides, good for topics the official docs only touch on."),
]

ARTICLES = [
{
 "slug": "behavior-packs", "cat": "Pack basics", "date": "2026-12-22", "level": "Beginner",
 "h1": "How a Minecraft Bedrock behavior pack is built",
 "title": "How Minecraft Bedrock Behavior Packs Work",
 "meta": "What each folder in a Bedrock behavior pack does, how the manifest links it to a resource pack, and a small recipe and loot table that you can reuse.",
 "card": "Folders, the manifest, a recipe and a loot table, explained with one small pack.",
 "keys": "manifest uuid recipes loot tables functions folder structure data module",
 "needs": ["A text editor", "Basic JSON: objects, lists and commas"], "applies": "Examples written for Minecraft 1.21.100",
 "intro": ["A behavior pack changes what happens in the game: what mobs do, what you can craft and what scripts run. This article takes a small example pack apart. The other articles here build on the same pack, called Ember Charm."],
 "body": [
  ("folders", "The folders", [
    ("code", "text", "Ember Charm, behavior pack", "ember_charm_bp/\n├─ manifest.json          who the pack is and what it needs\n├─ pack_icon.png          picture in the pack list\n├─ items/                 new items\n├─ recipes/               crafting, smelting, brewing\n├─ entities/              what mobs can do\n├─ loot_tables/           what mobs and chests drop\n├─ functions/             lists of commands (.mcfunction)\n└─ scripts/               JavaScript files"),
    ("p", "You only need the folders you use. The names matter, though: Minecraft looks for " + C("recipes") + ", not " + C("recipe") + ". Inside them, you can name files as you like.")]),
  ("manifest", "The manifest", [
    ("file", "ember_charm_bp/manifest.json"),
    ("p", "Replace every UUID with one of your own. The same number must appear only where it's the same thing: " + C("NEW-UUID-4") + " is the resource pack's ID, so it's also in that pack's header."),
    ("table", "What the parts do", ["Part", "Meaning"], [
      [C("header.uuid"), "The pack's identity. Never change it in an update."], [C("header.version"), "Raise it for every release. A lower or equal version is ignored on import."],
      [C("min_engine_version"), "The oldest Minecraft version the pack is written for"], [C("modules"), C("data") + " for JSON files, " + C("script") + " for JavaScript"], [C("dependencies"), "The matching resource pack and the script modules"]])]),
  ("recipe", "A recipe", [
    ("file", "ember_charm_bp/recipes/ember_charm.json"),
    ("p", "The letters in " + C("pattern") + " are placeholders that " + C("key") + " explains. A space is an empty slot. " + C("unlock") + " decides when the recipe appears in the recipe book."),
    ("warn", "Use your own item in at least one slot if you can. Two addons with the same vanilla ingredients in the same shape block each other. That happened with two of mine: " + P("addons/smart-miner", "Smart Miner") + " and " + P("addons/smart-storage-remastered", "Smart Storage") + " both make a backpack from leather around a chest.")]),
  ("loot", "A loot table", [
    ("file", "ember_charm_bp/loot_tables/entities/firefly.json"),
    ("p", "This drops 0 to 2 glowstone dust. " + C("rolls") + " is how often the pool is used, and " + C("weight") + " matters once there's more than one entry.")]),
  ("errors", "Mistakes that cost the most time", [
    ("list", ["<strong>The same UUID twice.</strong> The header and each module need different ones.", "<strong>A new header UUID for an update.</strong> Players then have two packs, and the old one stays active in their worlds.",
              "<strong>Editing vanilla files.</strong> Changing " + C("minecraft:") + " things makes your pack clash with others. Add new things under your own namespace, such as " + C("demo:") + "."])]),
 ],
 "faq": [("Do I need a resource pack too?", "Only if you add something players can see or hear. Without one, a new item has no icon and no proper name."),
         ("Where do I put the pack while I work on it?", "On Windows, in development_behavior_packs inside the com.mojang folder. Minecraft reads that folder again each time you open the world, so you don't have to import after every change.")],
 "related": ["resource-packs", "custom-item", "debugging"], "checked": VALID, "sources": [S_BP, S_MANIFEST, S_COOP, S_WIN]},
{
 "slug": "resource-packs", "cat": "Pack basics", "date": "2026-12-22", "level": "Beginner",
 "h1": "Resource pack structure in Minecraft Bedrock",
 "title": "Minecraft Bedrock Resource Pack Structure Explained",
 "meta": "How a Bedrock resource pack gives items icons and names, how a mob's texture, model and render controller connect, and how worn armor gets its look.",
 "card": "Follow the names from an item to its icon, and from a mob to its model.",
 "keys": "item_texture lang geometry render controller attachable client entity materials textures",
 "needs": ["The behavior pack from the first article"], "applies": "Examples written for Minecraft 1.21.100",
 "intro": ["Most resource pack problems are broken chains of names. The item says one name, a list says another, and Minecraft shows nothing. So this article follows the names, file by file."],
 "body": [
  ("folders", "The folders", [
    ("code", "text", "Ember Charm, resource pack", "ember_charm_rp/\n├─ manifest.json\n├─ texts/\n│  ├─ languages.json              which languages exist\n│  └─ en_US.lang                  names shown in the game\n├─ textures/\n│  ├─ item_texture.json           icon name → picture\n│  ├─ items/ember_charm.png\n│  └─ entity/firefly/firefly.png\n├─ entity/firefly.entity.json     how the mob looks\n├─ models/entity/firefly.geo.json\n└─ render_controllers/")]),
  ("icon", "From item to icon", [
    ("p", "The item in the behavior pack says " + C('"minecraft:icon": "demo_ember_charm"') + ". That isn't a file. It's an entry in this list:"),
    ("file", "ember_charm_rp/textures/item_texture.json"),
    ("p", "The path has no " + C(".png") + " at the end. The entry name is shared by all active packs, so put your own prefix in front of it.")]),
  ("names", "From item to name", [
    ("file", "ember_charm_rp/texts/en_US.lang"),
    ("p", "If players see " + C("item.demo:ember_charm.name") + " instead of “Ember Charm”, this line is missing, misspelled, or the resource pack isn't active.")]),
  ("entity", "From mob to model", [
    ("file", "ember_charm_rp/entity/firefly.entity.json"),
    ("p", "The identifier is the same as in the behavior pack. Everything else points to other files:"),
    ("table", "Where each name leads", ["Entry", "Points to"], [
      [C("textures.default"), "A picture, without " + C(".png")], [C("geometry.default"), "The " + C("identifier") + " inside the " + C(".geo.json") + " file, not its file name"], [C("materials.default"), "How it's drawn. " + C("entity_alphatest") + " allows see-through pixels."],
      [C("render_controllers"), "The file that combines the three"]]),
    ("file", "ember_charm_rp/render_controllers/firefly.render_controllers.json"),
    ("p", C("Geometry.default") + " and the others refer to the short names in the entity file. That's how one mob can switch between several textures.")]),
  ("attachable", "Things you wear or hold", [
    ("p", "An attachable describes how an item looks on a player. This is the start of the Iron helmet from " + P("addons/ryzen-miner-helmets", "Ryzen Miner Helmets") + ":"),
    ("code", "json", "attachables/iron_miner_helmet.json (shortened)", '{\n  "format_version": "1.8.0",\n  "minecraft:attachable": {\n    "description": {\n      "identifier": "ryzen:iron_miner_helmet",\n      "materials": { "default": "armor", "enchanted": "armor_enchanted" },\n      "textures": {\n        "default": "textures/models/armor/iron_miner_helmet",\n        "enchanted": "textures/misc/enchanted_actor_glint"\n      },\n      "geometry": { "default": "geometry.ryzen_miner_helmet" },\n      "render_controllers": ["controller.render.armor.v2"]\n    }\n  }\n}'),
    ("p", "It has its own model, because the lamp on the front isn't part of a vanilla helmet. The render controller is the game's own, so enchantments shine as usual.")]),
  ("clash", "Two packs, one file name", [
    ("p", "If two active packs contain the same path, one wins. My Dynamic Lights and Miner Helmets both have " + C("textures/items/iron_miner_helmet.png") + ", so they can't look right together. A folder with your addon's name, such as " + C("textures/items/ember_charm/") + ", avoids this. More in " + T("fix-pack-conflicts", "how to fix pack conflicts") + ".")]),
 ],
 "faq": [("Which size should an item icon be?", "16 × 16 pixels matches vanilla. Larger icons work but use more memory, which matters on phones."), ("Can I leave out languages?", "Yes. Start with en_US. Players using another language see the English names if you only list that one.")],
 "related": ["behavior-packs", "entities", "custom-item"], "checked": VALID + " The attachable is from the published addon.", "sources": [S_STACK, S_MANIFEST]},
{
 "slug": "custom-item", "cat": "Items and entities", "date": "2026-12-22", "level": "Intermediate",
 "h1": "How to create a custom item in Minecraft Bedrock",
 "title": "How to Create a Custom Item in Minecraft Bedrock",
 "meta": "Build a craftable Bedrock item with an icon, a name, a cooldown and a scripted ability. Five complete files, checked with Mojang's validator.",
 "card": "A craftable charm with its own ability, in five complete files.",
 "keys": "custom component item json icon display name cooldown onUse registerCustomComponent",
 "needs": ["A behavior pack and a resource pack that depend on each other", "Minecraft 1.21.100 or newer"], "applies": "@minecraft/server 2.1.0, no experiments",
 "intro": ["We'll make the Ember Charm: a craftable item that protects you from fire for a few seconds when you use it. It shows the pattern behind almost every special item, including the ones in my own addons."],
 "body": [
  ("plan", "How the pieces fit", [
    ("table", "Five files", ["File", "Job"], [["Item", "Says that it exists and what it's made of"], ["Script", "Says what happens when it's used"], ["Recipe", "Makes it craftable"], ["item_texture.json", "Gives it an icon"], ["en_US.lang", "Gives it a name"]])]),
  ("item", "1. The item", [
    ("file", "ember_charm_bp/items/ember_charm.json"),
    ("p", "Everything that starts with " + C("minecraft:") + " is built in. " + C("demo:warm_up") + " is ours. It does nothing until a script registers it, and " + C('"seconds": 10') + " is a value that we can read there."),
    ("tip", "Put settings like this in the JSON. You can then make a stronger charm by copying the file and changing one number.")]),
  ("script", "2. The ability", [
    ("file", "ember_charm_bp/scripts/warm_up.js"),
    ("p", "Components must be registered in " + C("startup") + ", before the world loads. Later is too late. Minecraft counts time in ticks, 20 per second, which explains the " + C("* 20") + "."),
    ("p", "The line with " + C("@type") + " is only a comment. It tells the editor what " + C("params") + " contains.")]),
  ("rest", "3. Recipe, icon and name", [
    ("p", "The recipe is in " + D("behavior-packs", "the behavior pack article") + ", and the icon and name are in " + D("resource-packs", "the resource pack article") + ". The names have to match exactly:"),
    ("table", "Names that must match", ["In the item file", "Must equal"], [[C("identifier"), "The recipe's " + C("result.item")], [C("minecraft:icon"), "The entry in " + C("item_texture.json")], [C("minecraft:display_name"), "The text before " + C("=") + " in the " + C(".lang") + " file"], [C("demo:warm_up"), "The name in " + C("registerCustomComponent")]])]),
  ("test", "4. Test it", [
    ("steps", ["Create a new world with cheats on and activate both packs.", "Run " + C("/give @s demo:ember_charm") + ". If Minecraft doesn't know the item, the item file has a mistake.", "Check the icon and the name.", "Use the item and look for the Fire Resistance effect.", "Craft one, to test the recipe too."])]),
  ("real", "In a real addon", [
    ("p", P("addons/custom-swords", "Custom Swords") + " works the same way. All 20 swords share one component called " + C("custom_swords:sword") + ". The script looks up which sword was used, so there's one system instead of 20 copies."),
    ("p", "Its menu group is " + C("minecraft:itemGroup.name.sword") + ". The " + C("minecraft:") + " in front matters: without it, the swords ended up in the general Items tab.")]),
 ],
 "faq": [("The item does nothing when I use it. Why?", "Check that the script module is in the manifest, and that the component has the same name in both files."),
         ("Do I need the “minecraft:custom_components” list?", "No. That was the old way. Since version 2 of the scripting API, you write your component next to the others.")],
 "related": ["script-api", "behavior-packs", "script-patterns"], "checked": VALID, "sources": [S_ITEMS, S_V2, S_API]},
{
 "slug": "entities", "cat": "Items and entities", "date": "2026-12-22", "updated": "2026-12-25", "level": "Intermediate",
 "h1": "Understanding Minecraft Bedrock entities",
 "title": "Understanding Minecraft Bedrock Entities",
 "meta": "Components, component groups and events in Bedrock entity files, with a small mob to copy and a real invisible entity that stores a player's items.",
 "card": "Components, groups and events, with one simple mob and one invisible one.",
 "keys": "mob components component groups events behavior priority summon inventory",
 "needs": ["A behavior pack and a resource pack"], "applies": "Examples written for Minecraft 1.21.100",
 "intro": ["An entity is anything that isn't a block or an item in a slot: mobs, arrows, even invisible helpers. Its file is a list of abilities. You don't program a walking mob. You give it the parts that make walking possible."],
 "body": [
  ("file", "A small mob", [
    ("file", "ember_charm_bp/entities/firefly.json")]),
  ("parts", "The three parts", [
    ("table", "What goes where", ["Part", "When it's active"], [[C("components"), "Always, from the moment it spawns"], [C("component_groups"), "Only after an event adds the group"], [C("events"), "When something triggers them"]]),
    ("p", "Try it: summon a firefly and run " + C("/event entity @e[type=demo:firefly] demo:get_tired") + ". It slows down. " + C("demo:wake_up") + " removes the group again."),
    ("warn", "Removing a group doesn't bring the old value back. In this file, the firefly has no movement component after " + C("demo:wake_up") + ". To restore the speed, put the normal value in a second group and add that one instead.")]),
  ("priority", "Why it doesn't do what you want", [
    ("p", "Everything called " + C("minecraft:behavior") + " competes. The lowest " + C("priority") + " number wins. Our firefly panics (1) before it strolls (4). Give both the same number and the result is hard to predict."),
    ("p", "A mob that stands still usually lacks one of these three: " + C("minecraft:movement") + ", " + C("minecraft:movement.basic") + " or a " + C("minecraft:navigation") + " component.")]),
  ("invisible", "Entities you never see", [
    ("p", "A Bedrock block can't hold as many items as " + P("addons/smart-storage-remastered", "Smart Storage") + " needs. So each chest has an invisible entity that holds them. These are its most important parts:"),
    ("code", "json", "storage_core.json (shortened)", '"minecraft:inventory": {\n  "inventory_size": 256,\n  "private": false,\n  "can_be_siphoned_from": false\n},\n"minecraft:physics": { "has_gravity": false, "has_collision": false },\n"minecraft:pushable": { "is_pushable": false, "is_pushable_by_piston": false },\n"minecraft:damage_sensor": {\n  "triggers": [{ "cause": "all", "deals_damage": false }]\n},\n"minecraft:persistent": {}'),
    ("p", "It can't fall, be pushed, be hurt or despawn, because losing it would lose the player's items. The largest inventory the addon gives one entity is 256 slots, so bigger chests use several of them.")]),
  ("cost", "What entities cost", [
    ("p", "Every entity is " + D("performance", "work for the game on every tick") + ", and a new mob also needs a model and a texture. If you only need to remember something, saved data is cheaper. See " + D("script-patterns", "saving data in scripts") + ".")]),
 ],
 "faq": [("My mob is invisible. What's missing?", "The client entity file in the resource pack. Its identifier has to be the same as in the behavior pack."), ("Should I edit a vanilla mob?", "Only for a pack that's meant for your own world. If two addons change the same mob, one of them loses.")],
 "related": ["resource-packs", "behavior-packs", "performance"], "checked": VALID + " The storage entity is from the published addon.", "sources": [S_ENT, S_COOP]},
{
 "slug": "script-api", "cat": "Script API", "date": "2026-12-22", "updated": "2026-12-23", "level": "Intermediate",
 "h1": "How the Minecraft Bedrock Script API works",
 "title": "How the Minecraft Bedrock Script API Works",
 "meta": "Before events, after events and early execution in the Bedrock Script API, why some calls fail, and a slash command that works without cheats.",
 "card": "When your code runs, why some calls fail, and your first slash command.",
 "keys": "javascript events beforeEvents afterEvents system.run startup custom command privilege",
 "needs": ["Basic JavaScript: functions, objects, import", "A behavior pack with a script module"], "applies": "@minecraft/server 2.1.0 (Minecraft 1.21.100), no experiments",
 "intro": ["Bedrock scripts are JavaScript files that react to events. The API itself is easy to read. What confuses people is timing: the same line works in one place and fails in another. This article is about that."],
 "body": [
  ("start", "The first script", [
    ("file", "ember_charm_bp/scripts/main.js"),
    ("p", "The manifest names one entry file. It imports the others, and each of them signs up for the events it needs. Nothing runs in a loop unless you ask for it.")]),
  ("timing", "Three moments", [
    ("table", "When code runs and what it may do", ["Moment", "Use it for", "You can't"], [
      ["Loading, and " + C("startup"), "Registering components and commands, subscribing to events", "Touch players, blocks or the world. It isn't loaded yet."],
      [C("world.beforeEvents"), "Stopping something before it happens", "Change the world directly"],
      [C("world.afterEvents"), "Reacting to something that happened", "Stop it"]])]),
  ("before", "Stopping something", [
    ("file", "ember_charm_bp/scripts/protect.js"),
    ("p", C("event.cancel = true") + " works at once. Anything that changes the game has to wait until the event is over, and " + C("system.run") + " does that. If you see an error about privileges, a missing " + C("system.run") + " is the usual reason.")]),
  ("command", "A slash command without cheats", [
    ("file", "ember_charm_bp/scripts/command.js"),
    ("list", ["The name needs your namespace, such as " + C("demo:") + ".", C("CommandPermissionLevel.Any") + " and " + C("cheatsRequired: false") + " let everyone use it in a normal survival world.", "The function runs like a before event, so opening a menu goes into " + C("system.run") + "."]),
    ("p", P("addons/ryzen-vein-miner", "Ryzen Vein Miner") + " opens its settings exactly this way, with " + C("/rvm:settings") + "."),
    ("tip", "Reading chat messages looks like a shortcut, but " + C("chatSend") + " isn't listed in any stable version of the API up to 2.12.0. It can still work: " + P("addons/health-bar", "Health Bar") + " answers to " + C("!hb") + " in Minecraft 26.60. Because it isn't promised, that addon also has a slash command.")]),
  ("limits", "What scripts can't do", [
    ("list", ["Read FPS, ping or memory use. " + P("addons/ryzen-hud-plus", "Ryzen HUD+") + " leaves them out for that reason.", "Attach a light to a player. " + P("addons/ryzen-dynamic-lights", "Ryzen Dynamic Lights") + " places and removes invisible light blocks instead.", "Draw on the screen directly. The script sends text, and the resource pack turns it into a picture. The radar in " + P("addons/ryzen-map-plus", "Ryzen Map+") + " works like that, and " + P("addons/better-minimap", "Better Minimap") + " even builds its terrain map from rows of special characters that look like colored tiles."])]),
 ],
 "faq": [("JavaScript or TypeScript?", "Minecraft runs JavaScript. TypeScript is turned into JavaScript first. You can also write JavaScript and still use the type definitions to find mistakes."),
         ("Do my scripts need Beta APIs?", "Only if the manifest asks for a “-beta” version. Those versions can break with every Minecraft update, so use stable ones when you publish.")],
 "related": ["api-versions", "script-patterns", "debugging"], "checked": VALID + " The statement about chatSend comes from comparing 31 stable releases of the type definitions.", "sources": [S_V2, S_CMD, S_API]},
{
 "slug": "api-versions", "cat": "Script API", "date": "2026-12-22", "level": "Advanced",
 "h1": "Which Script API version needs which Minecraft version?",
 "title": "Bedrock Script API Versions and Minecraft Versions",
 "meta": "A table of stable @minecraft/server versions with the Minecraft release each one needs, when key features arrived, and how to test an addon against them.",
 "card": "Two lookup tables, and a quick way to test your code against a version.",
 "keys": "compatibility min_engine_version semver 2.0.0 isValid worldInitialize npm typescript test minecraft versions table",
 "needs": ["Node.js on a computer, for the test at the end"], "applies": "Stable versions up to @minecraft/server 2.12.0 (Minecraft 1.26.70)",
 "intro": ["If the manifest asks for a script version that the player's game doesn't have, the scripts don't start at all. The items may still show up, so it looks as if your addon is simply broken. These tables help you state the right minimum."],
 "body": [
  ("table", "Script versions and Minecraft versions", [
    ("table", "Oldest Minecraft version for each stable module", ["@minecraft/server", "Minecraft", "@minecraft/server-ui"], [
      ["1.11.0", "1.21.0", "1.1.0"], ["1.13.0", "1.21.20", "1.2.0"], ["1.14.0", "1.21.30", "1.3.0"], ["1.15.0", "1.21.40", "1.3.0"], ["1.16.0", "1.21.50", "1.3.0"], ["1.17.0", "1.21.60", "1.3.0"],
      ["2.0.0", "1.21.90", "2.0.0"], ["2.1.0", "1.21.100", "2.0.0"], ["2.2.0", "1.21.110", "2.0.0"], ["2.3.0", "1.21.120", "2.0.0"], ["2.4.0", "1.21.130", "2.0.0"], ["2.5.0", "1.26.0", "2.0.0"], ["2.6.0", "1.26.10", "2.0.0"], ["2.7.0", "1.26.20", "2.0.0"],
      ["2.8.0", "1.26.30", "2.1.0"], ["2.9.0", "1.26.40", "2.1.0"], ["2.10.0", "1.26.50", "2.2.0"], ["2.11.0", "1.26.60", "2.3.0"], ["2.12.0", "1.26.70", "2.4.0"]]),
    ("p", "Up to 1.17.0, this is Microsoft's own list. The rest is worked out from the version labels of the official npm packages: when a Minecraft release ships with 2.9.0 as its beta, 2.8.0 is its newest stable version.")]),
  ("rule", "The rule that surprises people", [
    ("p", "Within one major version, Minecraft gives you a newer module than you asked for. A pack that asks for 1.11.0 gets the newest 1.x version the game has. So an old number can work in a new game, and still fail in the version you wrote as your minimum."),
    ("p", "A real example: the manifest of " + P("addons/ryzen-vein-miner", "Ryzen Vein Miner") + " names Minecraft 1.26.0, but it asks for " + C("@minecraft/server") + " 2.8.0, which needs 1.26.30. The project page therefore says 1.26.30."),
    ("tip", "Set " + C("min_engine_version") + " to the version from the table, not to the version you happen to play.")]),
  ("features", "When features became stable", [
    ("p", "I compared the type definitions of 31 stable releases, from 1.2.0 to 2.12.0:"),
    ("table", "First stable version", ["Feature", "Since"], [
      [C("world.beforeEvents"), "1.4.0"], ["Dynamic properties on the world and entities", "1.7.0"], ["Dynamic properties on items", "1.9.0"], [C("system.runJob"), "1.12.0"], ["Custom item and block components", "1.12.0"], [C("beforeEvents.playerInteractWithBlock"), "1.15.0"],
      [C("system.beforeEvents.startup"), "2.0.0"], [C("afterEvents.worldLoad"), "2.0.0"], ["Custom slash commands", "2.1.0"], [C("dimension.getBiome"), "2.3.0"], ["Text and shapes drawn in the world", "2.8.0"], [C("beforeEvents.chatSend"), "Not listed yet"]])]),
  ("v2", "Moving from 1.x to 2.x", [
    ("table", "Changes that break old code", ["1.x", "2.x"], [
      [C("entity.isValid()"), C("entity.isValid") + ", without brackets"], [C("beforeEvents.worldInitialize"), C("system.beforeEvents.startup")], [C("afterEvents.worldInitialize"), C("afterEvents.worldLoad")], [C("dimension.runCommandAsync"), "Removed. Use " + C("runCommand") + "."],
      [C('form.toggle("Sounds", true)'), C('form.toggle("Sounds", { defaultValue: true })')]]),
    ("p", "The last one belongs to " + C("@minecraft/server-ui") + ". If a menu misbehaves after an upgrade, look there first. The game can be more forgiving than the type definitions: Ryzen Tree Capitator uses the new style with the old module, and its menu opens in Minecraft 26.60.")]),
  ("test", "Test your code against a version", [
    ("p", "You can find most version mistakes without starting the game. Install the type definitions for exactly the versions in your manifest:"),
    ("code", "text", "In your project folder", "npm init -y\nnpm install typescript @minecraft/server@2.1.0 @minecraft/server-ui@2.0.0"),
    ("code", "json", "tsconfig.json", '{\n  "compilerOptions": {\n    "allowJs": true,\n    "checkJs": true,\n    "noEmit": true,\n    "target": "ES2022",\n    "module": "ES2022",\n    "moduleResolution": "node",\n    "skipLibCheck": true,\n    "types": []\n  },\n  "include": ["scripts/**/*.js"]\n}'),
    ("p", "Then run " + C("npx tsc") + ". For four typical mistakes, it prints this:"),
    ("code", "text", "Real output for @minecraft/server 2.1.0", "error TS2339: Property 'chatSend' does not exist on type 'WorldBeforeEvents'.\nerror TS2339: Property 'worldInitialize' does not exist on type 'WorldAfterEvents'.\nerror TS2349: This expression is not callable. Type 'Boolean' has no call signatures.\nerror TS2559: Type 'true' has no properties in common with type 'ModalFormDataToggleOptions'."),
    ("p", "It also complains about harmless things, so read each message. And it can't tell you whether the addon is fun, fast or free of bugs. For that you still have to play it, on the oldest version you promise and on the newest one.")]),
 ],
 "faq": [("Should I always use the newest version?", "Microsoft recommends the newest stable version at the time of your release. The price is that players on older versions can't use the addon. Take the lowest version that has what you need."),
         ("Can I support old and new versions with one file?", "Sometimes. Many addons publish two files instead. Smart Builder has a main file with scripts for 2.0.0 and a Legacy file with scripts for 1.11.0.")],
 "related": ["script-api", "debugging", "script-patterns"], "checked": "Checked in December 2026 against Microsoft's versioning page and the packages on npm. The error messages are real output from TypeScript 5. Hotfix releases aren't listed separately.", "sources": [S_VER, S_V2, S_NPM]},
{
 "slug": "script-patterns", "cat": "Script API", "date": "2026-12-22", "level": "Advanced",
 "h1": "Script patterns for menus, saved data and clean-up",
 "title": "Bedrock Script Patterns: Menus, Saved Data, Clean-Up",
 "meta": "Four Bedrock scripting problems and the code that solves them: menus that don't open, settings that reset, items that forget data, and blocks left behind.",
 "card": "Four problems nearly every addon runs into, with code from real solutions.",
 "keys": "forms ui UserBusy dynamic property itemstack copy inventory setItem uninstall light blocks settings",
 "needs": ["Before and after events, from the article on the Script API"], "applies": "@minecraft/server 2.1.0 and server-ui 2.0.0, no experiments",
 "intro": ["These four problems came up again and again in the addons on this site. None of them gives you a clear error. The code runs, and simply nothing happens."],
 "body": [
  ("busy", "The menu doesn't open", [
    ("p", "A player types your command, but the chat screen is still closing. Minecraft can't show two screens at once, so it cancels your form with the reason " + C("UserBusy") + ". The solution is to try again for a few seconds:"),
    ("file", "ember_charm_bp/scripts/settings.js"),
    ("p", P("addons/smart-builder", "Smart Builder") + " uses the same idea with 10 retries, half a second apart. " + P("addons/ryzen-map-plus", "Ryzen Map+") + " tries up to 20 times."),
    ("tip", "Keep choices in a dropdown short. On a phone, a long line isn't wrapped. It's drawn over the next control. Smart Builder limits them to 32 characters.")]),
  ("settings", "Settings are gone after a restart", [
    ("p", "Variables only live as long as the world is open. " + C("setDynamicProperty") + " saves a value with the player, the world or an item. The file above stores one JSON text with all settings, and three details make it safe:"),
    ("list", ["The key starts with the addon's name, so that addons don't overwrite each other.", C("try") + " and " + C("catch") + " fall back to the defaults if the text is damaged.", C("{ ...DEFAULTS, ...saved }") + " fills in settings that didn't exist in the version the player used before."])]),
  ("copies", "An item forgets its data", [
    ("p", "When you read an item from an inventory, you get a copy. Changing the copy changes nothing in the game until you put it back:"),
    ("file", "ember_charm_bp/scripts/count.js"),
    ("p", "The last line is the one people forget. " + P("addons/ryzen-backpacks", "Ryzen Backpacks") + " depends on it, because the contents of a backpack are saved on the backpack item itself."),
    ("warn", "Saving items as text loses some details. The backpacks keep type, amount, name, lore, damage and enchantments, but not banner patterns or the pages of written books. Tell your players about limits like this.")]),
  ("cleanup", "Things stay behind in the world", [
    ("p", "If your addon places blocks, it must also find them again: after a crash, after " + C("/reload") + ", or when someone removes the addon. A list in memory is lost at exactly those moments."),
    ("p", P("addons/ryzen-dynamic-lights", "Ryzen Dynamic Lights") + " handles it in three steps:"),
    ("steps", ["It saves the position of each light it places in a dynamic property.", "Every 30 seconds, and at the start, it compares that list with the players' lights and removes what's no longer needed.", "Before the addon is removed, Prepare for Removal clears everything."]),
    ("p", "It never removes light blocks that aren't on its own list. Players use light blocks in their builds, and from the outside they look the same.")]),
 ],
 "faq": [("How much can I store in a dynamic property?", "Enough for settings and lists of positions, but it isn't meant for large files. Use getDynamicPropertyTotalByteCount() to see how much your addon stores."), ("Should settings belong to the player or the world?", "To the player if they only affect what that player sees or does. To the world if they change the game for everyone, and then only operators should edit them.")],
 "related": ["script-api", "performance", "api-versions"], "checked": VALID + " Numbers and behavior of the real addons were read from their published files.", "sources": [S_API, S_CMD]},
{
 "slug": "performance", "cat": "Testing and performance", "date": "2026-12-22", "level": "Advanced",
 "h1": "How to keep Bedrock addons fast on low-end phones",
 "title": "Optimize Minecraft Bedrock Addons for Low-End Devices",
 "meta": "Spread work over ticks, react to events instead of scanning, and set limits. With real intervals and budgets from published Bedrock addons.",
 "card": "Spread the work, scan less and set limits, with numbers from real addons.",
 "keys": "lag runJob runInterval budget tick optimization low-end android generator scan",
 "needs": ["Some practice with small event scripts"], "applies": "@minecraft/server 1.12.0 and newer for runJob",
 "intro": ["Minecraft has 50 milliseconds for each tick, and it needs most of them itself. An addon rarely feels slow because of one expensive line. It feels slow because it does something small far too often, or something big all at once."],
 "body": [
  ("jobs", "Spread big work over many ticks", [
    ("p", "Breaking 128 blocks in one tick causes a stutter. " + C("system.runJob") + " takes a generator and continues it a little on each tick:"),
    ("file", "ember_charm_bp/scripts/clear.js"),
    ("p", "Every " + C("yield") + " is a place where Minecraft may stop and continue later. That also means the world can change in between, so the code checks the block again right before it changes it."),
    ("p", P("addons/ryzen-tree-capitator", "Ryzen Tree Capitator") + " fells trees of up to 256 logs like this. " + P("addons/ryzen-vein-miner", "Ryzen Vein Miner") + " breaks one block per tick with animations on.")]),
  ("often", "Do it less often", [
    ("p", "Most things don't need 20 updates per second. These are real values from my addons:"),
    ("table", "How often they do things", ["Addon", "What", "How often"], [
      [P("addons/ryzen-miner-helmets", "Miner Helmets"), "Check who wears a lamp", "Every 2 ticks"], [P("addons/ryzen-glowing-ores", "Glowing Ores"), "Check if a player moved to a new area", "Every 5 ticks"], [P("addons/ryzen-glowing-ores", "Glowing Ores"), "Scan the same area again", "After 600 ticks"],
      [P("addons/ryzen-map-plus", "Ryzen Map+"), "Update the radar", "Every 5 ticks by default"], [P("addons/ryzen-dynamic-lights", "Dynamic Lights"), "Look for forgotten lights", "Every 600 ticks"]])]),
  ("change", "Only act when something changed", [
    ("list", ["The helmet lamp only moves its light when the player's head is in a different block.", "Ryzen Map+ doesn't send the same screen twice. It repeats it only every 60 ticks, so that it doesn't fade out.", "Glowing Ores updates at once when a block is broken, placed or blown up. The scan is only for ores nobody has touched."])]),
  ("scan", "Scan cleverly", [
    ("p", "An area of 64 × 64 × 64 blocks has 262,144 blocks. Reading them one by one is hopeless on a phone. Glowing Ores narrows it down:"),
    ("steps", ["Ask once for a whole 16 × 16 × 16 section whether it contains any ore at all, with " + C("dimension.containsBlock") + ".", "If so, ask the same for each 4 × 4 × 4 cube in it.", "Read single blocks only in the cubes that said yes."]),
    ("p", "Most sections end after the first question.")]),
  ("limit", "Set a limit for everything", [
    ("p", "Without a limit, one player with a strange idea can freeze the world. Give every loop a maximum: at most 128 blocks per vein, 40 waypoints per player, 240 particles for a selection outline. Tell the player when a limit is reached instead of stopping silently."),
    ("tip", "Offer a setting for slow devices. Update rate, particles and animations are good candidates, because they cost much and change little.")]),
  ("measure", "Measure, don't guess", [
    ("p", "If you use many entities, start with those. " + D("entities", "What they cost") + " is easy to underestimate."),
    ("p", "Test on the weakest phone you can get, with several addons active and more than one player. A fast PC hides every mistake on this page.")]),
 ],
 "faq": [("runJob or runInterval?", "runJob for one big task that ends. runInterval for something that repeats as long as the world is open."), ("Do functions cost less than scripts?", "It depends on what they do. A tick function with a few simple commands is cheap. One that searches for entities on every tick isn't.")],
 "related": ["script-patterns", "debugging", "entities"], "checked": VALID + " Intervals and limits were read from the published addons. This article contains no speed measurements.", "sources": [S_API, S_V2]},
{
 "slug": "debugging", "cat": "Testing and performance", "date": "2026-12-22", "level": "Beginner",
 "h1": "How to debug a Minecraft Bedrock addon",
 "title": "How to Debug Minecraft Bedrock Addons",
 "meta": "Find out why a Bedrock addon doesn't work: turn on the content log, validate the pack, and recognize the most common manifest, JSON and script errors.",
 "card": "The content log, a validator, and the errors they do and don't find.",
 "keys": "content log error json invalid manifest validator mct common errors script not loading",
 "needs": ["Your pack, and a new test world"], "applies": "Minecraft Creator Tools 0.23.1",
 "intro": ["Minecraft rarely tells players what's wrong with an addon. It does tell you, if you know where to look. Work from the outside in: is the pack valid, is it active, does the script start, and only then, is the code right?"],
 "body": [
  ("log", "1. Turn on the content log", [
    ("steps", ["Open Settings, then Creator.", "Turn on the content log file and the content log GUI.", "Open your world. Errors appear on the screen and in the file."]),
    ("p", "On Windows, the files are in " + C("%appdata%\\Minecraft Bedrock\\logs") + ". Read the first error first. The ones after it are often only consequences.")]),
  ("validate", "2. Run a validator", [
    ("p", "Minecraft Creator Tools checks a pack without starting the game. It runs in the browser, or on the command line with Node.js:"),
    ("code", "text", "In the folder that contains both packs", "npm install @minecraft/creator-tools\nnpx mct validate all -i . -o report"),
    ("p", "To see what it finds, I broke the example pack on purpose, one mistake at a time:"),
    ("table", "Mistakes and what the validator said", ["Mistake", "Result"], [
      ["A missing comma", "“JSON file is not JSON compliant: Expected ',' or '}' after property value in JSON at position 356 (line 12 column 7)”"], ["The same UUID in the header and a module", "“Duplicate UUID found. All UUIDs must be unique”"],
      ["The icon picture deleted", "A warning: “Link to texture is not found in this pack”"], ["A misspelled component, " + C("max_stack_sizee"), "<strong>Nothing</strong>"], ["The wrong version number in a dependency", "<strong>Nothing</strong>"]]),
    ("p", "So a clean report is a good start, but not proof that the pack works. It goes the other way too: a warning doesn't always mean that something is broken. Only a test in the game settles it.")]),
  ("common", "3. Match the symptom", [
    ("table", "Common errors", ["What you see", "Check first"], [
      ["The pack isn't in the list", C("manifest.json") + ": is it valid, and directly in the pack folder?"], ["The pack is there, but nothing from it exists", "The folder names, then the " + C("format_version") + " of the files"],
      ["Items exist, but scripts don't run", "The script version. See " + D("api-versions", "which Minecraft version it needs")], ["One item is missing", "The JSON of that file, then its identifier. Only small letters are allowed."], ["No icon or a strange name", "The names in " + C("item_texture.json") + " and the " + C(".lang") + " file"],
      ["An error about privileges", "Code in a before event that changes the world. Move it into " + C("system.run") + "."], ["“Cannot read property … of undefined”", "A player who left, or a block in an area that isn't loaded"]])]),
  ("print", "4. Follow the code", [
    ("p", C("console.warn") + " writes to the content log. Use it to find the last place that still works:"),
    ("code", "js", "Name the addon in every message", 'console.warn("[EmberCharm] component registered");\n\ntry {\n  openSettings(player);\n} catch (error) {\n  console.error(`[EmberCharm] settings failed: ${error?.stack ?? error}`);\n}'),
    ("p", "After changing a script, run " + C("/reload") + " in the world instead of leaving it. New items, blocks and textures still need the world to be opened again.")]),
  ("half", "5. Make it smaller", [
    ("p", "If you still don't know, copy the pack and delete half of it. If the error stays, it's in the other half. Repeat until one file is left. It feels slow, but it always ends.")]),
 ],
 "faq": [("It works for me, but not for others. Why?", "Often they have an older Minecraft version, other addons, or only one of the two packs. Ask for those three things in every bug report."), ("Can I see the content log on a phone?", "You can turn on the on-screen log there too. Reading the log file is much easier on a PC.")],
 "related": ["api-versions", "behavior-packs", "script-api"], "checked": "Checked in December 2026. The validator results are from real runs on the example pack. The symptom table is based on Microsoft's documentation and on the code of the addons here. Menu names can differ between versions.", "sources": [S_MCT, S_WIN, S_MANIFEST]},
]

# Development articles that explain something about a project: slug -> [(article, what it shows)]
FOR_PROJECT = {
  "better-minimap": [("script-api", "how a script gets a map on the screen")],
  "custom-swords": [("custom-item", "how one component runs all 20 swords")],
  "ryzen-backpacks": [("script-patterns", "how a backpack remembers its contents")],
  "ryzen-dynamic-lights": [("script-patterns", "how forgotten lights are cleaned up"), ("script-api", "why the light is made of blocks")],
  "ryzen-glowing-ores": [("performance", "how it finds ores without lag")],
  "ryzen-hud-plus": [("script-api", "what a script can't read")],
  "ryzen-map-plus": [("performance", "how the radar saves work"), ("script-api", "how the radar gets on the screen")],
  "ryzen-miner-helmets": [("resource-packs", "how a worn helmet gets its look")],
  "ryzen-tree-capitator": [("performance", "how 256 logs fall without a stutter")],
  "ryzen-vein-miner": [("script-api", "how its command works without cheats"), ("api-versions", "how its minimum version is worked out")],
  "smart-builder": [("script-patterns", "why its menus always open")],
  "smart-storage-remastered": [("entities", "where a chest keeps 1,024 slots")],
}
