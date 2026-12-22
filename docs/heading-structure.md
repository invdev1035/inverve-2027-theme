# Heading structure: keyword headings, branded statements

Decided Dec 22, 2026, at the content team's request: the heading tags (h1, h2, h3) carry the keyworded line, while the line that visually pops on the page is a branded statement that is not a heading. The tag level and the visual size are set separately in every module. This replaces the Dec 18 pattern where the keyword line and the big headline were both inside the h1.

## The pattern

Every module with a headline uses the same heading group.

| Field | Type | Default | Notes |
|---|---|---|---|
| `heading` | text | none | The keyworded line. This is what carries the tag. Always visible. |
| `heading_level` | choice: h1, h2, h3, h4 | h2 (hero-banner: h1) | Sets the tag only, never the size |
| `heading_size` | choice: Kicker, Small, H4, H3, H2, H2 large, H1, Display | Kicker when a statement is set; otherwise the module's draft size | Visual size only |
| `statement` | text | none | The branded line, such as "Hello, Insight. Meet Impact." Rendered as a paragraph, never a heading |
| `statement_size` | choice: H3, H2, H2 large, H1, Display | The module's draft size | Visual size only |
| `statement_position` | choice: Below the heading, Above the heading | Below | The source order follows the visual order, so screen readers read what sighted users see, in the same order |
| `show_period` | choice: Auto, On, Off | Auto | Auto follows the team's rule below. On and Off override it for one module |

Markup when both are set:

```html
<hgroup class="iv-heading">
  <h2 class="iv-heading__title iv-size--kicker">Marketing strategy process</h2>
  <p class="iv-heading__statement iv-size--h2-large">Strategy isn't a deck. It's a cycle<span class="iv-period" aria-hidden="true">.</span></p>
</hgroup>
```

When only `heading` is set, the module prints the heading alone at `heading_size`, so a descriptive heading can still be the big line where the team wants it.

## Gold period rule (content meeting, Dec 21, 2026)

- The gold (chartreuse) period is added only to H1 and H2 headlines of more than one word. The module adds it; nobody types it.
- Other punctuation is never gold: a headline ending in a question mark or exclamation point keeps its own mark in the text color and gets no gold period.
- Auto mode applies this: the period is added when the module's `heading_level` is h1 or h2, the line has two or more words, and it does not already end in ? or !.
- Decided Dec 22, 2026: the period goes on the large branded statement. The eyebrow keyword line never gets a period. Auto mode therefore checks the level of the heading the statement belongs to (h1 or h2), and puts the period on the statement.

## Eyebrow keyword style

The team agreed on Dec 21 that the small eyebrow tag is the keyword heading, for example the Strategy H1 "MARKETING STRATEGY SERVICES" above the rotating headline (Gina, Angie and Josh; Lee and Michele still to weigh in). Editors type it in sentence case ("Marketing strategy services") and the kicker style shows it in capitals with CSS, so search results and screen readers get normal text.

## Rules

- The keyword heading is always visible. Hiding it, or shrinking it below readable size, is treated as hidden text by search engines and fails WCAG. The smallest allowed size is the kicker style (13px uppercase, 0.14em tracking), which matches the drafts' kicker.
- One h1 per page, in hero-banner or the template's hero. No skipped levels. The tag never changes when a size changes.
- `hgroup` with one heading plus paragraphs is valid HTML. Screen readers announce the heading, then read the statement as text.
- Headings work in the page outline and as AI answer anchors, so keyword headings should read as a topic or a question, such as "Marketing strategy process" or "How long does a website redesign take?"
- Modules whose sections have fixed labels (the case study template's "What the client wanted", "Our solution" and so on) use the label as the heading automatically, and the team writes only the statement.
- Card titles inside grids (team names, case study cards, insight cards) stay as ordinary h3 headings with no statement.

## Modules that get the heading group

hero-banner (all four variants, h1), cta-banner, rich-text-block (optional section heading), split-feature, feature-grid (section heading; card titles stay h3), stats-strip, testimonial-slider, logo-wall, faq-accordion, card-collection, blog-listing-grid, work-bento, work-grid, portfolio-cards, case-study-rows, results-bars, tabbed-showcase, process-cycle, media-mosaic, media-carousel, before-after, timeline, deliverables-summary, team-grid, author-carousel, related-insights, contact-details, job-listings. key-takeaways uses the group too: its default heading is "The short answer" (TODO: content team to confirm or replace with a keyworded heading).

Template-driven pages (case-study.html, portfolio-item.html, team-profile.html, job-posting.html, blog-post.html) apply the same pattern from their data: the h1 is the keyworded title field and the branded headline is the statement.

## HubDB columns this changes

- Case Studies: `hs_name` (title, client name first) becomes the h1 keyword line. `headline` stays the branded statement. Both already exist.
- Portfolio, Team and Jobs: the name or title is the h1. No statement column for now.

## Structural fixes found in the drafts

- Technology "Look under the hood": six panels repeat h3s labelled Requirements, Under the hood and Built on. These become labels inside each panel (a description list), not headings.
- About: each team member's name is an h2 inside the bio pop-ups. In the theme those names are h2 only inside the open dialog, and h3 in the grid cards.

## Draft sections that need a keyword line from the content team

The drafts were written with branded statements as the headings. Each line below needs a keyword heading (the statement stays as written). Lines marked "automatic" get their heading from a fixed label and need no new copy.

| Page | Section (current statement) | Tag | Keyword line needed |
|---|---|---|---|
| Home | Hello, Insight. Meet Impact. | h1 | Exists: "Full-service marketing agency in Lansing, Michigan" |
| Home | The work. | h2 | Yes |
| Home | How do you rise above the noise? | h2 | Yes |
| Home | What we know best. | h3 | Yes |
| Home | In their words. | h2 | Yes |
| All pages | Let's get to work. (CTA banner) | h2 | Yes, written once (global module) |
| Strategy | Think ahead. Think bigger. Think sharper. | h1 | Exists: "Marketing strategy services" |
| Strategy | Strategy isn't a deck. It's a cycle. | h2 | Yes |
| Strategy | The thinking behind the results. | h2 | Yes |
| Strategy, Creative, Technology | Don't take our word for it. | h2 | Yes, one per page |
| Strategy | Questions that get us started. | h2 | Yes |
| Strategy, Creative, Technology | Start to finish, under one roof. | h2 | Yes, one per page |
| Strategy, Creative, Technology | Questions about strategy, creative, technology | h2 | Optional; already descriptive |
| Creative | Inspire a campaign. Inspire a second look. Inspire action. | h1 | Exists: "Creative services" |
| Creative | Creative that moved people. | h2 | Yes |
| Creative | Four ways in. One strategy behind them. | h2 | Yes |
| Creative | What does a creative team do for your marketing? | h2 | Optional; already a question |
| Creative | You see the thinking before the design. | h2 | Yes |
| Technology | Deliver a website. Deliver the right tools. Deliver results. | h1 | Exists: "Technology services" |
| Technology | Built, connected and measured. | h2 | Yes |
| Technology | Look under the hood. | h2 | Yes |
| Technology | Foundation first. Then the tools. Then the proof. | h2 | Yes |
| Technology | One platform for your website, CRM, marketing and sales. | h2 | Optional; already descriptive |
| Work | The work. | h1 | Yes |
| Work | Find work like yours. | h2 | Yes |
| Case studies (5) | Hero headline, such as "From checkerboard to countywide." | h1 | Automatic: the case study title (client name first) |
| Case studies (5) | Section statements, such as "A checkerboard county." | h2 | Automatic: the 2027 template labels |
| About | The people behind the verve | h1 | Yes |
| About | Leadership that clears the way. | h2 | Yes |
| About | Who you'll work with. | h2 | Yes |
| About | Three kinds of smart, one team. | h2 | Yes |
| Insights | Let's talk shop. | h1 | Yes |
| Insights | The voices behind Insights. | h2 | Yes |
| Insights article | Need help with your website redesign? Let's do this. | h2 | Inline CTA: becomes a paragraph, not a heading |
| Contact | Your new marketing partner is just a click or call away. | h2 | Yes |
| Careers | Hero and section statements | h1, h2 | Yes (no approved draft yet) |

Count: 29 keyword lines to write, plus the careers page. The three service pages each need their own line for the shared section types, so each page keeps unique headings.

## Mockup check, Dec 22, 2026

The responsive review mockups were converted to this structure (script: `eyebrow.py` in the project files copy of the review). Checked at 390, 820 and 1440px:

- No horizontal overflow, one h1 per page, no skipped heading levels.
- Every eyebrow renders at 13px, weight 600 or 700, uppercase. Contrast is 4.5:1 or better wherever it can be measured. On photo heroes, white eyebrows rely on the dark overlay and text shadow; they read clearly in screenshots but can't be measured automatically.
- Case study pages: the hero eyebrow is "client · service", so it would become the h1. Recommendation: the case study eyebrow shows the Title field (client name first plus the work), so the h1 is keyworded.
- Generic eyebrows now act as headings: "The work", "In their words", "FAQ", "How we think", "We listen first". They need keyword lines. "Digital advertising" over "Start to finish, under one roof" is the wrong label on all three service pages.
- Sections with no eyebrow at all: Home "The work." and "In their words.", Work h1, Insights featured post and "All articles.", Contact "Your new marketing partner...".
- Long keyword lines in uppercase wrap on phones (the Home h1 eyebrow takes two lines at 390px). Recommendation: keep keyword lines under about 45 characters.
