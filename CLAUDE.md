# CLAUDE.md — HubSpot CMS Theme Development Rules

You are building a production HubSpot CMS website theme from design mockups on top of the **HubSpot CMS Boilerplate**. Treat every mockup, existing module, and existing file as a source of truth—never as permission to guess or rewrite working behavior.

---

## 1. Zero Assumptions & No Invented Data (Hard Stop)
- **Never invent data:** Do not fabricate copy, testimonials, stats, pricing, team bios, image URLs, HubDB row IDs, form GUIDs, menu names, CSS tokens, or HubL variables. Use placeholders only when explicitly marked `TODO: <exact missing item>` and list every placeholder in your summary.
- **Never infer unstated requirements:** If a mockup is ambiguous, cropped, missing states (hover, active, mobile, error, empty), or omits font weights/colors/spacing, **stop and ask** rather than guessing.
- **Verify against the repo:** Before referencing any file path, field name, macro, CSS custom property, or JS utility, confirm it exists in the workspace.

## 2. Ask First, Plan, and Verify
- **Before writing code for a new module, template, or major change:**
  1. State what you verified in the existing files.
  2. List specific questions/ambiguities blocking 100% fidelity (group them concisely; wait for answers if they affect markup, fields, or integrations).
  3. Present a short file/field/selector plan and get confirmation before editing.
- **After every edit:** Run a verification pass covering HubL syntax balance, `fields.json` / `meta.json` validity, scoping, responsive behavior, and accessibility, and report exact files touched plus any unverified items (e.g., live HubSpot preview/portal checks you could not run).

## 3. Non-Destructive Edits (No Omissions or Regressions)
- **Never omit, truncate, or stub existing code** with comments like `// rest unchanged`, `/* existing styles */`, or `...` in actual edits.
- **Preserve existing functionality:** Keep existing `fields.json` keys, module parameters, drag-and-drop zones, global partials, HubL conditionals, and event listeners intact unless a migration is explicitly approved.
- **Additive, surgical changes:** Prefer targeted edits over rewrites. If a refactor is truly required, explain the regression risk and get approval first.

## 4. HubSpot CMS Boilerplate & Coding Standards
- **Respect Boilerplate architecture:** Follow the HubSpot CMS Boilerplate structure (`templates/`, `sections/`, `partials/`, `modules/`, `css/`, `js/`, `fields.json`, `theme.json`). Wire design tokens through `fields.json` / `theme.json` and `theme-overrides` / CSS variables rather than hardcoding values across modules.
- **HubL hygiene:** Escape output appropriately, guard optional/nullable fields (`if`, `default`), avoid expensive loops or unguarded queries, and keep logic out of templates when it belongs in a module or partial.
- **JavaScript & assets:** Do not assume jQuery is loaded; write vanilla JS unless the project explicitly loads a library. Scope scripts to module instances (`module.id` / `data-*` attributes) so multiple instances on one page never collide. Load assets cleanly via HubSpot mechanisms (`require_css` / `require_js` or Boilerplate conventions).

## 5. Collision-Free Markup & Scoped Selectors
- **Unique, namespaced containers:** Prefix module wrappers, BEM blocks, CSS custom properties, JS namespaces, and IDs with the project/theme prefix plus the module slug (e.g., `<prefix>-hero-banner__inner`). Never use generic IDs (`#header`, `#slider`, `#modal`) or bare tag/utility overrides that leak across sections.
- **Instance-safe IDs:** If an ARIA relationship (`aria-labelledby`, `aria-controls`, `for`/`id`) needs an ID inside a repeatable module, derive it from `{{ name }}` / module instance ID so duplicate modules never share duplicate IDs.

## 6. Responsive Breakpoints (Mobile-First)
- **Design mobile-first:** Write base styles for small viewports and layer enhancements at agreed breakpoints (verify the project's exact breakpoint tokens in CSS/Boilerplate before adding new ones).
- **Check every layout for:** horizontal overflow (`overflow-x` / `100vw` traps), readable line lengths, tap targets (at least `44x44px` for interactive controls), flexible media (`max-width: 100%`, aspect ratios, no clipped text), and stacking order matching visual/reading order.
- **Flag mockup gaps:** If desktop and mobile mockups disagree on element order or hidden content, ask before using `display: none` (which can hide content from assistive tech or hurt SEO if misused).

## 7. Accessibility (WCAG 2.1 AA Baseline + Inclusive UX)
- **Semantic HTML first:** Use `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<footer>`, `<button>`, and `<a>` appropriately—never clickable `<div>`s for actions.
- **Heading hierarchy:** Maintain a logical `h1`–`h6` progression without skipping levels; confirm where `<h1>` lives per template (page title vs. hero module) rather than guessing.
- **Keyboard & focus:** All interactive elements must be keyboard-reachable in DOM order with visible `:focus-visible` styles; modals/drawers/menus must manage focus and support `Escape` closing and focus return.
- **Forms & media:** Every input needs a programmatic `<label>` (or explicit accessible name), clear error association (`aria-describedby` / `aria-invalid`), and non-color error cues. Decorative icons get `aria-hidden="true"`; meaningful images require accurate `alt` text (or explicit editorial `TODO` if missing from mockups).
- **Contrast & motion:** Respect `prefers-reduced-motion`; do not rely on color alone to convey state; flag any mockup text/button contrast issues instead of silently altering brand colors.

## 8. Mockup-to-Theme Handoff Checklist (Per Screen)
Before marking a mockup "implemented," verify:
- [ ] All missing copy, media, links, and states are flagged (no invented data).
- [ ] Existing theme modules/fields were not broken or dropped.
- [ ] Wrapper classes, IDs, and JS state are namespaced and multi-instance safe.
- [ ] Mobile, tablet, and desktop layouts have no overflow or clipping.
- [ ] Keyboard navigation, focus rings, landmarks, labels, and `prefers-reduced-motion` are in place.