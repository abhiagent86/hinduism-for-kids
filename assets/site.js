/* HinduQuest — navigation and the badge store shared by the games. */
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
    var hoverOK = window.matchMedia('(hover: hover) and (pointer: fine)');
    document.querySelectorAll('.menus > li').forEach(function (li) {
      var d = li.querySelector('details'), t;
      if (!d) return;
      li.addEventListener('mouseenter', function () { if (!hoverOK.matches || window.innerWidth <= 1060) return; clearTimeout(t); all.forEach(function (o) { if (o !== d) o.open = false; }); d.open = true; });
      li.addEventListener('mouseleave', function () { if (!hoverOK.matches || window.innerWidth <= 1060) return; t = setTimeout(function () { d.open = false; }, 200); });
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
  var QS = window.HFK_QUESTS || { hard: { stages: window.HFK_QUEST || [], master: ['Quest Master', 'ज्ञानी Gyani'] } };
  var MODE = HFK.get('questMode', 'easy'); if (!Object.prototype.hasOwnProperty.call(QS, MODE)) MODE = 'hard';
  var Q = QS[MODE].stages;
  var css = document.querySelector('link[rel=stylesheet][href*="assets/style.css"]');
  var ROOT = css ? css.getAttribute('href').replace(/assets\/style\.css.*$/, '') : '';
  var BADGES = window.HFK_BADGES || [];
  function badgeInfo(k) { for (var i = 0; i < BADGES.length; i++) if (BADGES[i].k === k) return BADGES[i]; return null; }
  /* The medal picture for a badge key, e.g. 'pandit:puja'; used by the games' winning screens too. */
  HFK.root = ROOT;
  HFK.badgeImg = function (k, cls) { var b = badgeInfo(k); return b ? '<img class="' + (cls || 'won-medal') + '" src="' + ROOT + 'assets/badges/' + b.s + '.svg" alt="' + esc(b.name) + ' badge">' : ''; };
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  function isDone(it) { return it.t === 'read' ? !!HFK.get('read:' + it.p, false) : !!HFK.get('badge:' + it.k, false); }
  function href(it) { return ROOT + (it.t === 'read' ? it.p : it.href); }
  function counts(st) { var d = 0, n = 0; (st || Q).forEach(function (s) { s.items.forEach(function (it) { n++; if (isDone(it)) d++; }); }); return { d: d, n: n }; }
  function next(skip, st) { st = st || Q; for (var i = 0; i < st.length; i++) for (var j = 0; j < st[i].items.length; j++) { var it = st[i].items[j]; if (!isDone(it) && !(skip && it.p === skip)) return { stage: st[i], item: it }; } return null; }
  function rank(p) { return p >= 1 ? QS[MODE].master : p >= 0.75 ? ['Scholar', 'विद्वान Vidvan'] : p >= 0.5 ? ['Pilgrim', 'यात्री Yatri'] : p >= 0.25 ? ['Explorer', 'खोजी Khoji'] : ['Seeker', 'जिज्ञासु Jigyasu']; }
  function findStage(st, p) { var f = null; st.forEach(function (s) { s.items.forEach(function (it) { if (it.p === p) f = s; }); }); return f; }
  HFK.quest = { quests: QS, mode: MODE, stages: Q, isDone: isDone, counts: counts, next: next };

  /* Ticks beside pages already read, in the menu dropdowns. */
  document.querySelectorAll('.site-nav a[data-p], .tabs a[data-p]').forEach(function (a) { if (HFK.get('read:' + a.dataset.p, false)) a.classList.add('read'); });
  (function () { var bar = document.querySelector('.tabs'), cur = bar && bar.querySelector('a[aria-current]'); if (bar && cur && bar.scrollWidth > bar.clientWidth) bar.scrollLeft = cur.offsetLeft - 16; })();

  /* Story library: tick stories already read. */
  document.querySelectorAll('.tiles a[href*="stories/"]').forEach(function (a) {
    var m = a.getAttribute('href').match(/stories\/[^\/]+\/$/);
    if (m && HFK.get('read:' + m[0], false)) a.classList.add('is-read');
  });

  /* The "I've read this page" button. */
  var box = document.querySelector('[data-read-path]');
  if (box) {
    var p = box.dataset.readPath, btn = box.querySelector('.qd-btn'), st = box.querySelector('.qd-status'), nx = box.querySelector('.qd-next');
    var stage = findStage(Q, p), other = false;
    if (!stage && MODE !== 'hard') { stage = findStage(QS.hard.stages, p); other = !!stage; }
    function paint() {
      var on = !!HFK.get('read:' + p, false);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false'); btn.classList.toggle('on', on);
      btn.textContent = on ? '✓ Read! (tap to undo)' : '✓ I’ve read this page';
      if (stage) {
        var d = stage.items.filter(isDone).length;
        st.textContent = (on ? 'Ticked off! ' : 'Finished? Tick it off. ') + stage.title + ' stage' + (other ? ' of the Challenge quest' : '') + ': ' + d + ' of ' + stage.items.length + ' steps done.';
      }
      var n = next(p), qt = esc(QS[MODE].title), here = !!findStage(Q, p);
      if (n) {
        nx.innerHTML = (on ? 'Next in your ' + qt + ': ' : 'After this page: ') + '<a href="' + href(n.item) + '">' + esc(n.item.label) + '</a> · <a href="' + ROOT + '#quest">Quest map</a>';
      } else if (here && !on) {
        nx.innerHTML = 'This is the last step of your ' + qt + '. Tick it off to finish!';
      } else if (MODE !== 'hard') {
        var h = next(p, QS.hard.stages);
        nx.innerHTML = h ? '🎉 You finished the ' + qt + '! <a href="' + ROOT + '#quest">Get your certificate</a>, then try the Challenge quest: <a href="' + href(h.item) + '">' + esc(h.item.label) + '</a>'
                         : '🎉 You have completed both quests! <a href="' + ROOT + '#quest">Get your certificates</a>';
      } else {
        nx.innerHTML = '🎉 You have completed the whole ' + qt + '! <a href="' + ROOT + '#quest">Get your certificate</a>';
      }
      document.querySelectorAll('.site-nav a[data-p="' + p + '"], .tabs a[data-p="' + p + '"]').forEach(function (a) { a.classList.toggle('read', on); });
    }
    btn.addEventListener('click', function () { HFK.set('read:' + p, !HFK.get('read:' + p, false)); paint(); });
    paint();
  }

  /* The quest map on the home page. */
  var map = document.getElementById('quest-map');
  if (!map) return;
  var picks = document.querySelectorAll('.qpick .qp');
  picks.forEach(function (b) {
    b.addEventListener('click', function () {
      MODE = b.dataset.mode; HFK.set('questMode', MODE); Q = QS[MODE].stages; HFK.quest.mode = MODE; HFK.quest.stages = Q;
      map.querySelectorAll('details[open]').forEach(function (d) { d.open = false; });
      render();
    });
  });
  function render() {
    picks.forEach(function (b) {
      var on = b.dataset.mode === MODE, c = counts(QS[b.dataset.mode].stages);
      b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.classList.toggle('on', on);
      b.querySelector('.qp-prog').textContent = c.d + ' of ' + c.n + ' steps' + (c.d >= c.n ? ' ✓' : '');
    });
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
        var ok = isDone(it), b = it.t === 'badge' && badgeInfo(it.k);
        var mk = b ? '<img class="mk-b' + (ok ? '' : ' todo') + '" src="' + ROOT + 'assets/badges/' + b.s + '.svg" alt="">' : '<span class="mk" aria-hidden="true">' + (ok ? '✓' : '') + '</span>';
        return '<li class="' + (ok ? 'ok' : '') + (b ? ' is-badge' : '') + '">' + mk + '<a href="' + href(it) + '">' + esc(it.label) + '</a>' + (ok ? '<span class="sr"> (done)</span>' : '') + '</li>';
      }).join('');
      return '<details class="stage' + (all ? ' complete' : '') + '" data-id="' + s.id + '"' + (isOpen ? ' open' : '') + '><summary>' +
        '<span class="st-n">' + (all ? '✓' : (i + 1)) + '</span><span class="st-ic" aria-hidden="true">' + s.icon + '</span>' +
        '<span class="st-t"><b>' + esc(s.title) + '</b><small>' + esc(s.blurb) + '</small></span>' +
        '<span class="st-p">' + d + ' / ' + s.items.length + '</span><i class="st-bar"><b style="width:' + (d / s.items.length * 100) + '%"></b></i></summary>' +
        '<ul class="st-items">' + items + '</ul></details>';
    }).join('');
    renderBadges();
    var nx = document.getElementById('q-next');
    nx.innerHTML = n ? '<b>Your next step:</b> <a class="btn alt" href="' + href(n.item) + '">' + esc(n.item.label) + ' →</a>'
                     : '<b>🎉 ' + esc(QS[MODE].title) + ' complete!</b> ' + (MODE === 'easy' ? '<button class="btn alt" type="button" id="go-hard">Start the Challenge quest →</button>' : 'Every page read and every activity finished.');
    var gh = document.getElementById('go-hard'); if (gh) gh.addEventListener('click', function () { var b = document.querySelector('.qp[data-mode=hard]'); if (b) { b.click(); b.focus(); } });
    var cert = document.getElementById('certificate');
    cert.hidden = pct < 1;
    if (pct >= 1) {
      var ck = MODE === 'hard' ? 'completedOn' : 'completedOn:' + MODE;
      if (!HFK.get(ck, null)) HFK.set(ck, new Date().toISOString().slice(0, 10));
      var dt = new Date(HFK.get(ck, '') + 'T12:00:00');
      document.getElementById('cert-date').textContent = isNaN(dt) ? '' : dt.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
      document.getElementById('cert-name').textContent = HFK.get('name', '') || 'A brave young seeker';
      if (QS[MODE].cert) { document.getElementById('cert-text').innerHTML = QS[MODE].cert; document.getElementById('cert-rank').textContent = QS[MODE].certRank; }
    }
  }
  var FRESH = null; /* badges won since the last visit to the home page: worked out once per visit */
  function renderBadges() {
    var list = document.getElementById('bs-list'); if (!list || !BADGES.length) return;
    if (FRESH === null) { FRESH = {}; BADGES.forEach(function (b) { if (HFK.get('badge:' + b.k, false) && !HFK.get('badgeSeen:' + b.k, false)) { FRESH[b.k] = 1; HFK.set('badgeSeen:' + b.k, true); } }); }
    var won = 0;
    list.innerHTML = BADGES.map(function (b) {
      var ok = !!HFK.get('badge:' + b.k, false), isNew = ok && !!FRESH[b.k];
      if (ok) won++;
      return '<li class="bdg' + (ok ? ' won' : '') + (isNew ? ' new' : '') + '"><a href="' + ROOT + b.href + '">' +
        (isNew ? '<span class="bdg-new">New!</span>' : '') +
        '<img src="' + ROOT + 'assets/badges/' + b.s + '.svg" alt=""><b>' + esc(b.name) + '</b><small>' + (ok ? 'Won!' : esc(b.how)) + '</small>' +
        '<span class="sr">' + (ok ? ' (badge won)' : ' (not won yet)') + '</span></a></li>';
    }).join('');
    document.getElementById('bs-count').innerHTML = '<b>' + won + '</b> of ' + BADGES.length + ' won' + (won === BADGES.length ? ' 🎉' : '');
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
  if (rs) rs.addEventListener('click', function () { if (confirm('Start both quests again? This clears all ticks, scores and badges on this device.')) { var m = MODE; HFK.clear(); HFK.set('questMode', m); render(); } });
  window.addEventListener('pageshow', render);
})();
