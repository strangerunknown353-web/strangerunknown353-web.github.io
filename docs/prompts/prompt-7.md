PROMPT 7 — PERFORMANCE, RESPONSIVENESS & ACCESSIBILITY

Project: CARBODIUMMC

Website: https://strangerunknown353-web.github.io/

You are continuing development of the existing CarbodiumMc website.

Your task is to complete Prompt 7 — Performance, Responsiveness & Accessibility according to the original nine-stage development roadmap.

1. REPOSITORY INSPECTION

Before making changes:

- Inspect the complete existing repository.
- Review work completed in Prompts 0–6.
- Inspect HTML, CSS, JavaScript and image assets.
- Review existing performance optimizations.
- Inspect responsive layouts and navigation.
- Review accessibility implementation.
- Check existing SEO metadata and structured data.
- Identify unnecessary dependencies and scripts.
- Review GitHub Pages deployment compatibility.

Create a baseline performance and accessibility report.

Do not rebuild the website or replace existing components unnecessarily.

2. PERFORMANCE OPTIMIZATION

Improve website loading speed while preserving existing functionality.

Images

- Identify oversized images.
- Optimize image file sizes.
- Use WebP or AVIF where appropriate, retaining suitable fallbacks if needed.
- Preserve image quality.
- Add width and height attributes.
- Implement lazy loading for below-the-fold images.
- Prioritize important above-the-fold images.
- Avoid lazy-loading the main hero image when it should load immediately.
- Use responsive image techniques where beneficial.

CSS

- Identify unused or duplicated CSS.
- Reduce unnecessary stylesheet size.
- Consolidate duplicated styles carefully.
- Remove unused rules only after checking actual usage.
- Minimize render-blocking CSS where practical.
- Preserve the existing visual identity.

JavaScript

- Identify unnecessary JavaScript.
- Remove unused scripts only after dependency inspection.
- Defer or asynchronously load non-critical scripts where appropriate.
- Avoid unnecessary DOM operations.
- Reduce expensive event listeners.
- Optimize search, filtering and navigation functionality.
- Prevent JavaScript errors.

Fonts and External Resources

- Review font loading.
- Use suitable font-display settings.
- Avoid unnecessary external requests.
- Optimize resource loading.
- Avoid adding unnecessary third-party dependencies.

3. MOBILE RESPONSIVENESS

Ensure the entire website works properly on mobile devices.

Test and improve:

- Homepage.
- Navigation menu.
- Project catalogues.
- Individual project pages.
- Tutorial pages.
- Development articles.
- About page.
- Contact page.
- Privacy Policy.
- Terms and Disclaimer.
- Download sections.
- Footer.

Requirements:

- Mobile-first layouts.
- No horizontal overflow.
- Readable typography.
- Appropriate spacing.
- Properly sized buttons.
- Touch-friendly navigation.
- Responsive images.
- Properly fitting tables and code blocks.
- Consistent layouts across screen sizes.

Test representative viewport sizes, including:

- 320px.
- 360px.
- 390px.
- 430px.
- 768px.
- 1024px.
- 1366px.

Do not assume responsive behavior works without testing it.

4. DESKTOP RESPONSIVENESS

Improve the desktop experience.

Check:

- Content width.
- Navigation spacing.
- Project card grids.
- Article readability.
- Image proportions.
- Sidebar behavior where applicable.
- Footer alignment.
- Large-screen layouts.

Avoid excessively wide text paragraphs.

Maintain consistent spacing and typography.

5. CORE WEB VITALS

Audit and improve relevant Core Web Vitals.

Focus on:

Largest Contentful Paint (LCP)

- Optimize the main content image or hero element.
- Reduce unnecessary resource loading delays.
- Improve critical resource delivery.

Cumulative Layout Shift (CLS)

- Reserve image dimensions.
- Prevent unexpected content movement.
- Avoid unstable font and banner loading.

Interaction to Next Paint (INP)

- Reduce expensive JavaScript execution.
- Optimize interaction handlers.
- Avoid blocking the main thread unnecessarily.

Use Lighthouse or other suitable tools where available.

Record actual measurements and testing conditions.

Do not invent performance scores or claim improvements without evidence.

6. ACCESSIBILITY IMPROVEMENTS

Review the website against WCAG 2.2 AA principles where practical.

Implement improvements including:

Navigation

- Keyboard-accessible navigation.
- Visible focus indicators.
- Logical tab order.
- Appropriate accessible names.
- Functional mobile menu controls.

Content

- Logical heading hierarchy.
- Descriptive link text.
- Meaningful image alt attributes.
- Correct language declaration.
- Appropriate semantic HTML.

Visual Accessibility

- Adequate text contrast.
- Readable font sizes.
- Clear interactive states.
- Avoid relying on color alone to communicate information.

Forms

- Properly associated labels.
- Clear validation messages.
- Accessible error information.
- Keyboard accessibility.

Interactive Components

- Accessible buttons.
- Appropriate ARIA attributes where necessary.
- Correct expanded and collapsed states.
- Keyboard-operable controls.

Do not add unnecessary ARIA attributes when native HTML already provides the required accessibility.

7. LAYOUT STABILITY AND USER EXPERIENCE

Improve:

- Loading placeholders where useful.
- Image aspect-ratio handling.
- Navigation stability.
- Content spacing.
- Button consistency.
- Article readability.
- Download section clarity.
- Error and empty states.

Fix visual defects without introducing unnecessary animations or decorative effects.

Respect reduced-motion preferences using "prefers-reduced-motion" where animations exist.

8. BROWSER COMPATIBILITY

Check compatibility with major modern browsers where testing tools are available.

Consider:

- Chrome.
- Firefox.
- Edge.
- Safari.
- Android mobile browsers.

Avoid relying on unsupported experimental APIs.

Maintain compatibility with static GitHub Pages hosting.

9. PERFORMANCE AND ACCESSIBILITY TESTING

Use available testing infrastructure.

Run appropriate checks such as:

- Lighthouse.
- PageSpeed Insights where accessible.
- HTML validation.
- CSS validation.
- Accessibility audits.
- Broken-link checks.
- Browser console checks.
- Responsive viewport tests.

Test important user journeys:

1. Open the homepage.
2. Navigate to an addon.
3. Open a project documentation page.
4. Follow installation instructions.
5. Open a tutorial.
6. Navigate to development resources.
7. Use search or filtering if available.
8. Follow a download link.
9. Navigate using keyboard controls.

Record:

- Baseline measurements.
- Final measurements.
- Testing tools.
- Testing conditions.
- Failed checks.
- Remaining limitations.

Do not report tests that were not actually executed.

10. REGRESSION PREVENTION

Verify that:

- Existing project pages remain accessible.
- Download links remain functional.
- Tutorial navigation works.
- Development resources remain accessible.
- SEO metadata remains intact.
- Structured data remains valid.
- Sitemap.xml remains correct.
- robots.txt remains accessible.
- Existing JavaScript features still work.
- GitHub Pages deployment remains functional.

Fix regressions before completing the stage.

11. DOCUMENTATION

Create or update the following documentation, adapting filenames to existing conventions:

- "PERFORMANCE_AUDIT.md"
- "ACCESSIBILITY_AUDIT.md"
- "RESPONSIVENESS_REPORT.md"

Include:

- Baseline findings.
- Optimizations performed.
- Files modified.
- Performance measurements.
- Responsive testing results.
- Accessibility improvements.
- Browser compatibility findings.
- Remaining issues.
- Recommended future optimizations.

12. IMPORTANT RESTRICTIONS

- Do not rebuild the website.
- Do not remove useful existing functionality.
- Do not change the existing domain.
- Do not introduce unnecessary dependencies.
- Do not sacrifice visual quality for performance.
- Do not remove important content to improve performance scores.
- Do not fabricate Lighthouse scores.
- Do not claim WCAG compliance without sufficient testing.
- Do not introduce server-side requirements.
- Preserve GitHub Pages compatibility.
- Ask before destructive changes.

13. FINAL DELIVERABLES

When Prompt 7 is completed, provide:

1. Baseline performance audit.
2. Performance optimizations implemented.
3. Image optimization report.
4. CSS and JavaScript optimization report.
5. Mobile responsiveness report.
6. Desktop responsiveness report.
7. Core Web Vitals findings.
8. Accessibility improvements.
9. Browser compatibility report.
10. Testing results.
11. Remaining issues.
12. Files created or modified.
13. Git commit summary, if committed.

COMPLETION CRITERIA

Prompt 7 is complete only when:

- Important pages have been checked for performance.
- Images and assets are appropriately optimized.
- Unnecessary CSS and JavaScript are addressed.
- Mobile layouts work across representative viewport sizes.
- Desktop layouts remain consistent.
- Major accessibility issues are addressed.
- Layout shifts are reduced where possible.
- Existing functionality is preserved.
- SEO implementation remains intact.
- GitHub Pages compatibility is maintained.
- Testing results and unresolved issues are documented.

Begin with repository inspection and baseline testing. Implement improvements incrementally, test after every meaningful change, fix regressions, and do not proceed to Prompt 8 automatically.
