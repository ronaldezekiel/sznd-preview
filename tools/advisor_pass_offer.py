# Subscribe offer: one small welcome card, shown once and late, easy to close.
# The second announcement line reopens it. Offer amount and code live in OFFER (in JS below).
ITEM = '<div class="announcement__item"><button type="button" class="offer-open" data-offer-open aria-haspopup="dialog"><span data-offer-line></span></button></div>'
PANEL = '''<div class="offer" data-offer hidden>
  <div class="offer__scrim" data-offer-close></div>
  <div class="offer__card" tabindex="-1" role="dialog" aria-modal="true" aria-labelledby="offer-title">
    <button type="button" class="offer__close" data-offer-close aria-label="Close">&times;</button>
    <p class="offer__label">season 01</p>
    <h2 class="offer__title" id="offer-title">Glad you're <em>here.</em></h2>
    <p class="offer__line" data-offer-head></p>
    <form class="offer__form" data-offer-form><label class="visually-hidden" for="offer-email">Email</label><input type="email" id="offer-email" placeholder="Your email" autocomplete="email" required><button type="submit" class="offer__btn">Join the list</button></form>
    <p class="offer__note" data-offer-note>One letter when a new season opens. Nothing else, no noise.</p>
    <button type="button" class="offer__skip" data-offer-close>Not now</button>
  </div>
</div>
'''
CSS = '''
/* Subscribe offer */
.announcement__item:first-child:not(.is-active) { display: none; }
.offer-open { background: none; border: 0; padding: 0; color: inherit; font: inherit; letter-spacing: inherit; text-transform: inherit; cursor: pointer; }
.offer-open span { border-bottom: 1px solid rgba(255,255,255,.45); padding-bottom: 1px; }
.offer { position: fixed; inset: 0; z-index: 200; display: grid; place-items: center; padding: 20px; }
.offer[hidden] { display: none; }
.offer__scrim { position: absolute; inset: 0; background: rgba(40,28,20,.28); -webkit-backdrop-filter: blur(3px); backdrop-filter: blur(3px); }
.offer__card { position: relative; width: min(420px, 100%); background: #F7F4EE; color: #3b2618; padding: 40px 36px 26px; text-align: center; box-shadow: 0 24px 60px rgba(40,28,20,.22); }
.offer__card:focus { outline: none; }
.offer__label { margin: 0 0 14px; font-size: 11px; letter-spacing: .16em; text-transform: uppercase; color: #6E4535; }
.offer__title { margin: 0 0 12px; font-family: var(--font-serif); font-weight: 400; font-size: 40px; line-height: 1.05; letter-spacing: -.01em; }
.offer__title em { font-style: italic; }
.offer__line { margin: 0 auto 22px; max-width: 30ch; font-size: 15px; line-height: 1.5; }
.offer__form { display: grid; gap: 14px; }
.offer__form input[type="email"] { text-align: center; font-size: 16px; padding: 10px 0; border-bottom-color: rgba(59,38,24,.45); }
.offer__btn { background: #6E4535; color: #F7F4EE; border: 0; min-height: 48px; font-size: 12px; letter-spacing: .14em; text-transform: uppercase; cursor: pointer; }
.offer__note { margin: 14px 0 0; font-size: 12px; opacity: .7; }
.offer__skip { margin-top: 14px; background: none; border: 0; padding: 6px 10px; font-size: 12px; color: inherit; opacity: .7; text-decoration: underline; text-underline-offset: 3px; cursor: pointer; }
.offer__close { position: absolute; top: 6px; right: 6px; width: 44px; height: 44px; background: none; border: 0; color: inherit; font-size: 24px; line-height: 1; cursor: pointer; opacity: .6; }
.offer.is-done .offer__form, .offer.is-done .offer__skip { display: none; }
@media (max-width: 600px) { .offer { place-items: end center; padding: 0; } .offer__card { width: 100%; padding: 34px 24px calc(22px + env(safe-area-inset-bottom)); } .offer__title { font-size: 34px; } }
@media (prefers-reduced-motion: no-preference) {
  .offer:not([hidden]) .offer__scrim { animation: offerFade .5s ease both; }
  .offer:not([hidden]) .offer__card { animation: offerRise .6s cubic-bezier(.2,.7,.2,1) both; }
  @keyframes offerFade { from { opacity: 0; } }
  @keyframes offerRise { from { opacity: 0; transform: translateY(18px); } }
}
'''
JS = '''
/* Subscribe offer. Change the offer here: amount e.g. "10%" or "\\u20b9100", code e.g. "SEASONED". Empty amount = no number shown. */
(function () {
  var OFFER = { amount: '10%', code: 'SEASONED10', delay: 8 };
  var what = (OFFER.amount ? OFFER.amount : 'a little') + ' off your first order';
  var line = document.querySelector('[data-offer-line]'), head = document.querySelector('[data-offer-head]');
  var box = document.querySelector('[data-offer]'), open = document.querySelector('[data-offer-open]');
  if (!box || !open) return;
  line.textContent = 'Join the list. ' + what.charAt(0).toUpperCase() + what.slice(1) + '.';
  head.textContent = 'Leave your email and we\\u2019ll take ' + what + '.';
  var get = function (s, k) { try { return s.getItem(k); } catch (e) { return null; } };
  var put = function (s, k) { try { s.setItem(k, '1'); } catch (e) {} };
  if (get(localStorage, 'szndJoined') === '1') { open.closest('.announcement__item').remove(); return; }
  var last = null;
  var set = function (on, auto) {
    if (on === !box.hidden) return;
    box.hidden = !on; document.documentElement.style.overflow = on ? 'hidden' : '';
    if (on) { last = document.activeElement; put(sessionStorage, 'szndOfferSeen'); if (!auto) { var f = box.querySelector('input'); if (f) f.focus(); } else box.querySelector('.offer__card').focus({ preventScroll: true }); }
    else if (last && last.focus) last.focus({ preventScroll: true });
  };
  open.addEventListener('click', function () { set(true); });
  box.querySelectorAll('[data-offer-close]').forEach(function (b) { b.addEventListener('click', function () { set(false); }); });
  document.addEventListener('keydown', function (e) {
    if (box.hidden) return;
    if (e.key === 'Escape') set(false);
    if (e.key === 'Tab') { var f = box.querySelectorAll('button:not([data-offer-close].offer__scrim), input'); f = Array.prototype.filter.call(f, function (n) { return n.offsetParent !== null; }); if (!f.length) return; var a = f[0], z = f[f.length - 1]; if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } }
  });
  box.querySelector('[data-offer-form]').addEventListener('submit', function (e) {
    e.preventDefault(); box.classList.add('is-done');
    document.getElementById('offer-title').innerHTML = 'You\\u2019re on the <em>list.</em>';
    head.textContent = OFFER.code ? 'Use ' + OFFER.code + ' at checkout for ' + what + '.' : 'Your code is on its way to your inbox.';
    box.querySelector('[data-offer-note]').textContent = '';
    put(localStorage, 'szndJoined'); var it = open.closest('.announcement__item'); if (it) it.remove();
  });
  /* shown once per visit, after a little while, never over the bag or the thank-you page */
  if (get(sessionStorage, 'szndOfferSeen') !== '1') setTimeout(function tryOpen() {
    if (/^#(bag|thanks)/.test(location.hash) || document.querySelector('.drawer.is-open, [data-drawer].is-open')) { setTimeout(tryOpen, 4000); return; }
    if (get(sessionStorage, 'szndOfferSeen') !== '1') set(true, true);
  }, OFFER.delay * 1000);
})();
'''
