# SEO, AEO and GEO settings in modules

User request, Dec 18, 2026: schema markup, SEO, AEO and GEO elements and Open Graph should be built into the theme and easy for editors to set. This plan adds them in three places: a page-level SEO module, an SEO tab on the modules that carry structured content, and theme-wide defaults. It extends `docs/structured-data.md`, which stays the reference for what each template prints automatically.

Rules that apply everywhere:
- Schema only describes what is visible on the page. Hidden or invented values are never output (`CLAUDE.md` section 1).
- Every JSON-LD block is built from field values with `|tojson`, so editors never type code (the one exception is the optional advanced JSON-LD field).
- Every schema toggle has help text saying what it outputs and when to leave it off.
- Social metadata is printed only by `partials/seo-head.html` (section 2). Module JSON-LD uses HubL's `require_head` tag ([HubSpot changelog](https://developers.hubspot.com/changelog/module-fields-can-be-nested-4-levels-deep-and-new-require_head-tag)) so schema from any module lands in the head; it adds tags and never replaces HubSpot's own.

## 1. Theme settings: site-wide defaults (new `seo` group in `fields.json`)

| Field | Type | Default | Used for |
|---|---|---|---|
| `organization_name` | text | InVerve Marketing | Organization JSON-LD, og:site_name |
| `organization_type` | choice: Organization, ProfessionalService, LocalBusiness | ProfessionalService | Organization JSON-LD |
| `logo` | image | TODO: final logo file | Organization logo |
| `same_as` | url, repeater | TODO: social profile URLs (company LinkedIn may appear here even though it is not in the footer: confirm) | Organization sameAs |
| `default_share_image` | image | TODO: 1200 x 630 brand image | og:image, printed only when a page has no featured image (so HubSpot prints none) |
| `twitter_handle` | text | TODO, optional | twitter:site |
| `knows_about` | text, repeater | Strategy, Creative, Technology, Transit marketing, Higher ed marketing, HubSpot (TODO: confirm list) | Organization knowsAbout, a strong GEO entity signal |
| `area_served` | text, repeater | TODO: for example Michigan, United States | Organization areaServed |

For a client site these are the first settings to change, alongside the brand tokens.

## 2. Social metadata: one source in `base.html`, settings in `iv-page-seo`

Decided Dec 18, 2026, after the user's research: all Open Graph and Twitter output comes from one partial, `templates/partials/seo-head.html`, included in the `{% block head %}` of `layouts/base.html`. Modules never print social tags themselves, because duplicate OG properties make platforms pick the first or last occurrence unpredictably.

- **Core tags** (`og:title`, `og:description`, `og:url`, `og:type`, `og:image`): HubSpot generates these from page settings. The partial prints a core tag only when HubSpot's own head output does not already contain it (website pages, landing pages, blog posts and HubDB pages may differ). Values come from `page_meta.html_title`, `page_meta.meta_description`, `content.absolute_url`, and `og:type` = article on blog posts and website elsewhere. TODO: view the page source of each page type in the Demo portal and record which core tags HubSpot prints, then set the partial's rules.
- **Supplemental tags** (`og:site_name`, `og:locale`, `og:image:alt`, `og:image:width`, `og:image:height`, `article:*`, `twitter:site`, `twitter:creator`): always printed by the partial, from theme settings and page data.
- **Editor settings:** the `iv-page-seo` module holds the fields below. It sits in each template with `export_to_template_context=True`, so the partial reads its values and the module renders nothing itself. Title, meta description and featured image stay in HubSpot's page settings, and the module's help text points there.

| Group | Field | Type | Output |
|---|---|---|---|
| Social | `og_type` | choice: website, article, profile | `og:type` where HubSpot doesn't set it (TODO: check pages in the Demo portal) |
| Social | `site_name` | text, inherits theme `organization_name` | `og:site_name` |
| Social | `locale` | text, default en_US | `og:locale` |
| Social | `image_size` | boolean, default on | `og:image:width` and `og:image:height` from the featured image |
| Social | `twitter_site`, `twitter_creator` | text, site inherits theme `twitter_handle` | `twitter:site`, `twitter:creator` if HubSpot leaves them empty |
| Article | `author`, `section`, `tags`, `published`, `modified` | text, text, text repeater, date, date | `article:*` tags (blog and case study templates fill these from data) |
| Page schema | `page_schema_type` | choice: None, WebPage, AboutPage, ContactPage, CollectionPage, Service | JSON-LD; per template default (service pages = Service) |
| Page schema | `service_name`, `service_description`, `service_type` | text | Shown when type = Service |
| Page schema | `about_entities` | text, repeater | `about` and `mentions` (GEO) |
| Freshness | `last_reviewed` | date | Visible "Last updated" line plus `dateModified` (AEO) |
| Freshness | `speakable` | boolean, off | Marks the key-takeaways answer as speakable |
| Advanced | `robots` | choice: index, noindex, noindex nofollow | Robots meta tag (report and thank-you pages) |
| Advanced | `custom_meta` | repeater: name or property, content | Extra meta tags, for example verification tags |
| Advanced | `custom_json_ld` | text area, off by default | For one-off schema; help text warns it must describe visible content and pass the Rich Results Test |

## 3. SEO tab on structured modules

These modules get a third tab, "SEO", next to Content and Styles. Each schema output is a toggle with a sensible default.

| Module | Schema it can output | Default | Extra SEO, AEO, GEO fields |
|---|---|---|---|
| faq-accordion | FAQPage | On for the first FAQ on a page; help text says to keep only one on | Answer written for direct quoting: first sentence answers the question (help text) |
| key-takeaways | Part of the page's Article or WebPage as `abstract`; speakable target | On | `answer` capped at 60 words, plus up to 3 bullets: the short answer AI tools quote |
| hero-banner (case variant) and case-study.html | CreativeWork with client, date, about | On | Stats are listed only when approved |
| stats-strip | Adds stats as `PropertyValue` items to the case study | On in case studies, off elsewhere | `source_note` required when on |
| testimonial-slider | Review (only approved, named quotes) | Off | Help text: Google shows no stars for self-published reviews; value is for AI answers |
| team-grid and team-profile.html | ItemList of Person; Person on profiles | On | `knows_about`, `same_as` from the Team table |
| author-carousel | ItemList of Person (authors) | Off | |
| job-listings and job-posting.html | ItemList; JobPosting per role | On | Salary output only when filled |
| contact-details | ProfessionalService with address, phone, hours, geo | On, Contact page only | `latitude`, `longitude`, `opening_hours` (TODO: hours) |
| process-cycle | HowTo with the four steps | Off | Google no longer shows HowTo rich results, but the steps help AI answers |
| timeline | ItemList of events | Off | |
| media-mosaic, media-carousel, before-after | ImageObject with caption and creator | Off | Alt text required; caption field for context |
| Video fields (hero, split-feature, portfolio) | VideoObject with name, description, thumbnail, upload date, duration | On when a video is set | `transcript` rich text field (AEO: quotable text) |
| logo-wall (awards mode) | Organization `award` entries | Off | |
| related-insights, portfolio-cards, case-study-rows, work-grid | ItemList of the linked items | Off | Descriptive link text, never "Read more" alone |
| breadcrumbs partial | BreadcrumbList | Always | |

## 4. AEO and GEO practices built into modules

- **Answer first:** key-takeaways and the FAQ help text ask for a direct one-sentence answer before any detail.
- **Visible freshness:** "Last updated" lines on Insights posts, case studies and legal pages, matching dateModified.
- **Authorship:** bylines link to team profiles with credentials (Person schema, sameAs, knowsAbout).
- **Entities:** one Organization `@id` referenced from every block, so search and AI tools tie the site, people and work together.
- **Sources:** a `sources` repeater (title, URL) on rich-text-block and Insights posts, rendered as a "Sources" list and output as `citation`. Supports claims with links, which AI answer engines favor.
- **Clean headings:** one h1, ordered h2 and h3 (already a theme rule), so answers can be lifted by section.
- **Descriptive images:** alt text required on every content image field (help text and empty-alt warning in the editor).

## 5. Guardrails

- A schema checker runs in the launch QA: Rich Results Test and the Schema.org validator on one page per template (`docs/launch-checklist.md`).
- Duplicate types: if two FAQ modules both have schema on, the second prints nothing. TODO: confirm a request-scoped flag works across modules in HubL; if not, the help text and a QA check cover it.
- Report pages and thank-you pages default to noindex with no schema.
