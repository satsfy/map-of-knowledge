"""Build frontend/data/jel.json from the AEA's official classificationTree.xml.
Level 1 (A..Z) -> branch, level 2 (A1) -> group, level 3 (A10) -> fields.
Field links go to the AEA JEL guide anchors."""
import json, re, sys, urllib.request, os
import xml.etree.ElementTree as ET

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else None
if SRC:
    xml = open(SRC).read()
else:
    req = urllib.request.Request('https://www.aeaweb.org/econlit/classificationTree.xml',
                                 headers={'User-Agent': 'map-of-knowledge-taxonomy/1.0'})
    xml = urllib.request.urlopen(req, timeout=30).read().decode()

root = ET.fromstring(xml)
clean = lambda s: re.sub(r'\s*&bull;\s*|\s*•\s*', '; ', s or '').strip()

branches, urls, seen = [], {}, set()
def uniq(name, parent):
    if name not in seen: return name
    alt = f'{name} ({parent})'; i = 2
    while alt in seen: alt = f'{name} ({parent} {i})'; i += 1
    return alt

for l1 in root.findall('classification'):
    c1, d1 = l1.findtext('code'), clean(l1.findtext('description'))
    b = {'code': c1, 'name': d1, 'description': f'JEL classification section {c1}.',
         'mode': 'Journal of Economic Literature classification.', 'divisions': [{'name': None, 'groups': []}]}
    for l2 in l1.findall('classification'):
        c2, d2 = l2.findtext('code'), clean(l2.findtext('description'))
        g = {'name': f'{c2} {d2}', 'fields': []}
        for l3 in l2.findall('classification'):
            c3, d3 = l3.findtext('code'), clean(l3.findtext('description'))
            label = uniq(f'{d3} ({c3})', c2)
            seen.add(label)
            g['fields'].append(label)
            urls[label] = f'https://www.aeaweb.org/econlit/jelCodes.php?view=jel#{c1}'
        if not g['fields']:
            label = uniq(f'{d2} ({c2})', c1)
            seen.add(label); g['fields'].append(label)
            urls[label] = f'https://www.aeaweb.org/econlit/jelCodes.php?view=jel#{c1}'
        b['divisions'][0]['groups'].append(g)
    branches.append(b)

data = {'version': 2, 'source': {'label': 'JEL', 'home': 'https://www.aeaweb.org/econlit/jelCodes.php?view=jel'},
        'branches': branches, 'fields': {}, 'urls': urls}
json.dump(data, open(f'{APP}/frontend/data/jel.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(g['fields']) for b in branches for dv in b['divisions'] for g in dv['groups'])
print(f'jel.json: {len(branches)} sections, {n} codes')
