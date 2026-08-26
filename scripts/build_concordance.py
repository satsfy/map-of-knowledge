"""Join the seven classification systems on concept names and emit
frontend/data/concordance.json for the Concordance page.

Every node at every level of every dataset (branch, division, group, field,
nested subfield) becomes a candidate concept with its full ancestor path.
Names are folded to a join key (case, punctuation, diacritics, code prefixes
and trailing parenthetical codes, '&'/'and', naive plural). Concepts claimed
by two or more distinct systems survive. Structural labels (General, Other,
Misc...) are dropped. The house map contributes notes, status and the
Wikipedia sidecar where it has them."""
import json, re, sys, unicodedata, collections, os

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = f'{APP}/frontend/data'

SYSTEMS = ['knowledge', 'arxiv', 'philpapers', 'ssrn', 'msc', 'acm', 'jel']
LABELS = {'knowledge': 'Map of Knowledge', 'arxiv': 'arXiv', 'philpapers': 'PhilPapers',
          'ssrn': 'SSRN', 'msc': 'MSC 2020', 'acm': 'ACM CCS', 'jel': 'JEL'}

STOP = {'general', 'other', 'others', 'misc', 'miscellaneous', 'miscellany', 'general work',
        'general topic', 'subject area', 'section wide', 'introduction', 'overview',
        'foundation', 'method', 'methodology', 'theory', 'application', 'topic',
        'special topic', 'none of the above but in this section'}

def fold(name):
    s = unicodedata.normalize('NFKD', name)
    s = ''.join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r'\s*\([^)]*\)\s*$', '', s)              # trailing parenthetical (codes, disambiguators)
    s = re.sub(r'^\d{2}[a-z]?\s*[:.]?\s+', '', s)       # MSC-style leading codes  "00A: ..."
    s = re.sub(r'^[a-z]\d{1,2}\s+', '', s)              # JEL-style leading codes  "A1 ..."
    s = s.replace('&', ' and ')
    s = re.sub(r'[^a-z0-9]+', ' ', s).strip()
    s = re.sub(r'\bresearch network$', '', s).strip()   # SSRN network names
    words = s.split()
    out = []
    for w in words:
        if len(w) > 3 and w.endswith('ies'): w = w[:-3] + 'y'
        elif len(w) > 3 and w.endswith('s') and not w.endswith('ss'): w = w[:-1]
        out.append(w)
    return ' '.join(out)

def walk(sysid, d):
    """Yield (display_name, path_names, url) for every node."""
    urls = d.get('urls', {})
    def u(name): return urls.get(name)
    for b in d['branches']:
        bname = (f"{b['code']} {b['name']}" if sysid == 'knowledge' else b['name'])
        yield b['name'], [bname], u(b['name'])
        for dv in b['divisions']:
            base = [bname] + ([dv['name']] if dv['name'] else [])
            if dv['name']:
                yield dv['name'], base, u(dv['name'])
            for g in dv['groups']:
                gpath = base + [g['name']]
                yield g['name'], gpath, u(g['name'])
                def rec(entries, path):
                    for f in entries:
                        if isinstance(f, dict):
                            yield_list.append((f['n'], path + [f['n']], u(f['n'])))
                            rec(f.get('sub', []), path + [f['n']])
                        else:
                            yield_list.append((f, path + [f], u(f)))
                yield_list = []
                rec(g['fields'], gpath)
                yield from yield_list

def main():
    concepts = collections.defaultdict(lambda: collections.defaultdict(list))
    display = collections.defaultdict(collections.Counter)
    for sysid in SYSTEMS:
        d = json.load(open(f'{DATA}/{sysid}.json'))
        seen_paths = set()
        for name, path, url in walk(sysid, d):
            k = fold(name)
            if not k or len(k) < 4 or k in STOP or k.isdigit(): continue
            if len(path) > 1 and fold(path[-2]) == k: continue  # child repeating its parent adds nothing
            pk = (k, ' > '.join(path))
            if pk in seen_paths: continue
            seen_paths.add(pk)
            concepts[k][sysid].append({'n': name, 'path': path, 'url': url})
            display[k][name] += 1

    # house extras
    kd = json.load(open(f'{DATA}/knowledge.json'))
    notes = kd.get('fields', {})
    wiki = json.load(open(f'{DATA}/wiki.json'))

    out_concepts = []
    matrix = {a: {b: 0 for b in SYSTEMS} for a in SYSTEMS}
    for k, by_sys in concepts.items():
        if len(by_sys) < 2: continue
        # canonical display name: the house's spelling if present, else most common
        allnames = [e['n'] for v in by_sys.values() for e in v]
        name = min(allnames, key=lambda n: (len(n), n))
        c = {'k': k, 'n': name, 'sys': {s: v for s, v in by_sys.items()}}
        hnames = [e['n'] for e in by_sys.get('knowledge', [])]
        for hn in hnames:
            if hn in notes:
                ann = notes[hn]
                if ann.get('note'): c['note'] = ann['note']
                if ann.get('status'): c['status'] = ann['status']
                break
        for hn in hnames:
            if hn in wiki:
                c['wiki'] = wiki[hn]; break
        out_concepts.append(c)
        ss = list(by_sys)
        for i, a in enumerate(ss):
            for b in ss[i+1:]:
                matrix[a][b] += 1; matrix[b][a] += 1

    out_concepts.sort(key=lambda c: (-len(c['sys']), c['n'].lower()))
    stats = {'concepts': len(out_concepts),
             'placements': sum(len(v) for c in out_concepts for v in c['sys'].values()),
             'battlegrounds': sum(1 for c in out_concepts if len(c['sys']) >= 4)}
    json.dump({'version': 1, 'systems': LABELS, 'concepts': out_concepts,
               'matrix': matrix, 'stats': stats},
              open(f'{DATA}/concordance.json', 'w'), ensure_ascii=False)
    print(stats)
    dist = collections.Counter(len(c['sys']) for c in out_concepts)
    print('claim-count distribution:', dict(sorted(dist.items())))
    print('top 30:', [(c['n'], len(c['sys'])) for c in out_concepts[:30]])

main()
