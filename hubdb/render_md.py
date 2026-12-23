"""Render docs/hubdb-tables.md from hubdb/spec.py (the single source for HubDB columns).
Usage: python3 hubdb/render_md.py > docs/hubdb-tables.md"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spec
ORDER = spec.ORDER
print('# HubDB tables\n')
print('Generated from `hubdb/spec.py`. Edit the spec, then rerun `python3 hubdb/render_md.py > docs/hubdb-tables.md`.')
print('Schema JSON for the HubDB API is in `hubdb/schemas/`, numbered in creation order; rebuild it with `python3 hubdb/build_schemas.py`.')
print('Case studies are regular drag-and-drop pages (decided Dec 23, 2026). The Case Studies table is their index: modules on a case study page find their row by matching `page_url` to the page path.')
print('Two foreign keys point forward or to their own table: Team `featured_case_study` and Case Studies `next_case`. Create those tables without the column, then add it once Case Studies exists.')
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
