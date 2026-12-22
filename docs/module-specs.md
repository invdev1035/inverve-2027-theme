# Module field specs

Field-level plan for the 19 new custom modules and the 9 scaffold modules that need variants. This is the "file, field and selector plan" `CLAUDE.md` asks for before code. Each module still gets a short confirmation pass before its files are written.

Sources: module inventory doc ("Module inventory", "Page-by-page section map", "Portfolio table, cards and pop-out", "Careers page and Indeed"), the 14 full-site drafts, `docs/hubdb-tables.md`.

## Shared conventions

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
- **HubDB:** table IDs come from a `hubdbtable` field (default `TODO: <table> table id`), never a hard-coded number. Every query filters `status=Live` (Jobs: `status=Open`) and guards empty results by hiding the section.
- **Tags:** filter fields use choice fields whose options match the HubDB option names in `hubdb/spec.py`.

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

### site-footer (global)
| Field | Type | Notes |
|---|---|---|
| `logo` | logo | |
| `social` | group, repeater (max 4): `network` choice (Facebook, Instagram, YouTube, X, TikTok), `url` url | No LinkedIn option (client request) |
| `address` | richtext | TODO: confirm address text |
| `phone`, `email` | text | `tel:` and `mailto:` links |
| `legal_links` | group, repeater: `label`, `link` | Privacy policy, Accessibility |
| `copyright_name` | text | Year is `{{ local_dt|format_datetime('yyyy') }}` |

Open question: the scaffold spec plans link columns and a newsletter slot; the drafts have neither. Plan follows the drafts.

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
| `media` | group: `type` (image, video), `image`, `video` (video field), `poster` image | Home and case variants |
| `pillars` | group repeater (max 3): `title`, `text` | Home: Strategists, Creatives, Geeks |
| `ticker` | text repeater | Service marquee; pause button required |
| `breadcrumb` | boolean | Uses the breadcrumbs partial |
| `surface` | choice: light, muted, dark | Service variant |
| `stat_source` | choice: none, manual, hubdb | Case variant: hubdb reads up to 3 Case Stats rows with `highlight` checked |
| `stats` | group repeater (max 3): `value`, `label` | Manual stat card |
| `definition` | richtext | About "definition" block in the simple variant |

In `case-study.html` the hero reads the row directly; the module's fields are the fallback for drag-and-drop one-offs.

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

### testimonial-slider → testimonials
No slider in the drafts. Plan: keep the slug `testimonial-slider` (no rename without approval) and add `layout` choice: mosaic (1 large + 2 small), pair (quote + case promo). Source choice: manual or Testimonials table (`approved` rows only; filters `services`, `show_on_home`). Pair layout's promo card picks a Case Studies row. No rider names; empty attribution renders no line.

### logo-wall (text marquee)
Adds `mode` choice: logos, text_marquee. Marquee: `items` text repeater, `speed` number, pause button (`aria-pressed`), stops under reduced motion. Logos mode reads Clients rows with `show_logo` checked.

### blog-listing-grid
Adds: topic filter chips (blog tags from the dictionary), search, `featured_post` (blog post field or newest), `latest_count` (default 3), "Load more" button with a live region announcing how many posts loaded. Cards use a colored category tile (`color` by primary tag) instead of a photo.

---

## Part B. New custom modules

### work-bento (Home)
| Field | Type | Notes |
|---|---|---|
| `table` | hubdbtable | Case Studies |
| `heading`, `kicker`, `heading_level` | text, text, choice | |
| `limit` | number | 7 tile slots |
| `next_tile` | group: `title`, `text`, `link` | Dashed "What's next?" tile |

Query: `show_on_home=true`, `status=Live`, order by `pin_home desc, publish_date desc`, limit 7. Tile hover panel uses `card_color`; on `hover: none` the panel text shows all the time. Each tile is one link.

### work-grid (Work hub)
Fields: `table` (Portfolio), `heading`, capability chips (auto from options), `industry_filter` boolean, `page_size` number. Uses `partials/portfolio-card.html`. Layout per the foundations doc: 12-column wall, Large 8, Tall 4, Standard 4; JS two-column masonry at 1000px and below. Filters set URL params (`?capability=video`), results count in a live region. Opens the shared pop-out.

### portfolio-cards
| Field | Type | Notes |
|---|---|---|
| `source` | choice: pick, filter, related | |
| `rows` | hubdbrow repeater (max 12) | Pick mode |
| `services`, `capabilities`, `industry` | choice (multiple) | Filter mode: match-any per facet, AND across facets |
| `limit` | number 3 to 12 | |
| `layout` | choice: 2, 3, 4, wall | |
| `heading`, `intro`, `see_all` | text, richtext, boolean | See-all link carries the filter into /portfolio/ |

Skips Hidden rows and the row being viewed. Hides the whole section when nothing matches.

**Pop-out script (shared by work-grid and portfolio-cards):** card is a real link; plain click fetches the item page, extracts `[data-portfolio-item]`, shows a native `<dialog aria-labelledby>`, `history.pushState`, logs `_hsq.push(['setPath', path]); _hsq.push(['trackPageView'])`. Esc, close button, backdrop and Back close it and return focus. Prev and next step through the visible cards. Full-screen sheet below 600px.

### case-study-rows (service pages)
Fields: `source` choice (pick, filter), `picks` repeater (max 6) of `row` from either the Case Studies or the Portfolio table, `table`, `filter_facet` choice (services, capabilities, industry), `filter_value` choice, `show_chips` boolean, `limit`, heading group.

Pick mode is the default for service pages, because the team chooses the featured work by hand (Dec 21, 2026) and several picks are portfolio pieces or are tagged to another service. A picked Portfolio row renders the same row layout without stats; a picked row that is not Live is skipped, so future work can be loaded early. Row: media collage (first 3 Case Media rows), client, title, summary, up to 3 stats, capability chips, read link. Optional `subcards` group repeater (title, text) for the research and plan cards in the Strategy draft.

### next-case-link
Reads `next_case`; falls back to the next newest Live row. Output: thumbnail, "Next case study" label, title, arrow link. No fields beyond `label` (text, default "Next case study").

### results-bars (Home)
| Field | Type | Notes |
|---|---|---|
| `bars` | group repeater (4): `label`, `stat`, `caption`, `client` | TODO: stats must come from approved case studies; drafts' numbers need sources |
| `heading`, `kicker` | text | |

Hover reveals the client; on touch and keyboard the client shows on focus or all the time (hover-only content is an open question). Mobile: bars plus a stat list.

### tabbed-showcase
Fields: heading group, `items` group repeater: `label`, `title`, `body` richtext, `specs` repeater (`term`, `detail`, rendered as a description list, not headings), `image`, `link`. `surface` (dark default). ARIA tabs pattern: `role=tablist`, arrow keys, `aria-selected`, panels `aria-labelledby`. Below 900px it becomes a stacked accordion with the same content (no `display:none` on content).

### process-cycle (Strategy)
Fields: `steps` group repeater (4): `label`, `title`, `body`. Buttons in a loop diagram swap the detail panel; same tabs pattern as tabbed-showcase. Diagram is decorative SVG with `aria-hidden`; the buttons carry the names.

### media-mosaic
Fields: `source` choice (manual, case_media), `section` choice (Case Media sections), `recipe` choice (TODO: name the grid recipes from the five case drafts), `items` group repeater (image, caption, chip) for manual, `lightbox` boolean, `link` (Visit the page). Lightbox is a `<dialog>` with prev and next and focus return. Every image needs alt text; empty alt only when marked decorative.

### media-carousel
Fields: same sources as media-mosaic. Native scroll-snap, counter "02 / 07" in a live region, dots and prev/next buttons (44px). Auto-advance every 3 seconds per the foundations doc, paused on hover, focus and reduced motion, with a visible pause button (WCAG 2.2.2).

### before-after (Mr. Leslie's)
Fields: `pairs` group repeater: `label` (Desktop, Phone), `before` image, `after` image. Reads Case Media rows with section Before and After when on the case template. Static side by side with "Before" and "After" captions (no drag slider in the draft).

### timeline (Mr. Leslie's)
Fields: `source` (manual, milestones), `items` group repeater: `date_label`, `title`, `body`. Ordered list (`<ol>`), horizontal at 900px and up, vertical below.

### deliverables-summary
Fields: `source` (manual, deliverables), `groups` group repeater: `name`, `items` repeater (`item`, `count`). Three columns plus the dark "On the ground" card, which is the group named On the ground.

### team-grid (About)
| Field | Type | Notes |
|---|---|---|
| `table` | hubdbtable | Team |
| `department` | choice (multiple) | Leadership grid vs team grid |
| `surface` | choice light, dark | |
| `recruit_tile` | group: `show`, `title`, `text`, `link` | Links to /careers |

Card links to `/about/team/{slug}`; plain click opens the compact 760px pop-out (same dialog script pattern as portfolio, loading `[data-team-profile]`). Pop-out shows one featured case study in the full dark card (`featured_case_study`, else newest Live case study listing the person).

### author-carousel (Insights)
Fields: `authors` blog author picker repeater or "all authors with posts", `heading`. Card: photo, name, title, "Writes about". Prev and next buttons, scroll-snap; no auto-advance.

### key-takeaways (Insights post)
Fields: `kicker` (default "The short answer"), `answer` richtext, `bullets` text repeater (max 3). Teal-tint panel. Rendered as `<aside aria-labelledby>`.

### related-insights
Fields: `mode` (page tags, chosen tags), `tags` blog tag picker, `limit` (default 3), `heading`. Insights tile style. Hides when no post matches. On HubDB pages "page tags" reads the row's `topics` and `capabilities`.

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
5. Contrast fixes for #8E9C9D text and small white text on #00859B.
