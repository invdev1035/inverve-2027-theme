# SEO, AEO and GEO settings in modules

User request, Dec 18, 2026: schema markup, SEO, AEO and GEO elements and Open Graph should be built into the theme and easy for editors to set. This plan adds them in three places: a page-level SEO module, an SEO tab on the modules that carry structured content, and theme-wide defaults. It extends `docs/structured-data.md`, which stays the reference for what each template prints automatically.

Rules that apply everywhere:
- Schema only describes what is visible on the page. Hidden or invented values are never output (`CLAUDE.md` section 1).
- Every JSON-LD block is built from field values with `|tojson`, so editors never type code.
- Every schema toggle has help text saying what it outputs and when to leave it off.
- Markup goes into `<head>` with HubL's `require_head` tag ([HubSpot changelog](https://developers.hubspot.com/changelog/module-fields-can-be-nested-4-levels-deep-and-new-require_head-tag)), so modules placed anywhere on the page can still add head tags. TODO: confirm `require_head` works inside drag-and-drop modules in the Demo portal.

## 1. Theme settings: site-wide defaults (new `seo` group in `fields.json`)

| Field | Type | Default | Used for |
|---|---|---|---|
| `organization_name` | text | InVerve Marketing | Organization JSON-LD, og:site_name |
| `organization_type` | choice: Organization, ProfessionalService, LocalBusiness | ProfessionalService | Organization JSON-LD |
| `logo` | image | TODO: final logo file | Organization logo |
| `same_as` | url, repeater | TODO: social profile URLs (company LinkedIn may appear here even though it is not in the footer: confirm) | Organization sameAs |
| `default_share_image` | image | TODO: 1200 x 630 brand image | og:image fallback when a page has none |
| `twitter_handle` | text | TODO, optional | twitter:site |
| `knows_about` | text, repeater | Strategy, Creative, Technology, Transit marketing, Higher ed marketing, HubSpot (TODO: confirm list) | Organization knowsAbout, a strong GEO entity signal |
| `area_served` | text, repeater | TODO: for example Michigan, United States | Organization areaServed |

For a client site these are the first settings to change, alongside the brand tokens.

## 2. Page SEO module (`iv-page-seo`)

A module placed once per page (locked into `page.html`, `home.html` and `landing-report.html`; HubDB and blog templates fill the same tags from their own data). It renders nothing visible; editors use its fields.

| Field | Type | Notes |
|---|---|---|
| `og_title` | text | Defaults to the page title |
| `og_description` | text, 200 characters | Defaults to the meta description |
| `og_image` | image, 1200 x 630 | Defaults to the featured image, then the theme default |
| `og_type` | choice: website, article, profile | website |
| `twitter_card` | choice: summary_large_image, summary | summary_large_image |
| `page_schema_type` | choice: None, WebPage, AboutPage, ContactPage, CollectionPage, Service | Per template (service pages = Service) |
| `service_name`, `service_description`, `service_type` | text | Shown when type = Service |
| `about_entities` | text, repeater | Topics the page is about; outputs `about` and `mentions` (GEO) |
| `last_reviewed` | date | Shows a visible "Last updated" line when set, and outputs dateModified (AEO freshness signal) |
| `speakable` | boolean | Marks the page's key-takeaways answer as speakable (off by default) |
| `noindex` | boolean | Adds a robots noindex tag (report pages, thank-you pages) |

HubSpot already prints a title, meta description and canonical from page settings, so this module never duplicates them. TODO: check in the Demo portal which og tags HubSpot's `standard_header_includes` already prints, and only add the missing ones or override with the editor's values.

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
