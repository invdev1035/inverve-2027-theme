# Portfolio and case studies: separate or one library

Status: decided Dec 23, 2026: Option D, case studies as editable pages with HubDB as the index. The build docs, HubDB spec and schemas now follow it. The rest of this page is kept as the record of the options.

Earlier status: open. The team suggested on Dec 23, 2026 that portfolio pieces and case studies become one thing, some shorter than others. The user leans toward keeping them separate, because not every project worth showing is a full case study. On Dec 23 the team also replied that case studies need page-level flexibility (modules that support the format but can be moved), with different shapes for website, brand and marketing case studies, and asked to meet before any case study code. Option D below answers that. The build plan stays on Option A until the user decides. Nothing here changes the tables, templates or redirects yet.

## The options

| | A. Two tables (current plan) | B. One library, no label difference | C. One table with a type field |
|---|---|---|---|
| HubDB | `case_studies` (17 rows) and `portfolio` (66 rows), linked by a foreign key | One `work` table (67 rows) with a `format` field: Short or Full story | One `work` table (67 rows) with a `type` field: Portfolio piece or Case study |
| What visitors see | Two kinds of page and two labels | One kind of page; some are longer | Two labels from one table: "Case study" pages and "Portfolio" pieces |
| Address | /case-studies/{slug} and /portfolio/{slug} | One prefix for all | One prefix for all, or two prefixes if a Demo portal test shows one table can feed two dynamic pages, each limited to one type (TODO: verify; not confirmed) |
| Templates | `case-study.html` and `portfolio-item.html` | `work-item.html`; empty sections stay hidden | `work-item.html`; the type sets the label, breadcrumb and schema, and empty sections stay hidden |
| Editing | A project with both a story and a piece has two rows. Upgrading a piece to a case study means a new row, a new address and a redirect | One row per project. Adding the story sections upgrades it in place | One row per project. Upgrading means writing the story and switching the type. If the type sets the address, the address changes and needs a redirect |
| Cards and pop-out | Case study cards open the page; portfolio cards open the pop-out | Short entries keep the pop-out; full stories open the page | Same as B, keyed by type |
| Work page | One wall with both kinds of tile | One wall, plus a "Full stories" filter | One wall, plus a "Case studies" filter |
| Structured data | CreativeWork on both; Review on case studies with an approved testimonial | Same, on one template | Same, keyed by type |
| Redirects | 37 existing /portfolio/{type}/{slug} URLs redirect either way, because the type folder goes away | Same count | Same count |

## Option D. Case studies as editable pages, HubDB as the index (chosen)

What the team settled on Dec 23: three core layouts (Marketing: heavy storytelling and many modules; Website: before and after; Brand: less copy and fewer modules). Every case study keeps the same main feature area (the hero stat plus challenge, goal and solution), held in HubDB. Editors can add, remove and move modules on each page. New modules: an interactive before and after slider, and percentage bars. Awards move out of the hero to a callout at the bottom that links to the award site. Still open: Josh's sitemap column marking the launch case studies, and whether other work launches as short portfolio pages.

Case studies become regular HubSpot pages that editors arrange with movable modules, starting from three layouts (website, brand, marketing). HubDB keeps one row per case study as the index that feeds the Work page, homepage tiles, service page rows, related work and team profiles. Short portfolio pieces stay as HubDB dynamic pages.

### Checks

| Question | Answer | Source |
|---|---|---|
| Can a HubDB dynamic page vary its module order per row? | No. A dynamic page is one page in the editor, so modules placed in its drag-and-drop area are the same for every row. The only per-row variation is template logic reading a column, for example a `layout` column picking one of three fixed section orders. That gives three shapes but no moving of modules per case study, which is what the team asked for | HubSpot community thread on drag and drop with HubDB; the dynamic pages overview says nothing about per-row module placement |
| Can a module on a regular page read its facts from a chosen HubDB row? | Yes. The `hubdbrow` module field lets an editor pick a row and fetch chosen columns. A module can also find the row itself by matching a `page_url` column to the current page's path, so the editor picks nothing and nothing is typed twice | HubSpot module and theme fields reference (HubDB Row field) |
| Does the address change? | No. Regular pages can sit at /case-studies/{slug}, the address decided Dec 18 | |

### What changes

| Area | Change |
|---|---|
| Templates | `case-study.html` becomes a regular page template with a drag-and-drop area, plus three starter layouts saved as sections: website, brand and marketing. `portfolio-item.html` stays a dynamic page |
| Modules | The case study modules (case hero, stats strip, challenge and solution, media mosaic, results, testimonial, deliverables, timeline, next case) read the index row by page path and fall back to their own fields. Galleries and creative sections become normal module content on the page |
| HubDB | The `case_studies` table keeps the facts that other pages reuse: title, client, summary, card image, tags, stats, testimonial, team, status and a new `page_url` column. Dynamic pages are turned off for it. The long story fields (what the client wanted, solution, results) move to the page. Case Media, Deliverables and Milestones are no longer needed for case studies |
| Cards and listings | Unchanged. Cards link to `page_url` instead of a dynamic page path |
| Schema markup | The page template looks up the index row by path and prints CreativeWork, and Review where there is an approved testimonial, the same as before |
| Team profiles | Unchanged. The `team` column on the index row still lists who worked on what |
| Publishing | Two steps: publish the page, then set its index row to Live. A Live row with no published page would link to a missing page, so the listing modules skip rows with an empty `page_url` |

### What doesn't hold up, or is lost

- It reverses the Dec 18 decision that case studies are HubDB dynamic pages, so that adding a row publishes a case study. The user would need to approve that change.
- The page and its index row can drift apart. Pulling the facts from the row by path keeps the shared facts in one place. The story text lives only on the page, so it is never typed twice.
- Starter layouts are copies. Changing a layout later updates new case studies only, not the ones already built.
- Nothing is lost for portfolio pieces.

## Optional sections, in every option

Any template here can hide a section when its HubDB column or child rows are empty. A case study with only an image, a summary and "what we did" publishes as a short page, and gains sections at the same address as the team fills them in. Links that promise a full story (homepage result bars, "See the case study" buttons) hide until that story is written.

## How HubDB makes updates easier, in every option

The team edits rows in a table, not pages. A row's columns feed its page, its card on the Work page, the homepage tiles, the service page rows and the team profile of each person who worked on it. Adding a stat, a testimonial or a gallery image is adding a row in a child table and picking it. New entries publish by setting Status to Live.

## Draft files for B and C

A merged import file and table schema were drafted on Dec 23 and kept outside the repo: `/mnt/project-files/hubdb/options/work.csv` (67 rows, sitemap slugs, 17 noted as planned full stories) and `08-work.json`. For Option C, the `format` column becomes `type`.

## What each option needs decided

- A: nothing new. The Dec 18 decisions stand (/case-studies/{slug}, /portfolio/{slug}).
- B: the single prefix, and whether to keep the sitemap slugs (`d2a2-brand`) or the Dec 18 pattern (`d2a2-transit-branding`).
- C: the label on each project, whether the two types share one prefix, and the same slug question.
- D: approval to reverse the Dec 18 dynamic page decision for case studies, the three starter layouts (after the team's meeting and Josh's draft), and who sets a case study's index row to Live.

## The team's content template (Case Study Template 2027, received Dec 23, 2026)

**Update, Dec 29, 2026 (user):** the team builds each case study page in HubSpot from one of the three templates and types every section on the page. The Case Studies HubDB table only repeats the hero-area content (featured image, eyebrow, heading, blurb, big stat and its label), type of work, SEO tags, a feature switch and a per-module hide list, plus `page_url` for card links, so dynamic modules can show the piece. The Case Stats and Case Media tables are retired. The table below shows where each section lives now. The Dec 23 comparison above is kept as history.

Section names and where each lives:

| Template section | Where it lives | Required |
|---|---|---|
| Client (label not shown) | Page: hero eyebrow (client · industry keyword line, the h1); repeated in the HubDB `eyebrow` | Yes |
| Industry (label not shown) | Page: hero eyebrow; HubDB `industry` tag for filters | Yes |
| The Challenge | Page: case-overview field | Yes |
| The Goal | Page: case-overview field | Yes |
| The Solution | Page: case-overview field | Yes |
| Tech & Tactics Used (word pills, not a list) | Page: pills field in case-overview | Optional |
| The Creative | Page modules: media-mosaic, media-carousel, before-after, video | Optional, varies by layout |
| The Results, plus a closing paragraph | Page: rich text module | Optional at launch |
| Awards (badge if applicable) | Page: award-callout at the bottom (manual, or picked from the Awards table) | Optional |
| Graph of stats | Page: progress-bars fields | Optional |
| Testimonial | Page: testimonial module (manual, or picked from the Testimonials table) | Optional |

Order on the page, per the template notes: most copy at the top, the creative in the middle, then the results, awards, stats graph and testimonial at the bottom.

Not in the template, but every case study needs them:
- **Heading:** the large statement at the top of the page (typed on the page, repeated in HubDB `heading`, up to 70 characters).
- **Hero stat:** one stat typed in the hero and repeated in HubDB `hero_stat` and `hero_stat_label` for cards (user, Dec 29, 2026).
- **Layout:** Marketing, Website or Brand.
- **Featured image (hero image, repeated in HubDB for cards) or hero video.**

The template's example confirms that the MSU College of Arts and Letters piece and the "MSU nonprofit leadership program" case study are the same project.

## Proposed layouts (pending the user's approval)

The case study layout mockups (https://claude.ai/artifact/DqXbW6wY2Sfe6WzoiG6T8h, files in `/mnt/project-files/case-study-layouts/`) propose the section order below. Nothing here is in the specs until the user approves.

- Fixed top, from HubDB: hero (client and industry, statement, image, one stat, no award), optional opening line, challenge, goal and solution (each with a headline, main text and optional detail), tactics pills.
- Marketing: media-mosaic, two-card approach, split-feature video quote, social media-carousel, print media-mosaic, deliverables-summary, results, percentage bars, testimonial.
- Website: before-after (desktop), before-after (phone frame), store screenshot with platform cards, media-mosaic, deliverables-summary, results, percentage bars, testimonial.
- Brand: brand system (logo, meaning, colors, type), before-after, media-mosaic, results, percentage bars.
- Fixed bottom: awards, next-case-link, cta-banner. Timeline stays available but is in no starter.

Changes to the specs if approved:
1. before-after: add a frame choice (none, phone) to the slider spec.
2. progress-bars: add an optional marker for a before value or a benchmark. Growth figures over 100% stay in the stats strip.
3. New `tactics-pills` module reading the row's `tactics`.
4. New `brand-system` module: logo, letter meanings, swatches and type.
5. Results: a summary text field above the stats.
6. Case Studies table: an `opening_line` column, and a headline column each for challenge, goal and solution.
7. Update Dec 23 (D2A2 moved to Marketing by the user): the Marketing layout gets an optional timeline after the results and may use the before and after slider. The Brand example is now Buckeye Southeast Transit (the mockup thread's pick, not confirmed), with the same sections.
8. hero-banner (case variant): an optional mobile image for screens 1180px and narrower, and an option to turn the dark overlay off.
