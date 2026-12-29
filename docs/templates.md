# Template list

Every template the theme needs at launch, mapped to the Boilerplate file it starts from. Paths are relative to `src/`.
"Boilerplate" means the file exists in the baseline commit and is changed in place (additive edits only).
"New" means the file is added. Nothing here is built yet; each template still needs its file, field and selector plan approved before code (see `CLAUDE.md`).

Sources: module inventory doc (sections "Page-by-page section map", "System templates and global partials", "Sitemap to templates"), `Theme Scaffolding for Boilerplate.md`, the December 2026 sitemap.

## Layout and partials

| File | Status | Holds | Notes |
|---|---|---|---|
| `templates/layouts/base.html` | Boilerplate | `<head>`, skip link, header partial, `main#main-content`, global cta-banner, footer partial | Add a `hide_cta_banner` switch per template (off on Contact, Careers role pages and system templates). Add the JSON-LD block (see `structured-data.md`). |
| `templates/partials/header.html` | Boilerplate | Global `site-header` module | Replaces the Boilerplate header markup with the global module. |
| `templates/partials/header-no-navigation.html` | Boilerplate | Logo only | Used by landing-report and system templates that should not offer navigation. |
| `templates/partials/footer.html` | Boilerplate | Global `site-footer` module | No LinkedIn link (client request). |
| `templates/partials/breadcrumbs.html` | New | Breadcrumb trail plus BreadcrumbList JSON-LD | Global partial named in the foundations doc. Labels: "Case studies" for /case-studies/ (user, Dec 29, 2026: no "Work" label anywhere), "Insights" for /insights/. |
| `templates/partials/seo-head.html` | New | All Open Graph, Twitter and robots tags, plus Organization JSON-LD | The one source for social metadata (see `seo-aeo-geo.md`). Included in base.html's head block. |
| `templates/partials/portfolio-card.html` | New | One work card (featured image, eyebrow, heading, blurb, big stat); the whole card is one accessible link to the case study page, and tags and the address are never printed (user, Dec 29, 2026; pattern in module-specs.md Part B) | Shared by `work-grid` and `portfolio-cards` so both render the same card. Reads the Case Studies table (Dec 29, 2026: portfolio and case studies are one element; no pop-out). |
| `templates/partials/case-card.html` | New | The full dark case study card | Shared by `team-grid` pop-out, `team-profile.html`, `case-study-rows` promo. |

## Page templates

| File | Status | Type | Used by (launch pages) | Locked sections | Mockup |
|---|---|---|---|---|---|
| `templates/home.html` | Boilerplate | Page, drag and drop | / | hero-banner (home) | Draft_Home |
| `templates/page.html` | New (Boilerplate has none by this name; start from `about.html`) | Page, drag and drop | /strategy, /creative, /technology, /about, /contact, /case-studies/ (Work page), /careers, /privacy-policy, /terms-of-use, /cookie-policy, /accessibility | none | Draft_Strategy, Creative, Technology, About, Contact, Work |
| `templates/sidebar-page.html` | New (requested by the user Dec 29, 2026) | Page, drag and drop | Privacy policy, terms of use, cookie policy, accessibility statement (first use); any long page that needs a table of contents | Page header (breadcrumb, h1, optional "Last updated" line) in full width; `page-contents` module in the sidebar; one drag-and-drop area for the content. Template setting `sidebar_side` (left default, right) | Figma page 5, section "Sidebar page with table of contents" |
| `templates/case-study.html` | New | Page, drag and drop (decided Dec 23, 2026; replaces the Dec 18 HubDB dynamic page plan) | /case-studies/{slug}, one page per case study | Editors add, remove and move modules per page. Every module is typed on the page (user, Dec 29, 2026); no module reads HubDB. The hero's featured image, eyebrow and heading are also entered in the piece's Case Studies row so cards in dynamic modules match. The template prints CreativeWork schema from the page's own fields. New pages start from one of three sections below | Five case study drafts; final section order from the case study layouts mockup (TODO) |
| ~~`templates/portfolio-item.html`~~ | Retired Dec 29, 2026 | Not built. Portfolio pieces are case study pages at /case-studies/{slug}; old /portfolio/ addresses redirect (see the redirect log under team review) | | | |
| `templates/team-profile.html` | New | HubDB dynamic page, Team table | /about/team/{slug} | Content inside `[data-team-profile]` is what the pop-out loads | Team profiles mockup |
| `templates/job-posting.html` | New | HubDB dynamic page, Jobs table | /careers/{slug} | Sticky apply card, application form | Careers mockup |
| `templates/blog/blog-index.html` | Boilerplate (`templates/blog-index.html`, moved into `blog/` only if the team agrees; see question 1) | Blog listing, also renders tag and author views | /insights, /insights/tag/{tag}, /insights/author/{slug} | Listing modules | Draft_Insights; author view has no mockup (see `pages-without-mockups.md`) |
| `templates/blog/blog-post.html` | Boilerplate (`templates/blog-post.html`, same note) | Blog post | /insights/{slug} | Post header, body, author card | Draft_InsightsPost |
| `templates/blog/video-post.html` | New, approved by the user Dec 29, 2026 | Blog post (video) | /insights/{slug} for video posts, such as the website redesign video | video-player (chapters, transcript), short answer, author card, transcript chapters, more videos (media-carousel), cta-banner | `/mnt/project-files/service-pages/transit-and-video/video.html` (copy is sample from the Insights post). Name and folder are suggestions |
| `templates/landing-report.html` | New | Page, drag and drop | Client report pages (noindex) | Report header and closing CTA band | Report templates mockups |
| `templates/hubdb.html` | Boilerplate | Sample | Not used | Keep in the repo, mark `isAvailableForNewContent: false` | n/a |
| `templates/landing-page.html`, `pricing.html`, `qa-test.html`, `about.html`, `contact.html` | Boilerplate | Samples | Not used at launch | Same: keep, hide from new content | n/a |

## System templates

| File | Status | Holds | Mockup |
|---|---|---|---|
| `templates/system/404.html` | Boilerplate | Kicker, h1, lead, site search, Home and Work buttons, four link cards | System templates mockup |
| `templates/system/500.html` | Boilerplate | Static markup only: dark panel, h1, lead, Try again and Home, phone and email | Same |
| `templates/system/search-results.html` | Boilerplate | Search field, type chips with counts, live-region count, results, pagination, empty state | Same |
| `templates/system/subscription-preferences.html` | Boilerplate | Email, checkboxes, unsubscribe from all, Update, Insights side card | Same |
| `templates/system/subscriptions-confirmation.html` | Boilerplate | "You're all set" message, two buttons, four link cards | Same |
| `templates/system/backup-unsubscribe.html` | Boilerplate | Email field with error, Send | Same |
| `templates/system/password-prompt.html` | Boilerplate | Lock icon, h1, lead, password field with error, submit | Same |
| `templates/system/membership-*.html` | Boilerplate | Not used (no member content planned) | Restyle only if memberships are turned on |

## Sections (drag and drop presets)

| File | Status | Purpose |
|---|---|---|
| `sections/hero-section.html` | New | Hero wrapper with the right surface for each hero variant |
| `sections/content-band.html` | New | Surface and padding wrapper: `light`, `muted` (mist), `tint` (teal tint), `dark` (ink) |
| `sections/cta-band.html` | New | Full-width callout wrapper for page-level CTAs other than the global banner |
| `sections/iv-*.html` | New | One prebuilt section per draft band (for example home hero, work bento, results bars, service process, case study rows, team grid, careers listing), with InVerve copy and settings, saved as reusable starters for client sites |
| `sections/iv-case-marketing.html`, `sections/iv-case-website.html`, `sections/iv-case-brand.html` | New (Dec 23, 2026) | Three starter layouts for case study pages: Marketing (heavy storytelling, most modules; DATA and D2A2 are the models), Website (before and after) and Brand (less copy, fewer modules). All three open with the same hero and challenge, goal and solution area; awards sit at the bottom, never in the hero. Section order: TODO from the case study layouts mockup thread |
| Boilerplate `sections/*.html` (call-to-action, cards, hero-banner, multi-column-content, multi-row-content, pricing) | Boilerplate | Keep; they reference Boilerplate modules. Hide pricing from editors. |

## Service subpages and niche pages (launch, decided Dec 22, 2026)

Brand (/creative/brand), Video (/creative/video), HubSpot (/technology/hubspot), Website (/technology/website), Transit (/transit), Higher ed (/higher-ed) and Business (/business) join the launch. None has a mockup. All use `page.html` with existing modules, so no new template is needed:

- Service subpages (HubSpot page mockup layout, approved for now for Brand, Video, HubSpot and Website on Dec 23, 2026): hero-banner (service variant with media) → feature-grid (2 columns) → feature-grid (rules style, 3 columns) → timeline (rising variant) → case-study-rows (pick mode) → split-feature (stat card) → portfolio-cards (pick mode) → related-insights → cta-banner. No FAQ for now (content meeting, Dec 22).
- Niche pages: the same order, filtered by Industry tag. No FAQ is planned for now; see the sitemap review for the open question.
- Transit subpages (decided Dec 22, 2026: the core /transit page keeps its 10 subpages at their current URLs): `page.html` in the service subpage order, with portfolio-cards filtered by Industry = Transit plus the matching Capability, and a breadcrumb Home / Transit / page. Whether they are rebuilt at launch is an open question.
  - **Layout approved by the user Dec 29, 2026** (Vehicle wraps mockup, shared by all 10): hero-banner → route-map (Slim line, bus parked at the current page) → feature-grid (2 columns, with images) → portfolio-cards → route-map (Next stop) → cta-banner. Mockup: Figma page 5 and `/mnt/project-files/service-pages/transit-and-video/subpage.html`.
- Core /transit page (mockup Dec 29, 2026; route map and interior picker approved): hero-banner (photo hero) → logo-wall → route-map (Full) → case-study-rows → media-carousel (Scene picker, the eight CATA interiors) → process-steps → portfolio-cards → stat panel → related-insights → cta-banner. Mockup: `/mnt/project-files/service-pages/transit-and-video/transit.html`.

## Open questions

1. The scaffold spec puts blog templates under `templates/blog/`; the Boilerplate keeps them at `templates/blog-index.html` and `templates/blog-post.html`. Moving them changes the path HubSpot stores for the blog's assigned template. Recommendation: leave them where the Boilerplate has them and update the scaffold spec.
2. Careers: decided Dec 18, 2026. The listing moves to `/careers` with roles at `/careers/{slug}`; the old URL redirects.
4. Transit: decided Dec 22, 2026. The core /transit page and its 10 subpages stay at their current URLs. This replaces the Dec 18 plan to fold them into one hub.
3. HubDB dynamic pages need the template's `templateType: page` with `dynamic_pages` data source set per page in the editor. Confirm in the Demo portal that one template can be bound to each table.
