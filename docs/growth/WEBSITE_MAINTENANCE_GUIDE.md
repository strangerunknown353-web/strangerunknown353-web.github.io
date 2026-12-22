# Maintenance

## Runs by itself
| Job | When | If it fails |
|---|---|---|
| Update download stats | every few hours | Old numbers stay. After two days of failures, MCPEDL has probably changed its pages |
| Check site: links, titles, pictures, builder | after every change | GitHub sends you an email. Forward it to Claude |
| Check site: new files on MCPEDL | Mondays | The same. It usually means that a project page needs an update |

GitHub pauses scheduled jobs after 60 days without changes in the repository. The statistics job makes changes, so this shouldn't happen.

## When something changes
| Change | Pages to check |
|---|---|
| New Minecraft version | `TESTED` in `build.py`, tutorials on installing, turning on packs and storage |
| New script version | Tables in `development/api-versions`, `SERVER` and `UI` in `inspect_pack.py` |
| New project version | Its page. For the maps also their guides, for Custom Swords the recipe table |
| Menus look different | `tutorials/activate-packs`, `install-addons-android`, `manage-storage` |
| New or removed outside service | Privacy page |

Set `updated` on a tutorial only when its content really changed. The sitemap date follows by itself.

## Every three months
Say "Refresh", open three tutorials on your phone and compare them with the game, and test one download.
