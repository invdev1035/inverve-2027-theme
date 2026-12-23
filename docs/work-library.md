# Portfolio and case studies: separate or one library

Status: open. The team suggested on Dec 23, 2026 that portfolio pieces and case studies become one thing, some shorter than others. The user leans toward keeping them separate, because not every project worth showing is a full case study. The build plan stays on Option A until the user decides. Nothing here changes the tables, templates or redirects yet.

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
