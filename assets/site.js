/* Hinduism for Kids — navigation and the badge store shared by the games. */
(function () {
  var nav = document.querySelector('.site-nav');
  if (nav) {
    var btn = nav.querySelector('.menu-btn');
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? 'Close' : 'Menu';
    });
    var all = nav.querySelectorAll('details');
    all.forEach(function (d) {
      d.addEventListener('toggle', function () {
        if (d.open) all.forEach(function (o) { if (o !== d) o.open = false; });
      });
    });
    document.addEventListener('click', function (e) {
      if (!nav.contains(e.target)) {
        all.forEach(function (d) { d.open = false; });
        if (nav.classList.contains('open')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.textContent = 'Menu'; }
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') all.forEach(function (d) { d.open = false; });
    });
  }
})();

/* A tiny progress store. Browser storage can be missing or blocked, so every call is guarded. */
window.HFK = (function () {
  var KEY = 'hfk-progress-v1';
  function read() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function write(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} }
  return {
    get: function (k, dflt) { var d = read(); return d[k] === undefined ? dflt : d[k]; },
    set: function (k, v) { var d = read(); d[k] = v; write(d); },
    best: function (k, score) { var d = read(); if (!d[k] || score > d[k]) { d[k] = score; write(d); return true; } return false; },
    clear: function () { try { localStorage.removeItem(KEY); } catch (e) {} },
    shuffle: function (a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  };
})();

/* ---------- The quest: page ticks, the "I've read this page" button and the home-page quest map ---------- */
(function () {
  var Q = window.HFK_QUEST || [];
  var css = document.querySelector('link[rel=stylesheet][href*="assets/style.css"]');
  var ROOT = css ? css.getAttribute('href').replace(/assets\/style\.css.*$/, '') : '';
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  function isDone(it) { return it.t === 'read' ? !!HFK.get('read:' + it.p, false) : !!HFK.get('badge:' + it.k, false); }
  function href(it) { return ROOT + (it.t === 'read' ? it.p : it.href); }
  function counts() { var d = 0, n = 0; Q.forEach(function (s) { s.items.forEach(function (it) { n++; if (isDone(it)) d++; }); }); return { d: d, n: n }; }
  function next(skip) { for (var i = 0; i < Q.length; i++) for (var j = 0; j < Q[i].items.length; j++) { var it = Q[i].items[j]; if (!isDone(it) && !(skip && it.p === skip)) return { stage: Q[i], item: it }; } return null; }
  function rank(p) { return p >= 1 ? ['Quest Master', 'ज्ञानी Gyani'] : p >= 0.75 ? ['Scholar', 'विद्वान Vidvan'] : p >= 0.5 ? ['Pilgrim', 'यात्री Yatri'] : p >= 0.25 ? ['Explorer', 'खोजी Khoji'] : ['Seeker', 'जिज्ञासु Jigyasu']; }
  HFK.quest = { stages: Q, isDone: isDone, counts: counts, next: next };

  /* Ticks on the page tabs, and keep the current tab in view. */
  document.querySelectorAll('.tabs a[data-p]').forEach(function (a) { if (HFK.get('read:' + a.dataset.p, false)) a.classList.add('read'); });
  var strip = document.querySelector('.tabs'), cur = strip && strip.querySelector('a[aria-current]');
  if (cur) strip.scrollLeft = cur.offsetLeft - strip.clientWidth / 2 + cur.offsetWidth / 2;

  /* Story library: tick stories already read. */
  document.querySelectorAll('.tiles a[href*="stories/"]').forEach(function (a) {
    var m = a.getAttribute('href').match(/stories\/[^\/]+\/$/);
    if (m && HFK.get('read:' + m[0], false)) a.classList.add('is-read');
  });

  /* The "I've read this page" button. */
  var box = document.querySelector('[data-read-path]');
  if (box) {
    var p = box.dataset.readPath, btn = box.querySelector('.qd-btn'), st = box.querySelector('.qd-status'), nx = box.querySelector('.qd-next');
    var stage = null;
    Q.forEach(function (s) { s.items.forEach(function (it) { if (it.p === p) stage = s; }); });
    function paint() {
      var on = !!HFK.get('read:' + p, false);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false'); btn.classList.toggle('on', on);
      btn.textContent = on ? '✓ Read! (tap to undo)' : '✓ I’ve read this page';
      if (stage) {
        var d = stage.items.filter(isDone).length;
        st.textContent = (on ? 'Ticked off! ' : 'Finished? Tick it off. ') + stage.title + ' stage: ' + d + ' of ' + stage.items.length + ' steps done.';
      }
      var n = next(p);
      nx.innerHTML = n ? (on ? 'Next in your quest: ' : 'After this page: ') + '<a href="' + href(n.item) + '">' + esc(n.item.label) + '</a> · <a href="' + ROOT + '#quest">Quest map</a>'
                   : on ? '🎉 You have completed the whole quest! <a href="' + ROOT + '#quest">Get your certificate</a>'
                        : 'This is the last step of your quest. Tick it off to finish!';
      var tab = document.querySelector('.tabs a[data-p="' + p + '"]'); if (tab) tab.classList.toggle('read', on);
    }
    btn.addEventListener('click', function () { HFK.set('read:' + p, !HFK.get('read:' + p, false)); paint(); });
    paint();
  }

  /* The quest map on the home page. */
  var map = document.getElementById('quest-map');
  if (!map) return;
  function render() {
    var c = counts(), pct = c.n ? c.d / c.n : 0, r = rank(pct);
    document.getElementById('q-rank').textContent = r[0];
    document.getElementById('q-rank-hi').textContent = r[1];
    document.getElementById('q-done').textContent = c.d;
    document.getElementById('q-total').textContent = c.n;
    document.getElementById('q-pct').textContent = Math.round(pct * 100) + '%';
    document.getElementById('q-bar').style.width = (pct * 100) + '%';
    var open = {};
    map.querySelectorAll('details[open]').forEach(function (d) { open[d.dataset.id] = 1; });
    var n = next();
    map.innerHTML = Q.map(function (s, i) {
      var d = s.items.filter(isDone).length, all = d === s.items.length;
      var isOpen = open[s.id] || (n && n.stage === s);
      var items = s.items.map(function (it) {
        var ok = isDone(it);
        return '<li class="' + (ok ? 'ok' : '') + '"><span class="mk" aria-hidden="true">' + (ok ? '✓' : '') + '</span><a href="' + href(it) + '">' + esc(it.label) + '</a>' + (ok ? '<span class="sr"> (done)</span>' : '') + '</li>';
      }).join('');
      return '<details class="stage' + (all ? ' complete' : '') + '" data-id="' + s.id + '"' + (isOpen ? ' open' : '') + '><summary>' +
        '<span class="st-n">' + (all ? '✓' : (i + 1)) + '</span><span class="st-ic" aria-hidden="true">' + s.icon + '</span>' +
        '<span class="st-t"><b>' + esc(s.title) + '</b><small>' + esc(s.blurb) + '</small></span>' +
        '<span class="st-p">' + d + ' / ' + s.items.length + '</span><i class="st-bar"><b style="width:' + (d / s.items.length * 100) + '%"></b></i></summary>' +
        '<ul class="st-items">' + items + '</ul></details>';
    }).join('');
    var nx = document.getElementById('q-next');
    nx.innerHTML = n ? '<b>Your next step:</b> <a class="btn alt" href="' + href(n.item) + '">' + esc(n.item.label) + ' →</a>' : '<b>🎉 Quest complete!</b> Every page read and every activity finished.';
    var cert = document.getElementById('certificate');
    cert.hidden = pct < 1;
    if (pct >= 1) {
      if (!HFK.get('completedOn', null)) HFK.set('completedOn', new Date().toISOString().slice(0, 10));
      var dt = new Date(HFK.get('completedOn', '') + 'T12:00:00');
      document.getElementById('cert-date').textContent = isNaN(dt) ? '' : dt.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
      document.getElementById('cert-name').textContent = HFK.get('name', '') || 'A brave young seeker';
    }
  }
  render();
  var nameIn = document.getElementById('cert-input');
  if (nameIn) {
    nameIn.value = HFK.get('name', '');
    nameIn.addEventListener('input', function () { HFK.set('name', nameIn.value.trim()); render(); });
  }
  var pr = document.getElementById('cert-print');
  if (pr) pr.addEventListener('click', function () { document.body.classList.add('print-cert'); window.print(); setTimeout(function () { document.body.classList.remove('print-cert'); }, 500); });
  var rs = document.getElementById('reset-quest');
  if (rs) rs.addEventListener('click', function () { if (confirm('Start the quest again? This clears all ticks, scores and badges on this device.')) { HFK.clear(); render(); } });
  window.addEventListener('pageshow', render);
})();
