/* Be the Pandit-ji: a hands-on puja and havan.
   1. Gather: drag the right things onto the thali or mat (wrong things bounce back, with a reason).
   2. For each step: choose what comes next (a wrong choice gives a hint, never a restart),
      then do it in the scene: drag items onto glowing spots, tap, choose, or circle the aarti. */
function medal(k) { return (window.HFK && HFK.badgeImg && HFK.badgeImg(k)) || '🏅 '; }
(function () {
  var app = document.getElementById('pandit-app');
  if (!app) return;
  var DATA = JSON.parse(document.getElementById('game-data').textContent);
  var ICONS = DATA.icons, NAMES = DATA.names;
  var store = window.HFK || { get: function (k, d) { return d; }, set: function () {} };
  var S = {}, svg = null, drag = null, suppressClick = false;

  function $(id) { return document.getElementById(id); }
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function say(html) { $('pj-say').innerHTML = html; $('rt-say-m').innerHTML = html; }
  function ins(html) { $('rt-ins').innerHTML = html; }
  function show(name) { app.querySelectorAll('.screen').forEach(function (s) { s.hidden = s.dataset.screen !== name; }); app.classList.toggle('playing', name === 'play'); }
  function icon(id) { return '<svg class="ic" viewBox="0 0 60 60" aria-hidden="true">' + ICONS[id] + '</svg>'; }

  app.querySelectorAll('[data-ritual]').forEach(function (b) { b.addEventListener('click', function () { begin(b.dataset.ritual); }); });

  /* ------------------------------------------------------------ set-up */
  function begin(key) {
    var R = DATA.rituals[key];
    S = { key: key, R: R, flags: {}, phase: 'gather', step: 0, task: 0, count: 0, miss: 0, gathered: {}, sel: null, decoys: shuffle(R.decoys || []), fire: 0 };
    $('rt-scene').innerHTML = R.scene.replace(/\{root\}/g, DATA.root);
    svg = $('rt-scene').querySelector('svg');
    (R.start || []).forEach(function (f) { S.flags[f] = 1; });
    svg.querySelectorAll('.hit').forEach(function (h) {
      h.addEventListener('click', function () { tapTarget(h.dataset.drop); });
      h.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tapTarget(h.dataset.drop); } });
    });
    paint();
    $('rt-title').textContent = R.title + ' · ' + R.level;
    show('play');
    say(R.intro);
    var y = (window.innerWidth < 700 ? $('rt-title') : app).getBoundingClientRect().top + window.pageYOffset - 76;
    if (Math.abs(window.pageYOffset - y) > 40) window.scrollTo({ top: y, behavior: 'smooth' });
    startGather();
  }

  function paint() {
    svg.querySelectorAll('[data-on]').forEach(function (el) { el.classList.toggle('show', !!S.flags[el.getAttribute('data-on')]); });
    svg.querySelectorAll('[data-off]').forEach(function (el) { el.classList.toggle('hide', !!S.flags[el.getAttribute('data-off')]); });
    svg.setAttribute('data-fire', S.fire);
    var R = S.R, n = R.steps.length, done = (S.phase === 'gather' ? 0 : 1) + S.step;
    $('rt-progress').style.width = Math.min(100, done / (n + 1) * 100) + '%';
    $('rt-miss').textContent = 'Mistakes: ' + S.miss;
    var where = 'Step ' + Math.min(S.step + 1, n) + ' of ' + n;
    if (S.phase === 'gather') where = 'Getting ready';
    else if (S.phase === 'end') where = 'Complete!';
    else if (S.phase === 'between') where = 'Step ' + S.step + ' of ' + n + ' done';
    else if (S.phase === 'act' && R.steps[S.step]) where += ' · ' + R.steps[S.step].t;
    $('rt-where').textContent = where;
  }

  function live(ids) {
    svg.querySelectorAll('.hit').forEach(function (h) {
      var on = ids.indexOf(h.dataset.drop) >= 0;
      h.classList.toggle('live', on); h.classList.remove('over');
      if (on) { h.setAttribute('tabindex', '0'); h.setAttribute('role', 'button'); } else { h.removeAttribute('tabindex'); h.removeAttribute('role'); }
    });
  }

  function tray(ids) {
    var t = $('rt-tray'); t.innerHTML = ''; t.hidden = !ids.length;
    ids.forEach(function (id) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'tok'; b.dataset.id = id;
      b.innerHTML = icon(id) + '<span>' + esc(NAMES[id]) + '</span>';
      b.setAttribute('aria-label', NAMES[id] + '. Drag it, or tap it and then tap where it goes.');
      b.addEventListener('pointerdown', down);
      b.addEventListener('click', function () { if (suppressClick) { suppressClick = false; return; } select(id); });
      t.appendChild(b);
    });
    select(null);
  }
  function tokEl(id) { return $('rt-tray').querySelector('.tok[data-id="' + id + '"]'); }
  function select(id) {
    S.sel = (id && S.sel !== id) ? id : null;
    $('rt-tray').querySelectorAll('.tok').forEach(function (b) { b.classList.toggle('sel', b.dataset.id === S.sel); b.setAttribute('aria-pressed', b.dataset.id === S.sel); });
    if (S.sel) $('rt-hint').textContent = NAMES[S.sel] + ' picked up. Now tap where it goes.';
    else $('rt-hint').textContent = 'Drag an item onto a glowing spot. (Or tap the item, then tap the spot.)';
  }
  function tapTarget(target) {
    if (!S.sel) { $('rt-hint').textContent = 'First pick up an item from the tray below.'; return; }
    var id = S.sel; select(null);
    var t = curTask();
    if (t && t.t === 'circle' && id === t.token && target === t.target) { autoCircle(t); return; }
    drop(id, target);
  }

  /* ------------------------------------------------------------ gather */
  function startGather() {
    S.phase = 'gather'; paint();
    $('rt-choices').hidden = true; $('rt-act').hidden = true; $('rt-next').hidden = true;
    ins(S.R.gatherIns);
    live(['gather']);
    tray(shuffle(S.R.goods.concat(S.R.bads).map(function (x) { return x.id; })));
  }
  function gatherDrop(id, target) {
    if (target !== 'gather') { $('rt-hint').textContent = 'Put it on the ' + S.R.gatherName + '.'; return; }
    var g = find(S.R.goods, id), b = find(S.R.bads, id), el = tokEl(id);
    if (g) {
      S.gathered[id] = 1; S.flags['g_' + id] = 1; paint(); pop('gather', '✓');
      say('<b>' + esc(NAMES[id]) + ':</b> ' + esc(g.why));
      if (el) el.remove();
      if (S.R.goods.every(function (x) { return S.gathered[x.id]; })) gatherDone();
    } else if (b) {
      S.miss++; paint();
      say('<b>Oh no, not the ' + esc(NAMES[id].toLowerCase()) + '!</b> ' + esc(b.why));
      if (el) { el.classList.add('no'); el.disabled = true; setTimeout(function () { el.remove(); }, 1300); }
    }
  }
  function gatherDone() {
    live([]); tray([]);
    ins('<b>Everything is ready!</b> The bad things have been left out.');
    say(S.R.readySay);
    var nb = $('rt-next'); nb.textContent = S.R.beginLabel; nb.hidden = false; nb.focus();
    nb.onclick = function () { nb.hidden = true; S.phase = 'pick'; S.step = 0; pick(); };
  }
  function find(list, id) { for (var i = 0; i < list.length; i++) if (list[i].id === id) return list[i]; return null; }

  /* ------------------------------------------------------------ choose the next step */
  function pick() {
    S.phase = 'pick'; paint(); live([]); tray([]); $('rt-act').hidden = true;
    var R = S.R, cur = R.steps[S.step], others = [];
    for (var i = S.step + 1; i < R.steps.length; i++) others.push({ k: 's', i: i, t: R.steps[i].t, d: R.steps[i].d });
    others = shuffle(others);
    var n = R.options - 1, opts = [{ k: 's', i: S.step, t: cur.t, d: cur.d }];
    if (S.decoys.length && (Math.random() < 0.5 || others.length < n)) { var dc = S.decoys.shift(); opts.push({ k: 'd', t: dc.t, d: dc.d, why: dc.why }); n--; }
    opts = shuffle(opts.concat(others.slice(0, n)));
    ins(S.step === 0 ? '<b>What does the pandit do first?</b> Choose the first step.' : '<b>What comes next?</b> Choose step ' + (S.step + 1) + '.');
    var box = $('rt-choices'); box.innerHTML = ''; box.hidden = false;
    opts.forEach(function (o) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'stepcard';
      b.innerHTML = '<b>' + esc(o.t) + '</b><small>' + esc(o.d) + '</small>';
      b.addEventListener('click', function () {
        if (b.disabled) return;
        if (o.k === 's' && o.i === S.step) { box.hidden = true; startStep(); return; }
        S.miss++; paint(); b.disabled = true; b.classList.add('no');
        say((o.k === 'd' ? '<b>Never!</b> ' + esc(o.why) + ' ' : '<b>Not yet.</b> ') + '<i>Hint:</i> ' + esc(cur.hint));
      });
      box.appendChild(b);
    });
    box.querySelector('button').focus();
  }

  /* ------------------------------------------------------------ do the step */
  function startStep() {
    var st = S.R.steps[S.step];
    S.phase = 'act'; S.task = 0; paint();
    say('<b>' + esc(st.t) + '.</b> ' + esc(st.d));
    var ids = S.R.goods.map(function (g) { return g.id; }).filter(function (k) { return S.gathered[k]; }).concat(st.tokens || []);
    tray(ids);
    startTask();
  }
  function curTask() { return S.phase === 'act' ? S.R.steps[S.step].tasks[S.task] : null; }
  function startTask() {
    var t = curTask(); S.count = 0; S.circ = null;
    (t.pre || []).forEach(function (f) { S.flags[f] = 1; }); paint();
    ins(insFor(t));
    $('rt-act').hidden = true; $('rt-tray').hidden = false;
    if (t.t === 'drop' || t.t === 'circle') { live([t.target].concat(Object.keys(t.alts || {}))); }
    else { live([]); $('rt-tray').hidden = true; actButtons(t); }
    $('rt-tray').querySelectorAll('.tok').forEach(function (b) { b.classList.remove('nudge'); });
  }
  function insFor(t) { var s = Array.isArray(t.ins) ? t.ins[Math.min(S.count, t.ins.length - 1)] : t.ins; return s; }
  function actButtons(t) {
    var box = $('rt-act'); box.innerHTML = ''; box.hidden = false;
    var opts = t.t === 'tap' ? [t.label] : t.opts;
    opts.forEach(function (lab) {
      var b = document.createElement('button'); b.type = 'button'; b.className = t.t === 'tap' ? 'btn' : 'stepcard';
      b.innerHTML = t.t === 'tap' ? esc(lab) : '<b>' + esc(lab) + '</b>';
      b.addEventListener('click', function () {
        box.hidden = true;
        if (t.t === 'choose') say('<b>“' + esc(lab) + '.”</b> ' + (t.say || ''));
        finishTask(t, true);
      });
      box.appendChild(b);
    });
    box.querySelector('button').focus();
  }

  function drop(id, target) {
    if (S.phase === 'gather') return gatherDrop(id, target);
    var t = curTask(); if (!t) return;
    if (t.t === 'circle') {
      if (id !== t.token) wrongTool(t, id);
      else $('rt-hint').textContent = target === t.target ? 'Keep moving it round and round, without letting go!' : 'Move it in circles around the glowing spot, without letting go.';
      return;
    }
    if (t.t !== 'drop') return;
    if (id !== t.token) { wrongTool(t, id); return; }
    if (target !== t.target) {
      if (t.alts && t.alts[target]) { if (t.altMiss) { S.miss++; paint(); } say(t.alts[target]); }
      else $('rt-hint').textContent = 'Drop it on the glowing spot.';
      return;
    }
    S.count++;
    var n = t.n || 1;
    if (t.sets && t.sets[S.count - 1]) t.sets[S.count - 1].forEach(function (f) { S.flags[f] = 1; });
    var p = t.pops ? t.pops[S.count - 1] : (S.count === n ? t.pop : null);
    if (p) pop(target, p);
    if (t.flare) flare();
    paint();
    if (S.count < n) { ins(insFor(t)); if (t.says && t.says[S.count - 1]) say(t.says[S.count - 1]); return; }
    finishTask(t);
  }
  function wrongTool(t, id) {
    var want = NAMES[t.token];
    say('Not the ' + esc(NAMES[id].toLowerCase()) + ' just now. ' + (t.wrong || ('We need the <b>' + esc(want.toLowerCase()) + '</b>.')));
    if (S.R.helpful) { var el = tokEl(t.token); if (el) { el.classList.remove('nudge'); void el.offsetWidth; el.classList.add('nudge'); } }
  }

  function finishTask(t, silent) {
    (t.set || []).forEach(function (f) { S.flags[f] = 1; });
    (t.unset || []).forEach(function (f) { delete S.flags[f]; });
    if (t.fire != null) S.fire = Math.max(S.fire, t.fire);
    if (t.flare && t.t !== 'drop') flare();
    if (t.t !== 'drop' && t.pop) pop(t.target || 'kund', t.pop);
    paint();
    if (t.say && t.t !== 'choose') say(t.say);
    S.task++;
    var st = S.R.steps[S.step];
    if (S.task < st.tasks.length) { setTimeout(startTask, 450); return; }
    stepDone(st);
  }
  function stepDone(st) {
    live([]); tray([]);
    var last = S.step === S.R.steps.length - 1;
    ins('<b>✓ ' + esc(st.t) + '.</b> ' + esc(st.why));
    S.phase = 'between'; S.step++; paint();
    var nb = $('rt-next'); nb.textContent = last ? 'Finish' : 'Next step'; nb.hidden = false; nb.focus();
    nb.onclick = function () { nb.hidden = true; if (last) end(); else pick(); };
  }

  /* ------------------------------------------------------------ the scene: pops, flares, aarti circles */
  function hitBox(id) { return svg.querySelector('.hit[data-drop="' + id + '"]'); }
  function pop(target, text) {
    var h = hitBox(target); if (!h) return;
    var x = +h.getAttribute('x') + +h.getAttribute('width') / 2, y = +h.getAttribute('y') + 12;
    var g = svg.querySelector('#pops'), el = document.createElementNS('http://www.w3.org/2000/svg', 'text');
    el.setAttribute('x', x); el.setAttribute('y', Math.max(26, y)); el.setAttribute('class', 'pop'); el.setAttribute('text-anchor', 'middle');
    el.textContent = text; g.appendChild(el);
    setTimeout(function () { el.remove(); }, 1700);
  }
  function flare() { svg.classList.remove('flare'); void svg.getBoundingClientRect(); svg.classList.add('flare'); setTimeout(function () { svg.classList.remove('flare'); }, 900); }

  function ringAt(t, frac) {
    var h = hitBox(t.target), g = svg.querySelector('#pops'), r = svg.querySelector('#aring');
    var cx = +h.getAttribute('x') + +h.getAttribute('width') / 2, cy = +h.getAttribute('y') + +h.getAttribute('height') / 2, rad = Math.max(+h.getAttribute('width'), +h.getAttribute('height')) / 2 + 10;
    if (!r) {
      r = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); r.id = 'aring';
      r.setAttribute('fill', 'none'); r.setAttribute('stroke', '#ffd23f'); r.setAttribute('stroke-width', '6'); r.setAttribute('stroke-linecap', 'round');
      g.appendChild(r);
    }
    r.setAttribute('cx', cx); r.setAttribute('cy', cy); r.setAttribute('r', rad);
    var c = 2 * Math.PI * rad; r.setAttribute('stroke-dasharray', (c * Math.min(1, frac)) + ' ' + c);
    r.setAttribute('transform', 'rotate(-90 ' + cx + ' ' + cy + ')');
  }
  function clearRing() { var r = svg && svg.querySelector('#aring'); if (r) r.remove(); }
  function circleMove(t, x, y) {
    var h = hitBox(t.target).getBoundingClientRect(), cx = h.left + h.width / 2, cy = h.top + h.height / 2;
    var dx = x - cx, dy = y - cy, rr = Math.sqrt(dx * dx + dy * dy);
    if (rr < 18) return;
    var a = Math.atan2(dy, dx), c = S.circ || (S.circ = { prev: null, acc: 0, warned: false });
    if (c.prev != null) {
      var d = a - c.prev; if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI;
      c.acc += d;
      if (c.acc < -Math.PI && !c.warned) { c.warned = true; say('Aarti goes <b>clockwise</b>, the same way as the hands of a clock. Try going the other way round!'); c.acc = 0; }
    }
    c.prev = a;
    var frac = Math.max(0, c.acc) / (2 * Math.PI * (t.turns || 3));
    ringAt(t, frac);
    $('rt-hint').textContent = 'Circles: ' + Math.min(t.turns || 3, Math.floor(Math.max(0, c.acc) / (2 * Math.PI))) + ' of ' + (t.turns || 3);
    if (frac >= 1) { endDrag(); circleDone(t); }
  }
  function circleDone(t) {
    clearRing(); S.circ = null;
    pop(t.target, t.pop || '✓'); flare();
    finishTask({ set: t.set, say: t.say, fire: t.fire, t: 'drop' });
  }
  function autoCircle(t) {
    var k = 0, steps = 36 * (t.turns || 3);
    var timer = setInterval(function () { k++; ringAt(t, k / steps); if (k >= steps) { clearInterval(timer); circleDone(t); } }, 16);
  }

  /* ------------------------------------------------------------ dragging */
  function down(e) {
    if (e.button && e.button !== 0) return;
    e.preventDefault();
    var b = e.currentTarget, id = b.dataset.id;
    drag = { id: id, el: b, x0: e.clientX, y0: e.clientY, moved: false, ghost: null, over: null, pid: e.pointerId };
    try { b.setPointerCapture(e.pointerId); } catch (er) {}
    b.addEventListener('pointermove', move); b.addEventListener('pointerup', up); b.addEventListener('pointercancel', cancel);
  }
  function move(e) {
    if (!drag) return;
    var dx = e.clientX - drag.x0, dy = e.clientY - drag.y0;
    if (!drag.moved && dx * dx + dy * dy < 49) return;
    if (!drag.moved) {
      drag.moved = true; select(null);
      var g = document.createElement('div'); g.className = 'ghost'; g.innerHTML = icon(drag.id); document.body.appendChild(g); drag.ghost = g;
      drag.el.classList.add('dragging');
    }
    e.preventDefault();
    drag.ghost.style.transform = 'translate(' + (e.clientX - 32) + 'px,' + (e.clientY - 32) + 'px)';
    var tg = targetAt(e.clientX, e.clientY);
    if (drag.over !== tg) { svg.querySelectorAll('.hit.over').forEach(function (h) { h.classList.remove('over'); }); if (tg) hitBox(tg).classList.add('over'); drag.over = tg; }
    var t = curTask();
    if (t && t.t === 'circle' && drag.id === t.token) circleMove(t, e.clientX, e.clientY);
  }
  function up(e) {
    if (!drag) return;
    var d = drag;
    if (d.moved) { suppressClick = true; setTimeout(function () { suppressClick = false; }, 50); }
    endDrag();
    if (d.moved) { var tg = targetAt(e.clientX, e.clientY); if (tg) drop(d.id, tg); else if (S.circ) { $('rt-hint').textContent = 'Keep going round without letting go!'; } }
  }
  function cancel() { endDrag(); }
  function endDrag() {
    if (!drag) return;
    var b = drag.el;
    b.removeEventListener('pointermove', move); b.removeEventListener('pointerup', up); b.removeEventListener('pointercancel', cancel);
    if (drag.ghost) drag.ghost.remove();
    b.classList.remove('dragging');
    if (svg) svg.querySelectorAll('.hit.over').forEach(function (h) { h.classList.remove('over'); });
    var t = curTask(); if (t && t.t === 'circle' && S.circ) { S.circ.prev = null; }
    drag = null;
  }
  function targetAt(x, y) {
    var best = null, area = 1e12;
    svg.querySelectorAll('.hit.live').forEach(function (h) {
      var r = h.getBoundingClientRect(), p = 14;
      if (x >= r.left - p && x <= r.right + p && y >= r.top - p && y <= r.bottom + p) {
        var a = r.width * r.height; if (a < area) { area = a; best = h.dataset.drop; }
      }
    });
    return best;
  }

  /* ------------------------------------------------------------ the end */
  function end() {
    S.phase = 'end'; paint();
    var R = S.R, m = S.miss, stars = m <= 1 ? 3 : m <= 4 ? 2 : 1;
    store.set('badge:' + R.badge, true);
    $('pj-stars').textContent = '★'.repeat(stars) + '☆'.repeat(3 - stars);
    $('pj-end-title').textContent = R.doneTitle;
    $('pj-end-text').innerHTML = (m === 0 ? 'Not a single mistake!' : 'You made ' + m + ' mistake' + (m > 1 ? 's' : '') + ' along the way.') +
      medal(R.badge) + '<b>Junior Pandit badge won</b> for the ' + esc(R.title) + '. It is now on the home page.';
    $('pj-why').innerHTML = '<h3>The steps, and why we do them</h3><ul class="why-list">' + R.steps.map(function (s, n) { return '<li><b>' + (n + 1) + '. ' + esc(s.t) + ':</b> ' + esc(s.why) + '</li>'; }).join('') + '</ul>';
    say(R.endSay);
    show('end');
  }
  $('pj-again').addEventListener('click', function () { begin(S.key); });
  $('pj-other').addEventListener('click', function () { begin(S.key === 'puja' ? 'havan' : 'puja'); });
  $('rt-quit').addEventListener('click', function () { endDrag(); show('start'); say('Namaste! I’m Pandit-ji. Which one shall we lead together?'); });
})();
