"""Curated catalogue import v2. Entries DISSOLVE into the map's thematic divisions and
groups (never aggregated by source): JEL sections -> Economics groups, SSRN networks ->
their disciplines, MSC sections -> the mathematics divisions, ACM top categories ->
computing/theory divisions, PhilPapers clusters -> the philosophy divisions. PhilPapers
keeps one extra depth level: a group's field may be {"n": name, "sub": [children]},
rebuilt from the real PhilPapers tree (scripts/pp_nested.json). Labels carry no
catalogue codes; per-field source URLs go into urls{}. Filters: Misc/General-Works
entries, generic/admin entries, editorial exclusions, normalized dedupe."""
import json, re, sys, os

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPS = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}

d = json.load(open(f'{APP}/frontend/data/knowledge.json'))
def fname(e): return e if isinstance(e, str) else e['n']
norm = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'\s*\([^)]*\)', '', s).lower())
existing = set()
for b in d['branches']:
    for dv in b['divisions']:
        for g in dv['groups']:
            for f in g['fields']:
                existing.add(norm(fname(f)))
house_urls = d.get('urls', {})

EXCLUDE = re.compile(r'feminis|gender|queer|decoloni|intersectional|critical race|whiteness|masculinit|lgbt|womanis|transgender', re.I)
GENERIC = re.compile(r'^(general|other|others|miscellaneous|misc|none of the above|introductory|surveys?|overviews?|reference works?|collections?|proceedings|instructional exposition|research exposition|history and biography)\b', re.I)
MISCSUF = re.compile(r'[:,]\s*(misc\w*|general works|general)$', re.I)

def ok(label):
    return not (EXCLUDE.search(label) or GENERIC.match(label.strip()) or MISCSUF.search(label))

taken = {'philpapers': 0, 'jel': 0, 'msc': 0, 'acm': 0, 'ssrn': 0}
def admit(label, url, src):
    n = norm(label)
    if not n or n in existing or not ok(label): return False
    existing.add(n)
    if url: house_urls[label] = url
    taken[src] += 1
    return True

def get_branch(name): return next(b for b in d['branches'] if b['name'] == name)
def get_division(bname, dname):
    b = get_branch(bname)
    dv = next((x for x in b['divisions'] if x['name'] == dname), None)
    if dv is None: raise KeyError(f'{bname} / {dname}')
    return dv
def add_group(dv, gname):
    g = next((x for x in dv['groups'] if x['name'] == gname), None)
    if g is None:
        g = {'name': gname, 'fields': []}
        dv['groups'].append(g)
    return g
def load(name): return json.load(open(f'{APP}/frontend/data/{name}.json'))

# ---------- PhilPapers: nested, dissolved into philosophy divisions ----------
ppn = json.load(open(f'{APP}/scripts/pp_nested.json'))
PP_DIV = {'Metaphysics and Epistemology': 'Theoretical philosophy',
          'Value Theory': 'Practical philosophy',
          'Science, Logic, and Mathematics': 'Philosophy of science & knowledge',
          'History of Western Philosophy': 'History of Western philosophy',
          'Philosophical Traditions': 'World philosophical traditions'}
cap = CAPS.get('philpapers', 1100)
per_cluster = max(1, cap // max(1, len(PP_DIV)))
ppurl = lambda slug: f'https://philpapers.org/browse/{slug}'
for cluster in ppn['c']:
    tgt = PP_DIV.get(cluster['n'])
    if not tgt: continue
    dv = get_division('Philosophy', tgt)
    cl_taken = 0
    for d1 in cluster['c']:            # e.g. Epistemology
        if cl_taken >= per_cluster: break
        gname = f"{d1['n']} topics"[:70]
        for d2 in d1['c']:             # e.g. Epistemological Sources
            for d3 in d2['c']:         # topic -> field, its children -> sub
                if cl_taken >= per_cluster: break
                name = d3['n']
                if '(' in name or len(name) < 4 or len(name) > 70: continue
                if not ok(name) or norm(name) in existing: continue
                sub = []
                def leaves(nd):
                    for c in nd['c']:
                        yield c
                        yield from leaves(c)
                for c in leaves(d3):
                    cn = c['n']
                    if '(' in cn or len(cn) < 4 or len(cn) > 70: continue
                    if not ok(cn) or norm(cn) in existing: continue
                    existing.add(norm(cn))
                    house_urls[cn] = ppurl(c['slug'])
                    sub.append(cn)
                    taken['philpapers'] += 1; cl_taken += 1
                    if cl_taken >= per_cluster: break
                existing.add(norm(name))
                house_urls[name] = ppurl(d3['slug'])
                taken['philpapers'] += 1; cl_taken += 1
                g = add_group(dv, gname)
                g['fields'].append({'n': name, 'sub': sub} if sub else name)

# ---------- JEL: dissolved into Economics groups ----------
jel = load('jel')
cap = CAPS.get('jel', 600)
JEL_GROUP = {'B': 'History of thought & methodology topics', 'C': 'Mathematical & quantitative methods topics',
 'D': 'Microeconomics topics', 'E': 'Macroeconomics & monetary topics', 'F': 'International economics topics',
 'G': 'Financial economics topics', 'H': 'Public economics topics', 'I': 'Health, education & welfare economics',
 'J': 'Labour & demographic economics topics', 'K': 'Law & economics topics', 'L': 'Industrial organization topics',
 'M': 'Business economics & marketing topics', 'N': 'Economic history topics', 'O': 'Development, innovation & growth topics',
 'P': 'Economic systems topics', 'Q': 'Agricultural, resource & environmental economics topics',
 'R': 'Urban, rural & regional economics topics', 'Z': 'Cultural economics & special topics'}
dv_econ = get_division('Social Sciences', 'Economics')
for jb in jel['branches']:
    if taken['jel'] >= cap: break
    gname = JEL_GROUP.get(jb['code'])
    if not gname: continue
    for jd in jb['divisions']:
        for jg in jd['groups']:
            for f in jg['fields']:
                if taken['jel'] >= cap: break
                m = re.match(r'^(.*)\s\(([A-Z]\d\d?)\)$', f)
                if not m: continue
                desc = re.sub(r'\s*;\s*', ' & ', m.group(1))
                desc = ' & '.join(desc.split(' & ')[:2])
                if len(desc) < 5: continue
                if admit(desc, jel['urls'].get(f), 'jel'):
                    add_group(dv_econ, gname)['fields'].append(desc)

# ---------- MSC: dissolved into the mathematics divisions ----------
msc = load('msc')
cap = CAPS.get('msc', 900)
ALG = ('Algebra & number theory', None); ANA = ('Analysis', None); GEO = ('Geometry & topology', None)
MSC_MAP = {
 '03': ('Logic', 'Further mathematical logic topics'), '05': ('Discrete mathematics & combinatorics', 'Further combinatorics topics'),
 '06': ('Algebra & number theory', 'Order & lattice topics'), '08': ('Algebra & number theory', 'General algebraic systems topics'),
 '11': ('Algebra & number theory', 'Further number theory topics'), '12': ('Algebra & number theory', 'Field theory topics'),
 '13': ('Algebra & number theory', 'Commutative algebra topics'), '14': ('Geometry & topology', 'Further algebraic geometry topics'),
 '15': ('Algebra & number theory', 'Linear & multilinear algebra topics'), '16': ('Algebra & number theory', 'Associative rings & algebras topics'),
 '17': ('Algebra & number theory', 'Nonassociative algebra topics'), '18': ('Algebra & number theory', 'Category theory topics'),
 '19': ('Geometry & topology', 'K-theory topics'), '20': ('Algebra & number theory', 'Further group theory topics'),
 '22': ('Algebra & number theory', 'Topological groups & Lie theory topics'),
 '26': ('Analysis', 'Real functions topics'), '28': ('Analysis', 'Measure & integration topics'),
 '30': ('Analysis', 'Complex function topics'), '31': ('Analysis', 'Potential theory topics'),
 '32': ('Analysis', 'Several complex variables topics'), '33': ('Analysis', 'Special functions topics'),
 '34': ('Analysis', 'ODE topics'), '35': ('Analysis', 'PDE topics'), '37': ('Analysis', 'Dynamical systems topics'),
 '39': ('Analysis', 'Difference & functional equations topics'), '40': ('Analysis', 'Sequences & series topics'),
 '41': ('Analysis', 'Approximation topics'), '42': ('Analysis', 'Harmonic analysis topics'),
 '43': ('Analysis', 'Abstract harmonic analysis topics'), '44': ('Analysis', 'Integral transforms topics'),
 '45': ('Analysis', 'Integral equations topics'), '46': ('Analysis', 'Functional analysis topics'),
 '47': ('Analysis', 'Operator theory topics'), '49': ('Analysis', 'Calculus of variations topics'),
 '51': ('Geometry & topology', 'Further geometry topics'), '52': ('Geometry & topology', 'Convex & discrete geometry topics'),
 '53': ('Geometry & topology', 'Differential geometry topics'), '54': ('Geometry & topology', 'General topology topics'),
 '55': ('Geometry & topology', 'Algebraic topology topics'), '57': ('Geometry & topology', 'Manifold topics'),
 '58': ('Geometry & topology', 'Global analysis topics'), '60': ('Probability & statistical theory', 'Further probability topics'),
 '62': ('Probability & statistical theory', 'Further statistics topics'), '65': ('Applied & computational mathematics', 'Numerical analysis topics'),
 '68': ('Theoretical computer science', 'Computer science theory topics'), '70': ('Applied & computational mathematics', 'Mechanics of particles & systems topics'),
 '74': ('Applied & computational mathematics', 'Mechanics of solids topics'), '76': ('Applied & computational mathematics', 'Fluid mechanics topics'),
 '78': ('Applied & computational mathematics', 'Optics & electromagnetic theory topics'), '80': ('Applied & computational mathematics', 'Thermodynamics & heat transfer topics'),
 '81': ('Applied & computational mathematics', 'Quantum theory topics'), '82': ('Applied & computational mathematics', 'Statistical mechanics topics'),
 '83': ('Applied & computational mathematics', 'Relativity & gravitation topics'), '85': ('Applied & computational mathematics', 'Astronomy & astrophysics topics'),
 '86': ('Applied & computational mathematics', 'Geophysics topics'), '90': ('Applied & computational mathematics', 'Operations research topics'),
 '91': ('Applied & computational mathematics', 'Game theory & economics topics'), '92': ('Applied & computational mathematics', 'Mathematical biology topics'),
 '93': ('Applied & computational mathematics', 'Systems & control topics'), '94': ('Applied & computational mathematics', 'Information & communication theory topics')}
for mb in msc['branches']:
    if taken['msc'] >= cap: break
    tgt = MSC_MAP.get(mb['code'])
    if not tgt: continue
    dv = get_division('Formal Sciences', tgt[0])
    for md in mb['divisions']:
        for mg in md['groups']:
            for f in mg['fields']:
                if taken['msc'] >= cap: break
                m = re.match(r'^(.*)\s\((\d\d[A-Z]\d\d|\d\d[A-Z]xx)\)$', f)
                if not m: continue
                desc = m.group(1).strip()
                if len(desc) < 6 or len(desc) > 80: continue
                if re.search(r'see also|see \d|For ', desc): continue
                if admit(desc, msc['urls'].get(f), 'msc'):
                    add_group(dv, tgt[1])['fields'].append(desc)

# ---------- ACM: dissolved into computing / theory divisions ----------
acm = load('acm')
cap = CAPS.get('acm', 950)
ACM_MAP = {
 'Hardware': ('Technology & Engineering', 'Electrical & electronic engineering', 'Further hardware & EDA topics'),
 'Computer systems organization': ('Technology & Engineering', 'Computing & information engineering', 'Systems organization topics'),
 'Networks': ('Technology & Engineering', 'Computing & information engineering', 'Further networking topics'),
 'Software and its engineering': ('Technology & Engineering', 'Computing & information engineering', 'Further software engineering topics'),
 'Theory of computation': ('Formal Sciences', 'Theoretical computer science', 'Further theory of computation topics'),
 'Mathematics of computing': ('Formal Sciences', 'Applied & computational mathematics', 'Mathematics of computing topics'),
 'Information systems': ('Technology & Engineering', 'Computing & information engineering', 'Further information systems topics'),
 'Security and privacy': ('Technology & Engineering', 'Computing & information engineering', 'Further security & privacy topics'),
 'Human-centered computing': ('Technology & Engineering', 'Computing & information engineering', 'Further human-centred computing topics'),
 'Computing methodologies': ('Technology & Engineering', 'Computing & information engineering', 'Further computing methodologies topics'),
 'Applied computing': ('Technology & Engineering', 'Computing & information engineering', 'Applied computing topics'),
 'Social and professional topics': ('Interdisciplinary Cores', 'Science, technology & society', 'Computing & society topics')}
for ab in acm['branches']:
    if taken['acm'] >= cap: break
    tgt = ACM_MAP.get(ab['name'])
    if not tgt: continue
    dv = get_division(tgt[0], tgt[1])
    for ad in ab['divisions']:
        for ag in ad['groups']:
            for f in ag['fields']:
                if taken['acm'] >= cap: break
                base = re.sub(r'\s*\([^)]*\)$', '', f)
                if len(base) < 5 or len(base) > 70: continue
                if admit(base, acm['urls'].get(f), 'acm'):
                    add_group(dv, tgt[2])['fields'].append(base)

# ---------- SSRN: dissolved by network into disciplines ----------
ssrn = load('ssrn')
cap = CAPS.get('ssrn', 800)
def ssrn_target(net):
    n = net.lower()
    T = [('accounting', ('Applied & Professional', 'Business & management', 'Accounting research topics')),
         ('econometric', ('Social Sciences', 'Economics', 'Econometric research topics')),
         ('financial economics', ('Social Sciences', 'Economics', 'Financial economics research topics')),
         ('economics', ('Social Sciences', 'Economics', 'Economics research topics')),
         ('political science', ('Social Sciences', 'Political science', 'Political science research topics')),
         ('cognitive', ('Social Sciences', 'Psychology', 'Cognitive science research topics')),
         ('psychology', ('Social Sciences', 'Psychology', 'Psychology research topics')),
         ('sociology', ('Social Sciences', 'Sociology', 'Sociological research topics')),
         ('anthropology', ('Social Sciences', 'Anthropology', 'Anthropological research topics')),
         ('communication', ('Social Sciences', 'Geography, demography & communication', 'Communication research topics')),
         ('criminal justice', ('Social Sciences', 'Sociology', 'Criminology & justice research topics')),
         ('geography', ('Social Sciences', 'Geography, demography & communication', 'Geography research topics')),
         ('information systems', ('Technology & Engineering', 'Computing & information engineering', 'Information systems research topics')),
         ('legal scholarship', ('Law & Governance', 'Domestic doctrinal law', 'Further legal subject areas')),
         ('philosophy', ('Philosophy', 'Metaphilosophy & method', 'Philosophical research topics')),
         ('classics', ('Humanities & Arts', 'History', 'Classical studies topics')),
         ('english & american literature', ('Humanities & Arts', 'Literature', 'Anglophone literature topics')),
         ('literature', ('Humanities & Arts', 'Literature', 'Literary research topics')),
         ('history', ('Humanities & Arts', 'History', 'Historical research topics')),
         ('linguistic', ('Humanities & Arts', 'Linguistics', 'Linguistic research topics')),
         ('music', ('Humanities & Arts', 'Music', 'Music research topics')),
         ('art', ('Humanities & Arts', 'Visual arts & design history', 'Art research topics')),
         ('architecture', ('Humanities & Arts', 'Visual arts & design history', 'Architecture research topics')),
         ('religious', ('Humanities & Arts', 'Religion & belief (studied academically)', 'Religion research topics')),
         ('agricultural', ('Life & Health Sciences', 'Agriculture, veterinary & food', 'Agricultural research topics')),
         ('food', ('Life & Health Sciences', 'Agriculture, veterinary & food', 'Food research topics')),
         ('health', ('Life & Health Sciences', 'Public health & epidemiology', 'Health research topics')),
         ('medical', ('Life & Health Sciences', 'Clinical medicine', 'Medical research topics')),
         ('nursing', ('Life & Health Sciences', 'Clinical medicine', 'Nursing research topics')),
         ('biology', ('Natural Sciences', 'Biology', 'Biological research topics')),
         ('neuroscience', ('Natural Sciences', 'Biology', 'Neuroscience research topics')),
         ('chemistry', ('Natural Sciences', 'Chemistry', 'Chemistry research topics')),
         ('physics', ('Natural Sciences', 'Physics', 'Physics research topics')),
         ('astronomy', ('Natural Sciences', 'Astronomy & astrophysics', 'Astronomy research topics')),
         ('earth', ('Natural Sciences', 'Earth & planetary sciences', 'Earth science research topics')),
         ('mathematics', ('Formal Sciences', 'Applied & computational mathematics', 'Mathematical research topics')),
         ('computer science', ('Technology & Engineering', 'Computing & information engineering', 'Computer science research topics')),
         ('engineering', ('Technology & Engineering', 'Industrial & systems engineering', 'Engineering research topics')),
         ('energy', ('Technology & Engineering', 'Energy & environmental engineering', 'Energy research topics')),
         ('forensic', ('Law & Governance', 'Governance & policy', 'Forensic science research topics')),
         ('sustainability', ('Interdisciplinary Cores', 'Environment, risk & development', 'Sustainability research topics')),
         ('entrepreneurship', ('Applied & Professional', 'Business & management', 'Entrepreneurship research topics')),
         ('management', ('Applied & Professional', 'Business & management', 'Management research topics')),
         ('marketing', ('Applied & Professional', 'Business & management', 'Marketing research topics')),
         ('leadership', ('Applied & Professional', 'Business & management', 'Leadership research topics')),
         ('negotiation', ('Applied & Professional', 'Business & management', 'Negotiation research topics')),
         ('education', ('Applied & Professional', 'Education', 'Education research topics'))]
    for k, v in T:
        if k in n: return v
    return None
for sb in ssrn['branches']:
    if taken['ssrn'] >= cap: break
    for sd in sb['divisions']:
        tgt = ssrn_target(sd['name'])
        if not tgt: continue
        try: dv = get_division(tgt[0], tgt[1])
        except KeyError: continue
        for sg in sd['groups']:
            for f in sg['fields']:
                if taken['ssrn'] >= cap: break
                label = re.sub(r'\s*e?Journal$', '', f).strip()
                label = re.sub(r'\s*\(.*\)$', '', label).strip()
                if ':' in label and len(label) > 75: label = label.split(':')[0].strip()
                if len(label) < 6 or len(label) > 75: continue
                if re.search(r'Conference|Meeting|Working Paper|Research Paper|Partner|Center|Centre|Institute|University|School|Archives?\b|Negative Results|Educator:', label): continue
                if admit(label, ssrn['urls'].get(f), 'ssrn'):
                    add_group(dv, tgt[2])['fields'].append(label)

d['urls'] = house_urls
json.dump(d, open(f'{APP}/frontend/data/knowledge.json', 'w'), ensure_ascii=False, indent=1)
def cnt(e): return 1 + (len(e['sub']) if isinstance(e, dict) else 0)
n = sum(cnt(f) for b in d['branches'] for dv in b['divisions'] for g in dv['groups'] for f in g['fields'])
print('imported:', taken, 'sum:', sum(taken.values()))
print('map total (incl nested):', n)
