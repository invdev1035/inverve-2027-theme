# Theme settings map

How the style guide tokens (`--iv-*`, from the InVerve web style guide) land in the Boilerplate's theme settings. This is a plan, not code: `src/fields.json`, `src/theme.json` and `src/css/theme-overrides.css` are unchanged in this branch.

Rules from `CLAUDE.md` that shape this map:
- Every existing `fields.json` key stays. New settings are added as new groups, and existing ones get new defaults.
- Modules read tokens as CSS custom properties set once in `theme-overrides.css`, never hard-coded hex values.
- Values marked "Fixed" are not exposed as editor settings, because changing them would break the drafts' layout. They live as CSS custom properties in `theme-overrides.css`.

## 1. Existing Boilerplate keys, new defaults

| `fields.json` path | Boilerplate default | New default | Token |
|---|---|---|---|
| `global_colors.primary` | #494A52 | #006272 | `--iv-teal` |
| `global_colors.secondary` | #F8FAFC | #F2F3F1 | `--iv-mist` |
| `global_fonts.primary` | Lato | Archivo (Google), fallback sans-serif | `--iv-font` |
| `global_fonts.secondary` | Merriweather | Archivo (Google), fallback sans-serif | `--iv-font` (one family across the site) |
| `spacing.maximum_content_width` | 1240 | 1320 | `--iv-container` |
| `spacing.vertical_spacing` | 80 | TODO: section padding from the drafts (measure Draft_Home section tops at 1440) | n/a |
| `text.h1.font` | 50px | Archivo 800, size from the clamp below | `--iv-fs-h1` |
| `text.h2.font` | 38px | Archivo 800 | `--iv-fs-h2` |
| `text.h3.font` | 30px | Archivo 800 | `--iv-fs-h3` |
| `text.h4.font` | 24px | Archivo 800 | `--iv-fs-h4` |
| `text.h5.font` | 16px, #000000 | Archivo 800, 22px | `--iv-fs-h5` |
| `text.h6.font` | 14px | Archivo 700, 13px, uppercase, 0.14em tracking (the kicker style) | `--iv-fs-kicker` |
| `text.body_font.font` | 24px | Archivo 400, 17px, #494D4C | `--iv-fs-body`, `--iv-body` |
| `text.links.font` | #0270E0, underline | #006272, weight 600 | `--iv-link` |
| `buttons.text.font` | #FFFFFF, 22px | #0A2B30, 16px, weight 700 | `--iv-btn-primary-fg` (size TODO: confirm 16px against the drafts' pill) |
| `buttons.background.color` | empty | #C9C541 | `--iv-btn-primary-bg` |
| `buttons.corner.radius` | 6 | 999 | `--iv-btn-radius` |
| `buttons.spacing.spacing` | 15px 53px | 0 26px (height from `--iv-btn-height` 52px) | `--iv-btn-pad` |
| `buttons.hover.background.color` | #1a334e | TODO: hover color not in the style guide | n/a |
| `forms.fields.corner.radius` | 3 | TODO: input radius (the Contact draft shows rounded inputs; measure) | n/a |
| `forms.button.*` | Boilerplate blue | Same as `buttons.*` | lime pill |
| `header.background.color` | empty | #FFFFFF | `--iv-white` |
| `footer.background.color` | empty | #0A2B30 | `--iv-ink` (confirm against Draft footer) |

Font sizes in the Boilerplate are single px values; the drafts use `clamp()`. Plan: the settings hold the desktop maximum (h1 112, h2 56, h3 40, h4 30) and `theme-overrides.css` writes the clamp with that maximum, so an editor change still moves the top size. The full clamp values are in section 3.

## 2. New groups (added after the existing ones)

| New path | Type | Default | Token |
|---|---|---|---|
| `brand_colors.ink` | color | #0A2B30 | `--iv-ink` |
| `brand_colors.teal_deep` | color | #015159 | `--iv-teal-deep` |
| `brand_colors.teal_bright` | color | #00859B | `--iv-teal-bright` |
| `brand_colors.aqua` | color | #51ADB6 | `--iv-aqua` |
| `brand_colors.teal_tint` | color | #E2EEEE | `--iv-teal-tint` |
| `brand_colors.chartreuse` | color | #C9C541 | `--iv-chartreuse` |
| `brand_colors.chartreuse_dark` | color | #AC9E33 | `--iv-chartreuse-dark` |
| `brand_colors.chartreuse_light` | color | #DFDA5F | `--iv-chartreuse-light` |
| `brand_colors.chartreuse_pale` | color | #FDF5A3 | `--iv-chartreuse-pale` |
| `brand_colors.purple` | color | #522D72 | `--iv-purple` |
| `brand_colors.muted` | color | #69706E | `--iv-muted` |
| `brand_colors.stone` | color | #D4D4D1 | `--iv-stone` |
| `display.stretch` | number (%) | 78 | `--iv-display-stretch` |
| `display.tracking` | number (em) | -0.02 | `--iv-display-tracking` |
| `display.headline_period` | boolean | true | Turns on the chartreuse period that modules append to headlines |
| `radii.panel` | number | 32 | `--iv-radius-panel` (decided Dec 18, 2026) |
| `radii.card` | number | 18 | `--iv-radius-card` |
| `radii.media` | number | 16 | `--iv-radius-media` |

## 3. Fixed tokens (CSS custom properties only)

Written once in `src/css/theme-overrides.css` under `:root`:

```
--iv-fs-display: clamp(52px, calc(10px + 8.2vw), 128px)
--iv-fs-h1:      clamp(44px, calc(18.74px + 6.476vw), 112px)
--iv-fs-h2-lg:   clamp(44px, calc(16px + 5vw), 88px)
--iv-fs-h2:      clamp(31px, calc(21.71px + 2.381vw), 56px)
--iv-fs-h3:      clamp(28px, calc(20px + 1.4vw), 40px)
--iv-fs-h4:      clamp(24px, calc(19px + .7vw), 30px)
--iv-fs-lead:    clamp(22px, calc(16px + 1.1vw), 30px)
--iv-fs-intro 19px; --iv-fs-small 15px; --iv-fs-caption 13px; --iv-fs-tag 12px
--iv-display-weight 800; --iv-display-leading .95
--iv-leading-body 1.6; --iv-kicker-tracking .14em; --iv-tag-tracking .06em
--iv-gutter 64px; --iv-gutter-mobile 24px (below 900); --iv-gutter-phone 20px (below 600)
--iv-btn-height 52px; --iv-btn-height-sm 44px; --iv-btn-height-lg 60px
--iv-link-underline-width 3px; --iv-link-underline-offset 4px (lime underline)
--iv-focus 3px solid teal; --iv-focus-offset 3px
--iv-radius-sm 6px; --iv-panel-inset 10px
--iv-shadow-lift 0 24px 48px rgba(10,43,48,.18); --iv-lift translateY(-6px)
--iv-ease cubic-bezier(.2,.8,.2,1); --iv-dur .5s (0s under prefers-reduced-motion)
```

## 4. Breakpoints

The style guide uses 600, 900, 1000 (work wall) and 1180px, plus `hover: none`. The Boilerplate `theme.json` has one entry, `mobile` at `max-width: 767px`, which drives HubSpot's drag-and-drop responsive styles in the page editor.

Plan:
- CSS uses the style guide breakpoints, mobile first: `min-width: 600px`, `900px`, `1000px`, `1180px`.
- `theme.json` `responsive_breakpoints.mobile` changes to `@media (max-width: 599px)` so editor mobile overrides line up with the phone layout. TODO: confirm in the Demo portal that HubSpot accepts a value other than 767px and whether more named breakpoints are allowed.
- Custom properties cannot be used inside media queries, so the breakpoint values are written as literals and listed here as the single reference.

## 5. Contrast changes (approved by the user Dec 29, 2026)

Itemized so the team can see each change against the mockups. Ratios are WCAG 2.1 contrast ratios; AA needs 4.5:1 for normal text and 3:1 for large text (24px, or 19px bold) and interface parts.

| # | In the mockups | Ratio | Changed to | New ratio | Where it shows |
|---|---|---|---|---|---|
| 1 | Grey #8E9C9D text on white | 2.84:1 | Muted #69706E (`--iv-muted`) | 5.07:1 on white, 4.55:1 on mist #F2F3F1 | Brand marquee names, breadcrumb, small meta lines |
| 2 | White small text (13px labels) on bright teal #00859B | 4.35:1 | Teal #006272 behind white labels | 7.02:1 | Small labels and chips; #00859B stays for large text and decoration only |
| 3 | Chartreuse #C9C541 text on white or light surfaces | 1.82:1 | Never used for text on light backgrounds; text on chartreuse is ink #0A2B30 | Ink on chartreuse 8.24:1 | Headline period and kicker bars stay chartreuse as decoration (`aria-hidden`); Contact pill keeps ink text |

Kept as is (pass AA): body #494D4C on white 8.57:1; teal links #006272 on white 7.02:1 and on mist 6.31:1; #8E9C9D on ink #0A2B30 5.28:1 (dark sections only). TODO at build: recheck every pair with the final colors (launch checklist).

## 6. Theme metadata (`theme.json`)

| Key | Boilerplate | Planned |
|---|---|---|
| `label` | CMS theme boilerplate | InVerve 2027 |
| `author` | HubSpot | TODO: author name and URL for the theme |
| `preview_path` | ./templates/home.html | unchanged |
| `screenshot_path` | Boilerplate image | TODO: screenshot after the home template is built |
| `example_url`, `documentation_url` | Boilerplate URLs | Remove or point to the repo README |
