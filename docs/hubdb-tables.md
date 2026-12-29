# HubDB tables

Generated from `hubdb/spec.py`. Edit the spec, then rerun `python3 hubdb/render_md.py > docs/hubdb-tables.md`.
Schema JSON for the HubDB API is in `hubdb/schemas/`, numbered in creation order; rebuild it with `python3 hubdb/build_schemas.py`.
Case study pages are built by the team in HubSpot from the three templates, with their content typed on the page (user, Dec 29, 2026). The Case Studies table does not build or fill pages: it holds only the hero-area content (featured image, eyebrow, heading, blurb, big stat and its label), type of work, SEO tags, a feature switch and a per-module hide list, for cards in dynamic modules. `page_url` is the one technical extra, for card links. Launch priority and old addresses live in the sitemap and redirect log.
One foreign key points forward: Team `featured_case_study`. Create the Team table without it, then add it once Case Studies exists.
Retired Dec 29, 2026: the Case Media and Case Stats tables and every Case Studies column outside the user's list (stats, images, awards, testimonial and next case are typed on each page).
Every `foreignTableId` is `TODO: id of <table>` until the target table exists in the portal.

| # | Table | Publishes pages | Columns |
|---|---|---|---|
| 01 | Clients (`clients`) | No | 7 |
| 02 | Team (`team_members`) | /about/team/ | 20 |
| 03 | Testimonials (`testimonials`) | No | 8 |
| 04 | Awards (`awards`) | No | 9 |
| 05 | Case Studies (`case_studies`) | No | 13 |
| 06 | Services (`services`) | No | 9 |
| 07 | Jobs (`jobs`) | /careers/ | 17 |

## 01. Clients (`clients`)

Dynamic pages: off

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `name` | Client name | TEXT | Official name, as it should appear everywhere | Yes | Kickers, filters, schema |
| `short_name` | Short name | TEXT | e.g. CATA | No | Chips and tight spaces |
| `logo` | Logo | IMAGE | SVG or PNG on transparent | No | Logo wall, case study hero |
| `show_logo` | Logo permission | BOOLEAN | Only check with client approval | No | Logo wall shows checked rows only |
| `industry` | Default industry | SELECT | Transit, Higher ed, Business | Yes | Default for new rows |
| `website` | Website | URL |  | No | Schema and links |
| `notes` | Content rules | TEXT | e.g. “Results as percentages only” | No | Editor reference; not shown |

## 02. Team (`team_members`)

Dynamic pages: /about/team/

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `hs_name` | Name | built-in | Full name as it appears on the blog author | Yes | Profile h1, cards, Person schema |
| `hs_path` | Slug | built-in | first-last | Yes | URL /about/team/{slug}; the pop-out loads this page |
| `job_title` | Title | TEXT | e.g. “Account Manager” | Yes | Card and profile |
| `department` | Department | SELECT | Leadership, Strategy, Creative, Technology, Operations | Yes | About page grouping |
| `photo` | Photo | IMAGE | Square crop, alt text = name | Yes | Card, profile, author box |
| `short_bio` | Card line | TEXT | Up to 120 characters | Yes | Card text and meta description |
| `bio` | Full bio | RICHTEXT | 80 to 150 words, third person | Yes | Profile and pop-out |
| `expertise` | Expertise | MULTISELECT | SEO and AEO, Content, Design, Strategy, Websites, HubSpot, Paid media, Branding, Transit, Higher ed, Millage, Social media, Email, Culture, Video | No, up to 4 | “Writes about” chips, Person knowsAbout |
| `industries` | Industries | MULTISELECT | Transit, Higher ed, Business | No | Industry chips, filters |
| `certifications` | Certifications | TEXT | e.g. HubSpot certifications, comma separated | No | Profile credentials line |
| `linkedin_url` | LinkedIn | URL | Profile URL | No | Social link, Person sameAs |
| `other_profile_url` | Other profile | URL | e.g. Behance or Instagram | No | Social link, Person sameAs |
| `booking_url` | Booking link | URL | HubSpot meetings link | No | “Book a meeting” button |
| `featured_case_study` | Featured case study | FOREIGN_ID | → case_studies (one) | No | The pop-out’s featured card, linking to its page; else the newest featured case study |
| `blog_author_slug` | Blog author slug | TEXT | Must match the HubSpot blog author | No | Pulls the 2 latest Insights posts |
| `featured_post_1` | Featured post 1 | URL | Optional override | No | Replaces the latest post |
| `featured_post_2` | Featured post 2 | URL | Optional override | No | Replaces the second latest post |
| `status` | Status | SELECT | Draft, In review, Live | Yes | Only Live rows list |
| `sort_order` | Sort order | NUMBER | Lower shows first | No | Order on the About page |
| `meta_description` | Meta description | TEXT | Up to 155 characters | Yes | Search snippet (dynamic meta tag) |

## 03. Testimonials (`testimonials`)

Dynamic pages: off

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `quote` | Quote | RICHTEXT | Approved wording only | Yes | Quote modules |
| `person_name` | Name | TEXT | Leave empty for riders (no rider names) | No | Attribution |
| `person_title` | Title | TEXT |  | No | Attribution |
| `client` | Client | FOREIGN_ID | → clients | Yes | Attribution, filters |
| `services` | Services | MULTISELECT | Strategy, Creative, Technology | No | Service page “Don’t take our word for it” |
| `approved` | Approved for web | BOOLEAN |  | Yes | Only approved rows render |
| `show_on_home` | Show on homepage | BOOLEAN |  | No | Home “In their words” |
| `video` | Video | VIDEO | Optional | No | Video quote section |

## 04. Awards (`awards`)

Dynamic pages: off

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `name` | Award | TEXT | e.g. “Gold ADDY” | Yes | Award callout, About awards section |
| `issuer` | Given by | TEXT | e.g. “American Advertising Federation” | Yes | Award callout, Organization award schema |
| `year` | Year | NUMBER | Four digits | Yes | Award callout, sorting |
| `category` | Category or entry | TEXT | e.g. “Recruitment video” | No | Award callout detail |
| `url` | Award link | URL | The award or results page on the issuer’s site | No | Off-site link at the bottom of the case study |
| `badge` | Badge image | IMAGE | Only with permission to use the mark | No | Award callout, About awards section |
| `client` | Client | FOREIGN_ID | → clients | No | About page grouping |
| `show_on_about` | Show on About | BOOLEAN |  | No | About awards section |
| `sort_order` | Sort order | NUMBER |  | No | Order in lists |

## 05. Case Studies (`case_studies`)

Dynamic pages: off

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `featured_image` | Featured image | IMAGE | Same image as the page hero; set a focal point, it crops to every card size | Yes | work-bento, case-study-rows, portfolio-cards, work-grid, next-case-link, share image |
| `eyebrow` | Eyebrow (h1) | TEXT | Same as the page hero eyebrow; keyword line, up to 45 characters, no end punctuation | Yes | Card and row eyebrow (work-bento, case-study-rows) |
| `heading` | Heading | TEXT | Same as the page hero heading; up to 70 characters, no end punctuation | Yes | Card and row heading (work-bento, case-study-rows) |
| `blurb` | Blurb | TEXT | Up to 200 characters | Yes | work-bento, case-study-rows, portfolio-cards |
| `hero_stat` | Big stat | TEXT | Same as the page hero stat, e.g. “46%”. Cooley: percentages only. Kept by the user Dec 29, 2026 | No | Big number on work-bento tiles, case-study-rows and portfolio-cards; the card hides the stat when empty |
| `hero_stat_label` | Big stat label | TEXT | Up to 40 characters, e.g. “above the fall enrollment goal” | If stat set | Line under the big stat |
| `type_of_work` | Type of work | SELECT | Marketing, Website, Brand | Yes | Matches the template the page was built from; work-grid filter. Behind the scenes: never printed on cards |
| `industry` | SEO tag: industry | SELECT | Transit, Higher ed, Business | Yes | work-grid and portfolio-cards filters (the word “Industry” never shows) |
| `services` | SEO tag: services | MULTISELECT | Strategy, Creative, Technology | Yes, 1 to 3 | Service page rows (case-study-rows), portfolio-cards filter |
| `capabilities` | SEO tag: capabilities | MULTISELECT | Campaigns, Branding, Websites, Video, Paid media, Social media, Email and newsletters, Content and SEO, HubSpot, Print and collateral, Vehicle wraps, Recruitment, Millage campaigns | Yes, 1 to 3 | work-grid chips, portfolio-cards |
| `featured` | Use in dynamic modules | BOOLEAN | The team decides per piece (user, Dec 29, 2026). Off keeps the page live but out of modules that update on their own | No | work-bento and any module set to show featured pieces |
| `hide_from` | Hide from these modules | MULTISELECT | Homepage tiles, Service page rows, Related case studies, Case studies listing, Next case study, Main menu | No | Empty = can show everywhere. A checked module type never shows the piece, even when hand-picked (user, Dec 29, 2026). Homepage tiles = work-bento, Service page rows = case-study-rows, Related case studies = portfolio-cards, Case studies listing = work-grid, Next case study = next-case-link, Main menu = optional mega menu in site-header |
| `page_url` | Full case study page | URL | Technical: the published page, e.g. /case-studies/data-millage-campaign. Cards hide until it is set | When live | Makes the whole card one link; never printed on the card or on the case study page |

## 06. Services (`services`)

Dynamic pages: off

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `name` | Service | SELECT | Strategy, Creative, Technology | Yes | Filter label, cross-sell card title; must match the Services tag values |
| `page_url` | Service page | URL | e.g. /strategy | Yes | Cross-sell card link, filter “See the service” link |
| `kicker` | Kicker | TEXT | Up to 40 characters. TODO: copy from service page drafts | No | Cross-sell card kicker |
| `summary` | Summary | TEXT | Up to 160 characters | Yes | Cross-sell card text |
| `card_image` | Card image | IMAGE | Set a focal point | No | Cross-sell card |
| `card_color` | Card color | SELECT | Deep teal, Teal, Aqua, Chartreuse, Mist, Teal tint, Purple | No | Cross-sell card panel |
| `capabilities` | Capabilities | MULTISELECT | Campaigns, Branding, Websites, Video, Paid media, Social media, Email and newsletters, Content and SEO, HubSpot, Print and collateral, Vehicle wraps, Recruitment, Millage campaigns | Yes | Capability chips under the service; filter groups |
| `sort_order` | Sort order | NUMBER | Lower shows first | No | Order in rows and filters |
| `status` | Status | SELECT | Draft, Live | Yes | Only Live rows render |

## 07. Jobs (`jobs`)

Dynamic pages: /careers/

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `hs_name` | Job title | built-in | Plain title, e.g. “Account Manager” | Yes | Page h1, listing, JobPosting title |
| `hs_path` | Slug | built-in | Lowercase, hyphens | Yes | URL /careers/{slug} |
| `department` | Department | SELECT | Strategy, Creative, Technology, Operations | Yes | Listing group, filter |
| `location` | Location | TEXT | e.g. “Lansing, Michigan” | Yes | Listing meta, JobPosting jobLocation |
| `workplace` | Workplace | SELECT | On-site, Hybrid, Remote | Yes | Listing chip, JobPosting jobLocationType (Remote = TELECOMMUTE) |
| `employment_type` | Employment type | SELECT | Full time, Part time, Contract, Internship | Yes | Listing chip, JobPosting employmentType |
| `salary_min` | Salary minimum | NUMBER | Whole dollars. Leave empty to hide pay | No | Pay line, JobPosting baseSalary |
| `salary_max` | Salary maximum | NUMBER | Whole dollars | No | Pay line, JobPosting baseSalary |
| `salary_unit` | Salary unit | SELECT | Year, Hour | If salary set | Pay line, JobPosting unitText |
| `summary` | Summary | RICHTEXT | 40 to 80 words | Yes | Listing text, top of the job page |
| `responsibilities` | Responsibilities | RICHTEXT | Bulleted list | Yes | Job page section |
| `qualifications` | Qualifications | RICHTEXT | Bulleted list | Yes | Job page section |
| `date_posted` | Date posted | DATE |  | Yes | Listing sort, JobPosting datePosted |
| `valid_through` | Closes | DATE | Leave empty for open-ended | No | JobPosting validThrough; page hides the apply button after it |
| `indeed_url` | Indeed link | URL | The Indeed posting for this role | No | “Apply on Indeed” button; hidden when empty |
| `status` | Status | SELECT | Open, Closed | Yes | Only Open rows list; Closed pages say the role is filled |
| `meta_description` | Meta description | TEXT | Up to 155 characters | Yes | Search snippet (dynamic meta tag) |
