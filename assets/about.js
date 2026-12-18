/* About and Privacy pages: the feedback email and the "delete my data" buttons. */
(function () {
  var to = ['abhiagent86', 'gmail.com'].join('@');

  /* Feedback: build an email in the visitor's own mail app. Nothing is sent from this page. */
  var form = document.getElementById('fb-form');
  if (form) {
    var link = document.getElementById('fb-mail');
    if (link) { link.textContent = to; link.href = 'mailto:' + to + '?subject=' + encodeURIComponent('Hinduism for Kids: feedback'); }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var star = form.querySelector('input[name="fb-stars"]:checked');
      var n = star ? +star.value : 0;
      var who = document.getElementById('fb-who').value;
      var pg = document.getElementById('fb-page').value.trim();
      var msg = document.getElementById('fb-text').value.trim();
      var subject = 'Hinduism for Kids: feedback' + (n ? ' (' + n + ' of 5 stars)' : '');
      var lines = [];
      if (n) lines.push('Rating: ' + '★★★★★'.slice(0, n) + '☆☆☆☆☆'.slice(0, 5 - n) + ' (' + n + ' of 5)');
      if (who) lines.push('I am a: ' + who);
      if (pg) lines.push('Page: ' + pg);
      lines.push('', msg || '(Write your message here.)');
      var url = 'mailto:' + to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
      form.setAttribute('data-mailto', url);
      window.location.href = url;
    });
  }

  /* Privacy: delete what the site has saved in this browser. */
  var st = document.getElementById('pv-status');
  function say(t) { if (st) st.textContent = t; }
  var bn = document.getElementById('pv-name');
  if (bn) bn.addEventListener('click', function () {
    if (window.HFK) { HFK.set('name', ''); say('Done. Your certificate name has been deleted from this device.'); }
  });
  var ba = document.getElementById('pv-all');
  if (ba) ba.addEventListener('click', function () {
    if (!window.confirm('Delete all your quest progress, quiz scores and your certificate name from this device? This cannot be undone.')) return;
    if (window.HFK) { HFK.clear(); say('Done. Everything this site saved on this device has been deleted.'); }
  });
})();
