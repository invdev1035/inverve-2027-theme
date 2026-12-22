# Theme architecture: InVerve defaults, reusable for clients

Decided by the user on Dec 18, 2026: this theme launches invervemarketing.com and then becomes the baseline theme InVerve sets up for clients. Every module defaults to the InVerve style guide, but colors, corners, typography, spacing and position can be changed per module, and site-wide from theme settings, without rebuilding anything.

## Three layers

| Layer | Holds | Default | Changed by | For a client site |
|---|---|---|---|---|
| 1. Theme settings (`src/fields.json`) | Brand tokens: palette, fonts, type scale, radii, buttons, spacing, container width | InVerve style guide (`docs/theme-settings.md`) | Theme editor | Change these once and every module re-skins |
| 2. Module Styles tab (each module's `fields.json`, `"tab": "STYLE"`) | Per-instance overrides: surface and colors, corners, heading size and alignment, spacing, media position | "Use theme setting" (inherits layer 1) | Page editor, per module | Rarely needed; for one-off variations |
| 3. Sections (`src/sections/*.html`) and pages | Prebuilt InVerve page sections with InVerve copy, order and module settings | InVerve drafts | Page editor | Reused as layout starters; copy swapped per client |

Content specific to InVerve (copy, case studies, team, jobs) lives in layer 3 and in HubDB rows, never in module code. Module content defaults are short neutral placeholders such as "Section heading", so a client site never shows InVerve text by accident.

## Standard Styles tab (every module that renders a visible panel)

One shared set of style fields, in the same order on every module, so editors learn it once. Each field inherits the theme setting until someone changes it.

| Group | Field | Type | Default |
|---|---|---|---|
| Surface | `surface` | choice: Theme light, Mist, Teal tint, Dark (ink), Brand, Custom | Per module from the drafts (for example cta-banner = Dark) |
| Surface | `background_color` | color | Shown only when `surface` = Custom |
| Surface | `text_color` | color | Inherits the matching theme text color |
| Surface | `accent_color` | choice: Accent 1 (chartreuse), Accent 2 (teal), Accent 3 (aqua), Custom | Accent 1 |
| Shape | `corner_style` | choice: Theme panel (32), Theme card (18), Square, Custom | Per module |
| Shape | `corner_radius` | number (px) | Shown only when Custom |
| Shape | `border` | border | None |
| Typography | `heading_size`, `statement_size` | choice: Kicker, Small, H4, H3, H2, H2 large, H1, Display (visual size only; the tag comes from `heading_level`) | Per module; see `docs/heading-structure.md` |
| Typography | `heading_font` | font, inherits `theme.global_fonts.primary` | Archivo 800 |
| Typography | `text_align` | text alignment | Left |
| Typography | `show_period` | boolean | On (InVerve signature; clients can turn it off) |
| Layout | `spacing` | spacing (padding top and bottom, per breakpoint) | Theme section spacing |
| Layout | `content_width` | choice: Narrow, Container, Full bleed | Container |
| Layout | `media_position` | choice: Left, Right, Top (modules with media only) | From the draft |
| Layout | `vertical_align` | alignment | Center |
| Motion | `animate` | boolean | On; always off under reduced motion |

How it works in code: each choice outputs a class (`iv-surface--dark`, `iv-radius--card`), and the classes map to the theme's CSS custom properties. A Custom value writes an instance-scoped custom property (`--iv-local-radius`) on the module wrapper. Colors that fail AA contrast against the chosen surface are flagged in the editor help text, not silently changed.

## Brand-specific features become options

| InVerve detail | Becomes | InVerve default |
|---|---|---|
| Chartreuse headline period | `show_period` toggle and accent color choice | On, chartreuse |
| Diagonal teal split on the CTA banner | `decoration` choice: Diagonal split, None | Diagonal split |
| Lime pill buttons | Theme button settings | Lime, fully rounded |
| Archivo at 78% width | Theme font and `display.stretch` setting | Archivo, 78% |
| No LinkedIn in the footer | Social network list in site-footer is editable | LinkedIn not added |
| HubDB tables | `hubdbtable` fields on each module, plus schemas in `hubdb/` to recreate them in a client portal | InVerve tables |

## Setting up a client site

1. Upload the theme to the client portal from this repo (CLI, by hand; nothing deploys automatically).
2. Create HubDB tables from `hubdb/schemas/` if the client uses case studies, portfolio, team or jobs.
3. Change theme settings: logo, palette, fonts, radii, buttons.
4. Build pages from the sections, then replace the copy.

Recommended for later: a child theme per client (`theme.json` with `extends`) so client changes never touch the baseline and baseline fixes flow down. Child themes inherit every file the child does not override, including `fields.json` ([HubSpot child themes](https://developers.hubspot.com/docs/cms/start-building/building-blocks/themes/child-themes)). TODO: confirm in the Demo portal that a child theme can point at a parent uploaded to the same client portal.

## What this does not change

- The launch plan: modules are built once, with InVerve defaults, and the InVerve site launches from them.
- The `iv-` prefix stays. It is internal markup only and keeps selectors collision-free.

## To verify in the Demo portal

- Module style fields can inherit from theme settings with `inherited_value` and `theme.*` paths ([HubSpot fields reference](https://developers.hubspot.com/docs/cms/reference/fields/overview)). The reference shows inheritance between fields and `theme.` paths for fonts; a full color and spacing test is needed.
- How many style fields a module can carry before the Styles tab gets unwieldy. Group them collapsed by default.
