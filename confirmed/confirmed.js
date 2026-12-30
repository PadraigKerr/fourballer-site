// FourBaller#3525: the confirm link's state page (D-1147's words).
// email-verify-link 302s here with
//   ?s=confirmed|expired|used|failed|mismatch&app=fourballer|fourballer-dev[&e=expired|invalid]
// Only those exact values are accepted, each at most once, and e only with
// s=expired; failed and mismatch open the app with ?error=<s>, the URL the
// function sent before the page had words for them. Anything else shows the Expired words and opens
// fourballer://email-confirmed?error=invalid. Nothing from the query is
// written into the page: it only picks which fixed section to show, and the
// app link is built from allow-listed strings. No storage, no network request.
(function () {
  var STATES = ['confirmed', 'expired', 'used', 'failed', 'mismatch'];
  var APPS = ['fourballer', 'fourballer-dev'];
  var ERRORS = ['expired', 'invalid'];
  var q = new URLSearchParams(window.location.search);
  function one(k) {
    var all = q.getAll(k);
    return all.length === 1 ? all[0] : (all.length === 0 ? null : undefined);
  }
  var s = one('s'), app = one('app'), e = one('e');
  var ok = STATES.indexOf(s) !== -1 && APPS.indexOf(app) !== -1 &&
    (s === 'expired' ? ERRORS.indexOf(e) !== -1 : e === null);
  if (!ok) { s = 'expired'; app = 'fourballer'; e = 'invalid'; }
  if (s === 'failed' || s === 'mismatch') e = s;

  var href = app + '://email-confirmed' + (e ? '?error=' + e : '');
  document.getElementById('s-' + s).hidden = false;
  document.getElementById('open').setAttribute('href', href);

  // Try the app once (D-1147: Bruce wants the page to open it); the button
  // stays for when it can't.
  window.location.href = href;

  // "No app on this device", after about 1.5 s: only where the state is a
  // confirmation, since the lines say "Confirmed".
  if (s === 'confirmed' || s === 'used') {
    setTimeout(function () { document.getElementById('noapp').hidden = false; }, 1500);
  }
})();
