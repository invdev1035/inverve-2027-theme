# Launch checklist

Work through it in order. Every HubSpot change happens in the Demo portal (2660103) first, and the site builder confirms before Claude creates, publishes or changes pages, templates or navigation.

## 1. Before the build

- [x] Main portal has Content Hub Professional, so HubDB on pages works (user confirmed Dec 29, 2026)
- [ ] Blog move to /insights (decided Dec 29, 2026): at launch, not before, rename the existing blog by changing its Blog slug to `insights`. Order: unpublish merged posts, change the slug, export HubSpot's redirect list, then add only the missing redirects (steps on the first tab of the case study sitemap and redirect log). A second Insights blog is only the backup
- [ ] Decisions in the gaps doc answered (nav label, footer scope, hover-only behavior, contrast fixes, tag dictionary and owner)
- [ ] Theme settings map approved (`docs/theme-settings.md`)
- [ ] Module field specs approved, module by module (`docs/module-specs.md`)
- [ ] Demo portal checks: HubDB dynamic pages per template, foreign ID limits, theme.json breakpoint value, blog tag order
- [ ] Full alignment on every module, field and template before anything is uploaded (the live theme must not change)
- [ ] HubSpot CLI access for the theme upload (runs on the user's device or by the site builder; this environment can't reach the HubSpot API)

## 2. Build (Demo portal)

- [ ] Theme settings and base layout
- [ ] Global modules: site-header, site-footer, cta-banner, breadcrumbs partial
- [ ] HubDB tables created in order from `hubdb/schemas/`, foreign table ids filled, CSVs imported
- [ ] Templates from `docs/templates.md`
- [ ] Modules from `docs/module-specs.md`
- [ ] System templates set in Settings > Website > Pages > System pages
- [ ] Per-screen handoff checklist from `CLAUDE.md` section 8, on each template

## 3. Content

- [ ] Launch case study pages built from the three starter layouts, with their Case Studies rows Live (Josh's 19 Priority picks, confirmed Dec 23: 14 proposed as case studies, 5 as short portfolio pages; see docs/content-alignment.md). DATA and D2A2 first, as the most complete. Cooley reviews its case before publishing (results as percentages only)
- [ ] Work that isn't a case study yet: launches as short portfolio pages or waits (TODO: team answer)
- [ ] Mr. Leslie's: no costs, hours or rates
- [ ] WYWH 10% foot traffic marked anecdotal or left out
- [ ] No rider names anywhere
- [ ] 20 launch portfolio rows Live, the rest loaded as Draft
- [ ] Team rows, photos, bios, who worked on what, certifications
- [ ] Blog authors set up and assigned (separate thread)
- [ ] Privacy policy, terms of use, cookie policy and accessibility statement copy (attorney reviewed)
- [ ] Copy for Brand, Video, HubSpot, Website, Transit, Higher ed and Business pages
- [ ] Keyword eyebrow lines for every H1 and H2 (docs/heading-structure.md)
- [ ] Alt text on every meaningful image
- [ ] AP style, no Oxford comma, no exclamation points; headline periods come from the module

## 4. QA

- [ ] Every launch page at 390, 820, 1180 and 1440: no horizontal overflow, no clipped text
- [ ] Keyboard pass: skip link, menu drawer, pop-outs, tabs, carousels, accordions, filters
- [ ] Screen reader pass (VoiceOver and NVDA) on Home, a case study, the Work hub and a form
- [ ] One h1 per page, no skipped heading levels
- [ ] Reduced motion stops marquees, carousels and hero motion
- [ ] Contrast checked with the final colors
- [ ] Forms: labels, errors, required markers, submissions reach the right HubSpot list
- [ ] Lighthouse on mobile for Home, a case study, Work hub, an Insights post
- [ ] Rich Results Test per schema type (`docs/structured-data.md`)
- [ ] 404, 500, search and subscription pages render with the theme

## 5. Go live

- [ ] Site builder sign-off on the Demo build
- [ ] Theme uploaded to the main portal
- [ ] Pages created or switched to the new templates (site builder approves each step)
- [ ] Redirects imported from `redirects/redirects.csv` (only rows marked Ready, plus the decided ones)
- [ ] Blog URL changed from /blog to /insights in blog settings
- [ ] Navigation menu updated
- [ ] XML sitemap regenerated and submitted in Google Search Console
- [ ] HubSpot tracking code and any analytics checked on the live domain

## 6. First two weeks

- [ ] Search Console coverage and 404 reports checked daily for the first week
- [ ] Add redirects for any 404s that had traffic
- [ ] Pop-out page views showing in HubSpot analytics
- [ ] Blog cull starts (audit file in project files)
