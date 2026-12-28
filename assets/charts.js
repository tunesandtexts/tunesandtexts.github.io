/* Tunes and Texts — charts. Drawn in the browser from the loaded site-data (window.TT, set by app.js)
   and site-data/viz.json (build/viz/viz_data.py). D3 is loaded only when a chart page is opened. */
(function () {
  'use strict';

  var LMERGE = { nn: 'no' };
  var LCOL = ['de', 'la', 'da', 'no', 'sv', 'fi', 'en', 'cs', 'sk', 'pl', 'es', 'is'];
  function L(l) { return LMERGE[l] || l; }
  function lname(l) { return l === 'no' ? 'Norwegian' : (window.TT.LANGS[l] || l); }
  function lcol(l) { return 'var(--lc-' + (LCOL.indexOf(l) >= 0 ? l : 'other') + ')'; }

  var scripts = {};
  function loadScript(src) {
    if (!scripts[src]) scripts[src] = new Promise(function (ok, bad) {
      var s = document.createElement('script');
      s.src = src; s.onload = ok; s.onerror = function () { bad(new Error('Could not load ' + src)); };
      document.head.appendChild(s);
    });
    return scripts[src];
  }
  function d3ready() {
    return loadScript('assets/vendor/d3.min.js').then(function () { return loadScript('assets/vendor/d3-sankey.min.js'); });
  }
  var vizP = null;
  function viz() { if (!vizP) vizP = window.TT.getJSON('viz.json'); return vizP; }
  var euP = null;
  function europe() { if (!euP) euP = fetch('assets/vendor/europe.json').then(function (r) { return r.json(); }); return euP; }

  function usable(t) { return t && !window.TT.hasFlag(t, 'nd') && !window.TT.flagVal(t, 'dup:'); }
  function svgEl(w, h, label) {
    return '<svg viewBox="0 0 ' + w + ' ' + h + '" width="100%" role="group" aria-label="' + window.TT.esc(label) + '">';
  }

  // ------------------------------------------------------------------ page
  var SECTIONS = [
    ['flow', 'How hymns moved between languages'],
    ['network', 'Who translated whom'],
    ['grid', 'Translation coverage by German author'],
    ['map', 'Where the tunes were first printed'],
    ['meters', 'Meter landscape'],
    ['books', 'Which hymnals share which hymns'],
    ['printed', 'Most printed hymns']
  ];
  function page() {
    var TT = window.TT, esc = TT.esc;
    TT.setTitle('Charts');
    TT.view('<h1>Charts</h1><p class="lede">The index drawn as pictures. Everything here is counted from the same data as the rest of the site (' +
      esc(TT.S.meta.base || '') + '), so a link marked probable or check counts like a confirmed one. Each tune page also has a chart of its life in print, and each hymn page a timeline of when its family reached each language and a strip of the hymnals that print it.</p>' +
      '<nav class="chart-toc" aria-label="Charts on this page">' + SECTIONS.map(function (s) { return '<a href="#charts" data-go="ch-' + s[0] + '">' + esc(s[1]) + '</a>'; }).join('') + '</nav>' +
      SECTIONS.map(function (s) {
        return '<section class="section chart-sec" id="ch-' + s[0] + '"><h2>' + esc(s[1]) + '</h2><div class="chart-body" id="cb-' + s[0] + '"><p class="muted">Drawing…</p></div></section>';
      }).join(''));
    document.querySelectorAll('.chart-toc a').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); var el = document.getElementById(a.getAttribute('data-go')); if (el) el.scrollIntoView({ behavior: 'smooth' }); });
    });
    d3ready().then(function () {
      var jobs = [drawFlow, drawNetwork, drawGrid, drawMap, drawMeters, drawBooks, drawPrinted];
      jobs.forEach(function (f, i) {
        var el = document.getElementById('cb-' + SECTIONS[i][0]);
        try { var r = f(el); if (r && r.catch) r.catch(function (e) { fail(el, e); }); } catch (e) { fail(el, e); }
      });
    }).catch(function (e) {
      SECTIONS.forEach(function (s) { fail(document.getElementById('cb-' + s[0]), e); });
    });
  }
  function fail(el, e) { if (el) el.innerHTML = '<p class="muted">This chart could not be drawn (' + window.TT.esc(e.message || e) + ').</p>'; }

  // ------------------------------------------------------------------ 1. language flow
  function flowEdges() {
    var TT = window.TT, E = {}, orig = {};
    TT.S.tlist.forEach(function (t) {
      if (!usable(t)) return;
      var p = t[5] && TT.T(t[5]);
      var b = L(t[1]);
      if (!p) { if ((TT.S.kids[t[0]] || []).length) orig[b] = (orig[b] || 0) + 1; return; }
      var a = L(p[1]);
      if (a === b) return;
      E[a + '>' + b] = (E[a + '>' + b] || 0) + 1;
    });
    return { edges: Object.keys(E).map(function (k) { var x = k.split('>'); return [x[0], x[1], E[k]]; }).sort(function (x, y) { return y[2] - x[2]; }), orig: orig };
  }
  function acyclic(edges, min) {
    var keep = [], drop = [], adj = {};
    function reach(a, b) {
      var st = [a], seen = {};
      while (st.length) { var x = st.pop(); if (x === b) return true; if (seen[x]) continue; seen[x] = 1; (adj[x] || []).forEach(function (y) { st.push(y); }); }
      return false;
    }
    edges.forEach(function (e) {
      if (e[2] < min || reach(e[1], e[0])) { drop.push(e); return; }
      keep.push(e); (adj[e[0]] = adj[e[0]] || []).push(e[1]);
    });
    return { keep: keep, drop: drop };
  }
  function drawFlow(el) {
    var TT = window.TT, esc = TT.esc, fmt = TT.fmt;
    var F = flowEdges(), A = acyclic(F.edges, 5);
    var big = A.keep[0];
    el.innerHTML = '<p class="lede">Each band is a set of texts translated from one language into another, following the “translated from” link of every text. Chains count once per step: a German hymn that reached English through Danish adds to German → Danish and to Danish → English.</p>' +
      '<label class="chart-opt"><input type="checkbox" id="fl-big" checked> Include ' + esc(lname(big[0])) + ' → ' + esc(lname(big[1])) + ' (' + fmt(big[2]) + ')</label>' +
      '<div id="fl-svg" class="chart-frame"></div><p class="chart-tip" id="fl-tip" aria-live="polite">Hover or tap a band for its count.</p>' +
      '<p class="muted small">Originals with at least one translation recorded: ' + Object.keys(F.orig).sort(function (a, b) { return F.orig[b] - F.orig[a]; }).map(function (l) { return esc(lname(l)) + ' ' + fmt(F.orig[l]); }).join(' · ') + '.' +
      (A.drop.length ? ' Not drawn (fewer than 5 texts, or flowing back against a larger flow): ' + A.drop.map(function (e) { return esc(lname(e[0])) + ' → ' + esc(lname(e[1])) + ' ' + e[2]; }).join(', ') + '.' : '') + '</p>';
    function draw() {
      var links = A.keep.filter(function (e) { return $('#fl-big').checked || e !== big; });
      var names = [];
      links.forEach(function (e) { [e[0], e[1]].forEach(function (n) { if (names.indexOf(n) < 0) names.push(n); }); });
      var W = 760, H = $('#fl-big').checked ? 520 : 440;
      var g = d3.sankey().nodeId(function (d) { return d.name; }).nodeWidth(12).nodePadding(16).nodeSort(null)
        .extent([[2, 8], [W - 150, H - 8]])({ nodes: names.map(function (n) { return { name: n }; }), links: links.map(function (e) { return { source: e[0], target: e[1], value: e[2] }; }) });
      var box = d3.select('#fl-svg'); box.selectAll('*').remove();
      var svg = box.append('svg').attr('viewBox', '0 0 ' + W + ' ' + H).attr('width', '100%').attr('role', 'group')
        .attr('aria-label', 'Flow of translated hymns between languages: ' + links.map(function (e) { return lname(e[0]) + ' to ' + lname(e[1]) + ' ' + e[2]; }).join('; '));
      svg.append('g').attr('fill', 'none').selectAll('path').data(g.links).join('path')
        .attr('d', d3.sankeyLinkHorizontal()).style('stroke', function (d) { return lcol(d.source.name); }).attr('stroke-opacity', 0.38)
        .attr('stroke-width', function (d) { return Math.max(1.5, d.width); }).attr('tabindex', 0)
        .on('mouseenter focus', function (e, d) { d3.select(this).attr('stroke-opacity', 0.75); tip(d); })
        .on('mouseleave blur', function () { d3.select(this).attr('stroke-opacity', 0.38); })
        .append('title').text(function (d) { return lname(d.source.name) + ' → ' + lname(d.target.name) + ': ' + fmt(d.value); });
      svg.append('g').selectAll('rect').data(g.nodes).join('rect')
        .attr('x', function (d) { return d.x0; }).attr('y', function (d) { return d.y0; }).attr('rx', 2)
        .attr('width', function (d) { return d.x1 - d.x0; }).attr('height', function (d) { return Math.max(2, d.y1 - d.y0); })
        .style('fill', function (d) { return lcol(d.name); });
      var tx = svg.append('g').selectAll('text').data(g.nodes).join('text').attr('class', 'ch-lbl')
        .attr('x', function (d) { return d.x1 + 6; }).attr('y', function (d) { return (d.y0 + d.y1) / 2; }).attr('dominant-baseline', 'central');
      tx.append('tspan').text(function (d) { return lname(d.name); });
      tx.append('tspan').attr('class', 'ch-num').attr('dx', 5).text(function (d) { return fmt(d.value); });
    }
    function tip(d) { $('#fl-tip').textContent = lname(d.source.name) + ' → ' + lname(d.target.name) + ': ' + fmt(d.value) + ' texts'; }
    $('#fl-big').addEventListener('change', draw);
    draw();
  }

  // ------------------------------------------------------------------ 2. translator network
  function drawNetwork(el) {
    var TT = window.TT, S = TT.S, esc = TT.esc, fmt = TT.fmt;
    var langs = {};
    S.tlist.forEach(function (t) { if (usable(t) && t[5] && TT.T(t[5])) langs[L(t[1])] = 1; });
    var opts = Object.keys(langs).sort(function (a, b) { return TT.LORDER.indexOf(a) - TT.LORDER.indexOf(b); });
    el.innerHTML = '<p class="lede">Writers of originals linked to the people who translated them. A line joins two people when one translated at least one text the other wrote; thicker lines mean more texts. Circle size is the number of such texts. Click a name to open the person.</p>' +
      '<div class="chart-opts"><label class="chart-opt">Translations into <select id="nw-lang"><option value="">all languages</option>' +
      opts.map(function (l) { return '<option value="' + l + '">' + esc(lname(l)) + '</option>'; }).join('') + '</select></label>' +
      '<label class="chart-opt">People shown <select id="nw-n"><option>40</option><option selected>70</option><option>120</option></select></label></div>' +
      '<div id="nw-svg" class="chart-frame"></div><p class="chart-tip" id="nw-tip" aria-live="polite">Hover or tap a circle.</p>' +
      '<div class="chart-legend" id="nw-leg"></div>' +
      '<p class="muted small">Only people in the author index are counted, so unnamed or uncredited translators are missing.</p>';
    function build(lang, N) {
      var w = {}, out = {}, inn = {}, tl = {};
      S.tlist.forEach(function (t) {
        if (!usable(t) || !t[5]) return;
        var p = TT.T(t[5]); if (!p) return;
        var lt = L(t[1]); if (lang && lt !== lang) return;
        var A = S.pByText[p[0]] || [], B = (S.pByText[t[0]] || []).filter(function (x) { return A.indexOf(x) < 0; });
        A.forEach(function (a) {
          B.forEach(function (b) {
            var k = a.slug + '|' + b.slug;
            w[k] = (w[k] || 0) + 1;
            out[a.slug] = (out[a.slug] || 0) + 1; inn[b.slug] = (inn[b.slug] || 0) + 1;
            tl[b.slug] = tl[b.slug] || {}; tl[b.slug][lt] = (tl[b.slug][lt] || 0) + 1;
          });
        });
      });
      var tot = {};
      Object.keys(out).forEach(function (s) { tot[s] = (tot[s] || 0) + out[s]; });
      Object.keys(inn).forEach(function (s) { tot[s] = (tot[s] || 0) + inn[s]; });
      var top = Object.keys(tot).sort(function (a, b) { return tot[b] - tot[a]; }).slice(0, N), keep = {};
      top.forEach(function (s) { keep[s] = 1; });
      var links = Object.keys(w).map(function (k) { var x = k.split('|'); return { source: x[0], target: x[1], w: w[k] }; })
        .filter(function (l) { return keep[l.source] && keep[l.target]; });
      var linked = {};
      links.forEach(function (l) { linked[l.source] = linked[l.target] = 1; });
      var nodes = top.filter(function (s) { return linked[s]; }).map(function (s) {
        var o = out[s] || 0, i = inn[s] || 0, col = 'de';
        if (i > o) { var m = tl[s], best = null; Object.keys(m).forEach(function (l) { if (!best || m[l] > m[best]) best = l; }); col = best; }
        return { id: s, p: S.pBySlug[s], v: tot[s], out: o, inn: i, col: col, author: o >= i };
      });
      return { nodes: nodes, links: links };
    }
    function draw() {
      var G = build($('#nw-lang').value, +$('#nw-n').value);
      var W = 760, H = 620, box = d3.select('#nw-svg'); box.selectAll('*').remove();
      if (!G.nodes.length) { box.append('p').attr('class', 'muted').text('No credited translations into this language.'); return; }
      var seenL = {}; G.nodes.forEach(function (d) { if (!d.author) seenL[d.col] = 1; });
      $('#nw-leg').innerHTML = '<span><i class="sw" style="background:var(--lc-de)"></i>wrote the originals</span>' + Object.keys(seenL).map(function (l) {
        return '<span><i class="sw" style="background:' + lcol(l) + '"></i>translated into ' + esc(lname(l)) + '</span>'; }).join('');
      var r = d3.scaleSqrt().domain([1, d3.max(G.nodes, function (d) { return d.v; })]).range([3, 26]);
      var sim = d3.forceSimulation(G.nodes)
        .force('link', d3.forceLink(G.links).id(function (d) { return d.id; }).distance(function (l) { return 40 + r(l.source.v || 1) + r(l.target.v || 1); }).strength(0.35))
        .force('charge', d3.forceManyBody().strength(-260).distanceMax(400))
        .force('collide', d3.forceCollide(function (d) { return r(d.v) + 3; }))
        .force('x', d3.forceX(W / 2).strength(0.03)).force('y', d3.forceY(H / 2).strength(0.045)).stop();
      for (var i = 0; i < 320; i++) sim.tick();
      var xe = d3.extent(G.nodes, function (d) { return d.x; }), ye = d3.extent(G.nodes, function (d) { return d.y; }), m = 34;
      var k = Math.min((W - 2 * m) / Math.max(1, xe[1] - xe[0]), (H - 2 * m) / Math.max(1, ye[1] - ye[0]));
      G.nodes.forEach(function (d) { d.x = W / 2 + (d.x - (xe[0] + xe[1]) / 2) * k; d.y = H / 2 + (d.y - (ye[0] + ye[1]) / 2) * k; });
      var svg = box.append('svg').attr('viewBox', '0 0 ' + W + ' ' + H).attr('width', '100%').attr('role', 'group')
        .attr('aria-label', 'Network of ' + G.nodes.length + ' authors and translators');
      var wmax = d3.max(G.links, function (l) { return l.w; });
      var lk = svg.append('g').selectAll('line').data(G.links).join('line').attr('class', 'nw-edge')
        .attr('x1', function (l) { return l.source.x; }).attr('y1', function (l) { return l.source.y; })
        .attr('x2', function (l) { return l.target.x; }).attr('y2', function (l) { return l.target.y; })
        .attr('stroke-width', function (l) { return 0.6 + 4 * Math.sqrt(l.w / wmax); });
      var nd = svg.append('g').selectAll('a').data(G.nodes).join('a').attr('href', function (d) { return '#person-' + d.id; });
      nd.append('circle').attr('cx', function (d) { return d.x; }).attr('cy', function (d) { return d.y; }).attr('r', function (d) { return r(d.v); })
        .style('fill', function (d) { return lcol(d.col); }).attr('class', 'nw-node');
      nd.append('title').text(function (d) { return d.p.name + ': ' + (d.out ? d.out + ' translations of their texts' : '') + (d.out && d.inn ? '; ' : '') + (d.inn ? d.inn + ' texts translated' : ''); });
      var lab = G.nodes.slice().sort(function (a, b) { return b.v - a.v; }).slice(0, 28);
      svg.append('g').selectAll('text').data(lab).join('text').attr('class', 'ch-lbl nw-lbl')
        .attr('x', function (d) { return d.x; }).attr('y', function (d) { return d.y + r(d.v) + 12; }).attr('text-anchor', 'middle')
        .text(function (d) { return surname(d.p.name); });
      nd.on('mouseenter focus', function (e, d) {
        $('#nw-tip').textContent = d.p.name + (d.p.born || d.p.died ? ' (' + (d.p.born || '') + '–' + (d.p.died || '') + ')' : '') + ': ' +
          (d.out ? fmt(d.out) + ' translations of texts they wrote' : '') + (d.out && d.inn ? ' · ' : '') + (d.inn ? fmt(d.inn) + ' texts they translated' : '');
        lk.classed('on', function (l) { return l.source === d || l.target === d; });
      }).on('mouseleave blur', function () { lk.classed('on', false); });
    }
    function surname(n) { var p = String(n).replace(/\s*\(.*\)$/, '').split(/\s+/); return p[p.length - 1]; }
    $('#nw-lang').addEventListener('change', draw);
    $('#nw-n').addEventListener('change', draw);
    draw();
  }

  // ------------------------------------------------------------------ 3. coverage grid
  function drawGrid(el) {
    var TT = window.TT, S = TT.S, esc = TT.esc;
    function descLangs(id, acc, depth) {
      if (depth > 8) return acc;
      (S.kids[id] || []).forEach(function (k) { var t = TT.T(k); if (usable(t)) { acc[L(t[1])] = 1; descLangs(k, acc, depth + 1); } });
      return acc;
    }
    var rows = [], used = {};
    S.people.forEach(function (p) {
      var de = p.t.filter(function (id) { var t = TT.T(id); return usable(t) && t[1] === 'de' && !t[5]; });
      if (de.length < 3) return;
      var c = {}, any = 0;
      de.forEach(function (id) {
        var ls = descLangs(id, {}, 0), k = Object.keys(ls);
        if (k.length) any++;
        k.forEach(function (l) { if (l !== 'de') { c[l] = (c[l] || 0) + 1; used[l] = 1; } });
      });
      if (any) rows.push({ p: p, n: de.length, any: any, c: c });
    });
    var cols = TT.LORDER.map(L).filter(function (l, i, a) { return used[l] && a.indexOf(l) === i; });
    var sorts = { any: function (a, b) { return b.any - a.any || b.n - a.n; }, n: function (a, b) { return b.n - a.n; }, share: function (a, b) { return b.any / b.n - a.any / a.n || b.n - a.n; }, gap: function (a, b) { return (b.n - b.any) - (a.n - a.any) || b.n - a.n; } };
    el.innerHTML = '<p class="lede">German writers with at least three hymns in the index. Each cell shows how many of the writer\'s hymns reached that language, directly or through another translation, as a number or as a percentage of all their hymns in the index; the shading is the share of all their hymns. Pale rows and empty cells are where translations are missing.</p>' +
      '<div class="chart-opts"><span class="chart-opt" role="radiogroup" aria-label="Show">Show <label class="chart-opt"><input type="radio" name="gr-show" value="n" checked> number of hymns</label>' +
      '<label class="chart-opt"><input type="radio" name="gr-show" value="pct"> % of the writer\'s hymns</label></span>' +
      '<label class="chart-opt">Order by <select id="gr-sort"><option value="any">hymns translated</option><option value="share">share translated</option><option value="n">hymns written</option><option value="gap">hymns never translated</option></select></label>' +
      '<label class="chart-opt">Rows <select id="gr-n"><option>30</option><option>60</option><option value="9999">all (' + rows.length + ')</option></select></label></div>' +
      '<div class="grid-wrap"><table class="cov"><thead></thead><tbody></tbody></table></div>' +
      '<p class="muted small">Counts only the hymns whose author is in the author index; a translation counts for the language whatever its status.</p>';
    function draw() {
      var asPct = $('input[name="gr-show"][value="pct"]', el).checked;
      function show(v, n) { if (!v) return ''; if (!asPct) return v; var q = 100 * v / n; return q < 1 ? '<1%'.replace('<', '&lt;') : (v < n && q > 99 ? 99 : Math.round(q)) + '%'; }
      var list = rows.slice().sort(sorts[$('#gr-sort').value]).slice(0, +$('#gr-n').value);
      $('table.cov thead', el).innerHTML = '<tr><th scope="col">Writer</th><th scope="col" class="num">Hymns</th><th scope="col" class="num">Translated</th>' +
        cols.map(function (l) { return '<th scope="col" class="num" title="' + esc(lname(l)) + '">' + esc(l) + '</th>'; }).join('') + '</tr>';
      $('table.cov tbody', el).innerHTML = list.map(function (r) {
        return '<tr><th scope="row"><a href="#person-' + r.p.slug + '">' + esc(r.p.name) + '</a></th><td class="num">' + r.n + '</td><td class="num">' + show(r.any, r.n) + '</td>' +
          cols.map(function (l) {
            var v = r.c[l] || 0, pct = Math.round(100 * v / r.n);
            return '<td class="num cell" style="--pct:' + Math.min(100, Math.round(pct * 0.9)) + '%" title="' + esc(r.p.name + ' → ' + lname(l) + ': ' + v + ' of ' + r.n + ' (' + pct + '%)') + '">' + show(v, r.n) + '</td>';
          }).join('') + '</tr>';
      }).join('');
    }
    $('#gr-sort').addEventListener('change', draw);
    $('#gr-n').addEventListener('change', draw);
    el.querySelectorAll('input[name="gr-show"]').forEach(function (x) { x.addEventListener('change', draw); });
    draw();
  }

  // ------------------------------------------------------------------ 4. map
  function drawMap(el) {
    var TT = window.TT, esc = TT.esc, fmt = TT.fmt;
    return Promise.all([viz(), europe()]).then(function (r) {
      var V = r[0], EU = r[1], P = V.places;
      var y0 = 1520, y1 = 1890;
      el.innerHTML = '<p class="lede">Each circle is a town where the first printing of Zahn tunes appeared (the earliest source Zahn cites for each melody). Drag the year or press play to watch the map fill in.</p>' +
        '<div class="chart-opts"><button type="button" class="btn small" id="mp-play">Play</button>' +
        '<label class="chart-opt grow">Up to <input type="range" id="mp-year" min="' + y0 + '" max="' + y1 + '" step="5" value="1600"> <b id="mp-yl" class="mono">1600</b></label></div>' +
        '<div class="map-row"><div id="mp-svg" class="chart-frame"></div><div class="map-side"><p class="chart-tip" id="mp-sum" aria-live="polite"></p><ol id="mp-top" class="plain small"></ol></div></div>' +
        '<p class="muted small">' + fmt(V.map.length) + ' tunes placed in ' + P.length + ' towns. ' + fmt(V.unplaced) + ' dated tunes have a first source with no town (manuscripts, regions, or places outside Europe such as Allentown and New York) and are left out. The towns come from Zahn\'s list of sources (vol. VI); their positions are approximate.</p>';
      var W = 640, H = 600;
      var proj = d3.geoConicConformal().parallels([45, 58]).rotate([-13, 0]);
      var ext = { type: 'MultiPoint', coordinates: [[3.5, 45.2], [27, 59.8]] };
      proj.fitExtent([[6, 6], [W - 6, H - 6]], ext);
      var path = d3.geoPath(proj);
      var svg = d3.select('#mp-svg').append('svg').attr('viewBox', '0 0 ' + W + ' ' + H).attr('width', '100%').attr('role', 'group')
        .attr('aria-label', 'Map of central Europe with the towns where Zahn tunes were first printed');
      svg.append('defs').append('clipPath').attr('id', 'mp-clip').append('rect').attr('width', W).attr('height', H);
      var g = svg.append('g').attr('clip-path', 'url(#mp-clip)');
      g.append('rect').attr('width', W).attr('height', H).attr('class', 'map-sea');
      g.append('g').selectAll('path').data(EU.features).join('path').attr('d', path).attr('class', 'map-land');
      var xy = P.map(function (p) { return proj([p[2], p[1]]); });
      var byPlace = P.map(function () { return []; });
      V.map.forEach(function (m) { byPlace[m[0]].push(m[1]); });
      byPlace.forEach(function (a) { a.sort(function (x, y) { return x - y; }); });
      var rs = d3.scaleSqrt().domain([0, d3.max(byPlace, function (a) { return a.length; })]).range([0, 26]);
      var dots = g.append('g').selectAll('circle').data(P.map(function (p, i) { return i; })).join('circle')
        .attr('cx', function (i) { return xy[i][0]; }).attr('cy', function (i) { return xy[i][1]; }).attr('class', 'map-dot');
      var news = g.append('g').selectAll('circle').data(P.map(function (p, i) { return i; })).join('circle')
        .attr('cx', function (i) { return xy[i][0]; }).attr('cy', function (i) { return xy[i][1]; }).attr('class', 'map-new');
      dots.append('title');
      var labs = g.append('g').selectAll('text').data(P.map(function (p, i) { return i; })).join('text').attr('class', 'ch-lbl map-lbl')
        .attr('x', function (i) { return xy[i][0]; }).attr('y', function (i) { return xy[i][1]; }).attr('text-anchor', 'middle').text(function (i) { return P[i][0]; });
      function count(i, y) { var a = byPlace[i], n = 0; while (n < a.length && a[n] <= y) n++; return n; }
      function set(y) {
        $('#mp-yl').textContent = y;
        var c = byPlace.map(function (a, i) { return count(i, y); }), cp = byPlace.map(function (a, i) { return count(i, y - 25); });
        dots.attr('r', function (i) { return c[i] ? Math.max(2, rs(c[i])) : 0; }).select('title').text(function (i) { return P[i][0] + ': ' + c[i] + ' tunes first printed by ' + y; });
        news.attr('r', function (i) { return c[i] - cp[i] ? Math.max(2, rs(c[i] - cp[i])) : 0; });
        var order = c.map(function (v, i) { return i; }).filter(function (i) { return c[i]; }).sort(function (a, b) { return c[b] - c[a]; });
        var lab = {}; order.slice(0, 9).forEach(function (i) { lab[i] = 1; });
        labs.attr('y', function (i) { return xy[i][1] - (c[i] ? Math.max(2, rs(c[i])) : 0) - 4; }).style('display', function (i) { return lab[i] ? null : 'none'; });
        var tot = d3.sum(c), recent = tot - d3.sum(cp);
        $('#mp-sum').innerHTML = '<b>' + fmt(tot) + '</b> tunes first printed by ' + y + ' in ' + order.length + ' towns; ' + fmt(recent) + ' of them in ' + (y - 24) + '–' + y + ' (darker rings).';
        $('#mp-top').innerHTML = order.slice(0, 8).map(function (i) { return '<li>' + esc(P[i][0]) + ' <span class="muted">' + c[i] + '</span></li>'; }).join('');
      }
      var timer = null;
      $('#mp-year').addEventListener('input', function () { set(+this.value); });
      $('#mp-play').addEventListener('click', function () {
        var b = this;
        if (timer) { clearInterval(timer); timer = null; b.textContent = 'Play'; return; }
        var s = $('#mp-year'); if (+s.value >= y1) s.value = y0;
        b.textContent = 'Pause';
        timer = setInterval(function () {
          if (!document.body.contains(s)) { clearInterval(timer); timer = null; return; }
          var v = Math.min(y1, +s.value + 5); s.value = v; set(v);
          if (v >= y1) { clearInterval(timer); timer = null; b.textContent = 'Play'; }
        }, 140);
      });
      set(1600);
    });
  }

  // ------------------------------------------------------------------ 5. meters
  function drawMeters(el) {
    var TT = window.TT, S = TT.S, esc = TT.esc, fmt = TT.fmt;
    var g = {};
    S.tlistTunes.forEach(function (u) { var k = TT.meterKey(u[4]); if (k) { g[k] = g[k] || { k: k, tunes: 0, texts: 0 }; g[k].tunes++; } });
    S.tlist.forEach(function (t) {
      if (!usable(t) || !t[4]) return;
      var k = t[4].replace(/[^0-9A-Za-z]+/g, '.').replace(/^\.|\.$/g, '');
      if (!/^\d/.test(k)) return;
      g[k] = g[k] || { k: k, tunes: 0, texts: 0 }; g[k].texts++;
    });
    var all = Object.keys(g).map(function (k) { return g[k]; });
    el.innerHTML = '<p class="lede">Each block is a meter (syllables per line). Its size is the number of Zahn tunes and indexed texts in that meter; the darker its colour, the larger the share of tunes. Click a block to list them.</p>' +
      '<div class="chart-opts"><label class="chart-opt">Size by <select id="mt-by"><option value="both">tunes and texts</option><option value="tunes">tunes</option><option value="texts">texts</option></select></label>' +
      '<label class="chart-opt">Meters shown <select id="mt-n"><option>30</option><option selected>60</option><option>120</option></select></label></div>' +
      '<div id="mt-svg" class="chart-frame"></div><p class="chart-tip" id="mt-tip" aria-live="polite">Hover or tap a block.</p><p class="muted small" id="mt-rest"></p>' +
      '<p class="muted small">' + fmt(all.length) + ' meters in all. Meters are as Zahn prints them; refrains and irregular lines make some look different that would fit the same tune.</p>';
    function draw() {
      var by = $('#mt-by').value, N = +$('#mt-n').value;
      var val = function (d) { return by === 'both' ? d.tunes + d.texts : d[by]; };
      var list = all.filter(function (d) { return val(d) > 0; }).sort(function (a, b) { return val(b) - val(a); });
      var top = list.slice(0, N), rest = list.slice(N);
      var other = { k: 'other meters', other: rest.length, tunes: d3.sum(rest, function (d) { return d.tunes; }), texts: d3.sum(rest, function (d) { return d.texts; }) };
      $('#mt-rest').textContent = rest.length ? fmt(rest.length) + ' rarer meters not shown (' + fmt(other.tunes) + ' tunes, ' + fmt(other.texts) + ' texts): a long tail, most with one or two tunes.' : '';
      var root = d3.hierarchy({ children: top }).sum(function (d) { return d.k ? val(d) : 0; })
        .sort(function (a, b) { return b.value - a.value; });
      var W = 760, H = 480;
      d3.treemap().size([W, H]).paddingInner(2).round(true)(root);
      var box = d3.select('#mt-svg'); box.selectAll('*').remove();
      var svg = box.append('svg').attr('viewBox', '0 0 ' + W + ' ' + H).attr('width', '100%').attr('role', 'group').attr('aria-label', 'Treemap of the most common meters');
      var cell = svg.selectAll('a').data(root.leaves()).join('a')
        .attr('href', function (d) { return d.data.other ? '#tunes-meter' : '#meter-' + d.data.k.replace(/\./g, '-'); });
      cell.append('rect').attr('x', function (d) { return d.x0; }).attr('y', function (d) { return d.y0; }).attr('rx', 3)
        .attr('width', function (d) { return d.x1 - d.x0; }).attr('height', function (d) { return d.y1 - d.y0; })
        .attr('class', function (d) { return d.data.other ? 'mt-cell other' : 'mt-cell'; })
        .style('--share', function (d) { var s = d.data.tunes / Math.max(1, d.data.tunes + d.data.texts); return Math.round(25 + 65 * s) + '%'; });
      cell.append('title').text(function (d) { return d.data.k + ': ' + d.data.tunes + ' tunes, ' + d.data.texts + ' texts'; });
      cell.filter(function (d) { return d.x1 - d.x0 > 56 && d.y1 - d.y0 > 30; }).append('text').attr('class', 'mt-lbl')
        .attr('x', function (d) { return d.x0 + 5; }).attr('y', function (d) { return d.y0 + 15; })
        .text(function (d) { return d.data.other ? 'other (' + d.data.other + ')' : clip(d.data.k, (d.x1 - d.x0 - 8) / 7); });
      cell.filter(function (d) { return d.x1 - d.x0 > 56 && d.y1 - d.y0 > 46; }).append('text').attr('class', 'mt-sub')
        .attr('x', function (d) { return d.x0 + 5; }).attr('y', function (d) { return d.y0 + 31; })
        .text(function (d) { return clip(d.data.tunes + ' tunes · ' + d.data.texts + ' texts', (d.x1 - d.x0 - 8) / 6); });
      cell.on('mouseenter focus', function (e, d) { $('#mt-tip').textContent = (d.data.other ? d.data.other + ' other meters' : 'Meter ' + d.data.k) + ': ' + fmt(d.data.tunes) + ' tunes, ' + fmt(d.data.texts) + ' texts'; });
    }
    function clip(s, n) { n = Math.max(4, Math.floor(n)); return s.length > n ? s.slice(0, n - 1) + '…' : s; }
    $('#mt-by').addEventListener('change', draw);
    $('#mt-n').addEventListener('change', draw);
    draw();
  }


  // ------------------------------------------------------------------ hymnals: shared index
  var BK = null;
  function books() {
    if (BK) return BK;
    var TT = window.TT, S = TT.S, rootC = {};
    function root(id) { return rootC[id] || (rootC[id] = TT.rootOf(id)); }
    var list = S.hymnals.filter(function (h) { return h.kind !== 'reference' && /^\d{4}$/.test(String(h.year)); })
      .sort(function (a, b) { return a.year - b.year || a.code.localeCompare(b.code); });
    var ok = {}; list.forEach(function (h) { ok[h.code] = 1; });
    var bookRoots = {}, rootBooks = {}, textBooks = {};
    S.appear.forEach(function (a) {
      if (!ok[a[1]] || !usable(TT.T(a[0]))) return;
      var r = root(a[0]);
      (bookRoots[a[1]] = bookRoots[a[1]] || {})[r] = 1;
      var rb = rootBooks[r] = rootBooks[r] || {};
      (rb[a[1]] = rb[a[1]] || []).push(a);
      (textBooks[a[0]] = textBooks[a[0]] || {})[a[1]] = a;
    });
    BK = { list: list, bookRoots: bookRoots, rootBooks: rootBooks, textBooks: textBooks, root: root };
    return BK;
  }
  // one row of cells, one per hymnal in date order; strong = this text, pale = another text of its family
  function strip(cols, hit, opts) {
    var TT = window.TT, esc = TT.esc, cw = opts.cw || 16, ch = opts.ch || 16, gap = 2, mx = opts.axis ? 14 : 0, W = cols.length * (cw + gap) + 2 * mx, H = ch + (opts.axis ? 18 : 0);
    var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + (opts.fit ? '100%' : W) + '" ' + (opts.fit ? '' : 'height="' + H + '" ') + 'role="group" aria-label="' + esc(opts.label || 'Hymnals that print it') + '" class="strip">';
    var lastLab = -999;
    cols.forEach(function (h, i) {
      var x = mx + i * (cw + gap), v = hit(h), tl = h.name + (v ? ' — ' + v.tip : ' — not in this book');
      s += '<a href="#hymnal-' + esc(h.slug) + '"><rect x="' + x + '" y="0" width="' + cw + '" height="' + ch + '" rx="2" class="st-cell' + (v ? (v.own ? ' own' : ' fam') : '') + '" style="--c:' + lcol(L(h.lang)) + '"><title>' + esc(tl) + '</title></rect></a>';
      if (opts.axis && x - lastLab > 34) { s += '<text class="ch-num" x="' + (x + cw / 2) + '" y="' + (H - 3) + '" text-anchor="middle">' + h.year + '</text>'; lastLab = x; }
    });
    return s + '</svg>';
  }
  function hymnalStrip(id, el) {
    if (!el) return;
    var TT = window.TT, esc = TT.esc, B = books(), r = B.root(id), rb = B.rootBooks[r];
    if (!rb) return;
    var mine = B.textBooks[id] || {};
    var hit = function (h) {
      var a = rb[h.code]; if (!a) return null;
      var own = mine[h.code];
      return { own: !!own, tip: (own ? 'no. ' + own[2] : a.map(function (x) { var t = TT.T(x[0]); return 'no. ' + x[2] + ' “' + (t ? t[2] : x[0]) + '”'; }).join('; ')) };
    };
    var nOwn = Object.keys(mine).length, nFam = Object.keys(rb).length;
    el.innerHTML = '<div class="section"><h2>In the hymnals, over time</h2><div class="chart-frame">' + strip(B.list, hit, { axis: true, fit: true, cw: 14, ch: 12, label: 'The indexed hymnals in date order, marked where this hymn or its family appears' }) + '</div>' +
      '<div class="chart-legend"><span><i class="sw st-key own"></i>this text (' + nOwn + ' book' + (nOwn === 1 ? '' : 's') + ')</span><span><i class="sw st-key fam"></i>another text of its family (' + (nFam - nOwn) + ' more)</span><span><i class="sw st-key"></i>not in the book</span></div>' +
      '<p class="muted small">Every hymnal and collection indexed here, oldest first, coloured by its language. Hover a cell for the book and number; click to open the book. The index covers only these ' + B.list.length + ' books, so a hymn may be in many others.</p></div>';
  }

  function drawBooks(el) {
    var TT = window.TT, S = TT.S, esc = TT.esc, fmt = TT.fmt, B = books();
    var bs = B.list.filter(function (h) { return Object.keys(B.bookRoots[h.code] || {}).length >= 20; });
    var size = bs.map(function (h) { return Object.keys(B.bookRoots[h.code]).length; });
    var M = bs.map(function (hi, i) {
      var ri = B.bookRoots[hi.code];
      return bs.map(function (hj, j) {
        if (j >= i) return 0;
        var rj = B.bookRoots[hj.code], n = 0;
        for (var k in ri) if (rj[k]) n++;
        return n;
      });
    });
    var best = bs.map(function (h, i) {
      var bj = -1; M[i].forEach(function (v, j) { if (j < i && (bj < 0 || v > M[i][bj])) bj = j; });
      return bj >= 0 && M[i][bj] ? [bj, M[i][bj]] : null;
    });
    el.innerHTML = '<p class="lede">Each row is a hymnal; each cell shows how many of its hymn families (a German original with all its translations) were already in an earlier book. The darker the cell, the larger the share of the row\'s book. Books are in date order, so a dark run shows a line of books copying from each other. Click a cell to compare the two books.</p>' +
      '<div id="bk-svg" class="chart-frame"></div><p class="chart-tip" id="bk-tip" aria-live="polite">Hover or tap a cell.</p>' +
      '<details class="small"><summary>Closest earlier book for each hymnal</summary><ul class="plain">' + bs.map(function (h, i) {
        var b = best[i]; return b ? '<li><a href="#hymnal-' + esc(h.slug) + '">' + esc(h.name) + '</a> → ' + esc(bs[b[0]].code) + ': ' + b[1] + ' of ' + size[i] + ' families (' + Math.round(100 * b[1] / size[i]) + '%)</li>' : '';
      }).join('') + '</ul></details>' +
      '<p class="muted small">Only books with 20 or more hymn families in the index (' + bs.length + ' of ' + B.list.length + '); the index holds a book\'s German-derived hymns, not all its contents. Books in different languages share families through translation.</p>';
    var n = bs.length, lw = 190, cs = Math.max(10, Math.floor((760 - lw - 4) / n)), W = lw + n * cs + 4, H = n * cs + 60;
    var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" role="group" aria-label="Matrix of shared hymn families between ' + n + ' hymnals">';
    bs.forEach(function (h, i) {
      s += '<text class="ch-lbl bk-lbl" x="' + (lw - 6) + '" y="' + (i * cs + cs / 2) + '" text-anchor="end" dominant-baseline="central">' + esc(short(h.code, 20)) + ' ' + h.year + '</text>';
      for (var j = 0; j < i; j++) {
        var v = M[i][j], pct = Math.round(100 * v / size[i]);
        s += '<rect class="bk-cell" data-i="' + i + '" data-j="' + j + '" x="' + (lw + j * cs) + '" y="' + (i * cs) + '" width="' + (cs - 1) + '" height="' + (cs - 1) + '" style="--pct:' + Math.min(100, Math.round(8 + pct * 0.92)) + '%' + (v ? '' : ';opacity:.35') + '"><title>' + esc(h.code + ' (' + h.year + ') shares ' + v + ' of its ' + size[i] + ' families with ' + bs[j].code + ' (' + bs[j].year + '): ' + pct + '%') + '</title></rect>';
      }
    });
    bs.forEach(function (h, j) {
      if (j % 2 === 0 || cs >= 16) s += '<text class="ch-num" x="' + (lw + j * cs + cs / 2) + '" y="' + (n * cs + 12) + '" text-anchor="middle">' + String(h.year).slice(2) + '</text>';
    });
    s += '<text class="ch-num" x="' + lw + '" y="' + (n * cs + 30) + '">columns: the earlier book, by year (’' + String(bs[0].year).slice(2) + ' … ’' + String(bs[n - 1].year).slice(2) + ')</text></svg>';
    $('#bk-svg').innerHTML = s;
    $('#bk-svg').addEventListener('mouseover', function (e) {
      var r = e.target.closest && e.target.closest('.bk-cell'); if (!r) return;
      var i = +r.getAttribute('data-i'), j = +r.getAttribute('data-j'), v = M[i][j];
      $('#bk-tip').textContent = bs[i].name + ' shares ' + fmt(v) + ' of its ' + fmt(size[i]) + ' hymn families (' + Math.round(100 * v / size[i]) + '%) with ' + bs[j].name + '.';
    });
    $('#bk-svg').addEventListener('click', function (e) {
      var r = e.target.closest && e.target.closest('.bk-cell'); if (!r) return;
      S.state.cmpA = bs[+r.getAttribute('data-j')].slug; S.state.cmpB = bs[+r.getAttribute('data-i')].slug;
      location.hash = 'compare';
    });
  }

  function drawPrinted(el) {
    var TT = window.TT, S = TT.S, esc = TT.esc, B = books();
    var langs = {}; B.list.forEach(function (h) { langs[L(h.lang)] = 1; });
    el.innerHTML = '<p class="lede">The hymns found in the most of the indexed books, with a strip of the books in date order (each cell one book, filled where it prints the hymn). Count whole families to see which originals travelled furthest, or single texts to see which translations lasted.</p>' +
      '<div class="chart-opts"><label class="chart-opt">Count <select id="pr-by"><option value="fam">whole families</option><option value="text">single texts</option></select></label>' +
      '<label class="chart-opt">Books in <select id="pr-lang"><option value="">all languages</option>' + TT.LORDER.map(L).filter(function (l, i, a) { return langs[l] && a.indexOf(l) === i; }).map(function (l) { return '<option value="' + l + '">' + esc(lname(l)) + '</option>'; }).join('') + '</select></label>' +
      '<label class="chart-opt">Show <select id="pr-n"><option>25</option><option>50</option><option>100</option></select></label></div>' +
      '<ol class="printed" id="pr-list"></ol><p class="muted small">Each strip runs from the oldest indexed book (left) to the newest (right), coloured by the book\'s language; hover a cell for the book and number.</p>';
    function draw() {
      var by = $('#pr-by').value, lang = $('#pr-lang').value, N = +$('#pr-n').value;
      var cols = B.list.filter(function (h) { return !lang || L(h.lang) === lang; }), ok = {};
      cols.forEach(function (h) { ok[h.code] = 1; });
      var rows = [];
      if (by === 'fam') {
        Object.keys(B.rootBooks).forEach(function (r) { var bk = Object.keys(B.rootBooks[r]).filter(function (c) { return ok[c]; }); if (bk.length) rows.push({ id: r, n: bk.length, map: B.rootBooks[r] }); });
      } else {
        Object.keys(B.textBooks).forEach(function (t) { var bk = Object.keys(B.textBooks[t]).filter(function (c) { return ok[c]; }); if (bk.length) rows.push({ id: t, n: bk.length, map: B.textBooks[t] }); });
      }
      rows.sort(function (a, b) { return b.n - a.n || String((TT.T(a.id) || [])[2]).localeCompare(String((TT.T(b.id) || [])[2])); });
      $('#pr-list').innerHTML = rows.slice(0, N).map(function (r) {
        var t = TT.T(r.id), hit = function (h) { var v = r.map[h.code]; if (!v) return null; return { own: true, tip: Array.isArray(v[0]) ? v.map(function (x) { var tt = TT.T(x[0]); return 'no. ' + x[2] + ' “' + (tt ? tt[2] : x[0]) + '”'; }).join('; ') : 'no. ' + v[2] }; };
        return '<li><div class="pr-head"><span class="lang ' + esc(t ? t[1] : '') + '">' + esc(t ? t[1] : '') + '</span> <a href="#text-' + esc(r.id) + '">' + esc(t ? t[2] : r.id) + '</a> <span class="muted">' + r.n + ' book' + (r.n === 1 ? '' : 's') + '</span></div>' +
          strip(cols, hit, { cw: cols.length > 30 ? 9 : 13, ch: 12, label: (t ? t[2] : r.id) + ': in ' + r.n + ' books' }) + '</li>';
      }).join('');
    }
    ['#pr-by', '#pr-lang', '#pr-n'].forEach(function (k) { $(k).addEventListener('change', draw); });
    draw();
  }

  // ------------------------------------------------------------------ tune page: life in print
  function tuneLife(no, el) {
    if (!el) return;
    viz().then(function (V) {
      if (!document.body.contains(el)) return;
      var rows = V.life[no];
      if (!rows || !rows.length) return;
      var z = rows.reduce(function (s, r) { return s + r[1]; }, 0), h = rows.reduce(function (s, r) { return s + r[2]; }, 0);
      if (z + h < 2) return;
      var d0 = rows[0][0], d1 = rows[rows.length - 1][0];
      d0 = Math.min(d0, d1 - 50); var n = (d1 - d0) / 10 + 1;
      var by = {}; rows.forEach(function (r) { by[r[0]] = r; });
      var W = 520, H = 150, pl = 26, pb = 22, pt = 8, bw = Math.max(3, Math.min(18, (W - pl - 4) / n - 2));
      var max = Math.max.apply(null, rows.map(function (r) { return r[1] + r[2]; }));
      var yv = function (v) { return (H - pb - pt) * v / max; };
      var x = function (d) { return pl + (d - d0) / 10 * ((W - pl - 4) / n) + 1; };
      var s = svgEl(W, H, 'Printings of this tune by decade');
      s += '<line class="ax" x1="' + pl + '" x2="' + W + '" y1="' + (H - pb) + '" y2="' + (H - pb) + '"/>';
      s += '<text class="ch-num" x="' + (pl - 4) + '" y="' + (pt + 4) + '" text-anchor="end">' + max + '</text>';
      for (var d = d0; d <= d1; d += 10) {
        var r = by[d], a = r ? r[1] : 0, b = r ? r[2] : 0;
        if (a) s += '<rect class="lf-z" x="' + x(d) + '" width="' + bw + '" y="' + (H - pb - yv(a)) + '" height="' + yv(a) + '" rx="1"><title>' + d + 's: ' + a + ' source(s) cited by Zahn</title></rect>';
        if (b) s += '<rect class="lf-h" x="' + x(d) + '" width="' + bw + '" y="' + (H - pb - yv(a) - yv(b) - (a ? 1 : 0)) + '" height="' + yv(b) + '" rx="1"><title>' + d + 's: ' + b + ' indexed hymnal(s)</title></rect>';
        if (d % 50 === 0) s += '<text class="ch-num" x="' + (x(d) + bw / 2) + '" y="' + (H - 6) + '" text-anchor="middle">' + d + '</text>';
      }
      s += '</svg>';
      el.innerHTML = '<div class="section"><h2>Life in print</h2>' + s +
        '<div class="chart-legend"><span><i class="sw lf-z"></i>sources Zahn cites (' + z + ')</span>' + (h ? '<span><i class="sw lf-h"></i>hymnals indexed here that print it (' + h + ')</span>' : '') + '</div>' +
        '<p class="muted small">By decade. Zahn names the first source and a selection of later ones, often ending with “and later”, so a gap does not prove the tune fell out of use.</p></div>';
    }).catch(function () { /* chart is optional */ });
  }

  // ------------------------------------------------------------------ text page: a hymn's journey
  function yearOf(t) {
    var TT = window.TT, S = TT.S, m, c = [];
    if ((m = /\b(1[2-9]\d\d|20[0-2]\d)\b/.exec(t[8] || ''))) {
      if ((t[7] || []).indexOf('yb') < 0) return [+m[1], 'year given'];
      c.push([+m[1], 'at the latest']);
    }
    (S.apByText[t[0]] || []).forEach(function (a) { var h = S.hymByCode[a[1]], y = h && +h.year; if (y) c.push([y, 'earliest indexed hymnal']); });
    if ((m = /printed in [^(;]*\((1[4-9]\d\d)\)/.exec(t[11] || ''))) c.push([+m[1], 'printed by']);
    if (t[1] === 'de') (S.byText[t[0]] || []).forEach(function (l) { if (l[2] !== 'own') return; var u = S.tunes[l[1]], v = u && +u[9]; if (v) c.push([v, 'printed by (Zahn\'s first source)']); });
    (S.pByText[t[0]] || []).forEach(function (p) { var d = +p.died; if (d) c.push([d, 'by the writer\'s death']); });
    if (!c.length) return null;
    c.sort(function (x, y) { return x[0] - y[0]; });
    return c[0];
  }
  function journey(id, el) {
    if (!el) return;
    var TT = window.TT, esc = TT.esc, root = TT.rootOf(id), best = {};
    (function walk(x, d) {
      var t = TT.T(x); if (!t || d > 8) return;
      if (usable(t)) {
        var y = yearOf(t), l = L(t[1]);
        if (y && (!best[l] || y[0] < best[l].y)) best[l] = { y: y[0], k: y[1], t: t };
      }
      (TT.S.kids[x] || []).forEach(function (k) { walk(k, d + 1); });
    })(root, 0);
    var ls = Object.keys(best).sort(function (a, b) { return best[a].y - best[b].y; });
    if (ls.length < 2) return;
    var ymin = best[ls[0]].y, ymax = best[ls[ls.length - 1]].y;
    var a0 = Math.floor((ymin - 10) / 50) * 50, a1 = Math.ceil((ymax + 10) / 50) * 50;
    var W = 760, rowH = 30, pl = 92, pr = 16, H = ls.length * rowH + 30;
    var x = function (y) { return pl + (W - pl - pr) * (y - a0) / (a1 - a0); };
    var s = svgEl(W, H, 'When this hymn family is first recorded in each language');
    for (var g = a0; g <= a1; g += 50) s += '<line class="grid" x1="' + x(g) + '" x2="' + x(g) + '" y1="4" y2="' + (H - 22) + '"/><text class="ch-num" x="' + x(g) + '" y="' + (H - 6) + '" text-anchor="middle">' + g + '</text>';
    ls.forEach(function (l, i) {
      var b = best[l], cy = 14 + i * rowH, cx = x(b.y), right = cx > W * 0.62;
      s += '<text class="ch-lbl" x="4" y="' + cy + '" dominant-baseline="central">' + esc(lname(l)) + '</text>';
      if (i) s += '<line class="jr-link" x1="' + x(best[ls[i - 1]].y) + '" y1="' + (cy - rowH) + '" x2="' + cx + '" y2="' + cy + '"/>';
      s += '<a href="#text-' + esc(b.t[0]) + '"><circle cx="' + cx + '" cy="' + cy + '" r="6" style="fill:' + lcol(l) + '"><title>' + esc(b.t[2]) + ' (' + b.y + ', ' + b.k + ')</title></circle>' +
        '<text class="ch-lbl jr-lbl" x="' + (right ? cx - 10 : cx + 10) + '" y="' + cy + '" dominant-baseline="central" text-anchor="' + (right ? 'end' : 'start') + '">' + b.y + ' · ' + esc(short(b.t[2], 38)) + '</text></a>';
    });
    s += '</svg>';
    el.innerHTML = '<div class="section"><h2>A hymn\'s journey</h2>' + s +
      '<p class="muted small">The earliest year this family has in each language here: a year written where one is known, otherwise the earliest of: an indexed hymnal or source that prints it, or the death of its writer or translator (' +
      ls.map(function (l) { return esc(lname(l)) + ': ' + esc(best[l].k); }).join('; ') + '). So it shows when a text is first recorded here, which can be later than when it was written or translated.</p></div>';
  }
  function short(s, n) { s = String(s || ''); return s.length > n ? s.slice(0, n - 1) + '…' : s; }

  function $(sel, el) { return (el || document).querySelector(sel); }
  window.TTCharts = { page: page, tuneLife: tuneLife, journey: journey, hymnalStrip: hymnalStrip };
})();
