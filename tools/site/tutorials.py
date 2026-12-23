"""
Tutorials: one entry per page in /tutorials/. Add an entry and run build.py;
the tutorials page, search, sitemap and related links update themselves.

  slug, h1, title (<= 60 characters), meta (<= 160), card (one line), cat (see CATS)
  keys      extra search words
  intro     1-2 short paragraphs saying which problem this solves
  body      sections: (id, heading, [blocks])
            blocks: ("p", html) ("steps", [html]) ("list", [html]) ("h3", text) ("tip"/"warn", html)
                    ("pre", text) ("table", caption, [columns], [[html]])
                    ("img", file in images/gallery/, "shot" or "art", caption)
  faq       [(question, answer)]           related   [slugs]
  checked   how the facts were checked     sources   [(name, url)]
  date      first published                updated   only when the content really changes
"""
C = lambda s: f"<code>{s}</code>"
P = lambda slug, name: f'<a href="../{slug}.html">{name}</a>'        # link to a project page
T = lambda slug, name: f'<a href="{slug}.html">{name}</a>'           # link to another tutorial

CATS = [("Installing", "Get addons, maps and skins into the game and switched on."),
        ("Fixing problems", "Failed imports, missing textures and packs that clash."),
        ("Multiplayer", "Playing with addons together."),
        ("Storage and backups", "Clean up old packs and keep your worlds safe."),
        ("Map guides", "Walkthroughs for my maps, with details from the map files.")]

MS = "https://learn.microsoft.com/en-us/minecraft/creator/"
S_START = ("Microsoft: installing add-ons on each device", MS + "documents/gettingstarted")
S_MANIFEST = ("Microsoft: what a pack's manifest contains", MS + "reference/content/addonsreference/packmanifest")
S_EXP = ("Microsoft: experimental features", MS + "documents/experimentalfeaturestoggle")
S_ACH = ("Minecraft.net: achievements and add-ons", "https://www.minecraft.net/en-us/article/achievements-now-work-with-add-ons")
S_STACK = ("Microsoft: resource packs and pack stacking", MS + "documents/resourcepack")
S_COOP = ("Microsoft: how add-ons get in each other's way", MS + "documents/practices/guidelinesforbuildingcooperativeaddons")
S_SKIN = ("Microsoft: skin packs", MS + "documents/skinpack")
S_WIN = ("Microsoft: folder locations on Windows", MS + "documents/gdkpcprojectfolder")
S_PEDL = ("MCPEDL: Android install guide", "https://mcpedl.com/android-install-guide/")
DEVICES = "Menu names can differ a little between Minecraft versions, and file apps look different on every phone."

TUTORIALS = [
{
 "slug": "install-addons-android", "cat": "Installing", "date": "2026-12-22",
 "h1": "How to install Minecraft Bedrock addons on Android",
 "title": "How to Install Minecraft Bedrock Addons on Android",
 "meta": "Install a .mcaddon file on Android from download to first test: which app to open it with, how to switch it on for a world and how to check that it works.",
 "card": "From the download to a working addon, with a quick test at the end.",
 "keys": "mcaddon mcpack phone tablet download files by google open with mcpe",
 "intro": ["Most failed installs on Android come down to two things: the file was opened with the wrong app, or it was imported but never switched on for the world. This guide covers both, and ends with a test so you know the addon is running."],
 "body": [
  ("before", "Before you start", [
    ("list", ["<strong>Check your Minecraft version.</strong> Open Minecraft and read the version number on the main menu. Compare it with the version on the addon's page. An addon made for a newer version won't work.",
              "<strong>Pick a test world.</strong> Use a new world first, or a copy of your own.",
              "<strong>Use the official page.</strong> Links here go to CurseForge and MCPEDL."]),
    ("warn", f"An addon that isn't from the Minecraft Marketplace turns achievements off in that world. Read {T('activate-packs', 'what switching on packs changes')} first if that matters to you.")]),
  ("import", "Download and import the file", [
    ("steps", ["Download the file. It should end in " + C(".mcaddon") + " or " + C(".mcpack") + ".",
               "Tap the finished download in your browser, or find it in the Downloads folder of your file app, such as Files by Google.",
               "If Android asks which app to use, choose <strong>Minecraft</strong>.",
               "Minecraft opens and shows “Import started”. Wait for “Successfully imported” before you tap anything else.",
               "If the addon came as two files, repeat this for the second one."]),
    ("tip", "Did the file arrive as " + C(".zip") + "? Some browsers and chat apps change the ending. Rename it back to " + C(".mcaddon") + ", or download it again with another browser.")]),
  ("activate", "Switch it on for a world", [
    ("steps", ["Tap Play, then the pencil next to your world. For a new world, tap Create New.",
               "Open <strong>Behavior Packs</strong>, then the list of available packs.",
               "Tap the addon and choose Activate.",
               "Open <strong>Resource Packs</strong> and check that its other half is active there too. If not, activate it.",
               "Start the world."])]),
  ("test", "Check that it works", [
    ("p", "Don't judge by the pack list alone. Try one thing that only the addon can do:"),
    ("table", "Quick tests for some of my addons", ["Addon", "Test"], [
      [P("addons/ryzen-vein-miner", "Ryzen Vein Miner"), "Type " + C("/rvm:settings") + ". A menu opens."],
      [P("addons/ryzen-glowing-ores", "Ryzen Glowing Ores"), "Type " + C("/ores") + ". The ore light menu opens."],
      [P("addons/smart-miner", "Smart Miner"), "Search the crafting or Creative menu for “Smart Miner Guide”."],
      [P("addons/smart-builder", "Smart Builder"), "Look for the Smart Wand in the Equipment tab in Creative."]]),
    ("p", "If the test fails, the addon isn't active on that world or your Minecraft version is too old for it.")]),
  ("mistakes", "Common mistakes", [
    ("list", ["<strong>Opening the file with an archive app.</strong> That only shows the folders inside. Go back and choose Minecraft.",
              "<strong>Unzipping it by hand.</strong> You don't need to. Minecraft reads the file as it is.",
              "<strong>Importing the same file twice.</strong> Minecraft says it's a duplicate. The first import already worked.",
              "<strong>Stopping after the import.</strong> Importing stores the packs. You still have to switch them on in each world."])]),
 ],
 "faq": [("Minecraft isn't in the “Open with” list. What now?", "Open the file from another place: the browser's own download list, or a different file app. If it still doesn't show up, check that the file name ends in .mcaddon, .mcpack or .mcworld."),
         ("Do I need to do this for every world?", "The import, no. Switching the packs on, yes.")],
 "related": ["activate-packs", "fix-import-failed", "fix-missing-textures"],
 "checked": "Checked in December 2026 against Microsoft's and MCPEDL's install instructions, and the test commands against the addon files themselves. " + DEVICES,
 "sources": [S_START, S_PEDL]},
{
 "slug": "install-maps-android", "cat": "Installing", "date": "2026-12-22",
 "h1": "How to install Minecraft Bedrock maps on Android",
 "title": "How to Install Minecraft Bedrock Maps on Android",
 "meta": "Import a .mcworld map on Android, find it in your worlds list, start over with a fresh copy and know what to do when the map doesn't show up.",
 "card": "Import a .mcworld file, and start a map over without losing progress.",
 "keys": "mcworld world skyblock oneblock one chunk import worlds list",
 "intro": ["A map is the easiest thing to install, because there's nothing to switch on. The usual trouble comes afterwards: the world seems to be missing, or you want to play it again from the start."],
 "body": [
  ("import", "Import the map", [
    ("steps", ["Download the file. A map ends in " + C(".mcworld") + ".", "Tap it in your browser's downloads or your file app and choose <strong>Minecraft</strong>.",
               "Wait until Minecraft says the import is finished. Opening the world too early is the most common mistake.", "Tap Play. The map is in your worlds list under its own name."])]),
  ("packs", "Do you need to add packs?", [
    ("p", "No. If a map needs packs, they're already inside the file and active. My three maps show the difference:"),
    ("table", "What's inside each map file", ["Map", "Packs inside", "File size"], [
      [P("maps/oneblock-beyond", "ONEBLOCK: BEYOND"), "Behavior pack and resource pack", "236 KB"],
      [P("maps/one-chunk-all-dimensions", "One Chunk: All Dimensions"), "Behavior pack", "133 KB"],
      [P("maps/skyblock-survival", "Skyblock Survival"), "None, it's a normal world", "50 KB"]]),
    ("p", "Survival maps can be this small because a world only stores the parts that have been built or visited. The file grows as you explore.")]),
  ("again", "Play a map again from the start", [
    ("p", "Open the same " + C(".mcworld") + " file again. Minecraft adds a second, fresh world and doesn't touch the one you've been playing. Rename one of them in the world settings so you can tell them apart."),
    ("tip", "Keep the downloaded file. It's your untouched copy of the map.")]),
  ("trouble", "If something goes wrong", [
    ("list", ["<strong>The map isn't in the list.</strong> Close Minecraft fully, open it again and check the whole list.",
              "<strong>The import fails.</strong> Compare your Minecraft version with the one on the map's page. A map saved in a newer version doesn't open in an older one.",
              f"<strong>The file is a {C('.zip')}.</strong> Rename the ending to {C('.mcworld')}. If you get a normal archive with a {C('.mcworld')} file inside, extract that file first.",
              "<strong>There's no space.</strong> Free some storage on the phone. An import needs room for the file and the unpacked world."])]),
 ],
 "faq": [("Can I play a downloaded map with friends?", f"Yes. Open the world with multiplayer turned on and let them join. If the map has packs inside, see {T('multiplayer-addon-problems', 'playing with addons in multiplayer')}."),
         ("Can I add my own addons to a map?", "Usually, but it can break the map's own rules or commands. Make a copy of the world and try it there.")],
 "related": ["file-types", "manage-storage", "multiplayer-addon-problems"],
 "checked": "Checked in December 2026 against Microsoft's install instructions. Sizes and pack contents were read from the map files. " + DEVICES,
 "sources": [S_START, S_PEDL]},
{
 "slug": "install-skin-packs", "cat": "Installing", "date": "2026-12-22",
 "h1": "How to install Minecraft Bedrock skin packs",
 "title": "How to Install Minecraft Bedrock Skin Packs",
 "meta": "Import a .mcpack skin pack, find it under Classic Skins in the Dressing Room, and fix skins that look like Steve to you or to your friends.",
 "card": "Find an imported pack in the Dressing Room, and fix skins others can't see.",
 "keys": "skins dressing room classic skins steve alex trusted skins 4d 5d custom model",
 "intro": ["Skin packs and resource packs both end in " + C(".mcpack") + ", but a skin pack never appears in your world settings. It goes to the Dressing Room, which is where many people don't look."],
 "body": [
  ("install", "Install and wear a skin", [
    ("steps", ["Download the " + C(".mcpack") + " file and open it with Minecraft.", "Wait for “Successfully imported”.", "On the main menu, open the <strong>Dressing Room</strong>.",
               "If Minecraft asks, choose <strong>Classic Skin</strong> instead of Character Creator.", "Open the skins tab with the clothes hanger and scroll to the pack's name.", "Pick a skin and tap Equip."]),
    ("img", "modern-fits-skinpack-1", "art", "Some of the skins in Modern Fits. Each one has its own name in the Dressing Room.")]),
  ("others", "Your friends see Steve instead of your skin", [
    ("p", "Classic skins that you import are stored on your device, so other players only see them if their game shows skins from outside the Marketplace."),
    ("steps", ["Ask the friend who can't see your skin to open Settings, then General.", "If there's an option called <strong>Only Allow Trusted Skins</strong>, they should turn it off.", "Both of you leave the world and join again."]),
    ("warn", "Players report that this option is missing in some versions. If it isn't there, there's no setting for them to change.")]),
  ("models", "Skins with special shapes", [
    ("p", f"Packs described as 4D or 5D use custom or animated models. The normal import doesn't always load those, and the skin then looks like a plain Steve or Alex. {P('skins/creepypasta-dimensions', 'Creepypasta Dimensions')} has some of these skins, and its page links to a video with the extra steps."),
    ("p", f"Packs with normal skins, such as {P('skins/modern-fits-skinpack', 'Modern Fits')}, don't need any extra steps.")]),
  ("trouble", "If the pack isn't there", [
    ("list", ["<strong>You're in Character Creator.</strong> Switch to a classic skin first.", "<strong>It was imported on another device.</strong> Imported packs stay on the device where you opened the file.",
              "<strong>You looked in Resource Packs.</strong> Skin packs aren't listed there."])]),
 ],
 "faq": [("Do skin packs turn off achievements?", "No. A skin pack only changes how you look and isn't part of a world."),
         ("Can I install one on Xbox, PlayStation or Switch?", "Consoles can't open downloaded files, so you can't import a skin pack there."),
         ("Where can I get skin packs?", 'There are two with 100 skins each on the <a href="../skins/">skin packs page</a>.'),
         ("How do I remove a skin pack?", "Look in Settings, then Storage. Some Android players report that imported skin packs aren't listed there, so don't import packs you won't use.")],
 "related": ["file-types", "fix-import-failed", "manage-storage"],
 "checked": "Checked in December 2026 against Microsoft's skin pack documentation and MCPEDL's guide. The notes on missing options come from player reports. " + DEVICES,
 "sources": [S_SKIN, S_PEDL]},
{
 "slug": "file-types", "cat": "Installing", "date": "2026-12-22",
 "h1": "MCAddon, MCPack and MCWorld files: what's the difference?",
 "title": "MCAddon vs MCPack vs MCWorld Files Explained",
 "meta": "What .mcaddon, .mcpack and .mcworld files contain, where each one ends up in Minecraft Bedrock, and when it's safe to rename a .zip file.",
 "card": "What's inside each file, and where it ends up in the game.",
 "keys": "zip rename extension manifest behavior pack resource pack mctemplate",
 "intro": ["All three are ordinary zip archives with a different ending. The ending tells Minecraft what to do with the contents. Once you know that, most import problems make sense."],
 "body": [
  ("compare", "The short version", [
    ("table", "Bedrock file types", ["File", "What it holds", "Where to find it afterwards"], [
      [C(".mcaddon"), "Two or more packs, usually one behavior pack and one resource pack", "World settings, under Behavior Packs and Resource Packs"],
      [C(".mcpack"), "One pack: behavior, resource or skin", "World settings, or the Dressing Room for skins"],
      [C(".mcworld"), "A complete world, sometimes with packs inside", "Your worlds list"]])]),
  ("inside", "What's really inside", [
    ("p", "This is the start of the " + P("addons/smart-miner", "Smart Miner") + " download. It has two folders, and each one is a full pack with its own " + C("manifest.json") + ":"),
    ("pre", "Smart_Miner_Final.mcaddon\n├─ smartminer_bp/      behavior pack: rules, recipes, scripts\n│  └─ manifest.json\n└─ smartminer_rp/      resource pack: textures, names, sounds\n   └─ manifest.json"),
    ("p", "Some addons pack it differently. " + P("addons/smart-rail-builder", "Smart Rail Builder") + " holds two finished packs instead of folders:"),
    ("pre", "SmartRailBuilder-v2_0_0.mcaddon\n├─ BP.mcpack\n└─ RP.mcpack"),
    ("p", "Both install the same way. If the second kind ever fails to import, you can extract it and open the two " + C(".mcpack") + " files one after the other."),
    ("p", "A map looks different, because it's a world folder:"),
    ("pre", "OneBlock-Beyond.mcworld\n├─ level.dat            world settings\n├─ levelname.txt        the name you see in the list\n├─ behavior_packs/      packs that belong to the map\n└─ resource_packs/")]),
  ("manifest", "What the manifest tells Minecraft", [
    ("table", "Useful parts of manifest.json", ["Entry", "What it means for you"], [
      [C("uuid"), "The pack's ID. Two packs with the same ID count as the same pack, whatever they're called."],
      [C("version"), "On import, a higher number replaces the old pack. The same or a lower number is ignored."],
      [C("min_engine_version"), "The oldest Minecraft version the pack was made for."],
      [C("dependencies"), "Other packs it needs, often its own resource pack."]]),
    ("p", "The minimum versions on my addon pages come from this file and from the script version it asks for.")]),
  ("rename", "When can you rename a .zip?", [
    ("p", "Open the zip and look at the first level:"),
    ("table", "Which ending to use", ["You see", "Rename to"], [
      ["One " + C("manifest.json"), C(".mcpack")], ["Two folders, each with its own " + C("manifest.json"), C(".mcaddon")], [C("level.dat") + " and " + C("levelname.txt"), C(".mcworld")],
      ["A file that already ends in " + C(".mcaddon") + " or " + C(".mcworld"), "Nothing. Extract it and open that file."]]),
    ("warn", "Renaming doesn't convert anything. A Java Edition mod (" + C(".jar") + ") never works in Bedrock, whatever you call it.")]),
 ],
 "faq": [("Can I look inside a file safely?", "Yes. Make a copy, rename the copy to .zip and open it. Don't change anything in the original."),
         ("I want to make my own pack. Where do I start?", 'With <a href="../development/behavior-packs.html">how a behavior pack is built</a>. It uses the same files as this page, seen from the inside.'),
         ("Why are some addons only a few kilobytes?", "Scripts and recipes are small. Pictures and sounds make a file big. Ryzen Tree Capitator adds no new textures and is 16 KB, while Ryzen Backpacks is 4.5 MB.")],
 "related": ["install-addons-android", "fix-import-failed", "activate-packs"],
 "checked": "Checked in December 2026 against Microsoft's manifest documentation. The folder examples were read from the real downloads.",
 "sources": [S_MANIFEST, S_START]},
{
 "slug": "activate-packs", "cat": "Installing", "date": "2026-12-22",
 "h1": "How to turn on behavior packs and resource packs",
 "title": "How to Turn On Behavior and Resource Packs in Bedrock",
 "meta": "Activate behavior and resource packs for a Bedrock world, understand what happens to achievements and experiments, and remove an addon again safely.",
 "card": "Switch packs on for a world, and know what that changes for good.",
 "keys": "activate enable experiments beta apis achievements global resources remove addon",
 "intro": ["An imported addon does nothing until you switch it on for a world. That takes a minute, but it can turn off achievements, and experiments can't be undone. It's worth knowing that first."],
 "body": [
  ("two", "What the two packs do", [
    ("table", "Behavior pack or resource pack", ["Pack", "Does", "If it's missing"], [
      ["Behavior pack", "Adds rules, items, recipes and scripts", "Nothing new happens in the game"],
      ["Resource pack", "Adds textures, names, sounds and screens", "Items work, but have no picture or a strange name"]]),
    ("p", f"Some addons only need one. {P('addons/wayfinder-hud-plus', 'Wayfinder HUD+')} is just a behavior pack, and in {P('addons/health-bar', 'Health Bar')} the resource pack is optional.")]),
  ("steps", "Switch them on", [
    ("steps", ["Tap Play, then the pencil next to the world.", "Go to <strong>Behavior Packs</strong> and activate the addon.", "Go to <strong>Resource Packs</strong> and check that the matching pack is active.", "If the addon's page asks for an experiment, turn on exactly that one.", "Start the world and test one feature."]),
    ("p", f"Many addons name their resource pack as required, so Minecraft usually adds it for you. {P('addons/health-bar', 'Health Bar')} and {P('addons/ryzen-glowing-ores', 'Ryzen Glowing Ores')} don't, so check both lists yourself.")]),
  ("global", "World settings or Global Resources?", [
    ("p", "You can also add a resource pack in the main Settings under Global Resources. It then applies in every world, but only on your device. Use that for texture packs. For an addon, use the world settings, so that the pack belongs to the world and your friends get it too.")]),
  ("permanent", "Achievements and experiments", [
    ("list", ["<strong>Achievements.</strong> Since July 2025, worlds with add-ons from the Minecraft Marketplace can earn them. Addons from any other site, including mine, still turn achievements off. Don't count on getting them back by removing the addon.",
              "<strong>Experiments.</strong> A world that has used an experiment can't go back to a normal world. Minecraft makes a copy when you turn one on, named “Copy of” and the world's name."]),
    ("tip", "Beta APIs is only for addons that use “-beta” script modules. None of my current addon files do.")]),
  ("remove", "Take an addon out again", [
    ("steps", ["Make a copy of the world.", "In the game, collect anything important from the addon's chests or backpacks. Its blocks and items stop working once it's gone.", "Use the addon's own clean-up option if it has one.", "Deactivate both packs in the world settings."]),
    ("table", "Clean-up options in my addons", ["Addon", "Do this first"], [
      [P("addons/ryzen-dynamic-lights", "Ryzen Dynamic Lights"), "Prepare for Removal, in its settings menu"], [P("addons/ryzen-glowing-ores", "Ryzen Glowing Ores"), "Turn Ore light off in " + C("/ores")], [P("addons/ryzen-map-plus", "Ryzen Map+"), "Run " + C("/ryzenmap:uninstall")]])]),
 ],
 "faq": [("Does a resource pack on its own turn off achievements?", "A texture pack in Global Resources doesn't change the world's rules, so it doesn't."),
         ("Can I have several addons active?", f"Yes. Add them one at a time and test in between. If two clash, see {T('fix-pack-conflicts', 'how to fix pack conflicts')}.")],
 "related": ["install-addons-android", "fix-pack-conflicts", "fix-missing-textures"],
 "checked": "Checked in December 2026 against Microsoft's documentation and Mojang's article on achievements. Which addons link their packs, and which use beta modules, was read from the files. " + DEVICES,
 "sources": [S_ACH, S_EXP, S_START]},
{
 "slug": "fix-import-failed", "cat": "Fixing problems", "date": "2026-12-22",
 "h1": "How to fix a failed addon import in Minecraft Bedrock",
 "title": "Fix Minecraft Bedrock Addon “Import Failed” Errors",
 "meta": "What “Failed to import”, “Duplicate pack detected” and “Not a valid zip archive” mean in Minecraft Bedrock, and the order in which to fix them.",
 "card": "What each error message means, and the quickest fix for it.",
 "keys": "failed to import duplicate pack detected not a valid zip archive unknown pack name error",
 "intro": ["Minecraft's import messages are short, but each one points to a different cause. Find yours in the table, then follow the matching section."],
 "body": [
  ("messages", "Find your message", [
    ("table", "Import messages", ["Message", "Usual cause", "Go to"], [
      ["Duplicate pack detected", "The pack is already installed", '<a href="#duplicate">Duplicate pack</a>'],
      ["Not a valid zip archive", "The download is damaged, or it isn't a pack", '<a href="#archive">Broken file</a>'],
      ["Failed to import, without a reason", "Wrong version, wrong packaging or a mistake in the pack", '<a href="#general">No reason given</a>'],
      ["Nothing happens at all", "Another app opened the file", '<a href="#nothing">Nothing happens</a>']])]),
  ("duplicate", "Duplicate pack detected", [
    ("p", "First check whether it's already installed, because then you're done. Look in a world's Behavior Packs list."),
    ("p", "If you're trying to update: Minecraft compares the pack's ID and version number. A higher version should replace the old one, but if you still get this message, remove the old pack yourself."),
    ("steps", ["Deactivate the old pack in your worlds.", "Open Settings, then Storage.", "Find the pack, select it and tap the trash can. Do this for the behavior pack and the resource pack.", "Close Minecraft completely, open it and import the new file."]),
    ("tip", f"The two {P('addons/smart-builder', 'Smart Builder')} downloads are a good example. The main and Legacy files contain the same resource pack, with the same ID and version. If you import both, the second one can report a duplicate. You only need one of them.")]),
  ("archive", "Not a valid zip archive", [
    ("steps", ["Delete the file and download it again. Wait until the download is completely finished.", "Compare its size with the size on the project page. A 499 KB addon that arrives as 12 KB is a saved web page, not the addon.",
               "Try another browser, or switch from mobile data to Wi-Fi.", "If you changed the file name, make sure that you only changed the ending."]),
    ("p", f"Got a {C('.zip')}? {T('file-types', 'See which ending it should have')} before you rename it.")]),
  ("general", "Failed to import, with no reason", [
    ("p", "Work through these in order. The first ones are the most common and the quickest."),
    ("steps", ["<strong>Compare versions.</strong> The addon's page shows the oldest Minecraft version it was made for. Update Minecraft if yours is older.",
               "<strong>Restart Minecraft.</strong> Close it completely, not just to the home screen, and import again.",
               "<strong>Check your free space.</strong> Packs are unpacked during the import and can be several times larger than the download. Smart Builder grows from 685 KB to about 1.8 MB.",
               f"<strong>Extract it.</strong> If the {C('.mcaddon')} contains two {C('.mcpack')} files, import them one by one.",
               "<strong>Test another addon.</strong> If that one imports, the problem is in the first file. Tell its creator which version and device you use."])]),
  ("nothing", "Nothing happens when you open the file", [
    ("list", ["<strong>Android:</strong> long-press the file, choose Open with and pick Minecraft.", "<strong>iPhone and iPad:</strong> use Share in the Files app, then choose Minecraft.", "<strong>Windows:</strong> right-click the file, choose Open with, then Minecraft.", "Open Minecraft first and wait for the main menu, then open the file again."])]),
 ],
 "faq": [("Will deleting a pack in Storage delete my world?", "No, but every world that uses the pack loses it. Import the new version before you open those worlds."),
         ("It imported, but it isn't in the list. Why?", "Look in the right place: skin packs are in the Dressing Room and maps in your worlds list. Addons are in the settings of a world.")],
 "related": ["file-types", "install-addons-android", "manage-storage"],
 "checked": "Checked in December 2026. The messages come from MCPEDL's guides and the version rule from Microsoft's documentation. The Smart Builder example was read from both files. " + DEVICES,
 "sources": [S_PEDL, S_MANIFEST]},
{
 "slug": "fix-missing-textures", "cat": "Fixing problems", "date": "2026-12-22",
 "h1": "How to fix missing textures in Bedrock addons",
 "title": "How to Fix Missing Textures in Minecraft Bedrock Addons",
 "meta": "Items without icons, purple and black blocks or strange item names in Minecraft Bedrock? Find out which pack is missing and how to fix it step by step.",
 "card": "No icons, purple blocks or odd item names: find the cause by what you see.",
 "keys": "purple black invisible no icon missing texture resource pack names tile item",
 "intro": ["When an addon works but looks wrong, the behavior pack is running and something is wrong with the resource pack. What you see on screen tells you where to look."],
 "body": [
  ("symptoms", "What do you see?", [
    ("table", "Symptoms and causes", ["You see", "Likely cause"], [
      ["No icons, and names such as " + C("item.addon:tool"), "The resource pack isn't active"], ["Purple and black squares on a few things", "The pack is active, but one picture is missing or replaced"],
      ["Everything was fine until an update", "The two packs are from different versions"], ["Only a friend sees it", "The friend didn't get the resource pack"], ["Textures from another pack", "Two packs change the same thing"]])]),
  ("steps", "Fix it step by step", [
    ("steps", ["Leave the world and open its settings.", "Open <strong>Resource Packs</strong> and look at the active list. If the addon's pack is missing, activate it.",
               "If it's already there, move it to the top of the active list.", "Check that both packs have the same version number. If they don't, delete both and import one fresh file.",
               "Restart Minecraft and load the world again."]),
    ("p", f"In {P('addons/smart-miner', 'Smart Miner')} the pack you're looking for is called “Smart Miner Resources”. Without it, every tool works but has no icon.")]),
  ("vibrant", "Special case: Vibrant Visuals", [
    ("p", f"A pack made for the normal look can look wrong when Vibrant Visuals is on. Turn Vibrant Visuals off in the video settings to compare. {P('addons/ryzen-glowing-ores', 'Ryzen Glowing Ores')} has a separate resource pack for it. Use one of the two, not both.")]),
  ("test", "Find out if another pack is to blame", [
    ("steps", ["Create a new world.", "Activate only this addon, with both of its packs.", "Look at the item again."]),
    ("p", f"If it looks right there, another pack in your main world is replacing its textures. Continue with {T('fix-pack-conflicts', 'fixing pack conflicts')}. If it's wrong there too, the file is incomplete or doesn't fit your Minecraft version. Download it again from the official page.")]),
 ],
 "faq": [("Will I lose my items while the textures are missing?", "No. The items come from the behavior pack. They look right again as soon as the resource pack is active."),
         ("Why did the textures disappear after I updated the addon?", "Often only the behavior pack was updated. Install both packs from the same release.")],
 "related": ["fix-pack-conflicts", "activate-packs", "multiplayer-addon-problems"],
 "checked": "Checked in December 2026 against Microsoft's resource pack documentation and my own addons' files and notes. " + DEVICES,
 "sources": [S_STACK, S_MANIFEST]},
{
 "slug": "fix-pack-conflicts", "cat": "Fixing problems", "date": "2026-12-22", "updated": "2026-12-23",
 "h1": "How to fix resource pack and addon conflicts",
 "title": "How to Fix Minecraft Bedrock Resource Pack Conflicts",
 "meta": "Why two Bedrock packs clash, how pack order decides which one wins, and how to find the conflict fast. With real examples of addons that overlap.",
 "card": "How pack order decides who wins, with real examples from my own addons.",
 "keys": "order priority stack overlap incompatible two addons hud same recipe",
 "intro": ["Two packs clash when both change the same thing. Minecraft doesn't warn you. It uses one of them and ignores the other, so half of an addon seems to be missing."],
 "body": [
  ("why", "Why it happens", [
    ("p", "Packs are stacked on top of each other. If two contain a file or item with the same name, the one applied last wins. In the active list, that's the pack nearer the top."),
    ("p", "The same goes for behavior packs. If two of them change creepers, only one version of the creeper exists in your world.")]),
  ("examples", "Real examples from my own addons", [
    ("p", "I compared the files of all my addons with each other. These are the ones that overlap:"),
    ("table", "Addons that change the same thing", ["Together", "What overlaps", "What to do"], [
      [P("addons/ryzen-dynamic-lights", "Dynamic Lights") + " and " + P("addons/ryzen-miner-helmets", "Miner Helmets"), "The Iron, Gold, Diamond and Netherite helmets have the same item names and texture files", "Use only one of them"],
      [P("addons/java-craft", "Java Craft") + ", " + P("addons/ryzen-hud-plus", "HUD+") + ", " + P("addons/ryzen-map-plus", "Map+") + " and " + P("addons/better-minimap", "Better Minimap"), "All four add to the same HUD screen file", "Pick one HUD. In Map+ you can switch to Compatibility style."],
      [P("addons/smart-miner", "Smart Miner") + " and " + P("addons/smart-storage-remastered", "Smart Storage"), "The basic backpack has the same recipe in both: leather around a chest", "You can only craft one of the two. The rest isn't affected."]]),
    ("p", "None of my addons change " + C("player.json") + ", a file that many combat and animation addons fight over.")]),
  ("find", "Find the conflict in any world", [
    ("steps", ["Make a copy of the world and work in the copy.", "Deactivate half of your addons. Always switch both packs of an addon together.", "Start the world. Is the problem gone? Then it's in the half you turned off. If not, it's in the other half.", "Halve that group again until one addon is left.", "Turn everything back on except that one, to be sure."]),
    ("p", "With 8 addons, this takes 3 rounds instead of 8.")]),
  ("fix", "Fix it", [
    ("steps", ["<strong>Change the order.</strong> Move the pack that should win to the top of the active list, and do the same for its behavior pack.", "<strong>Look for a setting.</strong> HUD and visual addons often have a compatibility mode, or let you turn parts off.", "<strong>Choose one.</strong> If both change the same mob, item or screen, no order gives you both."]),
    ("warn", "Don't remove an addon from your main world just to test. Its blocks and items can disappear. Use a copy.")]),
 ],
 "faq": [("Do global resource packs clash with a world's packs?", "They can. If they change the same texture, the world's own pack normally wins. Turn off your global packs while you test."),
         ("How many addons can I use at once?", "There's no fixed number. It depends on what they do and on your device. Performance usually gets worse before anything breaks, so add them one by one.")],
 "related": ["fix-missing-textures", "activate-packs", "multiplayer-addon-problems"],
 "checked": "Checked in December 2026 against Microsoft's documentation on pack stacking. The overlaps were found by comparing the files, not by playing every combination.",
 "sources": [S_STACK, S_COOP]},
{
 "slug": "multiplayer-addon-problems", "cat": "Multiplayer", "date": "2026-12-22",
 "h1": "How to fix addon problems in Bedrock multiplayer",
 "title": "How to Fix Addon Problems in Bedrock Multiplayer",
 "meta": "Who needs the addon when you play together, why friends get stuck downloading packs, and how addons work on Realms, servers and consoles in Bedrock.",
 "card": "Who needs the addon, stuck downloads, Realms, servers and consoles.",
 "keys": "friends join realms server console xbox playstation switch download packs stuck host lan",
 "intro": ["In Bedrock, addons belong to the world, not to the player. Most multiplayer trouble makes sense once you know that only the host has to install anything."],
 "body": [
  ("who", "Who needs the addon?", [
    ("table", "Where to install it", ["You play on", "Who installs it", "What friends do"], [
      ["A friend's world", "The host, on that world", "Join and accept the pack download"], ["A Realm", "The Realm owner, on the Realm's world", "Join. The packs are downloaded and applied automatically"],
      ["Your own server", "The server owner", "Join and accept the download"], ["A featured server", "Nobody. Your behavior packs don't work there", "Nothing"]]),
    ("p", "Installing an addon on your own phone doesn't bring it into someone else's world.")]),
  ("stuck", "Friends are stuck on the pack download", [
    ("p", "Behavior packs are always needed to join, so the download can't be skipped. The more addons a world has, the longer it takes, and players have reported that worlds with many addons can get stuck here."),
    ("steps", ["Check that everyone plays the same Minecraft version.", "Let the friend free some storage and use a stable connection.", "Let friends join before you add a lot of packs. Then add a few at a time and have them rejoin after each batch.", "Remove packs you don't use from the world. They're downloaded too.", "If one friend still can't join, test with only one small addon active."]),
    ("tip", f"Size matters here. Most of my addons are under 1 MB, but {P('addons/ryzen-backpacks', 'Ryzen Backpacks')} is 4.5 MB.")]),
  ("looks", "It works for you, but looks wrong for a friend", [
    ("p", f"The friend is missing the resource pack. Check that it's active in the world settings and not only in your own Global Resources, which nobody else receives. Then let the friend rejoin. More in {T('fix-missing-textures', 'fixing missing textures')}.")]),
  ("settings", "A friend can't open an addon's menu", [
    ("p", "That's often on purpose. Some addons let only operators change settings, so one player can't change the world for everyone:"),
    ("table", "Who can change settings", ["Addon", "Settings"], [
      [P("addons/ryzen-glowing-ores", "Ryzen Glowing Ores"), "Operators only, one setting for the world"], [P("addons/health-bar", "Health Bar"), "Operators decide whether players may change their own"],
      [P("addons/ryzen-vein-miner", "Vein Miner") + ", " + P("addons/ryzen-hud-plus", "HUD+") + ", " + P("addons/ryzen-map-plus", "Map+") + ", " + P("addons/better-minimap", "Better Minimap"), "Each player has their own"], [P("addons/ryzen-tree-capitator", "Tree Capitator"), "One setting for everyone"]]),
    ("p", "To make a friend an operator, open the player list while you're in the world and change their permission. Only do that for people you trust, because operators can also use commands.")]),
  ("console", "Playing on Xbox, PlayStation or Switch", [
    ("p", "A console can't open downloaded addon files, but it can join a world that has them:"),
    ("steps", ["On a Windows PC, set up the world with the addon and test it.", "Upload that world to your Realm.", "Start Minecraft on the console and join the Realm."])]),
 ],
 "faq": [("Does everyone lose achievements?", "Yes, for as long as they play in that world. A world with an addon from outside the Marketplace can't give achievements to anyone."),
         ("Do friends keep the addon after they leave?", "The packs are stored on their device for that world. They can't use them in their own worlds that way. For that, they need to install the addon themselves.")],
 "related": ["activate-packs", "fix-missing-textures", "fix-pack-conflicts"],
 "checked": "Checked in December 2026 against Microsoft's console instructions, Mojang's article on achievements and player reports about stuck downloads. The settings table comes from the addons' own files and descriptions.",
 "sources": [S_START, S_ACH]},
{
 "slug": "manage-storage", "cat": "Storage and backups", "date": "2026-12-22",
 "h1": "How to manage Minecraft Bedrock storage and addon files",
 "title": "Manage Minecraft Bedrock Storage, Packs and Backups",
 "meta": "Remove old packs in the right order, find out where Minecraft Bedrock keeps its files and back up your worlds on Android, iPhone and Windows.",
 "card": "Clean up packs in the right order, and back up worlds before you do.",
 "keys": "delete packs space cache backup world export com.mojang folder uninstall android data update",
 "intro": ["Old packs pile up quickly when you try a lot of addons. Cleaning up is easy, but on a phone your worlds live inside the app, and a wrong tap can delete them. So start with the backup."],
 "body": [
  ("backup", "Back up your worlds first", [
    ("h3", "Windows"),
    ("p", "Open the world's settings and choose <strong>Export World</strong>. You get a " + C(".mcworld") + " file that you can keep anywhere and open on another device."),
    ("h3", "Android"),
    ("p", "Players report that Android has no Export World button, and newer Android versions keep other apps out of Minecraft's folder. These options remain:"),
    ("list", ["<strong>Copy the world</strong> in its settings. That protects you when you test an addon, but not if you lose the phone or delete the app.", "<strong>Upload it to a Realm</strong> if you have one, then download it on another device.", "<strong>Keep the original file</strong> of any map you downloaded."]),
    ("h3", "iPhone and iPad"),
    ("p", "In the Files app, look under On My iPhone or On My iPad for the Minecraft folder. Worlds are in " + C("games/com.mojang/minecraftWorlds") + ". Copy the whole folder of a world, not single files."),
    ("warn", "Deleting Minecraft from a phone deletes its worlds too. Clearing the app's data does the same, and some players have also lost worlds with their phone's “clean up” or “clear cache” tools.")]),
  ("clean", "Remove an addon you no longer use", [
    ("steps", ["Make a copy of each world that uses it.", "Empty its chests and backpacks in the game.", "Deactivate both packs in the world settings.", "Open Settings, then Storage.", "Select the behavior pack and the resource pack and tap the trash can."]),
    ("p", "If you delete a pack while a world still uses it, that world opens without the addon. Its custom blocks and items are then missing.")]),
  ("update", "Update an addon without losing anything", [
    ("steps", ["Copy the world.", "Import the new file. A higher version number replaces the old pack.", "Open the world's settings and check that the new version is active, in both lists.", f"If Minecraft reports a duplicate, follow {T('fix-import-failed', 'the steps for that message')}."]),
    ("p", "Keep the old addon file until the new version has worked for a while.")]),
  ("where", "Where the files are", [
    ("table", "Minecraft's data folder", ["Device", "Location"], [
      ["Windows, 1.21.120 and newer", "Packs: " + C("%appdata%\\Minecraft Bedrock\\users\\shared\\games\\com.mojang")],
      ["Windows, older versions", C("%localappdata%\\Packages\\Microsoft.MinecraftUWP_8wekyb3d8bbwe\\LocalState\\games\\com.mojang")],
      ["Android", C("Android/data/com.mojang.minecraftpe/files/games/com.mojang") + ", usually not reachable with other apps"]]),
    ("p", "On newer Windows versions, worlds are stored per account in the same " + C("users") + " folder, not under " + C("shared") + ". A copy of the shared folder alone doesn't include them."),
    ("p", "World folders have random names. Open " + C("levelname.txt") + " inside one to see which world it is.")]),
  ("space", "What takes up space?", [
    ("p", "Rarely the addons. All 16 of mine together are about 8 MB. Worlds you've explored a lot are usually much bigger, and so are texture packs with high resolution. The Storage page shows the size of each, so delete there instead of guessing.")]),
 ],
 "faq": [("Can I delete the downloaded .mcaddon file after installing?", "Yes. Minecraft made its own copy. Keep it if you may need that version again."),
         ("Does copying a world copy its addons?", "The copy uses the same packs, which are still stored in Minecraft. If you delete the packs, both worlds lose them.")],
 "related": ["fix-import-failed", "activate-packs", "install-maps-android"],
 "checked": "Checked in December 2026. Windows folders come from Microsoft's documentation. The notes about Android come from player reports, because there's no official page about it that I could confirm. " + DEVICES,
 "sources": [S_WIN, S_MANIFEST]},
{
 "slug": "oneblock-beyond-phases", "cat": "Map guides", "date": "2026-12-22",
 "h1": "ONEBLOCK: BEYOND: all 35 phases, guardians and upgrades",
 "title": "OneBlock Beyond Guide: All 35 Phases and Guardians",
 "meta": "Every phase of ONEBLOCK: BEYOND with the number of blocks to break, the main blocks you get, all 17 guardians with their loot, and when upgrades unlock.",
 "card": "How long each phase takes, what it gives you, and which guardians to prepare for.",
 "keys": "oneblock one block phase list guardian boss upgrades prestige chapters loot map",
 "intro": ["In " + P("maps/oneblock-beyond", "ONEBLOCK: BEYOND") + " you break one block again and again, and it changes as you go. This guide lists what's coming, so you know when to save up, when to arm yourself and when it's worth waiting for a material."],
 "body": [
  ("phases", "All 35 phases", [
    ("p", "The number is how often you have to break the block before the next phase starts. The last column shows the blocks you'll see most. Every phase also has rarer ones, chests and mobs."),
    ("table", 'Beginning', ["Phase", "Blocks to break", "Most common blocks"], [['1. Beginning', '60', 'Grass block, dirt, oak log'], ['2. Forest', '100', 'Oak log, birch log, dirt, grass block, stone'], ['3. Snow', '130', 'Snow, spruce log, stone'], ['4. Desert', '150', 'Sand, sandstone'], ['5. Jungle', '170', 'Jungle log, jungle leaves, grass block, dirt']]),
    ("table", 'Resource Expansion', ["Phase", "Blocks to break", "Most common blocks"], [['6. Lush Caves', '200', 'Moss block, stone, clay'], ['7. Dripstone', '220', 'Dripstone block, stone'], ['8. Deep Dark', '240', 'Deepslate, sculk, cobbled deepslate'], ['9. Ocean', '250', 'Prismarine, sand, gravel'], ['10. Mushroom', '260', 'Mycelium, red mushroom block, brown mushroom block']]),
    ("table", 'Advanced Mining', ["Phase", "Blocks to break", "Most common blocks"], [['11. Copper', '280', 'Stone, copper ore'], ['12. Iron', '300', 'Stone, iron ore'], ['13. Gold', '320', 'Stone, gold ore'], ['14. Redstone', '340', 'Stone, redstone ore, tuff'], ['15. Diamond', '360', 'Deepslate, stone, tuff']]),
    ("table", 'Dangerous Lands', ["Phase", "Blocks to break", "Most common blocks"], [['16. Badlands', '380', 'Red sand, terracotta, orange terracotta'], ['17. Frozen Peaks', '400', 'Packed ice, snow, stone'], ['18. Swamp', '420', 'Mud, mangrove log, grass block, clay'], ['19. Ancient Ruins', '440', 'Stone bricks, sandstone, cobblestone, mud bricks'], ['20. Woodland', '460', 'Dark oak log, dark oak planks, cobblestone']]),
    ("table", 'The Nether', ["Phase", "Blocks to break", "Most common blocks"], [['21. Nether Wastes', '480', 'Netherrack'], ['22. Crimson Forest', '500', 'Crimson nylium, crimson stem, netherrack'], ['23. Warped Forest', '520', 'Warped nylium, warped stem, netherrack'], ['24. Soul Sand Valley', '540', 'Soul sand, soul soil'], ['25. Basalt Deltas', '560', 'Basalt, blackstone']]),
    ("table", 'Endgame', ["Phase", "Blocks to break", "Most common blocks"], [['26. Stronghold', '600', 'Stone bricks, mossy stone bricks, cracked stone bricks, cobblestone'], ['27. The End', '650', 'End stone, obsidian'], ['28. End City', '700', 'Purpur block, purpur pillar'], ['29. Dragon Realm', '750', 'Obsidian, end stone, blackstone'], ['30. Ultimate End', '800', 'End stone, purpur block, end stone bricks, amethyst block']]),
    ("table", 'Bonus Worlds', ["Phase", "Blocks to break", "Most common blocks"], [['31. Cherry Blossom', '650', 'Cherry log, cherry leaves, grass block'], ['32. Crystal Caves', '700', 'Amethyst block, calcite, smooth basalt'], ['33. Volcanic Lands', '750', 'Basalt, magma block, blackstone'], ['34. Magical Forest', '800', 'Moss block, flowering azalea leaves, pale oak log, birch log'], ['35. Ultimate Paradise', '1,000', 'Grass block, cherry log, moss block, sand']]),
    ("p", "Together that's 15,480 blocks. Ultimate Paradise doesn't end: each time you clear it, you gain a prestige level and it starts again.")]),
  ("guardians", "The guardians", [
    ("p", "17 phases have a guardian, a named mob with extra health. These are the ones to prepare for, and what they drop:"),
    ("table", "Guardians and their loot", ["Guardian", "Phase", "Drops"], [['Mesa Marauder', 'Badlands', '8 gold ingots, 2 diamonds'], ['Frostbite Archer', 'Frozen Peaks', '8 emeralds, 8 blue ice, 2 diamonds'], ['Bog Hag', 'Swamp', "12 bottles o' enchanting, 8 slimeballs, 2 diamonds"], ['Ruin Sentinel', 'Ancient Ruins', '10 emeralds, 3 diamonds'], ['Mansion Evoker', 'Woodland', '12 emeralds, 3 diamonds'], ['Inferno Sentinel', 'Nether Wastes', '6 blaze rods, 1 block of gold, 3 diamonds'], ['Crimson Brute', 'Crimson Forest', '2 blocks of gold, 1 netherite scrap'], ['Void Stalker', 'Warped Forest', '8 ender pearls, 1 netherite scrap'], ['Soul Reaper', 'Soul Sand Valley', '1 wither skeleton skull, 2 ghast tears, 3 diamonds'], ['Molten King', 'Basalt Deltas', '2 netherite scraps, 8 magma cream'], ['Stronghold Keeper', 'Stronghold', '4 eyes of ender, 4 diamonds'], ['End Sentinel', 'The End', '8 ender pearls, 4 diamonds, 1 end crystal'], ['Spire Keeper', 'End City', '4 shulker shells, 4 diamonds'], ['Dragonfire Herald', 'Dragon Realm', "4 dragon's breath, 2 end crystals, 5 diamonds"], ['Void Champion', 'Ultimate End', '1 netherite ingot, 6 diamonds, 1 totem of undying'], ['Caldera Titan', 'Volcanic Lands', '3 netherite scraps, 8 magma cream, 4 diamonds'], ['Paradise Sovereign', 'Ultimate Paradise', '2 netherite ingots, 1 enchanted golden apple, 1 totem of undying']]),
    ("warn", "The first guardian waits in phase 16, the Badlands. Have iron armor, a shield and a fenced fighting area ready by then.")]),
  ("upgrades", "Island upgrades", [
    ("p", "The guidebook menu also offers upgrades that build something on or next to your island. Each one becomes available at a certain phase:"),
    ("table", "When upgrades unlock", ["Upgrade", "From phase"], [['Island Expansion I', '2'], ['Flower Garden', '2'], ['Farm Plot', '2'], ['Tree Grove', '3'], ['Fishing Pond', '4'], ['Animal Pen', '5'], ['Storage Vault', '6'], ['Lantern Posts', '8'], ['Island Expansion II', '11'], ['Villager Trading Post', '19'], ['Nether Gate', '21'], ['End Gate', '27'], ['Crystal Garden', '32']]),
    ("tip", "Farm Plot and Island Expansion are the best early choices. One feeds you, and the other gives you room to fight and build.")]),
  ("mystery", "Treasure and Mystery Blocks", [
    ("p", "From time to time the block turns into something special. A Treasure Block is simply good loot. A Mystery Block is a gamble:"),
    ("table", "What a Mystery Block can do", ["Event", "Effect"], [["Treasure Rain", "Loot falls from the sky"], ["XP Fountain", "Experience orbs"], ["Fortune Surge", "The next 15 blocks drop bonus loot"], ["Healing Bloom", "Heals you"], ["Ambush", "Mobs attack the island"]]),
    ("tip", "Open Mystery Blocks with a sword in your hotbar and full health, just in case.")]),
  ("plan", "A simple plan", [
    ("steps", ["<strong>Phases 1 to 5:</strong> collect wood, saplings and dirt. Build a wide platform, so that drops don't fall into the void.", "<strong>Phases 6 to 10:</strong> set up a farm and a mob-proof storage area. The Deep Dark comes in phase 8.", "<strong>Phases 11 to 15:</strong> keep every ore. You need full iron or diamond armor for what follows.", "<strong>Phases 16 to 20:</strong> five guardians in a row. Bring a bow and food.", "<strong>From phase 21:</strong> carry fire resistance. The Nether Gate and End Gate upgrades open the real dimensions."])]),
 ],
 "faq": [("Does progress count for everyone?", "Yes. The phase belongs to the island, and everyone who breaks the block moves it forward."), ("Where do I see how far I am?", "In the bar on your screen. If it's hidden, type /oneblock:hud. /oneblock:info shows the current phase.")],
 "related": ["skyblock-walkthrough", "install-maps-android", "manage-storage"],
 "checked": "All numbers, blocks, guardians and upgrades were read from the files of version 1.0.0, published on November 30, 2026. The tips are advice, not rules.",
 "sources": [("ONEBLOCK: BEYOND on MCPEDL", "https://mcpedl.com/oneblock-beyond/")]},
{
 "slug": "skyblock-walkthrough", "cat": "Map guides", "date": "2026-12-22",
 "h1": "Skyblock Survival walkthrough: all 7 islands",
 "title": "Skyblock Survival Walkthrough: All 7 Islands",
 "meta": "A route through Skyblock Survival: what's in the starter chest, where each island is, how to repair the portal and how to reach the End. With coordinates.",
 "card": "Where to build next, what each island gives you, and how to reach the dragon.",
 "keys": "skyblock islands coordinates portal ender dragon music discs starter chest challenges map",
 "intro": [P("maps/skyblock-survival", "Skyblock Survival") + " comes with a Guide & Challenge Log in the first chest. Many players lose the book or skip it. This walkthrough follows the same order, with the directions and coordinates from the map itself."],
 "body": [
  ("start", "1. Starter Island (0, 65, 0)", [
    ("p", "You have one oak tree, a small pond, a cobblestone generator and a chest with 3 bread, 2 apples, 4 dirt, 3 bone meal, a bucket, an oak sapling, seeds, sugar cane and mushrooms."),
    ("steps", ["Plant the sapling before you cut the only tree, and use the bone meal on it.", "Mine the cobblestone in the generator, south of where you start. It grows back.", "Craft a furnace and a stone pickaxe.", "Place the dirt as farmland next to the pond.", "Light the island before the first night."]),
    ("warn", "Never dig out the boulder over the lava. It keeps the lava where it belongs.")]),
  ("forest", "2. Forest Island (31, 64, -5)", [
    ("p", "<strong>Way:</strong> build about 10 blocks east from the signpost and one block down. Lanterns mark every crossing."),
    ("list", ["Birch and spruce saplings, carrots, potatoes and beetroot seeds are in the old cabin.", "Spawn eggs for two cows, two sheep and two chickens are in the barrel by the pen. Breed them with wheat and seeds.", "Dig under the stump. Something is hidden there."])]),
  ("desert", "3. Desert Island (36, 62, 36)", [
    ("p", "<strong>Way:</strong> about 21 blocks south from the Forest Island and two blocks down."),
    ("list", ["The Lava Well refills by itself. Dripstone drips lava into a cauldron, and you take it with a bucket.", "Smelt sand into glass for bottles. You'll need them for potions.", "Look for an X in the sand."])]),
  ("snow", "4. Snow Island (10, 71, 76)", [
    ("p", "<strong>Way:</strong> about 23 blocks south-west from the Desert Island and nine blocks up."),
    ("list", ["The igloo has a hidden basement with a cure cell. Put the zombie villager egg in it, throw the splash potion of weakness and use the golden apple.", "A cured villager trades with you, which is worth a lot on a map with so few resources.", "Look under the ice too."])]),
  ("jungle", "5. Jungle Island (-40, 79, 96)", [
    ("p", "<strong>Way:</strong> about 28 blocks west from the Snow Island and eight blocks up."),
    ("p", "Here you find cocoa, bamboo, melons, a temple and the ruined portal. The portal lacks three obsidian blocks:"),
    ("steps", ["Bring a bucket of lava from the Desert Island and a bucket of water.", "Pour lava into the gap in the frame, then let water flow over it. It turns into obsidian.", "Do this three times.", "Light the portal with flint and steel."]),
    ("tip", "Build a small mold of dirt around the gap first, so that the lava can't run away.")]),
  ("nether", "6. Nether Island", [
    ("steps", ["Go east to the Blaze Outpost and collect at least 10 blaze rods.", "Grow nether wart and brew a potion. Fire resistance is the most useful one here.", "Build north to the Basalt Spire. On top is the gate to the End Island.", "Light the gate with flint and steel."]),
    ("p", "One block in the Nether is eight in the Overworld. A portal on any of your islands leads back to the Nether Island, which makes a good shortcut.")]),
  ("end", "7. End Island (-40, 89, -384)", [
    ("steps", ["Craft eyes of ender from blaze powder and ender pearls. Ten of the twelve frames are empty.", "Fill the portal and jump in.", "Defeat the Ender Dragon and bring the egg home."]),
    ("p", "The Champion's Vault on this island is for the winner. You need a diamond pickaxe to get in. What's inside is a surprise.")]),
  ("collect", "Things to collect", [
    ("p", "The starter island has a trophy board and a jukebox. Bring something from each island for the frames:"),
    ("table", "Tokens for the trophy board", ["Island", "Token"], [["Forest", "Birch sapling"], ["Desert", "Cactus"], ["Snow", "Snowball"], ["Jungle", "Cocoa beans"], ["Nether", "Nether wart"], ["End", "Chorus fruit"]]),
    ("p", "There's also a music disc hidden on every island after the first: Far, 13, Mall, Cat, Pigstep and Otherside.")]),
 ],
 "faq": [("I fell into the void. Are my items gone?", "Yes. Falling means losing what you carry. Leave valuables in a chest before you build a bridge."),
         ("Can I play it with friends?", "Yes. You share the island and its chests, and each player can tick a page in the challenge book."),
         ("I've run out of dirt or saplings.", "Leaves drop saplings, and wandering traders sell saplings and sand.")],
 "related": ["oneblock-beyond-phases", "install-maps-android", "manage-storage"],
 "checked": "Coordinates, distances, chest contents and the order of the islands were read from the signs, chests and the challenge book in the map file published on November 10, 2026.",
 "sources": [("Skyblock Survival on MCPEDL", "https://mcpedl.com/skyblock-survival-787/")]},
]
