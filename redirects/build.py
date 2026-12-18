"""Build redirects.csv from the December 2026 sitemap workbook.
Usage: python3 redirects/build.py <sitemap.xlsx> redirects/redirects.csv"""
import openpyxl,csv,sys
D='https://www.invervemarketing.com'
wb=openpyxl.load_workbook(sys.argv[1],data_only=True)
rows=[];cur=None
for r in wb['RECOMMENDED'].iter_rows(min_row=2,values_only=True):
    t,st,pri,new,old=(list(r)+[None]*5)[:5]
    if t: cur=dict(type=t,status=st,pri=pri,new=new,old=[]); rows.append(cur)
    if old and cur is not None: cur['old'].extend(o.replace(D,'') for o in str(old).split())
current=[u.replace(D,'') for (u,) in wb['CURRENT'].iter_rows(min_row=2,values_only=True) if u]
DEFER={'/creative/brand':'/creative','/technology/hubspot':'/technology','/technology/website':'/technology','/creative/video':'/creative'}
out=[];seen=set()
def add(src,dst,kind,status,note):
    if src==dst or src in seen: return
    seen.add(src); out.append([src,dst,kind,status,note])
for r in rows:
    new=r['new']
    if r['type']=='No Longer Needed':
        for o in r['old']:
            dst='/portfolio/' if o.startswith('/portfolio/') else '/'
            add(o,dst,'301','Confirm target','Sitemap marks Remove; nearest live page proposed')
        continue
    if not new: continue
    if new.startswith('/transit/'):
        for o in r['old']: add(o,'/transit','301','Recommended','Consolidate the 10 transit subpages into one /transit hub; needs /transit live at launch, else keep the old page live until it is')
        continue
    if new=='/transit':
        continue
    if new in DEFER:
        for o in r['old']: add(o,DEFER[new],'301','Interim','Service subpage deferred; point to parent until '+new+' is built, then change target')
        continue
    if new=='/portfolio/d2a2-brand':
        for o in r['old']: add(o,'/case-studies/d2a2-transit-branding','301','Proposed slug','Row has a case study, so no portfolio page; slug pattern client-niche-work')
        continue
    if new.startswith('/careers'):
        for o in r['old']: add(o,'/careers','301','Ready','Decided Dec 18, 2026: listing at /careers, roles at /careers/{slug}')
        continue
    if new=='/insights':
        add('/blog','/insights','301','Ready','Blog renamed Insights')
        add('/blog/:slug','/insights/:slug','301 (flexible pattern)','Ready','All posts; culled posts get their own rows later')
        add('/blog/page/:n','/insights/page/:n','301 (flexible pattern)','Ready','Listing pagination')
        add('/blog/tag/:tag','/insights/tag/:tag','301 (flexible pattern)','Confirm','Only if tag slugs stay the same')
        add('/blog/author/:author','/insights/author/:author','301 (flexible pattern)','Confirm','Only if author slugs stay the same')
        continue
    for o in r['old']: add(o,new,'301','Ready','From December sitemap')
add('/transit/media-advertising-campaigns-case-studies','/transit','301','Recommended','Folds into the /transit hub with the other transit subpages')
# current URLs not covered
for u in current:
    if u.startswith('/blog') or u.startswith('/hubfs/') or u in seen or u=='/': continue
    if any(u==r['new'] for r in rows): continue
    add(u,'TODO: target','301','Decision','On the live site, not in the December sitemap')
w=csv.writer(open(sys.argv[2],'w',newline=''))
w.writerow(['source','target','type','status','note']); w.writerows(out)
from collections import Counter
print(len(out),Counter(x[3] for x in out))
for x in out:
    if x[3]!='Ready': print(x)
