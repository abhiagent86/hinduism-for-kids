/* Be the Pandit-ji: prepare the thali, order the steps, match the words. */
(function () {
  var app = document.getElementById('pandit-app');
  if (!app) return;
  var DATA = JSON.parse(document.getElementById('game-data').textContent);
  var store = window.HFK || { get: function (k, d) { return d; }, set: function () {}, shuffle: function (a) { return a; } };
  var R, key, round = 0, total = 0, roundPts = 10, tries = 0, state = {};

  function $(id) { return document.getElementById(id); }
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  function say(t) { $('pj-say').innerHTML = t; }
  function show(name) { app.querySelectorAll('.screen').forEach(function (s) { s.hidden = s.dataset.screen !== name; }); }
  function fb(kind, html) { var f = $('pj-feedback'); f.className = 'feedback ' + kind; f.innerHTML = html; f.hidden = false; }

  app.querySelectorAll('[data-ritual]').forEach(function (b) { b.addEventListener('click', function () { begin(b.dataset.ritual); }); });

  function begin(k) {
    key = k; R = DATA[k]; round = 0; total = 0;
    $('pj-title').textContent = R.title + ' · ' + R.level;
    say(esc(R.intro));
    show('round'); startRound();
  }

  function header() {
    $('pj-round').textContent = 'Round ' + (round + 1) + ' of 3';
    $('pj-score').textContent = 'Points: ' + total;
    $('pj-progress').style.width = (round / 3 * 100) + '%';
    $('pj-feedback').hidden = true;
    $('pj-next').hidden = true;
    $('pj-check').hidden = false;
    tries = 0; roundPts = 10;
  }

  function startRound() { header(); [thali, steps, match][round](); }

  /* ---------- Round 1: thali ---------- */
  function thali() {
    $('pj-heading').textContent = 'Prepare the puja thali';
    $('pj-instr').textContent = 'Tap everything you need for the ' + R.title + '. Leave out anything that doesn’t belong, then press Check.';
    say('First, let’s get everything ready. Choose carefully: some things don’t belong near a ' + (key === 'havan' ? 'havan' : 'puja') + '!');
    var items = R.thali.good.map(function (x) { return { ic: x[0], name: x[1], why: x[2], good: true }; })
      .concat(R.thali.bad.map(function (x) { return { ic: x[0], name: x[1], why: x[2], good: false }; }));
    state.items = store.shuffle(items);
    var box = document.createElement('div'); box.className = 'thali';
    state.items.forEach(function (it, n) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'item'; b.setAttribute('aria-pressed', 'false');
      b.innerHTML = '<span class="ic">' + it.ic + '</span><span>' + esc(it.name) + '</span><span class="why" hidden></span>';
      b.addEventListener('click', function () {
        if (b.classList.contains('ok')) return;
        var on = b.classList.toggle('sel'); b.setAttribute('aria-pressed', on);
        if (on) b.classList.remove('missed');
        else { b.classList.remove('no'); b.querySelector('.why').hidden = true; }
      });
      it.el = b; box.appendChild(b);
    });
    var st = $('pj-stage'); st.innerHTML = ''; st.appendChild(box);
    $('pj-check').textContent = 'Check my thali';
    $('pj-check').onclick = checkThali;
  }
  function checkThali() {
    var wrong = 0, missed = 0;
    state.items.forEach(function (it) {
      var el = it.el, sel = el.classList.contains('sel') || el.classList.contains('ok'), w = el.querySelector('.why');
      if (it.good && sel) { el.classList.remove('sel', 'missed'); el.classList.add('ok'); w.textContent = it.why; w.hidden = false; el.setAttribute('aria-pressed', 'true'); }
      else if (!it.good && sel) { el.classList.add('no'); w.textContent = it.why; w.hidden = false; wrong++; }
      else if (it.good && !sel) { el.classList.add('missed'); missed++; }
    });
    tries++;
    if (!wrong && !missed) { roundDone('Your thali is perfect! Everything we need, and nothing we don\u2019t.'); return; }
    roundPts = Math.max(4, roundPts - 2);
    var bits = [];
    if (wrong) bits.push(wrong + ' thing' + (wrong > 1 ? 's that don\u2019t' : ' that doesn\u2019t') + ' belong (in red: tap to take ' + (wrong > 1 ? 'them' : 'it') + ' out)');
    if (missed) bits.push(missed + ' thing' + (missed > 1 ? 's' : '') + ' still missing (dashed outline)');
    fb('bad', '<b>Almost!</b> You have ' + bits.join(', and ') + '. Fix them, then check again.');
    say('Read why the red ones don\u2019t belong, and look again for what\u2019s missing.');
  }

  /* ---------- Round 2: order the steps ---------- */
  function steps() {
    $('pj-heading').textContent = 'Put the steps in order';
    $('pj-instr').textContent = 'Tap the steps in the order you would do them. Tap a placed step to send it back. Then press Check.';
    say('Now, what comes first? Think about getting ready, then Ganesha, then the offerings, then the ending.');
    state.order = R.steps.map(function (s, n) { return { n: n, t: s[0], d: s[1], why: s[2] }; });
    state.placed = new Array(state.order.length).fill(null);
    state.locked = new Array(state.order.length).fill(false);
    state.pool = store.shuffle(state.order.slice());
    $('pj-check').textContent = 'Check the order';
    $('pj-check').onclick = checkOrder;
    drawOrder();
  }
  function drawOrder() {
    var st = $('pj-stage'); st.innerHTML = '';
    var ol = document.createElement('ol'); ol.className = 'slots';
    state.placed.forEach(function (s, idx) {
      var li = document.createElement('li'); li.className = 'slot' + (s ? ' filled' : '') + (state.locked[idx] ? ' ok' : '');
      li.innerHTML = '<span class="n">' + (idx + 1) + '</span>';
      if (s) {
        var b = document.createElement('button'); b.type = 'button';
        b.innerHTML = esc(s.t) + '<small>' + esc(s.d) + '</small>';
        if (!state.locked[idx]) b.addEventListener('click', function () { state.placed[idx] = null; state.pool.push(s); drawOrder(); });
        else b.disabled = true;
        li.appendChild(b);
      } else { var sp = document.createElement('span'); sp.className = 'muted small'; sp.textContent = 'Step ' + (idx + 1); li.appendChild(sp); }
      ol.appendChild(li);
    });
    st.appendChild(ol);
    if (state.pool.length) {
      var lab = document.createElement('p'); lab.className = 'pool-label'; lab.textContent = 'Steps to place'; st.appendChild(lab);
      var pool = document.createElement('div'); pool.className = 'pool';
      state.pool.forEach(function (s) {
        var b = document.createElement('button'); b.type = 'button';
        b.innerHTML = esc(s.t) + '<small>' + esc(s.d) + '</small>';
        b.addEventListener('click', function () {
          var slot = state.placed.indexOf(null); if (slot < 0) return;
          state.placed[slot] = s; state.pool.splice(state.pool.indexOf(s), 1); drawOrder();
        });
        pool.appendChild(b);
      });
      st.appendChild(pool);
    }
  }
  function checkOrder() {
    if (state.placed.indexOf(null) >= 0) { fb('bad', '<b>Not yet!</b> Place every step first.'); return; }
    var wrong = 0, firstWrong = -1;
    state.placed.forEach(function (s, idx) {
      if (s.n === idx) state.locked[idx] = true;
      else { wrong++; if (firstWrong < 0) firstWrong = idx; }
    });
    tries++;
    if (!wrong) { drawOrder(); roundDone('Perfect order! You know your puja steps.', true); return; }
    roundPts = Math.max(4, roundPts - 2);
    state.placed.forEach(function (s, idx) { if (!state.locked[idx]) { state.pool.push(s); state.placed[idx] = null; } });
    drawOrder();
    var hint = R.steps[firstWrong];
    fb('bad', '<b>' + (state.order.length - wrong) + ' of ' + state.order.length + ' are in the right place</b> (they’re locked in green). The others are back in the pile.');
    say('Here’s a hint for step ' + (firstWrong + 1) + ': it’s about “' + esc(hint[0].toLowerCase()) + '”.');
  }

  /* ---------- Round 3: match ---------- */
  function match() {
    $('pj-heading').textContent = 'Match the words';
    $('pj-instr').textContent = 'Tap a word, then tap what it means.';
    say('Last round! A good pandit knows what every word means.');
    state.pairs = R.match.map(function (p, n) { return { n: n, w: p[0], m: p[1] }; });
    state.pick = null; state.done = 0; state.miss = 0;
    var st = $('pj-stage'); st.innerHTML = '';
    var wrap = document.createElement('div'); wrap.className = 'match';
    var c1 = document.createElement('div'); c1.className = 'col';
    var c2 = document.createElement('div'); c2.className = 'col';
    store.shuffle(state.pairs).forEach(function (p) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'word'; b.textContent = p.w;
      b.addEventListener('click', function () { if (b.classList.contains('done')) return; c1.querySelectorAll('button').forEach(function (o) { o.classList.remove('picked'); }); b.classList.add('picked'); state.pick = { p: p, el: b }; });
      c1.appendChild(b);
    });
    store.shuffle(state.pairs).forEach(function (p) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = p.m;
      b.addEventListener('click', function () {
        if (b.classList.contains('done')) return;
        if (!state.pick) { say('First tap a word on the left!'); return; }
        if (state.pick.p.n === p.n) {
          b.classList.add('done'); state.pick.el.classList.add('done'); state.pick.el.classList.remove('picked'); state.pick = null; state.done++;
          if (state.done === state.pairs.length) { roundPts = Math.max(4, 10 - state.miss * 2); roundDone('Every word matched. Shabash!'); }
        } else {
          state.miss++; b.classList.remove('shake'); void b.offsetWidth; b.classList.add('shake');
          say('Not that one. Try another meaning for “' + esc(state.pick.p.w) + '”.');
        }
      });
      c2.appendChild(b);
    });
    wrap.appendChild(c1); wrap.appendChild(c2); st.appendChild(wrap);
    $('pj-check').hidden = true;
  }

  function roundDone(msg, showWhy) {
    total += roundPts;
    $('pj-score').textContent = 'Points: ' + total;
    var extra = '';
    if (showWhy) extra = '<ul class="why-list">' + R.steps.map(function (s, n) { return '<li><b>' + (n + 1) + '. ' + esc(s[0]) + ':</b> ' + esc(s[2]) + '</li>'; }).join('') + '</ul>';
    fb('good', '<b>' + esc(msg) + '</b> +' + roundPts + ' points.' + extra);
    say(['Wonderful!', 'Excellent work!', 'Very good, beta!'][round] + ' ' + (round < 2 ? 'Ready for the next round?' : 'Let’s see your score.'));
    $('pj-check').hidden = true;
    var nb = $('pj-next'); nb.hidden = false; nb.textContent = round < 2 ? 'Next round' : 'Finish'; nb.focus();
  }
  $('pj-next').addEventListener('click', function () { round++; if (round < 3) startRound(); else end(); });

  function end() {
    var stars = total >= 27 ? 3 : total >= 20 ? 2 : 1;
    $('pj-stars').textContent = '★'.repeat(stars) + '☆'.repeat(3 - stars);
    $('pj-end-title').textContent = 'You scored ' + total + ' out of 30!';
    store.set('badge:' + R.badge, true);
    $('pj-end-text').innerHTML = '🏅 <b>Junior Pandit badge won</b> for the ' + esc(R.title) + '. It is now on the home page.';
    $('pj-why').innerHTML = '<h3>The steps, and why we do them</h3><ul class="why-list">' + R.steps.map(function (s, n) { return '<li><b>' + (n + 1) + '. ' + esc(s[0]) + ':</b> ' + esc(s[2]) + '</li>'; }).join('') + '</ul>';
    say('You make a fine Pandit-ji! Remember: in real life, only grown-ups handle the fire.');
    show('end');
  }
  $('pj-again').addEventListener('click', function () { begin(key); });
  $('pj-other').addEventListener('click', function () { begin(key === 'puja' ? 'havan' : 'puja'); });
})();
