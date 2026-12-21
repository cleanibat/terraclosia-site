/* Terraclosia : menu, choix de clôture, formulaire. Le suivi passe par GTM. */
(function () {
  var d = document;
  var b = d.querySelector('.burger'), menu = d.getElementById('mnav');
  function close(focus) { if (!d.body.classList.contains('open')) return; d.body.classList.remove('open'); menu.hidden = true; b.setAttribute('aria-expanded', 'false'); if (focus) b.focus(); }
  if (b) {
    b.addEventListener('click', function () { if (d.body.classList.contains('open')) return close(); d.body.classList.add('open'); menu.hidden = false; b.setAttribute('aria-expanded', 'true'); });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) close(); });
    window.matchMedia('(min-width:1080px)').addEventListener('change', function () { close(); });
  }
  var dd = d.querySelector('.dd'), db = dd && dd.querySelector('button');
  function ddSet(o) { dd.classList.toggle('on', o); db.setAttribute('aria-expanded', o ? 'true' : 'false'); }
  if (dd) {
    db.addEventListener('click', function () { ddSet(!dd.classList.contains('on')); });
    d.addEventListener('click', function (e) { if (!dd.contains(e.target)) ddSet(false); });
    dd.addEventListener('focusout', function (e) { if (e.relatedTarget && !dd.contains(e.relatedTarget)) ddSet(false); });
  }
  d.addEventListener('keydown', function (e) { if (e.key !== 'Escape') return; close(true); if (dd && dd.classList.contains('on')) { ddSet(false); db.focus(); } });

  // Quelle clôture : onglets (sans JS, tout reste affiché)
  d.querySelectorAll('.choix').forEach(function (c) {
    var tabs = [].slice.call(c.querySelectorAll('[role=tab]')), pans = tabs.map(function (t) { return d.getElementById(t.getAttribute('aria-controls')); });
    function sel(i, f) { tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === i); t.tabIndex = k === i ? 0 : -1; pans[k].classList.toggle('on', k === i); }); if (f) tabs[i].focus(); }
    c.classList.add('js'); sel(0);
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { sel(i); });
      t.addEventListener('keydown', function (e) {
        var n = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (n) { e.preventDefault(); sel((i + n + tabs.length) % tabs.length, true); }
        else if (e.key === 'Home' || e.key === 'End') { e.preventDefault(); sel(e.key === 'Home' ? 0 : tabs.length - 1, true); }
      });
    });
  });

  // Formulaire : HTML classique envoyé à contact.php
  var f = d.getElementById('devisForm');
  if (f) {
    var al = f.querySelector('.f-alert'), btn = f.querySelector('[type=submit]'), lbl = btn.textContent, q = new URLSearchParams(location.search);
    var MSG = { champs: 'Il manque votre nom, votre projet ou un numéro de téléphone complet.', email: 'Vérifiez votre adresse e-mail.', envoi: 'La demande n’est pas partie. Appelez-nous au ' + f.dataset.tel + '.' };
    if (q.get('erreur')) { al.textContent = MSG[q.get('erreur')] || MSG.envoi; al.hidden = false; }
    var tel = f.elements.telephone;
    var chk = function () { tel.setCustomValidity(tel.value && tel.value.replace(/\D/g, '').length < 10 ? 'Indiquez un numéro à 10 chiffres.' : ''); };
    tel.addEventListener('input', chk);
    f.addEventListener('submit', function (e) {
      if (f.dataset.preview) { e.preventDefault(); location.href = f.dataset.preview + '?' + new URLSearchParams({ source: f.elements.source.value, projet: f.elements.projet.value }); return; }
      btn.disabled = true; btn.textContent = 'Envoi en cours';
    });
    window.addEventListener('pageshow', function () { btn.disabled = false; btn.textContent = lbl; });
  }
})();
