/* The Concordance: seven classification systems joined on concept identity.
   Data: /static/data/concordance.json built by scripts/build_concordance.py. */
(() => {
const SYSTEMS = ['knowledge', 'arxiv', 'philpapers', 'ssrn', 'msc', 'acm', 'jel'];
const HOMES = {
  knowledge: 'https://map.satsfy.cc', arxiv: 'https://arxiv.org/category_taxonomy',
  philpapers: 'https://philpapers.org/browse/all', ssrn: 'https://www.ssrn.com/index.cfm/en/search-group/',
  msc: 'https://msc2020.org', acm: 'https://dl.acm.org/ccs', jel: 'https://www.aeaweb.org/econlit/jelCodes.php'
};
const $ = id => document.getElementById(id);
const el = (tag, cls, text) => {
  const n = document.createElement(tag);
  if (cls) n.className = cls;
  if (text != null) n.textContent = text;
  return n;
};

let DATA = null;
let minClaims = 2, sysReq = new Set(), query = '', shown = 400, selected = null;

function sysColor(node, s) { node.style.setProperty('--sc', `var(--sys-${s})`); return node; }

function conceptUrl(k) { return '#' + encodeURIComponent(k); }

function filtered() {
  const q = query.trim().toLowerCase();
  return DATA.concepts.filter(c => {
    if (Object.keys(c.sys).length < minClaims) return false;
    for (const s of sysReq) if (!c.sys[s]) return false;
    if (!q) return true;
    if (c.n.toLowerCase().includes(q)) return true;
    return Object.values(c.sys).some(v => v.some(e => e.n.toLowerCase().includes(q)));
  });
}

function renderList() {
  const list = $('list');
  list.textContent = '';
  const items = filtered();
  $('status').textContent = `${items.length} concepts`;
  for (const c of items.slice(0, shown)) {
    const b = el('button', 'c-item' + (selected === c ? ' sel' : ''));
    b.append(el('span', 'nm', c.n));
    const dots = el('span', 'dots');
    for (const s of SYSTEMS) if (c.sys[s]) dots.append(sysColor(el('span', 'dot'), s));
    b.append(dots);
    b.onclick = () => { location.hash = conceptUrl(c.k); };
    list.append(b);
  }
  if (items.length > shown) {
    const more = el('button', 'btn btn-ghost list-more', `show ${Math.min(400, items.length - shown)} more`);
    more.onclick = () => { shown += 400; renderList(); };
    list.append(more);
  }
}

function crumb(entry, s) {
  const line = el('div', 'crumbs');
  entry.path.forEach((p, i) => {
    if (i) line.append(el('span', 'sep', '›'));
    line.append(el('span', i === entry.path.length - 1 ? 'leaf' : '', p));
  });
  const url = entry.url || (s === 'knowledge' ? 'https://map.satsfy.cc/#' + encodeURIComponent(entry.n) : null);
  if (url) {
    const a = el('a', 'ext', '↗');
    a.href = url; a.target = '_blank'; a.rel = 'noopener';
    line.append(a);
  }
  return line;
}

function renderConcept(c) {
  selected = c;
  const main = $('main');
  main.textContent = '';
  const wrap = el('div', 'concept');
  const back = el('button', 'back', '← all concepts');
  back.onclick = () => { location.hash = ''; };
  wrap.append(back);

  const head = el('div', 'c-head');
  head.append(el('h2', null, c.n));
  head.append(el('span', 'c-claims', `claimed by ${Object.keys(c.sys).length} of 7 systems`));
  if (c.status) head.append(el('span', 'status-tag', c.status));
  wrap.append(head);

  if (c.wiki) {
    const w = el('p', 'c-wiki', c.wiki.d);
    const a = el('a', 'wiki-link', ' Wikipedia ↗');
    a.href = c.wiki.u; a.target = '_blank'; a.rel = 'noopener';
    w.append(a);
    wrap.append(w);
  }
  if (c.note) {
    const n = el('div', 'c-note');
    n.append(el('div', 'h', 'editorial note, map of knowledge'));
    n.append(el('div', null, c.note));
    wrap.append(n);
  }

  const cards = el('div', 'sys-cards');
  for (const s of SYSTEMS) {
    if (!c.sys[s]) continue;
    const entries = c.sys[s];
    const card = sysColor(el('div', 'sys-card'), s);
    const name = el('div', 'sys-name', DATA.systems[s]);
    if (entries.length > 1) name.append(el('span', 'cnt', `${entries.length} placements`));
    card.append(name);
    const pl = el('div', 'placements');
    const cap = 5;
    entries.slice(0, cap).forEach(e => pl.append(crumb(e, s)));
    if (entries.length > cap) {
      const btn = el('button', 'show-more', `show all ${entries.length} placements`);
      btn.onclick = () => { pl.textContent = ''; entries.forEach(e => pl.append(crumb(e, s))); };
      pl.append(btn);
    }
    card.append(pl);
    cards.append(card);
  }
  wrap.append(cards);

  const absent = SYSTEMS.filter(s => !c.sys[s]);
  if (absent.length) wrap.append(el('p', 'absent', 'absent from ' + absent.map(s => DATA.systems[s]).join(', ')));
  main.append(wrap);
  renderList();
  window.scrollTo(0, 0);
}

function renderLanding() {
  selected = null;
  const main = $('main');
  main.textContent = '';
  const wrap = el('div', 'landing');
  wrap.append(el('p', 'lede',
    'Seven classification systems try to file all of knowledge: a hand-drawn map, arXiv, PhilPapers, ' +
    'SSRN, the MSC, the ACM CCS and the JEL codes. They do not agree. This is the join: every concept ' +
    'claimed by two or more of them, with the full path each system files it under. Where a discipline ' +
    'puts a concept tells you what it thinks the concept is.'));

  wrap.append(el('h2', null, 'Battlegrounds'));
  wrap.append(el('p', 'sub', 'concepts claimed by four or more of the seven systems'));
  const grid = el('div', 'bg-grid');
  for (const c of DATA.concepts.filter(c => Object.keys(c.sys).length >= 4)) {
    const card = el('button', 'bg-card');
    card.append(el('span', 'nm', c.n));
    const dots = el('span', 'dots');
    for (const s of SYSTEMS) if (c.sys[s]) dots.append(sysColor(el('span', 'dot'), s));
    card.append(dots);
    card.onclick = () => { location.hash = conceptUrl(c.k); };
    grid.append(card);
  }
  wrap.append(grid);

  wrap.append(el('h2', null, 'How much do they overlap?'));
  wrap.append(el('p', 'sub', 'concepts shared by each pair of systems'));
  const mwrap = el('div', 'matrix-wrap');
  const table = el('table', 'matrix');
  const thead = el('thead'); const hr = el('tr'); hr.append(el('th'));
  for (const s of SYSTEMS) hr.append(sysColor(el('th', null, DATA.systems[s]), s));
  thead.append(hr); table.append(thead);
  const tbody = el('tbody');
  const max = Math.max(...SYSTEMS.flatMap(a => SYSTEMS.map(b => a === b ? 0 : DATA.matrix[a][b])));
  for (const a of SYSTEMS) {
    const tr = el('tr');
    tr.append(sysColor(el('th', 'rowh', DATA.systems[a]), a));
    for (const b of SYSTEMS) {
      const v = a === b ? null : DATA.matrix[a][b];
      const td = el('td', v ? '' : 'z', v == null ? '·' : String(v));
      td.style.setProperty('--heat', v ? String(Math.round(4 + 26 * v / max)) : '0');
      tr.append(td);
    }
    tbody.append(tr);
  }
  table.append(tbody);
  mwrap.append(table);
  wrap.append(mwrap);
  main.append(wrap);
  renderList();
}

function route() {
  const k = decodeURIComponent(location.hash.slice(1));
  if (!k) return renderLanding();
  const c = DATA.concepts.find(c => c.k === k);
  c ? renderConcept(c) : renderLanding();
}

function buildControls() {
  const cf = $('claimFilter');
  for (const n of [2, 3, 4]) {
    const b = el('button', 'cf' + (n === minClaims ? ' active' : ''), `${n}+ systems`);
    b.onclick = () => {
      minClaims = n; shown = 400;
      cf.querySelectorAll('.cf').forEach(x => x.classList.remove('active'));
      b.classList.add('active');
      renderList();
    };
    cf.append(b);
  }
  const sf = $('sysFilter');
  for (const s of SYSTEMS) {
    const b = sysColor(el('button', 'sf', DATA.systems[s]), s);
    b.title = `only concepts claimed by ${DATA.systems[s]}`;
    b.onclick = () => {
      sysReq.has(s) ? sysReq.delete(s) : sysReq.add(s);
      b.classList.toggle('active');
      shown = 400;
      renderList();
    };
    sf.append(b);
  }
  $('q').addEventListener('input', e => { query = e.target.value; shown = 400; renderList(); });
}

fetch('/static/data/concordance.json').then(r => r.json()).then(d => {
  DATA = d;
  $('nConcepts').textContent = d.stats.concepts.toLocaleString();
  $('nPlacements').textContent = d.stats.placements.toLocaleString();
  $('nBattle').textContent = d.stats.battlegrounds;
  buildControls();
  route();
  addEventListener('hashchange', route);
});
})();
