"""Build frontend/data/ssrn.json from scripts/ssrn_raw.json (the SSRN browse tree,
walked via a real browser because SSRN sits behind Cloudflare).
Keeps Subject Areas containers only - those are SSRN's subject classification;
conference series, research-center and partner journals are paper feeds, not taxonomy."""
import json, os

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw = json.load(open(f'{APP}/scripts/ssrn_raw.json'))['tree']

branches, urls, notes = [], {}, {}
seen = set()

def uniq(name, parent):
    if name not in seen: return name
    alt = f'{name} ({parent})'; i = 2
    while alt in seen: alt = f'{name} ({parent} {i})'; i += 1
    return alt

for di, disc in enumerate(raw):
    b = {'code': f'{di+1:02d}', 'name': disc['label'],
         'description': f"SSRN discipline: {disc['label']}.",
         'mode': 'SSRN research network classification.', 'divisions': []}
    for net in disc['networks']:
        subj = [c for c in net['containers'] if 'Subject Areas' in c['label']]
        fields = []
        grp_label = 'Subject areas'
        for c in subj:
            for l in c['leaves']:
                label = uniq(l['label'], net['label'])
                seen.add(label); fields.append(label)
                if l.get('main'): urls[label] = l['main']
                if l.get('papers'): notes[label] = {'note': f"SSRN subject area, {l['papers']}."}
        if not fields:
            # network with no subject-area taxonomy: represent the network itself
            label = uniq(net['label'], disc['label'])
            seen.add(label); fields = [label]
            main = next((c['main'] for c in net['containers'] if c.get('main')), None)
            if main: urls[label] = main
            if net.get('papers'): notes[label] = {'note': f"SSRN research network, {net['papers']}."}
        b['divisions'].append({'name': net['label'], 'groups': [{'name': grp_label, 'fields': fields}]})
    branches.append(b)

data = {'version': 2, 'source': {'label': 'SSRN', 'home': 'https://papers.ssrn.com/sol3/DisplayJournalBrowse.cfm'},
        'branches': branches, 'fields': notes, 'urls': urls}
json.dump(data, open(f'{APP}/frontend/data/ssrn.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(g['fields']) for b in branches for dv in b['divisions'] for g in dv['groups'])
print(f"ssrn.json: {len(branches)} disciplines, {sum(len(b['divisions']) for b in branches)} networks, {n} fields, {len(urls)} links")
