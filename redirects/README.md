# Redirect map

`redirects.csv` lists the 301s for launch, built from the December 2026 sitemap (sheets RECOMMENDED and CURRENT).

Columns: `source`, `target`, `type`, `status`, `note`.

| Status | Meaning | Rows |
|---|---|---|
| Ready | Sitemap pairs, the /careers move and the four service subpages. Transit subpages keep their URLs (decided Dec 22, 2026), so they have no rows | 52 |
| Proposed slug | Old D2A2 portfolio URL to `/case-studies/d2a2-transit-branding` | 1 |
| Confirm / Confirm target | Blog tag and author patterns, the 4 removed pages (/focus-on-business proposed to /business) and /transit/media-advertising-campaigns-case-studies | 7 |

Rows with `:slug`, `:n`, `:tag` or `:author` are HubSpot flexible pattern redirects.
Not included: the 313 old blog URLs on the "Blogs - Later" sheet (handled by the `/blog/:slug` pattern now, with individual rows added during the blog cull) and `/hubfs/` file URLs (files stay in the file manager, so they keep working).

Import only Ready rows and rows whose status has been decided. `build.py` regenerates the CSV from the sitemap workbook. HubSpot's URL redirect import takes a CSV with original URL and redirect-to URL columns; drop the other columns before import.
