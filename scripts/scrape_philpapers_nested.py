"""Parse the cached PhilPapers /browse/all page into a fully nested tree
(scripts/pp_nested.json), keeping every depth level and slug. Used by
import_catalogues.py to rebuild the philosophy topics with real nesting."""
import json, re, sys, os

SRC = sys.argv[1]
html = open(SRC).read()
html = html[html.find("class='toc-all'"):]
nodes = [(int(m.group(1)), m.group(3).strip(), m.group(2))
         for m in re.finditer(r"class='tocCatName catName(\d+)[^']*' href='/browse/([^']+)'>([^<]+)</a>", html)]

root = {'n': 'root', 'slug': None, 'c': []}
stack = [(-1, root)]
for depth, name, slug in nodes:
    node = {'n': name, 'slug': slug, 'c': []}
    while stack and stack[-1][0] >= depth:
        stack.pop()
    stack[-1][1]['c'].append(node)
    stack.append((depth, node))

json.dump(root, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pp_nested.json'), 'w'), ensure_ascii=False)
def count(n): return 1 + sum(count(c) for c in n['c'])
print('nodes:', count(root) - 1, 'clusters:', [c['n'] for c in root['c']])
