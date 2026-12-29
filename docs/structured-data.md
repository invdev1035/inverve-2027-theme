# Structured data plan

Editor-facing SEO, AEO, GEO and Open Graph settings (theme defaults, the page SEO module and the SEO tab on modules) are in `docs/seo-aeo-geo.md`. This file covers the JSON-LD the theme outputs, where it comes from and which template or module prints it. All of it is generated from fields, HubDB rows or blog data, never typed by hand per page, and never with invented values: when a source field is empty the property is left out.

Output rule: one `<script type="application/ld+json">` per entity, printed in `{% block head %}` or at the end of the module. Values pass through `|tojson` (or `|escapejs` inside strings) so quotes and line breaks cannot break the script.

| Schema type | Where | Template or module | Source |
|---|---|---|---|
| Organization (as `ProfessionalService`) | Every page | `layouts/base.html`, from theme fields | Name, logo, URL, phone, address, `sameAs` (social URLs from site-footer fields; no LinkedIn link shown in the footer, but the company LinkedIn may still be listed in `sameAs` if the team wants: TODO decision) |
| WebSite + SearchAction | Home only | `home.html` | Site URL, search URL `/search-results?term={search_term_string}` |
| BreadcrumbList | Every page except Home | `partials/breadcrumbs.html` | Same trail as the visible breadcrumb |
| Article (BlogPosting) | Insights posts | `blog-post.html` | Title, description, featured image, `datePublished`, `dateModified`, `author` → Person with the author page URL, `publisher` → Organization `@id` |
| Person | Team profile pages | `team-profile.html` | Team row: name, `jobTitle`, photo, `description` (short_bio), `sameAs` (linkedin_url, other_profile_url), `knowsAbout` (expertise), `worksFor` → Organization `@id` |
| Person (author) | Blog author view | `blog-index.html` author view | Blog author fields; `sameAs` the team profile URL when `blog_author_slug` matches |
| CreativeWork | Case study pages (portfolio items are case studies since Dec 29, 2026) | `case-study.html` | From the page itself (the HubDB row no longer feeds the page): title, description (page meta description), image (hero image), `creator` → Organization, `about` (hero eyebrow keyword), `datePublished` (page publish date). Client is named in `sourceOrganization` only if the Clients row is approved for web (TODO: confirm with the team) |
| Review | Case study pages with a testimonial | `case-study.html` | Only when the Testimonials row is `approved`. Leave out entirely for rider quotes with no name. TODO: confirm with SEO plan; Google ignores self-serving reviews for rich results, so this is for AI answer engines, not stars |
| JobPosting | Careers role pages | `job-posting.html` | Jobs row: title, description (summary + responsibilities + qualifications), `datePosted`, `validThrough`, `employmentType` (FULL_TIME, PART_TIME, CONTRACTOR, INTERN), `hiringOrganization`, `jobLocation`, `jobLocationType: TELECOMMUTE` when Remote, `baseSalary` only when salary_min is set. Omitted for Closed rows |
| FAQPage | Pages with faq-accordion | `faq-accordion` module | The visible questions and answers only. Off by default per instance, so two accordions on one page do not print two FAQPage blocks (`output_schema` boolean) |
| ItemList | Work hub, Careers listing | `work-grid`, `job-listings` | URLs of the items shown, in order |

## Linking

Organization gets `@id: https://www.invervemarketing.com/#organization` (TODO: confirm the production domain). Every other block refers to it by `@id` rather than repeating it.

- `VideoObject` (planned Dec 29, 2026, with the approved video-player module; matches `docs/seo-aeo-geo.md`): name, description, thumbnailUrl, uploadDate, duration and transcript from the module fields; `hasPart` Clip per chapter. Also printed by video fields on hero, split-feature and case study media when a video is set.

## Not planned

- `LocalBusiness` with opening hours: hours are not supplied (TODO in contact-details).
- `AggregateRating`: no rating data exists, and none may be invented.

## Checks before launch

- Google Rich Results Test on one page of each type above.
- Schema.org validator for Person and CreativeWork (not covered by rich results).
- Confirm no JSON-LD prints on noindex report pages.
