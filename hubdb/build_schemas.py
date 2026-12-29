"""Write hubdb/schemas/NN-<table>.json (HubDB API table definitions) from hubdb/spec.py.
Usage: python3 hubdb/build_schemas.py"""
import json, os, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import spec

def opts(o):
    return [{'name': v, 'label': v, 'type': 'option', 'order': i} for i, v in enumerate(o)] if isinstance(o, list) else []

out = os.path.join(HERE, 'schemas')
for f in glob.glob(os.path.join(out, '*.json')):
    os.remove(f)
for n, t in enumerate(spec.ORDER, 1):
    d = spec.T[t]
    cols, cid = [], 0
    for name, label, ty, o, req, feeds in d['cols']:
        if ty == 'built-in':
            continue
        cid += 1
        c = {'id': cid, 'name': name, 'label': label, 'type': ty, 'options': opts(o)}
        if ty == 'FOREIGN_ID':
            c['foreignTableId'] = 'TODO: id of ' + o.split('→')[1].split('(')[0].strip()
            c['foreignColumnId'] = 1
        cols.append(c)
    ids = {c['name']: c['id'] for c in cols}
    meta = {}
    if d['pages']:
        if 'meta_description' in ids: meta['DESCRIPTION'] = ids['meta_description']
        img = next((k for k in ('featured_image', 'photo') if k in ids), None)
        if img: meta['FEATURED_IMAGE_URL'] = ids[img]
    table = {'name': t, 'label': d['label'], 'useForPages': bool(d['pages']),
             'allowPublicApiAccess': False, 'allowChildTables': False, 'enableChildTablePages': False,
             'dynamicMetaTags': meta, 'columns': cols}
    with open(os.path.join(out, f'{n:02d}-{t}.json'), 'w') as fh:
        json.dump(table, fh, indent=2, ensure_ascii=False)
        fh.write('\n')
    print(f'{n:02d}-{t}.json', len(cols), 'columns')
