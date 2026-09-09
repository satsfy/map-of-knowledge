/* Map of Knowledge. Vanilla JS renderer over the datasets in /static/data/ (registry in
   datasets.json): tab bar, branch grid, sidebar tree, selection panel, SVG cross-link arcs.
   Controls are bound once and delegate to VIEW, which loadDataset() rebuilds per tab. */
"use strict";

const $ = (id) => document.getElementById(id);
const el = (tag, cls, text) => {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (text != null) e.textContent = text;
  return e;
};

let VIEW = null; // the active dataset's render state; see loadDataset()

// Wikipedia sidecar for the house dataset: {field: {t: title, d: extract, u: url}}.
// Fields without an entry fall back to a Wikipedia search link, so links never 404.
let WIKI = {};
const wikiUrl = (name) => (WIKI[name] && WIKI[name].u) ? WIKI[name].u
  : "https://en.wikipedia.org/wiki/Special:Search?search=" + encodeURIComponent(name);

// The Concordance sidecar: the seven systems joined on concept identity
// (concordance.json, built by scripts/build_concordance.py). CONC_NAMES maps
// every exact placement name to its concept for the per-field panel section.
const CONC_SYSTEMS = ["knowledge", "arxiv", "philpapers", "ssrn", "msc", "acm", "jel"];
let CONC = null;
const CONC_NAMES = {};
const sysOfTab = (id) => id === "map" ? "knowledge" : id;
const sysColor = (node, s) => { node.style.setProperty("--sc", "var(--sys-" + s + ")"); return node; };
function indexConc(d) {
  CONC = d;
  d.concepts.forEach((c) => {
    Object.values(c.sys).forEach((v) => v.forEach((e) => {
      if (!CONC_NAMES[e.n]) CONC_NAMES[e.n] = c;
    }));
  });
}

// cross-view navigation, filled in by boot(): activate(entry), tab entries by id
const GOTO = { activate: null, entries: {} };
let FM_TRIGGER = null;   // the Field maps dropdown button, lit while a field map is open
let FM_IDS = [];
const FM_PATHS = new Set();

function loadDataset(entry, DATA) {
  // ---- reset the DOM the previous dataset rendered into ----
  ["grid", "tree", "linkLayer"].forEach((id) => { $(id).innerHTML = ""; });
  $("float").hidden = true;
  $("status").textContent = "";
  document.body.classList.remove("conc", "phil", "phil-sel", "phil-noedge");
  $("lFields").textContent = "fields"; $("lGroups").textContent = "groups"; $("lLinks").textContent = "cross-links";
  $("q").placeholder = "Search  fields\u2026";

  const DESC = {};
  const entryOf = (e) => typeof e === "string" ? { n: e, sub: [] } : { n: e.n, sub: e.sub || [] };
  const BRANCHES = DATA.branches.slice().sort((a, b) => a.code.localeCompare(b.code))
    .map((b) => {
      DESC[b.code] = b.description;
      return { code: b.code, n: b.name, mode: b.mode,
               d: b.divisions.map((dv) => ({ n: dv.name, g: dv.groups.map((g) => [g.name, g.fields.map(entryOf)]) })) };
    });
  const META = {};
  Object.keys(DATA.fields || {}).forEach((k) => {
    const v = DATA.fields[k];
    META[k] = { s: v.status, d: v.note, x: v.links ? v.links.map((l) => [l.to, l.dimension]) : undefined };
  });
  const URLS = DATA.urls || {};           // per-field external link (scraped datasets)
  const SOURCE = DATA.source || null;     // {label, home}

  const state = { sel: null, q: "", links: false, density: "comfortable" };

  const IDX = {};
  const divsOf = (b) => b.d;
  BRANCHES.forEach((b) => divsOf(b).forEach((dv) => dv.g.forEach((g) => {
    const parents = g[1].map((e) => e.n);
    g[1].forEach((e) => {
      IDX[e.n] = { n: e.n, branch: b.n, code: b.code, mode: b.mode, div: dv.n, group: g[0], siblings: parents, sub: e.sub, meta: META[e.n] || null };
      e.sub.forEach((sname) => {
        IDX[sname] = { n: sname, branch: b.n, code: b.code, mode: b.mode, div: dv.n, group: g[0], parent: e.n, siblings: e.sub, sub: [], meta: META[sname] || null };
      });
    });
  })));

  const chips = {};    // field name -> chip element
  const sections = {}; // branch name -> section element
  const divEls = {};   // code + "/" + division -> header element
  const groupEls = {}; // code + "/" + division + "/" + group -> group element
  const treeBtns = {}; // field name -> sidebar button
  const headByName = {}; // division/group name -> heading element (for cross-view jumps)

  // external link for a field: dataset's own site first, else Wikipedia
  const host = (u) => { try { return new URL(u).hostname.replace(/^www\./, ""); } catch (e) { return "source"; } };
  const extLink = (name) => URLS[name]
    ? { href: URLS[name], label: "View on " + (SOURCE ? SOURCE.label : host(URLS[name])), title: (SOURCE ? SOURCE.label : host(URLS[name])) }
    : { href: wikiUrl(name), label: (WIKI[name] && WIKI[name].u) ? "Read on Wikipedia" : "Search Wikipedia",
        title: (WIKI[name] && WIKI[name].u) ? "Wikipedia: " + WIKI[name].t : "Search Wikipedia" };

  function matches(name, meta, group) {
    const q = state.q.trim().toLowerCase();
    return !q || name.toLowerCase().indexOf(q) >= 0 || group.toLowerCase().indexOf(q) >= 0;
  }

  function pick(name) {
    state.sel = state.sel === name ? null : name;
    if (state.sel) history.replaceState(null, "", "#" + encodeURIComponent(state.sel));
    else history.replaceState(null, "", location.pathname + location.search);
    update();
    if (state.sel && chips[state.sel]) {
      const r = chips[state.sel].getBoundingClientRect();
      if (r.top < 130 || r.bottom > window.innerHeight) chips[state.sel].scrollIntoView({ block: "center", behavior: "smooth" });
    }
  }

  // ---- grid ----
  function buildGrid() {
    const grid = $("grid");
    let nFields = 0, nGroups = 0, nLinks = 0;
    Object.keys(META).forEach((k) => { if (META[k].x) nLinks += META[k].x.length; });

    BRANCHES.forEach((b) => {
      const s = el("section", "branch b-" + b.code);
      sections[b.n] = s;
      const head = el("div", "branch-head");
      head.appendChild(el("span", "branch-code", b.code));
      head.appendChild(el("h3", null, b.n));
      const count = el("span", "branch-count");
      head.appendChild(count);
      s.appendChild(head);
      s.appendChild(el("p", "branch-desc", DESC[b.code]));

      let n = 0;
      divsOf(b).forEach((dv) => {
        if (dv.n) {
          const dh = el("div", "division-head", dv.n);
          divEls[b.code + "/" + dv.n] = dh;
          if (!headByName[dv.n]) headByName[dv.n] = dh;
          s.appendChild(dh);
        }
        const groups = el("div", "groups");
        dv.g.forEach((g) => {
          nGroups++;
          const gd = el("div", "group");
          groupEls[b.code + "/" + (dv.n || "") + "/" + g[0]] = gd;
          if (!headByName[g[0]]) headByName[g[0]] = gd;
          gd.appendChild(el("div", "group-name", g[0]));
          const cs = el("div", "chips");
          const mkChip = (name, cls) => {
            nFields++; n++;
            const meta = META[name] || null;
            const c = el("button", "chip" + (cls ? " " + cls : ""));
            c.type = "button";
            c.appendChild(el("span", null, name));
            const m = meta ? (meta.s === "emerging" ? "△" : meta.s === "contested" ? "◇" : "") : "";
            if (m) c.appendChild(el("span", "m", m));
            if (meta && meta.s === "contested") c.classList.add("contested");
            if (meta && meta.x) c.classList.add("x");
            c.addEventListener("click", () => pick(name));
            chips[name] = c;
            return c;
          };
          g[1].forEach((e) => {
            cs.appendChild(mkChip(e.n, e.sub.length ? "has-sub" : null));
            if (e.sub.length) {
              const sw = el("span", "subwrap");
              e.sub.forEach((sname) => sw.appendChild(mkChip(sname, "subchip")));
              cs.appendChild(sw);
            }
          });
          gd.appendChild(cs);
          groups.appendChild(gd);
        });
        s.appendChild(groups);
      });
      count.textContent = n + " fields";
      grid.appendChild(s);
    });

    $("nFields").textContent = nFields;
    $("nGroups").textContent = nGroups;
    $("nLinks").textContent = nLinks;
    return nFields;
  }

  // ---- sidebar tree ----
  function jump(target) {
    if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  function treeGroup(g, code, divName) {
    const gd = el("details", "t-group");
    const gs = el("summary", "t-group-name", g[0]);
    gs.addEventListener("click", () => jump(groupEls[code + "/" + (divName || "") + "/" + g[0]]));
    gd.appendChild(gs);
    const fs = el("div", "t-fields");
    const mkBtn = (name, cls) => {
      const btn = el("button", "t-field" + (cls ? " " + cls : ""), name);
      btn.type = "button";
      btn.addEventListener("click", () => pick(name));
      treeBtns[name] = btn;
      return btn;
    };
    g[1].forEach((e) => {
      if (!e.sub.length) { fs.appendChild(mkBtn(e.n, null)); return; }
      const fd = el("details", "t-fdetails");
      const fsum = el("summary", "t-fsum");
      fsum.appendChild(mkBtn(e.n, null));
      fd.appendChild(fsum);
      const sc = el("div", "t-subfields");
      e.sub.forEach((sname) => sc.appendChild(mkBtn(sname, "t-subfield")));
      fd.appendChild(sc);
      fs.appendChild(fd);
    });
    gd.appendChild(fs);
    return gd;
  }
  function buildTree() {
    const tree = $("tree");
    BRANCHES.forEach((b) => {
      const d = el("details", "t-branch");
      const sum = el("summary", "t-branch-name");
      sum.appendChild(el("span", "t-code", b.code));
      sum.appendChild(el("span", null, b.n));
      sum.addEventListener("click", () => jump(sections[b.n]));
      d.appendChild(sum);
      divsOf(b).forEach((dv) => {
        if (!dv.n) { dv.g.forEach((g) => d.appendChild(treeGroup(g, b.code, null))); return; }
        const dd = el("details", "t-div");
        const ds = el("summary", "t-div-name", dv.n);
        ds.addEventListener("click", () => jump(divEls[b.code + "/" + dv.n]));
        dd.appendChild(ds);
        dv.g.forEach((g) => dd.appendChild(treeGroup(g, b.code, dv.n)));
        d.appendChild(dd);
      });
      tree.appendChild(d);
    });
  }
  function syncTree(sel) {
    Object.keys(treeBtns).forEach((n) => treeBtns[n].classList.toggle("sel", n === sel));
    const old = document.querySelector(".t-wiki");
    if (old) old.remove();
    if (!sel || !treeBtns[sel]) return;
    const lk = extLink(sel);
    const a = el("a", "t-wiki", "↗");
    a.href = lk.href; a.target = "_blank"; a.rel = "noopener"; a.title = lk.title;
    treeBtns[sel].after(a);
    let p = treeBtns[sel].parentElement;
    while (p && p.id !== "tree") {
      if (p.tagName === "DETAILS") p.open = true;
      p = p.parentElement;
    }
    treeBtns[sel].scrollIntoView({ block: "nearest" });
  }

  // ---- arcs ----
  // only measure the nodes an arc can touch; measuring every chip forces a full
  // layout pass and gets expensive past a few thousand fields
  function pos(names) {
    const cr = $("canvas").getBoundingClientRect();
    const p = {};
    const put = (k, e) => {
      if (!e || p[k]) return;
      const r = e.getBoundingClientRect();
      p[k] = { x: r.left - cr.left + r.width / 2, y: r.top - cr.top + r.height / 2 };
    };
    names.forEach((k) => put(k, chips[k]));
    Object.keys(sections).forEach((k) => put("@" + k, sections[k]));
    return { p: p, w: cr.width, h: cr.height };
  }

  const NS = "http://www.w3.org/2000/svg";
  function svg(tag, attrs) {
    const e = document.createElementNS(NS, tag);
    Object.keys(attrs).forEach((k) => e.setAttribute(k, attrs[k]));
    return e;
  }
  function arc(root, a, b, strong, label) {
    const dx = b.x - a.x, dy = b.y - a.y;
    const d = Math.sqrt(dx * dx + dy * dy) || 1;
    const bend = Math.min(120, d * 0.18);
    const cx = (a.x + b.x) / 2 - (dy / d) * bend;
    const cy = (a.y + b.y) / 2 + (dx / d) * bend;
    root.appendChild(svg("path", {
      d: "M" + a.x + " " + a.y + " Q" + cx + " " + cy + " " + b.x + " " + b.y,
      fill: "none",
      stroke: strong ? "var(--color-accent-400)" : "var(--color-accent-700)",
      "stroke-width": strong ? 1.4 : 0.8,
      "stroke-opacity": strong ? 0.95 : 0.32
    }));
    if (strong) {
      root.appendChild(svg("circle", { cx: b.x, cy: b.y, r: 3, fill: "var(--color-accent-300)" }));
      if (label) {
        const t = svg("text", { x: (a.x + cx * 2 + b.x) / 4, y: (a.y + cy * 2 + b.y) / 4 - 4, "text-anchor": "middle" });
        t.setAttribute("style", "font-family: var(--font-body); font-size: 9.5px; fill: var(--color-accent-200); stroke: var(--color-bg); stroke-width: 3.2; paint-order: stroke; letter-spacing: 0.02em");
        t.textContent = label;
        root.appendChild(t);
      }
    }
  }
  function drawLinks() {
    const layer = $("linkLayer");
    layer.innerHTML = "";
    const sel0 = state.sel;
    const need = new Set();
    if (state.links) Object.keys(META).forEach((k) => { if (META[k].x) { need.add(k); META[k].x.forEach((l) => need.add(l[0])); } });
    if (sel0 && IDX[sel0] && IDX[sel0].meta && IDX[sel0].meta.x) { need.add(sel0); IDX[sel0].meta.x.forEach((l) => need.add(l[0])); }
    if (!need.size) return;
    const P = pos(need);
    if (!P.w) return;
    const root = svg("svg", { width: P.w, height: P.h, viewBox: "0 0 " + P.w + " " + P.h });
    let any = false;
    const draw = (from, list, strong) => {
      const a = P.p[from];
      if (!a) return;
      list.forEach((l) => {
        const b = P.p[l[0]] || P.p["@" + (IDX[l[0]] ? IDX[l[0]].branch : "")];
        if (!b) return;
        any = true;
        arc(root, a, b, strong, strong ? l[1] : null);
      });
    };
    const sel = state.sel;
    if (state.links) Object.keys(META).forEach((k) => { if (META[k].x && k !== sel) draw(k, META[k].x, false); });
    if (sel && IDX[sel] && IDX[sel].meta && IDX[sel].meta.x) draw(sel, IDX[sel].meta.x, true);
    if (any) layer.appendChild(root);
  }

  // ---- panel ----
  function renderPanel() {
    const aside = $("float");
    aside.innerHTML = "";
    const sel = state.sel ? IDX[state.sel] : null;
    aside.hidden = !sel;
    if (!sel) return;
    const meta = sel.meta;
    const links = meta && meta.x ? meta.x : [];
    const card = el("div", "card panel-sel");

    const head = el("div", "panel-head");
    head.appendChild(el("span", "panel-code", sel.code));
    head.appendChild(el("span", "panel-path", sel.branch + (sel.div ? " › " + sel.div : "") + " › " + sel.group + (sel.parent ? " › " + sel.parent : "")));
    const close = el("button", "btn btn-ghost panel-close", "close");
    close.type = "button";
    close.addEventListener("click", () => pick(sel.n));
    head.appendChild(close);
    card.appendChild(head);
    card.appendChild(el("h4", null, sel.n));

    if (entry.house) {
      const tags = el("div", "tags");
      tags.appendChild(el("span", "tag tag-outline", meta && meta.s === "contested" ? "contested placement ◇" : meta && meta.s === "emerging" ? "emerging — annotated △" : "settled placement"));
      tags.appendChild(el("span", "tag tag-neutral", links.length ? links.length + " cross-links" : "no cross-links"));
      card.appendChild(tags);
    }

    if (meta && meta.d) card.appendChild(el("p", "panel-note", meta.d));

    const w = entry.house ? WIKI[sel.n] : null;
    const ws = el("div", "sect wiki-sect");
    if (w) {
      ws.appendChild(el("div", "note-h", w.t ? "Wikipedia — " + w.t : "About this field"));
      ws.appendChild(el("p", "sect-p", w.d));
    } else if (!meta || !meta.d) {
      ws.appendChild(el("p", "sect-p", "Uncontested placement in " + sel.group.toLowerCase() + ", inside " + sel.branch + "."));
    }
    const lk = extLink(sel.n);
    const wa = el("a", "wiki-link", lk.label + " ↗");
    wa.href = lk.href; wa.target = "_blank"; wa.rel = "noopener";
    ws.appendChild(wa);
    card.appendChild(ws);

    const cc = CONC_NAMES[sel.n];
    if (cc) {
      const cs2 = el("div", "sect conc-sect");
      cs2.appendChild(el("div", "note-h", "The Concordance \u2014 filed by " + Object.keys(cc.sys).length + " of 7 systems"));
      const rows = el("div", "rows");
      const here = sysOfTab(entry.id);
      CONC_SYSTEMS.forEach((sy) => {
        if (sy === here || !cc.sys[sy]) return;
        cc.sys[sy].slice(0, 2).forEach((p) => {
          const line = sysColor(el("div", "crumbs"), sy);
          line.appendChild(el("span", "sys-tag", CONC.systems[sy]));
          p.path.forEach((seg, i) => {
            if (i) line.appendChild(el("span", "sep", "\u203a"));
            line.appendChild(el("span", i === p.path.length - 1 ? "leaf" : null, seg));
          });
          if (p.url) {
            const a = el("a", "ext", "\u2197");
            a.href = p.url; a.target = "_blank"; a.rel = "noopener";
            line.appendChild(a);
          }
          rows.appendChild(line);
        });
        if (cc.sys[sy].length > 2) rows.appendChild(sysColor(el("div", "crumbs", "\u2026 " + (cc.sys[sy].length - 2) + " more in " + CONC.systems[sy]), sy));
      });
      cs2.appendChild(rows);
      const open = el("button", "conc-open", "open in the Concordance \u2192");
      open.type = "button";
      open.addEventListener("click", async () => {
        await GOTO.activate(GOTO.entries.concordance);
        if (VIEW && VIEW.pickConcept) VIEW.pickConcept(cc.k);
      });
      cs2.appendChild(open);
      card.appendChild(cs2);
    }

    let s = el("div", "sect");
    s.appendChild(el("div", "note-h", "Epistemic mode"));
    s.appendChild(el("p", "sect-p", sel.mode));
    card.appendChild(s);

    if (links.length) {
      s = el("div", "sect");
      s.appendChild(el("div", "note-h", "Cross-links — dimension, then destination"));
      const ls = el("div", "links");
      links.forEach((l) => {
        const b = el("button", "link");
        b.type = "button";
        b.appendChild(el("span", "d", l[1]));
        b.appendChild(el("span", "a", "→ " + l[0]));
        b.addEventListener("click", () => pick(l[0]));
        ls.appendChild(b);
      });
      s.appendChild(ls);
      card.appendChild(s);
    }

    if (sel.sub && sel.sub.length) {
      s = el("div", "sect");
      s.appendChild(el("div", "note-h", "Subfields"));
      const subs = el("div", "sibs");
      sel.sub.forEach((x) => {
        const b = el("button", "sib", x);
        b.type = "button";
        b.addEventListener("click", () => pick(x));
        subs.appendChild(b);
      });
      s.appendChild(subs);
      card.appendChild(s);
    }

    s = el("div", "sect");
    s.appendChild(el("div", "note-h", sel.parent ? "Neighbours under " + sel.parent : "Neighbours in " + sel.group));
    const sibs = el("div", "sibs");
    sel.siblings.filter((x) => x !== sel.n).slice(0, 12).forEach((x) => {
      const b = el("button", "sib", x);
      b.type = "button";
      b.addEventListener("click", () => pick(x));
      sibs.appendChild(b);
    });
    s.appendChild(sibs);
    card.appendChild(s);
    aside.appendChild(card);
  }

  // ---- update pass ----
  let total = 0;
  function update() {
    const sel = state.sel;
    const linked = {};
    if (sel && IDX[sel] && IDX[sel].meta && IDX[sel].meta.x) IDX[sel].meta.x.forEach((l) => { linked[l[0]] = 1; });
    let shown = 0;
    Object.keys(chips).forEach((name) => {
      const e = IDX[name];
      const ok = matches(name, e.meta, e.group);
      if (ok) shown++;
      const c = chips[name];
      c.classList.toggle("dim", !ok);
      c.classList.toggle("sel", name === sel);
      c.classList.toggle("linked", !!linked[name]);
    });
    $("status").textContent = !state.q.trim() ? "" : shown + " of " + total + " fields match";
    $("toggleLinks").className = "btn " + (state.links ? "btn-primary" : "btn-secondary");
    $("toggleDensity").textContent = state.density === "compact" ? "Comfortable" : "Compact";
    document.body.classList.toggle("compact", state.density === "compact");
    syncTree(sel);
    renderPanel();
    requestAnimationFrame(drawLinks);
  }

  total = buildGrid();
  buildTree();

  const h = decodeURIComponent(location.hash.replace(/^#/, ""));
  if (h && IDX[h]) state.sel = h;
  update();

  function locate(name) {
    if (IDX[name]) { pick(name); return; }
    const t = headByName[name] || sections[name];
    if (t) t.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  VIEW = { state, chips, IDX, matches, pick, locate, update, drawLinks, total };
}


function loadConcordance(entry, data) {
  if (!CONC) indexConc(data);
  ["grid", "tree", "linkLayer"].forEach((id) => { $(id).innerHTML = ""; });
  $("float").hidden = true;
  $("status").textContent = "";
  document.body.classList.remove("phil", "phil-sel", "phil-noedge");
  document.body.classList.add("conc");
  $("nFields").textContent = data.stats.concepts.toLocaleString();
  $("nGroups").textContent = data.stats.placements.toLocaleString();
  $("nLinks").textContent = data.stats.battlegrounds;
  $("lFields").textContent = "shared concepts"; $("lGroups").textContent = "placements"; $("lLinks").textContent = "battlegrounds";
  $("q").placeholder = "Search concepts\u2026";

  const state = { sel: null, q: "", minClaims: 2, sysReq: new Set() };
  const chips = {};   // display name -> sidebar item (reused by the Enter-cycle control)
  const IDX = {};     // display name -> {n, meta, group, c}
  const byKey = {};   // concept key -> display name
  data.concepts.forEach((c) => {
    let n = c.n;
    while (IDX[n]) n += "\u2009";  // hair-space suffix on the rare display-name collision
    IDX[n] = { n: n, meta: null, group: "", c: c };
    byKey[c.k] = n;
  });

  function matches(name) {
    const e = IDX[name], q = state.q.trim().toLowerCase();
    if (Object.keys(e.c.sys).length < state.minClaims) return false;
    for (const s of state.sysReq) if (!e.c.sys[s]) return false;
    if (!q) return true;
    if (name.toLowerCase().indexOf(q) >= 0) return true;
    return Object.values(e.c.sys).some((v) => v.some((p) => p.n.toLowerCase().indexOf(q) >= 0));
  }

  function pick(name) {
    state.sel = state.sel === name ? null : name;
    if (state.sel) history.replaceState(null, "", "#c/" + encodeURIComponent(IDX[state.sel].c.k));
    else history.replaceState(null, "", location.pathname + location.search);
    renderMain();
    update();
  }
  const pickConcept = (k) => { if (byKey[k] && state.sel !== byKey[k]) pick(byKey[k]); };

  // a placement leaf jumps to its own dataset tab with the field selected
  function jumpTo(sy, name) {
    const entryFor = GOTO.entries[sy === "knowledge" ? "map" : sy];
    if (!entryFor) return;
    GOTO.activate(entryFor).then(() => {
      if (VIEW && VIEW.locate) VIEW.locate(name);
    });
  }

  function crumb(p, sy, compactLeafJump) {
    const line = sysColor(el("div", "crumbs"), sy);
    p.path.forEach((seg, i) => {
      if (i) line.appendChild(el("span", "sep", "\u203a"));
      if (i === p.path.length - 1 && compactLeafJump) {
        const b = el("button", "leaf", seg);
        b.type = "button";
        b.title = "open in the " + CONC.systems[sy] + " tab";
        b.addEventListener("click", () => jumpTo(sy, p.n));
        line.appendChild(b);
      } else {
        line.appendChild(el("span", i === p.path.length - 1 ? "leaf" : null, seg));
      }
    });
    if (p.url) {
      const a = el("a", "ext", "\u2197");
      a.href = p.url; a.target = "_blank"; a.rel = "noopener";
      line.appendChild(a);
    }
    return line;
  }

  function renderMain() {
    const grid = $("grid");
    grid.innerHTML = "";
    const wrap = el("div", "conc-main");
    const c = state.sel ? IDX[state.sel].c : null;

    if (!c) {
      wrap.appendChild(el("p", "lede",
        "Seven classification systems try to file all of knowledge: this map, arXiv, PhilPapers, SSRN, " +
        "the MSC, the ACM CCS and the JEL codes. They do not agree. This is the join: every concept " +
        "claimed by two or more of them, with the full path each system files it under. Where a " +
        "discipline puts a concept tells you what it thinks the concept is."));
      wrap.appendChild(el("h2", null, "Battlegrounds"));
      wrap.appendChild(el("p", "sub", "concepts claimed by four or more of the seven systems"));
      const bg = el("div", "bg-grid");
      data.concepts.filter((x) => Object.keys(x.sys).length >= 4).forEach((x) => {
        const card = el("button", "bg-card");
        card.type = "button";
        card.appendChild(el("span", "nm", x.n));
        const dots = el("span", "dots");
        CONC_SYSTEMS.forEach((s) => { if (x.sys[s]) dots.appendChild(sysColor(el("span", "dot"), s)); });
        card.appendChild(dots);
        card.addEventListener("click", () => pickConcept(x.k));
        bg.appendChild(card);
      });
      wrap.appendChild(bg);

      wrap.appendChild(el("h2", null, "How much do they overlap?"));
      wrap.appendChild(el("p", "sub", "concepts shared by each pair of systems"));
      const mwrap = el("div", "matrix-wrap");
      const table = el("table", "matrix");
      const thead = el("thead"), hr = el("tr");
      hr.appendChild(el("th"));
      CONC_SYSTEMS.forEach((s) => hr.appendChild(sysColor(el("th", null, data.systems[s]), s)));
      thead.appendChild(hr); table.appendChild(thead);
      const tbody = el("tbody");
      let max = 0;
      CONC_SYSTEMS.forEach((a) => CONC_SYSTEMS.forEach((b) => { if (a !== b) max = Math.max(max, data.matrix[a][b]); }));
      CONC_SYSTEMS.forEach((a) => {
        const tr = el("tr");
        tr.appendChild(sysColor(el("th", "rowh", data.systems[a]), a));
        CONC_SYSTEMS.forEach((b) => {
          const v = a === b ? null : data.matrix[a][b];
          const td = el("td", v ? "" : "z", v == null ? "\u00b7" : String(v));
          td.style.setProperty("--heat", v ? String(Math.round(4 + 26 * v / max)) : "0");
          tr.appendChild(td);
        });
        tbody.appendChild(tr);
      });
      table.appendChild(tbody);
      mwrap.appendChild(table);
      wrap.appendChild(mwrap);
      grid.appendChild(wrap);
      return;
    }

    const cv = el("div", "concept");
    const back = el("button", "back", "\u2190 all concepts");
    back.type = "button";
    back.addEventListener("click", () => pick(state.sel));
    cv.appendChild(back);

    const head = el("div", "c-head");
    head.appendChild(el("h2", null, c.n));
    head.appendChild(el("span", "c-claims", "claimed by " + Object.keys(c.sys).length + " of 7 systems"));
    if (c.status) head.appendChild(el("span", "status-tag", c.status));
    cv.appendChild(head);

    if (c.wiki) {
      const w = el("p", "c-wiki", c.wiki.d);
      const a = el("a", "wiki-link", " Wikipedia \u2197");
      a.href = c.wiki.u; a.target = "_blank"; a.rel = "noopener";
      w.appendChild(a);
      cv.appendChild(w);
    }
    if (c.note) {
      const n = el("div", "c-note");
      n.appendChild(el("div", "h", "editorial note, map of knowledge"));
      n.appendChild(el("div", null, c.note));
      cv.appendChild(n);
    }

    const cards = el("div", "sys-cards");
    CONC_SYSTEMS.forEach((s) => {
      if (!c.sys[s]) return;
      const entries = c.sys[s];
      const card = sysColor(el("div", "sys-card"), s);
      const name = el("div", "sys-name", data.systems[s]);
      if (entries.length > 1) name.appendChild(el("span", "cnt", entries.length + " placements"));
      card.appendChild(name);
      const pl = el("div", "placements");
      const cap = 5;
      entries.slice(0, cap).forEach((p) => pl.appendChild(crumb(p, s, true)));
      if (entries.length > cap) {
        const btn = el("button", "show-more", "show all " + entries.length + " placements");
        btn.type = "button";
        btn.addEventListener("click", () => { pl.textContent = ""; entries.forEach((p) => pl.appendChild(crumb(p, s, true))); });
        pl.appendChild(btn);
      }
      card.appendChild(pl);
      cards.appendChild(card);
    });
    cv.appendChild(cards);
    const absent = CONC_SYSTEMS.filter((s) => !c.sys[s]);
    if (absent.length) cv.appendChild(el("p", "absent", "absent from " + absent.map((s) => data.systems[s]).join(", ")));
    wrap.appendChild(cv);
    grid.appendChild(wrap);
    window.scrollTo(0, 0);
  }

  // ---- sidebar: filters + the full concept list, built once ----
  const tree = $("tree");
  const filters = el("div", "conc-filters");
  [2, 3, 4].forEach((n) => {
    const b = el("button", "cf" + (n === state.minClaims ? " active" : ""), n + "+");
    b.type = "button"; b.title = "claimed by at least " + n + " systems";
    b.addEventListener("click", () => {
      state.minClaims = n;
      filters.querySelectorAll(".cf").forEach((x) => x.classList.remove("active"));
      b.classList.add("active");
      update();
    });
    filters.appendChild(b);
  });
  CONC_SYSTEMS.forEach((s) => {
    const b = sysColor(el("button", "sf", data.systems[s]), s);
    b.type = "button"; b.title = "only concepts claimed by " + data.systems[s];
    b.addEventListener("click", () => {
      state.sysReq.has(s) ? state.sysReq.delete(s) : state.sysReq.add(s);
      b.classList.toggle("active");
      update();
    });
    filters.appendChild(b);
  });
  tree.appendChild(filters);
  Object.keys(IDX).forEach((name) => {
    const b = el("button", "c-item");
    b.type = "button";
    b.appendChild(el("span", "nm", name));
    const dots = el("span", "dots");
    CONC_SYSTEMS.forEach((s) => { if (IDX[name].c.sys[s]) dots.appendChild(sysColor(el("span", "dot"), s)); });
    b.appendChild(dots);
    b.addEventListener("click", () => pick(name));
    chips[name] = b;
    tree.appendChild(b);
  });

  function update() {
    let shown = 0;
    Object.keys(chips).forEach((name) => {
      const ok = matches(name);
      if (ok) shown++;
      chips[name].classList.toggle("hide", !ok);
      chips[name].classList.toggle("sel", name === state.sel);
    });
    $("status").textContent = shown === data.concepts.length ? "" : shown + " of " + data.concepts.length + " concepts";
    if (state.sel && chips[state.sel]) chips[state.sel].scrollIntoView({ block: "nearest" });
  }

  const h = decodeURIComponent(location.hash.replace(/^#/, ""));
  if (h.slice(0, 2) === "c/" && byKey[h.slice(2)]) state.sel = byKey[h.slice(2)];
  renderMain();
  update();

  VIEW = { state, chips, IDX, matches: (n) => matches(n), pick, pickConcept, update, drawLinks: () => {}, total: data.concepts.length };
}

async function boot() {
  const registry = await (await fetch("/static/data/datasets.json")).json();
  const houseEntry = registry.find((e) => e.house);

  // tab bar
  const tabs = $("tabs");
  const tabEls = {};
  async function activate(entry) {
    Object.keys(tabEls).forEach((id) => tabEls[id].classList.toggle("active", id === entry.id));
    if (FM_TRIGGER) FM_TRIGGER.classList.toggle("active", FM_IDS.indexOf(entry.id) >= 0);
    // clear the old dataset right away so the click has instant feedback
    ["grid", "tree", "linkLayer"].forEach((id) => { $(id).innerHTML = ""; });
    $("float").hidden = true;
    window.scrollTo(0, 0);
    const loading = $("loading");
    const fill = $("loadingFill");
    loading.hidden = false;
    fill.style.width = "0%";
    let data;
    try {
      const r = await fetch("/static/data/" + entry.file);
      if (!r.ok) throw new Error(r.status);
      const total = +r.headers.get("content-length") || 0;
      if (r.body && total) {
        const reader = r.body.getReader();
        const parts = [];
        let got = 0;
        for (;;) {
          const { done, value } = await reader.read();
          if (done) break;
          parts.push(value); got += value.length;
          fill.style.width = Math.min(97, Math.round(got / total * 100)) + "%";
        }
        const buf = new Uint8Array(got);
        let o = 0;
        parts.forEach((c) => { buf.set(c, o); o += c.length; });
        data = JSON.parse(new TextDecoder().decode(buf));
      } else {
        data = await r.json();
      }
    } catch (e) {
      loading.hidden = true;
      $("grid").innerHTML = "";
      $("tree").innerHTML = "";
      $("grid").appendChild(el("p", "branch-desc", "Dataset unavailable: " + entry.file));
      return;
    }
    fill.style.width = "100%";
    // keep the address bar honest: a field map owns a path, leaving one gives it back
    let where = location.pathname;
    if (entry.path) where = entry.path;
    else if (FM_PATHS.has(where) || where === "/concordance") where = entry.conc ? "/concordance" : "/";
    history.replaceState(null, "", where + location.search + (VIEW ? "" : location.hash));
    if (VIEW && VIEW.teardown) VIEW.teardown();
    $("fmStrip").hidden = !(houseEntry && entry.id === houseEntry.id);
    if (entry.kind === "timeline") VIEW = window.loadPhilosophy(entry, data, { $: $, el: el, GOTO: GOTO });
    else if (entry.conc) loadConcordance(entry, data);
    else loadDataset(entry, data);
    loading.hidden = true;
  }
  const concEntry = { id: "concordance", file: "concordance.json", conc: true };
  registry.forEach((entry) => {
    const b = el("button", "tab", entry.label);
    b.type = "button";
    b.addEventListener("click", () => activate(entry));
    tabEls[entry.id] = b;
    tabs.appendChild(b);
  });
  tabs.appendChild(el("span", "vsep"));
  {
    const b = el("button", "tab tab-conc", "\u22c8 Compare the systems");
    b.type = "button";
    b.title = "The Concordance: where each of the seven systems files the same concept";
    b.addEventListener("click", () => activate(concEntry));
    tabEls[concEntry.id] = b;
    tabs.appendChild(b);
  }
  registry.push(concEntry);

  // ---- field maps: one discipline, drawn its own way. A dropdown rather than
  // another tab, because these are not catalogues of the same shape. ----
  const fieldMaps = await fetch("/static/data/fieldmaps.json").then((r) => r.ok ? r.json() : []).catch(() => []);
  if (fieldMaps.length) {
    tabs.appendChild(el("span", "vsep"));
    const menu = el("div", "fm-menu");
    const trigger = el("button", "tab tab-fm");
    trigger.type = "button";
    trigger.setAttribute("aria-haspopup", "true");
    trigger.setAttribute("aria-expanded", "false");
    trigger.appendChild(el("span", "fm-glyph", "\u25F7"));
    trigger.appendChild(el("span", null, "Field maps"));
    trigger.appendChild(el("span", "fm-caret", "\u25BE"));
    trigger.title = "Maps of a single field, drawn in the shape that field actually has";
    const pop = el("div", "fm-pop");
    pop.hidden = true;
    fieldMaps.forEach((fm) => {
      const item = el("button", "fm-item");
      item.type = "button";
      const t = el("div", "fm-t");
      t.appendChild(el("span", "fm-i", fm.glyph || "\u25C6"));
      t.appendChild(el("span", "fm-n", fm.label));
      item.appendChild(t);
      item.title = fm.blurb || "";
      item.addEventListener("click", () => { close(); activate(fm); });
      pop.appendChild(item);
      tabEls[fm.id] = item;
      registry.push(fm);

      // the same map, again, as a card on the house view. The dropdown is easy
      // to miss and these are the best thing on the site.
      const card = el("button", "fm-card");
      card.type = "button";
      const ch = el("div", "fm-card-h");
      ch.appendChild(el("span", "fm-card-i", fm.glyph || "\u25C6"));
      ch.appendChild(el("span", "fm-card-n", fm.label));
      card.appendChild(ch);
      card.appendChild(el("p", "fm-card-b", fm.blurb || ""));
      card.addEventListener("click", () => activate(fm));
      $("fmCards").appendChild(card);
    });
    menu.appendChild(trigger);
    menu.appendChild(pop);
    tabs.appendChild(menu);

    const close = () => { pop.hidden = true; trigger.setAttribute("aria-expanded", "false"); menu.classList.remove("open"); };
    const open = () => { pop.hidden = false; trigger.setAttribute("aria-expanded", "true"); menu.classList.add("open"); };
    trigger.addEventListener("click", (e) => { e.stopPropagation(); pop.hidden ? open() : close(); });
    document.addEventListener("click", (e) => { if (!menu.contains(e.target)) close(); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });
    FM_TRIGGER = trigger;
    FM_IDS = fieldMaps.map((fm) => fm.id);
    fieldMaps.forEach((fm) => { if (fm.path) FM_PATHS.add(fm.path); });
  }

  GOTO.activate = activate;
  registry.forEach((entry) => { GOTO.entries[entry.id] = entry; });

  // the concordance index also feeds the per-field panel section on every tab
  const concReady = fetch("/static/data/concordance.json").then((r) => r.ok ? r.json() : null)
    .then((d) => { if (d && !CONC) { indexConc(d); if (VIEW && VIEW.state.sel) VIEW.update(); } }).catch(() => {});

  // Wikipedia sidecar (house dataset only); re-render panel when it lands
  fetch("/static/data/wiki.json").then((r) => r.ok ? r.json() : {})
    .then((w) => { WIKI = w; if (VIEW && VIEW.state.sel) VIEW.update(); }).catch(() => {});

  // ---- controls, bound once, acting on the current VIEW ----
  $("q").addEventListener("input", (e) => { if (!VIEW) return; VIEW.state.q = e.target.value; VIEW.update(); });

  // Enter cycles matches (looping); ArrowUp / Shift+Enter cycles backward.
  let cycle = { list: [], i: -1, q: "", view: null };
  $("q").addEventListener("keydown", (e) => {
    if (!VIEW) return;
    if (e.key !== "Enter" && e.key !== "ArrowDown" && e.key !== "ArrowUp") return;
    e.preventDefault();
    if (!VIEW.state.q.trim()) return;
    if (cycle.q !== VIEW.state.q || cycle.view !== VIEW) {
      cycle = { list: Object.keys(VIEW.chips).filter((n) => VIEW.matches(n, VIEW.IDX[n].meta, VIEW.IDX[n].group)), i: -1, q: VIEW.state.q, view: VIEW };
    }
    if (!cycle.list.length) return;
    const step = (e.key === "ArrowUp" || e.shiftKey) ? -1 : 1;
    cycle.i = (cycle.i + step + cycle.list.length) % cycle.list.length;
    const name = cycle.list[cycle.i];
    if (VIEW.state.sel !== name) VIEW.pick(name);
    else if (VIEW.chips[name]) VIEW.chips[name].scrollIntoView({ block: "center", behavior: "smooth" });
    $("status").textContent = (cycle.i + 1) + " / " + cycle.list.length + " matches";
  });
  $("toggleLinks").addEventListener("click", () => { if (!VIEW) return; VIEW.state.links = !VIEW.state.links; VIEW.update(); });
  $("toggleDensity").addEventListener("click", () => { if (!VIEW) return; VIEW.state.density = VIEW.state.density === "compact" ? "comfortable" : "compact"; VIEW.update(); });
  document.addEventListener("keydown", (e) => { if (VIEW && e.key === "Escape" && VIEW.state.sel) VIEW.pick(VIEW.state.sel); });
  window.addEventListener("resize", () => { if (VIEW) requestAnimationFrame(VIEW.drawLinks); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { if (VIEW) VIEW.drawLinks(); }).catch(() => {});

  const startHash = decodeURIComponent(location.hash.replace(/^#/, ""));
  const path = location.pathname.replace(/\/+$/, "") || "/";
  const wantsField = fieldMaps.find((fm) => fm.path === path)
    || (startHash.slice(0, 2) === "p/" ? fieldMaps[0] : null);
  const wantsConc = startHash.slice(0, 2) === "c/"
    || location.hostname.split(".")[0] === "map2"
    || path === "/concordance";
  await activate(wantsField || (wantsConc ? concEntry : (houseEntry || registry[0])));
}

boot().catch((e) => {
  const p = document.createElement("p");
  p.style.cssText = "margin:40px;font-size:14px";
  p.textContent = "Failed to load the dataset: " + e;
  document.body.appendChild(p);
});
