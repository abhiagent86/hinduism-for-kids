/* Who Am I? Guess the god or goddess from story, symbol and festival clues. */
function medal(k) { return (window.HFK && HFK.badgeImg && HFK.badgeImg(k)) || '🏅 '; }
(function () {
  var app = document.getElementById('who-app');
  if (!app) return;
  var D = JSON.parse(document.getElementById('game-data').textContent);
  var store = window.HFK || { get: function (k, d) { return d; }, set: function () {}, best: function () { return false; }, shuffle: function (a) { return a; } };
  var level = 'easy', rounds = [], r = 0, score = 0, shown = 1, cur = null;
  var byId = {}; D.forEach(function (d) { byId[d.id] = d; });

  function $(id) { return document.getElementById(id); }
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  function show(name) { app.querySelectorAll('.screen').forEach(function (s) { s.hidden = s.dataset.screen !== name; }); }

  app.querySelectorAll('.level').forEach(function (b) {
    b.addEventListener('click', function () {
      level = b.dataset.level;
      app.querySelectorAll('.level').forEach(function (o) { var on = o === b; o.classList.toggle('on', on); o.setAttribute('aria-pressed', on); });
    });
  });

  function begin() {
    rounds = store.shuffle(D).slice(0, 10).map(function (d) {
      return { d: d, story: d.story[Math.floor(Math.random() * d.story.length)] };
    });
    r = 0; score = 0; show('play'); next();
  }
  $('w-start').addEventListener('click', begin);
  $('w-again').addEventListener('click', begin);

  function options(d) {
    var n = level === 'easy' ? 4 : 6, pick = [d];
    if (level === 'challenge') d.confuse.forEach(function (id) { if (pick.length < n && byId[id]) pick.push(byId[id]); });
    store.shuffle(D).forEach(function (o) { if (pick.length < n && pick.indexOf(o) < 0) pick.push(o); });
    return store.shuffle(pick);
  }

  function next() {
    cur = rounds[r]; shown = 1;
    $('w-count').textContent = 'Round ' + (r + 1) + ' of ' + rounds.length;
    $('w-score').textContent = 'Points: ' + score;
    $('w-progress').style.width = (r / rounds.length * 100) + '%';
    $('w-feedback').hidden = true; $('w-next').hidden = true;
    $('w-more').hidden = false; $('w-more').disabled = false;
    drawClues();
    var box = $('w-options'); box.innerHTML = '';
    options(cur.d).forEach(function (o) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'who';
      b.innerHTML = '<img src="' + o.img + '" alt="" loading="lazy" onerror="this.style.visibility=\'hidden\'">' + esc(o.name) + ' <span class="dev">' + esc(o.dev) + '</span>';
      b.addEventListener('click', function () { guess(b, o); });
      box.appendChild(b);
    });
  }

  function drawClues() {
    var c = [['story', 'Story clue', cur.story], ['symbol', 'Look for…', cur.d.symbol], ['festival', 'Festival clue', cur.d.festival]];
    $('w-clues').innerHTML = c.slice(0, shown).map(function (x) { return '<li class="k-' + x[0] + '"><small>' + x[1] + '</small>' + esc(x[2]) + '</li>'; }).join('');
    $('w-more').textContent = shown < 3 ? 'Need another clue? (then worth ' + (3 - shown) + ' point' + (shown === 2 ? '' : 's') + ')' : 'No more clues';
    if (shown >= 3) $('w-more').disabled = true;
  }
  $('w-more').addEventListener('click', function () { if (shown < 3) { shown++; drawClues(); } });

  function guess(btn, o) {
    var all = $('w-options').querySelectorAll('.who');
    var fb = $('w-feedback'), d = cur.d;
    var read = d.read.length ? ' Read: ' + d.read.map(function (x) { return '<a href="' + x[1] + '">' + esc(x[0]) + '</a>'; }).join(' · ') + '.' : '';
    if (o.id === d.id) {
      var pts = 4 - shown; score += pts;
      all.forEach(function (b) { b.disabled = true; });
      btn.classList.add('right');
      fb.className = 'feedback good';
      fb.innerHTML = '<b>Yes! It’s ' + esc(d.name) + '.</b> +' + pts + ' point' + (pts > 1 ? 's' : '') + '. <a href="' + d.card + '">Meet ' + esc(d.name) + '</a>.' + read;
      endRound();
    } else {
      btn.classList.add('wrong'); btn.disabled = true;
      if (shown < 3) { shown++; drawClues(); fb.className = 'feedback bad'; fb.innerHTML = '<b>Not ' + esc(o.name) + '.</b> Here’s another clue. Try again!'; }
      else {
        all.forEach(function (b) { b.disabled = true; if (b.textContent.indexOf(d.name) === 0) b.classList.add('right'); });
        fb.className = 'feedback bad';
        fb.innerHTML = '<b>It was ' + esc(d.name) + '.</b> No points this time. <a href="' + d.card + '">Meet ' + esc(d.name) + '</a>.' + read;
        endRound();
      }
    }
    fb.hidden = false;
    $('w-score').textContent = 'Points: ' + score;
  }

  function endRound() {
    shown = 3; drawClues(); $('w-more').hidden = true;
    var nb = $('w-next'); nb.hidden = false; nb.textContent = r + 1 < rounds.length ? 'Next round' : 'See my score'; nb.focus();
  }
  $('w-next').addEventListener('click', function () { r++; if (r < rounds.length) next(); else end(); });

  function end() {
    $('w-progress').style.width = '100%';
    var max = rounds.length * 3, stars = score >= 26 ? 3 : score >= 20 ? 2 : score >= 12 ? 1 : 0;
    $('w-stars').textContent = '★'.repeat(stars) + '☆'.repeat(3 - stars);
    $('w-end-title').textContent = 'You scored ' + score + ' out of ' + max + '!';
    var newBest = store.best('whoami:' + level, score);
    var won = score >= 20;
    if (won) store.set('badge:whoami', true);
    $('w-end-text').innerHTML = (won ? medal('whoami') + '<b>Story Detective badge won!</b> It is now on the home page. ' : 'Score 20 or more to win the Story Detective badge. ') + (newBest ? 'That is your best score so far.' : '');
    show('end');
  }
})();
