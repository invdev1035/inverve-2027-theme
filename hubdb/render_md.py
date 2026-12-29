"""Render docs/hubdb-tables.md from hubdb/spec.py (the single source for HubDB columns).
Usage: python3 hubdb/render_md.py > docs/hubdb-tables.md"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spec
ORDER = spec.ORDER
print('# HubDB tables\n')
print('Generated from `hubdb/spec.py`. Edit the spec, then rerun `python3 hubdb/render_md.py > docs/hubdb-tables.md`.')
print('Schema JSON for the HubDB API is in `hubdb/schemas/`, numbered in creation order; rebuild it with `python3 hubdb/build_schemas.py`.')
print('Case study pages are built by the team in HubSpot from the three templates, with their content typed on the page (user, Dec 29, 2026). The Case Studies table does not build or fill pages: it holds only the hero-area content (featured image, eyebrow, heading, blurb, big stat and its label), type of work, SEO tags, a feature switch and a per-module hide list, for cards in dynamic modules. `page_url` is the one technical extra, for card links. Launch priority and old addresses live in the sitemap and redirect log.')
print('One foreign key points forward: Team `featured_case_study`. Create the Team table without it, then add it once Case Studies exists.')
print("Retired Dec 29, 2026: the Case Media and Case Stats tables and every Case Studies column outside the user's list (stats, images, awards, testimonial and next case are typed on each page).")
print('Every `foreignTableId` is `TODO: id of <table>` until the target table exists in the portal.\n')
print('| # | Table | Publishes pages | Columns |\n|---|---|---|---|')
for i,t in enumerate(ORDER,1):
    d=spec.T[t]; print(f"| {i:02d} | {d['label']} (`{t}`) | {d['pages'] or 'No'} | {len(d['cols'])} |")
for i,t in enumerate(ORDER,1):
    d=spec.T[t]
    print(f"\n## {i:02d}. {d['label']} (`{t}`)\n")
    print(f"Dynamic pages: {d['pages'] or 'off'}\n")
    print('| Column | Label | Type | Options or rules | Required | Feeds |\n|---|---|---|---|---|---|')
    for n,l,ty,o,r,f in d['cols']:
        o=', '.join(o) if isinstance(o,list) else o
        print(f"| `{n}` | {l} | {ty} | {o} | {r} | {f} |")
