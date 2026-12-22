# Accessibility audit (stage 7)

22 December 2026. axe-core (WCAG 2.0 to 2.2 A and AA, plus best practices) on 53 pages at 375 and 1366 px, and scripted keyboard tests. This isn't a claim of full WCAG conformance: automatic tests find only part of the problems, and nobody tested with a screen reader.

## Found and fixed
1. **Keyboard users couldn't get past the homepage search box.** Reaching it with Tab opened the search panel by itself. It now opens only on a click or typing.
2. **Focus could leave the open search panel** with Tab. It now stays inside until the panel is closed.
3. **Search results weren't announced.** The number of results is now a status message. Removed `listbox` and `option` roles that didn't match how the list works.
4. **The search boxes showed focus only by a border color.** They have a ring now.

## Passed
- axe-core: no violations on any page.
- 441 tab stops on 6 page types: all visible, none covered by the header, all with a focus indicator.
- Journey by keyboard only: home, addons, a project, install tutorial, development, search, FAQ, download link.
- Skip link, Escape in menu and search, focus returns to where it was.
- 200% zoom, wider text spacing (WCAG 1.4.12), reduced motion, tap targets of at least 24 px.
- Form errors: linked to their field, focus moves to the first error.

## Remaining
- Test with TalkBack on Android and VoiceOver on iPhone.
- Many pictures from MCPEDL contain small text. Recipes and settings are therefore also written on the page.
