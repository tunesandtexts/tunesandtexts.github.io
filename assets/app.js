/* Tunes and Texts — static site. All data is read from site-data/*.json (built by build/build_site_data.py
   from the release CSVs). Routing is on plain hash names (#text-DE-00295, #tune-4457a, #hymnal-tlh …). */
(function () {
  'use strict';

  var REPO = 'tunesandtexts/tunesandtexts.github.io';
  var SITE = 'https://tunesandtexts.github.io/';
  var EMAIL = 'jhutchns@gmail.com';
  var DATA = 'site-data/';

  var LANGS = { de: 'German', da: 'Danish', no: 'Norwegian', nn: 'Nynorsk', sv: 'Swedish', en: 'English',
    fi: 'Finnish', is: 'Icelandic', fo: 'Faroese', cs: 'Czech', sk: 'Slovak', pl: 'Polish', lt: 'Lithuanian', kl: 'Greenlandic', es: 'Spanish' };
  var LORDER = ['de', 'da', 'no', 'nn', 'sv', 'en', 'fi', 'is', 'fo', 'cs', 'sk', 'pl', 'lt', 'kl', 'es'];
  var BADGE = { p: 'probable', c: 'check', x: 'rejected' };
  var REL = {
    own: 'Melody in Zahn\'s register', supp: 'Melody in Zahn\'s supplement', also: 'Also sung to (Zahn register)',
    struct: 'Melody of the original (from Zahn\'s register)', structalso: 'Also sung to, via the original (Zahn)',
    sung: 'Sung to (named in a hymnal or source)', printed: 'Printed with this tune in a hymnal',
    variant: 'Variant chosen by its opening notes'
  };
  var RELGROUP = { own: 0, supp: 0, struct: 0, also: 1, structalso: 1, sung: 2, printed: 2, variant: 2 };
  var GROUPNAME = ['The original\'s melodies', 'Also sung to', 'Sung to in hymnals and sources'];

  var S = {
    texts: {}, tlist: [], tunes: {}, tlistTunes: [], links: [], ev: [], byText: {}, byTune: {}, kids: {},
    appear: [], apByText: {}, apByHym: {}, hymnals: [], hymBySlug: {}, hymByCode: {}, people: [], pBySlug: {},
    pByText: {}, pByTune: {}, pFrom: {}, tunenames: {}, meta: {}, details: {}, scholar: false, state: {}
  };

  // ------------------------------------------------------------------ helpers
  function $(sel, el) { return (el || document).querySelector(sel); }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function stripDates(s) {
    return String(s || '').replace(/\s*\(?\b(?:d\.|b\.|fl\.|c\.|ca\.)?\s*1[2-9]\d\d(?:\s*[-–]\s*\d{2,4})?\)?\.?/g, '').replace(/,\s*(?=,|;|$)/g, '').replace(/\s{2,}/g, ' ').trim();
  }
  // the writer in lists: the full name from the author index when the credit names just that one person, otherwise as printed
  function who(t) {
    var ps = S.pByText[t[0]] || [];
    if (ps.length === 1 && t[3] && !/;|\/|\?|\bod(?:er|\.)|\bor\b|\band\b|\bund\b|&|nach |after |alt|\(/i.test(t[3]) && !flagVal(t, 'wr:')) return ps[0].name;
    return stripDates(t[3]);
  }
  function fmt(n) { return Number(n).toLocaleString('en-US'); }
  function norm(s) {
    s = String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    s = s.replace(/ß/g, 'ss').replace(/æ/g, 'ae').replace(/ø/g, 'o').replace(/œ/g, 'oe').replace(/ł/g, 'l').replace(/đ/g, 'd');
    s = s.replace(/[^a-z0-9]+/g, ' ').trim();
    s = s.replace(/th/g, 't').replace(/y/g, 'i').replace(/([a-z])\1+/g, '$1');
    return s;
  }
  // Old and variant spellings (2026-12-22): a looser key than norm(), by language. Used only after the ordinary match fails.
  // It is applied to both sides, so it only has to be consistent, not correct spelling.
  var NORDIC = { da: 1, no: 1, nn: 1, sv: 1, fo: 1 };
  function foldSp(s, lang) {
    s = String(s || '').toLowerCase().replace(/ſ/g, 's');
    if (lang === 'de') {
      s = s.replace(/äu/g, 'eu').replace(/ä|æ/g, 'e').replace(/ß/g, 'ss');
      s = s.replace(/['’`´]/g, '');
      s = s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
      s = s.replace(/ae/g, 'e').replace(/oe/g, 'o').replace(/([^aeq])ue/g, '$1u');
      s = s.replace(/\bv(?=[^aeiou])/g, 'u').replace(/\bi?[iey]*(?:e?tz|t?z)t(?=und|$|\b| )/g, 'izt');
      s = s.replace(/ph/g, 'f').replace(/th/g, 't').replace(/dt/g, 't').replace(/y/g, 'i').replace(/j/g, 'i').replace(/[ae]i/g, 'ei');
      s = s.replace(/chs/g, 'x').replace(/ck/g, 'k').replace(/c(?=[ei])/g, 'z').replace(/c(?!h)/g, 'k').replace(/tz/g, 'z').replace(/v/g, 'f');
      s = s.replace(/mb\b/g, 'm').replace(/([aeiou])h(?=[^aeiou]|$)/g, '$1');
      s = s.replace(/ie/g, 'i').replace(/([a-z])\1+/g, '$1');
      s = s.replace(/\bisu[sm]?\b/g, 'isu').replace(/\b(kh?rist)(us|um|i|o|e)\b/g, '$1').replace(/frid(?:ens|en|e) ?furst/g, 'fridfurst').replace(/eren\b/g, 'ern').replace(/erer/g, 'rer').replace(/eres\b/g, 'ers').replace(/([bcdfghklmnprstz])ere\b/g, '$1re');
      return s;
    }
    if (NORDIC[lang]) {
      s = s.replace(/aa|å/g, 'å').replace(/æ|ä|ae/g, 'e').replace(/ø|ö|oe/g, 'o').replace(/['’`´]/g, '');
      s = s.replace(/å/g, 'a').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ð/g, 'd').replace(/[^a-z0-9]+/g, ' ').trim();
      s = s.replace(/ph/g, 'f').replace(/th/g, 't').replace(/dt/g, 't').replace(/ch/g, 'k').replace(/ck/g, 'k').replace(/c(?=[ei])/g, 's').replace(/c/g, 'k').replace(/qu|qv/g, 'kv').replace(/x/g, 'ks').replace(/z/g, 's');
      s = s.replace(/hv/g, 'v').replace(/fv/g, 'v').replace(/w/g, 'v').replace(/y/g, 'i').replace(/j/g, 'i').replace(/([kg])i(?=[eo])/g, '$1');
      s = s.replace(/([a-z])\1+/g, '$1').replace(/([ln])d(?=[aeiou]|\b|s\b)/g, '$1');
      s = s.replace(/f\b/g, 'v').replace(/([aeiou])g(?=[aeiou]|\b)/g, '$1k').replace(/([aeiou])d(?=[aeiou]|\b)/g, '$1t').replace(/([aeiou])b(?=[aeiou]|\b)/g, '$1p');
      s = s.replace(/\b(m|d|s)ei?k\b/g, '$1ik').replace(/([a-z])\1+/g, '$1');
      s = s.replace(/\biesu[sm]?\b/g, 'iesu').replace(/\bkrist(us|um|i|o|e)\b/g, 'krist').replace(/\blos\b/g, 'lus');
      return s;
    }
    if (lang === 'fi') return norm(s.replace(/w/g, 'v').replace(/x/g, 'ks').replace(/z/g, 'ts').replace(/c/g, 'k').replace(/å/g, 'o'));
    return norm(s);
  }
  function natcmp(a, b) { return String(a).localeCompare(String(b), 'en', { numeric: true, sensitivity: 'base' }); }
  function slugify(s) {
    return String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^A-Za-z0-9]+/g, '-').replace(/^-|-$/g, '').toLowerCase();
  }
  function badge(b) { return b && BADGE[b] ? ' <span class="badge ' + b + '">' + BADGE[b] + '</span>' : ''; }
  function langChip(l) { return '<span class="lang ' + esc(l) + '" title="' + esc(LANGS[l] || l) + '">' + esc(l) + '</span>'; }
  function T(id) { return S.texts[id]; }
  function flags(t) { return t ? t[7] : []; }
  function hasFlag(t, f) { return flags(t).indexOf(f) >= 0; }
  function flagVal(t, prefix) {
    var fl = flags(t);
    for (var i = 0; i < fl.length; i++) if (typeof fl[i] === 'string' && fl[i].indexOf(prefix) === 0) return fl[i].slice(prefix.length);
    return '';
  }
  // English translations made from this very text, known from hymnals and books (first lines only)
  function enLinks(t) {
    var fl = flags(t);
    for (var i = 0; i < fl.length; i++) if (fl[i] && fl[i].en) return fl[i].en;
    return [];
  }
  function enLinksHtml(t) {
    var l = enLinks(t);
    return l.length ? '<h3>In English</h3><ul>' + l.map(function (e) {
      var name = esc(e[0]);
      return '<li>' + (e[4] && T(e[4]) ? '<a href="#text-' + esc(e[4]) + '">' + name + '</a>' : e[2] ? '<a href="' + esc(e[2]) + '" rel="noopener">' + name + '</a>' : name) + (e[1] ? ' <span class="muted">' + esc(e[1]) + '</span>' : '') + badge(e[3]) + '</li>';
    }).join('') + '</ul>' : '';
  }
  function extLinks(t) {
    var fl = flags(t);
    for (var i = 0; i < fl.length; i++) if (fl[i] && fl[i].links) return fl[i].links;
    return [];
  }
  function textLink(id, cls) {
    var t = T(id);
    if (!t) return '<span class="id">' + esc(id) + '</span>';
    return '<a class="' + (cls || '') + '" href="#text-' + esc(id) + '">' + esc(t[2] || id) + '</a>';
  }
  function tuneLabel(no) {
    var u = S.tunes[no];
    return u ? (u[5] || '') : '';
  }
  function tuneLink(no) { return '<a href="#tune-' + esc(no) + '">Zahn ' + esc(no) + '</a>'; }
  function view(html) {
    var m = $('#main');
    m.innerHTML = '<div class="view">' + html + '</div>';
    return m.firstChild;
  }
  // sortable columns (2026-12-28): every table in the page gets a sort button in each heading.
  // A heading can offer more than one order (data-sorts="No.|A–Z"; the cells then carry data-k0, data-k1).
  // data-sorted on a heading says how the table is ordered at the start; a table that is shown page by page
  // (data-paged) is sorted by its own view, over all its rows, after the event "sortcol".
  var COLL = window.Intl && Intl.Collator ? new Intl.Collator('en', { numeric: true, sensitivity: 'base' }) : { compare: natcmp };
  function sortKey(x) { return String(x == null ? '' : x).replace(/^[^\p{L}\p{N}]+/u, '').replace(/(\d),(?=\d{3}(?!\d))/g, '$1').trim(); }
  function sortCmp(a, b, dir) { return !a || !b ? (a ? -1 : b ? 1 : 0) : dir * COLL.compare(a, b); }  // empty cells always last
  function cellKey(td, k) {
    if (!td) return '';
    if (td.hasAttribute('data-k' + k)) return sortKey(td.getAttribute('data-k' + k));
    if (!td.querySelector('.lang')) return sortKey(td.textContent);
    var c = td.cloneNode(true);
    c.querySelectorAll('.lang').forEach(function (e) { e.remove(); });
    return sortKey(c.textContent);
  }
  function markSorted(btn, dir) {
    btn.closest('tr').querySelectorAll('th').forEach(function (th) { th.removeAttribute('aria-sort'); });
    btn.closest('tr').querySelectorAll('.sort').forEach(function (b) { b.removeAttribute('data-dir'); });
    btn.setAttribute('data-dir', dir);
    btn.closest('th').setAttribute('aria-sort', dir > 0 ? 'ascending' : 'descending');
  }
  function makeSortable() {
    document.querySelectorAll('#main table:not(.cov):not([data-sortable])').forEach(function (t) {
      t.setAttribute('data-sortable', '1');
      var head = t.tHead && t.tHead.rows.length === 1 && t.tHead.rows[0], body = t.tBodies[0];
      if (!head || !body || (body.rows.length < 2 && !t.hasAttribute('data-paged')) || t.querySelector('[colspan], [rowspan]')) return;
      Array.prototype.forEach.call(head.cells, function (th) {
        var name = th.textContent.trim(), opts = th.getAttribute('data-sorts');
        if (!name) return;
        if (opts) {
          th.innerHTML = esc(name) + ' <span class="sorts">' + opts.split('|').map(function (o, i) {
            return '<button type="button" class="sort" data-k="' + i + '" aria-label="Sort by ' + esc(name) + ', ' + esc(o) + '">' + esc(o) + '</button>'; }).join('') + '</span>';
        } else th.innerHTML = '<button type="button" class="sort" data-k="0" title="Sort by this column">' + th.innerHTML + '</button>';
        if (th.getAttribute('data-sorted')) markSorted(th.querySelector('.sort'), +th.getAttribute('data-sorted'));
      });
    });
  }
  new MutationObserver(makeSortable).observe($('#main'), { childList: true, subtree: true });
  $('#main').addEventListener('click', function (e) {
    var btn = e.target.closest('.sort');
    if (!btn) return;
    var t = btn.closest('table'), th = btn.closest('th'), k = btn.getAttribute('data-k'), dir = btn.getAttribute('data-dir') === '1' ? -1 : 1;
    if (t.hasAttribute('data-paged')) { t.dispatchEvent(new CustomEvent('sortcol', { bubbles: true, detail: { col: th.cellIndex, dir: dir } })); return; }
    var body = t.tBodies[0], rows = Array.prototype.map.call(body.rows, function (r, i) { return [cellKey(r.cells[th.cellIndex], k), i, r]; });
    rows.sort(function (a, b) { return sortCmp(a[0], b[0], dir) || a[1] - b[1]; });
    var f = document.createDocumentFragment();
    rows.forEach(function (r) { f.appendChild(r[2]); });
    body.appendChild(f);
    markSorted(btn, dir);
  });
  // wide tables and charts scroll sideways: let the keyboard reach the ones that do
  var SCROLLERS = '.tablewrap, .grid-wrap, .chart-frame, .strip';
  function markScrollers() {
    document.querySelectorAll(SCROLLERS).forEach(function (el) {
      var on = el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1;
      if (on && !el.hasAttribute('tabindex')) {
        el.setAttribute('tabindex', '0'); el.setAttribute('data-scr', '1');
        if (!el.getAttribute('role')) { el.setAttribute('role', 'group'); el.setAttribute('data-scr', '2'); }
        if (!el.getAttribute('aria-label')) el.setAttribute('aria-label', 'Scrolls sideways');
      } else if (!on && el.hasAttribute('data-scr')) {
        el.removeAttribute('tabindex');
        if (el.getAttribute('data-scr') === '2') el.removeAttribute('role');
        el.removeAttribute('data-scr');
      }
    });
  }
  var scrTimer;
  function queueScrollers() { clearTimeout(scrTimer); scrTimer = setTimeout(markScrollers, 150); }
  new MutationObserver(queueScrollers).observe($('#main'), { childList: true, subtree: true });
  window.addEventListener('resize', queueScrollers);
  function setTitle(s) { document.title = s ? s + ' · Tunes and Texts' : 'Tunes and Texts'; }

  // ------------------------------------------------------------------ data loading
  function getJSON(name) {
    return fetch(DATA + name).then(function (r) {
      if (!r.ok) throw new Error(name + ': ' + r.status);
      return r.json();
    });
  }

  function load() {
    var names = ['texts.json', 'tunes.json', 'links.json', 'evidence.json', 'appear.json', 'hymnals.json',
      'people.json', 'tunenames.json', 'meta.json', 'tunelinks.json', 'cpdl.json', 'nordic.json'];
    var done = 0;
    return Promise.all(names.map(function (n) {
      return getJSON(n).then(function (d) {
        done++;
        var el = $('#loading-detail');
        if (el) el.textContent = done + ' of ' + names.length + ' files';
        return d;
      });
    })).then(function (r) {
      var texts = r[0], tunes = r[1], links = r[2];
      S.ev = r[3]; S.appear = r[4]; S.hymnals = r[5]; S.people = r[6]; S.tunenames = r[7]; S.meta = r[8]; S.tunelinks = r[9] || {}; S.cpdl = r[10] || {};
      var nd = r[11] || { t: [], z: {} };
      S.nordic = { t: {}, list: nd.t, z: nd.z || {}, byText: {} };
      nd.t.forEach(function (n) { S.nordic.t[n[0]] = n; n.n = norm(n[1]); n[10].forEach(function (x) { (S.nordic.byText[x[0]] = S.nordic.byText[x[0]] || []).push([n[0], x[1]]); }); });
      S.nordic.list.sort(function (a, b) { return a.n.localeCompare(b.n); });
      texts.forEach(function (t) {
        S.texts[t[0]] = t;
        t.n = norm(t[2]);
        t.na = norm(t[3]);
      });
      S.tlist = texts;
      texts.forEach(function (t) {
        if (t[5]) (S.kids[t[5]] = S.kids[t[5]] || []).push(t[0]);
      });
      tunes = tunes.filter(function (u) { return !u[17]; });   // 2026-12-16: leave out the 79 master rows marked as duplicates of another row
      tunes.forEach(function (u) { S.tunes[u[0]] = u; u.n = norm(u[5]); });
      S.tlistTunes = tunes;
      S.links = links;
      links.forEach(function (l) {
        (S.byText[l[0]] = S.byText[l[0]] || []).push(l);
        (S.byTune[l[1]] = S.byTune[l[1]] || []).push(l);
      });
      S.appear.forEach(function (a) {
        (S.apByText[a[0]] = S.apByText[a[0]] || []).push(a);
        (S.apByHym[a[1]] = S.apByHym[a[1]] || []).push(a);
      });
      S.hymnals.forEach(function (h) { S.hymBySlug[h.slug] = h; S.hymByCode[h.code] = h; });
      S.people.forEach(function (p) {
        S.pBySlug[p.slug] = p;
        (p.was || []).forEach(function (w) { if (!S.pBySlug[w]) S.pBySlug[w] = p; });
        p.n = norm(p.name + ' ' + (p.variants || []).join(' '));
        p.t.forEach(function (id) { (S.pByText[id] = S.pByText[id] || []).push(p); });
        (p.m || []).forEach(function (n) { (S.pByTune[n] = S.pByTune[n] || []).push(p); });
        (p.d || []).forEach(function (x) { S.pFrom[x[0]] = p; });
      });
      var m = S.meta;
      $('#foot-meta').textContent = 'Release ' + m.release + ' · built ' + m.built + ' from ' + m.base + '.';
    });
  }

  function bucket(key) {
    var m = /^([A-Z]{2})-(\d+)/.exec(key);
    if (m) return m[1] + Math.floor(parseInt(m[2], 10) / 250);
    m = /^(\d+)/.exec(key);
    return m ? 'Z' + Math.floor(parseInt(m[1], 10) / 250) : 'misc';
  }
  function details(key) {
    var b = bucket(key);
    if (!S.details[b]) S.details[b] = getJSON('details/' + b + '.json').catch(function () { return {}; });
    return S.details[b].then(function (d) { return d[key] || []; });
  }
  function renderDetails(key, el) {
    if (!el) return;
    el.innerHTML = '<p class="muted">Loading the source record…</p>';
    details(key).then(function (secs) {
      if (!secs.length) { el.innerHTML = '<p class="muted">No source record.</p>'; return; }
      el.innerHTML = secs.map(function (s) {
        return '<div><h3>' + esc(s[0]) + '</h3><div class="kv">' + s[1].map(function (f) {
          var v = f[2] ? '<a href="' + esc(f[2]) + '" rel="noopener">' + esc(f[1] || f[2]) + '</a>' : esc(f[1]);
          return '<div class="k">' + esc(f[0]) + '</div><div>' + v + '</div>';
        }).join('') + '</div></div>';
      }).join('');
    });
  }

  // ------------------------------------------------------------------ family tree
  function rootOf(id) {
    var seen = {}, cur = id;
    while (T(cur) && T(cur)[5] && !seen[cur]) { seen[cur] = 1; cur = T(cur)[5]; }
    return cur;
  }
  // Tunes of a text split into the original's melodies and other melodies.
  // orig: own / supplement / melody of the original, for this text and for its root original. other: every other linked tune.
  function tuneSplit(id) {
    var live = function (x) { return (S.byText[x] || []).filter(function (l) { return l[3] !== 'x'; }); };
    var orig = {}, other = {}, root = rootOf(id);
    var fam = live(id).concat(root !== id ? live(root) : []), alsoOnly = false;
    fam.forEach(function (l) { if (RELGROUP[l[2]] === 0) orig[l[1]] = 1; });
    // An original with no melody of its own in Zahn, only "also sung to" tunes, was sung to existing tunes: those count as borrowed.
    if (!Object.keys(orig).length) fam.forEach(function (l) { if (l[2] === 'also' || l[2] === 'structalso') { orig[l[1]] = 1; alsoOnly = true; } });
    live(id).forEach(function (l) { if (!orig[l[1]]) other[l[1]] = 1; });
    var all = live(id).map(function (l) { return l[1]; });
    var mine = Object.keys(orig).filter(function (n) { return all.indexOf(n) >= 0; });
    return { orig: Object.keys(orig), other: Object.keys(other), all: all, known: Object.keys(orig).length > 0,
      own: alsoOnly ? [] : mine.filter(function (n) { return tuneKind(id, n) === 1; }), borrowed: alsoOnly ? mine : mine.filter(function (n) { return tuneKind(id, n) === 0; }) };
  }
  // 1 = the tune first appeared with the original (Zahn prints it under that text), 0 = the original borrowed it, null = not known
  function tuneKind(id, no) {
    var root = rootOf(id), r = null;
    [root, id].forEach(function (x) { (S.byText[x] || []).forEach(function (l) { if (l[1] === no && RELGROUP[l[2]] === 0 && l[5] !== '' && l[5] != null && r === null) r = l[5]; }); });
    return r;
  }
  function tuneYearOk(no, f) {
    var y = parseInt((S.tunes[no] || [])[9], 10);
    if (!f.tfrom && !f.tto) return true;
    if (isNaN(y)) return false;
    return (!f.tfrom || y >= +f.tfrom) && (!f.tto || y <= +f.tto);
  }
  function kidsOf(id) {
    var k = (S.kids[id] || []).filter(function (c) { return S.scholar || !hasFlag(T(c), 'nd'); });
    return k.sort(function (a, b) {
      var A = T(a), B = T(b);
      return (LORDER.indexOf(A[1]) - LORDER.indexOf(B[1])) || natcmp(A[2], B[2]);
    });
  }
  function containsId(id, target, depth) {
    if (id === target) return true;
    if (depth > 8) return false;
    var k = S.kids[id] || [];
    for (var i = 0; i < k.length; i++) if (containsId(k[i], target, depth + 1)) return true;
    return false;
  }
  function nodeHtml(id, here, depth) {
    var t = T(id);
    var extra = [];
    if (flagVal(t, 'dup:')) extra.push('<span class="badge n">duplicate of ' + esc(flagVal(t, 'dup:')) + '</span>');
    if (hasFlag(t, 'title')) extra.push('<span class="badge n">title only</span>');
    if (hasFlag(t, 'nd')) extra.push('<span class="badge n">not a first line</span>');
    var h = '<li><div class="node' + (id === here ? ' here' : '') + '">' + langChip(t[1]) +
      '<span class="t">' + (id === here ? esc(t[2]) : textLink(id)) + badge(t[6]) + ' ' + extra.join(' ') + '</span>' +
      '<span class="a">' + esc(who(t)) + (t[3] ? ' · ' : '') + '<span class="id">' + esc(id) + '</span></span>' +
      (t[5] && t[9] ? '<span class="a evidence">' + esc(t[9]) + '</span>' : '') + '</div>';
    if (depth < 8) {
      var kids = kidsOf(id);
      if (kids.length) {
        var groups = {};
        kids.forEach(function (k) { var l = T(k)[1]; (groups[l] = groups[l] || []).push(k); });
        h += '<ul>';
        LORDER.forEach(function (l) {
          var g = groups[l];
          if (!g) return;
          var inner = g.map(function (k) { return nodeHtml(k, here, depth + 1); }).join('');
          if (g.length > 6) {
            var open = g.some(function (k) { return containsId(k, here, 0); });
            h += '<li><details' + (open ? ' open' : '') + '><summary>' + esc(LANGS[l] || l) + ': ' + g.length +
              ' texts</summary><ul>' + inner + '</ul></details></li>';
          } else h += inner;
        });
        h += '</ul>';
      }
    }
    return h + '</li>';
  }

  function kindNote(l) {
    if (RELGROUP[l[2]] !== 0) return '';
    var k = tuneKind(l[0], l[1]), u = S.tunes[l[1]] || [];
    if (k === 1) return ' · <b>own tune</b>';
    if (k === 0) return ' · <b>borrowed</b>: first printed with “' + esc((u[5] || '').replace(/[,;.]?\s*$/, '')) + '”';
    return '';
  }
  // ------------------------------------------------------------------ tunes of a text
  function tuneRows(ls, opts) {
    opts = opts || {};
    var groups = [[], [], []];
    ls.forEach(function (l) {
      if (l[3] === 'x' && !S.scholar) return;
      groups[RELGROUP[l[2]] || 0].push(l);
    });
    var html = '';
    groups.forEach(function (g, gi) {
      if (!g.length) return;
      var seen = {};
      g = g.filter(function (l) { var k = l[1] + l[2]; if (seen[k]) return false; seen[k] = 1; return true; });
      g.sort(function (a, b) { return natcmp(a[1], b[1]); });
      html += '<h3>' + GROUPNAME[gi] + ' <span class="count">' + g.length + '</span></h3><ul class="rows">' +
        g.map(function (l) {
          var u = S.tunes[l[1]] || [];
          return '<li><span class="lang tune">' + (u[1] ? 'Vol. ' + esc(u[1]) : '') + '</span><div class="main">' + tuneLink(l[1]) +
            ' <span class="first">' + esc(u[5] || '') + '</span>' + badge(l[3]) + '</div>' +
            '<div class="sub">' + esc([u[7], u[9]].filter(Boolean).join(', ')) + ' · ' + esc(REL[l[2]] || l[2]) + kindNote(l) + '</div>' +
            (S.ev[l[4]] ? '<div class="sub evidence">' + esc(S.ev[l[4]]) + '</div>' : '') + '</li>';
        }).join('') + '</ul>';
    });
    return html;
  }

  // ------------------------------------------------------------------ views
  var FILTER_LANGS = [['de', 'German'], ['en', 'English'], ['da', 'Danish'], ['no', 'Norwegian'], ['nn', 'Nynorsk'], ['sv', 'Swedish'], ['fi', 'Finnish'], ['is', 'Icelandic'], ['fo', 'Faroese'], ['cs', 'Czech'], ['sk', 'Slovak'], ['pl', 'Polish'], ['lt', 'Lithuanian'], ['kl', 'Greenlandic'], ['es', 'Spanish']];
  var PDLABEL = { pd: 'Public domain', pd70: 'Likely public domain (life + 70)', cr: 'Probably in copyright', '': 'Copyright not known' };
  function blankFilters() { return { fit: '', langs: [], origin: '', hymnal: '', hymnalNot: false, author: '', authorNot: false, trBy: '', trMode: 'has', start: '', notes: '', meter: '', tune: '', link: '', from: '', to: '', pd: '', tfrom: '', tto: '', fam: '' }; }
  function filtersOn(f) { return f.fit || f.langs.length || f.origin || f.hymnal || f.author || f.trBy || f.start || f.notes || f.meter || f.tune || f.link || f.from || f.to || f.pd || f.tfrom || f.tto || f.fam; }
  var PAIR = 'display:flex;flex-direction:column;gap:6px';
  var EXCL = 'display:flex;flex-direction:row;align-items:center;gap:6px;font-weight:400;font-size:var(--t-sm)';
  var START_NOTES = [['', 'Any'], ['0', 'C'], ['1', 'C♯ / D♭'], ['2', 'D'], ['3', 'E♭ / D♯'], ['4', 'E'], ['5', 'F'], ['6', 'F♯ / G♭'], ['7', 'G'], ['8', 'A♭ / G♯'], ['9', 'A'], ['10', 'B♭ / A♯'], ['11', 'B']];

  function viewHome() {
    setTitle('');
    var m = S.meta, L = m.langs || {};
    var f = S.state.f = S.state.f || blankFilters();
    var hs = S.hymnals.slice().sort(function (a, b) { return natcmp(a.name, b.name); });
    var v = view(
      '<div class="home-grid"><div class="section">' +
      '<h1>Which tune goes with this text, where does it come from, and is there already a translation?</h1>' +
      '<p class="lede">Search a first line in German, Danish, Norwegian, Swedish, English, Finnish, Icelandic, Czech, Polish or another language of the index, an author or translator, a Zahn number or a text ID (EN-05224, de 295).</p>' +
      '<form class="searchbox" role="search" id="sform"><label for="q" class="skip">Search</label>' +
      '<input type="search" id="q" autocomplete="off" spellcheck="false" placeholder="e.g. Nun danket alle Gott, Winkworth, 5142, Af Dybsens Nød"></form>' +
      '<p class="search-hint">Old spellings find modern ones, and the other way round: Hertz and Herz, giebt and gibt, Hvad and Vad. Accents are ignored.</p>' +
      '<details class="adv" id="adv"' + (filtersOn(f) ? ' open' : '') + '><summary>Advanced search</summary><div class="adv-grid">' +
      '<div><span style="font-size:var(--t-sm);font-weight:500">Language of the text</span><div class="langs">' + FILTER_LANGS.map(function (l) {
        return '<label><input type="checkbox" name="fl" value="' + l[0] + '"' + (f.langs.indexOf(l[0]) >= 0 ? ' checked' : '') + '> ' + l[1] + '</label>'; }).join('') + '</div></div>' +
      '<label for="f-origin">Language of the original<select id="f-origin"><option value="">Any</option>' + [['de', 'German'], ['la', 'Latin (via German)'], ['da', 'Danish'], ['no', 'Norwegian'], ['sv', 'Swedish'], ['en', 'English'], ['cs', 'Czech'], ['fi', 'Finnish'], ['none', 'Unconfirmed (no earlier original found)']].map(function (o) {
        return '<option value="' + o[0] + '"' + (f.origin === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') + '</select></label>' +
      '<div style="' + PAIR + '"><label for="f-hymnal">In hymnal<select id="f-hymnal"><option value="">Any</option>' + hs.map(function (h) {
        return '<option value="' + esc(h.code) + '"' + (f.hymnal === h.code ? ' selected' : '') + '>' + esc(h.name) + '</option>'; }).join('') + '</select></label>' +
      '<label style="' + EXCL + '"><input type="checkbox" id="f-hymnal-not"' + (f.hymnalNot ? ' checked' : '') + '> Exclude: not in this hymnal</label></div>' +
      '<div style="' + PAIR + '"><label for="f-author">Author or translator<input type="text" id="f-author" value="' + esc(f.author) + '" placeholder="e.g. Gerhardt"></label>' +
      '<label style="' + EXCL + '"><input type="checkbox" id="f-author-not"' + (f.authorNot ? ' checked' : '') + '> Exclude: not by this name</label></div>' +
      '<div style="' + PAIR + '"><label for="f-trmode">Translations<select id="f-trmode"><option value="has"' + (f.trMode !== 'not' ? ' selected' : '') + '>Has a translation by…</option><option value="not"' + (f.trMode === 'not' ? ' selected' : '') + '>Has no translation by…</option></select></label>' +
      '<input type="text" id="f-trby" aria-label="Translator" value="' + esc(f.trBy) + '" placeholder="translator, e.g. Carver"></div>' +
      '<label for="f-meter">Meter<input type="text" id="f-meter" value="' + esc(f.meter) + '" placeholder="e.g. 8.7.8.7"></label>' +
      '<label for="f-tune">Tune<select id="f-tune">' + [['', 'Any'], ['yes', 'Has a Zahn tune'], ['orig', 'Original\'s melody (own or borrowed)'], ['own', 'Own tune'], ['borrowed', 'Only borrowed tunes'], ['other', 'Another melody'], ['unk', 'Tune, original unknown'], ['no', 'No tune recorded']].map(function (o) {
        return '<option value="' + o[0] + '"' + (f.tune === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') + '</select></label>' +
      '<label for="f-start">Tune\'s starting note (Zahn)<select id="f-start">' + START_NOTES.map(function (o) {
        return '<option value="' + o[0] + '"' + (f.start === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') + '</select></label>' +
      '<label for="f-notes">Tune\'s first notes (Zahn)<input type="text" id="f-notes" value="' + esc(f.notes) + '" placeholder="e.g. B A G or Bb A G" spellcheck="false"></label>' +
      '<label for="f-fam">Place in the family tree<select id="f-fam">' + [['', 'Any'], ['orig', 'Originals only (top of the tree)'], ['origk', 'Originals that have translations'], ['orignone', 'Originals with no translation at all'], ['origen', 'Originals with no English translation'], ['tr', 'Translations only']].map(function (o) {
        return '<option value="' + o[0] + '"' + (f.fam === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') + '</select></label>' +
      '<label for="f-fit">Meter against the original<select id="f-fit">' + [['', 'Any'], ['yes', 'Same meter: fits the original\'s tunes'], ['no', 'Different meter']].map(function (o) { return '<option value="' + o[0] + '"' + (f.fit === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') + '</select></label>' +
      '<label for="f-link">Link to the original<select id="f-link">' + [['', 'Any'], ['sure', 'From the source (no label)'], ['p', 'Probable'], ['c', 'Check'], ['none', 'No original linked']].map(function (o) {
        return '<option value="' + o[0] + '"' + (f.link === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') + '</select></label>' +
      '<label for="f-pd">Copyright status<select id="f-pd">' + [['', 'Any (show everything)'], ['pd', 'Public domain'], ['pd+', 'Public domain or likely (life + 70)'], ['cr', 'Probably in copyright'], ['unk', 'Not known']].map(function (o) {
        return '<option value="' + o[0] + '"' + (f.pd === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') + '</select></label>' +
      '<label for="f-tfrom">Tune year from<input type="text" id="f-tfrom" inputmode="numeric" value="' + esc(f.tfrom) + '"></label>' +
      '<label for="f-tto">Tune year to<input type="text" id="f-tto" inputmode="numeric" value="' + esc(f.tto) + '"></label>' +
      '<label for="f-from">Text year from<input type="text" id="f-from" inputmode="numeric" value="' + esc(f.from) + '"></label>' +
      '<label for="f-to">Text year to<input type="text" id="f-to" inputmode="numeric" value="' + esc(f.to) + '"></label>' +
      '</div><div class="adv-actions"><button type="button" class="btn primary" id="f-apply">Apply filters</button><button type="button" class="btn" id="f-clear">Clear filters</button>' +
      '<span class="muted" style="font-size:var(--t-sm)">Filters work with or without words in the search box, and all filters must match (AND). “Language of the original” follows each text up its family tree to the text that started it, and covers that text as well as its translations; a text with no earlier original identified counts as the original itself. “Unconfirmed” keeps the families whose top text is a non-German text not yet confirmed as an original (an earlier, often German, source may still turn up). Tick “Exclude” to turn the hymnal or author filter round (NOT). “Has no translation by…” keeps texts none of whose translations, at any step down the family tree, credits that name: e.g. German + Originals only + Has no translation by Carver. Starting note and first notes are pitches as Zahn prints the tune, in his key, not as a modern hymnal may set it; type first notes with spaces (B A G, Bb A G, or German fis/es); the octave is ignored. “Own tune” means Zahn prints the tune under the original hymn (it first appeared with it); “only borrowed” means the original had no tune of its own: every melody it was sung to was first printed with another text; “another melody” is a tune the original does not have. Tune years narrow to those tunes. “Originals” are the hymns at the top of a family tree, whatever their tune; a text with no original linked counts as an original. The year is the date the source gives for the text (Zahn\'s earliest tune year for German texts). Copyright status is guidance from print dates and death dates, not legal advice: see <a href="#about">About</a>.</span></div></details>' +
      '<div id="results"></div></div>' +
      '<aside class="browse card"><div><h3>Browse tunes</h3><ul><li><a href="#tunes-az">By first line, A–Z</a></li>' +
      '<li><a href="#tunes-zahn">By Zahn number</a></li><li><a href="#tunes-meter">By meter</a></li><li><a href="#tunes-nordic">Nordic tunes</a> (not in Zahn)</li><li><a href="#sources-zahn">Zahn\'s sources</a>: the books the melodies come from</li></ul></div>' +
      '<div><h3>Browse texts</h3><ul><li><a href="#people">Authors and translators</a></li><li><a href="#hymnals">Hymnals</a></li></ul></div>' +
      '<div><h3>Tools</h3><ul><li><a href="#melody">Melody search</a>: play a few notes, find the Zahn tunes that open that way</li>' +
      '<li><a href="#compare">Compare two hymnals</a>: shared hymns and tunes</li><li><a href="#open">Open questions</a>: links still marked probable or check</li><li><a href="#convert">Tune number converter</a>: a number in one chorale book, found in the others</li><li><a href="#untranslated">Never translated</a>: originals with no translation yet</li></ul></div>' +
      '<div><h3>In the index</h3><div class="stats">' +
      '<div><b>' + fmt(m.tunes) + '</b>Zahn tunes</div><div><b>' + fmt(S.nordic.list.length) + '</b>Nordic tunes</div><div><b>' + fmt(L.de || 0) + '</b>German texts</div>' +
      '<div><b>' + fmt(L.en || 0) + '</b>English texts</div><div><b>' + fmt((L.da || 0) + (L.no || 0) + (L.nn || 0) + (L.sv || 0)) + '</b>Scandinavian texts</div>' +
      '<div><b>' + fmt((L.fi || 0) + (L.is || 0) + (L.fo || 0) + (L.cs || 0) + (L.sk || 0) + (L.pl || 0) + (L.es || 0)) + '</b>Finnish, Icelandic, Czech …</div><div><b>' + fmt(m.links) + '</b>text–tune links</div>' +
      '</div></div></aside></div>');
    var q = $('#q', v);
    q.value = S.state.q || '';
    var timer;
    function go() { S.state.q = q.value; S.state.lim = 60; runSearch(q.value); }
    q.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(go, 150); });
    $('#sform', v).addEventListener('submit', function (e) { e.preventDefault(); go(); });
    function readFilters() {
      f.langs = Array.prototype.slice.call(v.querySelectorAll('input[name="fl"]:checked')).map(function (x) { return x.value; });
      f.origin = $('#f-origin', v).value; f.hymnal = $('#f-hymnal', v).value; f.author = $('#f-author', v).value.trim();
      f.hymnalNot = $('#f-hymnal-not', v).checked; f.authorNot = $('#f-author-not', v).checked;
      f.trMode = $('#f-trmode', v).value; f.trBy = $('#f-trby', v).value.trim();
      f.start = $('#f-start', v).value; f.notes = $('#f-notes', v).value.trim();
      f.meter = $('#f-meter', v).value.trim(); f.tune = $('#f-tune', v).value; f.link = $('#f-link', v).value; f.fam = $('#f-fam', v).value; f.fit = $('#f-fit', v).value;
      f.from = $('#f-from', v).value.trim(); f.to = $('#f-to', v).value.trim(); f.pd = $('#f-pd', v).value; f.tfrom = $('#f-tfrom', v).value.trim(); f.tto = $('#f-tto', v).value.trim();
    }
    $('#f-apply', v).addEventListener('click', function () { readFilters(); go(); });
    v.querySelectorAll('#adv select, #adv input[type="checkbox"]').forEach(function (el) { el.addEventListener('change', function () { readFilters(); go(); }); });
    v.querySelectorAll('#adv input[type="text"]').forEach(function (el) { el.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); readFilters(); go(); } }); });
    $('#f-clear', v).addEventListener('click', function () { S.state.f = blankFilters(); viewHome(); });
    if (q.value || filtersOn(f)) runSearch(q.value); else showExamples();
    if (window.matchMedia('(min-width: 700px)').matches) q.focus();
  }

  function showExamples() {
    var ex = ['DE-04097', 'DE-00295', 'NO-0001', 'DA-0402', 'FI-0001'].filter(T);
    $('#results').innerHTML = '<div class="section"><h2 class="h3">Try one</h2><ul class="rows">' + ex.map(textRow).join('') + '</ul></div>';
  }

  function textRow(id, via) {
    var t = T(id);
    return '<li>' + langChip(t[1]) + '<div class="main"><span class="first">' + textLink(id) + '</span>' + badge(t[6]) + originalChip(t) +
      (flagVal(t, 'dup:') ? ' <span class="badge n">duplicate</span>' : '') + '</div>' +
      '<div class="sub">' + esc(who(t)) + (t[3] ? ' · ' : '') + '<span class="id">' + esc(id) + '</span>' +
      (t[5] && T(t[5]) ? ' · from ' + esc(LANGS[T(t[5])[1]] || '') + ' “' + esc(T(t[5])[2]) + '”' : '') + (typeof via === 'string' && via ? ' · also printed “' + esc(via) + '”' : '') + '</div></li>';
  }
  function tuneRow(no) {
    var u = S.tunes[no];
    return '<li><span class="lang tune">Vol. ' + esc(u[1]) + '</span><div class="main">' + tuneLink(no) + ' <span class="first">' + esc(u[5]) + '</span></div>' +
      '<div class="sub">' + esc([u[7], u[9], u[4]].filter(Boolean).join(' · ')) + '</div></li>';
  }

  // "en-05224", "EN 5224", "de295" -> a text ID that exists
  function idFromQuery(raw) {
    var m = /^\s*([a-z]{2})[\s\-_.]*0*(\d{1,5})\s*$/i.exec(raw);
    if (!m) return '';
    var pre = m[1].toUpperCase(), n = m[2];
    for (var w = 4; w <= 5; w++) {
      var id = pre + '-' + (new Array(Math.max(0, w - n.length) + 1).join('0')) + n;
      if (T(id)) return id;
    }
    return '';
  }
  // The language of the text at the top of the family tree: what started it all.
  // A text with no earlier original identified counts as the original itself.
  function originLang(t) {
    var r = T(rootOf(t[0])) || t;
    if (r[1] === 'de' && /latin|lat\./i.test(r[3] + ' ' + (r[9] || ''))) return 'la';
    return r[1];
  }
  // A non-German text at the top of its tree is an original only by default unless the
  // data states it ("Danish original", not marked probable): an earlier source may yet turn up.
  function originUnsure(r) {
    if (!r || r[5] || r[1] === 'de') return false;
    var b = String(r[9] || '');
    return !(/^\s*[A-Za-z]+ original\b/.test(b) && !/^\s*[A-Za-z]+ original\s*\|\s*probable/.test(b));
  }
  function byName(id, na) {
    var t = T(id);
    if (!t || !na) return false;
    if (t.na.indexOf(na) >= 0) return true;
    return (S.pByText[id] || []).some(function (p) { return p.n.indexOf(na) >= 0; });
  }
  // duplicate rows and other spellings of the same text share their translations
  var famAlias = null;
  function aliases(id) {
    if (!famAlias) {
      famAlias = {};
      S.tlist.forEach(function (t) {
        ['dup:', 'same:'].forEach(function (p) {
          var v = flagVal(t, p);
          if (v) { (famAlias[v] = famAlias[v] || []).push(t[0]); (famAlias[t[0]] = famAlias[t[0]] || []).push(v); }
        });
      });
    }
    return famAlias[id] || [];
  }
  // true if any translation below this text (any depth) credits the name
  function hasTrBy(id, na) {
    var seen = {}, stack = [id].concat(aliases(id)), guard = 0;
    stack.forEach(function (x) { seen[x] = 1; });
    while (stack.length && guard++ < 20000) {
      var ks = S.kids[stack.pop()] || [];
      for (var i = 0; i < ks.length; i++) {
        var k = ks[i];
        if (seen[k]) continue;
        seen[k] = 1;
        if (byName(k, na)) return true;
        stack.push(k);
      }
    }
    return false;
  }
  // typed notes -> pitch classes (B, Bb, F#, fis, es; octave digits ignored)
  function notePcs(s) {
    var out = [];
    String(s || '').replace(/[,;\-–]/g, ' ').split(/\s+/).forEach(function (tok) {
      var p = /^([A-Ga-g])(#{1,2}|b{1,2}|♯|♭|is|es|s)?\d?$/.exec(tok.trim());
      if (!p) return;
      var acc = p[2] || '';
      var a = (acc === 'is' || acc === '♯') ? 1 : (acc === 'es' || acc === 's' || acc === '♭') ? -1 : acc ? (acc[0] === '#' ? acc.length : -acc.length) : 0;
      out.push(((BASE[p[1].toUpperCase()] + a) % 12 + 12) % 12);
    });
    return out;
  }
  var tunePcCache = {};
  function tunePcs(no) {
    if (tunePcCache[no]) return tunePcCache[no];
    var u = S.tunes[no];
    var r = u && u[12] ? u[12].split(/\s+/).map(midiOf).filter(function (m) { return m != null; }).map(function (m) { return ((m % 12) + 12) % 12; }) : [];
    return (tunePcCache[no] = r);
  }
  function tuneNotesOk(no, f) {
    if (!f.start && !f.notes) return true;
    var ns = tunePcs(no);
    if (!ns.length) return false;
    if (f.start && ns[0] !== +f.start) return false;
    if (f.notes) {
      var q = notePcs(f.notes);
      if (!q.length || q.length > ns.length) return false;
      for (var i = 0; i < q.length; i++) if (ns[i] !== q[i]) return false;
    }
    return true;
  }
  function matchFilters(t, f) {
    if (f.langs.length && f.langs.indexOf(t[1]) < 0) return false;
    if (f.origin) {
      var o = originLang(t);
      if (f.origin === 'none') { if (!originUnsure(T(rootOf(t[0])))) return false; }
      else if (f.origin === 'de') { if (!(o === 'de' || o === 'la')) return false; }
      else if (o !== f.origin) return false;
    }
    if (f.hymnal) {
      var inH = (S.apByText[t[0]] || []).some(function (a) { return a[1] === f.hymnal; });
      if (inH === !!f.hymnalNot) return false;
    }
    if (f.author) {
      if (byName(t[0], norm(f.author)) === !!f.authorNot) return false;
    }
    if (f.trBy) {
      if (hasTrBy(t[0], norm(f.trBy)) !== (f.trMode !== 'not')) return false;
    }
    if (f.meter && String(t[4] || '').replace(/[^0-9A-Za-z]+/g, '.').indexOf(f.meter.replace(/[^0-9A-Za-z]+/g, '.')) !== 0) return false;
    if (f.tune || f.tfrom || f.tto || f.start || f.notes) {
      var sp = tuneSplit(t[0]);
      if (f.tune === 'unk' && sp.known) return false;
      var pool = f.tune === 'own' ? sp.own : f.tune === 'borrowed' ? (sp.own.length ? [] : sp.borrowed) : f.tune === 'orig' ? sp.orig.filter(function (n) { return sp.all.indexOf(n) >= 0; }) : f.tune === 'other' ? (sp.known ? sp.other : []) : sp.all;
      if (f.tune === 'no') { if (sp.all.length) return false; }
      else if (!pool.some(function (n) { return tuneYearOk(n, f) && tuneNotesOk(n, f); })) return false;
    }
    if (f.fit && meterFit(t) !== f.fit) return false;
    if (f.fam) {
      if (f.fam === 'tr' && !t[5]) return false;
      if ((f.fam === 'orig' || f.fam === 'origk') && t[5]) return false;
      if (f.fam === 'origk' && !(S.kids[t[0]] || []).length) return false;
      if (f.fam === 'orignone' && (originalStatus(t) !== 'yes' || famIds(t[0]).length > 1 || enLinks(t).length)) return false;
      if (f.fam === 'origen' && (originalStatus(t) !== 'yes' || t[1] === 'en' || famIds(t[0]).some(function (x) { return T(x) && (T(x)[1] === 'en' || enLinks(T(x)).length); }))) return false;
    }
    if (f.link) {
      if (f.link === 'none') { if (t[5]) return false; }
      else if (f.link === 'sure') { if (!t[5] || t[6]) return false; }
      else if (t[6] !== f.link) return false;
    }
    if (f.pd) {
      var pc = t[10] || '';
      if (f.pd === 'pd' && pc !== 'pd') return false;
      if (f.pd === 'pd+' && pc !== 'pd' && pc !== 'pd70') return false;
      if (f.pd === 'cr' && pc !== 'cr') return false;
      if (f.pd === 'unk' && pc) return false;
    }
    if (f.from || f.to) {
      var y = parseInt(t[8], 10);
      if (!y) return false;
      if (f.from && y < parseInt(f.from, 10)) return false;
      if (f.to && y > parseInt(f.to, 10)) return false;
    }
    return true;
  }

  // the looser keys of a text: its first line, the project's spelling variants, and the line as other hymnals print it
  function spellKeys(t) {
    if (t.fk) return t.fk;
    var seen = {}, out = [];
    var add = function (v, own) { var k = foldSp(v, t[1]); if (k && !seen[k]) { seen[k] = 1; out.push([k, own ? '' : v]); } };
    add(t[2], true);
    flagVal(t, 'var:').split(' | ').forEach(function (v) { if (v) add(v); });
    (S.apByText[t[0]] || []).forEach(function (a) { if (a[3] && a[1] !== 'Julian') add(a[3]); });
    return (t.fk = out);
  }
  // words written together or apart: sq (no spaces) must begin where a word of n begins
  function joined(n, sq) {
    for (var i = 0; i >= 0; i = n.indexOf(' ', i + 1)) if (n.slice(i).replace(/ /g, '').indexOf(sq) === 0) return true;
    return false;
  }
  function looseMatcher(q) {
    var by = {};
    return function (t) {
      var l = t[1], k = by[l];
      if (!k) { var fq = foldSp(q, l); k = by[l] = { q: fq, sq: fq.replace(/ /g, ''), toks: fq.split(' ') }; }
      if (k.sq.length < 3) return null;
      var keys = spellKeys(t);
      for (var i = 0; i < keys.length; i++) {
        var n = keys[i][0], w = ' ' + n + ' ';
        var hit = n === k.q ? 1 : k.q.length >= 4 && n.indexOf(k.q) === 0 ? 2 : k.sq.length >= 8 && joined(n, k.sq) ? 2 :
          k.toks.every(function (x) { return w.indexOf(' ' + x + (x.length >= 4 ? '' : ' ')) >= 0; }) ? 3 : 0;
        if (hit) return [hit, keys[i][1]];
      }
      return null;
    };
  }

  function search(q, f) {
    var nq = norm(q), raw = q.trim();
    var out = { texts: [], tunes: [], people: [], via: {}, exact: 0 };
    var loose = nq.length >= 3 && !/^\d+[a-z]?$/.test(raw) ? looseMatcher(raw) : null;
    var fon = f && filtersOn(f);
    if (!nq && !fon) return out;
    var idq = idFromQuery(raw);
    if (idq && (!fon || matchFilters(T(idq), f))) out.texts.push([0, idq]);
    if (!fon) {
      if (S.tunes[raw.toLowerCase()]) out.tunes.push([0, raw.toLowerCase()]);
      if (/^\d+$/.test(raw)) S.tlistTunes.forEach(function (u) { if (u[0] !== raw && u[0].replace(/[a-z]+$/, '') === raw) out.tunes.push([1, u[0]]); });
    }
    var toks = nq ? nq.split(' ') : [];
    function score(n) {
      if (!nq) return 5;
      if (!n) return -1;
      if (n === nq) return 1;
      if (n.indexOf(nq) === 0) return 2;
      var words = ' ' + n;
      for (var i = 0; i < toks.length; i++) if (words.indexOf(' ' + toks[i]) < 0) return n.indexOf(nq) >= 0 ? 4 : -1;
      return 3;
    }
    if (!idq || fon) S.tlist.forEach(function (t) {
      if (hasFlag(t, 'nd') && !S.scholar) return;
      if (t[0] === idq) return;
      if (fon && !matchFilters(t, f)) return;
      var s = score(t.n);
      if (s < 0) { s = score(t.na); if (s >= 0) s += 4; }
      if (s < 0 && loose) { var z = loose(t); if (z) { s = 20 + z[0]; out.via[t[0]] = z[1]; } }
      if (s >= 0) { out.texts.push([s + (flagVal(t, 'dup:') ? 0.5 : 0), t[0]]); }
    });
    if (nq && !fon && !/^\d+$/.test(raw) && !idq) S.tlistTunes.forEach(function (u) { var s = score(u.n); if (s >= 0 && s < 4) out.tunes.push([s + 1, u[0]]); });
    if (nq && !fon && !/^\d+$/.test(raw) && !idq) Object.keys(S.tunenames).forEach(function (no) {
      if (!S.tunes[no]) return;
      var best = -1;
      S.tunenames[no].forEach(function (nm) { var s = score(norm(nm[0])); if (s >= 0 && s < 4 && (best < 0 || s < best)) best = s; });
      if (best >= 0 && !out.tunes.some(function (x) { return x[1] === no; })) out.tunes.push([best + 1, no]);
    });
    if (nq && !fon && !/^\d+$/.test(raw) && !idq) Object.keys(S.tunelinks).forEach(function (no) {
      if (!S.tunes[no] || !S.tunelinks[no].ch) return;
      var best = -1;
      S.tunelinks[no].ch.forEach(function (c) { var s = score(norm(c[0])); if (s >= 0 && s < 4 && (best < 0 || s < best)) best = s; });
      if (best >= 0 && !out.tunes.some(function (x) { return x[1] === no; })) out.tunes.push([best + 1, no]);
    });
    if (nq && !fon && !idq) S.people.forEach(function (p) { var s = score(p.n); if (s < 0 && loose && nq.length >= 5 && foldSp(p.name, 'de').split(' ').indexOf(foldSp(raw, 'de')) >= 0) s = 6; if (s >= 0) out.people.push([s, p.slug, p.t.length + p.m.length]); });
    out.exact = out.texts.filter(function (x) { return x[0] < 20; }).length;
    out.texts.sort(function (a, b) { return a[0] - b[0] || T(a[1])[2].length - T(b[1])[2].length || natcmp(a[1], b[1]); });
    out.tunes.sort(function (a, b) { return a[0] - b[0] || natcmp(a[1], b[1]); });
    out.people.sort(function (a, b) { return a[0] - b[0] || b[2] - a[2]; });
    return out;
  }

  function runSearch(q) {
    var box = $('#results');
    if (!box) return;
    var f = S.state.f || blankFilters();
    if (!q.trim() && !filtersOn(f)) { showExamples(); return; }
    var r = search(q, f);
    S.state.last = r;
    var lim = S.state.lim || 60;
    var h = '';
    if (r.people.length) {
      h += '<div class="section"><h2 class="h3">Authors, translators, composers <span class="count">' + r.people.length + '</span></h2><p>' +
        r.people.slice(0, 12).map(function (p) { var P = S.pBySlug[p[1]]; return '<a href="#person-' + P.slug + '">' + esc(P.name) + '</a> <span class="muted">(' + p[2] + ')</span>'; }).join(' · ') + '</p></div>';
    }
    h += '<div class="section"><h2 class="h3">Texts <span class="count">' + fmt(r.texts.length) + (filtersOn(f) ? ' (filtered)' : '') + '</span></h2>';
    if (r.texts.length) {
      var shown = r.texts.slice(0, lim), near = r.texts.length - r.exact;
      var ex = shown.filter(function (x) { return x[0] < 20; }), lo = shown.filter(function (x) { return x[0] >= 20; });
      if (ex.length) h += '<ul class="rows">' + ex.map(function (x) { return textRow(x[1]); }).join('') + '</ul>';
      if (lo.length) h += '<h4 class="near">' + (r.exact ? 'Also found' : 'Found') + ' with another spelling or wording <span class="count">' + fmt(near) + '</span></h4><ul class="rows">' +
        lo.map(function (x) { return textRow(x[1], r.via[x[1]]); }).join('') + '</ul>';
    }
    else h += '<p class="muted">No text matches' + (q.trim() ? ' “' + esc(q) + '”' : '') + (filtersOn(f) ? ' with these filters' : '') + '. Try fewer words or fewer filters.</p>';
    h += '<div class="result-tools">' + (r.texts.length > lim ? '<button class="btn" id="more">Show ' + Math.min(200, r.texts.length - lim) + ' more</button>' : '') +
      (r.texts.length ? '<button class="btn" id="xlsx">Export ' + fmt(r.texts.length) + ' texts to Excel</button>' : '') +
      '<button class="btn" id="totop">↑ Back to top</button><span class="muted" id="xlsx-note" style="font-size:var(--t-sm)"></span></div></div>';
    if (r.tunes.length) h += '<div class="section"><h2 class="h3">Tunes <span class="count">' + fmt(r.tunes.length) + '</span></h2><ul class="rows">' +
      r.tunes.slice(0, 30).map(function (x) { return tuneRow(x[1]); }).join('') + '</ul>' +
      (r.tunes.length > 30 ? '<p class="muted">First 30 shown. Narrow the search, or <a href="#tunes-az">browse the tunes</a>.</p>' : '') + '</div>';
    box.innerHTML = h;
    var mb = $('#more');
    if (mb) mb.addEventListener('click', function () { S.state.lim = lim + 200; runSearch(q); });
    $('#totop').addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); var qq = $('#q'); if (qq) qq.focus({ preventScroll: true }); });
    var xb = $('#xlsx');
    if (xb) xb.addEventListener('click', function () { exportXlsx(r.texts.map(function (x) { return x[1]; }), q); });
  }

  function exportRows(ids) {
    return ids.map(function (id) {
      var t = T(id), o = t[5] ? T(rootOf(id)) : null, par = t[5] ? T(t[5]) : null;
      var tunes = (S.byText[id] || []).filter(function (l) { return l[3] !== 'x'; }).map(function (l) { return l[1]; });
      var seen = {}; tunes = tunes.filter(function (x) { if (seen[x]) return false; seen[x] = 1; return true; });
      return {
        'ID': id, 'Language': LANGS[t[1]] || t[1], 'First line': t[2],
        'Author / translator': (S.pByText[id] || []).map(function (p) { return p.name; }).join('; ') || stripDates(t[3]),
        'Credit as printed': t[3], 'Meter': t[4], 'Year': (t[8] && hasFlag(t, 'yb') ? 'by ' : '') + t[8], 'Copyright status (guidance)': PDLABEL[t[10] || ''], 'Copyright basis': t[11] || '',
        'Translated from (ID)': t[5] || '', 'Translated from (first line)': par ? par[2] : '',
        'Link to original': t[5] ? (BADGE[t[6]] || 'from the source') : '',
        'Original (root) ID': o ? o[0] : '', 'Original (root) first line': o ? o[2] : '', 'Original language': o ? (LANGS[o[1]] || o[1]) : '',
        'Zahn tunes': tunes.join(' '),
        'First notes of first tune (Zahn)': tunes.length && S.tunes[tunes[0]] ? (S.tunes[tunes[0]][12] || '') : '',
        'Original\'s melodies': (function () { var sp = tuneSplit(id); return sp.orig.filter(function (n) { return sp.all.indexOf(n) >= 0; }).join(' '); })(),
        'Own tune': (function () { return tuneSplit(id).own.join(' '); })(),
        'Borrowed tunes': (function () { return tuneSplit(id).borrowed.join(' '); })(),
        'Place in family': T(id)[5] ? 'translation' : 'original',
        'Other melodies': (function () { var sp = tuneSplit(id); return sp.known ? sp.other.join(' ') : ''; })(), 'Hymnals': (S.apByText[id] || []).map(function (a) { return a[1] + ' ' + a[2]; }).join('; '),
        'Page': SITE + '#text-' + id
      };
    });
  }
  function exportXlsx(ids, q) {
    var note = $('#xlsx-note');
    function write() {
      try {
        var ws = window.XLSX.utils.json_to_sheet(exportRows(ids));
        ws['!cols'] = [10, 10, 48, 28, 28, 14, 6, 12, 40, 14, 12, 40, 12, 18, 30, 40].map(function (w) { return { wch: w }; });
        var wb = window.XLSX.utils.book_new();
        window.XLSX.utils.book_append_sheet(wb, ws, 'Search results');
        var meta = window.XLSX.utils.aoa_to_sheet([['Tunes and Texts: Lutheran Hymns in German, Scandinavian and English'], ['Search', q || ''], ['Filters', JSON.stringify(S.state.f)],
          ['Exported', new Date().toISOString().slice(0, 10)], ['Release', S.meta.release + ', ' + S.meta.base], ['License', 'CC0 for the project\'s own work; first lines and credits remain subject to their sources\' terms']]);
        window.XLSX.utils.book_append_sheet(wb, meta, 'About');
        window.XLSX.writeFile(wb, 'Tunes_and_Texts_search_' + new Date().toISOString().slice(0, 10) + '.xlsx');
        if (note) note.textContent = /github\.io$|localhost/.test(location.hostname) ? 'Downloaded.' : 'Saved — if nothing downloaded, this preview blocks downloads; the live site allows them.';
      } catch (e) { if (note) note.textContent = 'Export failed: ' + e.message; }
    }
    if (window.XLSX) return write();
    if (note) note.textContent = 'Preparing the file…';
    var sc = document.createElement('script');
    sc.src = 'https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js';
    sc.onload = write;
    sc.onerror = function () { if (note) note.textContent = 'The Excel library could not be loaded.'; };
    document.head.appendChild(sc);
  }

  function viewText(id) {
    var t = T(id);
    if (!t) return viewMissing('No text with the ID ' + id + '.');
    setTitle(t[2]);
    S.current = { kind: 'text', id: id, label: t[2] };
    var root = rootOf(id), parent = t[5];
    var notes = [];
    var dup = flagVal(t, 'dup:');
    if (dup) notes.push('<div class="notice">This row is a duplicate, kept for the record. Use ' + textLink(dup) + ' <span class="id">' + esc(dup) + '</span>.</div>');
    var same = flagVal(t, 'same:');
    if (same && T(same)) notes.push('<div class="notice amber">Same text as ' + textLink(same) + ' <span class="id">' + esc(same) + '</span> (another spelling or printing).</div>');
    if (hasFlag(t, 'nd')) notes.push('<div class="notice">Kept for the record: this row is not a hymn first line (an import artefact or heading).</div>');
    if (hasFlag(t, 'weltl')) notes.push('<div class="notice">Zahn marks this as a secular song (<i>weltl.</i>) in his register.</div>');
    if (hasFlag(t, 'title')) notes.push('<div class="notice amber">A title, not a first line.</div>');
    if (hasFlag(t, 'notr')) notes.push('<div class="notice amber">Not a translation of a German text.</div>');
    if (originUnsure(t)) notes.push('<div class="notice amber scholar-only">No earlier original has been identified, so this text counts as the original of its family. That status is not confirmed: an earlier (often German) source may still turn up.' +
      (t[9] ? ' Basis: ' + esc(t[9]) : '') + '</div>');
    if (t[6] && parent) notes.push('<div class="notice amber">The link to the original is <b>' + BADGE[t[6]] + '</b>.' +
      (t[9] ? ' <span class="scholar-only">Basis: ' + esc(t[9]) + '</span>' : ' Turn on scholar view to see the evidence.') + '</div>');
    var wr = flagVal(t, 'wr:');
    var people = S.pByText[id] || [];
    var auth = people.length ? people.map(function (p) { return '<a href="#person-' + p.slug + '">' + esc(p.name) + '</a>'; }).join('; ') +
      (t[3] && !wr ? ' <span class="scholar-only">(as printed: ' + esc(t[3]) + ')</span>' : '')
      : esc(stripDates(t[3]));
    var ext = extLinks(t).map(function (l) { return '<a href="' + esc(l[1]) + '" rel="noopener">' + esc(l[0]) + '</a>'; }).join('');

    // tunes: this text's own links, else the nearest original's
    var ls = S.byText[id] || [], via = '';
    if (!ls.length) {
      var cur = parent, guard = 0;
      while (cur && T(cur) && guard++ < 8) {
        if ((S.byText[cur] || []).length) { ls = S.byText[cur]; via = cur; break; }
        cur = T(cur)[5];
      }
    }
    var tunesHtml = ls.length ? (via ? '<p class="muted">No tune is recorded for this text itself. These are the tunes of its original, ' + textLink(via) + ' <span class="id">' + esc(via) + '</span>.</p>' : '') + tuneRows(ls)
      : (S.nordic.byText[id] ? '' : '<p class="muted">No tune is recorded for this text' + (t[1] !== 'de' && !parent && !flagVal(t, 'orig:') && originalStatus(t) !== 'yes' ? ' (its original is not identified)' : '') + '.</p>');

    var ap = (S.apByText[id] || []).slice().sort(function (a, b) { return natcmp(a[1], b[1]) || natcmp(a[2], b[2]); });
    var apHtml = ap.length ? '<ul class="plain">' + ap.map(function (a) {
      var h = S.hymByCode[a[1]];
      return '<li><a href="#hymnal-' + h.slug + '">' + esc(h.name) + '</a> ' + (a[7] ? '<a class="mono" href="' + esc(a[7]) + '" rel="noopener">' + esc(a[2]) + ' (scan)</a>' : '<span class="mono">' + esc(a[2]) + '</span>') +
        (a[3] && norm(a[3]) !== t.n ? ' <span class="muted">“' + esc(a[3]) + '”</span>' : '') +
        (a[4] ? ' · printed with ' + a[4].split(' ').map(tuneLink).join(', ') + badge(a[6]) : '') + '</li>';
    }).join('') + '</ul>' : '<p class="muted">Not in any of the indexed hymnals.</p>';
    var treeSize = countTree(root, 0);

    view('<div class="crumbs"><a href="#home">Search</a><span>›</span><span>' + esc(LANGS[t[1]] || t[1]) + ' text</span><span class="id">' + esc(id) + '</span></div>' +
      '<div class="record-head">' + '<div>' + langChip(t[1]) + ' <span class="muted">' + esc(LANGS[t[1]] || '') + '</span></div>' +
      '<h1>' + esc(t[2]) + originalChip(t) + '</h1><div class="meta">' + (auth ? '<span><b>' + (wr === 'o' ? 'Author of the older text' : wr === 'p' ? '<span title="The sources are not certain">Author (probable)</span>' : t[1] === 'de' || (!parent && !/^translation of /i.test(t[9] || '')) ? 'Author' : 'Translator / credit') + ':</b> ' + auth + '</span>' : '') +
      (t[4] ? '<span><b>Meter:</b> <a href="#meter-' + t[4].replace(/[^0-9A-Za-z]+/g, '-') + '">' + esc(t[4]) + '</a> ' + meterFitHtml(t) + '</span>' : '') +
      (t[8] ? '<span' + (hasFlag(t, 'yb') ? ' title="The latest it can be: for example a book that prints it, or the writer\'s death"><b>Year:</b> by ' : '><b>Year:</b> ') + esc(t[8]) + '</span>' : '') + '<span class="pd pd-' + (t[10] || 'unk') + '" title="' + esc(t[11] || 'No print date or death date known') + '">' + PDLABEL[t[10] || ''] + '</span>' + '<span class="id">' + esc(id) + '</span></div>' +
      (ext ? '<div class="extlinks">' + ext + '</div>' : '') + notes.join('') + '</div>' +
      '<div class="two"><div class="section"><h2>Family of translations <span class="count">' + treeSize + ' text' + (treeSize === 1 ? '' : 's') + '</span></h2>' +
      (flagVal(t, 'orig:') ? '<p class="muted">Original, not in these lists (' + esc(flagVal(t, 'orig:').split('|')[0]) + '): <i>' + esc(flagVal(t, 'orig:').split('|').slice(1).join('|')) + '</i>.</p>' : treeSize === 1 && !enLinks(t).length ? '<p class="muted">No translation or original of this text is recorded yet.</p>' : '') +
      '<ul class="tree">' + nodeHtml(root, id, 0) + '</ul>' + enLinksHtml(t) + '</div>' +
      '<div class="section"><h2>Tunes</h2>' + tunesHtml + nordicForText(id) + '<h2>In hymnals</h2>' + apHtml + cpdlTextHtml(id) + '</div></div>' +
      familyTunesHtml(id) + '<div id="inbooks"></div><div id="journey"></div>' +
      '<div class="section scholar-only"><h2>Source record</h2><div class="record-src" id="rec"></div></div>');
    if (window.TTCharts) window.TTCharts.journey(id, $('#journey'));
    if (window.TTCharts) window.TTCharts.hymnalStrip(id, $('#inbooks'));
    if (S.scholar) renderDetails(id, $('#rec'));
  }
  function countTree(id, d) {
    if (d > 8) return 1;
    return 1 + kidsOf(id).reduce(function (s, k) { return s + countTree(k, d + 1); }, 0);
  }

  // incipit → ABC (pitches only, as whole notes, under Zahn's key signature)
  var KEYS = { '0': 'C', '1#': 'G', '2#': 'D', '3#': 'A', '4#': 'E', '5#': 'B', '6#': 'F#', '7#': 'C#',
    '1b': 'F', '2b': 'Bb', '3b': 'Eb', '4b': 'Ab', '5b': 'Db', '6b': 'Gb', '7b': 'Cb' };
  function keyAlts(ks) {
    var m = /^(\d)([#b])/.exec(ks || ''), alt = {};
    if (!m) return alt;
    var order = m[2] === '#' ? 'FCGDAEB' : 'BEADGCF';
    for (var i = 0; i < +m[1]; i++) alt[order[i]] = m[2] === '#' ? 1 : -1;
    return alt;
  }
  // sharps, flats and naturals as Zahn prints them (2026-12-31): a sign counts for its own note and for the same note repeated right after it, up to the bar line; then the key signature holds again.
  // His pages were read for this: he prints an altered note's sign anew each time and hardly ever a sign that only takes back an earlier one. The few places where he does print one: KEEP (note numbers)
  var KEEP = { '77': [30], '92': [29], '29': [27], '34': [40], '93': [25], '130': [19], '152': [24], '199': [25], '219': [21], '311': [14], '501': [21], '516': [4], '557': [10], '739': [24], '785': [19], '848': [37, 39], '981': [18], '1001': [26], '1108': [25], '1487': [40], '1534': [24], '1535': [35], '1760': [23], '1841a': [46], '1898': [20], '2003': [8], '2088': [24], '2261': [39], '2404': [20], '2456': [17], '2896': [29], '2950': [11], '3227': [25], '3361b': [17], '3517': [40], '3598': [36], '3649': [13], '3663': [18], '3921': [28], '3930': [22], '4067': [34], '4211': [21], '4238': [27], '4354': [9], '4394': [7], '4400': [28], '4505b': [28], '4547': [20], '4643': [25], '4648': [32], '4676': [24], '4728': [38], '4844': [22], '4850': [50], '4869': [48], '4881': [18, 24], '4903': [11], '4922': [37], '4983a': [28], '5147': [19], '5185': [39], '5489': [35], '5530': [38], '5534': [27], '5597': [30], '5702': [49], '5781': [9], '5804': [57], '5826a': [26], '5829': [34], '5876': [34], '6029': [22, 34, 39], '6066a': [46], '6089b': [43], '6098': [58], '6113': [32, 47], '6177': [30], '6219': [26], '6278': [34], '6328': [8], '6346a': [8], '6346b': [8], '6346c': [10], '6369a': [29], '6529': [40], '6558': [56], '6560': [23], '6573': [28], '6584': [39], '6812': [41], '6854': [60], '6878': [24], '6960': [15], '6962': [23, 46], '6971': [15], '7048': [15], '7111d': [50], '7143': [25], '7290': [51], '7298': [9], '7300b': [40], '7321': [27], '7408': [31], '7437': [34], '7478b': [52], '7488': [53, 61], '7583': [22], '7623': [39], '7644': [25], '7657b': [39], '7673': [50], '7712': [49], '7727b': [29], '7727c': [45], '7728': [9], '7754': [43], '7757': [45], '7768': [41], '7809': [37], '7840': [56], '7998': [14], '8006': [5], '8022': [26], '8028': [26], '8057': [39], '8084': [57], '8173': [34], '8264': [9], '8322': [84], '8398': [120], '8401': [41], '8418': [41], '8471': [62], '8496': [17], '8520': [82] };
  function signs(ka, keep) {
    var last = null, n = 0;
    return { bar: function () { last = null; }, need: function (L, o, a) {   // does this note carry a sign?
      var sk = L + o, cur = last && last[0] === sk ? last[1] : (ka[L] || 0); last = [sk, a]; n++;
      return a !== cur || (keep || []).indexOf(n) >= 0;
    } };
  }
  function toAbc(notes, ks, no) {
    var m = /^(\d[#b]|0)/.exec(ks || '');
    var key = m ? KEYS[m[1]] : 'C';
    var sg = signs(keyAlts(ks), KEEP[no]), out = [];
    (notes || '').split(/\s+/).forEach(function (n) {
      var p = /^([A-G])(#{1,2}|b{1,2})?(\d)$/.exec(n);
      if (!p) return;
      var L = p[1], a = p[2] ? (p[2][0] === '#' ? p[2].length : -p[2].length) : 0, o = +p[3];
      var mark = '';
      if (sg.need(L, o, a)) mark = a === 0 ? '=' : a > 0 ? new Array(a + 1).join('^') : new Array(-a + 1).join('_');
      var s = o >= 5 ? L.toLowerCase() + new Array(o - 4).join("'") : L + new Array(5 - o).join(',');
      out.push(mark + s);
    });
    return 'X:1\nM:none\nL:1/1\nK:' + key + ' clef=treble\n' + out.join(' ') + ' |]\n';
  }
  // opening with note lengths (2026-12-28). signs: B 1 2 4 8 16 32 = breve … 32nd, "." dotted, "t" of a triplet, r = rest, | = bar line, g = small ornament note, c = chant note without length
  var QL = { B: 8, '1': 4, '2': 2, '4': 1, '8': 0.5, '16': 0.25, '32': 0.125 };
  function readLengths(notes, lens) {
    var ns = (notes || '').split(/\s+/).filter(Boolean), k = 0, bad = false;
    var out = (lens || '').split(/\s+/).filter(Boolean).map(function (t) {
      if (t.indexOf('|') >= 0) return { bar: true, rep: t.replace('|:|', '|') === '|' ? '' : t };
      var rest = t[0] === 'r', b = rest ? t.slice(1) : t, o = { rest: rest, base: b.replace(/[.t]$/, ''), dot: /\.$/.test(b), tri: /t$/.test(b), grace: b === 'g', chant: b === 'c' };
      if (!rest) { var p = /^([A-G])(#{1,2}|b{1,2})?(\d)$/.exec(ns[k++] || ''); if (!p) { bad = true; return o; } o.L = p[1]; o.a = p[2] ? (p[2][0] === '#' ? p[2].length : -p[2].length) : 0; o.o = +p[3]; }
      o.q = o.grace ? 0 : o.chant ? 1 : (QL[o.base] || 0) * (o.dot ? 1.5 : o.tri ? 2 / 3 : 1);
      if (!o.grace && !o.chant && !QL[o.base]) bad = true;
      return o;
    });
    return bad || k !== ns.length || !out.length ? null : out;
  }
  // whole melody (2026-12-29): start a new line where Zahn does; on a narrow screen after about ten notes
  function lineBreaks(sq, ends, narrow) {
    var n = 0, run = 0, total = sq.filter(function (x) { return x.L; }).length;
    sq.forEach(function (x, i) {
      if (!x.L) return;
      n++; run++;
      if (n < total && (narrow ? run >= 8 && total - n > 2 && (sq[i + 1].bar || run >= 11) : ends.indexOf(n) >= 0)) {
        var j = i; while (sq[j + 1] && !sq[j + 1].L && (sq[j + 1].bar || narrow || sq[j + 1].rest)) j++;
        sq[j].br = true; run = 0;
      }
    });
    return sq;
  }
  function lowTune(sq) {   // a melody printed for a low voice: show it in the bass clef
    var m = sq.filter(function (x) { return x.L; }).map(function (x) { return midiOf(x.L + x.o); }).sort(function (a, b) { return a - b; });
    return m.length > 0 && m[m.length >> 1] < 57;
  }
  function timeOf(ts) {   // only where one time holds for the whole line
    ts = (ts || '').trim();
    if (ts === 'C' || /^C \(/.test(ts)) return { abc: 'C', b: 4, t: 4, sym: 'common' };
    if (ts === '¢' || /^¢ \(/.test(ts)) return { abc: 'C|', b: 2, t: 2, sym: 'cut' };
    var m = /^(\d+)\/(\d+)$/.exec(ts);
    return m ? { abc: ts, b: +m[1], t: +m[2] } : null;
  }
  function abcLengths(sq, ks, ts, no) {
    var m = /^(\d[#b]|0)/.exec(ks || ''), key = m ? KEYS[m[1]] : 'C', sg = signs(keyAlts(ks), KEEP[no]), out = '', tm = timeOf(ts), beat = tm && tm.t === 8 ? 1.5 : 1, run = 0, tri = 0;
    var F = { 8: '8', 4: '4', 2: '2', 1: '', 0.5: '/2', 0.25: '/4', 0.125: '/8', 12: '12', 6: '6', 3: '3', 1.5: '3/2', 0.75: '3/4', 0.375: '3/8', 0.1875: '3/16' };
    sq.forEach(function (x, i) {
      if (x.bar) { out += ' ' + ({ ':|': ':|', '|:': '|:', ':||:': '::' }[x.rep] || '|') + (x.br ? '\n' : ' '); sg.bar(); run = 0; tri = 0; return; }
      var s = '';
      if (x.rest) s = 'z';
      else {
        if (sg.need(x.L, x.o, x.a)) s = x.a === 0 ? '=' : x.a > 0 ? new Array(x.a + 1).join('^') : new Array(-x.a + 1).join('_');
        s += x.o >= 5 ? x.L.toLowerCase() + new Array(x.o - 4).join("'") : x.L + new Array(5 - x.o).join(',');
      }
      if (x.grace) { out += '{' + s + '}'; return; }
      if (x.chant) { out += ' ' + s + '4'; return; }
      var v = QL[x.base] * (x.dot ? 1.5 : 1);
      if (x.tri) { if (!tri) { for (var n = 0; n < 3 && sq[i + n] && sq[i + n].tri; n++); s = '(3:2:' + n + s; tri = n; } tri--; }
      var short = v < 1 && !x.rest;
      // short notes hang together within one beat
      out += (short && run > 0.001 && Math.abs(run / beat - Math.round(run / beat)) > 0.001 ? '' : ' ') + s + F[v] + (x.br ? '\n' : '');
      run = short ? run + x.q : 0;
    });
    var end = sq[sq.length - 1].bar ? '' : ' ';
    return 'X:1\nM:' + (tm ? tm.abc : 'none') + '\nL:1/4\nK:' + key + ' clef=' + (lowTune(sq) ? 'bass' : 'treble') + '\n' + out.trim() + end + '\n';
  }
  function drawIncipit(el, notes, ks, small, lens, ts, no) {
    if (!el || !window.ABCJS) return false;
    var sq = lens ? readLengths(notes, lens) : null;
    try {
      window.ABCJS.renderAbc(el, sq ? abcLengths(sq, ks, ts, no) : toAbc(notes, ks, no), { responsive: 'resize', staffwidth: small ? 520 : 760, scale: small ? 0.8 : 1,
        paddingtop: 0, paddingbottom: 0, paddingleft: 0, paddingright: 0, add_classes: true });
    } catch (e) { el.textContent = notes; }
    return !!sq;
  }
  // the opening as a MusicXML file
  function toMusicXml(no, u, whole) {
    var sq = whole ? readLengths(whole[0], whole[1]) : readLengths(u[12], u[21]);
    if (!sq) return '';
    var NAME = { B: 'breve', '1': 'whole', '2': 'half', '4': 'quarter', '8': 'eighth', '16': '16th', '32': '32nd' }, D = 24, tm = timeOf(u[11]), low = lowTune(sq);
    var km = /^(\d)([#b])/.exec(u[10] || ''), sg = signs(keyAlts(u[10]), KEEP[no]), bars = [[]];
    sq.forEach(function (x) {   // repeat signs belong to the bar before (:|) or after (|:)
      if (!x.bar) { bars[bars.length - 1].push(x); return; }
      var cur = bars[bars.length - 1];
      if (/^:/.test(x.rep || '') && cur.length) cur.back = true;
      if (cur.length) bars.push([]);
      if (/:$/.test(x.rep || '')) bars[bars.length - 1].fwd = true;
    });
    bars = bars.filter(function (b) { return b.length; });
    var full = tm ? tm.b * 4 / tm.t : 0, sum = function (b) { return b.reduce(function (s, x) { return s + x.q; }, 0); };
    var up = bars.length > 1 && sum(bars[0]) < (full || sum(bars[1])) - 0.01, no1 = up ? 0 : 1, X = '';
    bars.forEach(function (b, i) {
      sg.bar(); var even = full && Math.abs(sum(b) - full) < 0.01;
      X += '    <measure number="' + (i + no1) + '"' + (i === 0 && up ? ' implicit="yes"' : '') + '>\n';
      if (!i) X += '      <attributes><divisions>' + D + '</divisions><key><fifths>' + (km ? (km[2] === '#' ? +km[1] : -km[1]) : 0) + '</fifths></key>' +
        (tm ? '<time' + (tm.sym ? ' symbol="' + tm.sym + '"' : '') + '><beats>' + tm.b + '</beats><beat-type>' + tm.t + '</beat-type></time>' : '<time print-object="no"><senza-misura/></time>') +
        '<clef><sign>' + (low ? 'F' : 'G') + '</sign><line>' + (low ? 4 : 2) + '</line></clef></attributes>\n';
      if (b.fwd) X += '      <barline location="left"><bar-style>heavy-light</bar-style><repeat direction="forward"/></barline>\n';
      b.forEach(function (x, j) {
        var s = '      <note>' + (x.grace ? '<grace/>' : ''), acc = '';
        if (x.rest) s += '<rest/>';
        else {
          s += '<pitch><step>' + x.L + '</step>' + (x.a ? '<alter>' + x.a + '</alter>' : '') + '<octave>' + x.o + '</octave></pitch>';
          if (sg.need(x.L, x.o, x.a)) { acc = '<accidental>' + ({ '0': 'natural', '1': 'sharp', '2': 'double-sharp', '-1': 'flat', '-2': 'flat-flat' })[x.a] + '</accidental>'; }
        }
        if (!x.grace) s += '<duration>' + Math.round(x.q * D) + '</duration>';
        s += '<voice>1</voice><type>' + (x.grace ? 'eighth' : x.chant ? 'quarter' : NAME[x.base]) + '</type>' + (x.dot ? '<dot/>' : '') + acc;
        if (x.tri) s += '<time-modification><actual-notes>3</actual-notes><normal-notes>2</normal-notes></time-modification>';
        if (x.chant) s += '<stem>none</stem>';
        X += s + '</note>\n';
      });
      if (b.back || (whole && i === bars.length - 1)) X += '      <barline location="right"><bar-style>light-heavy</bar-style>' + (b.back ? '<repeat direction="backward"/>' : '') + '</barline>\n';
      X += '    </measure>\n';
    });
    return '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">\n<score-partwise version="4.0">\n' +
      '  <work><work-title>' + esc('Zahn ' + no + ': ' + (u[5] || '')) + '</work-title></work>\n  <movement-title>' + esc('Zahn ' + no + (whole ? '' : ' (opening)')) + '</movement-title>\n' +
      '  <identification><rights>CC0 1.0</rights><encoding><software>Tunes and Texts</software></encoding><source>' + esc('Johannes Zahn, Die Melodien der deutschen evangelischen Kirchenlieder, vol. ' + u[1] + ', p. ' + u[2] + ', no. ' + no + (whole ? '. Whole melody, read by program from the scanned page; not checked note by note.' : '. Opening notes only.')) + '</source></identification>\n' +
      '  <part-list><score-part id="P1"><part-name>Melody</part-name></score-part></part-list>\n  <part id="P1">\n' + X + '  </part>\n</score-partwise>\n';
  }
  function saveText(name, text, type) {
    var a = document.createElement('a'), url = URL.createObjectURL(new Blob([text], { type: type }));
    a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
  }

  // the whole melody, read by program (2026-12-29); site-data/melodies/<n>.json holds a hundred Zahn numbers
  function wholeMelody(no, u, el) {
    var b = Math.floor(parseInt(no, 10) / 100);
    if (!el) return;
    S.whole = S.whole || {};
    if (!S.whole[b]) S.whole[b] = getJSON('melodies/' + b + '.json').catch(function () { delete S.whole[b]; return {}; });
    S.whole[b].then(function (d) {
      var w = d[no];
      if (!w || !document.body.contains(el) || !window.ABCJS) return;
      var draw = function () {
        var narrow = $('#wmel').clientWidth < 520, sq = readLengths(w[0], w[1]);
        if (!sq) return false;
        window.ABCJS.renderAbc($('#wmel'), abcLengths(lineBreaks(sq, w[2], narrow), u[10], u[11], no).replace(/\s*$/, '').replace(/([^:|])\s*\|?$/, '$1 |]') + '\n', { responsive: 'resize', staffwidth: narrow ? 400 : 760, paddingtop: 0, paddingbottom: 0, paddingleft: 0, paddingright: 0, add_classes: true });
        return true;
      };
      el.innerHTML = '<h2 style="margin-bottom:var(--s2)">Whole melody</h2><div class="incipit"><div id="wmel"></div><p class="incipit-cap"><b>Read by program, not checked note by note.</b> The opening and the final note are checked; in between, a note may be wrong' + (u[16] ? ': compare the <a href="' + esc(u[16]) + '" rel="noopener">scan</a>' : '') + '. Slurs, fermatas and small ornaments are left out. Sharps, flats and naturals stand as Zahn prints them: each counts for its own note and for the same note repeated right after it. <button type="button" class="linkish" id="wmxl">Download as MusicXML</button></p></div>';
      try { if (!draw()) { el.innerHTML = ''; return; } } catch (e) { el.innerHTML = ''; return; }
      $('#wmxl').addEventListener('click', function () { saveText('Zahn_' + no + '.musicxml', toMusicXml(no, u, w), 'application/vnd.recordare.musicxml+xml'); });
    });
  }

  function viewTune(no) {
    var u = S.tunes[no];
    if (!u) return viewMissing('No Zahn tune numbered ' + no + '.');
    setTitle('Zahn ' + no + ' · ' + u[5]);
    S.current = { kind: 'tune', id: no, label: 'Zahn ' + no + ' ' + u[5] };
    var ls = (S.byTune[no] || []).filter(function (l) { return S.scholar || l[3] !== 'x'; });
    var byGroup = [[], [], []], seen = {};
    ls.forEach(function (l) {
      var k = l[0] + '|' + RELGROUP[l[2]];
      if (seen[k]) return; seen[k] = 1;
      byGroup[RELGROUP[l[2]] || 0].push(l);
    });
    var textsHtml = byGroup.map(function (g, gi) {
      if (!g.length) return '';
      g.sort(function (a, b) { var A = T(a[0]), B = T(b[0]); return (LORDER.indexOf(A[1]) - LORDER.indexOf(B[1])) || natcmp(A[2], B[2]); });
      var lim = 80;
      return '<h3>' + ['Texts with this as their own melody', 'Texts also sung to it', 'Sung to it in hymnals and sources'][gi] + ' <span class="count">' + g.length + '</span></h3>' +
        '<ul class="rows">' + g.slice(0, lim).map(function (l) {
          var t = T(l[0]);
          return '<li>' + langChip(t[1]) + '<div class="main"><span class="first">' + textLink(l[0]) + '</span>' + badge(l[3]) + '</div>' +
            '<div class="sub">' + esc(who(t)) + (t[3] ? ' · ' : '') + '<span class="id">' + esc(l[0]) + '</span> · ' + esc(REL[l[2]] || '') + '</div>' +
            (S.ev[l[4]] ? '<div class="sub evidence">' + esc(S.ev[l[4]]) + '</div>' : '') + '</li>';
        }).join('') + '</ul>' + (g.length > lim ? '<p class="muted">' + (g.length - lim) + ' more not shown.</p>' : '');
    }).join('');
    var names = S.tunenames[no] || [];
    var listen = names.map(function (n) {
      var url = 'https://hymnary.org/search?qu=' + encodeURIComponent('tuneTitle:"' + n[0] + '" in:tunes');
      return '<a href="' + esc(url) + '" rel="noopener">' + esc(n[0]) + ' on hymnary.org</a>' + (n[1] ? ' <span class="badge c">check</span>' : '');
    });
    var chg = [], chi = {};   // files of the same tune name on one line
    ((S.tunelinks[no] || {}).ch || []).forEach(function (c) { if (!chi[c[0]]) { chi[c[0]] = [c[0], c[2], []]; chg.push(chi[c[0]]); } chi[c[0]][1] = chi[c[0]][1] && c[2]; if (c[1] && chi[c[0]][2].indexOf(c[1]) < 0) chi[c[0]][2].push(c[1]); });
    var chm = chg.map(function (c) {
      return esc(c[0]) + ' (from the <a href="http://www.hymntime.com/tch/" target="_blank" rel="noopener">Cyber Hymnal</a>' + (c[1] ? ', another form' : '') + ')' + (c[2].length ? ' · ' : '') + c[2].map(function (x, i) { return '<a href="' + esc(x) + '" download title="From the Cyber Hymnal">MIDI' + (c[2].length > 1 ? ' ' + (i + 1) : '') + '</a>'; }).join(' · ');
    });
    var zl = function (x) { return esc(x || '').replace(/Zahn (\d+[a-z]*)/, function (m, n) { return S.tunes[n] ? tuneLink(n) : m; }); };
    var also = [], ar = /(\d+[a-z]*)(?: \(([^)]*)\))?(?:, |$)/g, am;   // found by comparing the whole melodies (2026-12-31)
    while ((am = ar.exec(u[23] || ''))) if (S.tunes[am[1]]) also.push(am);
    var same = (u[15] || '').split(/[\s,;]+/).filter(function (x) { return S.tunes[x]; });
    var fact = function (k, v) { return v ? '<div><span class="k">' + k + '</span><span>' + v + '</span></div>' : ''; };
    var de = (S.byTune[no] || []).filter(function (l) { return (l[2] === 'own' || l[2] === 'supp') && T(l[0]) && T(l[0])[1] === 'de'; });
    view('<div class="crumbs"><a href="#tunes-zahn">Tunes</a><span>›</span><span>Zahn vol. ' + esc(u[1]) + '</span></div>' +
      '<div class="record-head"><div><span class="lang tune">Zahn</span> <span class="muted">Tune ' + esc(no) + '</span></div>' +
      '<h1>' + esc(u[5] || 'Zahn ' + no) + '</h1><div class="meta"><span><b>Zahn</b> ' + esc(no) + '</span>' +
      '<span><b>Vol.</b> ' + esc(u[1]) + ', p. ' + esc(u[2]) + '</span>' + '<span><a href="#convert-' + esc(no) + '">Numbers in other books</a></span>' + (u[4] ? '<span><b>Syllables:</b> ' + esc(u[4]) + '</span>' : '') + '</div>' +
      '<div class="extlinks">' + (u[16] ? '<a href="' + esc(u[16]) + '" rel="noopener">Scan: Zahn ' + esc(u[1]) + ', p. ' + esc(u[2]) + ' (archive.org)</a>' : '') + '</div></div>' +
      '<div class="two"><div class="section">' +
      (u[12] ? (u[21] ? '<div class="incipit"><div id="inc"></div><p class="incipit-cap">Opening as printed in Zahn: notes, rests and bar lines; small ornaments are mostly left out.' + (/(^| )c( |$)/.test(u[21]) ? ' Chant notes have no fixed length; they are drawn as whole notes.' : '') + (/^h/.test(u[13] || '') && u[22] !== 'medium' ? '' : ' The reading is not certain: check the scan.') + ' <button type="button" class="linkish" id="mxl">Download as MusicXML</button></p></div>' : '<div class="incipit"><div id="inc"></div><p class="incipit-cap">Opening notes as read from Zahn (pitches only' + (u[10] ? ', key signature ' + esc(u[10]) : '') + '). Reading confidence: ' + esc(u[13] || 'not given') + '. Check the scan for the rhythm.</p></div>') : '<p class="muted">No opening notes recorded.</p>') +
      '<div id="whole"></div>' +
      '<div class="card facts">' + fact('Text in Zahn', esc(u[5]) + (de.length ? ' · ' + de.slice(0, 2).map(function (l) { return textLink(l[0]); }).join(', ') : '')) +
      fact('Text author', esc(u[6])) + fact('Composer / attribution', esc(u[7]) + (S.pByTune[u[0]] ? (u[7] ? ' → ' : '') + S.pByTune[u[0]].map(function (p) { return '<a href="#person-' + p.slug + '">' + esc(p.name) + '</a>'; }).join('; ') : '')) + fact('First source', esc(u[8]) + (u[18] ? ' · ' + sourceLink(u[18]) + badge(BIBL[u[19]]) : '') + (u[20] ? ' · <a href="' + esc(u[20][0]) + '" rel="noopener" title="' + (/^later edition/.test(u[20][1]) ? 'No scan of the book Zahn cites is known; this is a later edition of the same piece' : 'Scan of the leaf or page Zahn cites, in a digitized copy') + '">▶ ' + (/^later edition/.test(u[20][1]) ? 'the tune in a ' : 'the page in the source (') + esc(u[20][1]) + (/^later edition/.test(u[20][1]) ? '' : ')') + '</a>' + (u[20][2] ? badge(u[20][2] === 2 ? 'p' : 'c') : '') : '')) + fact('Year', esc(u[9])) +
      fact('Meter type', esc(u[3])) + fact('Time', esc(u[11])) + fact('Same melody as (Zahn)', same.map(tuneLink).join(', ')) +
      fact('Composer, from the same melody', S.pFrom[no] ? zl(u[24]).replace(esc(S.pFrom[no].name), '<a href="#person-' + S.pFrom[no].slug + '">' + esc(S.pFrom[no].name) + '</a>') : zl(u[24])) + fact('Older source of the melody', zl(u[25])) +
      fact('Same melody also under', also.map(function (x) { return tuneLink(x[1]) + (x[2] ? ' <span class="muted">(' + esc(x[2]) + ')</span>' : ''); }).join(', ')) +
      fact('Duplicate of', esc(u[17] ? 'master row ' + u[17] : '')) + '</div>' +
      '<div id="tune-life"></div>' + settingsHtml(no, u) + nordicNamesForTune(no) +
      '<div class="section"><h2>Listen / scores</h2>' + (listen.length ? '<p class="muted">Settings of this tune or text on hymnary.org. A setting may follow a different variant than Zahn ' + esc(no) + '.</p><ul class="plain">' +
        listen.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul>' : chm.length ? '' : '<p class="muted">No hymnary.org tune is matched to this Zahn number yet. The scan above shows the full melody.</p>') + (chm.length ? '<ul class="plain">' + chm.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul>' : '') + '</div>' +
      '</div><div class="section"><h2>Texts sung to this tune <span class="count">' + ls.length + ' links</span></h2>' + (textsHtml || '<p class="muted">No text is linked to this tune.</p>') + '</div></div>' +
      '<div class="section scholar-only"><h2>Source record</h2><div class="record-src" id="rec"></div></div>');
    if (u[12]) drawIncipit($('#inc'), u[12], u[10], false, u[21], u[11], no);
    if ($('#mxl')) $('#mxl').addEventListener('click', function () { saveText('Zahn_' + no + '_opening.musicxml', toMusicXml(no, u), 'application/vnd.recordare.musicxml+xml'); });
    wholeMelody(no, u, $('#whole'));
    if (window.TTCharts) window.TTCharts.tuneLife(no, $('#tune-life'));
    if (S.scholar) renderDetails(no, $('#rec'));
  }

  function bwvLabel(b) {
    if (b === 'deest') return 'BWV deest';
    var m = /^(\d+)\.0*(\d+)(.*)$/.exec(b);
    return m ? 'BWV ' + m[1] + '/' + m[2] + m[3].replace(/=(\d+)\.0*(\d+)/, ' = ' + '$1/$2') : 'BWV ' + b;
  }
  var CPDL = 'https://www.cpdl.org/wiki/index.php/';
  function cpdlUrl(t) { return CPDL + encodeURIComponent(t.replace(/ /g, '_')).replace(/%2C/g, ',').replace(/%3A/g, ':').replace(/%28/g, '(').replace(/%29/g, ')'); }
  function cpdlWorks(ws, max) {
    var h = '<ul class="plain">' + ws.slice(0, max).map(function (w) {
      return '<li><a href="' + esc(cpdlUrl(w[0])) + '" rel="noopener">' + esc(w[1] || w[0]) + '</a>' + (w[2] ? ' <span class="mono">' + esc(w[2]) + '</span>' : '') + '</li>';
    }).join('') + '</ul>';
    return h + (ws.length > max ? '<p class="muted">and ' + (ws.length - max) + ' more on CPDL.</p>' : '');
  }
  function cpdlTextHtml(id) {
    var c = S.cpdl[id];
    if (!c) return '';
    return '<h2>Choral settings (CPDL) <span class="count">' + c[1].length + '</span></h2>' +
      (c[0] ? '<p><a href="' + esc(cpdlUrl(c[0])) + '" rel="noopener">CPDL text page “' + esc(c[0]) + '”</a> <span class="muted">(every setting of this text, with translations)</span></p>' : '') +
      (c[1].length ? cpdlWorks(c[1], 15) + '<p class="muted">Free scores on the Choral Public Domain Library, matched by first line. A setting may use another melody than the ones listed here.</p>' : '');
  }
  function settingsHtml(no, u) {
    var L = S.tunelinks[no] || {};
    var q = (u[5] || '').replace(/[.,;:!?].*$/, '').trim();
    var h = '<div class="section"><h2>Settings and outside links</h2>';
    if (L.bwv) h += '<p><b>Set by J. S. Bach:</b> ' + L.bwv.map(function (b) { return '<span title="' + esc(b[1]) + '">' + esc(bwvLabel(b[0])) + '</span>'; }).join(' · ') +
      ' <span class="muted">(<a href="https://www.bach-chorales.com/BachChoraleTable.htm" rel="noopener">bach-chorales.com</a> table, after NBA III/2)</span></p>';
    if (L.pg && L.pg.length) h += '<p><b>In public-domain chorale books</b> <span class="muted">(link to the page of the scan)</span>:</p><ul class="pglinks">' +
      L.pg.map(function (l) { return '<li><a href="' + esc(l[1]) + '" rel="noopener">' + esc(l[0]) + '</a>' + (l[2] ? ' <span class="muted">(' + esc(l[2]) + ')</span>' : '') + '</li>'; }).join('') +
      '</ul><p class="muted">The form of the melody in these books may differ from Zahn\'s. Every book we link to, and whether it is public domain, is listed in <code>data/sources/songbook_links.csv</code>.</p>';
    var x = (L.x || []).slice();
    if (q) {
      x.push(['Search CPDL', 'https://www.cpdl.org/wiki/index.php?search=' + encodeURIComponent(q)]);
      x.push(['Search IMSLP', 'https://imslp.org/index.php?search=' + encodeURIComponent(q)]);
    }
    var seen = {}, cw = [], tp = [];
    (S.byTune[no] || []).forEach(function (l) {
      if (l[2] !== 'own' && l[2] !== 'supp') return;
      var c = S.cpdl[l[0]]; if (!c) return;
      if (c[0] && tp.indexOf(c[0]) < 0) tp.push(c[0]);
      c[1].forEach(function (w) { if (!seen[w[0]]) { seen[w[0]] = 1; cw.push(w); } });
    });
    if (cw.length || tp.length) h += '<p><b>Choral settings on CPDL</b> of the texts printed with this tune' + (tp.length ? ' (text page' + (tp.length > 1 ? 's' : '') + ': ' + tp.map(function (t) { return '<a href="' + esc(cpdlUrl(t)) + '" rel="noopener">' + esc(t) + '</a>'; }).join(', ') + ')' : '') + ':</p>' +
      (cw.length ? cpdlWorks(cw, 12) + '<p class="muted">Not every setting uses this melody.</p>' : '');
    if (x.length) h += '<div class="extlinks">' + x.map(function (l) { return '<a href="' + esc(l[1]) + '" rel="noopener">' + esc(l[0]) + '</a>'; }).join('') + '</div>';
    if (q) h += '<p class="muted">The searches look for “' + esc(q) + '”; choral and organ settings there may use another variant of the tune.</p>';
    return h + '</div>';
  }

  // browse tunes
  function pager(total, page, size, base) {
    var pages = Math.ceil(total / size);
    if (pages <= 1) return '';
    var h = '<div class="pager">';
    for (var i = 0; i < pages; i++) {
      h += i === page ? '<b>' + (i + 1) + '</b>' : '<a href="#' + base + '-p' + (i + 1) + '">' + (i + 1) + '</a>';
    }
    return h + '</div>';
  }
  function tunesTabs(on) {
    return '<div class="tabs">' + [['tunes-az', 'First line A–Z'], ['tunes-zahn', 'Zahn number'], ['tunes-meter', 'Meter'], ['tunes-nordic', 'Nordic tunes'], ['sources-zahn', 'Zahn\'s sources']].map(function (x) {
      return '<a href="#' + x[0] + '"' + (x[0] === on ? ' class="on"' : '') + '>' + x[1] + '</a>';
    }).join('') + '</div>';
  }
  function viewTunesAZ(letter, page) {
    setTitle('Tunes A–Z');
    letter = (letter || 'a').toLowerCase();
    var letters = 'abcdefghijklmnopqrstuvwxyz'.split('');
    var list = S.tlistTunes.filter(function (u) { return (u.n[0] || '#') === letter; })
      .sort(function (a, b) { return a.n.localeCompare(b.n) || natcmp(a[0], b[0]); });
    var size = 300, p = page || 0;
    view('<h1>Tunes</h1>' + tunesTabs('tunes-az') + '<p class="lede">Zahn\'s tunes by the first line of the text they carry in Zahn.</p>' +
      '<div class="letters">' + letters.map(function (l) { return '<a href="#tunes-az-' + l + '"' + (l === letter ? ' class="on"' : '') + '>' + l.toUpperCase() + '</a>'; }).join('') + '</div>' +
      '<div class="section"><h2>' + letter.toUpperCase() + ' <span class="count">' + fmt(list.length) + ' tunes</span></h2>' + pager(list.length, p, size, 'tunes-az-' + letter) +
      '<ul class="rows">' + list.slice(p * size, p * size + size).map(function (u) { return tuneRow(u[0]); }).join('') + '</ul>' + pager(list.length, p, size, 'tunes-az-' + letter) + '</div>');
  }
  function viewTunesZahn(page) {
    setTitle('Tunes by Zahn number');
    var list = S.tlistTunes.slice().sort(function (a, b) { return natcmp(a[0], b[0]); });
    var size = 250, p = page || 0, pages = Math.ceil(list.length / size);
    var opts = '';
    for (var i = 0; i < pages; i++) opts += '<option value="' + (i + 1) + '"' + (i === p ? ' selected' : '') + '>' + list[i * size][0] + ' – ' + list[Math.min(list.length, i * size + size) - 1][0] + '</option>';
    var v = view('<h1>Tunes</h1>' + tunesTabs('tunes-zahn') + '<p class="lede">All ' + fmt(list.length) + ' melodies in Zahn, Die Melodien der deutschen evangelischen Kirchenlieder (1889–1893), in Zahn\'s order: by meter type, then by date.</p>' +
      '<label class="pager" for="range">Numbers <select id="range">' + opts + '</select></label>' +
      '<ul class="rows">' + list.slice(p * size, p * size + size).map(function (u) { return tuneRow(u[0]); }).join('') + '</ul>' + pager(list.length, p, size, 'tunes-zahn'));
    $('#range', v).addEventListener('change', function () { location.hash = 'tunes-zahn-p' + this.value; });
  }
  function meterKey(s) { return String(s || '').replace(/\(.*?\)/g, '').replace(/\s+/g, '').replace(/[^0-9A-Za-z.]+$/, ''); }
  function viewTunesMeter(key) {
    setTitle('Tunes by meter');
    var groups = {};
    S.tlistTunes.forEach(function (u) { var k = meterKey(u[4]); if (k) (groups[k] = groups[k] || []).push(u); });
    var keys = Object.keys(groups).sort(function (a, b) { return groups[b].length - groups[a].length || natcmp(a, b); });
    if (key) {
      var mk = key.replace(/-/g, '.'), g = groups[mk] || [];
      var texts = S.tlist.filter(function (t) { return t[4] && t[4].replace(/[^0-9A-Za-z]+/g, '.') === mk && !hasFlag(t, 'nd'); });
      setTitle('Meter ' + mk);
      view('<h1>Meter ' + esc(mk) + '</h1>' + tunesTabs('tunes-meter') +
        '<div class="two"><div class="section"><h2>Tunes <span class="count">' + g.length + '</span></h2>' +
        (g.length ? '<ul class="rows">' + g.sort(function (a, b) { return natcmp(a[0], b[0]); }).map(function (u) { return tuneRow(u[0]); }).join('') + '</ul>' : '<p class="muted">No Zahn tune has this exact syllable pattern.</p>') +
        '</div><div class="section"><h2>Texts in this meter <span class="count">' + texts.length + '</span></h2>' +
        (texts.length ? '<ul class="rows">' + texts.slice(0, 400).map(function (t) { return textRow(t[0]); }).join('') + '</ul>' : '<p class="muted">No text has this meter recorded.</p>') +
        '</div></div>');
      return;
    }
    view('<h1>Tunes</h1>' + tunesTabs('tunes-meter') + '<p class="lede">Syllables per line, as Zahn gives them (8.7.8.7 = four lines of 8, 7, 8 and 7 syllables). Most common first.</p>' +
      '<ul class="plain cols">' + keys.map(function (k) { return '<li><a href="#meter-' + k.replace(/\./g, '-') + '" class="mono">' + esc(k) + '</a> <span class="muted">' + groups[k].length + '</span></li>'; }).join('') + '</ul>');
  }

  // people
  function viewPeople(letter) {
    setTitle('Authors and translators');
    letter = (letter || 'a').toLowerCase();
    var list = S.people.filter(function (p) { return p.letter === letter; }).sort(function (a, b) { return natcmp(norm(a.sort), norm(b.sort)); });
    view('<h1>Authors, translators and composers</h1><p class="lede">By surname. Spellings of one name (J. Rist, Rist, Johann Rist) are listed together; a person\'s page shows every form the sources print. A surname alone stays separate when several people share it.</p>' +
      '<div class="letters">' + 'abcdefghijklmnopqrstuvwxyz'.split('').map(function (l) { return '<a href="#people-' + l + '"' + (l === letter ? ' class="on"' : '') + '>' + l.toUpperCase() + '</a>'; }).join('') + '</div>' +
      '<ul class="plain cols">' + list.map(function (p) {
        return '<li><a href="#person-' + p.slug + '">' + esc(p.sort) + '</a> <span class="muted">' + [p.t.length ? p.t.length + ' text' + (p.t.length > 1 ? 's' : '') : '', p.m.length ? p.m.length + ' tune' + (p.m.length > 1 ? 's' : '') : ''].filter(Boolean).join(', ') + '</span></li>';
      }).join('') + '</ul>');
  }
  function viewPerson(slug) {
    var p = S.pBySlug[slug];
    if (!p) return viewMissing('No such name in the index.');
    setTitle(p.name);
    S.current = { kind: 'person', id: slug, label: p.name };
    var texts = p.t.filter(T).sort(function (a, b) { var A = T(a), B = T(b); return (LORDER.indexOf(A[1]) - LORDER.indexOf(B[1])) || natcmp(A[2], B[2]); });
    var tunes = p.m.slice().sort(natcmp);
    var more = (p.d || []).filter(function (x) { return S.tunes[x[0]]; }).sort(function (a, b) { return natcmp(a[0], b[0]); });   // 2026-12-31
    view('<div class="crumbs"><a href="#people-' + p.letter + '">Authors</a><span>›</span></div><h1>' + esc(p.name) + '</h1>' +
      (p.born || p.died ? '<p class="lede">' + esc((p.born || '?') + '–' + (p.died || '?')) + (p.role ? ' · ' + esc(p.role) : '') + '</p>' : '') +
      (p.variants && p.variants.length ? '<p class="variants">Also printed as: ' + p.variants.map(esc).join(' · ') + '</p>' : '') +
      (p.x && p.x.length ? '<div class="extlinks">' + p.x.map(function (l) { return '<a href="' + esc(l[1]) + '" rel="noopener">' + esc(l[0]) + '</a>'; }).join('') + '</div>' : '') +
      '<div class="two"><div class="section"><h2>Texts <span class="count">' + texts.length + '</span></h2>' +
      (texts.length ? '<ul class="rows">' + texts.map(textRow).join('') + '</ul>' : '<p class="muted">None.</p>') + '</div>' +
      '<div class="section"><h2>Tunes (as composer or source) <span class="count">' + tunes.length + '</span></h2>' +
      (tunes.length ? '<ul class="rows">' + tunes.map(tuneRow).join('') + '</ul>' : '<p class="muted">None.</p>') +
      (more.length ? '<h3>From the same melody <span class="count">' + more.length + '</span></h3><p class="muted">Zahn names ' + esc(p.name) + ' for this melody under another number, not under this one. The match was found by comparing the melodies.</p><ul class="rows">' +
        more.map(function (x) { return tuneRow(x[0]).replace(/<\/div><\/li>$/, '</div><div class="sub">same melody as ' + tuneLink(x[1]) + badge(x[2]) + '</div></li>'); }).join('') + '</ul>' : '') + '</div></div>');
  }

  // hymnals
  function viewHymnals() {
    setTitle('Hymnals');
    var groups = {};
    S.hymnals.forEach(function (h) { var k = h.kind === 'reference' ? 'ref' : h.kind === 'collection' ? 'col' : h.lang; (groups[k] = groups[k] || []).push(h); });
    var order = [['en', 'English hymnals'], ['col', 'English translation collections'], ['da', 'Danish'], ['no', 'Norwegian'], ['sv', 'Swedish'], ['fi', 'Finnish'], ['cs', 'Czech'], ['sk', 'Slovak'], ['ref', 'Reference works']];
    view('<h1>Hymnals</h1><p class="lede">The hymnals and collections whose numbers are in the index, oldest first in each group.</p>' +
      '<div class="hymnal-groups">' + order.filter(function (o) { return groups[o[0]]; }).map(function (o) {
        return '<div class="section"><h2>' + o[1] + '</h2><ul class="rows">' + groups[o[0]].sort(function (a, b) { return natcmp(a.year || '9999', b.year || '9999') || natcmp(a.name, b.name); }).map(function (h) {
          return '<li><span class="lang">' + esc(h.lang) + '</span><div class="main"><a href="#hymnal-' + h.slug + '">' + esc(h.name) + '</a></div><div class="sub">' +
            (h.pub ? esc(h.pub.replace(/\s*\[hymnary[^\]]*\]/, '')) + ' · ' : '') + fmt(h.n) + ' entries</div></li>';
        }).join('') + '</ul></div>';
      }).join('') + '</div>');
  }
  function firstTunes(id) {
    var ls = (S.byText[id] || []).filter(function (l) { return l[3] !== 'x'; });
    ls.sort(function (a, b) { return (RELGROUP[a[2]] - RELGROUP[b[2]]) || natcmp(a[1], b[1]); });
    var seen = {}, out = [];
    ls.forEach(function (l) { if (!seen[l[1]] && out.length < 3) { seen[l[1]] = 1; out.push(l[1]); } });
    return out;
  }
  // books without hymn numbers: what stands in the number column, and why
  var NUMWORD = { 'Kingo 1699': ['Page', 'The Gradual has no hymn numbers; the numbers are its pages, so a page is skipped where a longer hymn runs on.'] };
  function numWord(code) { return (NUMWORD[code] || ['No.'])[0]; }
  function viewHymnal(slug) {
    var h = S.hymBySlug[slug];
    if (!h) return viewMissing('No such hymnal in the index.');
    setTitle(h.name);
    S.current = { kind: 'hymnal', id: slug, label: h.name };
    var rows = (S.apByHym[h.code] || []).slice().sort(function (a, b) { return natcmp(a[2], b[2]) || natcmp(a[3], b[3]); });
    view('<div class="crumbs"><a href="#hymnals">Hymnals</a><span>›</span><span class="mono">' + esc(h.code) + '</span></div><h1>' + esc(h.name) + '</h1>' +
      (h.pub ? '<p class="muted">' + esc(NUMWORD[h.code] ? h.pub.replace(/; the book has no hymn numbers.*$/, '') : h.pub) + '</p>' : '') + '<p class="lede">' + fmt(rows.length) + ' entries in the index. Code in the data: <span class="mono">' + esc(h.code) + '</span>. ' +
      '<a href="#compare-' + h.slug + '">Compare with another hymnal</a>.</p>' + (NUMWORD[h.code] ? '<p>' + esc(NUMWORD[h.code][1]) + '</p>' : '') +
      '<div class="tablewrap"><table><thead><tr><th class="num" data-sorted="1">' + numWord(h.code) + '</th><th>First line (as printed)</th><th>Text in the index</th><th>Tunes</th></tr></thead><tbody>' +
      rows.map(function (a) {
        var t = T(a[0]);
        return '<tr><td class="num mono">' + (a[7] ? '<a href="' + esc(a[7]) + '" rel="noopener">' + esc(a[2]) + '</a>' : esc(a[2])) + '</td><td><span class="first">' + esc(a[3] || t[2]) + '</span></td><td>' + langChip(t[1]) + ' ' + textLink(a[0]) + ' <span class="id">' + esc(a[0]) + '</span></td><td>' +
          (a[4] ? a[4].split(' ').map(tuneLink).join(', ') + ' <span class="muted">printed</span>' + badge(a[6]) : firstTunes(a[0]).map(tuneLink).join(', ')) +
          (a[5] ? '<div class="muted">' + esc(a[5]) + '</div>' : '') + '</td></tr>';
      }).join('') + '</tbody></table></div>');
  }

  // compare
  function hymnalSets(code) {
    var roots = {}, printed = {}, linked = {};
    (S.apByHym[code] || []).forEach(function (a) {
      var r = rootOf(a[0]);
      (roots[r] = roots[r] || []).push(a);
      (a[4] || '').split(' ').forEach(function (no) { if (no) printed[no] = 1; });
      // melodies linked: the original's own melodies and what the text itself is sung to (not every variant)
      (S.byText[r] || []).forEach(function (l) { if (l[3] !== 'x' && (l[2] === 'own' || l[2] === 'supp')) linked[l[1]] = 1; });
      (S.byText[a[0]] || []).forEach(function (l) { if (l[3] !== 'x' && RELGROUP[l[2]] === 2) linked[l[1]] = 1; });
    });
    return { roots: roots, printed: printed, linked: linked, hasPrinted: Object.keys(printed).length > 0 };
  }
  function viewCompare(pre) {
    setTitle('Compare two hymnals');
    var hs = S.hymnals.slice().sort(function (a, b) { return natcmp(a.name, b.name); });
    var A = S.state.cmpA || (pre && S.hymBySlug[pre] ? pre : 'tlh'), B = S.state.cmpB || (A === 'elh' ? 'tlh' : 'elh');
    if (!S.hymBySlug[A]) A = hs[0].slug;
    if (!S.hymBySlug[B]) B = hs[1].slug;
    function sel(id, val) {
      return '<select id="' + id + '">' + hs.map(function (h) { return '<option value="' + h.slug + '"' + (h.slug === val ? ' selected' : '') + '>' + esc(h.name) + (h.name !== h.code ? ' (' + esc(h.code) + ')' : '') + '</option>'; }).join('') + '</select>';
    }
    var v = view('<h1>Compare two hymnals</h1><p class="lede">Hymns count as shared when both books carry the same text or a translation of the same original (the same family). Tunes count as shared when both books link a text to the same Zahn melody.</p>' +
      '<div class="compare-pick"><label for="ca">First hymnal' + sel('ca', A) + '</label><label for="cb">Second hymnal' + sel('cb', B) + '</label></div><div id="cmp"></div>');
    function run() {
      S.state.cmpA = $('#ca').value; S.state.cmpB = $('#cb').value;
      var ha = S.hymBySlug[S.state.cmpA], hb = S.hymBySlug[S.state.cmpB];
      var a = hymnalSets(ha.code), b = hymnalSets(hb.code);
      var shared = Object.keys(a.roots).filter(function (r) { return b.roots[r]; });
      shared.forEach(function (r) { [a, b].forEach(function (x) { x.roots[r].sort(function (p, q) { return natcmp(p[2], q[2]); }); }); });
      shared.sort(function (x, y) { return natcmp((a.roots[x][0] || [])[2], (a.roots[y][0] || [])[2]); });
      var usePrinted = a.hasPrinted && b.hasPrinted;
      var ta = usePrinted ? a.printed : a.linked, tb = usePrinted ? b.printed : b.linked;
      var st = Object.keys(ta).filter(function (t) { return tb[t]; }).sort(natcmp);
      var tuneWord = usePrinted ? 'Zahn tunes printed in both' : 'Zahn melodies linked in both';
      var ca = Object.keys(a.roots).length, cb = Object.keys(b.roots).length;
      function cell(list) {
        return '<td data-k0="' + esc((list[0] || [])[2]) + '" data-k1="' + esc((T((list[0] || [])[0]) || [])[2]) + '">' +
          list.map(function (e) { return '<span class="mono">' + esc(e[2]) + '</span> ' + textLink(e[0]); }).join('<br>') + '</td>';
      }
      $('#cmp').innerHTML = '<div class="summary-tiles"><div><b>' + fmt(shared.length) + '</b>hymn families in both</div><div><b>' + fmt(ca - shared.length) + '</b>only in ' + esc(ha.code) + '</div>' +
        '<div><b>' + fmt(cb - shared.length) + '</b>only in ' + esc(hb.code) + '</div><div><b>' + fmt(st.length) + '</b>' + tuneWord + '</div></div>' +
        '<div class="section"><h2>Shared hymns <span class="count">' + shared.length + '</span></h2>' + (shared.length ? '<div class="tablewrap"><table><thead><tr><th>Original (family)</th><th data-sorts="' + numWord(ha.code) + '|A–Z" data-sorted="1">' + esc(ha.name) + '</th><th data-sorts="' + numWord(hb.code) + '|A–Z">' + esc(hb.name) + '</th></tr></thead><tbody>' +
        shared.map(function (r) {
          var t = T(r);
          return '<tr><td>' + langChip(t[1]) + ' ' + textLink(r) + '</td>' + cell(a.roots[r]) + cell(b.roots[r]) + '</tr>';
        }).join('') + '</tbody></table></div>' : '<p class="muted">No hymn is shared.</p>') + '</div>' +
        '<div class="section"><h2>Shared tunes <span class="count">' + st.length + '</span></h2><p class="muted">' +
        (usePrinted ? 'Tunes identified in the music of both books (the Zahn variant printed with the hymn).' :
          'At least one book has no printed tunes in the index, so this compares the melodies linked to its hymns: the original\'s own melodies, and tunes named for the text in hymnals and sources.') + '</p>' + (st.length ? '<ul class="plain cols">' + st.map(function (no) { return '<li>' + tuneLink(no) + ' <span class="muted">' + esc(tuneLabel(no)) + '</span></li>'; }).join('') + '</ul>' : '<p class="muted">No Zahn tune is shared.</p>') + '</div>';
    }
    $('#ca', v).addEventListener('change', run);
    $('#cb', v).addEventListener('change', run);
    run();
  }

  // melody search
  var NAMES = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B'];
  var BASE = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };
  function midiOf(n) { var p = /^([A-G])(#{1,2}|b{1,2})?(\d)$/.exec(n); if (!p) return null; return BASE[p[1]] + (p[2] ? (p[2][0] === '#' ? p[2].length : -p[2].length) : 0) + (+p[3] + 1) * 12; }
  function nameOf(m) { return NAMES[m % 12] + (Math.floor(m / 12) - 1); }
  function parseNotes(s) {
    var out = [], prev = 67;
    String(s).replace(/,/g, ' ').split(/\s+/).forEach(function (tok) {
      var p = /^([A-Ga-g])(#{1,2}|b{1,2}|is|es|s)?(\d)?$/.exec(tok.trim());
      if (!p) return;
      var L = p[1].toUpperCase(), acc = p[2] || '', a = acc === 'is' ? 1 : (acc === 'es' || acc === 's') ? -1 : acc ? (acc[0] === '#' ? acc.length : -acc.length) : 0;
      var pc = (BASE[L] + a + 12) % 12, m;
      if (p[3]) m = BASE[L] + a + (+p[3] + 1) * 12;
      else { m = prev - ((prev - pc) % 12 + 12) % 12; if (prev - m > 6) m += 12; }
      out.push(m); prev = m;
    });
    return out;
  }
  var tuneInts = null;
  function intsFor() {
    if (tuneInts) return tuneInts;
    tuneInts = S.tlistTunes.map(function (u) {
      var iv = u[14] ? u[14].split(/\s+/).map(Number).filter(function (x) { return !isNaN(x); }) : [];
      if (!iv.length && u[12]) { var ms = u[12].split(/\s+/).map(midiOf); for (var i = 1; i < ms.length; i++) if (ms[i] != null && ms[i - 1] != null) iv.push(ms[i] - ms[i - 1]); }
      return [u[0], iv];
    });
    return tuneInts;
  }
  function melodyMatch(q, mode, where) {
    var qi = [];
    for (var i = 1; i < q.length; i++) qi.push(q[i] - q[i - 1]);
    if (!qi.length) return [];
    var sgn = function (x) { return x > 0 ? 1 : x < 0 ? -1 : 0; };
    var eq = mode === 'contour' ? function (a, b) { return sgn(a) === sgn(b); } : function (a, b) { return a === b; };
    var res = [];
    intsFor().forEach(function (t) {
      var iv = t[1], maxStart = where === 'any' ? iv.length - qi.length : 0;
      for (var s = 0; s <= maxStart; s++) {
        var ok = s + qi.length <= iv.length;
        for (var j = 0; ok && j < qi.length; j++) if (!eq(iv[s + j], qi[j])) ok = false;
        if (ok) { res.push([t[0], s]); break; }
      }
    });
    return res.sort(function (a, b) { return a[1] - b[1] || natcmp(a[0], b[0]); });
  }
  function viewMelody() {
    setTitle('Melody search');
    var st = S.state.mel = S.state.mel || { notes: [], mode: 'exact', where: 'start' };
    var keys = '';
    var whites = [], blacks = [];
    for (var m = 60; m <= 84; m++) { var nm = NAMES[m % 12]; if (nm.length === 1) whites.push(m); else blacks.push(m); }
    var w = 100 / whites.length;
    whites.forEach(function (m, i) { keys += '<button type="button" class="w" data-m="' + m + '" style="left:' + (i * w) + '%;width:' + w + '%" aria-label="' + nameOf(m) + '">' + (m % 12 === 0 ? nameOf(m) : '') + '</button>'; });
    blacks.forEach(function (m) {
      var i = whites.indexOf(m - 1);
      keys += '<button type="button" class="b" data-m="' + m + '" style="left:' + ((i + 1) * w - w * 0.3) + '%;width:' + (w * 0.6) + '%" aria-label="' + nameOf(m) + '"></button>';
    });
    var v = view('<h1>Melody search</h1><p class="lede">Play or type the first few notes of a melody. The search compares the steps between the notes, so any key works. Four or five notes usually narrow it to a handful of Zahn tunes.</p>' +
      '<div class="keys" id="keys">' + keys + '</div>' +
      '<div class="melody-controls"><label for="mnotes" class="skip">Notes</label><input type="text" id="mnotes" spellcheck="false" placeholder="Type notes: G G A B G, or G4 G4 A4 B4 G4, or German names: g a h c">' +
      '<button type="button" class="btn" id="mundo">Undo</button><button type="button" class="btn" id="mclear">Clear</button></div>' +
      '<div class="opts"><label><input type="radio" name="mmode" value="exact" id="mm1"> Exact steps</label><label><input type="radio" name="mmode" value="contour" id="mm2"> Up/down only</label>' +
      '<label><input type="radio" name="mwhere" value="start" id="mw1"> At the start</label><label><input type="radio" name="mwhere" value="any" id="mw2"> Anywhere in the opening</label></div>' +
      '<div class="incipit"><div id="mstaff"></div><p class="incipit-cap" id="mcap"></p></div><div id="mres"></div>');
    var input = $('#mnotes', v);
    function sync(fromInput) {
      if (!fromInput) input.value = st.notes.map(nameOf).join(' ');
      $('#mm1').checked = st.mode === 'exact'; $('#mm2').checked = st.mode === 'contour';
      $('#mw1').checked = st.where === 'start'; $('#mw2').checked = st.where === 'any';
      var names = st.notes.map(nameOf).join(' ');
      if (st.notes.length) drawIncipit($('#mstaff'), names, '0', true); else $('#mstaff').innerHTML = '';
      $('#mcap').textContent = st.notes.length ? st.notes.length + ' notes: ' + names : 'No notes yet.';
      var r = st.notes.length >= 3 ? melodyMatch(st.notes, st.mode, st.where) : [];
      var box = $('#mres');
      if (st.notes.length < 3) { box.innerHTML = '<p class="muted">Enter at least three notes.</p>'; return; }
      var lim = 40;
      box.innerHTML = '<div class="section"><h2>Matching tunes <span class="count">' + fmt(r.length) + '</span></h2>' +
        (r.length ? '<ul class="rows">' + r.slice(0, lim).map(function (x, i) {
          var u = S.tunes[x[0]];
          return '<li><span class="lang tune">Vol. ' + esc(u[1]) + '</span><div class="main">' + tuneLink(x[0]) + ' <span class="first">' + esc(u[5]) + '</span>' +
            (x[1] ? ' <span class="badge n">from note ' + (x[1] + 1) + '</span>' : '') + '</div><div class="sub">' + esc([u[7], u[9], u[4]].filter(Boolean).join(' · ')) + '</div>' +
            '<div class="sub mini" id="mi' + i + '"></div></li>';
        }).join('') + '</ul>' + (r.length > lim ? '<p class="muted">First ' + lim + ' shown. Add a note to narrow the search.</p>' : '')
          : '<p class="muted">No Zahn tune opens with these steps. Try “Up/down only”, or “Anywhere in the opening”.</p>') + '</div>';
      r.slice(0, lim).forEach(function (x, i) { var u = S.tunes[x[0]]; if (u[12]) drawIncipit($('#mi' + i), u[12], u[10], true, u[21], u[11], x[0]); });
    }
    $('#keys', v).addEventListener('click', function (e) {
      var b = e.target.closest('button[data-m]');
      if (!b) return;
      st.notes.push(+b.getAttribute('data-m'));
      if (st.notes.length > 16) st.notes.shift();
      b.classList.add('hit'); setTimeout(function () { b.classList.remove('hit'); }, 150);
      sync();
    });
    var t;
    input.addEventListener('input', function () { clearTimeout(t); t = setTimeout(function () { st.notes = parseNotes(input.value).slice(0, 16); sync(true); }, 250); });
    $('#mundo', v).addEventListener('click', function () { st.notes.pop(); sync(); });
    $('#mclear', v).addEventListener('click', function () { st.notes = []; sync(); });
    [['mm1', 'mode', 'exact'], ['mm2', 'mode', 'contour'], ['mw1', 'where', 'start'], ['mw2', 'where', 'any']].forEach(function (x) {
      $('#' + x[0], v).addEventListener('change', function () { st[x[1]] = x[2]; sync(); });
    });
    sync();
  }

  // static pages
  function viewAbout() {
    setTitle('About');
    var m = S.meta, L = m.langs || {};
    view('<div class="prose"><h1>About Tunes and Texts</h1>' +
      '<p><b>Tunes and Texts: Lutheran Hymns in German, Scandinavian and English</b> is a linked index of Lutheran hymn tunes and texts. It answers one question: which tune goes with this text, where does the text come from, and is there already a translation?</p>' +
      '<p>This is <b>release 1.1</b>. Its data are archived under the DOI <a href="https://doi.org/10.5281/zenodo.25663174">10.5281/zenodo.25663174</a>, which always opens the newest release.' + (/v271\b/.test(m.base) ? '' : ' Hymns added since then are included here (data updated ' + esc(m.built) + ').') + ' Corrections are welcome and go into later releases.</p>' +
      '<h2>What is in it</h2><ul>' +
      '<li><b>' + fmt(m.tunes) + ' tunes</b>: every melody in Johannes Zahn, <i>Die Melodien der deutschen evangelischen Kirchenlieder</i> (6 vols., 1889–1893), with its source, meter and opening notes, and a link to the scan.</li>' +
      '<li><b>' + fmt(L.de || 0) + ' German texts</b>: Zahn\'s text register, and texts added by this project from Julian, hymnary.org, Carver\'s Hymnoglypt and the Kirchen-Gesangbuch of 1862.</li>' +
      '<li><b>' + fmt(L.en || 0) + ' English texts</b>, most linked to the German (or Latin) text they translate.</li>' +
      '<li><b>' + fmt((L.da || 0) + (L.no || 0) + (L.nn || 0) + (L.sv || 0)) + ' Danish, Norwegian and Swedish texts</b>, with the hymnals of Kingo (1699), Pontoppidan (1740, checked against Breitendich\'s melody book of 1764) and Landstad (1869) worked through hymn by hymn.</li>' +
      '<li><b>' + fmt((L.fi || 0) + (L.is || 0) + (L.fo || 0) + (L.cs || 0) + (L.sk || 0) + (L.pl || 0) + (L.lt || 0) + (L.kl || 0) + (L.es || 0)) + ' Finnish, Icelandic, Faroese, Czech, Slovak, Polish, Lithuanian, Greenlandic and Spanish texts.</b></li></ul>' +
      '<h2>Scope</h2><p>The index is meant for <b>Lutheran hymns written up to 1900</b>, with the same cut-off for every language: the German hymns with Zahn\'s melodies, their translations, and the hymns first written in Danish, Norwegian, Swedish, Finnish, Icelandic and the other languages of the Lutheran north and east. A few later texts stay where a hymnal of the period prints them or they carry an older tune. Folk melodies come in only with a trustworthy source. Beside Zahn\'s ' + fmt(m.tunes) + ' melodies stands a <a href="#tunes-nordic">Nordic tune index</a> of ' + fmt(S.nordic.list.length) + ' melodies of the Nordic traditions; a few of them have since turned out to be Zahn\'s and say so.</p>' +
      (function () { var oc = originalsCount(), ks = LORDER.filter(function (l) { return oc.yes[l] || oc.unsure[l] || oc.tr[l]; });
        return '<p><b>Originals</b> are the texts at the top of a family: not translations of anything earlier in the index. Counted from the current data:</p><div class="tablewrap"><table><thead><tr><th>Language</th><th class="num">Originals</th><th class="num">Original or translation? (not confirmed)</th><th class="num">Translations, original not identified</th></tr></thead><tbody>' +
          ks.map(function (l) { return '<tr><td>' + esc(LANGS[l] || l) + '</td><td class="num">' + fmt(oc.yes[l] || 0) + '</td><td class="num">' + fmt(oc.unsure[l] || 0) + '</td><td class="num">' + fmt(oc.tr[l] || 0) + '</td></tr>'; }).join('') +
          '</tbody></table></div><p class="muted">“Not confirmed”: no earlier original has been found, but no source says the text is an original either, or says so only as probable; an earlier (often German) source may still turn up. The search filter <i>Place in the family tree: Originals only</i> lists every text at the top of a family, in all three columns; on a text\'s page a confirmed original is marked <span class="badge o">original</span>. Links still in doubt are gathered on the <a href="#open">Open questions</a> page.</p>'; })() +
      '<p><b>No hymn texts are included</b>: only first lines, authors and translators, and sources, as in Julian\'s <i>Dictionary of Hymnology</i> and on hymnary.org.</p>' +
      '<h2>How sure is each link?</h2><ul><li><b>No label</b>: taken from the source itself (Zahn\'s register, the printed hymnal, the translator\'s own note), or checked against it.</li>' +
      '<li><span class="badge p">probable</span> one source, or a reading that is very likely but not certain. Shown on purpose, with its evidence.</li>' +
      '<li><span class="badge c">check</span> needs a look.</li><li><span class="badge x">rejected</span> a link once made and later disproved. Kept, with the reason, in scholar view only.</li></ul>' +
      '<p>Turn on <b>Scholar view</b> (top right) to see on every line the source, evidence tags (PR printed page; SC/JV Julian\'s scanned text; KN compiler\'s judgement) and the reasoning, and the full source record of each text and tune.</p>' +
      '<h2>Copyright status</h2><p>Each text carries a copyright label, worked out from dates; it is guidance, not legal advice. <b>Public domain</b>: printed in a book before 1931 (public domain in the United States), marked Public Domain on hymnary.org, or every credited author and translator died by 1930. <b>Likely public domain (life + 70)</b>: every credited person died 1931–1955 and no printing before 1931 was found; public domain where the term is life + 70 years, but check before using it in the United States. <b>Probably in copyright</b>: hymnary.org gives a copyright notice, or a credited person died in 1956 or later or is living. <b>Not known</b>: no print date or death date to go on. A revised wording can be in copyright even when the older version is free. Death dates come from the authority list (German National Library, GND). Melodies from Zahn (1889–1893) are all public domain; harmonizations in modern hymnals may not be.</p>' +
      '<h2>Method</h2><p>Data were extracted, read and matched with Claude (an AI model by Anthropic): OCR of registers and melody books, reading of opening notes on scanned pages, matching first lines across languages. Every value records its source; uncertain values are labelled; the compiler reviewed many of the open questions; the rest are marked probable or check. Quality control: seeded random samples in 16 batches (QC #2), an automated check of every row and a 500-row random sample (QC #3: serious-error rate at most about 1 % at 95 % confidence), a full read of the additions made then, and a last sample before release 1.0 (QC #4, 2026-12-26: 288 links of every kind read one by one, 2 wrong, both marked probable; at 95 % confidence at most about 2.5 % of all links are wrong).</p>' +
      '<p><b>Known to be weaker:</b> every melody opening has been compared with Zahn\'s printed page, mostly by a program, with samples checked by eye. A few single notes may still be wrong, and 22 openings with a sign that can be read two ways are marked as uncertain. The whole melodies shown for about nine in ten tunes were read by program and are not checked note by note; the doubtful places were looked at on the page. Most tunes given for Landstad\'s hymnal of 1869 are marked probable, because the hymnal prints no notes. Finnish, Icelandic, Polish, Czech and Greenlandic texts were matched from first lines, credits and hymnal handbooks, not by comparing whole texts.</p>' +
      '<h2>Credit and license</h2><p>Compiled by John Hutchins. <b>CC0 1.0</b> for this project\'s own contributions: IDs, links, decisions, corrections and readings. Values drawn from the listed sources remain subject to those sources\' terms; see <a href="#sources">Sources</a>. Please credit the sources you use.</p>' +
      '<p>The MIDI files on the tune pages come from <a href="http://www.hymntime.com/tch/" target="_blank" rel="noopener">The Cyber Hymnal</a> (ed. Richard W. Adams), which has many thousands of hymns with words, tunes and histories.</p>' +
      '<h2>How to cite</h2><p>Hutchins, John (comp.). <i>Tunes and Texts: Lutheran Hymns in German, Scandinavian and English</i>, release 1.1 (2026-12-26). <a href="https://doi.org/10.5281/zenodo.25663174">https://doi.org/10.5281/zenodo.25663174</a></p>' +
      '<h2>Data</h2><p>Every table is free to download: <a href="#data">CSV files and one Excel workbook</a>.</p>' +
      '<h2>Corrections</h2><p>Use <b>Suggest a correction</b> at the foot of any page: open a GitHub issue, or write to <span class="mono">' + EMAIL + '</span>.</p></div>');
  }
  function viewSources() {
    setTitle('Sources');
    var v = view('<div class="prose" id="src"><h1>Sources</h1><p class="muted">Loading…</p></div>');
    fetch(DATA + 'sources.html').then(function (r) { return r.text(); }).then(function (h) {
      $('#src', v).innerHTML = '<h1>Sources</h1><p class="lede">Every source, what was taken from it, its terms and the credit line.</p>' + h;
    }).catch(function () { $('#src', v).innerHTML = '<h1>Sources</h1><p>See SOURCES.md in the repository.</p>'; });
  }
  function viewData() {
    setTitle('Download the data');
    var v = view('<div class="prose" id="dl"><h1>Download the data</h1><p class="muted">Loading…</p></div>');
    getJSON('files.json').then(function (files) {
      var groups = {};
      files.forEach(function (f) { var g = f.path.split('/').slice(0, -1).join('/') || 'docs'; (groups[g] = groups[g] || []).push(f); });
      $('#dl', v).innerHTML = '<h1>Download the data</h1><p>All files are UTF-8 CSV, CC0 for the project\'s own work (see <a href="#sources">Sources</a> for the terms of the values drawn from sources). Columns are explained in <a href="DATA_DICTIONARY.md">DATA_DICTIONARY.md</a>.</p>' +
        (/github\.io$|localhost|127\.0\.0\.1/.test(location.hostname) ? '' : '<p class="notice amber">This is the private preview: the files below download from the GitHub site once it is live, not from here.</p>') +
        '<p><a class="btn primary" href="downloads/Tunes_and_Texts.xlsx">Excel workbook, all tables (.xlsx)</a></p>' +
        '<h2>Data feed</h2><p>Every text, tune, Nordic tune and Zahn source is also a small JSON file of its own, with links to the records it points to: <span class="mono">api/text/DE-03931.json</span>, <span class="mono">api/tune/5142.json</span>, <span class="mono">api/nordic/DK-T0004.json</span>, <span class="mono">api/source/21.json</span>. <a href="api/index.json">api/index.json</a> lists what is there.</p>' +
        Object.keys(groups).sort().map(function (g) {
          return '<h2 class="mono" style="font-size:1rem">' + esc(g) + '</h2><div class="tablewrap"><table><thead><tr><th>File</th><th class="num">Rows</th><th class="num">Size</th></tr></thead><tbody>' +
            groups[g].map(function (f) { return '<tr><td><a href="' + esc(f.path) + '">' + esc(f.path.split('/').pop()) + '</a></td><td class="num">' + (f.rows != null ? fmt(f.rows) : '') + '</td><td class="num">' + Math.max(1, Math.round(f.bytes / 1024)) + ' KB</td></tr>'; }).join('') +
            '</tbody></table></div>';
        }).join('');
    });
  }
  function viewMissing(msg) {
    setTitle('Not found');
    view('<h1>Not found</h1><p>' + esc(msg) + ' <a href="#home">Back to search</a>.</p>');
  }

  // ------------------------------------------------------------------ corrections
  function correctionBar() {
    var c = S.current;
    var label = c ? (c.kind === 'tune' ? 'tune ' : c.kind === 'text' ? 'text ' : c.kind === 'hymnal' ? 'hymnal ' : '') + c.id : 'this page';
    $('#correct-slot').innerHTML = '<div class="correct-bar"><span>Found a mistake on this page? Corrections from sources and readers are welcome.</span>' +
      '<button type="button" class="btn primary" id="correct">Suggest a correction to ' + esc(label) + '</button></div>';
    $('#correct').addEventListener('click', openCorrection);
  }
  function openCorrection() {
    var c = S.current || { kind: 'page', id: location.hash.slice(1) || 'home', label: document.title };
    var page = SITE + (location.hash || '');
    var title = 'Correction: ' + c.id + (c.label && c.label !== c.id ? ' – ' + c.label : '');
    var body = 'Page: ' + page + '\nRecord: ' + c.id + '\n\nWhat is wrong:\n\nWhat it should be:\n\nSource (book, page, link):\n';
    var issue = 'https://github.com/' + REPO + '/issues/new?template=correction.yml&title=' + encodeURIComponent(title) +
      '&record=' + encodeURIComponent(c.id) + '&page=' + encodeURIComponent(page);
    var mail = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('[Tunes and Texts] ' + title) + '&body=' + encodeURIComponent(body);
    $('#dlg-body').innerHTML = '<p>About <b>' + esc(c.label || c.id) + '</b> <span class="id">' + esc(c.id) + '</span>. Say what is wrong, what it should be, and the source.</p>' +
      '<div class="choice"><b>With a GitHub account</b><a class="btn primary" href="' + esc(issue) + '" rel="noopener">Open a GitHub issue</a><span class="muted">Public, so others can see it has been reported.</span></div>' +
      '<div class="choice"><b>By email</b><a class="btn" href="' + esc(mail) + '">Write an email</a><span class="copyrow"><span class="mono">' + EMAIL + '</span><button type="button" class="btn small" id="copymail">Copy address</button></span>' +
      '<span class="muted">Mention the record ID ' + esc(c.id) + '.</span></div>';
    $('#dlg').hidden = false;
    $('#copymail').addEventListener('click', function () {
      var b = this;
      try { navigator.clipboard.writeText(EMAIL).then(function () { b.textContent = 'Copied'; }, function () { b.textContent = 'Copy failed'; }); } catch (e) { b.textContent = 'Copy failed'; }
    });
    $('#dlg-close').focus();
  }

  // ------------------------------------------------------------------ release 1.0 (2026-12-16): Nordic tunes, Zahn's sources, open questions, originals
  function NT(id) { return S.nordic.t[id]; }
  function nordicLink(id) { var n = NT(id); return n ? '<a href="#ntune-' + esc(id) + '">' + esc(n[1]) + '</a>' : '<span class="id">' + esc(id) + '</span>'; }
  var TRAD = { Danish: 'dk', Norwegian: 'no', Swedish: 'sv', Finnish: 'fi', Faroese: 'fo' };
  function tradChip(tr) { return '<span class="lang tune" title="' + esc(tr) + ' melody">' + esc((TRAD[tr] || tr || '').toUpperCase()) + '</span>'; }
  function nordicRow(id) {
    var n = NT(id);
    return '<li>' + tradChip(n[3]) + '<div class="main"><a href="#ntune-' + esc(id) + '"><span class="first">' + esc(n[1]) + '</span></a></div>' +
      '<div class="sub">' + esc([n[6], n[4]].filter(Boolean).join(' · ')) + ' · <span class="id">' + esc(id) + '</span>' +
      (n[10].length ? ' · ' + n[10].length + ' text' + (n[10].length === 1 ? '' : 's') : '') + '</div></li>';
  }
  // A text with no original linked is the top of its family. It is shown as an original only when that is not in doubt.
  // 'yes' an original; 'tr' a translation whose original is not identified; 'unsure' neither settled
  function originalStatus(t) {
    if (!t || t[5] || flagVal(t, 'dup:') || hasFlag(t, 'nd') || hasFlag(t, 'title')) return '';
    if (!originUnsure(t)) return 'yes';
    return /^\s*(translation|revision|nynorsk version)/i.test(String(t[9] || '')) || t[1] === 'en' ? 'tr' : 'unsure';
  }
  function originalChip(t) {
    var o = originalStatus(t);
    return o === 'yes' ? ' <span class="badge o" title="Not a translation: the text at the top of its family">original</span>' :
      o === 'unsure' ? ' <span class="badge c scholar-only" title="No earlier original found; not confirmed as an original">original?</span>' : '';
  }
  function viewTunesNordic(letter) {
    setTitle('Nordic tunes');
    letter = (letter || '').toLowerCase();
    var all = S.nordic.list, list = letter ? all.filter(function (n) { return (n.n[0] || '#') === letter; }) : all;
    var trad = {}; all.forEach(function (n) { trad[n[3]] = (trad[n[3]] || 0) + 1; });
    view('<h1>Tunes</h1>' + tunesTabs('tunes-nordic') +
      '<p class="lede">The Nordic tune index: ' + fmt(all.length) + ' melodies of the Danish, Norwegian, Swedish, Finnish and Faroese traditions that were not listed under Zahn when the index was made; those since found to be Zahn melodies say so (' +
      Object.keys(trad).sort(function (a, b) { return trad[b] - trad[a]; }).map(function (k) { return fmt(trad[k]) + ' ' + esc(k); }).join(', ') +
      '), each with a permanent ID (DK-T, NO-T, SV-T, FI-T). A melody gets an ID only from a tune book that prints its notes or from a hymnal\'s composer credit; a Nordic melody that is really a German one is listed under its Zahn number instead.</p>' +
      '<p class="muted">Most of these melodies have not yet been compared note by note with Zahn\'s: some will turn out to be German melodies under a Nordic name. Names are as the earliest source prints them.</p>' +
      '<div class="letters"><a href="#tunes-nordic"' + (!letter ? ' class="on"' : '') + '>All</a>' + 'abcdefghijklmnopqrstuvwxyz'.split('').map(function (l) {
        return '<a href="#tunes-nordic-' + l + '"' + (l === letter ? ' class="on"' : '') + '>' + l.toUpperCase() + '</a>'; }).join('') + '</div>' +
      '<div class="section"><h2>' + (letter ? letter.toUpperCase() : 'All') + ' <span class="count">' + fmt(list.length) + ' tunes</span></h2>' +
      '<ul class="rows">' + list.map(function (n) { return nordicRow(n[0]); }).join('') + '</ul></div>');
  }
  function viewNordicTune(id) {
    var n = NT(id);
    if (!n) return viewMissing('No Nordic tune with the ID ' + id + '.');
    setTitle(n[1]);
    S.current = { kind: 'tune', id: id, label: n[1] };
    var fact = function (k, v) { return v ? '<div><span class="k">' + k + '</span><span>' + v + '</span></div>' : ''; };
    var poss = String(n[8] || '').replace(/\b(\d{1,4}[a-z]?)\b/g, function (m) { return S.tunes[m] ? tuneLink(m) : m; });
    var notes = /:\s*((?:[A-G][#b]?\d\s*){4,})/.exec(n[9] || '');
    var texts = n[10].slice().sort(function (a, b) { var A = T(a[0]), B = T(b[0]); return A && B ? (LORDER.indexOf(A[1]) - LORDER.indexOf(B[1])) || natcmp(A[2], B[2]) : 0; });
    view('<div class="crumbs"><a href="#tunes-nordic">Nordic tunes</a><span>›</span><span>' + esc(n[3]) + '</span></div>' +
      '<div class="record-head"><div>' + tradChip(n[3]) + ' <span class="muted">' + esc(n[3]) + ' melody</span></div><h1>' + esc(n[1]) + '</h1>' +
      '<div class="meta"><span class="id">' + esc(id) + '</span></div></div>' +
      '<div class="two"><div class="section">' +
      (notes ? '<div class="incipit"><div id="inc"></div><p class="incipit-cap">Opening notes as read from ' + esc((n[9] || '').split(':')[0]) + (/without accidentals/.test(n[9]) ? ' (pitches only, as they stand on the staff: sharps and flats are not shown).' : ' (pitches only).') + '</p></div>' : '') +
      '<div class="card facts">' + fact('Earliest source', esc(n[4])) + fact('All sources', esc(n[5])) + fact('Origin / composer', esc(n[6])) +
      fact('Other names', n[2].map(esc).join('; ')) + fact('Compared with Zahn', esc(n[7]).replace(/^is Zahn (\d+[a-z]?)/, 'is <a href="#tune-$1">Zahn $1</a>')) + fact('Possible Zahn tune', poss + (poss ? ' <span class="badge c">unconfirmed</span>' : '')) + '</div>' +
      (/^not compared/.test(n[7] || '') ? '<p class="muted">“Not compared with Zahn” means only that nobody has compared the notes yet: the melody may still turn out to be a German one.</p>' : '') + '</div>' +
      '<div class="section"><h2>Texts sung to this tune <span class="count">' + texts.length + '</span></h2>' +
      (texts.length ? '<ul class="rows">' + texts.map(function (x) {
        var t = T(x[0]); if (!t) return '';
        return '<li>' + langChip(t[1]) + '<div class="main"><span class="first">' + textLink(x[0]) + '</span></div><div class="sub">' + esc(who(t)) + (t[3] ? ' · ' : '') +
          '<span class="id">' + esc(x[0]) + '</span> · ' + esc(x[1]) + '</div></li>'; }).join('') + '</ul>' : '<p class="muted">No text in the index is linked to this melody yet.</p>') + '</div></div>');
    if (notes) drawIncipit($('#inc'), notes[1].trim(), '');
  }
  function nordicForText(id) {
    var ids = S.nordic.byText[id] || [];
    if (!ids.length) return '';
    return '<h3>Nordic melodies <span class="count">' + ids.length + '</span></h3><ul class="rows">' + ids.map(function (x) {
      var n = NT(x[0]);
      return '<li>' + tradChip(n[3]) + '<div class="main">' + nordicLink(x[0]) + '</div><div class="sub">' + esc(n[6] || n[4]) + ' · <span class="id">' + esc(x[0]) + '</span> · ' + esc(x[1]) + '</div></li>';
    }).join('') + '</ul>';
  }
  function nordicNamesForTune(no) {
    var z = S.nordic.z[no] || [];
    if (!z.length) return '';
    return '<div class="section"><h2>Nordic names <span class="count">' + z.length + '</span></h2><p class="muted">How Danish, Norwegian, Swedish and Finnish tune books and hymnals name this melody.</p><ul class="plain">' +
      z.map(function (x) { return '<li><b>' + esc(x[0]) + '</b> <span class="muted">' + esc(x[1]) + '</span>' + (/^probable/.test(x[2]) ? ' <span class="badge p">probable</span>' : /^check/.test(x[2]) ? ' <span class="badge c">check</span>' : '') + '</li>'; }).join('') + '</ul></div>';
  }

  // Zahn's list of sources (vol. 6, 1893), loaded on first use
  var ZS = null;
  function zsources() {
    if (ZS) return Promise.resolve(ZS);
    return getJSON('zsources.json').then(function (d) {
      ZS = { list: d, by: {}, tunes: {} };
      d.forEach(function (s) { ZS.by[s[0]] = s; });
      S.tlistTunes.forEach(function (u) { if (u[18]) { var a = (ZS.tunes[u[18]] = ZS.tunes[u[18]] || []); if (a.indexOf(u[0]) < 0) a.push(u[0]); } });  // tunes.json repeats 79 ids (2026-12-16)
      return ZS;
    });
  }
  var BIBL = { auto: 'p', likely: 'p', unclear: 'c' };
  function sourceLink(no) { return '<a href="#source-' + esc(no) + '">Zahn\'s source no. ' + esc(no) + '</a>'; }
  function viewSourcesZahn(page) {
    setTitle('Zahn\'s sources');
    var v = view('<h1>Zahn\'s sources</h1>' + tunesTabs('sources-zahn') + '<div id="zs"><p class="muted">Loading…</p></div>');
    zsources().then(function (z) {
      var f = S.state.zsf = S.state.zsf || { q: '', type: '' };
      var types = {}; z.list.forEach(function (s) { types[s[8]] = 1; });
      $('#zs', v).innerHTML = '<p class="lede">The ' + fmt(z.list.length) + ' printed and manuscript sources Zahn lists in vol. 6 (1893), in his order (by date). Each page gives the title, place and printer, where Zahn saw the copy, his remarks in brief, the melodies he first found there, a link to the page of vol. 6, and a digitized copy of the book where one has been found.</p>' +
        '<div class="adv-grid" style="margin-bottom:1rem"><label for="zs-q">Title, place, compiler or year<input type="search" id="zs-q" value="' + esc(f.q) + '" placeholder="e.g. Crüger, Nürnberg, 1609"></label>' +
        '<label for="zs-type">Kind<select id="zs-type"><option value="">Any</option><option value="*scan"' + (f.type === '*scan' ? ' selected' : '') + '>With a digitized copy</option>' + Object.keys(types).sort().map(function (t) { return '<option' + (f.type === t ? ' selected' : '') + '>' + esc(t) + '</option>'; }).join('') + '</select></label></div><div id="zs-list"></div>';
      function draw() {
        var q = norm(f.q), list = z.list.filter(function (s) {
          return (!f.type || s[8] === f.type || (f.type === '*scan' && (s[14] || []).length)) && (!q || norm([s[0], s[1], s[2], s[3], s[4], s[5], s[6]].join(' ')).indexOf(q) >= 0); });
        var so = f.sort || { col: 0, dir: 1 };
        if (f.sort) {
          var val = [null, function (s) { return s[1]; }, function (s) { return s[2]; }, function (s) { return s[5]; }, function (s) { return s[8]; },
            function (s) { return (z.tunes[s[0]] || []).length || ''; }, function (s) { return (s[14] || []).length ? 1 : ''; }][so.col];
          list = list.map(function (s, i) { return [val ? sortKey(val(s)) : i, i, s]; }).sort(function (a, b) {
            return (val ? sortCmp(a[0], b[0], so.dir) : so.dir * (a[1] - b[1])) || a[1] - b[1]; }).map(function (x) { return x[2]; });
        }
        var sd = function (i) { return so.col === i ? ' data-sorted="' + so.dir + '"' : ''; };
        var size = 200, p = Math.min(page || 0, Math.max(0, Math.ceil(list.length / size) - 1));
        $('#zs-list', v).innerHTML = '<div class="section"><h2>' + (f.q || f.type ? 'Found' : 'All sources') + ' <span class="count">' + fmt(list.length) + '</span></h2>' +
          '<div class="tablewrap"><table data-paged="1"><thead><tr><th' + sd(0) + '>No.</th><th' + sd(1) + '>Year</th><th' + sd(2) + '>Source</th><th' + sd(3) + '>Place</th><th' + sd(4) + '>Kind</th><th class="num"' + sd(5) + '>Melodies</th><th' + sd(6) + '>Scan</th></tr></thead><tbody>' +
          list.slice(p * size, p * size + size).map(function (s) {
            return '<tr><td><a href="#source-' + esc(s[0]) + '">' + esc(s[0]) + '</a></td><td>' + esc(s[1]) + '</td><td><a href="#source-' + esc(s[0]) + '">' + esc(s[2]) + '</a></td><td>' + esc(s[5]) + '</td><td>' + esc(s[8]) + '</td><td class="num">' + ((z.tunes[s[0]] || []).length || '') + '</td><td>' + ((s[14] || []).length ? '<a href="#source-' + esc(s[0]) + '" title="Digitized copy linked">●</a>' : '') + '</td></tr>'; }).join('') +
          '</tbody></table></div>' + pager(list.length, p, size, 'sources-zahn') + '</div>';
      }
      var timer;
      $('#zs-q', v).addEventListener('input', function () { f.q = this.value; page = 0; clearTimeout(timer); timer = setTimeout(draw, 150); });
      $('#zs-type', v).addEventListener('change', function () { f.type = this.value; page = 0; draw(); });
      $('#zs-list', v).addEventListener('sortcol', function (e) {
        f.sort = e.detail; page = 0; draw(); makeSortable();
        var b = $('#zs-list th:nth-child(' + (e.detail.col + 1) + ') .sort', v); if (b) b.focus();
      });
      draw();
    }).catch(function (e) { $('#zs', v).innerHTML = '<p>Zahn\'s source list could not be loaded. <span class="muted">' + esc(e.message) + '</span></p>'; });
  }
  function viewSource(no) {
    var v = view('<p class="muted">Loading…</p>');
    zsources().then(function (z) {
      var s = z.by[no];
      if (!s) return viewMissing('No source numbered ' + no + ' in Zahn\'s list.');
      setTitle(s[2] || 'Zahn source ' + no);
      S.current = { kind: 'source', id: 'Zahn source ' + no, label: s[2] };
      var fact = function (k, x) { return x ? '<div><span class="k">' + k + '</span><span>' + esc(x) + '</span></div>' : ''; };
      var tl = (z.tunes[no] || []).slice().sort(natcmp);
      var i = z.list.indexOf(s), prev = z.list[i - 1], next = z.list[i + 1];
      v.innerHTML = '<div class="crumbs"><a href="#sources-zahn">Zahn\'s sources</a><span>›</span><span>No. ' + esc(no) + '</span></div>' +
        '<div class="record-head"><div><span class="lang tune">Zahn VI</span> <span class="muted">Source no. ' + esc(no) + '</span></div><h1>' + esc(s[2]) + '</h1>' +
        '<div class="meta">' + (s[1] ? '<span><b>Year:</b> ' + esc(s[1]) + '</span>' : '') + (s[8] ? '<span><b>Kind:</b> ' + esc(s[8]) + '</span>' : '') +
        (s[12] && s[12] !== 'high' ? '<span><b>Reading:</b> ' + esc(s[12]) + ' confidence</span>' : '') + '</div>' +
        '<div class="extlinks">' + (s[13] ? '<a href="' + esc(s[13]) + '" rel="noopener">Scan: Zahn VI, p. ' + esc(s[11]) + ' (archive.org)</a>' : '') + '</div></div>' +
        '<div class="two"><div class="section"><div class="card facts">' + fact('Title (as Zahn prints it)', s[3]) + fact('Compiler / editor', s[4]) + fact('Place', s[5]) +
        fact('Printer / publisher', s[6]) + fact('Edition / part', s[7]) + fact('Copy Zahn saw', s[9]) + fact('Zahn\'s remarks, in brief', s[10]) + '</div>' +
        '<p class="muted">From Zahn, vol. 6 (1893), p. ' + esc(s[11]) + '. The short title is in Zahn\'s manner, made for this list.</p>' +
        '<h2>Digitized copy of the book <span class="count">' + (s[14] || []).length + '</span></h2>' +
        ((s[14] || []).length ? '<ul class="rows">' + s[14].map(function (c) {
            var mb = /^same edition/.test(c[2]) ? '' : (c[2] === 'another edition' ? ' <span class="badge">another edition</span>' : badge(c[2] === 'probable' ? 'p' : 'c'));
            return '<li><div class="main"><a href="' + esc(c[0]) + '" rel="noopener">' + esc(c[1]) + '</a>' + mb + '</div><div class="sub">' + esc(c[3]) + (/^same edition \(/.test(c[2]) ? ' · ' + esc(c[2]) : '') + '</div></li>'; }).join('') + '</ul>' +
            '<p class="muted">Links found online in December 2026. <i>Another edition</i> means a different year or edition of the same book, so the melody may differ from what Zahn printed.</p>'
          : '<p class="muted">No digitized copy linked yet. If you know of one, use “Suggest a correction”.</p>') +
        '<p>' + (prev ? '<a href="#source-' + esc(prev[0]) + '">‹ No. ' + esc(prev[0]) + '</a> ' : '') + (next ? ' <a href="#source-' + esc(next[0]) + '">No. ' + esc(next[0]) + ' ›</a>' : '') + '</p></div>' +
        '<div class="section"><h2>Melodies Zahn first found here <span class="count">' + tl.length + '</span></h2>' +
        (tl.length ? '<p class="muted">Tunes whose first source in Zahn is this book. The tie from Zahn\'s citation to this list was made by machine for most tunes and checked for some; <span class="badge p">probable</span> marks the unchecked ones.</p><ul class="rows">' +
          tl.map(function (n) { var u = S.tunes[n]; return '<li><span class="lang tune">Vol. ' + esc(u[1]) + '</span><div class="main">' + tuneLink(n) + ' <span class="first">' + esc(u[5]) + '</span>' + badge(BIBL[u[19]]) + '</div><div class="sub">' + esc([u[7], u[9]].filter(Boolean).join(' · ')) + '</div></li>'; }).join('') + '</ul>'
          : '<p class="muted">No Zahn melody gives this as its first source.</p>') + '</div></div>';
      correctionBar();
    }).catch(function (e) { v.innerHTML = '<p>Zahn\'s source list could not be loaded. <span class="muted">' + esc(e.message) + '</span></p>'; });
  }

  // Open questions: every link marked probable or check, by topic, with a way to answer
  function viewOpen(sec) {
    setTitle('Open questions');
    var groups = {}, add = function (g, title, row) { (groups[g] = groups[g] || { title: title, rows: [] }).rows.push(row); };
    S.tlist.forEach(function (t) {
      if (flagVal(t, 'dup:') || hasFlag(t, 'nd')) return;
      if (t[5] && (t[6] === 'p' || t[6] === 'c') && T(t[5])) {
        var p = T(t[5]);
        add('orig-' + t[1] + '-' + p[1], (LANGS[t[1]] || t[1]) + ' texts: which ' + (LANGS[p[1]] || p[1]) + ' text they translate', [t[0], t[6], 'Original: ' + p[2] + ' (' + p[0] + ')']);
      }
      var os = originalStatus(t);
      if (os === 'tr') add('unsure-tr-' + t[1], (LANGS[t[1]] || t[1]) + ' translations whose original is not identified', [t[0], '', 'Marked as a translation; the original is not found in the index yet']);
      if (os === 'unsure') add('unsure-u-' + t[1], (LANGS[t[1]] || t[1]) + ' texts: original or translation?', [t[0], '', 'No earlier original found, and the original status is not confirmed (or only probable)']);
    });
    S.links.forEach(function (l) {
      if (l[3] !== 'p' && l[3] !== 'c') return;
      var t = T(l[0]); if (!t || flagVal(t, 'dup:')) return;
      add('tune-' + t[1], (LANGS[t[1]] || t[1]) + ' texts: which tune', [l[0], l[3], 'Zahn ' + l[1] + ' · ' + (REL[l[2]] || '')]);
    });
    var keys = Object.keys(groups).sort(function (a, b) {
      var o = function (k) { return k.indexOf('orig-') === 0 ? 0 : k.indexOf('unsure-') === 0 ? 1 : 2; };
      return o(a) - o(b) || groups[b].rows.length - groups[a].rows.length; });
    var isU = function (k) { return k.indexOf('unsure-') === 0; };
    var total = keys.reduce(function (s, k) { return s + (isU(k) ? 0 : groups[k].rows.length); }, 0);
    var totalU = keys.reduce(function (s, k) { return s + (isU(k) ? groups[k].rows.length : 0); }, 0);
    var cur = sec && groups[sec] ? sec : '';
    var lim = 400;
    var body = cur ? (function () {
      var g = groups[cur], rows = g.rows.slice().sort(function (a, b) { return (a[1] === 'c' ? 0 : 1) - (b[1] === 'c' ? 0 : 1) || natcmp(T(a[0])[2], T(b[0])[2]); });
      return '<div class="section"><h2>' + esc(g.title) + ' <span class="count">' + fmt(rows.length) + '</span></h2>' +
        '<ul class="rows">' + rows.slice(0, S.state.openLim || lim).map(function (r) {
          var t = T(r[0]);
          return '<li>' + langChip(t[1]) + '<div class="main"><span class="first">' + textLink(r[0]) + '</span>' + badge(r[1]) + '</div><div class="sub">' + esc(r[2]) + ' · <span class="id">' + esc(r[0]) + '</span> ' +
            '<button type="button" class="btn small" data-ask="' + esc(r[0]) + '">Know the answer?</button></div></li>'; }).join('') + '</ul>' +
        (rows.length > (S.state.openLim || lim) ? '<p><button type="button" class="btn" id="open-more">Show all ' + fmt(rows.length) + '</button></p>' : '') + '</div>';
    })() : '';
    var v = view('<div class="crumbs"><a href="#about">About</a><span>›</span><span>Open questions</span></div><h1>Open questions</h1>' +
      '<p class="lede">' + fmt(total) + ' links in the index are marked <span class="badge p">probable</span> or <span class="badge c">check</span>: the evidence points one way, but no source settles it. If you know the answer for any of them, from a hymnal, a handbook or your own work, please say so.</p>' +
      '<p class="muted">“Check” rows come first within each list. The button opens a correction form for that text: name the source if you can.</p>' +
      '<div class="tablewrap"><table><thead><tr><th>Question</th><th class="num">Check</th><th class="num">Probable</th><th class="num">All</th></tr></thead><tbody>' +
      keys.filter(function (k) { return !isU(k); }).map(function (k) { var g = groups[k], c = g.rows.filter(function (r) { return r[1] === 'c'; }).length;
        return '<tr' + (k === cur ? ' class="on"' : '') + '><td><a href="#open-' + esc(k) + '">' + esc(g.title) + '</a></td><td class="num">' + fmt(c) + '</td><td class="num">' + fmt(g.rows.length - c) + '</td><td class="num">' + fmt(g.rows.length) + '</td></tr>'; }).join('') +
      '</tbody></table></div>' +
      '<h2>Texts with no original linked</h2><p class="muted">' + fmt(totalU) + ' texts other than German have no earlier original in the index: translations whose original is not identified yet, and texts that may be originals but are not confirmed as such (or only as probable).</p>' +
      '<div class="tablewrap"><table><thead><tr><th>Question</th><th class="num">Texts</th></tr></thead><tbody>' +
      keys.filter(isU).map(function (k) { var g = groups[k];
        return '<tr' + (k === cur ? ' class="on"' : '') + '><td><a href="#open-' + esc(k) + '">' + esc(g.title) + '</a></td><td class="num">' + fmt(g.rows.length) + '</td></tr>'; }).join('') +
      '</tbody></table></div>' + body);
    v.addEventListener('click', function (e) {
      var b = e.target.closest('[data-ask]');
      if (b) { var id = b.getAttribute('data-ask'); S.current = { kind: 'text', id: id, label: (T(id) || [])[2] }; openCorrection(); return; }
      if (e.target.id === 'open-more') { S.state.openLim = 1e9; viewOpen(cur); }
    });
    S.current = null;
  }
  function originalsCount() {
    var c = {}, u = {}, r = {};
    S.tlist.forEach(function (t) { var o = originalStatus(t), d = o === 'yes' ? c : o === 'unsure' ? u : o === 'tr' ? r : null; if (d) d[t[1]] = (d[t[1]] || 0) + 1; });
    return { yes: c, unsure: u, tr: r };
  }

  // ------------------------------------------------------------------ tools (2026-12-16): converter, never translated, meter fit, tunes across a family
  function famIds(root) {
    var out = [], walk = function (id, d) { if (d > 8 || !T(id)) return; out.push(id); (S.kids[id] || []).forEach(function (k) { walk(k, d + 1); }); };
    walk(root, 0); return out;
  }
  function mkey(m) { return String(m || '').replace(/\(.*?\)/g, '').replace(/[^0-9]+/g, '.').replace(/^\.+|\.+$/g, ''); }
  // Same meter as the original (so it can be sung to the original's tunes)? 'yes' / 'no' / '' (not known)
  function meterFit(t) {
    var p = t && t[5] && T(rootOf(t[0]));
    if (!p || p === t) return '';
    var a = mkey(t[4]), b = mkey(p[4]);
    return a && b ? (a === b ? 'yes' : 'no') : '';
  }
  function meterFitHtml(t) {
    var f = meterFit(t), p = T(rootOf(t[0]));
    if (f === 'yes') return '<span class="badge o" title="Same syllable count per line as the original (' + esc(p[4]) + '): it fits the original\'s tunes">fits the original\'s tunes</span>';
    if (f === 'no') return '<span class="badge p" title="The original has ' + esc(p[4]) + '">meter differs from the original (' + esc(p[4]) + ')</span>';
    return '';
  }
  // Where the pairings split: which tunes each language's texts in the family are linked to
  function familyTunesHtml(id) {
    var root = rootOf(id), ids = famIds(root);
    if (ids.length < 2) return '';
    var rootTunes = {};
    (S.byText[root] || []).forEach(function (l) { if (l[3] !== 'x') rootTunes[l[1]] = 1; });
    var by = {};
    ids.forEach(function (x) {
      var t = T(x); if (!t || flagVal(t, 'dup:')) return;
      var g = by[t[1]] = by[t[1]] || { z: {}, n: {}, texts: 0 };
      g.texts++;
      (S.byText[x] || []).forEach(function (l) { if (l[3] !== 'x' && (x === root || (l[2] !== 'struct' && l[2] !== 'structalso'))) g.z[l[1]] = (g.z[l[1]] || 0) + 1; });
      (S.nordic.byText[x] || []).forEach(function (n) { g.n[n[0]] = (g.n[n[0]] || 0) + 1; });
    });
    var langs = LORDER.filter(function (l) { return by[l] && (Object.keys(by[l].z).length || Object.keys(by[l].n).length); });
    if (langs.length < 2) return '';
    var split = false;
    var rows = langs.map(function (l) {
      var g = by[l];
      var z = Object.keys(g.z).sort(function (a, b) { return g.z[b] - g.z[a] || natcmp(a, b); });
      var n = Object.keys(g.n);
      var cells = z.slice(0, 8).map(function (no) {
        var other = Object.keys(rootTunes).length && !rootTunes[no];
        if (other) split = true;
        return '<a href="#tune-' + esc(no) + '"' + (other ? ' class="other" title="Not among the original\'s tunes"' : '') + '>Zahn ' + esc(no) + '</a>';
      }).concat(n.map(function (x) { split = true; return nordicLink(x) + ' <span class="id">' + esc(x) + '</span>'; }));
      return '<tr><td>' + langChip(l) + ' ' + esc(LANGS[l]) + ' <span class="muted">(' + g.texts + ')</span></td><td>' + cells.join(', ') + (z.length > 8 ? ' …' : '') + '</td></tr>';
    });
    return '<div class="section"><h2>Tunes across the family</h2><p class="muted">Which tunes the texts of this family are sung to, language by language, as the hymnals and tune books indexed here give them (a translation that only inherits its original\'s tunes is not counted)' +
      (split ? '; <span class="other-key">underlined dotted</span>: a tune the original is not linked to, or a Nordic melody — where the traditions part ways' : '') + '.</p>' +
      '<div class="tablewrap"><table><thead><tr><th>Language (texts)</th><th>Tunes</th></tr></thead><tbody>' + rows.join('') + '</tbody></table></div></div>';
  }

  // Never translated: originals with no translation into a language
  function viewUntranslated() {
    setTitle('Never translated');
    var f = S.state.ut = S.state.ut || { from: 'de', into: 'en', tune: '', author: '', to: '', sort: 'hym' };
    var opts = function (list, cur) { return list.map(function (o) { return '<option value="' + o[0] + '"' + (cur === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join(''); };
    var L = LORDER.filter(function (l) { return l !== 'nn'; }).map(function (l) { return [l, LANGS[l]]; });
    var v = view('<h1>Never translated</h1><p class="lede">Originals that have no translation yet into a language, as far as this index knows. Useful for finding hymns worth translating, or to check whether a translation exists after all.</p>' +
      '<div class="adv-grid" style="margin-bottom:1rem">' +
      '<label for="ut-from">Originals in<select id="ut-from">' + opts(L, f.from) + '</select></label>' +
      '<label for="ut-into">Not translated into<select id="ut-into">' + opts([['any', 'any language (no translation at all)']].concat(L), f.into) + '</select></label>' +
      '<label for="ut-tune">Tune<select id="ut-tune">' + opts([['', 'Any'], ['own', 'Has a Zahn tune of its own'], ['any', 'Has a Zahn or Nordic tune']], f.tune) + '</select></label>' +
      '<label for="ut-author">Author<input type="text" id="ut-author" value="' + esc(f.author) + '" placeholder="e.g. Gerhardt"></label>' +
      '<label for="ut-to">Written up to (year)<input type="text" id="ut-to" inputmode="numeric" value="' + esc(f.to) + '" placeholder="e.g. 1900"></label>' +
      '<label for="ut-sort">Order<select id="ut-sort">' + opts([['hym', 'Most hymnals first'], ['tr', 'Most translations into other languages first'], ['az', 'First line A–Z']], f.sort) + '</select></label>' +
      '</div><div id="ut-out"></div>');
    function draw() {
      var na = norm(f.author), out = [];
      S.tlist.forEach(function (t) {
        if (t[1] !== f.from || originalStatus(t) !== 'yes') return;
        if (na && !byName(t[0], na)) return;
        if (f.to) { var y = parseInt(t[8], 10); if (!y || y > +f.to) return; }
        if (f.tune === 'own' && !tuneSplit(t[0]).own.length) return;
        if (f.tune === 'any' && !(S.byText[t[0]] || []).length && !S.nordic.byText[t[0]]) return;
        var fam = famIds(t[0]), langs = {};
        fam.forEach(function (x) { if (x !== t[0] && T(x)) langs[T(x)[1]] = 1; if (T(x) && enLinks(T(x)).length) langs.en = 1; });
        if (f.into === 'any' ? fam.length > 1 || langs.en : langs[f.into] || (f.into === 'no' && langs.nn)) return;
        out.push([t[0], (S.apByText[t[0]] || []).length, Object.keys(langs)]);
      });
      out.sort(f.sort === 'az' ? function (a, b) { return T(a[0]).n.localeCompare(T(b[0]).n); } :
        f.sort === 'tr' ? function (a, b) { return b[2].length - a[2].length || b[1] - a[1]; } : function (a, b) { return b[1] - a[1] || b[2].length - a[2].length; });
      var lim = 500;
      $('#ut-out', v).innerHTML = '<div class="section"><h2>Found <span class="count">' + fmt(out.length) + '</span></h2>' +
        (out.length > lim ? '<p class="muted">The first ' + lim + ' are shown.</p>' : '') + '<ul class="rows">' + out.slice(0, lim).map(function (r) {
          var t = T(r[0]);
          return '<li>' + langChip(t[1]) + '<div class="main"><span class="first">' + textLink(r[0]) + '</span></div><div class="sub">' + esc(who(t)) + (t[3] ? ' · ' : '') + '<span class="id">' + esc(r[0]) + '</span>' +
            (t[8] ? ' · ' + (hasFlag(t, 'yb') ? 'by ' : '') + esc(t[8]) : '') + ' · in ' + r[1] + ' hymnal' + (r[1] === 1 ? '' : 's') + ' here' + (r[2].length ? ' · translated into ' + r[2].map(function (l) { return esc(LANGS[l] || l); }).join(', ') : '') + '</div></li>';
        }).join('') + '</ul><p class="muted">“In N hymnals” counts the hymnals indexed here that print this text itself. A translation may exist that this index does not hold.</p></div>';
    }
    var read = function () { f.from = $('#ut-from', v).value; f.into = $('#ut-into', v).value; f.tune = $('#ut-tune', v).value; f.author = $('#ut-author', v).value.trim(); f.to = $('#ut-to', v).value.trim(); f.sort = $('#ut-sort', v).value; draw(); };
    v.querySelectorAll('select').forEach(function (e) { e.addEventListener('change', read); });
    v.querySelectorAll('input').forEach(function (e) { e.addEventListener('change', read); });
    draw();
  }

  // Tune number converter
  var CV = null;
  function convertData() {
    if (CV) return Promise.resolve(CV);
    return getJSON('convert.json').then(function (d) {
      CV = { sys: d.systems, rows: d.rows, byT: {} };
      d.rows.forEach(function (r) { (CV.byT[r[2] + ':' + r[3]] = CV.byT[r[2] + ':' + r[3]] || []).push(r); });
      return CV;
    });
  }
  function viewConvert(pre) {
    setTitle('Tune number converter');
    var v = view('<h1>Tune number converter</h1><p class="lede">Type a melody number from a chorale book or hymnal, a BWV number, a Zahn number, a Nordic tune ID (DK-T0004) or a hymnary.org tune name, and see the tune it stands for and its number in every other book indexed here.</p><div id="cv"><p class="muted">Loading…</p></div>');
    convertData().then(function (c) {
      var st = S.state.cv = S.state.cv || { sys: 'zahn', q: pre || '' };
      if (pre) { st.q = pre; st.sys = /^[A-Z]{2}-T\d+$/i.test(pre) ? 'nordic' : 'zahn'; }
      var SYS = [['zahn', 'Zahn number'], ['nordic', 'Nordic tune ID'], ['hymnary', 'hymnary.org tune name']].concat(c.sys);
      var name = {}; SYS.forEach(function (s) { name[s[0]] = s[1]; });
      $('#cv', v).innerHTML = '<div class="adv-grid" style="margin-bottom:1rem"><label for="cv-sys">Number from<select id="cv-sys">' + SYS.map(function (s) { return '<option value="' + s[0] + '"' + (st.sys === s[0] ? ' selected' : '') + '>' + esc(s[1]) + '</option>'; }).join('') + '</select></label>' +
        '<label for="cv-q">Number or name<input type="search" id="cv-q" value="' + esc(st.q) + '" placeholder="e.g. 115" spellcheck="false"></label></div><div id="cv-out"></div>' +
        '<p class="muted">Numbers come from the melody indexes and tune-book readings of this project: page numbers for Breitendich, Guldberg and the Kingo books, melody or hymn numbers for the others. A tie marked <span class="badge p">probable</span> rests on a name, not on notes compared.</p>';
      function targets() {
        var q = st.q.trim(); if (!q) return [];
        if (st.sys === 'zahn') return S.tunes[q] ? [['Z', q, '', '']] : [];
        if (st.sys === 'nordic') return NT(q.toUpperCase()) ? [['N', q.toUpperCase(), '', '']] : [];
        if (st.sys === 'hymnary') { var nq = norm(q), out = [];
          Object.keys(S.tunenames).forEach(function (no) { (S.tunenames[no] || []).forEach(function (n) { if (norm(n[0]).indexOf(nq) === 0 && S.tunes[no]) out.push(['Z', no, n[0], n[1] ? 'c' : '']); }); });
          return out; }
        var qq = q.toLowerCase().replace(/^(p\.|no\.|nr\.|bwv)\s*/, ''); if (st.sys === 'bwv') qq = qq.replace(/\s*\/\s*/, '.');
        return c.rows.filter(function (r) { return r[0] === st.sys && r[1].toLowerCase() === qq; }).map(function (r) { return [r[2], r[3], r[4], r[5]]; });
      }
      function draw() {
        var ts = targets(), seen = {};
        ts = ts.filter(function (x) { var k = x[0] + x[1]; if (seen[k]) return false; seen[k] = 1; return true; });
        $('#cv-out', v).innerHTML = !st.q.trim() ? '' : !ts.length ? '<p class="muted">No tune found for ' + esc(name[st.sys]) + ' “' + esc(st.q) + '”.</p>' : ts.map(function (x) {
          var head = x[0] === 'Z' ? tuneLink(x[1]) + ' <span class="first">' + esc(tuneLabel(x[1])) + '</span>' : nordicLink(x[1]) + ' <span class="id">' + esc(x[1]) + '</span>';
          var rows = (c.byT[x[0] + ':' + x[1]] || []).slice().sort(function (a, b) { return natcmp(name[a[0]], name[b[0]]) || natcmp(a[1], b[1]); });
          var zn = x[0] === 'Z' ? (S.nordic.z[x[1]] || []) : [];
          return '<div class="card" style="margin-bottom:1rem;padding:1rem"><h3 style="margin-top:0">' + head + badge(x[3]) + (x[2] ? ' <span class="muted">as “' + esc(x[2]) + '”</span>' : '') + '</h3>' +
            (rows.length ? '<div class="tablewrap"><table><thead><tr><th>Book</th><th>Number</th><th>Name there</th></tr></thead><tbody>' + rows.map(function (r) {
              return '<tr><td>' + esc(name[r[0]] || r[0]) + '</td><td class="mono">' + esc(r[0] === 'bwv' ? bwvLabel(r[1]).replace(/^BWV /, '') : r[1]) + '</td><td>' + esc(r[4]) + badge(r[5]) + '</td></tr>'; }).join('') + '</tbody></table></div>'
              : '<p class="muted">No other book number recorded for this tune.</p>') +
            (x[0] === 'Z' && (S.tunenames[x[1]] || []).length ? '<p><b>hymnary.org tune names:</b> ' + S.tunenames[x[1]].map(function (n) { return esc(n[0]); }).join('; ') + '</p>' : '') + '</div>';
        }).join('');
      }
      var timer;
      $('#cv-q', v).addEventListener('input', function () { st.q = this.value; clearTimeout(timer); timer = setTimeout(draw, 150); });
      $('#cv-sys', v).addEventListener('change', function () { st.sys = this.value; draw(); });
      draw();
    }).catch(function (e) { $('#cv', v).innerHTML = '<p>The converter data could not be loaded. <span class="muted">' + esc(e.message) + '</span></p>'; });
  }

  // ------------------------------------------------------------------ router
  function route() {
    var h = decodeURIComponent(location.hash.replace(/^#/, ''));
    var m, nav = 'home';
    S.current = null;
    if (!h || h === 'home') viewHome();
    else if ((m = /^text-(.+)$/.exec(h))) viewText(m[1]);
    else if ((m = /^tune-(.+)$/.exec(h))) { viewTune(m[1]); nav = 'tunes'; }
    else if ((m = /^tunes-az(?:-([a-z]))?(?:-p(\d+))?$/.exec(h))) { viewTunesAZ(m[1], m[2] ? m[2] - 1 : 0); nav = 'tunes'; }
    else if ((m = /^tunes-zahn(?:-p(\d+))?$/.exec(h))) { viewTunesZahn(m[1] ? m[1] - 1 : 0); nav = 'tunes'; }
    else if (h === 'tunes-meter') { viewTunesMeter(); nav = 'tunes'; }
    else if ((m = /^tunes-nordic(?:-([a-z]))?$/.exec(h))) { viewTunesNordic(m[1]); nav = 'tunes'; }
    else if ((m = /^ntune-(.+)$/.exec(h))) { viewNordicTune(m[1]); nav = 'tunes'; }
    else if ((m = /^sources-zahn(?:-p(\d+))?$/.exec(h))) { viewSourcesZahn(m[1] ? m[1] - 1 : 0); nav = 'tunes'; }
    else if ((m = /^source-(.+)$/.exec(h))) { viewSource(m[1]); nav = 'tunes'; }
    else if ((m = /^open(?:-(.+))?$/.exec(h))) { viewOpen(m[1]); nav = 'about'; }
    else if (h === 'untranslated') { viewUntranslated(); nav = 'home'; }
    else if ((m = /^convert(?:-(.+))?$/.exec(h))) { viewConvert(m[1]); nav = 'tunes'; }
    else if ((m = /^meter-(.+)$/.exec(h))) { viewTunesMeter(m[1]); nav = 'tunes'; }
    else if ((m = /^people(?:-([a-z]))?$/.exec(h))) { viewPeople(m[1]); nav = 'people'; }
    else if ((m = /^person-(.+)$/.exec(h))) { viewPerson(m[1]); nav = 'people'; }
    else if (h === 'hymnals') { viewHymnals(); nav = 'hymnals'; }
    else if ((m = /^hymnal-(.+)$/.exec(h))) { viewHymnal(m[1]); nav = 'hymnals'; }
    else if ((m = /^compare(?:-(.+))?$/.exec(h))) { if (m[1]) S.state.cmpA = m[1]; viewCompare(m[1]); nav = 'compare'; }
    else if (h === 'melody') { viewMelody(); nav = 'melody'; }
    else if (h === 'charts') { if (window.TTCharts) window.TTCharts.page(); else viewMissing('The charts could not be loaded.'); nav = 'charts'; }
    else if (h === 'about') { viewAbout(); nav = 'about'; }
    else if (h === 'sources') { viewSources(); nav = 'about'; }
    else if (h === 'data') { viewData(); nav = 'about'; }
    else viewMissing('This address does not match a page.');
    document.querySelectorAll('.nav a').forEach(function (a) { a.classList.toggle('on', a.getAttribute('data-nav') === nav); });
    correctionBar();
    window.scrollTo(0, 0);
  }

  function initScholar() {
    // light/dark: follows the device until the reader presses the button, then remembers the choice
    var themeBtn = $('#theme'), root = document.documentElement;
    var sysDark = window.matchMedia('(prefers-color-scheme: dark)');
    var isDark = function () { var t = root.getAttribute('data-theme'); return t ? t === 'dark' : sysDark.matches; };
    var themeLabel = function () { themeBtn.textContent = isDark() ? 'Light theme' : 'Dark theme'; };
    themeLabel();
    if (sysDark.addEventListener) sysDark.addEventListener('change', themeLabel);
    themeBtn.addEventListener('click', function () {
      var t = isDark() ? 'light' : 'dark';
      root.setAttribute('data-theme', t);
      try { localStorage.setItem('tt-theme', t); } catch (e) { /* storage unavailable */ }
      themeLabel();
    });
    var box = $('#scholar');
    try { S.scholar = localStorage.getItem('tt-scholar') === '1'; } catch (e) { S.scholar = false; }
    box.checked = S.scholar;
    document.body.classList.toggle('scholar', S.scholar);
    box.addEventListener('change', function () {
      S.scholar = box.checked;
      document.body.classList.toggle('scholar', S.scholar);
      try { localStorage.setItem('tt-scholar', S.scholar ? '1' : '0'); } catch (e) { /* storage unavailable */ }
      route();
    });
  }

  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') $('#dlg').hidden = true; });
  $('#dlg-close').addEventListener('click', function () { $('#dlg').hidden = true; });
  $('#dlg').addEventListener('click', function (e) { if (e.target.id === 'dlg') $('#dlg').hidden = true; });
  initScholar();
  load().then(function () {
    window.addEventListener('hashchange', route);
    route();
  }).catch(function (e) {
    $('#main').innerHTML = '<div class="loading"><p>The index could not be loaded.</p><p class="muted">' + esc(e.message) + '</p></div>';
  });

  window.TT = { S: S, search: search, toAbc: toAbc, toMusicXml: toMusicXml, readLengths: readLengths, abcLengths: abcLengths, melodyMatch: melodyMatch, parseNotes: parseNotes,
    T: T, kidsOf: kidsOf, rootOf: rootOf, view: view, setTitle: setTitle, esc: esc, fmt: fmt, LANGS: LANGS, LORDER: LORDER,
    hasFlag: hasFlag, flagVal: flagVal, meterKey: meterKey, getJSON: getJSON };
})();
