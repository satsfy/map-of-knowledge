/* The field maps: a chronological tech tree over one discipline.
   Time runs left to right on a piecewise scale, one lane per field, edges from
   a work to the works it read. Registered on window so app.js can dispatch to
   it the same way it dispatches to the Concordance. Owns nothing global except
   the DOM it is handed (#grid, #tree, #float) and the VIEW contract app.js
   binds its controls to: {state, chips, IDX, matches, pick, update, drawLinks}. */
"use strict";

(function () {

const NODE_GAP = 10;
// The lane column and the cards shrink on a phone, where 190px of names would
// eat half the screen. Recomputed whenever the layout is redone.
const metrics = () => window.innerWidth < 760
  ? { gutter: 112, nodeW: 138 }
  : { gutter: 190, nodeW: 158 };
let GUTTER = metrics().gutter;
let NODE_W = metrics().nodeW;
const LANE_PAD = 10;      // above a lane's first row
const LANE_TAIL = 8;      // below a lane's last row
const PLANE_TOP = 40;     // era labels live here

// Two heights for a work. Comfortable shows the author, compact drops to a
// single title line so that twice as many lanes fit on a screen.
const DENSITY = {
  comfortable: { h: 46, row: 52 },
  compact:     { h: 30, row: 34 },
};

const NS = "http://www.w3.org/2000/svg";
const svgEl = (tag, attrs) => {
  const e = document.createElementNS(NS, tag);
  Object.keys(attrs).forEach((k) => e.setAttribute(k, attrs[k]));
  return e;
};

function loadPhilosophy(entry, data, ctx) {
  const $ = ctx.$, el = ctx.el;
  ["grid", "tree", "linkLayer"].forEach((id) => { $(id).innerHTML = ""; });
  $("float").hidden = true;
  $("status").textContent = "";
  document.body.classList.remove("conc");
  document.body.classList.add("phil");
  $("nFields").textContent = data.meta.works.toLocaleString();
  $("nGroups").textContent = data.meta.edges.toLocaleString();
  $("nLinks").textContent = data.fields.length;
  $("lFields").textContent = "works"; $("lGroups").textContent = "lines of influence"; $("lLinks").textContent = "fields";
  $("q").placeholder = "Search titles, authors…";

  const WORKS = data.works;
  const BY_ID = {};
  WORKS.forEach((r) => { BY_ID[r.i] = r; });
  const FIELD = {};
  data.fields.forEach((f) => { FIELD[f.k] = f; });
  const ERA = {};
  data.eras.forEach((e) => { ERA[e.k] = e; });

  // who reads whom, the other way round
  WORKS.forEach((r) => { r.out = []; });
  WORKS.forEach((r) => r.inf.forEach((k) => { if (BY_ID[k]) BY_ID[k].out.push(r.i); }));

  // ---- the time scale ----
  // Piecewise px-per-year, so the Axial Age is legible without the twentieth
  // century becoming a wall. Cumulative offsets are computed once.
  const SEG = data.scale.map((s) => ({ a: s.a, b: s.b, px: s.px, x0: 0 }));
  let acc = 0;
  SEG.forEach((s) => { s.x0 = acc; acc += (s.b - s.a) * s.px; });
  const SPAN_W = Math.round(acc);
  let PLANE_W = SPAN_W + GUTTER + NODE_W + 60;
  function xOf(year) {
    for (let i = 0; i < SEG.length; i++) {
      const s = SEG[i];
      if (year < s.a) return s.x0;
      if (year < s.b) return s.x0 + (year - s.a) * s.px;
    }
    return acc;
  }

  const state = { sel: null, q: "", fields: new Set(), edges: true, density: "comfortable" };

  // ---- layout: a lane per field, greedy sub-row packing inside each lane ----
  // A work sits at its year; if that overlaps whatever is already on the row it
  // drops to the next one, so a lane is as tall as its busiest century needs.
  const POS = {};       // work id -> {x, y}
  const LANE = {};      // field key -> {top, h, rows}
  const LANES = [];
  let planeH = PLANE_TOP;
  let NODE_H = DENSITY.comfortable.h, ROW_H = DENSITY.comfortable.row;
  const LANE_WORKS = {};
  data.fields.forEach((f) => { LANE_WORKS[f.k] = WORKS.filter((r) => r.f[0] === f.k); });

  function layout() {
    const D = DENSITY[state.density], M = metrics();
    NODE_H = D.h; ROW_H = D.row;
    GUTTER = M.gutter; NODE_W = M.nodeW;
    PLANE_W = SPAN_W + GUTTER + NODE_W + 60;
    planeH = PLANE_TOP;
    LANES.length = 0;
    data.fields.forEach((f) => {
      const top = planeH;
      const rowEnd = [];
      LANE_WORKS[f.k].forEach((r) => {
        const x = Math.round(xOf(r.y) + GUTTER);
        let row = rowEnd.findIndex((e) => e <= x - NODE_GAP);
        if (row < 0) { row = rowEnd.length; rowEnd.push(0); }
        rowEnd[row] = x + NODE_W;
        POS[r.i] = { x: x, y: top + LANE_PAD + row * ROW_H };
      });
      const h = LANE_PAD + Math.max(1, rowEnd.length) * ROW_H + LANE_TAIL;
      const L = { k: f.k, n: f.n, d: f.d, c: f.c, top: top, h: h, rows: rowEnd.length };
      LANE[f.k] = L;
      LANES.push(L);
      planeH += h;
    });
  }
  layout();

  // ---- the plane ----
  const wrap = el("div", "philmap");

  const head = el("div", "phil-head");
  const tl = el("div", "tl");
  const tlEras = el("div", "tl-eras");
  const tlWin = el("div", "tl-win");
  tl.appendChild(tlEras);
  tl.appendChild(tlWin);
  head.appendChild(tl);
  const tlHint = el("div", "tl-hint");
  tlHint.appendChild(el("span", null, "the whole timeline — click or drag to jump"));
  const tlNow = el("span", "tl-now", "");
  tlHint.appendChild(tlNow);
  head.appendChild(tlHint);
  wrap.appendChild(head);

  const scroll = el("div", "phil-scroll");
  const plane = el("div", "phil-plane");
  plane.style.width = PLANE_W + "px";
  plane.style.height = (planeH + 20) + "px";
  scroll.appendChild(plane);
  wrap.appendChild(scroll);
  $("grid").appendChild(wrap);

  const eraBands = [];
  const laneBands = [];
  const laneTitles = [];

  // era bands and their labels
  data.eras.forEach((e, i) => {
    const x0 = xOf(Math.max(e.a, SEG[0].a)), x1 = xOf(e.b);
    const band = el("div", "era-band" + (i % 2 ? " alt" : ""));
    band.style.left = x0 + GUTTER + "px";
    band.style.width = Math.max(2, x1 - x0) + "px";
    plane.appendChild(band);
    eraBands.push(band);
    const lab = el("div", "era-lab");
    lab.style.left = x0 + GUTTER + 8 + "px";
    lab.appendChild(el("span", "en", e.n));
    lab.appendChild(el("span", "ey", yearLabel(e.a) + " to " + yearLabel(e.b)));
    lab.title = e.d;
    lab.addEventListener("click", () => jumpToYear(e.a));
    plane.appendChild(lab);
    ERA[e.k].x0 = x0; ERA[e.k].x1 = x1; ERA[e.k].lab = lab;
  });

  // lane bands, then the sticky lane titles that ride the horizontal scroll
  const gutter = el("div", "lane-gutter");
  gutter.style.width = GUTTER + "px";
  const gh = el("div", "gutter-head", data.meta.gutter || "field of philosophy");
  gh.style.height = PLANE_TOP + "px";
  gutter.appendChild(gh);
  gutter.style.height = (planeH + 20) + "px";
  LANES.forEach((L, i) => {
    const band = el("div", "lane-band" + (i % 2 ? " alt" : ""));
    band.style.width = PLANE_W + "px";
    plane.appendChild(band);
    laneBands.push(band);
    const t = el("button", "lane-title f-" + L.k);
    t.type = "button";
    t.appendChild(el("span", "dot"));
    const nm = el("span", "lnw");
    nm.appendChild(el("span", "ln", L.n));
    nm.appendChild(el("span", "lc", L.c + " works"));
    t.appendChild(nm);
    t.title = L.d;
    t.addEventListener("click", () => {
      state.fields.has(L.k) ? state.fields.delete(L.k) : state.fields.add(L.k);
      const ff = fchips.querySelector('.ff.f-' + L.k);
      if (ff) ff.classList.toggle("active");
      update();
    });
    gutter.appendChild(t);
    laneTitles.push(t);
  });
  plane.appendChild(gutter);

  // edges: every faint line is one path element, so 1000 of them cost nothing
  const edges = svgEl("svg", { class: "phil-edges", width: PLANE_W, height: planeH + 20 });
  const faint = svgEl("path", { class: "e-all", d: "" });
  const strong = svgEl("g", { class: "e-strong" });
  edges.appendChild(faint);
  edges.appendChild(strong);
  plane.appendChild(edges);

  // push the current layout into the DOM: plane, bands, gutter, every node
  function applyLayout() {
    const H = planeH + 20;
    plane.style.height = H + "px";
    plane.style.width = PLANE_W + "px";
    gutter.style.height = H + "px";
    gutter.style.width = GUTTER + "px";
    edges.setAttribute("height", H);
    edges.setAttribute("width", PLANE_W);
    eraBands.forEach((b) => { b.style.height = H + "px"; });
    eraBands.forEach((b, i) => {
      const e = data.eras[i];
      b.style.left = ERA[e.k].x0 + GUTTER + "px";
    });
    data.eras.forEach((e) => { ERA[e.k].lab.style.left = ERA[e.k].x0 + GUTTER + 8 + "px"; });
    LANES.forEach((L, i) => {
      laneBands[i].style.top = L.top + "px";
      laneBands[i].style.width = PLANE_W + "px";
      laneBands[i].style.height = L.h + "px";
      laneTitles[i].style.top = L.top + "px";
      laneTitles[i].style.height = L.h + "px";
    });
    WORKS.forEach((r) => {
      const p = POS[r.i], n = chips[r.i];
      if (!n) return;
      n.style.left = p.x + "px";
      n.style.top = p.y + "px";
      n.style.width = NODE_W + "px";
      n.style.height = NODE_H + "px";
    });
    let d = "";
    WORKS.forEach((r) => r.inf.forEach((k) => { d += curve(k, r.i); }));
    faint.setAttribute("d", d);
  }

  function curve(from, to) {
    const a = POS[from], b = POS[to];
    if (!a || !b) return "";
    const x1 = a.x + NODE_W, y1 = a.y + NODE_H / 2;
    const x2 = b.x, y2 = b.y + NODE_H / 2;
    const dx = Math.max(26, (x2 - x1) * 0.45);
    return "M" + x1 + " " + y1 + "C" + (x1 + dx) + " " + y1 + "," + (x2 - dx) + " " + y2 + "," + x2 + " " + y2;
  }

  // nodes
  const chips = {};   // work id -> node element (the VIEW contract calls these chips)
  const IDX = {};
  WORKS.forEach((r) => {
    const b = el("button", "pnode f-" + r.f[0]);
    b.type = "button";
    const meta = el("span", "pm");
    meta.appendChild(el("span", "py", r.d));
    meta.appendChild(el("span", "pa", r.a));
    r.f.slice(1, 3).forEach((f) => meta.appendChild(el("span", "pf f-" + f, "")));
    b.appendChild(meta);
    b.appendChild(el("span", "pt", r.t));
    b.title = r.t + "\n" + r.a + ", " + r.d + "\n\n" + r.why;
    b.addEventListener("click", () => pick(r.i));
    b.addEventListener("mouseenter", () => { if (!state.sel) hover(r.i); });
    b.addEventListener("mouseleave", () => { if (!state.sel) hover(null); });
    plane.appendChild(b);
    chips[r.i] = b;
    IDX[r.i] = { n: r.i, meta: null, group: "", w: r };
  });

  let laidOutAt = null;

  // ---- selection ----
  function ancestry(id, key, depth) {
    const seen = new Set();
    const walk = (k, d) => {
      if (d > depth) return;
      (BY_ID[k] ? BY_ID[k][key] : []).forEach((n) => {
        if (seen.has(n)) return;
        seen.add(n);
        walk(n, d + 1);
      });
    };
    walk(id, 1);
    return seen;
  }

  function pick(id) {
    state.sel = state.sel === id ? null : id;
    if (state.sel) history.replaceState(null, "", "#p/" + encodeURIComponent(state.sel));
    else history.replaceState(null, "", location.pathname + location.search);
    update();
    if (state.sel) centreOn(state.sel);
  }

  // A jump across five thousand years is a jump, not a journey: animate only
  // when the distance is short enough that the animation still orients you.
  function goTo(left, top) {
    const far = Math.abs(left - scroll.scrollLeft) > 2600
      || (top != null && Math.abs(top - scroll.scrollTop) > 1200);
    const opts = { left: Math.max(0, left), behavior: far ? "auto" : "smooth" };
    if (top != null) opts.top = Math.max(0, top);
    scroll.scrollTo(opts);
  }
  function centreOn(id) {
    const p = POS[id];
    if (!p) return;
    goTo(p.x - scroll.clientWidth / 2 + NODE_W / 2, p.y - scroll.clientHeight / 2 + NODE_H / 2);
  }
  function jumpToYear(year) {
    goTo(xOf(year) + GUTTER - 30, null);
  }

  function matches(id) {
    const r = BY_ID[id];
    if (state.fields.size && !r.f.some((f) => state.fields.has(f))) return false;
    if (state.tradition && r.tr !== state.tradition) return false;
    const q = state.q.trim().toLowerCase();
    if (!q) return true;
    return (r.t + " " + r.a + " " + r.d + " " + r.why).toLowerCase().indexOf(q) >= 0;
  }

  // ---- panel ----
  function renderPanel() {
    const aside = $("float");
    aside.innerHTML = "";
    const r = state.sel ? BY_ID[state.sel] : null;
    aside.hidden = !r;
    if (!r) return;
    const card = el("div", "card panel-sel phil-panel");

    const h = el("div", "panel-head");
    h.appendChild(el("span", "panel-code", r.d));
    h.appendChild(el("span", "panel-path", ERA[r.e].n));
    const close = el("button", "btn btn-ghost panel-close", "close");
    close.type = "button";
    close.addEventListener("click", () => pick(r.i));
    h.appendChild(close);
    card.appendChild(h);
    card.appendChild(el("h4", null, r.t));
    card.appendChild(el("div", "p-author", r.a + "  ·  " + data.traditions[r.tr]));

    const tags = el("div", "tags");
    r.f.forEach((f) => {
      const t = el("span", "tag tag-field f-" + f, FIELD[f].n);
      t.title = FIELD[f].d;
      tags.appendChild(t);
    });
    card.appendChild(tags);

    const why = el("div", "sect p-why");
    why.appendChild(el("div", "note-h", "Why it appeared when it did"));
    why.appendChild(el("p", "sect-p", r.why));
    card.appendChild(why);

    const listSect = (title, ids, cls) => {
      if (!ids.length) return;
      const s = el("div", "sect");
      s.appendChild(el("div", "note-h", title + "  ·  " + ids.length));
      const box = el("div", "sibs");
      const cap = 16;
      ids.slice(0, cap).forEach((k) => {
        const o = BY_ID[k];
        if (!o) return;
        const b = el("button", "sib " + cls, o.t);
        b.type = "button";
        b.title = o.a + ", " + o.d;
        b.addEventListener("click", () => pick(k));
        box.appendChild(b);
      });
      if (ids.length > cap) {
        const more = el("button", "show-more", "show the other " + (ids.length - cap));
        more.type = "button";
        more.addEventListener("click", () => {
          more.remove();
          ids.slice(cap).forEach((k) => {
            const o = BY_ID[k];
            if (!o) return;
            const b = el("button", "sib " + cls, o.t);
            b.type = "button";
            b.title = o.a + ", " + o.d;
            b.addEventListener("click", () => pick(k));
            box.appendChild(b);
          });
        });
        s.appendChild(box);
        s.appendChild(more);
        card.appendChild(s);
        return;
      }
      s.appendChild(box);
      card.appendChild(s);
    };
    listSect("Reads — what came before", r.inf, "s-in");
    listSect("Read by — what came after", r.out, "s-out");

    const es = el("div", "sect");
    es.appendChild(el("div", "note-h", ERA[r.e].n));
    es.appendChild(el("p", "sect-p", ERA[r.e].d));
    card.appendChild(es);

    const a = el("a", "wiki-link", "Look it up ↗");
    a.href = "https://en.wikipedia.org/wiki/Special:Search?search=" + encodeURIComponent(r.t + " " + r.a);
    a.target = "_blank"; a.rel = "noopener";
    card.appendChild(a);
    aside.appendChild(card);
  }

  // ---- update pass ----
  function update() {
    const sel = state.sel;
    const up = sel ? ancestry(sel, "inf", 3) : new Set();
    const down = sel ? ancestry(sel, "out", 2) : new Set();
    let shown = 0;
    WORKS.forEach((r) => {
      const ok = matches(r.i);
      if (ok) shown++;
      const c = chips[r.i];
      c.classList.toggle("dim", !ok);
      c.classList.toggle("sel", r.i === sel);
      c.classList.toggle("up", up.has(r.i));
      c.classList.toggle("down", down.has(r.i));
      c.classList.toggle("faded", !!sel && r.i !== sel && !up.has(r.i) && !down.has(r.i));
    });
    document.body.classList.toggle("phil-sel", !!sel);
    document.body.classList.toggle("phil-noedge", !state.edges);
    if (state.density !== laidOutAt) {
      laidOutAt = state.density;
      document.body.classList.toggle("compact", state.density === "compact");
      $("toggleDensity").textContent = state.density === "compact" ? "Comfortable" : "Compact";
      layout();
      applyLayout();
    }
    $("status").textContent = shown === WORKS.length ? "" : shown + " of " + WORKS.length + " works";
    Object.keys(listBtns).forEach((k) => {
      listBtns[k].classList.toggle("sel", k === sel);
      listBtns[k].classList.toggle("hide", !matches(k));
    });
    drawStrong(sel, up, down);
    renderPanel();
    if (sel && listBtns[sel]) listBtns[sel].scrollIntoView({ block: "nearest" });
  }

  function hover(id) {
    strong.textContent = "";
    document.body.classList.toggle("phil-sel", !!id);
    if (!id) return;
    const line = (from, to, cls) => {
      const d = curve(from, to);
      if (d) strong.appendChild(svgEl("path", { class: cls, d: d }));
    };
    BY_ID[id].inf.forEach((k) => line(k, id, "e-in"));
    BY_ID[id].out.forEach((k) => line(id, k, "e-out"));
  }

  function drawStrong(sel, up, down) {
    strong.textContent = "";
    if (!sel) return;
    const line = (from, to, cls) => {
      const d = curve(from, to);
      if (d) strong.appendChild(svgEl("path", { class: cls, d: d }));
    };
    const seen = new Set();
    const walkUp = (k, depth) => {
      if (depth > 3) return;
      (BY_ID[k] ? BY_ID[k].inf : []).forEach((n) => {
        const key = n + ">" + k;
        if (seen.has(key)) return;
        seen.add(key);
        line(n, k, depth === 1 ? "e-in" : "e-in far");
        walkUp(n, depth + 1);
      });
    };
    const walkDown = (k, depth) => {
      if (depth > 2) return;
      (BY_ID[k] ? BY_ID[k].out : []).forEach((n) => {
        const key = k + ">" + n;
        if (seen.has(key)) return;
        seen.add(key);
        line(k, n, depth === 1 ? "e-out" : "e-out far");
        walkDown(n, depth + 1);
      });
    };
    walkUp(sel, 1);
    walkDown(sel, 1);
  }

  // ---- the timeline bar across the top ----
  const tlSegs = {};
  data.eras.forEach((e, i) => {
    const seg = el("button", "tl-era" + (i % 2 ? " alt" : ""));
    seg.type = "button";
    seg.style.left = (ERA[e.k].x0 / SPAN_W * 100) + "%";
    seg.style.width = ((ERA[e.k].x1 - ERA[e.k].x0) / SPAN_W * 100) + "%";
    seg.appendChild(el("span", "tn", e.n));
    seg.appendChild(el("span", "ty", yearLabel(e.a)));
    seg.title = e.n + ", " + yearLabel(e.a) + " to " + yearLabel(e.b) + ". " + e.d;
    seg.addEventListener("click", (ev) => { ev.stopPropagation(); jumpToYear(e.a); });
    tlEras.appendChild(seg);
    tlSegs[e.k] = seg;
  });

  function scrollToFraction(f) {
    const target = GUTTER + f * SPAN_W - scroll.clientWidth / 2;
    scroll.scrollLeft = Math.max(0, Math.min(PLANE_W - scroll.clientWidth, target));
  }
  function tlFraction(ev) {
    const r = tl.getBoundingClientRect();
    return Math.max(0, Math.min(1, (ev.clientX - r.left) / r.width));
  }
  let dragging = false;
  tl.addEventListener("pointerdown", (ev) => {
    dragging = true;
    tl.setPointerCapture(ev.pointerId);
    scrollToFraction(tlFraction(ev));
  });
  tl.addEventListener("pointermove", (ev) => { if (dragging) scrollToFraction(tlFraction(ev)); });
  tl.addEventListener("pointerup", (ev) => { dragging = false; tl.releasePointerCapture(ev.pointerId); });
  tl.addEventListener("pointercancel", () => { dragging = false; });

  function yearAt(px) {
    const x = px - GUTTER;
    for (let i = 0; i < SEG.length; i++) {
      const s = SEG[i], w = (s.b - s.a) * s.px;
      if (x < s.x0 + w || i === SEG.length - 1) return Math.round(s.a + (x - s.x0) / s.px);
    }
    return SEG[SEG.length - 1].b;
  }

  let ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      ticking = false;
      const sx = scroll.scrollLeft;
      plane.style.setProperty("--sx", sx + "px");
      const f0 = (sx - GUTTER) / SPAN_W, f1 = (sx - GUTTER + scroll.clientWidth) / SPAN_W;
      tlWin.style.left = Math.max(0, f0 * 100) + "%";
      tlWin.style.width = Math.max(0.6, Math.min(100, (f1 - Math.max(0, f0)) * 100)) + "%";
      tlNow.textContent = yearLabel(yearAt(sx)) + " – " + yearLabel(yearAt(sx + scroll.clientWidth));
      const mid = yearAt(sx + scroll.clientWidth / 2);
      data.eras.forEach((e) => {
        tlSegs[e.k].classList.toggle("here", mid >= e.a && mid < e.b);
        // the era name follows you across its own band and stops at its edge
        const E = ERA[e.k];
        const slack = Math.max(0, (E.x1 - E.x0) - 200);
        E.lab.style.transform = "translateX(" + Math.max(0, Math.min(slack, sx - E.x0)) + "px)";
      });
    });
  }
  scroll.addEventListener("scroll", onScroll, { passive: true });

  // ---- sidebar: field filters, eras, and the whole list ----
  const listBtns = {};
  const tree = $("tree");
  const fbox = el("div", "phil-filters");
  fbox.appendChild(el("div", "note-h", "Fields"));
  const fchips = el("div", "ffs");
  data.fields.forEach((f) => {
    const b = el("button", "ff f-" + f.k);
    b.type = "button";
    b.title = f.d;
    b.appendChild(el("span", "dot"));
    b.appendChild(el("span", null, f.n));
    b.appendChild(el("span", "n", f.c));
    b.addEventListener("click", () => {
      state.fields.has(f.k) ? state.fields.delete(f.k) : state.fields.add(f.k);
      b.classList.toggle("active");
      update();
    });
    fchips.appendChild(b);
  });
  fbox.appendChild(fchips);
  const edgeBtn = el("button", "ff wide active", "Show all lines of influence");
  edgeBtn.type = "button";
  edgeBtn.addEventListener("click", () => {
    state.edges = !state.edges;
    edgeBtn.classList.toggle("active", state.edges);
    update();
  });
  fbox.appendChild(edgeBtn);
  tree.appendChild(fbox);

  const ebox = el("div", "phil-eras");
  ebox.appendChild(el("div", "note-h", "Jump to an era"));
  data.eras.forEach((e) => {
    const n = WORKS.filter((r) => r.e === e.k).length;
    const b = el("button", "eb");
    b.type = "button";
    b.title = e.d;
    b.appendChild(el("span", "en", e.n));
    b.appendChild(el("span", "ey", yearLabel(e.a)));
    b.appendChild(el("span", "n", n));
    b.addEventListener("click", () => jumpToYear(e.a));
    ebox.appendChild(b);
  });
  tree.appendChild(ebox);

  const lbox = el("div", "phil-list");
  lbox.appendChild(el("div", "note-h", "Every work, in order"));
  let lastEra = null;
  WORKS.forEach((r) => {
    if (r.e !== lastEra) { lastEra = r.e; lbox.appendChild(el("div", "l-era", ERA[r.e].n)); }
    const b = el("button", "l-item");
    b.type = "button";
    b.appendChild(el("span", "ly", r.d));
    b.appendChild(el("span", "lt", r.t));
    b.appendChild(el("span", "la", r.a));
    b.addEventListener("click", () => pick(r.i));
    lbox.appendChild(b);
    listBtns[r.i] = b;
  });
  tree.appendChild(lbox);

  // ---- fit the pane to the window, always ----
  // the map owns whatever is left of the window under the topbar, so the page
  // itself never scrolls and both scrollbars belong to the plane
  function fit() {
    const top = wrap.getBoundingClientRect().top - document.body.getBoundingClientRect().top;
    wrap.style.height = Math.max(340, window.innerHeight - top - 2) + "px";
    if (metrics().gutter !== GUTTER) { layout(); applyLayout(); }
    onScroll();
  }
  fit();
  window.addEventListener("resize", fit);

  applyLayout();

  // ---- open where the URL asked ----
  const hash = decodeURIComponent(location.hash.replace(/^#/, ""));
  if (hash.slice(0, 2) === "p/" && BY_ID[hash.slice(2)]) state.sel = hash.slice(2);
  update();
  if (state.sel) {
    const p = POS[state.sel];
    scroll.scrollLeft = Math.max(0, p.x - scroll.clientWidth / 2);
    scroll.scrollTop = Math.max(0, p.y - 200);
  } else {
    // open on the oldest thing there is rather than on empty millennia
    scroll.scrollLeft = Math.max(0, xOf(WORKS[0].y) + GUTTER - 240);
  }
  onScroll();

  return {
    state: state, chips: chips, IDX: IDX,
    matches: (n) => matches(n),
    pick: pick,
    locate: (n) => { if (BY_ID[n]) pick(n); },
    update: update,
    drawLinks: () => { fit(); },
    total: WORKS.length,
    teardown: () => { window.removeEventListener("resize", fit); }
  };
}

function yearLabel(y) {
  return y < 0 ? Math.abs(y) + " BC" : String(y);
}

window.loadPhilosophy = loadPhilosophy;

})();
