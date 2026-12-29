# Pages without mockups

Launch pages the full-site drafts do not show. Each spec uses only modules and styles already in the plan, so no new design is needed; copy is TODO for the team. The team may still want a visual pass on these.

## Privacy policy (/privacy-policy)

- Template: `sidebar-page.html` (Dec 29, 2026; mockup on Figma page 5).
- Sections: page header (h1 "Privacy policy", "Last updated" line) → page-contents in the sidebar → rich-text-block (long-form style, max 72 characters per line) → no cta-banner.
- Content: TODO: current policy text from the live /privacy-policy page, reviewed by the client. The page keeps its existing URL.
- Headings: h1 in the hero, h2 per policy section, h3 for subsections.
- The table of contents is the `page-contents` module: sticky sidebar on desktop, a collapsible "On this page" bar on tablet and phone. No accordions.

## Accessibility statement (/accessibility)

- Linked from the footer's legal bar in the drafts, but not in the December sitemap. TODO: confirm the page and its URL.
- Template: `sidebar-page.html`. Sections: page header → page-contents → rich-text-block.
- Content outline (copy TODO, nothing invented): commitment and standard (WCAG 2.1 AA), measures taken, known limitations, feedback contact (phone and email), date of last review.

## Insights author page (/insights/author/{slug})

- Template: the author view of `blog-index.html` (HubSpot renders it from the blog listing template).
- Layout: hero with author photo, name as h1, title, bio, "Writes about" chips, LinkedIn link and a link to the team profile when one exists → blog-listing-grid filtered to the author (no featured post) → cta-banner.
- Structured data: Person (see `structured-data.md`).
- Decided by the user Dec 29, 2026: keep both and connect them. The author page adds the `author-profile` module (full team profile link, Meet the whole team, Articles by the author, Related articles); the team pop-out and profile link back to the author page.

## Insights tag page (/insights/tag/{tag})

- Template: tag view of `blog-index.html`. Hero kicker "Topic", h1 = tag name, blog-listing-grid filtered.
- Set to noindex (recommendation in the tag architecture section; confirm with the SEO plan).

## Search results (/search-results)

- Mocked up in the system templates mockup. Listed here because the drafts don't show it.

## Careers role closed state

- A Closed Jobs row: the page stays live, shows "This role has been filled", hides the apply card and form, and links to /careers. JobPosting JSON-LD is not printed.

## Portfolio item page (/portfolio/{slug})

- No mockup; layout specified in the inventory doc. A quick visual mockup is recommended before the template is built, since 20 launch pages use it.

## Service subpages and niche pages (launch)

Brand, Video, HubSpot, Website, Transit, Higher ed and Business have no mockup. Layout is in `templates.md`. A quick mockup of one service subpage and one niche page is recommended before build, since seven launch pages depend on them. Copy is being written by Gina, with Angie reviewing.
