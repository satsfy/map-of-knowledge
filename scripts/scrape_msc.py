"""Build frontend/data/msc.json from the official MSC_2020.csv (msc2020.org, CC BY-NC-SA 4.0).
Sections (11-XX) -> branches, middle level (11Axx) -> groups, leaves (11A05) -> fields.
Section-level codes like 11-01 land in a 'Section-wide' group. Links go to zbMATH."""
import csv, json, re, sys, os

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1]
rows = []
with open(SRC, encoding='latin-1') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        code = r['code'].strip('"')
        text = re.sub(r'\\\{.*?\\\}', '', r['text'].strip('"')).strip()
        rows.append((code, text))

secs, mids, leaves = {}, {}, []
for code, text in rows:
    if re.fullmatch(r'\d\d-XX', code): secs[code[:2]] = text
    elif re.fullmatch(r'\d\d[A-Z]xx', code): mids[code[:3]] = text
    else: leaves.append((code, text))

branches, urls, seen = [], {}, set()
def uniq(label):
    if label not in seen: return label
    i = 2
    alt = f'{label} [{i}]'
    while alt in seen: i += 1; alt = f'{label} [{i}]'
    return alt

zb = lambda c: 'https://zbmath.org/classification/?q=cc%3A' + c
for sec in sorted(secs):
    b = {'code': sec, 'name': f'{sec}: {secs[sec][:80]}',
         'description': secs[sec],
         'mode': 'Mathematics Subject Classification 2020.', 'divisions': [{'name': None, 'groups': []}]}
    groups = {}
    for code, text in leaves:
        if not code.startswith(sec): continue
        mid = code[:3] if re.match(r'\d\d[A-Z]', code) else None
        gname = f'{mid}: {mids.get(mid, "")[:60]}' if mid and mid in mids else 'Section-wide'
        label = uniq(f'{text[:90]} ({code})')
        seen.add(label)
        groups.setdefault(gname, []).append(label)
        urls[label] = zb(code)
    for gname in sorted(groups, key=lambda x: (x == 'Section-wide', x)):
        b['divisions'][0]['groups'].append({'name': gname, 'fields': groups[gname]})
    branches.append(b)

data = {'version': 2, 'source': {'label': 'MSC 2020', 'home': 'https://msc2020.org'},
        'branches': branches, 'fields': {}, 'urls': urls}
json.dump(data, open(f'{APP}/frontend/data/msc.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(g['fields']) for b in branches for dv in b['divisions'] for g in dv['groups'])
ng = sum(len(dv['groups']) for b in branches for dv in b['divisions'])
print(f'msc.json: {len(branches)} sections, {ng} groups, {n} codes')
