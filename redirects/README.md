# Redirect map

`redirects.csv` lists the 301s for launch, built from the December 2026 sitemap (sheets RECOMMENDED and CURRENT).

Columns: `source`, `target`, `type`, `status`, `note`.

| Status | Meaning | Rows |
|---|---|---|
| Ready | Straight from the sitemap's new URL and current URL pairs | 47 |
| Interim | Old service subpage URL sent to its parent service page until the deferred subpage is built | 4 |
| Confirm / Confirm target | Proposed target needs a yes (careers URL, blog tag and author patterns, the 4 removed pages) | 7 |
| Needs slug | Old D2A2 portfolio URL goes to its case study once the slug is approved | 1 |
| Decision | Transit industry subpages (deferred at launch: keep the old pages live or redirect) and one live URL not in the sitemap | 11 |

Rows with `:slug`, `:n`, `:tag` or `:author` are HubSpot flexible pattern redirects.
Not included: the 313 old blog URLs on the "Blogs - Later" sheet (handled by the `/blog/:slug` pattern now, with individual rows added during the blog cull) and `/hubfs/` file URLs (files stay in the file manager, so they keep working).

Import only Ready rows and rows whose status has been decided. HubSpot's URL redirect import takes a CSV with original URL and redirect-to URL columns; drop the other columns before import.
