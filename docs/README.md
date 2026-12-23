# InVerve 2027 theme: build docs

Plans and specs for building the InVerve 2027 site on the HubSpot CMS Boilerplate. Nothing in `src/` has changed from the Boilerplate baseline yet; module and template code starts once each plan below is approved (see `CLAUDE.md`).

| File | What it covers |
|---|---|
| [theme-architecture.md](theme-architecture.md) | How the theme stays on-brand by default and reusable for clients: theme settings, module Styles tab, prebuilt sections |
| [content-alignment.md](content-alignment.md) | Plan changes from the team's content meetings: featured work per service page, About page order, open decisions |
| [heading-structure.md](heading-structure.md) | Keyword headings carry the tags; branded statements carry the visual impact. Fields, markup and the draft sections that need keyword lines |
| [templates.md](templates.md) | Every template, partial and section, mapped to Boilerplate files |
| [theme-settings.md](theme-settings.md) | Style guide tokens mapped to `fields.json`, `theme.json` and CSS custom properties |
| [module-specs.md](module-specs.md) | Field specs for 19 new custom modules and 9 scaffold variants |
| [hubdb-tables.md](hubdb-tables.md) | All 11 HubDB tables and their columns (generated from `hubdb/spec.py`) |
| [seo-aeo-geo.md](seo-aeo-geo.md) | Schema toggles, Open Graph and AEO/GEO fields editors can set in modules and theme settings |
| [structured-data.md](structured-data.md) | JSON-LD per page type |
| [work-library.md](work-library.md) | Portfolio and case studies: separate tables (current plan) or one library, compared option by option |
| [pages-without-mockups.md](pages-without-mockups.md) | Privacy, accessibility, author, tag, closed role and portfolio item pages |
| [launch-checklist.md](launch-checklist.md) | Build, content, QA, go-live and post-launch steps |
| [../redirects/](../redirects/README.md) | 301 map from the December sitemap |

Related design references (outside the repo): module inventory, style guide, HubDB architecture, team profiles, careers, system templates and responsive review mockups, all linked from the gaps doc.
- `sitemap-review.md`: December sitemap checked against the plan; transit subpages decision; questions for the team

**Build in the repo first (user, Dec 23, 2026).** HubSpot portal access comes later. Anything these docs say needs a Demo portal check is untested until then.
