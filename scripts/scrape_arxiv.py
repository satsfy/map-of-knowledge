"""Build frontend/data/arxiv.json from https://arxiv.org/category_taxonomy.
Schema matches knowledge.json v2, plus urls{} (field -> arxiv listing) and source{}."""
import json, re, sys, urllib.request, os

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'map-of-knowledge-taxonomy/1.0 (personal project)'}
CACHE = sys.argv[1] if len(sys.argv) > 1 else None

if CACHE:
    html = open(CACHE).read()
else:
    req = urllib.request.Request('https://arxiv.org/category_taxonomy', headers=UA)
    html = urllib.request.urlopen(req, timeout=30).read().decode()

# groups: <h2 class="accordion-head" id="accordion-head-grp_cs">...<button>NAME</button>
groups = [(m.start(), re.sub(r'<[^>]+>', '', m.group(2)).strip(), m.group(1))
          for m in re.finditer(r'<h2 class="accordion-head" id="accordion-head-grp_([\w-]+)"[^>]*>(.*?)</h2>', html, re.S)]
# archives: <h3>Astrophysics<br><span>(astro-ph)</span></h3>
archives = [(m.start(), m.group(1).strip(), m.group(2))
            for m in re.finditer(r'<h3>([^<]*)<br><span>\(([^)]*)\)</span></h3>', html)]
# categories: <h4>astro-ph.CO <span>(Name)</span></h4> ... <p>description</p>
cats = [(m.start(), m.group(1), m.group(2), re.sub(r'<[^>]+>', ' ', m.group(3)).strip())
        for m in re.finditer(r'<h4>([\w.\-]+) <span>\(([^)]*)\)</span></h4>\s*</div>\s*<div class="column">(?:<p>(.*?)</p>)?', html, re.S)]

branches, fields_meta, urls = [], {}, {}
for gi, (gpos, gname, gcode) in enumerate(groups):
    gend = groups[gi + 1][0] if gi + 1 < len(groups) else len(html)
    garch = [a for a in archives if gpos < a[0] < gend]
    if not garch:
        garch = [(gpos, gname, gcode)]
    divisions = []
    multi = len(garch) > 1
    for ai, (apos, aname, acode) in enumerate(garch):
        aend = garch[ai + 1][0] if ai + 1 < len(garch) else gend
        fs = []
        for cpos, code, cname, desc in cats:
            if not (apos < cpos < aend):
                continue
            label = f'{cname} ({code})'
            fs.append(label)
            urls[label] = f'https://arxiv.org/list/{code}/recent'
            if desc:
                fields_meta[label] = {'note': re.sub(r'\s+', ' ', desc)[:600]}
        divisions.append({'name': aname if multi else None,
                          'groups': [{'name': f'{aname} ({acode})', 'fields': fs}]})
    branches.append({'code': f'{gi+1:02d}', 'name': gname,
                     'description': f'arXiv group: {gname}.',
                     'mode': 'arXiv e-print archive classification.',
                     'divisions': divisions})

data = {'version': 2, 'source': {'label': 'arXiv', 'home': 'https://arxiv.org'},
        'branches': branches, 'fields': fields_meta, 'urls': urls}
json.dump(data, open(f'{APP}/frontend/data/arxiv.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(g['fields']) for b in branches for dv in b['divisions'] for g in dv['groups'])
print(f'arxiv.json: {len(branches)} groups, {n} categories, {len(fields_meta)} descriptions')
