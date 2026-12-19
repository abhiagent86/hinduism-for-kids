/* Photos: if one fails to load, try it once more after a short pause, then hide it. */
(function () {
  document.addEventListener('error', function (e) {
    var i = e.target;
    if (!i || i.tagName !== 'IMG' || !i.hasAttribute('data-retry')) return;
    if (!i.dataset.r) {
      i.dataset.r = '1';
      setTimeout(function () {
        var s = i.getAttribute('src');
        i.src = s + (s.indexOf('?') > -1 ? '&' : '?') + 'r=1';
      }, 1200 + Math.random() * 1800);
    } else {
      var f = i.closest('figure');
      if (f) f.hidden = true; else i.remove();
    }
  }, true);
})();
