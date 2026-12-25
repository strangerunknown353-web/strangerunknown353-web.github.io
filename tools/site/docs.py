"""
Documentation for each project page: one entry per slug in projects.py.

Every fact here comes from the creator's MCPEDL description or from the files
in the newest download (manifest, recipes, commands, changelog). Leave a key
out when the information isn't known: the page skips that section.

  who      who it is for and why (1-2 sentences)
  usage    blocks: ("p", html) | ("ol"/"ul", heading, [html]) | ("table", heading, [columns], [[html]])
  images   (file in images/gallery/, "shot" or "art", caption)   shot = real in-game screenshot
  min/api  minimum version and Script API modules declared in the newest file
  mc_note  only when the MCPEDL text and the file disagree
  multi    multiplayer notes published by the creator
  limits   known limitations     fixes  (problem, what to do)
  history  (date the file was published on MCPEDL, version, what changed or "")
  files    (file name, size, what it is)
  related  slugs, most relevant first
"""
C = lambda s: f"<code>{s}</code>"

# Added to the troubleshooting list of every addon
BOTH_PACKS = ("Nothing happens in the world", "Check that {packs} on that world, and that Minecraft is at least the version listed under Compatibility.")

DOCS = {
"smart-builder": {
  "who": "It's for players who plan large builds, in Survival or Creative, and want to place walls, shapes and whole buildings without setting every block by hand.",
  "usage": [
    ("ol", "Your first build", [
      "Craft the Smart Wand, or take it from the Equipment tab in Creative.",
      "Use the wand on a block to set Position 1, then on another block to set Position 2. A particle outline shows the area.",
      "Open the menu and choose an operation, shape or structure.",
      "Check the size, block count and materials on the confirm screen, then tap Build.",
      "In Survival, keep the materials in your inventory or the material depot. If they run out, the build pauses until you add more."]),
    ("table", "Items and recipes", ["Item", "Recipe", "What it does"], [
      ["Smart Wand", "1 diamond and 2 blaze rods, diagonal", "Selects areas and opens the building menu"],
      ["Build Wand", "2 sticks and 2 of a material, diagonal (cobblestone, iron or diamond)", "Extends the surface you point at"],
      ["Building Planner", "Book and brick", "Places whole shapes"],
      ["Smart Builder Guide", "Book and blaze rod", "Explains every tool in the game"]])],
  "images": [("smart-builder-1", "shot", "A building in the game, with the Smart Wand in hand."),
             ("smart-builder-2", "shot", "The confirm screen for a spiral: size, block count and materials before anything is placed."),
             ("smart-builder-3", "shot", "Selecting an area. The particle outline shows where the build will go."),
             ("smart-builder-4", "art", "What was added in version 3.0.")],
  "min": "1.21.90", "api": "@minecraft/server 2.0.0, @minecraft/server-ui 2.0.0",
  "mc_note": "The Legacy file is for older versions. It says 1.21.0, but its menus need 1.21.20.",
  "limits": ["Container contents and sign text aren't kept by copy or blueprint operations.",
             "The clipboard lasts for the current session. Save a blueprint to keep a structure.",
             "Builds don't continue after a world restart, and undo history is cleared on reload.",
             "Unloaded areas can't be force-loaded, so a build waits until the area is loaded.",
             "Clearing an area doesn't drop the blocks, and undo doesn't refund materials.",
             "Area protection only limits Smart Builder. Players can still break blocks by hand."],
  "fixes": [("The addon won't load on an older Minecraft version", "Use the Legacy file. The main file needs 1.21.90 or newer, the Legacy file 1.21.20."),
            ("A build has stopped", "In Survival it's usually out of materials: add more to the depot. It also waits when part of the area isn't loaded, so stay nearby."),
            ("“This operation is too large”", "The selection is over the world's block limit. Build it in smaller parts, or change the operation limits in the settings.")],
  "history": [("2026-12-18", "3.1.0", ""), ("2026-12-06", "3.0.0", "New shapes, patterns and structures, new brushes and a measuring tape. First release with a separate Legacy file."),
              ("2026-11-25", "2.2.1", "Fixed blocked house doorways. The 2.2 update rebuilt the Smart Structures and improved undo and paste."), ("2026-10-15", "First release", "")],
  "files": [("Smart_Builder_v3.1.0.mcaddon", "685 KB", "Both packs, for Minecraft 1.21.90 and newer"), ("Smart_Builder_Legacy_v3.1.0.mcaddon", "685 KB", "Both packs, for Minecraft 1.21.20 and newer")],
  "related": ["smart-rail-builder", "smart-storage-remastered", "smart-miner"]},

"java-craft": {
  "who": "It's for players who prefer Java Edition's timed combat and inventory controls, but play on Bedrock.",
  "usage": [
    ("ul", "How combat changes", [
      "Wait until the attack indicator is full for full damage. Swinging early deals less.",
      "Attack while falling after a jump for a critical hit.",
      "A fully charged sword swing on the ground, without sprinting, also hits enemies next to your target.",
      "Raise a shield by sneaking or holding use. It blocks attacks from the front only.",
      "An axe hit disables a shield for 5 seconds."]),
    ("table", "Controls", ["Action", "Result"], [
      ["Use the Java Craft Settings item", "Opens the settings and the in-game guide"],
      ["Sneak and use the item", "Opens the Java-style inventory"],
      ["Use the item on a container", "Opens that container in the Java-style screen"],
      [C("/scriptevent javacraft:tech"), "For admins: shows timing or signal details of the redstone part you look at"]]),
    ("p", "Lost the item? Craft another with one book and one redstone.")],
  "images": [("java-craft-1", "shot", "The settings menu in the game, version 1.0.1."), ("java-craft-2", "art", "An overview of the main features.")],
  "min": "1.21.0", "api": "@minecraft/server 1.11.0, @minecraft/server-ui 1.1.0",
  "limits": ["Some Java mechanics are simulated, partly supported or missing because of Bedrock's scripting limits.",
             "Skeletons strafe like in Java only when experimental features are on.",
             "Redstone and world generation stay the same as in normal Bedrock."],
  "fixes": [("It feels slow on my device", "Turn on Low-End Mode or choose the Performance preset, then lower the particle and sound limits under Performance."),
            ("It clashes with another addon", "Choose the Maximum Compatibility preset, then switch off single features until the clash stops.")],
  "history": [("2026-12-10", "1.0.1", "First release on MCPEDL.")],
  "files": [("Java_Craft.mcaddon", "570 KB", "Behavior pack and resource pack")],
  "related": ["custom-swords", "health-bar", "ryzen-hud-plus"]},

"smart-miner": {
  "who": "It's for Survival players who want mining to grow from better hand tools into scanners, machines and drones.",
  "usage": [
    ("ol", "Getting started", [
      "Craft the Smart Miner Guide first. It covers every tool, machine and recipe.",
      "Craft a Smart Pickaxe and use it to open its settings, where you choose the mining mode.",
      "Craft an Ore Scanner, then sneak and use it to choose a scan mode.",
      "Move on to machines, which need fuel, and then drones."]),
    ("table", "First recipes", ["Item", "Recipe"], [
      ["Smart Miner Guide", "1 book in the middle, 4 paper around it"],
      ["Smart Pickaxe", "1 diamond pickaxe in the middle, 4 redstone around it"],
      ["Mining Hammer", "3 iron ingots on top; iron, diamond, iron in the middle; a stick below"],
      ["Excavator", "Like the hammer, but leave the top middle slot empty"],
      ["Ore Scanner", "Amethyst shard on top; iron, redstone, iron in the middle; iron below"]])],
  "images": [("smart-miner-1", "art", "The mining tools and what each one does."), ("smart-miner-2", "art", "The machines."),
             ("smart-miner-3", "art", "The three drone tiers and their nine modes."), ("smart-miner-4", "art", "The five new ores.")],
  "min": "1.21.60", "api": "@minecraft/server 1.17.0, @minecraft/server-ui 1.3.0",
  "multi": "Tool settings are saved per player. The creator lists Windows, Android, iOS, consoles and servers that support addons.",
  "limits": ["Items have no icons without the Smart Miner Resources pack.", "Machines stop when they run out of fuel."],
  "fixes": [("Items have no icons or names", "Turn on the Smart Miner Resources resource pack for the world."),
            ("I can't find the new ores", "Ruby, Sapphire, Titanium, Platinum and Mythril generate underground in the Overworld. Explore areas you haven't visited since adding the addon.")],
  "history": [("2026-11-15", "1.4.0", "The only file on MCPEDL. The pictures above were made for version 1.3.0.")],
  "files": [("Smart_Miner_Final.mcaddon", "499 KB", "Behavior pack and resource pack")],
  "related": ["ryzen-vein-miner", "ryzen-glowing-ores", "smart-storage-remastered"]},

"smart-storage-remastered": {
  "who": "It's for long-running Survival worlds where ordinary chests have become hard to search and sort.",
  "usage": [
    ("ol", "Build your first network", [
      "Craft a Smart Chest and place it. Use it to deposit, withdraw and search.",
      "Craft a Storage Controller and connect your storage blocks to it.",
      "Search the whole network from the controller, or carry a Wireless Storage Terminal.",
      "Add importers, exporters and pipes to move items by themselves."]),
    ("ul", "Count an item with a Storage Monitor", [
      "Place the monitor against a chest or drawer to count what's inside, or against a Storage Controller to count the whole network.",
      "Tap it with an item in your hand to track that item. The number floats above the monitor, with the latest change in green or red.",
      "Tap it with an empty hand to read the count in chat. Sneak and tap with an empty hand to clear it."]),
    ("table", "Key recipes", ["Block or item", "Recipe"], [
      ["Smart Storage Guide", "Paper, book and redstone in one column"],
      ["Smart Chest (108 slots)", "1 chest in the middle, 7 iron ingots around it, redstone in the top middle"],
      ["Reinforced (216)", "Smart Chest with 4 obsidian, 2 diamonds and 2 iron ingots"],
      ["Advanced (384)", "Reinforced Smart Chest with 4 copper and 4 gold ingots"],
      ["Diamond (640)", "Advanced Smart Chest with 4 diamonds"],
      ["Netherite (1,024)", "Diamond Smart Chest with 4 obsidian and 4 netherite ingots"],
      ["Storage Controller", "Smart Chest with 4 iron ingots, 2 redstone, an ender pearl and a diamond"],
      ["Wireless Storage Terminal", "Diamond with 4 iron ingots, 3 redstone and an eye of ender"],
      ["Storage Monitor", "Comparator with 5 iron ingots around it and a glass pane above"]])],
  "images": [("smart-storage-remastered-1", "shot", "A Netherite Smart Chest open in the game: 36 of 1,024 slots used. Version 1.16.2, before the redesign."),
             ("smart-storage-remastered-2", "shot", "A row of storage blocks in version 1.16.2. They look different since version 2."),
             ("smart-storage-remastered-3", "shot", "The same row with two more blocks on top, also version 1.16.2."),
             ("smart-storage-remastered-4", "art", "What's new in version 2: textures, 3D models, sounds, the Storage Monitor and Quick Stack."),
             ("smart-storage-remastered-5", "art", "All blocks and items in their new look.")],
  "mc_note": "The text on MCPEDL still describes version 1.16.2 for Minecraft 1.21.0. The newest file needs 1.21.100.",
  "min": "1.21.100", "api": "@minecraft/server 2.0.0, @minecraft/server-ui 2.0.0",
  "multi": "Containers can be public, private, shared with trusted players or controlled by the network.",
  "limits": ["Drawers are for plain items. Enchanted or filled items belong in a Smart Chest.",
             "Upgrade modules replace each other: a higher tier hands the lower one back."],
  "fixes": [("I'm updating from version 1", "Version 2 replaces the old packs. Make a copy of your world first, then check that both packs show 2.4.0. Your Minecraft has to be 1.21.100 or newer."),
            ("A container is out of reach", "It's too far away and not loaded. Walk closer."),
            ("The menus don't open", "Check that both packs are active. The current file only asks for stable script modules, but some of the creator's pictures mention Beta APIs. If nothing else helps, try turning Beta APIs on under Experiments in a copy of your world."),
            ("The terminal can't find an item", "It only sees storage connected to your network and that you're allowed to use. Check the connection and the access mode.")],
  "history": [("2026-12-24", "2.4.0", "New Storage Monitor and Quick Stack. All textures redrawn, 3D models for pipes, drawers and chests, sounds and particle effects. Backpacks are worn on your back and protect you. Available in 7 languages. Other addons can read and fill public storage."), ("2026-10-31", "1.16.2", "First release.")],
  "files": [("SmartStorage_v2.4.0.mcaddon", "724 KB", "Both packs. This is the one you need"), ("SmartStorage_BP_v2.4.0.mcpack", "393 KB", "Only the behavior pack"),
            ("SmartStorage_RP_v2.4.0.mcpack", "318 KB", "Only the resource pack")],
  "related": ["ryzen-backpacks", "smart-miner", "smart-builder"]},

"smart-rail-builder": {
  "who": "It's for players connecting far-apart bases, farms or villages by minecart.",
  "usage": [
    ("ol", "Build a railway", [
      "Stand where the track should start and face the way it should go.",
      "Crouch and use a rail to open the builder.",
      "Choose the rail type, the mode and the length.",
      "For a bridge, set the height and pick a block from your inventory. For a tunnel, set the depth.",
      "Check the summary and start. The build is refused if you're short of materials."]),
    ("table", "Which mode to use", ["Mode", "Best for", "Limit"], [
      ["Normal", "Flat ground and gentle slopes", "Not for wide open water"],
      ["Bridge", "Valleys, gaps and water", "Up to 16 blocks high"],
      ["Underground", "Hills, and crossing beneath water", "Up to 20 blocks deep"]]),
    ("p", "Version 2.0 has a settings screen with a default length and a quick repeat option, which skips the confirm screen when you repeat your last build.")],
  "images": [("smart-rail-builder-1", "art", "An illustration of the builder menu and a straight railway."), ("smart-rail-builder-2", "art", "How the material check works.")],
  "mc_note": "The file itself says 1.26.0, but its scripts need a version that arrived with 1.26.30.",
  "min": "1.26.30", "api": "@minecraft/server 2.8.0, @minecraft/server-ui 2.1.0",
  "multi": "Settings, build jobs and cancelling are separate for each player.",
  "limits": ["Bridges stop at 16 blocks high and tunnels at 20 blocks deep.",
             "Minecraft's own rail rules can change how tracks connect at crossings. Try important routes in a copy of your world first."],
  "fixes": [("The menu opens every time I place a rail", "That was version 1. Since version 2.0 it only opens while you crouch, so you can place rails by hand as usual."),
            ("“This crossing has too much open water”", "Use Bridge mode to go over the water, or Underground mode to go beneath it."),
            ("“The tunnel would open into a cave”", "There's no solid floor for the rails at that depth. Try another depth or starting point."),
            ("No bridge materials are listed", "Carry solid blocks such as cobblestone, stone or wood. The builder lists what's in your inventory.")],
  "history": [("2026-10-11", "2.0.0", "Settings screen, cave filling, bridge guard rails and quick repeat."), ("2026-09-15", "1.0.0", "First release.")],
  "files": [("SmartRailBuilder-v2_0_0.mcaddon", "346 KB", "Behavior pack and resource pack")],
  "related": ["smart-builder", "ryzen-map-plus", "smart-miner"]},

"ryzen-dynamic-lights": {
  "who": "It's for players who explore a lot and want both light and a free hand, with commands and settings to fine-tune it.",
  "usage": [
    ("p", "Hold a torch, lantern or other light source and it lights your way. Craft the Settings item to open the menu."),
    ("table", "Commands", ["Command", "What it does"], [
      [C("/ryzen:lefthand"), "Moves a torch or other light to your left hand. Run it again to put it away."],
      [C("/ryzen:mylight"), "Turns your own light off or on without affecting anyone else"]]),
    ("table", "Miner Helmets", ["Helmet", "Recipe", "Light level"], [
      ["Copper", "Helmet shape in copper ingots, with a torch in the center", "8"],
      ["Iron", "Iron helmet and torch", "10"], ["Gold", "Golden helmet and torch", "12"],
      ["Diamond", "Diamond helmet and torch", "14"], ["Netherite", "Netherite helmet and torch", "15, the highest in Minecraft"]]),
    ("p", "Settings item: one lantern in the middle with four redstone around it.")],
  "images": [("ryzen-dynamic-lights-1", "art", "Helmet recipes: any vanilla helmet of that tier plus a torch."), ("ryzen-dynamic-lights-2", "art", "Recipes for the Copper Miner Helmet and the Settings item."),
             ("ryzen-dynamic-lights-3", "art", "Supported light sources and their light levels.")],
  "min": "1.26.30", "api": "@minecraft/server 2.8.0, @minecraft/server-ui 2.0.0",
  "multi": "Each player's light is tracked separately.",
  "limits": ["The light is simulated with light blocks, because Bedrock has no built-in dynamic lighting for addons.",
             "Flowing water is never lit. Still water is, and is put back when you move on.",
             "Renamed items can't be moved to the left hand by the command.",
             "It may clash with addons that change light sources, helmets or light blocks.",
             "Don't use it together with Ryzen Miner Helmets. Both contain Iron, Gold, Diamond and Netherite helmets with the same item names."],
  "fixes": [("Switching items feels slow, or the server is busy", "Change Update Rate under Gameplay Settings. Performance is meant for older devices and busy servers."),
            ("Light blocks stay behind", "Update to version 2, which fixed lights left behind while walking. Before you remove the addon, use Prepare for Removal in the menu."),
            ("Strange behavior after an update", "Use the behavior pack and resource pack from the same release.")],
  "history": [("2026-10-25", "2.0.1", "Fixed the left-hand command and added new helmet textures. Version 2 added left-hand torches, glowing dropped items, burning mobs, underwater light and a personal on/off switch, and fixed ghost lights."),
              ("2026-08-13", "First release", "")],
  "files": [("Ryzen_Dynamic_Lights_v2.mcaddon", "71 KB", "Behavior pack and resource pack")],
  "related": ["ryzen-miner-helmets", "ryzen-glowing-ores", "smart-miner"]},

"ryzen-glowing-ores": {
  "who": "It's for players who find ores hard to see in dark caves but don't want x-ray: ore buried in stone stays dark.",
  "usage": [
    ("p", f"Type {C('/ores')} to open the menu. Everything is set there."),
    ("table", "What you can change", ["Setting", "Options"], [
      ["Ore light", "On or off, brightness 1 to 15 (default 5)"], ["Rare ores", "0 to 4 extra brightness for diamond, emerald and ancient debris"],
      ["Scan range", "Near, normal or far"], ["Ores", "Switch each ore on or off, including ores from other addons"],
      ["Alerts and sparkles", "Rare ore alert, alert sound and sparkles"]])],
  "images": [("ryzen-glowing-ores-1", "art", "The 19 supported ore types."), ("ryzen-glowing-ores-2", "art", "The idea behind the addon: the same ores without and with light.")],
  "min": "1.21.100", "api": "@minecraft/server 2.1.0, @minecraft/server-ui 2.0.0",
  "mc_note": "The MCPEDL text was written for version 1 and says 1.26.20 or newer.",
  "multi": "On shared worlds, only operators can change the settings.",
  "limits": ["Two ores that share one open air pocket share one light.",
             "The old chat commands for toggling ores were removed in version 4. Use the menu instead."],
  "fixes": [("Ores only light up when I'm close", f"Open {C('/ores')} and set Scan range to far. Version 4 also reacts at once when you break or uncover a block, so update if you use an older one."),
            ("The light is too weak on my phone", f"Open {C('/ores')} and raise Brightness. 14 is as bright as a torch."),
            ("Lights remain after removing the addon", f"Turn Ore light off in {C('/ores')} before you remove the behavior pack, so the lights are cleaned up."),
            ("Outlines look wrong with Vibrant Visuals", "Use the separate Vibrant Visuals resource pack from the same release.")],
  "history": [("2026-10-20", "4.1", "Brighter default light, one menu for all settings, and a separate resource pack for Vibrant Visuals."), ("2026-10-08", "3", ""), ("2026-08-15", "Updated files", ""), ("2026-07-23", "1.0.0", "First stable release.")],
  "files": [("Ryzen_Glowing_Ores_v4.1.mcaddon", "41 KB", "Behavior pack and the normal resource pack"), ("Ryzen_Glowing_Ores_v4.1_RP_VibrantVisuals.mcpack", "", "Resource pack for Vibrant Visuals, used instead of the normal one")],
  "related": ["ryzen-vein-miner", "smart-miner", "ryzen-dynamic-lights"]},

"better-minimap": {
  "who": "It's for players who want to see what's around them, find their way home and spot mobs before the mobs spot them.",
  "usage": [
    ("p", "The minimap appears in the top right corner as soon as both packs are active. For the settings, craft the Minimap Settings item from 1 paper and 1 stick, or run " + C("/betterminimap:menu") + "."),
    ("ul", "Reading the map", [
      "The white arrow is you. The map turns with you, and the red N shows where north is. If you prefer a map that doesn't turn, set Map Mode to Fixed North.",
      "Red dots are hostile mobs. Neutral and passive mobs are off at first and can be turned on.",
      "Dark areas are places you haven't been near yet. You can turn this off under Map Settings, Fog of War.",
      "Sneak and the map is drawn twice as large."]),
    ("ol", "Mark a place and find it again", [
      "Stand at the place, open the menu and choose Add Waypoint.", "Give it a name, an icon and a color.",
      "To go back, open Waypoints, choose the place and press Navigate. A gold arrow on the rim shows the direction."]),
    ("table", "Commands", ["Command", "What it does"], [
      [C("/betterminimap:menu"), "Opens the settings"], [C("/betterminimap:fullmap"), "Opens or closes the full map"], [C("/betterminimap:addwaypoint"), "Saves your position. You can add a name"],
      [C("/betterminimap:waypoints"), "Opens your waypoints"], [C("/betterminimap:zoom"), "Zooms with " + C("in") + " or " + C("out")], [C("/betterminimap:mode"), "Switches between turning map and fixed north"],
      [C("/betterminimap:toggle"), "Shows or hides the minimap"], [C("/betterminimap:performance"), "Operators only: " + C("auto") + ", " + C("high_quality") + ", " + C("balanced") + ", " + C("performance") + " or " + C("low_end")]]),
    ("p", "The commands work without cheats.")],
  "images": [("better-minimap-1", "shot", "The map near a village. The red house icon is a waypoint, the small red dots are hostile mobs."),
             ("better-minimap-2", "shot", "The Minimap Settings item in hand, with the information panel under the map."),
             ("better-minimap-3", "shot", "Forest, sand and stone in their own colors, with the information panel turned off."),
             ("better-minimap-4", "art", "The five themes."), ("better-minimap-5", "art", "An overview of the main features.")],
  "min": "1.21.120", "api": "@minecraft/server 2.3.0, @minecraft/server-ui 2.0.0",
  "multi": "Every player has their own map, settings and waypoints, up to 64 waypoints each. Performance settings apply to the whole world, so only operators can change them.",
  "limits": ["In the Overworld and the End it shows the surface, so it doesn't help inside caves.",
             "Structures are marked only after the addon has seen typical blocks or mobs, such as a village bell. It never shows desert or jungle temples, strongholds, ancient cities or shipwrecks.",
             "There's no automatic marker where you died."],
  "fixes": [("The map is slow or the game stutters", "Leave Performance on Auto, or let an operator set it to Low End. Turning off mob markers and choosing a smaller size also helps."),
            ("Two maps or texts overlap", "Another addon is using the same part of the screen. Move the map to another corner, or use only one HUD addon."),
            ("New areas stay empty for a moment", "The map reads the blocks bit by bit so that the game stays smooth. It fills in as you stay nearby.")],
  "history": [("2026-12-20", "First release", "")],
  "files": [("BetterMinimap-1_0_0.mcaddon", "531 KB", "Both packs. This is the one you need"), ("BetterMinimap-1_0_0-Behavior.mcpack", "179 KB", "Only the behavior pack"),
            ("BetterMinimap-1_0_0-Resource.mcpack", "347 KB", "Only the resource pack")],
  "related": ["ryzen-map-plus", "wayfinder-hud-plus", "ryzen-hud-plus"]},
"ryzen-map-plus": {
  "who": "It's for explorers who want to find their way home, back to a village or back to dropped items.",
  "usage": [
    ("p", f"You get a RyzenMap+ Compass when you join. Use it, or run {C('/ryzenmap:menu')}, to open the menu."),
    ("ul", "Reading the radar", ["Your arrow is in the middle and N marks north.", "Each waypoint is a dot in its own color.", "The red X is where you last died.",
      "A dot with a ring is farther away than the radar reaches. Walk toward it."]),
    ("table", "Radar range", ["Zoom", "Reach"], [["Close", "32 blocks"], ["Medium", "64 blocks"], ["Far", "128 blocks"]]),
    ("p", "Under the radar you can show up to 13 lines, such as coordinates, biome, clock, weather, speed and nearest waypoints. Each one can be switched on or off.")],
  "min": "1.26.20", "api": "@minecraft/server 2.7.0, @minecraft/server-ui 2.0.0",
  "multi": "Every player has their own display, settings and waypoints.",
  "limits": ["The radar shows directions and waypoints, not terrain. For that there's <a href=\"better-minimap.html\">Better Minimap</a>."],
  "fixes": [("The radar flickers", "Another addon or map is using on-screen titles. Switch to Compatibility style, which shows a short HUD in the action bar instead."),
            ("It uses too much battery", "Choose a slower Update Rate in the settings."),
            ("I want to remove it", f"An operator runs {C('/ryzenmap:uninstall')}, then you save, quit and remove both packs. Nothing stays on screen.")],
  "history": [("2026-10-13", "2.0", "Added the round radar and a choice of information lines."), ("2026-07-05", "First release", "")],
  "files": [("RyzenMapPlus_v2.0.mcaddon", "208 KB", "Behavior pack and resource pack")],
  "related": ["better-minimap", "wayfinder-hud-plus", "ryzen-hud-plus"]},

"ryzen-backpacks": {
  "who": "It's for players who want extra carrying space without learning a storage system.",
  "usage": [
    ("ol", "Using a backpack", ["Hold the backpack and use it. A list of every slot opens.", "Tap a filled slot to take that item.", "Tap “Store Item” to put something in the first open slot."]),
    ("p", "Every recipe has the frame material in the four corners, string on the four sides and the core in the middle."),
    ("table", "Tiers and materials", ["Backpack", "Slots", "Frame (4)", "Core (1)"], [
      ["Leather", "9", "Leather", "Chest"], ["Copper", "12", "Copper ingot", "Chest"], ["Iron", "15", "Iron ingot", "Chest"], ["Gold", "18", "Gold ingot", "Chest"],
      ["Farmer", "20", "Iron ingot", "Hay bale"], ["Explorer", "22", "Iron ingot", "Compass"], ["Miner", "24", "Iron ingot", "Lantern"], ["Builder", "27", "Iron ingot", "Bricks"],
      ["Diamond", "30", "Diamond", "Chest"], ["Netherite", "36", "Netherite ingot", "Chest"], ["End", "45", "Ender pearl", "Ender chest"], ["Magic", "54", "Amethyst shard", "Block of amethyst"]])],
  "images": [("ryzen-backpacks-1", "art", "All 12 tiers with their slot counts."), ("ryzen-backpacks-2", "art", "Crafting recipes for every tier.")],
  "min": "1.26.30", "api": "@minecraft/server 2.8.0, @minecraft/server-ui 2.1.0",
  "mc_note": "The MCPEDL text says 1.21.80 and the file 1.26.0, but its scripts need a version that arrived with 1.26.30.",
  "multi": "Contents are stored on the backpack itself, so they stay inside when it's dropped or traded.",
  "limits": ["It opens a tap list, not a chest screen. Bedrock can't open a chest screen from a held item.",
             "Banner patterns and written book contents may not survive being stored.",
             "It doesn't include wearing, colors, sorting, search, locking or tier upgrades. That's on purpose."],
  "fixes": [("The backpack doesn't open", "Hold it in your hand and use it in the air. Check that both packs are active.")],
  "history": [("2026-09-27", "2", ""), ("2026-07-10", "First release", "")],
  "files": [("RyzenBackpackV2.mcaddon", "4.5 MB", "Behavior pack and resource pack")],
  "related": ["smart-storage-remastered", "smart-miner", "ryzen-miner-helmets"]},

"ryzen-hud-plus": {
  "who": "It's for players who want coordinates, durability and effects on screen without opening menus.",
  "usage": [
    ("p", f"Run {C('/ryzenhud:settings')}, or sneak and use a compass, to open the settings."),
    ("table", "What it can show", ["Group", "Elements"], [
      ["Position", "Coordinates, altitude, compass direction, speed"], ["World", "Biome, weather, game clock, day or night"],
      ["You", "Health, hunger, experience, active effects"], ["Gear", "Armor durability, tool durability"], ["Other", "Real-world time, approximate tick rate"]]),
    ("p", "You can switch each element on or off, change the order, pick a palette for bright or dark scenes, and choose compact or detailed text.")],
  "images": [("ryzen-hud-plus-1", "art", "A concept preview of the detailed layout, not a screenshot."), ("ryzen-hud-plus-2", "art", "A concept preview of the settings menu.")],
  "min": "1.26.30", "api": "@minecraft/server 2.7.0, @minecraft/server-ui 2.1.0",
  "mc_note": "The MCPEDL text says 1.26.20 or later, but the newest file asks for 1.26.30.",
  "multi": "Every player sets up their own view.",
  "limits": ["There's no FPS, ping or memory display, because Bedrock's scripting API doesn't provide them.",
             "The tick rate is an estimate, not the server's real TPS.",
             "Real-world time comes from the host's device or the server, not from each player's own clock."],
  "fixes": [("The real-world time is wrong", "You're seeing the clock of the player or server hosting the world. Turn that line off if it doesn't help you."),
            ("The text is hard to read", "Switch the color palette in the settings: one is made for bright scenes and one for dark.")],
  "history": [("2026-09-25", "1.1.1", "The only file on MCPEDL.")],
  "files": [("RyzenHUD_Plus.mcaddon", "63 KB", "Behavior pack and resource pack")],
  "related": ["ryzen-map-plus", "wayfinder-hud-plus", "health-bar"]},

"custom-swords": {
  "who": "It's for players who want combat with abilities to learn, not just a stronger diamond sword.",
  "usage": [
    ("p", "Hold a sword and use it to cast its power. Tap crouch to switch between the powers of that sword. The Custom Swords Guide, crafted from a book and a stick, explains them in the game."),
    ("table", "All 20 swords", ["Sword", "Rarity", "Main materials"], [
      ["Ember Blade", "Uncommon", "2 copper ingots, blaze rod"], ["Frost Sword", "Rare", "Packed ice, diamond, stick"], ["Wind Sword", "Rare", "2 phantom membranes, breeze rod"],
      ["Nature Sword", "Rare", "Moss block, emerald, oak log"], ["Poison Sword", "Rare", "Pufferfish, 2 fermented spider eyes, iron ingot, cactus"], ["Soul Sword", "Rare", "Soul lantern, 2 soul sand, diamond, bone"],
      ["Inferno Sword", "Epic", "Magma cream, diamond, blaze rod"], ["Earth Sword", "Epic", "Diamond, 2 deepslate, emerald, stick below"], ["Ocean Sword", "Epic", "Prismarine shard, heart of the sea, prismarine crystals"],
      ["Shadow Sword", "Epic", "Echo shard, obsidian, amethyst shard"], ["Crystal Sword", "Epic", "3 amethyst shards, diamond, quartz"], ["Gravity Sword", "Epic", "Ancient debris, 2 obsidian, shulker shell, iron block"],
      ["Storm Sword", "Epic", "2 phantom membranes, breeze rod, lightning rod, copper block"], ["Blood Sword", "Epic", "Fermented spider eye, 2 redstone blocks, diamond, crimson stem"],
      ["Thunder Sword", "Legendary", "Lightning rod, 2 copper ingots, netherite ingot, blaze rod"], ["Void Sword", "Legendary", "Dragon's breath, 2 eyes of ender, netherite ingot, end rod"],
      ["Solar Sword", "Legendary", "Nether star, 2 glowstone, gold ingot, blaze rod"], ["Echo Sword", "Legendary", "2 echo shards, sculk catalyst, echo shard on top, netherite ingot"],
      ["Time Sword", "Mythic", "Clock, 2 echo shards, totem of undying, gold block"], ["Dragon Sword", "Mythic", "3 dragon's breath, dragon head, netherite ingot"]]),
    ("p", "The recipe pictures below show where each item goes in the crafting grid.")],
  "images": [("custom-swords-1", "art", "Recipes for the first ten swords."), ("custom-swords-2", "art", "Recipes for the other ten swords and the guide.")],
  "min": "1.21.120", "api": "@minecraft/server 2.0.0, @minecraft/server-ui 2.0.0",
  "limits": ["Swords have different cooldowns, so you can't cast one power after another."],
  "fixes": [("The swords have no textures", "Turn on the Custom Swords resource pack, or install the .mcaddon file, which contains both packs."),
            ("Only one power works", "Tap crouch while holding the sword to switch to the next power.")],
  "history": [("2026-12-15", "2.0.0", "Now 20 swords. New: Soul, Blood, Echo and Dragon."), ("2026-09-25", "First release", "16 swords.")],
  "files": [("CustomSwords-v2.0.0.mcaddon", "265 KB", "Behavior pack and resource pack")],
  "related": ["java-craft", "health-bar", "ryzen-hud-plus"]},

"wayfinder-hud-plus": {
  "who": "It's for players who like typing quick commands and want full control over what the HUD shows.",
  "usage": [
    ("p", f"Start with a preset: {C('/wayfinder:preset')} followed by minimal, explorer, survival, navigator or full. Fine-tune it with {C('/wayfinder:settings')}."),
    ("table", "Commands", ["Command", "What it does"], [
      [C("/wayfinder:map"), "Shows or hides your HUD"], [C("/wayfinder:sethome") + " and " + C("/wayfinder:home"), "Saves your home, then tells you how far it is and in which direction"],
      [C("/wayfinder:waypoint"), "Opens the waypoint menu"], [C("/wayfinder:target"), "Puts home, a waypoint or your last death on the HUD"],
      [C("/wayfinder:deaths"), "Lists your last 5 death locations"], [C("/wayfinder:radardistance"), "Sets how far the player radar reaches"], [C("/wayfinder:reset"), "Clears your own data"]])],
  "images": [("wayfinder-hud-plus-1", "shot", "Wayfinder in a badlands biome, showing coordinates and facing direction on the right.")],
  "min": "1.26.30", "api": "@minecraft/server 2.8.0, @minecraft/server-ui 2.1.0",
  "mc_note": "The MCPEDL text and the picture show an earlier version. This page describes the file published in August 2026.",
  "packs": "Behavior pack only",
  "multi": "Settings, home, deaths and waypoints are separate for each player. The radar shows nearby players in your dimension.",
  "limits": ["The current version is a text HUD. It doesn't draw terrain.", "Nether coordinates for portals are estimates, not guaranteed locations."],
  "fixes": [("I can't see a minimap", "This addon has no minimap. The current version shows text and directions. For a round map of the terrain, use <a href=\"better-minimap.html\">Better Minimap</a>."),
            ("The HUD disappeared", f"Run {C('/wayfinder:map')} to show it again."), ("There's too much on screen", f"Use {C('/wayfinder:preset minimal')}, which keeps coordinates, direction and the active waypoint.")],
  "history": [("2026-08-20", "1.6.0", "The updates up to this version added waypoints, death tracking, Nether conversion, a player radar and presets."), ("2026-07-03", "First release", "")],
  "files": [("Wayfinder HUD.mcaddon", "72 KB", "Behavior pack")],
  "related": ["better-minimap", "ryzen-map-plus", "ryzen-hud-plus"]},

"ryzen-vein-miner": {
  "who": "It's for players who want faster ore mining and nothing else added to the game.",
  "usage": [
    ("ol", "Mine a vein", ["Hold a pickaxe that can mine the ore.", "Crouch.", "Break one ore block. The connected blocks of the same ore break with it."]),
    ("table", f"Settings ({C('/rvm:settings')})", ["Setting", "Options"], [
      ["Maximum vein size", "16, 32, 64 or 128 blocks"], ["Require sneaking", "On by default. Turn it off to vein mine without crouching."],
      ["Require correct tool", "Checks that your pickaxe can mine the ore"], ["Animations, particles, sounds", "On or off"]])],
  "mc_note": "The file itself says 1.26.0, but its scripts need a version that arrived with 1.26.30.",
  "min": "1.26.30", "api": "@minecraft/server 2.8.0, @minecraft/server-ui 2.1.0",
  "multi": "Settings are saved per player, and two players mining one vein don't get duplicate drops.",
  "limits": ["Your pickaxe loses durability for every block in the vein.", "A vein larger than your maximum size is mined in parts."],
  "fixes": [("Only one block breaks", "Crouch while you mine, or turn off Require Sneaking in the settings."), ("The ore drops nothing", "Your pickaxe's tier is too low for that ore, the same as in vanilla.")],
  "history": [("2026-07-14", "1.0.0", "The only file on MCPEDL.")],
  "files": [("RyzenVeinMiner.mcaddon", "50 KB", "Behavior pack and resource pack")],
  "related": ["ryzen-tree-capitator", "smart-miner", "ryzen-glowing-ores"]},

"ryzen-miner-helmets": {
  "who": "It's for Survival players who want light underground without giving up their helmet slot's protection.",
  "usage": [
    ("p", "Wear a helmet and its lamp lights the area around you. Take it off and the light goes out."),
    ("table", "Recipes and stats", ["Helmet", "Recipe", "Armor", "Durability"], [
      ["Leather", "5 leather, torch", "1", "55"], ["Chainmail", "5 iron nuggets, torch", "2", "165"], ["Iron", "5 iron ingots, torch", "2", "165"],
      ["Gold", "5 gold ingots, torch", "2", "77"], ["Diamond", "5 diamonds, torch", "3", "363"], ["Netherite", "Diamond Miner Helmet, netherite ingot and upgrade template in a smithing table", "3", "407"]]),
    ("p", "Use the normal helmet shape and put the torch in the center slot.")],
  "images": [("ryzen-miner-helmets-1", "art", "Crafting recipes for all six helmets."), ("ryzen-miner-helmets-2", "art", "Armor, durability and repair material for each helmet.")],
  "min": "1.26.0", "api": "@minecraft/server 1.2.0",
  "multi": "Other players can see the lamp on your helmet.",
  "limits": ["Don't use it together with Ryzen Dynamic Lights. Both contain Iron, Gold, Diamond and Netherite helmets with the same item names.",
             "The Copper helmet belongs to Ryzen Dynamic Lights, not to this addon."],
  "fixes": [("The helmet gives no light", "Check that the behavior pack is active and that you're wearing the helmet, not holding it.")],
  "history": [("2026-07-14", "1.0.0", "The only file on MCPEDL.")],
  "files": [("RyzenMinerHelmets.mcaddon", "24 KB", "Behavior pack and resource pack")],
  "related": ["ryzen-dynamic-lights", "ryzen-glowing-ores", "smart-miner"]},

"ryzen-tree-capitator": {
  "who": "It's for players who gather a lot of wood and want leaves, drops and durability to stay vanilla.",
  "usage": [
    ("p", f"Break one log with an axe and the tree falls. To open the settings, sneak and use a compass, or run {C('/scriptevent rtc:settings')} with cheats on."),
    ("table", "Settings", ["Setting", "Default", "Notes"], [
      ["Maximum logs per tree", "128", "32, 64, 128 or 256"], ["Require sneaking", "Off", "Only fell trees while sneaking"], ["Require axe", "On", "Turn off to fell with any item"],
      ["Animations", "On", "Breaks the tree over several ticks"], ["Particles and sounds", "On", "Vanilla effects"], ["Bamboo support", "Off", "Treats Blocks of Bamboo as a tree"]]),
    ("p", "Settings apply to everyone in the world.")],
  "images": [("ryzen-tree-capitator-1", "art", "Supported wood types."), ("ryzen-tree-capitator-2", "art", "The settings menu.")],
  "min": "1.21.80", "api": "@minecraft/server 1.17.0, @minecraft/server-ui 1.3.0",
  "multi": "Each player's tree felling runs independently.",
  "limits": ["Telling trees from builds is a best guess. A log tower standing in dirt could still be felled.", "Fortune and Silk Touch don't change log drops, and logs give no XP. Both match vanilla.",
             "Pale Oak only works on Minecraft versions that have it."],
  "fixes": [("Trees don't fall", "Hold an axe. Require Axe is on by default."), ("Part of a tall tree is left", "Raise Maximum Logs Per Tree to 256."), ("My log cabin was cut down", "Turn on Require Sneaking, so trees only fall when you mean it.")],
  "history": [("2026-07-13", "1.0.0", "The only file on MCPEDL.")],
  "files": [("RyzenTreeCapitator.mcaddon", "16 KB", "Behavior pack and a small resource pack for text")],
  "related": ["ryzen-vein-miner", "smart-miner", "smart-builder"]},

"health-bar": {
  "who": "It's for players who want to know how close a mob, a boss or another player is to defeat.",
  "usage": [
    ("p", f"Bars appear on their own. Type {C('!hb')} in chat, or run {C('/healthbar:hb')}, to open the settings."),
    ("table", "Chat commands", ["Command", "What it does"], [
      [C("!hb on") + ", " + C("!hb off"), "Shows or hides health bars"], [C("!hb preview"), "Shows sample labels in front of you for 10 seconds"], [C("!hb reset"), "Resets your own profile"], [C("!hb help"), "Lists the commands"]]),
    ("ul", "Useful settings", ["Choose which groups get a bar: hostile, passive, neutral, bosses, players, pets and villagers.", "Turn on damage numbers, or a warning when a dangerous mob is near.",
      "Limit how many bars show at once.", "Reduced Motion turns off flashing and moving effects, and text labels help if colors are hard to tell apart."])],
  "images": [("health-bar-1", "art", "An illustration of a mob without and with a health bar.")],
  "min": "1.26.30", "api": "@minecraft/server 2.8.0, @minecraft/server-ui 2.1.0",
  "multi": "Players can have personal profiles. Operators decide whether others may change settings.",
  "limits": ["You can't hide the display above your own character. That's a Bedrock limitation."],
  "fixes": [("Nothing happens when I type !hb", f"Run {C('/healthbar:hb')} instead. It does the same and doesn't depend on chat."),
            ("Too many bars at once", "Lower the visibility range or set a maximum per group."), ("I can't change the settings", "On some worlds only operators can. Ask the world owner."),
            ("Will it slow down my server?", "It depends on how many mobs and players are near each other. Limit the number of displays per group and shorten the tracking range, then watch how it runs with your usual number of players.")],
  "history": [("2026-11-05", "3", "Boss bars, damage numbers, combat information and personal profiles."), ("2026-09-04", "2", ""), ("2026-08-28", "First release", "")],
  "files": [("Health_Bar_V3.mcaddon", "151 KB", "Behavior pack and an optional resource pack")],
  "related": ["custom-swords", "java-craft", "ryzen-hud-plus"]},

"one-chunk-all-dimensions": {
  "who": "It's for Survival players who like tight limits and want the Nether and the End to be part of the challenge.",
  "usage": [
    ("table", "What's in each chunk", ["Dimension", "What you start with"], [
      ["Overworld", "A farmer and a librarian villager, cows, pigs, chickens, sheep and an axolotl"], ["Nether", "Piglins, hoglins and a piglin brute"], ["The End", "Three shulkers and two end crystals"]]),
    ("ul", "Tips", ["Keep at least two of each animal, so you can breed more.", "Protect the villagers. They're your way to trade.", "Everything outside the three chunks is void, so build a safe edge early."])],
  "images": [("one-chunk-all-dimensions-1", "art", "The three chunks: Overworld, Nether and End."), ("one-chunk-all-dimensions-2", "art", "The Overworld chunk, from the surface down to bedrock.")],
  "min": "1.21.100",
  "limits": ["The mobs are placed only once, the first time each chunk loads. Lost villagers and animals don't come back by themselves."],
  "fixes": [("I want to start again", "Import the .mcworld file again. It adds a fresh copy and leaves your old world alone.")],
  "history": [("2026-12-06", "First release", "")],
  "files": [("One-Chunk-All-Dimensions.mcworld", "133 KB", "The world, with its behavior pack inside")],
  "related": ["oneblock-beyond", "skyblock-survival", "ryzen-map-plus"]},

"oneblock-beyond": {
  "who": "It's for solo players and friends who want OneBlock with a clear path from the first log to the End and beyond.",
  "usage": [
    ("p", f"Mine the block in the middle of the island. It always grows back, and each phase brings new blocks, mobs and treasure. Use the OneBlock Guidebook, or {C('/oneblock:menu')}, for upgrades, challenges and settings."),
    ("p", 'Want to know what comes next? See <a href="../tutorials/oneblock-beyond-phases.html">all 35 phases with their guardians and upgrades</a>.'),
    ("table", "The 7 chapters", ["Chapter", "Some of its phases"], [
      ["Beginning", "Forest, Snow, Desert, Jungle"], ["Resource Expansion", "Lush Caves, Dripstone, Deep Dark, Ocean"], ["Advanced Mining", "Copper, Iron, Gold, Redstone, Diamond"], ["Dangerous Lands", "Badlands, Frozen Peaks, Swamp, Ancient Ruins"],
      ["The Nether", "Nether Wastes, Crimson Forest, Basalt Deltas"], ["Endgame", "Stronghold, The End, End City, Dragon Realm"], ["Bonus Worlds", "Cherry Blossom, Crystal Caves, Volcanic Lands, Ultimate Paradise"]]),
    ("table", "Commands and extra recipes", ["Command or item", "Result"], [
      [C("/oneblock:hud"), "Shows or hides your progress bar"], [C("/oneblock:info"), "Shows your current phase"], ["Book and dirt", "OneBlock Guidebook"],
      ["4 cobblestone", "Gravel"], ["Sandstone", "Sand"], ["White wool", "String"]])],
  "images": [("oneblock-beyond-1", "art", "The islands around the starting block."), ("oneblock-beyond-2", "art", "A preview of the progress bar and phase messages.")],
  "min": "1.21.100", "api": "@minecraft/server 2.1.0, @minecraft/server-ui 2.0.0",
  "multi": "Made for co-op. Phase progress is shown to everyone.",
  "limits": ["17 of the 35 phases have a guardian. Prepare armor and weapons before phase 16."],
  "fixes": [("The progress bar is gone", f"Type {C('/oneblock:hud')} to show it again."), ("I lost the guidebook", "Craft another with a book and dirt.")],
  "history": [("2026-11-30", "1.0.0", "First release.")],
  "files": [("OneBlock-Beyond.mcworld", "236 KB", "The world, with its behavior and resource packs inside")],
  "related": ["one-chunk-all-dimensions", "skyblock-survival", "ryzen-backpacks"]},

"skyblock-survival": {
  "who": "It's for players who want classic Skyblock, with new islands to reach as they progress.",
  "usage": [
    ("p", "You start on a small island over the void. Other islands wait at a distance."),
    ("p", 'Your first chest holds a guide book with challenges for every island. Prefer to read it here? See the <a href="../tutorials/skyblock-walkthrough.html">walkthrough with coordinates</a>.'),
    ("ul", "Tips", ["Replant every sapling. Wood is hard to replace on an island.", "Put walls on your bridges so mobs can't knock you off.", "Light your island well, so nothing spawns while you build."]),
    ("table", "The islands", ["Island", "How to get there"], [["1. Start", "You begin here"], ["2. Forest", "Build across the void"], ["3. Desert", "Build across the void"], ["4. Snow", "Build across the void"], ["5. Jungle", "Build across the void"], ["6. Nether", "Repair the ruined portal"], ["7. End", "Travel through the Nether"]])],
  "images": [("skyblock-survival-1", "art", "The islands in order, drawn from the map's own block data.")],
  "min": "1.21.0",
  "limits": ["If you fall into the void, you lose the items you carry. Leave valuables in a chest."],
  "fixes": [("The world isn't in my list", "Wait for “Level import finished” before you leave the import screen, then check the bottom of your worlds list.")],
  "history": [("2026-11-10", "First release", "")],
  "files": [("Skyblock_Survival.mcworld", "50 KB", "The world. It has no addon packs inside.")],
  "related": ["oneblock-beyond", "one-chunk-all-dimensions", "ryzen-tree-capitator"]},

"creepypasta-dimensions": {
  "who": "It's for horror roleplay, scary map videos and playing pranks on friends.",
  "usage": [
    ("table", "Some of the 100 characters", ["Theme", "Skins"], [
      ["Minecraft legends", "Herobrine, Entity 303, Null, Error 422, Giant Alex, The Man From The Fog"],
      ["Internet horror", "Slenderman, Jeff the Killer, Siren Head, BEN Drowned, The Rake, Cartoon Cat"],
      ["Corrupted mobs", "Hollow Enderman, Villager Skinwalker, Rust Golem, Pale Piglin, Spider Mother"],
      ["Folklore", "Wendigo, Krampus, Mothman, Jersey Devil, Banshee, Bloody Mary"],
      ["Everyday nightmares", "Plague Doctor, Night Nurse, Stitched Clown, The Doll Maker"]]),
    ("names", "All 100 characters", ['Herobrine', 'Entity 303', 'Null', 'Error 422', 'Giant Alex', 'The Man From The Fog', 'The Dweller', 'Green Steve', 'Lick', 'Steve.exe', 'Alex.exe', 'Entity 404', 'The Watcher', 'The Seed 13 Phantom', 'Alpha Steve', 'The Nameless Miner', 'The Broken End Entity', 'Faceless Steve', 'The World Eater', 'The Mimic Steve', 'Slenderman', 'Jeff the Killer', 'Siren Head', 'Eyeless Jack', 'BEN Drowned', 'Smile Dog', 'The Rake', 'Cartoon Cat', 'Laughing Jack', 'Ticci Toby', 'Masky', 'Hoodie', 'The Puppeteer', 'Long Horse', 'Bloody Painter', 'Rotting Creeper Hybrid', 'Hollow Enderman', 'Villager Skinwalker', 'Drowned Prophet', 'Wither Husk', 'Rust Golem', 'Phantom Bride', 'Warden Spawn', 'Silverfish Host', 'Pale Piglin', 'Bone Choir Skeleton', 'Hollow Allay', 'Spider Mother', 'Void Tick', 'Cursed Steve Doll', 'Plague Doctor', 'Night Nurse', 'Scarecrow Stalker', 'The Butcher', 'Faceless Bride', 'Stitched Clown', 'Lantern Keeper', 'The Mannequin', 'Hollow Priest', 'Gas Mask Survivor', 'Weeping Widow', 'Sleep Paralysis Hag', 'The Doll Maker', 'The Hanged Man', 'The Tall Man in Black', 'Zalgo', 'Wendigo', 'The Hat Man', 'Skinwalker', 'Banshee', 'Krampus', 'Mothman', 'Jersey Devil', 'The Grinning Demon', 'Bloody Mary', 'The Crawler', 'Flesh Amalgam', 'Abyssal Angler', 'Mother of Teeth', 'Long-Neck', 'Mimic Chest Beast', 'The Thing in the Walls', 'Moth Swarm Host', 'Rat King', 'Stilt Walker', 'The Signal Warden', 'Hollowcast', 'Ashen Choirboy', 'Static Bride', 'The Lantern-Eyed', 'Ninefold', 'Redstone Revenant', 'Mirror Miner', 'Obsidian Saint', 'The Pale Cartographer', 'Seed Zero', 'Sculk Prophet', 'Rift Walker', 'Echo Child', 'The Last Admin']),
    ("p", 'Some skins use custom or animated models. To import those, follow this <a href="https://www.youtube.com/watch?v=JK9DFd3ulBc" target="_blank" rel="noopener">video tutorial on YouTube</a>. Credit goes to the channel that made it.')],
  "images": [("creepypasta-dimensions-1", "art", "All 100 skins in the pack.")],
  "limits": ["Skins with custom or animated models may need the extra steps in the video above."],
  "fixes": [("A skin looks like a normal Steve or Alex", "Its custom model didn't load. Follow the video tutorial above for the skins with custom models.")],
  "history": [("2026-12-15", "0.1.0", "First release.")],
  "files": [("Creepypasta-Dimensions.mcpack", "442 KB", "Skin pack with 100 skins")],
  "related": ["modern-fits-skinpack", "one-chunk-all-dimensions", "skyblock-survival"]},

"modern-fits-skinpack": {
  "who": "It's for players who want everyday outfits instead of armor and monsters, including matching looks for two.",
  "usage": [
    ("table", "10 styles with 10 skins each", ["Style", "Some of the skins"], [
      ["Streetwear", "Neon Drip, Night Runner, Graffiti King, Rooftop Drift"], ["Casual", "Coffee Run, Sunday Brunch, Denim Daydream"], ["Pastel", "Lavender Haze, Mint Matcha, Butterfly Garden"],
      ["Winter", "Alpine Puffer, Hot Cocoa, Aurora Parka"], ["Summer", "Tropic Bloom, Coral Wave, Palm Shade"], ["Formal", "Black Tie Royale, Emerald Velvet, Gold Standard"],
      ["Sports", "Track Star, Tennis Club, Boxing Champ"], ["Gothic", "Velvet Raven, Cyber Goth, Victorian Shadow"], ["Matching duos", "Heartline, Voltage, Celestial, Varsity, Prom"], ["Trendy", "Y2K Glitter, Cottage Craft, Gorpcore Explorer"]]),
    ("names", "All 100 skins", ['Neon Drip', 'Concrete Bloom', 'Night Runner', 'Skate Sunset', 'Hype Camo', 'Subway Queen', 'Block Party', 'Midnight Tech', 'Graffiti King', 'Rooftop Drift', 'Coffee Run', 'Sunday Brunch', 'Campus Classic', 'Denim Daydream', 'Weekend Fit', 'Market Stroll', 'Library Layers', 'City Errands', 'Retro Ringer', 'Cozy Commute', 'Cotton Candy Cloud', 'Lavender Haze', 'Mint Matcha', 'Peachy Keen', 'Starry Dreamer', 'Butterfly Garden', 'Soft Sage', 'Bubble Tea Babe', 'Rainbow Sherbet', 'Strawberry Milk', 'Alpine Puffer', 'Snowflake Knit', 'Fireside Flannel', 'Hot Cocoa', 'Frostbite Tech', 'Cranberry Coat', 'Chunky Cable', 'Snow Bunny', 'Aurora Parka', 'Cinnamon Swirl', 'Tropic Bloom', 'Coral Wave', "Surf's Up", 'Lemonade Stand', 'Palm Shade', 'Sunset Boardwalk', 'Island Hopper', 'Aqua Splash', 'Mango Tango', 'Seashell Siren', 'Black Tie Royale', 'Champagne Gala', 'Emerald Velvet', 'Ruby Evening', 'Midnight Pinstripe', 'Ivory Couture', 'Royal Velvet', 'Sapphire Soiree', 'Gold Standard', 'Rose Luxe', 'Fast Break', 'Pilates Pop', 'Track Star', 'Volley Vibe', 'Iron Grind', 'Tennis Club', 'Kickoff', 'Trail Runner', 'Boxing Champ', 'Cyclist Chic', 'Velvet Raven', 'Crimson Count', 'Punk Riot', 'Grunge Garden', 'Emo Echo', 'Moonlit Witch', 'Cyber Goth', 'Pastel Goth', 'Bone Collector', 'Victorian Shadow', 'Heartline Duo - Left Half', 'Heartline Duo - Right Half', 'Voltage Duo - Spark', 'Voltage Duo - Bolt', 'Celestial Duo - Sun', 'Celestial Duo - Moon', 'Varsity Duo - Player 01', 'Varsity Duo - Player 02', 'Prom Duo - Navy Gent', 'Prom Duo - Blush Belle', 'Y2K Glitter', 'Cottage Craft', 'Pixel Glitch', 'Patchwork Picasso', 'Chrome Future', 'Arcade Pop', 'Gorpcore Explorer', 'Checkered Craze', 'Indie Sleaze', 'Prism Icon']),
    ("p", "The five duos are pairs. Pick one half and let a friend pick the other.")],
  "images": [("modern-fits-skinpack-1", "art", "Streetwear and casual skins."), ("modern-fits-skinpack-2", "art", "Pastel, winter and summer skins."), ("modern-fits-skinpack-3", "art", "Formal, sports and gothic skins.")],
  "fixes": [("I can't find the pack", "Open the Dressing Room, go to Classic Skins and look for Modern Fits.")],
  "history": [("2026-11-20", "1.0.0", "First release.")],
  "files": [("Modern-Fits.mcpack", "288 KB", "Skin pack with 100 skins")],
  "related": ["creepypasta-dimensions", "oneblock-beyond", "java-craft"]},
}

# Older downloads that are still listed on MCPEDL. The weekly check reports every file that is neither here nor in "files" above.
OLD_FILES = ["Smart_builder.mcaddon", "Smart_Builder_v2.2.1.mcaddon", "Smart_Builder_v3.0.0.mcaddon", "Smart_Builder_Legacy_v3.0.0.mcaddon", "SmartRailBuilder-v1_0_0.mcaddon",
             "Ryzen Dynamic Lights.mcaddon", "Ryzen Glowing Ores.mcaddon", "Ryzen_Glowing_Ores_v3.mcaddon", "RyzenMapPlus.mcaddon", "RyzenBackpacks.mcaddon",
             "Smart_Storage_Final.mcaddon", "CustomSwords.mcaddon", "Health_Bar.mcaddon", "Health_Bar_V2.mcaddon"]

# ================================================================ CATALOGUE PAGES (/addons/, /maps/, /skins/)
# Groups are shown in this order; a group without projects is left out.
GROUPS = {
  "addon": [
    ("Building", "Plan and place large builds and railways."),
    ("Mining and gathering", "Get ore and wood faster, from one-block chains to machines."),
    ("Storage", "Carry more, or search everything you own."),
    ("Combat", "New weapons, Java-style fighting and health bars."),
    ("Lighting and visuals", "Light that follows you, and ores you can see."),
    ("HUD and navigation", "Coordinates, waypoints and status on screen."),
  ],
  "map": [("Survival challenge", "")],
  "skin": [("Horror characters", ""), ("Fashion", "")],
}
GROUP_OF = {
  "smart-builder": "Building", "smart-rail-builder": "Building",
  "smart-miner": "Mining and gathering", "ryzen-vein-miner": "Mining and gathering", "ryzen-tree-capitator": "Mining and gathering",
  "smart-storage-remastered": "Storage", "ryzen-backpacks": "Storage",
  "java-craft": "Combat", "custom-swords": "Combat", "health-bar": "Combat",
  "ryzen-dynamic-lights": "Lighting and visuals", "ryzen-glowing-ores": "Lighting and visuals", "ryzen-miner-helmets": "Lighting and visuals",
  "better-minimap": "HUD and navigation", "ryzen-map-plus": "HUD and navigation", "ryzen-hud-plus": "HUD and navigation", "wayfinder-hud-plus": "HUD and navigation",
  "one-chunk-all-dimensions": "Survival challenge", "oneblock-beyond": "Survival challenge", "skyblock-survival": "Survival challenge",
  "creepypasta-dimensions": "Horror characters", "modern-fits-skinpack": "Fashion",
}
CATALOG = {
  "addon": {"h1": "Minecraft Bedrock addons", "title": "Minecraft Bedrock Addons by CarbodiumMc",
    "meta": "Browse CarbodiumMc's free Minecraft Bedrock addons by type: building, mining, storage, combat, lighting and HUD. See the version each one needs.",
    "intro": "Every addon here is a free .mcaddon file for Bedrock Edition. Each page shows the Minecraft version it needs, how to use it and what it can't do."},
  "map": {"h1": "Minecraft Bedrock maps", "title": "Minecraft Bedrock Survival Maps by CarbodiumMc",
    "meta": "Free Minecraft Bedrock survival maps: One Chunk in three dimensions, OneBlock with 35 phases and classic Skyblock. Compare them and choose one.",
    "intro": "Three survival worlds that start you with almost nothing. Each is a .mcworld file that opens straight into your worlds list.",
    "table": ("Which map should you play?", ["Map", "You start on", "Progress comes from"], [
      ["one-chunk-all-dimensions", "One full chunk, from surface to bedrock", "Mining, farming and trading, then the Nether and End chunks"],
      ["oneblock-beyond", "A single block that grows back", "35 phases in 7 chapters. <a href='../tutorials/oneblock-beyond-phases.html'>See them all</a>"],
      ["skyblock-survival", "A tiny island", "Building across to six more islands. <a href='../tutorials/skyblock-walkthrough.html'>Walkthrough</a>"]])},
  "skin": {"h1": "Minecraft Bedrock skin packs", "title": "Minecraft Bedrock Skin Packs by CarbodiumMc",
    "meta": "Free Minecraft Bedrock skin packs with 100 skins each: Creepypasta horror characters, and modern fashion with matching duos.",
    "intro": "Two packs with 100 skins each. Import the .mcpack file, then choose a skin under Classic Skins in the Dressing Room.",
    "table": ("Which pack suits you?", ["Pack", "Good for", "Good to know"], [
      ["creepypasta-dimensions", "Horror roleplay and scary videos: Herobrine, Slenderman, folklore creatures and corrupted mobs", "Some skins use custom models and need extra import steps"],
      ["modern-fits-skinpack", "Everyday outfits in 10 styles, from streetwear to formal, and five matching pairs for two players", "All skins import the normal way"]])},
}
