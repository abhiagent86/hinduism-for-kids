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
