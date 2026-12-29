# Module field specs

Field-level plan for the 19 new custom modules and the 9 scaffold modules that need variants. This is the "file, field and selector plan" `CLAUDE.md` asks for before code. Each module still gets a short confirmation pass before its files are written.

Sources: module inventory doc ("Module inventory", "Page-by-page section map", "Portfolio table, cards and pop-out", "Careers page and Indeed"), the 14 full-site drafts, `docs/hubdb-tables.md`.

## Shared conventions

- **Case study pages are typed on the page (user, Dec 29, 2026; replaces the Dec 23 row-match plan):** the team builds each case study page in HubSpot from one of the three templates and fills every module on the page with its own fields (hero, case-overview, progress-bars, media-mosaic, award-callout, testimonial, next-case-link). No page module reads the Case Studies table, with one exception: the case hero's optional tag labels (`show_tags`) read the piece's row, so tags are entered once. The table holds only the hero-area content (featured image, eyebrow, heading, blurb, big stat and its label), type of work, SEO tags, the `featured` switch, the `hide_from` module list and `page_url` (link to the full page), and only listing and dynamic modules (work-bento, case-study-rows, portfolio-cards, work-grid, next-case-link when set to automatic) read it. The hero copy is typed twice by design: once on the page, once in the row for cards.

See `docs/theme-architecture.md` for how theme settings, module style fields and prebuilt sections fit together.

- **Files:** `src/modules/<slug>.module/` with `meta.json`, `fields.json`, `module.html`, `module.css`, `module.js` (only when interactive).
- **Prefix:** `iv-`. Wrapper is `<section class="iv-<slug>" data-iv-module="<slug>" data-module-instance="{{ name }}">`; BEM inside (`iv-<slug>__item`).
- **IDs:** `{{ name }}-<part>-{{ loop.index }}`.
- **Headings:** every module with a headline uses the standard heading group in `docs/heading-structure.md`: a keyworded `heading` that carries the tag, a branded `statement` rendered as a paragraph, and tag level (`heading_level`) set separately from visual size (`heading_size`, `statement_size`). Only hero-banner and template heroes output an `h1`.
- **Headline period:** modules append `<span class="iv-period" aria-hidden="true">.</span>`; editors never type it. `show_period` (Auto, On, Off) follows the team's rule: gold period only on H1 and H2 headlines of more than one word, never on other punctuation (see `docs/heading-structure.md`).
- **Styles tab:** every module that renders a visible panel carries the standard Styles tab from `docs/theme-architecture.md` (surface and colors, corners, typography, spacing, position, motion). Each field inherits the theme setting by default, so the module looks like the InVerve drafts out of the box and can be restyled per instance or re-skinned site-wide for a client.
- **SEO tab:** modules with structured content get an SEO tab with schema toggles and AEO fields, per `docs/seo-aeo-geo.md`. A new `iv-page-seo` module (no visible output) holds Open Graph, page schema type and freshness fields.
- **Content defaults:** short neutral placeholders only. InVerve copy lives in prebuilt sections and pages, never in module defaults.
- **Motion:** all animation sits behind `@media (prefers-reduced-motion: no-preference)`.
- **HubDB:** table IDs come from a `hubdbtable` field (default `TODO: <table> table id`), never a hard-coded number. Every query filters live rows (Case Studies: `page_url` set; Testimonials: `approved`; Jobs: `status=Open`) and guards empty results by hiding the section.
- **Tags:** filter fields use choice fields whose options match the HubDB option names in `hubdb/spec.py`.
- **Naming (user, Dec 29, 2026):** visitors never see the word "Work" as a page or menu name. The nav item, breadcrumb, page title and every "See all" link say "Case studies" and point to /case-studies/. The blog is "Insights" everywhere. Module slugs such as `work-bento` and `work-grid` stay as code names only; editor labels read "Case study tiles" and "Case studies listing".
- **Hover content (user, Dec 29, 2026):** anything that appears on hover must be marked so people know something will happen, and must be reachable without a mouse. Each module with hover-revealed content shows a visible cue at rest (a plus or arrow icon in a 44px circle, or a "Hover or tap for details" line for groups), opens the same content on `:focus-visible` / `:focus-within`, and on `hover: none` devices shows the content at all times or behind a real `<button aria-expanded>`. The cue icon is `aria-hidden`; the content itself is in the DOM, not loaded on hover. Applies to work-bento tiles, feature-grid hover cards, tabbed-showcase, team-grid cards and any later module with a hover state.
- **Contrast (approved by the user Dec 29, 2026):** use only the approved pairs in `docs/theme-settings.md` section 5. The changes are itemized there.

Field type names follow HubSpot module field types.

---

## Part A. Scaffold modules with variants

### site-header (global)
| Field | Type | Notes |
|---|---|---|
| `logo` | logo | Min 120px wide on web (brand guide) |
| `menu` | menu | TODO: main nav menu name |
| `service_links_count` | number | Services before the divider; default 3 |
| `search_url` | url | Default `/search-results` |
| `cta` | group: `label` text, `link` link | Lime Contact pill |
| `mobile_menu_label` | text | Default "Menu" |

Behavior: active page bold with lime underline (`aria-current="page"`). Below 900px a full-screen drawer: `button[aria-expanded][aria-controls="{{ name }}-drawer"]`, focus trap, Esc closes and returns focus. Open question: desktop "Insights" vs mobile "Blog". Plan uses one menu so both say the same thing.

**Optional mega menu (approved by the user Dec 29, 2026 as an optional module for the build; off by default).** Built with everything else once the theme goes into Git; no code yet. Figma page 5, section "Mega menu"; demo https://claude.ai/artifact/GTfPdgrrE22xb61mdmsqAv; full handoff notes in the project files at mega-menu/concept-spec.md. If approved, `site-header` gains:

| Field | Type | Default | Notes |
|---|---|---|---|
| `menu_style` | choice: standard, mega | standard | Standard renders the spec above unchanged |
| `panels` | group repeater | empty | Used only when `menu_style` is mega |
| `panels.menu_label` | text | empty | Must match a top-level menu label; no match = plain link |
| `panels.type` | choice: services, case_studies | services | Neighboring service items share one panel |
| `panels.line` | text | empty | One sentence; blank hides it |
| `panels.source` | choice: automatic, pick | automatic | Automatic = Case Studies rows with `featured` on and `page_url` set |
| `panels.picks` | hubdbrow repeater (max 3) | empty | When source is pick |
| `case_table` | hubdbtable | TODO: Case Studies table id | |

Behavior: W3C disclosure navigation (link plus separate `aria-expanded` button, no `role="menu"`); opens on hover after 160ms, click, tap or keyboard; Esc closes and returns focus; arrow cue flips when open. 900px and below: full-screen drawer, one screen per item with a back button, focus trapped, page behind inert. Phone case study cards in the drawer swipe by finger with scroll snap, one card at a time, the next card peeking in; every card is a plain link in DOM order, no auto-advance. One HubDB query for the whole header; rows with "Main menu" in `hide_from` are skipped. Open for the team: turn it on for InVerve or not; industries under Case studies or their own item; Strategy has no subpages (the demo jumps to page sections, which need anchors). Portal checks: three menu levels, `menu()` children and active state, `hubdbrow` inside a repeater.

### site-footer (global)
| Field | Type | Notes |
|---|---|---|
| `logo` | logo | |
| `social` | group, repeater (max 4): `network` choice (Facebook, Instagram, YouTube, X, TikTok), `url` url | No LinkedIn option (client request) |
| `address` | richtext | TODO: confirm address text |
| `phone`, `email` | text | `tel:` and `mailto:` links |
| `link_columns` | group repeater (max 3): `title`, `links` group repeater (`label`, `link`) | Decided Dec 23, 2026: an Industries column (Transit, Higher ed, Business) and Careers. Footer is the main route to these pages besides the homepage |
| `legal_links` | group, repeater: `label`, `link` | Decided Dec 23, 2026: Privacy policy, Terms of use, Accessibility. The cookie policy is linked from the privacy policy and the banner |
| `cookie_settings_label` | text | Default "Cookie settings". Renders a `<button>` that reopens the HubSpot cookie banner (`_hsp.push(['showBanner'])`); hidden when the banner is off. Untested until portal access |
| `copyright_name` | text | Year is `{{ local_dt|format_datetime('yyyy') }}` |

The drafts have no link columns; the user asked for them on Dec 23, 2026. No newsletter slot.

### cta-banner (global, placed in base.html)
Fields: the standard heading group (`heading`, `heading_level`, `heading_size`, `statement`, `statement_size`, `statement_position`, `show_period`), `body` richtext, `button` group (label, link). Dark panel with the diagonal teal split, 32px radius. Headline size matches the hero (`--iv-fs-h2-lg`).

### hero-banner
| Field | Type | Notes |
|---|---|---|
| `variant` | choice: home, service, case, simple | Drives markup |
| heading group | `heading`, `heading_level` (default h1), `heading_size`, `statement`, `statement_size`, `statement_position`, `show_period` | Keyword line is the h1; the branded line is the statement paragraph (decided Dec 22, 2026; replaces both lines inside the h1). See `docs/heading-structure.md` |
| `rotating_words` | text, repeater | Service variant; part of the statement, not the heading. One static word for reduced motion, with all words listed for screen readers |
| `show_period` | boolean | |
| `lead` | richtext | |
| `buttons` | group repeater (max 2): `label`, `link`, `style` (primary, secondary) | |
| `media` | group: `type` (image, video), `image`, `video` (video field), `poster` image | Home, service and case variants (service media slot added Dec 23, 2026, from the HubSpot page layout the user approved for the service subpages) |
| `pillars` | group repeater (max 3): `title`, `text` | Home: Strategists, Creatives, Geeks |
| `ticker` | text repeater | Service marquee; pause button required |
| `breadcrumb` | boolean | Uses the breadcrumbs partial |
| `surface` | choice: light, muted, dark | Service variant |
| `show_tags` | boolean, default off | Case variant (user, Dec 29, 2026): shows tags as visible labels in the hero, for SEO or visual value. Off keeps them hidden. Labels are plain text in a `<ul class="iv-case-hero__tags">`, not links |
| `tags_row` | hubdbrow (Case Studies), optional | Case variant, used when `show_tags` is on. Labels come from this piece's HubDB row (industry, services, capabilities), so the team enters tags once and labels match the filters (coordinator's plan, Dec 29, 2026). Empty = the module finds the row whose `page_url` matches `request.path`. TODO portal check: confirm the path match is reliable (trailing slash, language prefix); if not, the editor picks the row here |
| `tags` | text repeater (max 6) | Fallback only: shown when no row is found |
| `stat_source` | choice: none, manual | Case variant: the one hero stat is typed on the page (the Case Stats table and the hubdb option are retired, user Dec 29, 2026). No award badge in the case hero (team decision, Dec 23, 2026); awards go in `award-callout` at the bottom |
| `stats` | group repeater (max 3): `value`, `label` | Manual stat card |
| `definition` | richtext | About "definition" block in the simple variant |

On a case study page the case variant uses the module's own fields only (eyebrow as the h1, heading, image or video, optional stat). It does not read HubDB (user, Dec 29, 2026). The same eyebrow, heading and image go in the page's Case Studies row so cards match the hero.

### split-feature (new options)
Adds `media_type` choice: image, video, stat_card, video_quote. Stat card: `stat_value`, `stat_label`, `stat_note`. Video quote: `video`, `quote` richtext, `name`, `title` (no rider names). Keeps `flip` and a `mobile_media_first` boolean.

### feature-grid (new options)
| Field | Type | Notes |
|---|---|---|
| `columns` | choice: 2, 3, 4 | |
| `style` | choice: cards, rules | |
| `items` | group repeater: `eyebrow` text, `title` text, `body` richtext, `bullets` text repeater, `chips` text repeater, `link` link, `color` choice (palette names) | |
| `current_page_highlight` | boolean | Cross-sell row: marks the card whose link matches the page with `aria-current` |
| `source` | choice: manual, services_table | `services_table` builds the cross-sell row from the Services table |
| `style` option `goal_finder` | choice value | Approved by the user Dec 29, 2026 for the homepage, removable. Four cards under the opening statement linking to Brand, Video, Website and HubSpot. Updated Dec 29 (user): no photo behind the cards; each card is one solid color so the animated icon is the focus. Per-item fields `icon` (line icon choice or SVG), `card_color` (color field, default teal #006272) and optional `proof` text; the `photo` field is dropped. Icons are white strokes with a #DFDA5F accent, 132px on desktop and 84px on phone, and draw in on scroll. Hover or focus: the card lifts and the 44px arrow circle fills #DFDA5F (34px on phone, moved to the top corner so labels stay on one line). Four across on desktop, two by two below 900px. Plays once, repeats on hover or focus, off with reduced motion. Copy is draft for Gina and Angie |

### testimonial-slider → testimonials
No slider in the drafts. Plan: keep the slug `testimonial-slider` (no rename without approval) and add `layout` choice: mosaic (1 large + 2 small), pair (quote + case promo). Source choice: manual or Testimonials table (`approved` rows only; filters `services`, `show_on_home`). Pair layout's promo card picks a Case Studies row. No rider names; empty attribution renders no line.

### logo-wall (text marquee)
Adds `mode` choice: logos, text_marquee. Marquee: `items` text repeater, `speed` number, pause button (`aria-pressed`), stops under reduced motion. Logos mode reads Clients rows with `show_logo` checked.

### blog-listing-grid
Adds: topic filter chips (blog tags from the dictionary), search, `featured_post` (blog post field or newest), `latest_count` (default 3), "Load more" button with a live region announcing how many posts loaded. Cards use a colored category tile (`color` by primary tag) instead of a photo.

---

## Part B. New custom modules

**Dec 29, 2026 changes (user).** Portfolio pieces and case studies are one element. Every piece is a Case Studies row and a page at `/case-studies/{slug}`; the Portfolio table is retired (see `docs/hubdb-tables.md`). Where a module below still says Portfolio, read Case Studies. Rules for every module that lists work:
- Show only rows with a `page_url` (there is no status column; an empty `page_url` means the page isn't live). Dynamic (filter or automatic) modules also need `featured` on, so the team decides which pieces rotate in. Hand-picked rows ignore `featured`. Every listing module also skips rows whose `hide_from` includes its type (Homepage tiles = work-bento, Service page rows = case-study-rows, Related case studies = portfolio-cards, Case studies listing = work-grid, Next case study = next-case-link), hand-picked or not (user, Dec 29, 2026). Big stat: cards show `hero_stat` and `hero_stat_label` when set and hide the stat line when empty.
- At launch, featured spots use only the 23 launch pieces (the Launch list in the sitemap and redirect log; `launch_priority` is no longer a HubDB column): the 19 marked in the sitemap Priority column plus the four feature picks the user kept Dec 29, 2026 (Independent Bank, CATA Rydz, Cooley Law School website, Momentum Health).
- Links to a case study (results-bars, testimonial cards, case-study-rows, next-case-link) stay hidden until the row is Live with a page.
- Cards read the row's featured image, eyebrow, heading, blurb and big stat. Tags and `page_url` stay behind the scenes on every dynamic module (user, Dec 29, 2026): tags only pick, filter and sort pieces (filter controls such as work-grid's capability chips are controls, not labels on cards), and neither the tags nor the address is printed on a card.
- Whole-card link, accessible pattern (`templates/partials/portfolio-card.html`, shared by every card module): the heading text sits inside the card's only `<a href="{{ row.page_url }}">`, and a `::after` on that link stretches its hit area over the card, so the link's accessible name is the heading and screen readers hear one link per card. The image gets `alt=""` because the heading already names the piece; image, eyebrow, stat and blurb stay outside the `<a>` so they aren't read as part of the link name. No other links or buttons inside a card. `:focus-visible` ring on the whole card (`:focus-within` outline), hover and focus look the same, tap target is the full card.
- DECIDED by the user Dec 29, 2026: no pop-out for work cards. Every card links straight to its case study page. The team profile pop-out stays.

### work-bento (Home)
Launch rule: Live launch picks only. An empty slot takes the next Live pick; with fewer than 7, the grid closes up and keeps the "What's next?" tile.

| Field | Type | Notes |
|---|---|---|
| `table` | hubdbtable | Case Studies |
| `heading`, `kicker`, `heading_level` | text, text, choice | |
| `limit` | number | 7 tile slots |
| `next_tile` | group: `title`, `text`, `link` | Dashed "What's next?" tile |

Query: `featured=true` and `page_url` set, newest row first (`hs_id` desc; TODO: confirm the built-in sort in the portal), limit 7, or hand-picked rows in the order the editor sets. The first row takes the large tile. Tile shows featured image, eyebrow (client line), big stat (`hero_stat`) and its label (`hero_stat_label`), as in the homepage mockup; the stat line hides when empty. Rows with Homepage tiles in `hide_from` are skipped; the hover panel shows the blurb, in a module color field (`card_color` column retired Dec 29, 2026); on `hover: none` the panel text shows all the time. Each tile is one link.

### work-grid (Case studies page, /case-studies/)
Fields: `table` (Case Studies), `heading`, capability filter chips (auto from options; filter controls only, cards never print tags), `industry_filter` boolean, `page_size` number. Uses `partials/portfolio-card.html`. Layout per the foundations doc: 12-column wall, Large 8, Tall 4, Standard 4; JS two-column masonry at 1000px and below. Filters set URL params (`?capability=video`), results count in a live region. Cards link straight to the case study page (no pop-out, Dec 29, 2026).

### portfolio-cards
| Field | Type | Notes |
|---|---|---|
| `source` | choice: pick, filter, related | |
| `rows` | hubdbrow repeater (max 12) | Pick mode |
| `services`, `capabilities`, `industry` | choice (multiple) | Filter mode: match-any per facet, AND across facets |
| `limit` | number 3 to 12 | |
| `layout` | choice: 2, 3, 4, wall | |
| `heading`, `intro`, `see_all` | text, richtext, boolean | See-all link carries the filter into /case-studies/ |

Skips Hidden rows and the row being viewed. Hides the whole section when nothing matches.

**Pop-out script: dropped for work cards (user, Dec 29, 2026).** Kept here only as the pattern the team profile pop-out reuses: card is a real link; plain click fetches the item page, extracts `[data-portfolio-item]`, shows a native `<dialog aria-labelledby>`, `history.pushState`, logs `_hsq.push(['setPath', path]); _hsq.push(['trackPageView'])`. Esc, close button, backdrop and Back close it and return focus. Prev and next step through the visible cards. Full-screen sheet below 600px.

### case-study-rows (service pages)
Fields: `source` choice (pick, filter), `picks` repeater (max 6) of `row` from either the Case Studies or the Portfolio table, `table`, `filter_facet` choice (services, capabilities, industry), `filter_value` choice, `show_chips` boolean, `limit`, heading group.

Pick mode is the default for service pages, because the team chooses the featured work by hand (Dec 21, 2026) and several picks are portfolio pieces or are tagged to another service. A picked row with no `page_url` is skipped, so future work can be loaded early. Row (user, Dec 29, 2026: hero-area content only): featured image, eyebrow, heading, blurb, big stat and label; the whole row is one link (no printed tags or address). The Dec 23 media collage and the extra stats came from retired tables. TODO for the team: whether service page rows still need extra images or stats (they would need pick fields in this module or a HubDB column). Optional `subcards` group repeater (title, text) for the research and plan cards in the Strategy draft. Each pick has an optional `media_override` choice (row images, compact timeline) so a row can show the compact rising timeline instead of photos (HubSpot page layout, Dec 23, 2026).

### next-case-link
Fields: `label` (text, default "Next case study"), `row` (hubdbrow on Case Studies; the editor picks the next piece). When `row` is empty it shows the newest featured row with a `page_url` that isn't this page. Output: featured image, label, heading, arrow link to that row's `page_url` (user, Dec 29, 2026: the `next_case` column is retired).

### results-bars (Home)
| Field | Type | Notes |
|---|---|---|
| `bars` | group repeater (4): `label`, `stat`, `caption`, `client` | TODO: stats must come from approved case studies; drafts' numbers need sources |
| `heading`, `kicker` | text | |

Hover reveals the client; on touch and keyboard the client shows on focus or all the time (hover-only content is an open question). Mobile: bars plus a stat list.

### tabbed-showcase
**Niches variant (homepage "What we know best", approved Dec 29, 2026, deep links removable):** each item `link` goes to /transit, /higher-ed or /business (Education renamed Higher ed). New per-item `deep_links` repeater (`label`, `link`, optional `case_study` hubdbrow; a case study link hides until that row is Live with a page). Hover or focus sweeps in the item's photo and draws a lime line. Below 600px the items become swipeable photo cards with their pills. Turning off `deep_links` returns the section to the original layout.

Fields: heading group, `items` group repeater: `label`, `title`, `body` richtext, `specs` repeater (`term`, `detail`, rendered as a description list, not headings), `image`, `link`. `surface` (dark default). ARIA tabs pattern: `role=tablist`, arrow keys, `aria-selected`, panels `aria-labelledby`. Below 900px it becomes a stacked accordion with the same content (no `display:none` on content).

### process-cycle (Strategy)
Kept (user, Dec 29, 2026: "both the basic process module the team wanted and my improved one"). This is the team's original diagram from the Strategy draft. `iv-process-steps` below is the second, improved module, not a replacement.

Fields: `steps` group repeater (4): `label`, `title`, `body`. Buttons in a loop diagram swap the detail panel; same tabs pattern as tabbed-showcase. Diagram is decorative SVG with `aria-hidden`; the buttons carry the names.

### process-steps (improved process module)
Approved by the user Dec 29, 2026. Not coded: it gets built with everything else after the user signs off on adding the theme to the repo. Slug `process-steps` is a suggestion. Prototype and full spec: `/mnt/project-files/service-pages/process-module/` (playground https://claude.ai/artifact/Ls1jmUQJiNuCQQQtzVHnAa).

Shows a process, or a set of connected features, in one of four looks.

| Field | Type | Default | Shown when |
|---|---|---|---|
| `look` | choice: Orbit, Rising bars, Timeline across, Timeline down | Timeline across | Always |
| heading group | per `docs/heading-structure.md` | H2 | Always |
| `steps` | group repeater, 3 to 8: `name`, `description`, `result` (optional), `color` (optional) | 3 neutral placeholders | Always |
| `result_label` | text | "You get" | Always |
| `core_text` | text | "Core" | Orbit |
| `goal` | text, optional | empty | Rising bars |
| `bubble_shape` | choice: Circle, Rounded, Square, Hexagon, Diamond | Circle | Always |
| `bubble_fill` | choice: Solid, Outline | Solid | Always |
| `bubble_mark` | choice: Number, Check, Nothing | Number | Not Orbit |
| `background_color`, `bubble_color`, `accent_color`, `core_color` | color, from theme settings | ink, deep teal, chartreuse, chartreuse | core only on Orbit |
| `show_text` | choice: Show, Hide | Show | Always |
| `orbit_motion` | choice: Light up in order, Rotate, Both | Light up in order | Orbit |
| `play` | choice: When it appears, As you scroll | When it appears | Timelines |
| `speed` | choice: Slow, Normal, Fast | Normal | Always |
| `loop` | choice: On, Off | Off | Not Orbit set to Rotate |

Plus the standard Styles tab. Behavior: plays once at about 20% in view; hover or tap highlights a step after it plays; Repeat and Rotate always show a Pause motion button (WCAG 2.2.2); reduced motion shows the finished state. Steps print in HubL in their finished state, so everything reads without JavaScript. Layout follows the module's own width: Orbit puts the ring above the list under 760px; Rising bars turn horizontal under 700px; Timeline across stacks into Timeline down under 700px; Timeline down puts the line on the left under 760px.

Placements in the Figma mockups: HubSpot hero (Orbit) and HubSpot process (Rising bars), both sample copy. Suggested, not placed: Creative process (Timeline across), Website build (Timeline down). Strategy keeps process-cycle.

### route-map ("Pick your stop", Transit)
Planned. The user loved it on Dec 29, 2026 ("I LOVE THE PICK YOUR STOP MODULE"). Not coded. Mockup: Transit page in Figma (proposed section) and https://claude.ai/artifact/2onTY8gYWZ1bQ9ne3vrZt3; source in `/mnt/project-files/service-pages/transit-and-video/`. Slug is a suggestion.

Shows a set of pages as stops on colored lines, like a transit map. On /transit, the 10 subpages sit on Strategy, Creative and Technology lines, so every subpage is one click from /transit.

| Field | Type | Notes |
|---|---|---|
| heading group | per `docs/heading-structure.md` | |
| `lines` | group repeater: `name` text, `color` color (theme palette) | |
| `lines.stops` | group repeater inside each line: `name` text, `text` short text, `image` image, `alt` text, `link` link | Every stop is a real link |
| `vehicle` | choice: Bus, Van, None | So client sites can reuse it |
| `intro_ride` | boolean | The vehicle rides the line once when the module appears |
| `style` | choice: Full, Slim line, Next stop | Approved by the user Dec 29, 2026: Slim line is a "you are here" strip under a subpage hero with the bus parked at the current page; Next stop is a band before the closing CTA linking to the next page on the line. Used only on /transit and its subpages so it keeps its impact (user, Dec 29: reuse it without overuse) |

Behavior: on desktop and tablet a preview card shows the hovered or focused stop and the vehicle moves to it. On touch the first tap previews and the card carries the link. On phones the route becomes a swipeable row. Reduced motion shows the stops and card with no movement. Fallback without JavaScript: a plain list of links grouped by line (the feature-grid look).

### media-mosaic
Fields (manual only; the Case Media table is retired, user Dec 29, 2026): `recipe` choice (TODO: name the grid recipes from the five case drafts), `items` group repeater (image, caption, chip) for manual, `lightbox` boolean, `link` (Visit the page). Lightbox is a `<dialog>` with prev and next and focus return. Every image needs alt text; empty alt only when marked decorative.

### media-carousel
**Scene picker option** (approved by the user Dec 29, 2026; the eight CATA Dear Rider interiors on /transit): `mode` choice adds Scene picker. Each item becomes a named button (the item `caption`); a click or Enter wipes that scene in over the big image, and the chosen button has `aria-pressed`. Reduced motion swaps with no wipe. TODO: the correct names of the bus interiors from the team.

Fields: same sources as media-mosaic. Native scroll-snap, counter "02 / 07" in a live region, dots and prev/next buttons (44px). Auto-advance every 3 seconds per the foundations doc, paused on hover, focus and reduced motion, with a visible pause button (WCAG 2.2.2).

### video-player
Approved by the user Dec 29, 2026. Not coded. Mockup: `/mnt/project-files/service-pages/transit-and-video/video.html`.

| Field | Type | Notes |
|---|---|---|
| `video_id` | text | YouTube video ID; or `hubspot_video` (video field) as the alternative source |
| `title`, `description` | text, richtext | Also feed VideoObject name and description |
| `thumbnail` | image | VideoObject thumbnailUrl; poster before play |
| `upload_date` | date | VideoObject uploadDate |
| `duration` | text, ISO 8601 (PT3M15S) | VideoObject duration; HubSpot video fields supply it |
| `chapters` | group repeater: `time` (m:ss), `label` | Buttons that seek the video; also VideoObject `hasPart` Clip |
| `transcript` | richtext | Shown in full under the player (AEO: quotable text), not hidden behind a toggle by default |

The YouTube player loads with the page (decided in the mockup). The current chapter and transcript line highlight during playback. Captions on by default when the video has them. Reduced motion turns off the highlight animation. Multiple instances per page are scoped to the module id.

### before-after (interactive slider; Website and Brand case studies)
Requested by the user Dec 23, 2026. Fields: `pairs` group repeater: `label` (for example Desktop, Phone, Logo), `before` image, `after` image, `before_alt`, `after_alt`; `start_position` number (default 50); `orientation` choice (vertical divider default). Both images in one frame with a draggable divider. The handle is a native `<input type="range">` with an accessible name ("Compare before and after"), so arrow keys, Home and End work and screen readers announce the value; 44px handle; visible focus ring. Both images keep their alt text and a "Before" and "After" caption, so nothing depends on dragging. Without JS, or with reduced motion, it shows the two images side by side. Multiple instances per page; state is scoped to the module id.

### timeline (Mr. Leslie's)
Fields: `source` (manual; the Milestones table was dropped Dec 23, 2026 because case study pages hold their own content), `variant` choice (dated, rising), `items` group repeater: `date_label`, `title`, `body`, `you_get` (rising only). Ordered list (`<ol>`), horizontal at 900px and up, vertical below.

**Rising variant** (kept alongside `process-steps`, user Dec 29, 2026; process timeline on the service subpages, approved for now Dec 23, 2026): 3 to 5 steps, each with a title, body and "You get" line. Plays once when scrolled into view, then responds to hover or tap. At 1000px and below it becomes a vertical line that fills on scroll. All text is visible at all times; reduced motion shows the finished state. A `size` choice (full, compact) gives the smaller version used as a case study visual in case-study-rows.

### deliverables-summary
Fields: `source` (manual; the Deliverables table was dropped Dec 23, 2026), `groups` group repeater: `name`, `items` repeater (`item`, `count`). Three columns plus the dark "On the ground" card, which is the group named On the ground.

### case-overview (every case study)
The main feature area that every case study shares (team decision, Dec 23, 2026). Fields: `challenge`, `goal` and `solution` rich text, typed on the page (user, Dec 29, 2026; these columns are retired from HubDB). Labels default to "The challenge", "The goal" and "The solution" as the keyword h2 or h3 lines, per the heading group convention. Three columns at 900px and up, stacked below. Can be moved on the page but not removed from the starter layouts.

### progress-bars (case studies and elsewhere)
Requested by the user Dec 23, 2026, to show progress through a project. Fields (manual only; the Case Stats table is retired, user Dec 29, 2026): `bars` group repeater: `label`, `value` (number, 0 to 100), `before_value` (optional), `display` (text, for example "46%"), `source_note`; heading group; `animate` boolean. Each bar is text first (label and value as visible text) with the bar as decoration (`aria-hidden`), so the number never depends on the graphic. Bars fill once when scrolled into view; reduced motion shows them filled. Cooley: percentages only. TODO: confirm the visual with the case study layouts mockup.

### award-callout (bottom of case study pages)
Team decision, Dec 23, 2026: awards appear near the end of the story, never in the hero, so heroes stay consistent and the link off-site comes after the content. Fields (user, Dec 29, 2026: no link from Case Studies rows): `awards` (hubdbrow multi-pick from the Awards table, or a manual repeater). Shows award, given by, year, category, optional badge (only with permission). Each award links to its `url` on the issuer's site, with the issuer named in the link text and an external link indicator. Hidden when the row has no awards. The About page awards section reads the same table (`show_on_about`), and the logo-wall awards mode prints Organization `award` from it.

### team-grid (About)
| Field | Type | Notes |
|---|---|---|
| `table` | hubdbtable | Team |
| `department` | choice (multiple) | Leadership grid vs team grid |
| `surface` | choice light, dark | |
| `recruit_tile` | group: `show`, `title`, `text`, `link` | Links to /careers |

Keeps the original About draft look (photo cards with a colored name panel, leadership on the dark panel, the "See yourself on our team?" recruit tile). Updated Dec 29 (user): the same grid is the Team main page at /about/team/ (team section first, then leadership, then the CTA), and the About page keeps it too.

Card links to `/about/team/{slug}`; plain click opens the pop-out with all of the person's info (dialog, `pushState` to the profile address, Escape and the close button return focus to the card). Layout follows the original About lightbox: photo panel on the left (on top below 900px), then title, name (h2), LinkedIn, full bio, Expertise chips, one featured case study (`featured_case_study`, else the newest Live case study listing the person; launch picks only), up to 2 latest Insights, then Open full profile, Articles by {first name} (only when the person has posts; goes to the author page) and Book a meeting (only with a meetings link). Empty sections hide. Figma: page 5, section "Team pop-out overlays", all 13 people at desktop, tablet and phone, opened from the About and Team main page cards.

### author-profile (Insights author page)

Requested by the user Dec 29, 2026: blog authorship connects to the team. On the author view of the blog (/insights/author/{slug}), under the author hero: a link card to the person's full team profile (/about/team/{slug}) and a "Meet the whole team" link to /about/team/, then "Articles by {author}" (the author's posts, newest first) and "Related articles" (posts sharing the author's Topics, excluding their own). Fields: `team_link_label` (default "See {first name}'s full profile"), `team_page_link` (default /about/team/), `by_author_limit` (default 6), `related_limit` (default 3), `related_heading`, `by_author_heading`. Reads the Team row whose `blog_author_slug` matches the author; when there is no row, the profile link hides and "Meet the whole team" stays. Both links are text links with the destination in their name, not "Learn more". Headings follow the h1 (author name) → h2 order.

Figma (Dec 29): page 5, section "Author page", example Lisa Smith at desktop, tablet and phone. Order: breadcrumb, author hero (small photo, "Insights author" eyebrow, name as h1, title, bio from the HubSpot author record, "Writes about" chips), topic filter and search limited to the author, Articles by {first name} grid with Load more, the author-profile card (Full team profile, Meet the whole team, Book a meeting), Related articles from other authors, then the CTA. It deliberately leaves out the big portrait, expertise list and featured case study, so it reads as a blog page about their writing, not a second copy of the pop-out.

The team pop-out and the full team profile link back to the author page ("Articles by {first name}") when `blog_author_slug` is set, so the two pages point at each other.

### author-carousel (Insights)
Fields: `authors` blog author picker repeater or "all authors with posts", `heading`. Card: photo, name, title, "Writes about". Prev and next buttons, scroll-snap; no auto-advance.

### key-takeaways (Insights post)
Fields: `kicker` (default "The short answer"), `answer` richtext, `bullets` text repeater (max 3). Teal-tint panel. Rendered as `<aside aria-labelledby>`.

### page-contents (table of contents, sidebar-page.html)

Requested by the user Dec 29, 2026: a clickable table of contents for legal pages and long content, collapsing on top of the content on small screens. Mockup: Figma page 5, "Sidebar page with table of contents" (desktop, tablet and phone, open and closed).

Fields: `label` (text, default "On this page"), `source` choice (auto, manual). Auto lists every h2 inside the page's content area (`[data-iv-contents-scope]`), using the heading text and its `id` (the module adds a slug id when a heading has none, made unique per page). Manual: `items` group repeater (`text`, `anchor`). `include_h3` boolean (default off). `back_to_top` boolean (default on). `sticky` boolean (default on).

Markup: `<nav class="iv-page-contents" aria-labelledby="iv-page-contents-{{ name }}-label">` with the label as a visible heading-styled `<p id>` (not an h2, so the page outline stays h1 then section h2s) and an `<ol>` of links. IDs derive from `{{ name }}` so two instances never collide.

Desktop (1001px and up): sticky sidebar column (300px), the page h1 sits above it at full width. Scroll spy marks the current section with `aria-current="location"` plus a bold weight and a teal bar, so state is never shown by color alone. Uses `IntersectionObserver`; no library.

Tablet and phone (1000px and down): the nav collapses to a sticky bar under the h1. The bar is a `<button aria-expanded aria-controls>` showing "On this page" and the current section name; at least 56px tall. Opening it shows the full list on top of the content (two columns on tablet). Choosing a link closes the list, scrolls to the heading (`scroll-margin-top` clears the sticky header and bar) and moves focus to it (`tabindex="-1"`). `Escape` closes the list and returns focus to the button. Without JS the list renders open and static, so every link still works.

Legal pages: this bar replaces the phone accordions from the earlier legal mockups (Dec 29, 2026). Sections stay open on every screen, so in-page search, shared links to a section and printing keep working. `prefers-reduced-motion` turns smooth scrolling off. Print styles hide the bar and print the list once.

### related-insights
Fields: `mode` (page tags, chosen tags), `tags` blog tag picker, `limit` (default 3), `heading`. Insights tile style. Hides when no post matches. On case study pages "page tags" uses the tags the editor picks in the module (the HubDB `topics` column is retired).

### contact-details (Contact)
Fields: `phone`, `email`, `hours` richtext, `address` richtext, `directions_url` url. TODO: hours and address from the client. Dark card; `<address>` element.

### job-listings (Careers)
Fields: `table` (Jobs), `heading`, `empty_form` form field (talent network), `empty_text` richtext. Open rows grouped by department chips with a count; chips filter in place with a live region. Hides `valid_through` past dates. Empty state swaps to the talent-network form.

---

## Report template modules

`report-hero`, `score-rings`, `score-compare`, `report-notes`, `fix-list`, `ai-mentions`, `check-list`, `buyer-questions`, `agent-journey` are specified in the inventory doc section "Report landing page templates". They are not on the launch page list, so they are planned after the site modules.

## Open items that block module code

1. Grid recipe names for media-mosaic (needs a measured pass over the five case drafts).
2. Touch and keyboard behavior for hover-only content (results-bars, work tiles, team cards).
3. Results-bars numbers need sources; none can be invented.
4. Social account URLs, address, hours, main nav menu name, form GUIDs.
5. Contrast fixes: approved Dec 29, 2026 (itemized in `docs/theme-settings.md` section 5).
