# Final QA report (stage 8)

22 December 2026. 55 pages: 54 indexable plus the 404 page.

## Issues found and fixed
| Priority | Issue | Fix |
|---|---|---|
| High | About claimed that ads are kept away from download buttons. Google's automatic ads choose their own places | Corrected the text |
| Medium | The maps had a guide book, 35 phases and 17 guardians that the site didn't explain | Two guides written from the map files |
| Medium | Minecraft's usage guidelines ask for a contact method that isn't only a chat or forum | Email address in every footer |
| Low | Skin pages named only some of the 100 skins | Complete lists |
| Low | British and American spelling mixed, links in the maps table without underline | Fixed |

No critical issues.

## Tests
| Test | Result |
|---|---|
| 14 visitor journeys on desktop and phone (30 checks) | Passed |
| Internal links, anchors, pictures, console errors, HTML validation | Passed |
| axe-core on 55 pages, 10 widths from 320 to 1920 px | Passed |
| Titles, descriptions, canonicals, structured data, sitemap, robots.txt | Passed |
| Search, filters, copy buttons, bug report helper, keyboard use | Passed |
| 21 projects: file names on the site equal the newest files on MCPEDL | Passed |
| 21 MCPEDL pages open | Passed |
| 21 CurseForge pages | Not confirmed: CurseForge blocks automatic visitors. Links unchanged since the start |
| Secrets, private email address, real name in the current files | None found |
| Statistics job | Last run successful. GitHub starts it every 5 to 14 hours instead of every 3 |

Lighthouse (phone, stage 7): 100 on four page types, without ads.

## Not tested
Firefox, real phones, screen readers, live ads, and whether the Discord invite is still valid.
Links that couldn't be opened from the test environment: Google policy and ad settings, aboutads.info, youronlinechoices.eu, GitHub's privacy statement, Blockbench, Bedrock Wiki, npm.

## Remaining
See `ADSENSE_READINESS_REPORT.md` and `CONTENT_AUDIT_REPORT.md`.
