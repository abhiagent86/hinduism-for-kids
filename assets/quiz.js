/* Quizzes: five topics plus a Grand Quiz, at two levels. */
function medal(k) { return (window.HFK && HFK.badgeImg && HFK.badgeImg(k)) || '🏅 '; }
(function () {
  var app = document.getElementById('quiz-app');
  if (!app) return;
  var DATA = JSON.parse(document.getElementById('game-data').textContent);
  var store = window.HFK || { get: function (k, d) { return d; }, set: function () {}, best: function () { return false; }, shuffle: function (a) { return a; } };
  var level = 'easy', topic = null, qs = [], i = 0, score = 0, missed = [];
  var ROOT = (document.querySelector('link[rel=stylesheet][href*="assets/style.css"]').getAttribute('href') || '').replace(/assets\/style\.css.*$/, '');

  function $(id) { return document.getElementById(id); }
  function show(name) { app.querySelectorAll('.screen').forEach(function (s) { s.hidden = s.dataset.screen !== name; }); }
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }

  var topics = Object.keys(DATA).map(function (k) { return { key: k, title: DATA[k].title, icon: { beliefs: 'ॐ', gods: '🪷', stories: '📜', life: '🪔', sites: '🛕' }[k] }; });
  topics.push({ key: 'grand', title: 'Grand Quiz', icon: '🏆' });

  function paintTopics() {
    var box = $('quiz-topics'); box.innerHTML = '';
    topics.forEach(function (t) {
      var n = t.key === 'grand' ? 15 : 10;
      var best = store.get('quiz:' + t.key + ':' + level, null);
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'choice';
      b.innerHTML = '<span class="ci">' + t.icon + '</span><b>' + esc(t.title) + '</b><small>' + n + ' questions</small>' + (best !== null ? '<span class="best">Your best: ' + (Number(best) || 0) + ' / ' + n + '</span>' : '');
      b.addEventListener('click', function () { start(t.key); });
      box.appendChild(b);
    });
  }

  app.querySelectorAll('.level').forEach(function (b) {
    b.addEventListener('click', function () {
      level = b.dataset.level;
      app.querySelectorAll('.level').forEach(function (o) { var on = o === b; o.classList.toggle('on', on); o.setAttribute('aria-pressed', on); });
      paintTopics();
    });
  });

  function start(key) {
    topic = key; i = 0; score = 0; missed = [];
    var pool = [];
    if (key === 'grand') {
      Object.keys(DATA).forEach(function (k) { DATA[k][level].forEach(function (q) { pool.push([q, k]); }); });
      qs = store.shuffle(pool).slice(0, 15);
    } else {
      qs = store.shuffle(DATA[key][level].map(function (q) { return [q, key]; })).slice(0, 10);
    }
    $('q-topic').textContent = (key === 'grand' ? 'Grand Quiz' : DATA[key].title) + ' · ' + (level === 'easy' ? 'Easy' : 'Challenge');
    show('play'); ask();
  }

  function ask() {
    var item = qs[i], q = item[0];
    $('q-count').textContent = 'Question ' + (i + 1) + ' of ' + qs.length;
    $('q-score').textContent = 'Score: ' + score;
    $('q-progress').style.width = (i / qs.length * 100) + '%';
    $('q-text').textContent = q[0];
    $('q-feedback').hidden = true; $('q-next').hidden = true;
    var box = $('q-answers'); box.innerHTML = '';
    var opts = store.shuffle(q[1].map(function (t, n) { return { t: t, ok: n === 0 }; }));
    opts.forEach(function (o) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'answer'; b.textContent = o.t;
      b.addEventListener('click', function () { answer(b, o, q, item[1]); });
      box.appendChild(b);
    });
    $('q-text').focus && $('q-text').setAttribute('tabindex', '-1');
  }

  function answer(btn, o, q, k) {
    var all = $('q-answers').querySelectorAll('.answer');
    all.forEach(function (b) { b.disabled = true; if (b.textContent === q[1][0]) b.classList.add('right'); });
    var fb = $('q-feedback');
    if (o.ok) {
      score++; fb.className = 'feedback good';
      fb.innerHTML = '<b>' + ['Well done!', 'Correct!', 'Shabash!', 'Brilliant!', 'Spot on!'][Math.floor(Math.random() * 5)] + '</b> ' + esc(q[2]);
    } else {
      btn.classList.add('wrong'); fb.className = 'feedback bad';
      fb.innerHTML = '<b>Not quite.</b> The answer is <b>' + esc(q[1][0]) + '</b>. ' + esc(q[2]);
      missed.push([q, k]);
    }
    fb.hidden = false;
    $('q-score').textContent = 'Score: ' + score;
    var nb = $('q-next'); nb.hidden = false; nb.textContent = i + 1 < qs.length ? 'Next question' : 'See my score'; nb.focus();
  }

  $('q-next').addEventListener('click', function () { i++; if (i < qs.length) ask(); else end(); });

  function end() {
    $('q-progress').style.width = '100%';
    var n = qs.length, pct = score / n;
    var stars = pct >= 0.9 ? 3 : pct >= 0.7 ? 2 : pct >= 0.4 ? 1 : 0;
    $('end-stars').textContent = '★'.repeat(stars) + '☆'.repeat(3 - stars);
    var newBest = store.best('quiz:' + topic + ':' + level, score);
    var badge = pct >= 0.8;
    if (badge) store.set('badge:quiz:' + topic, true);
    $('end-title').textContent = 'You scored ' + score + ' out of ' + n + '!';
    $('end-text').innerHTML = (badge ? medal('quiz:' + topic) + '<b>Badge won!</b> It is now on the home page. ' : 'Score ' + Math.ceil(n * 0.8) + ' or more to win this badge. ') + (newBest ? 'That is your best score so far.' : '');
    var rev = $('end-review');
    if (missed.length) {
      rev.innerHTML = '<h3>Questions to look at again</h3><ul class="review">' + missed.map(function (m) {
        var page = DATA[m[1]].page;
        return '<li><b>' + esc(m[0][0]) + '</b><br>Answer: ' + esc(m[0][1][0]) + ' · <a href="' + ROOT + page + '">Read more</a></li>';
      }).join('') + '</ul>';
    } else rev.innerHTML = '<p>Perfect! You got every question right.</p>';
    show('end');
  }

  $('again').addEventListener('click', function () { start(topic); });
  $('other').addEventListener('click', function () { paintTopics(); show('start'); });
  paintTopics();
})();
