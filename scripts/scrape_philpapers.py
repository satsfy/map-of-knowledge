"""Build frontend/data/philpapers.json from https://philpapers.org/browse/all.
The page carries the whole category tree inline as nested divs with catName<depth>
anchor classes. Depth 0 -> branch, 1 -> division, 2 -> group, >=3 -> fields
(deeper levels flattened into their depth-2 group). Cross-links (marked *) skipped."""
import json, re, sys, urllib.request, os

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'map-of-knowledge-taxonomy/1.0 (personal project)'}
CACHE = sys.argv[1] if len(sys.argv) > 1 else None

if CACHE:
    html = open(CACHE).read()
else:
    req = urllib.request.Request('https://philpapers.org/browse/all', headers=UA)
    html = urllib.request.urlopen(req, timeout=60).read().decode()

# only the toc-all tree (the page also has a jump-list above it)
html = html[html.find("class='toc-all'"):]

nodes = []  # (depth, name, slug, is_crosslink)
for m in re.finditer(r"class='tocCatName catName(\d+)[^']*' href='/browse/([^']+)'>([^<]+)</a>", html):
    nodes.append((int(m.group(1)), m.group(3).strip(), m.group(2)))

branches, urls = [], {}
cur_b = cur_d = cur_g = None
seen = set()

def uniq(name, parent):
    if name not in seen:
        return name
    alt = f'{name} ({parent})'
    i = 2
    while alt in seen:
        alt = f'{name} ({parent} {i})'; i += 1
    return alt

for depth, name, slug in nodes:
    url = f'https://philpapers.org/browse/{slug}'
    if depth == 0:
        cur_b = {'code': f'{len(branches)+1:02d}', 'name': name,
                 'description': f'PhilPapers top-level area: {name}.',
                 'mode': 'PhilPapers category tree.', 'divisions': []}
        branches.append(cur_b); cur_d = cur_g = None
    elif depth == 1 and cur_b is not None:
        cur_d = {'name': name, 'groups': []}
        cur_b['divisions'].append(cur_d); cur_g = None
    elif depth == 2 and cur_d is not None:
        cur_g = {'name': name, 'fields': [], 'slug': slug}
        cur_d['groups'].append(cur_g)
    elif depth >= 3 and cur_g is not None:
        label = uniq(name, cur_g['name'])
        seen.add(label)
        cur_g['fields'].append(label)
        urls[label] = url

# categories with no depth>=3 children still deserve presence: give empty groups a
# self-field so the group is clickable content
for b in branches:
    for dv in b['divisions']:
        for g in dv['groups']:
            if not g['fields']:
                label = uniq(g['name'], dv['name'])
                seen.add(label)
                g['fields'].append(label)
                urls[label] = f"https://philpapers.org/browse/{g['slug']}"
            g.pop('slug', None)

data = {'version': 2, 'source': {'label': 'PhilPapers', 'home': 'https://philpapers.org'},
        'branches': branches, 'fields': {}, 'urls': urls}
json.dump(data, open(f'{APP}/frontend/data/philpapers.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(g['fields']) for b in branches for dv in b['divisions'] for g in dv['groups'])
ng = sum(len(dv['groups']) for b in branches for dv in b['divisions'])
print(f'philpapers.json: {len(branches)} branches, {ng} groups, {n} fields')
