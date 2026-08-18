"""Build frontend/data/acm.json from scripts/acm_raw.json (the CCS flat-view tree,
extracted in a real browser because dl.acm.org sits behind Cloudflare).
The raw file holds 26 root lists: 13 shallow tree-view stubs then the 13 full trees,
in the CCS's canonical top-level order. Branch = top category, division = level-1
concept, group = level-2, deeper levels flattened into fields. Links: dl.acm.org
/topic/ccs2012/<uri>, verified resolvable."""
import json, os

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPS = ["General and reference","Hardware","Computer systems organization","Networks",
        "Software and its engineering","Theory of computation","Mathematics of computing",
        "Information systems","Security and privacy","Human-centered computing",
        "Computing methodologies","Applied computing","Social and professional topics"]

raw = json.load(open(f'{APP}/scripts/acm_raw.json'))
trees = raw['tree'][len(raw['tree']) - 13:]   # the deep half

branches, urls, seen = [], {}, set()
def uniq(name, parent):
    if name not in seen: return name
    alt = f'{name} ({parent})'; i = 2
    while alt in seen: alt = f'{name} ({parent} {i})'; i += 1
    return alt

def leaves(node):
    out = [node]
    for c in node['c']: out.extend(leaves(c))
    return out

link = lambda n: f"https://dl.acm.org/topic/ccs2012/{n['uri']}" if n.get('uri') else 'https://dl.acm.org/ccs'

for ti, tree in enumerate(trees):
    b = {'code': f'{ti+1:02d}', 'name': TOPS[ti],
         'description': f'ACM CCS 2012 top-level category: {TOPS[ti]}.',
         'mode': 'ACM Computing Classification System (2012).', 'divisions': []}
    for lvl1 in tree:
        dv = {'name': lvl1['n'], 'groups': []}
        if not lvl1['c']:
            label = uniq(lvl1['n'], TOPS[ti]); seen.add(label)
            dv['groups'].append({'name': lvl1['n'], 'fields': [label]})
            urls[label] = link(lvl1)
        for lvl2 in lvl1['c']:
            fs = []
            nodes = leaves(lvl2)[1:] or [lvl2]   # flatten level 3+; childless level-2 stands for itself
            for nd in nodes:
                label = uniq(nd['n'], lvl2['n']); seen.add(label)
                fs.append(label); urls[label] = link(nd)
            dv['groups'].append({'name': lvl2['n'], 'fields': fs})
        b['divisions'].append(dv)
    branches.append(b)

data = {'version': 2, 'source': {'label': 'ACM CCS', 'home': 'https://dl.acm.org/ccs'},
        'branches': branches, 'fields': {}, 'urls': urls}
json.dump(data, open(f'{APP}/frontend/data/acm.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(g['fields']) for b in branches for dv in b['divisions'] for g in dv['groups'])
print(f"acm.json: {len(branches)} categories, {sum(len(b['divisions']) for b in branches)} divisions, {n} concepts")
