# Redirect map

`redirects.csv` lists the 301s for launch, built from the December 2026 sitemap (sheets RECOMMENDED and CURRENT).

Columns: `source`, `target`, `type`, `status`, `note`.

| Status | Meaning | Rows |
|---|---|---|
| Ready | Straight from the sitemap pairs, plus the decided /careers move | 48 |
| Recommended | The 10 transit subpages and the old transit case studies page fold into one /transit hub. Import only if /transit launches; otherwise the old pages stay live until it does | 11 |
| Interim | Old service subpage URL sent to its parent service page until the deferred subpage is built | 4 |
| Proposed slug | Old D2A2 portfolio URL to `/case-studies/d2a2-transit-branding` (slug pattern: client, then niche or audience, then the work) | 1 |
| Confirm / Confirm target | Blog tag and author patterns, and the 4 removed pages | 6 |

Rows with `:slug`, `:n`, `:tag` or `:author` are HubSpot flexible pattern redirects.
Not included: the 313 old blog URLs on the "Blogs - Later" sheet (handled by the `/blog/:slug` pattern now, with individual rows added during the blog cull) and `/hubfs/` file URLs (files stay in the file manager, so they keep working).

Import only Ready rows and rows whose status has been decided. `build.py` regenerates the CSV from the sitemap workbook. HubSpot's URL redirect import takes a CSV with original URL and redirect-to URL columns; drop the other columns before import.
