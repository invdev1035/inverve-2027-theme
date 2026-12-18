# HubDB tables

Generated from `hubdb/spec.py`. Edit the spec, then rerun `python3 hubdb/render_md.py > docs/hubdb-tables.md`.
Schema JSON for the HubDB API is in `hubdb/schemas/`, numbered in creation order.
Two foreign keys point forward or to their own table: Team `featured_case_study` and Case Studies `next_case`. Create those tables without the column, then add it once Case Studies exists.
Every `foreignTableId` is `TODO: id of <table>` until the target table exists in the portal.

| # | Table | Publishes pages | Columns |
|---|---|---|---|
| 01 | Clients (`clients`) | No | 7 |
| 02 | Team (`team_members`) | /about/team/ | 20 |
| 03 | Testimonials (`testimonials`) | No | 8 |
| 04 | Case Media (`case_media`) | No | 10 |
| 05 | Case Stats (`case_stats`) | No | 8 |
| 06 | Deliverables (`deliverables`) | No | 4 |
| 07 | Milestones (`milestones`) | No | 4 |
| 08 | Case Studies (`case_studies`) | /case-studies/ | 34 |
| 09 | Portfolio (`portfolio`) | /portfolio/ | 27 |
| 10 | Services (`services`) | No | 9 |
| 11 | Jobs (`jobs`) | /careers/ | 17 |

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
| `expertise` | Expertise | MULTISELECT | SEO and AEO, Content, Design, Strategy, Websites, HubSpot, Paid media, Branding, Transit, Higher ed | No, up to 4 | “Writes about” chips, Person knowsAbout |
| `industries` | Industries | MULTISELECT | Transit, Higher ed, Business | No | Industry chips, filters |
| `certifications` | Certifications | TEXT | e.g. HubSpot certifications, comma separated | No | Profile credentials line |
| `linkedin_url` | LinkedIn | URL | Profile URL | No | Social link, Person sameAs |
| `other_profile_url` | Other profile | URL | e.g. Behance or Instagram | No | Social link, Person sameAs |
| `booking_url` | Booking link | URL | HubSpot meetings link | No | “Book a meeting” button |
| `featured_case_study` | Featured case study | FOREIGN_ID | → case_studies (one) | No | The pop-out’s featured card; else the newest Live case study that lists the person |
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

## 04. Case Media (`case_media`)

Dynamic pages: off

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `name` | Internal name | TEXT | e.g. “MF ads – Facebook 1” | Yes | Editor picker label |
| `media_type` | Type | SELECT | Image, Video, Embed | Yes | Which field renders |
| `image` | Image | IMAGE | Alt text required | If Image | Galleries |
| `video` | Video | VIDEO |  | If Video | Galleries, carousels |
| `embed_url` | Embed URL | URL | e.g. a social post | If Embed | Social carousels |
| `caption` | Caption | TEXT | Up to 120 characters | No | Under the item |
| `chip` | Chip label | TEXT | e.g. “Facebook ad” | No | Chip on the image |
| `section` | Section | SELECT | Creative, Channels, Print, Social, On the road, Landing page, Before, After | Yes | Groups items into page sections |
| `layout` | Layout | SELECT | Wide, Tall, Square | No | Mosaic recipe |
| `sort_order` | Sort order | NUMBER |  | No | Order within a section |

## 05. Case Stats (`case_stats`)

Dynamic pages: off

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `label` | Label | TEXT | e.g. “Google click-through rate” | Yes | Stat caption, graph axis |
| `display_value` | Display value | TEXT | e.g. “8.65%”. Cooley: percentages only | Yes | Stat number |
| `before_value` | Before | NUMBER | e.g. 4.27 | No | Graph start bar |
| `after_value` | After | NUMBER | e.g. 8.65 | No | Graph end bar |
| `unit` | Unit | SELECT | %, $, Count, x | No | Graph axis |
| `source_note` | Source or date | TEXT | e.g. “Google Ads, 12 months” | No | Footnote under the grid |
| `highlight` | Hero stat | BOOLEAN | Up to 3 per case study | No | Hero glass card, card overlay |
| `sort_order` | Sort order | NUMBER |  | No | Grid order |

## 06. Deliverables (`deliverables`)

Dynamic pages: off

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `group_name` | Group | SELECT | Strategy, Digital, Print and broadcast, On the ground | Yes | Column in “Everything we made” |
| `item` | Item | TEXT | e.g. “Facebook and Instagram ads” | Yes | List item |
| `count` | Count | NUMBER | Optional | No | Number beside the item |
| `sort_order` | Sort order | NUMBER |  | No | Order within a group |

## 07. Milestones (`milestones`)

Dynamic pages: off

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `date_label` | Date label | TEXT | e.g. “Fall 2025” | Yes | Timeline marker |
| `title` | Title | TEXT |  | Yes | Step heading |
| `body` | Text | TEXT | Up to 160 characters | No | Step body |
| `sort_order` | Sort order | NUMBER |  | Yes | Order on the line |

## 08. Case Studies (`case_studies`)

Dynamic pages: /case-studies/

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `hs_name` | Title | built-in | Client name first, e.g. “Michigan Flyer social and search ads” | Yes | Browser title, cards, breadcrumbs |
| `hs_path` | Slug | built-in | Lowercase, hyphens. Fill only when approved | When Live | URL /case-studies/{slug} |
| `client` | Client | FOREIGN_ID | → clients | Yes | Hero kicker (the word “Client” never shows), client filter |
| `headline` | Headline | TEXT | Up to 70 characters; no end punctuation, the module adds the period | No | Page h1; falls back to Title |
| `summary` | Summary | TEXT | Up to 200 characters | Yes | Cards, homepage tile hover, service page rows |
| `status` | Status | SELECT | Draft, In review, Live | Yes | Modules list Live rows only |
| `industry` | Industry | SELECT | Transit, Higher ed, Business | Yes | Industry filters; tag only (the word “Industry” never shows) |
| `services` | Services | MULTISELECT | Strategy, Creative, Technology | Yes, 1 to 3 | Service page rows |
| `capabilities` | Capabilities | MULTISELECT | Campaigns, Branding, Websites, Video, Paid media, Social media, Email and newsletters, Content and SEO, HubSpot, Print and collateral, Vehicle wraps, Recruitment | Yes, 1 to 3 | Chips, capability filters |
| `main_capability` | Main capability | SELECT | Campaigns, Branding, Websites, Video, Paid media, Social media, Email and newsletters, Content and SEO, HubSpot, Print and collateral, Vehicle wraps, Recruitment | Yes | Card chip order, service derived from it |
| `topics` | Topics | MULTISELECT | SEO and AEO, Content, Design, Strategy, Websites, HubSpot, Paid media, Branding, Transit, Higher ed | No, up to 2 | Related Insights posts |
| `tactics` | Tech and tactics | MULTISELECT | Keyword research, Weekly optimization, Ad creative testing, A/B testing, Audience targeting, Landing page, Retargeting, Email automation, HubSpot workflows, Analytics and reporting, Video production, Photography, Copywriting, Media buying, Social listening, Influencer outreach, Community outreach, Print production | No, up to 6 | Word bubbles under “What we did” |
| `card_image` | Card image | IMAGE | Set a focal point; crops to every tile size | Yes | Cards, homepage bento, share image |
| `hero_image` | Hero image | IMAGE | At least 2400px wide | Yes | Case study hero |
| `hero_video` | Hero video | VIDEO | Optional | No | Replaces the hero image when set |
| `client_wanted` | What the client wanted | RICHTEXT | 2 to 4 sentences | Yes | Top of page, first column |
| `solution` | Our solution | RICHTEXT | 1 to 3 sentences | Yes | Top of page, second column |
| `what_we_did` | What we did | RICHTEXT | 1 to 2 short paragraphs | Yes | Top of page, below the columns |
| `media` | Creative | FOREIGN_ID | → case_media (many) | Yes | Middle of page: galleries, carousels, before/after |
| `results` | What happened | RICHTEXT | Real, approved numbers only | Yes | Bottom of page |
| `stats` | Stats | FOREIGN_ID | → case_stats (many) | No | Hero stat card, results grid, stats graph |
| `takeaway` | Takeaway | RICHTEXT | 1 to 2 sentences | No | Closing line after results |
| `testimonial` | Testimonial | FOREIGN_ID | → testimonials (one) | No | Bottom of page; hidden when empty |
| `team` | Team | FOREIGN_ID | → team_members (many) | No | “Who worked on this” faces; the person’s profile lists this case study |
| `deliverables` | Deliverables | FOREIGN_ID | → deliverables (many) | No | “Everything we made” |
| `milestones` | Milestones | FOREIGN_ID | → milestones (many) | No | Timeline section |
| `external_url` | Live link | URL | Optional | No | “Visit the site” link |
| `show_on_home` | Show on homepage | BOOLEAN |  | No | work-bento |
| `pin_home` | Pin to large slot | BOOLEAN | One row at a time | No | work-bento large tile |
| `publish_date` | Publish date | DATE |  | Yes | Newest-first sorting |
| `sort_order` | Sort order | NUMBER | Lower shows first | No | Manual order in lists |
| `card_color` | Card color | SELECT | Deep teal, Teal, Aqua, Chartreuse, Mist, Teal tint, Purple | No | Tile hover panel |
| `next_case` | Next case study | FOREIGN_ID | → case_studies (one) | No | next-case-link; falls back to the next newest |
| `meta_description` | Meta description | TEXT | Up to 155 characters | Yes | Search snippet (dynamic meta tag) |

## 09. Portfolio (`portfolio`)

Dynamic pages: /portfolio/

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `hs_name` | Title | built-in | Client name first, e.g. “Cooley Law School video” | Yes | Browser title, cards, pop-out |
| `hs_path` | Slug | built-in | Match the sitemap slug. Empty when the piece has a case study | When Live | URL /portfolio/{slug} |
| `client` | Client | FOREIGN_ID | → clients | Yes | Card kicker, client filter |
| `summary` | Summary | RICHTEXT | 40 to 80 words | Yes | Card hover, pop-out body |
| `status` | Status | SELECT | Draft, In review, Live | Yes | Modules list Live rows only |
| `launch_wave` | Launch wave | SELECT | Launch, After launch | Yes | Build tracking from the sitemap |
| `industry` | Industry | SELECT | Transit, Higher ed, Business | Yes | Industry filters |
| `services` | Services | MULTISELECT | Strategy, Creative, Technology | Yes, 1 to 3 | Service page filters |
| `capabilities` | Capabilities | MULTISELECT | Campaigns, Branding, Websites, Video, Paid media, Social media, Email and newsletters, Content and SEO, HubSpot, Print and collateral, Vehicle wraps, Recruitment | Yes, 1 to 3 | Wall chips, capability filters |
| `main_capability` | Main capability | SELECT | Campaigns, Branding, Websites, Video, Paid media, Social media, Email and newsletters, Content and SEO, HubSpot, Print and collateral, Vehicle wraps, Recruitment | Yes | Card chip order, service derived from it |
| `topics` | Topics | MULTISELECT | SEO and AEO, Content, Design, Strategy, Websites, HubSpot, Paid media, Branding, Transit, Higher ed | No, up to 2 | Related Insights posts |
| `case_study` | Case study | FOREIGN_ID | → case_studies (one) | No | Card opens the case study instead of the pop-out |
| `team` | Team | FOREIGN_ID | → team_members (many) | No | The person’s profile lists this piece |
| `card_image` | Card image | IMAGE | Set a focal point | Yes | Cards, wall tiles, share image |
| `hero_image` | Hero image | IMAGE | Optional; falls back to card image | No | Pop-out and item page top |
| `media` | Gallery | FOREIGN_ID | → case_media (many) | No | Pop-out and item page gallery |
| `video` | Video | VIDEO | Optional | No | Play badge, video in pop-out |
| `external_url` | Live link | URL | Optional | No | “Visit the site” |
| `result_value` | Result value | TEXT | Approved numbers only, e.g. “46%” | No | Stat overlay on the card |
| `result_line` | Result line | TEXT | Up to 60 characters | No | Stat caption |
| `year` | Year | NUMBER | Four digits | No | Card meta, sorting fallback |
| `publish_date` | Publish date | DATE |  | Yes | Newest-first sorting |
| `sort_order` | Sort order | NUMBER | Lower shows first | No | Manual order on the wall |
| `wall_size` | Wall size | SELECT | Large, Tall, Standard | No | Tile size on the work wall |
| `card_color` | Card color | SELECT | Deep teal, Teal, Aqua, Chartreuse, Mist, Teal tint, Purple | No | Hover panel color |
| `legacy_url` | Old URL | URL | Current site address | No | 301 redirect map; not shown |
| `meta_description` | Meta description | TEXT | Up to 155 characters | Yes | Search snippet (dynamic meta tag) |

## 10. Services (`services`)

Dynamic pages: off

| Column | Label | Type | Options or rules | Required | Feeds |
|---|---|---|---|---|---|
| `name` | Service | SELECT | Strategy, Creative, Technology | Yes | Filter label, cross-sell card title; must match the Services tag values |
| `page_url` | Service page | URL | e.g. /strategy | Yes | Cross-sell card link, filter “See the service” link |
| `kicker` | Kicker | TEXT | Up to 40 characters. TODO: copy from service page drafts | No | Cross-sell card kicker |
| `summary` | Summary | TEXT | Up to 160 characters | Yes | Cross-sell card text |
| `card_image` | Card image | IMAGE | Set a focal point | No | Cross-sell card |
| `card_color` | Card color | SELECT | Deep teal, Teal, Aqua, Chartreuse, Mist, Teal tint, Purple | No | Cross-sell card panel |
| `capabilities` | Capabilities | MULTISELECT | Campaigns, Branding, Websites, Video, Paid media, Social media, Email and newsletters, Content and SEO, HubSpot, Print and collateral, Vehicle wraps, Recruitment | Yes | Capability chips under the service; filter groups |
| `sort_order` | Sort order | NUMBER | Lower shows first | No | Order in rows and filters |
| `status` | Status | SELECT | Draft, Live | Yes | Only Live rows render |

## 11. Jobs (`jobs`)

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
