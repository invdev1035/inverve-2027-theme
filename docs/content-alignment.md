# Content alignment with the team's meeting notes

Reconciles the build plan with the content meetings of Dec 21 and Dec 22, 2026 (Lisa, Josh, Michele, Gina, Angie). Copy rewrites stay with the people the notes assign them to. This file tracks only what changes in the theme plan and data.

## Changes made to the plan

| Topic | Notes say | Plan change | File |
|---|---|---|---|
| Keyword headings | The small eyebrow tag carries the H1, H2 and H3 keywords | Standard heading group: keyword heading plus branded statement | heading-structure.md |
| Gold period | Only on H1 and H2 headlines of more than one word; never on ? or ! | `show_period` Auto rule | heading-structure.md, module-specs.md |
| Featured work on service pages | Hand-picked lists for Strategy, Creative and Technology | case-study-rows gets a pick mode that takes Case Studies or Portfolio rows | module-specs.md |
| FAQs | None for now on Jobs, Brand, Video, HubSpot and Website pages | faq-accordion is optional on every page; those pages are planned without it | this file |
| About page | Lead with InVerve info; update leaders; awards section; drop "See yourself on our team?" | New section order below; recruit tile has no default copy | this file |
| Launch data | Featured pieces must be live at launch | Independent Bank, CATA RYDZ and Cooley website portfolio rows moved to the Launch wave | hubdb/csv/portfolio.csv |

## Featured work per service page (Josh and Lisa, Dec 21)

| Page | Featured | Row in the data | Status |
|---|---|---|---|
| Strategy | D2A2 | Case study "D2A2 branding" | Ready. Tagged Creative only, so pick mode is needed to show it on Strategy |
| Strategy | MSU College of Arts and Letters | Case study "MSU nonprofit leadership program branding and ads" | Confirmed the same project by the team template example (Dec 23). Rename the row to name the College of Arts and Letters program |
| Strategy | Independent Bank | Portfolio "Independent Bank account acquisition" (/portfolio/independent-bank-ad-campaign) | Portfolio only, no case study. Moved to Launch |
| Creative | CATA Rydz | Portfolio "CATA RYDZ launch" (/portfolio/cata-rydz-launch) | Portfolio only. Moved to Launch |
| Creative | National Food Group website | Portfolio "National Food Group website" | Portfolio only, already Launch |
| Creative | VMC video | Portfolio "Vicinity Motor Corporation video" (/portfolio/vmc-video) | Portfolio only, already Launch |
| Technology | Cooley Law School website | Portfolio "Cooley Law School website" | Portfolio only. Moved to Launch |
| Technology | Momentum Health lead generation system architecture | None | TODO: new Clients row, a Portfolio or Case Studies row, copy and images |
| Technology | The Rapid Service Hub ticketing system | Case study "The Rapid HubSpot work" and portfolio "the-rapid-customer-support" | TODO: retitle to name the Service Hub ticketing work |
| Technology | Michigan Chamber of Commerce website (future) | None | Future: add as a Draft row when work starts |
| Technology | TARTA (future) | None | Future: add as a Draft row when work starts |

Portfolio-only picks show the work without stats. Any of them can be upgraded to a full case study later without changing the page.

## About page section order (Angie, Dec 22)

1. hero-banner (simple): lead with who InVerve is, concise, drawn from the approved copy. The "verve" definition stays only if the copy keeps it.
2. Awards: a short section or paragraph about awards and recognition (rich-text-block, or feature-grid if there are several). Replaces or follows the awards ticker; whether the ticker goes is still open.
3. team-grid (leadership): updated leader copy (Gina is pulling older copy from the current homepage).
4. team-grid (team) with the recruiting tile; tile copy TODO, not "See yourself on our team?".
5. feature-grid: three kinds of smart.
6. cta-banner.

## Copy in progress (owned by the team)

- Homepage: header video (one more scene, slower, Capitol and building fronts), strategy pillar copy, "integrate it" for technology, "graphics" under creatives, geeks copy, Know Your Business and Marketing with Purpose edits (Josh swapping one D2A2 example), "deepest" in the niches copy.
- Technology hero rotating line: "integrate tracking and reporting".
- Revisions from the Word doc: Jobs, Brand, Video, HubSpot, Website. About the same length as the current site, keyword headlines, no FAQs.
- New Word docs: Higher ed, Transit, Business. Angie reviews, then the copy comes into Claude.
- Josh, with Gina, decides which headlines are H1 and H2.

## Decided Dec 22

- The gold period goes on the large branded statement, never on the eyebrow keyword line. The team will check the structure and style against the mockups.
- Brand, Video, HubSpot, Website and Business join the launch, along with Transit and Higher ed.

## Decided Dec 23 (team answers)

- All pages get new copy, including the 10 transit subpages (Gina and Angie).
- Transit is reached from the homepage.
- Careers at /careers; legal pages split out.

## Decided Dec 23 (team meeting)

- Case studies stay separate from portfolio pieces. They are drag-and-drop pages built from three layouts (Marketing, Website, Brand), with the hero stat, challenge, goal and solution held in HubDB so they stay consistent and feed other pages. See `work-library.md` option D.
- New modules: before and after slider (Website and Brand) and percentage bars.
- Awards appear at the bottom of a case study, linking to the award site, never in the hero.
- DATA and D2A2 are the most complete concepts to build from.

## Launch picks (Josh's Priority column, confirmed by the user Dec 23)

19 pieces. The layout for each is a proposal sorted by name; the team confirms.

| Proposed as | Pieces |
|---|---|
| Case study, Website layout | Mr. Leslie's Cheesecakes website, Michigan Flyer website, National Food Group website |
| Case study, Brand layout | D2A2, Hytch, Imagine the Avenue, Ladybug Communities, Ionia I-Go, Buckeye Southeast Transit |
| Case study, Marketing layout | DATA millage, MSU program ads, Cooley recruiting results, CATA "Dear Rider", Indian Trails "Come On, Let's Go!" |
| Short portfolio page, case study later | VMC video, Cooley video, CATA community report, CATA Rosa Parks tribute, The Rapid customer support |

- D2A2: its draft tells a long story (brand, launch, social, events, ongoing growth), so the Marketing layout may fit better than Brand. Ask the team.
- Nine of the 14 proposed case studies had only a portfolio row; they now have Draft Case Studies rows too.

Questions for Josh:
- Independent Bank, CATA RYDZ and Cooley website are featured service page picks but not in his column. Launch them?
- Momentum Health (featured on Technology) and Wish You Were Here (has a mockup) aren't in the sitemap. Add them?

## Still open

- Launch case studies: Josh marked them in a new sitemap column (file not received yet). Whether the rest launch as short portfolio pages is with the team.

- Whether the niche pages get FAQs. The Dec 22 reason for a Transit FAQ (absorbing the 10 subpages) no longer applies, because the subpages stay. See docs/sitemap-review.md.
