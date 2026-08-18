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

function loadDataset(entry, DATA) {
  // ---- reset the DOM the previous dataset rendered into ----
  ["grid", "tree", "linkLayer"].forEach((id) => { $(id).innerHTML = ""; });
  $("float").hidden = true;
  $("status").textContent = "";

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
          s.appendChild(dh);
        }
        const groups = el("div", "groups");
        dv.g.forEach((g) => {
          nGroups++;
          const gd = el("div", "group");
          groupEls[b.code + "/" + (dv.n || "") + "/" + g[0]] = gd;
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

  VIEW = { state, chips, IDX, matches, pick, update, drawLinks, total };
}

async function boot() {
  const registry = await (await fetch("/static/data/datasets.json")).json();
  const houseEntry = registry.find((e) => e.house);

  // tab bar
  const tabs = $("tabs");
  const tabEls = {};
  async function activate(entry) {
    Object.keys(tabEls).forEach((id) => tabEls[id].classList.toggle("active", id === entry.id));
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
    history.replaceState(null, "", location.pathname + location.search + (VIEW ? "" : location.hash));
    loadDataset(entry, data);
    loading.hidden = true;
  }
  registry.forEach((entry) => {
    const b = el("button", "tab", entry.label);
    b.type = "button";
    b.addEventListener("click", () => activate(entry));
    tabEls[entry.id] = b;
    tabs.appendChild(b);
  });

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

  await activate(houseEntry || registry[0]);
}

boot().catch((e) => {
  const p = document.createElement("p");
  p.style.cssText = "margin:40px;font-size:14px";
  p.textContent = "Failed to load the dataset: " + e;
  document.body.appendChild(p);
});
