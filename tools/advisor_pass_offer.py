# Subscribe offer: one small welcome card, shown once and late, easy to close.
# The second announcement line reopens it. Offer amount and code live in OFFER (in JS below).
ITEM = '<div class="announcement__item"><button type="button" class="offer-open" data-offer-open aria-haspopup="dialog"><span data-offer-line></span></button></div>'
PANEL = '''<div class="offer" data-offer hidden>
  <div class="offer__scrim" data-offer-close></div>
  <div class="offer__card" tabindex="-1" role="dialog" aria-modal="true" aria-labelledby="offer-title">
    <button type="button" class="offer__close" data-offer-close aria-label="Close">&times;</button>
    <span class="offer__mark" aria-hidden="true"></span>
    <p class="offer__label" data-offer-label>a small welcome</p>
    <h2 class="offer__title" id="offer-title"><span data-offer-big></span> <em>off</em></h2>
    <p class="offer__line" data-offer-head></p>
    <form class="offer__form" data-offer-form><label class="visually-hidden" for="offer-email">Email</label><input type="email" id="offer-email" placeholder="Your email" autocomplete="email" required><button type="submit" class="offer__btn" aria-label="Join the list">Join <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button></form>
    <p class="offer__code" data-offer-code hidden></p>
    <p class="offer__note" data-offer-note>One letter when a new season opens. Nothing else, no noise.</p>
    <button type="button" class="offer__skip" data-offer-close>Not now</button>
  </div>
</div>
'''
CSS = '''
/* Subscribe offer: a printed card on the wall */
.announcement__item:first-child:not(.is-active) { display: none; }
.offer-open { background: none; border: 0; padding: 0; color: inherit; font: inherit; letter-spacing: inherit; text-transform: inherit; cursor: pointer; }
.offer-open span { border-bottom: 1px solid rgba(255,255,255,.45); padding-bottom: 1px; }
.offer { position: fixed; inset: 0; z-index: 200; display: grid; place-items: center; padding: 20px; }
.offer[hidden] { display: none; }
.offer__scrim { position: absolute; inset: 0; background: rgba(58,40,28,.34); }
.offer__card { position: relative; isolation: isolate; overflow: hidden; width: min(440px, 100%); background: #EADFCD; color: #5A3829; padding: 46px 40px 28px; text-align: center; box-shadow: 0 2px 4px rgba(52,34,22,.12), 0 28px 70px rgba(52,34,22,.30); }
.offer__card::before { content: ""; position: absolute; z-index: -1; inset: -20% -10% auto 38%; height: 150%; background: linear-gradient(100deg, rgba(255,250,236,0) 0%, rgba(255,250,236,.75) 18%, rgba(255,250,236,.75) 62%, rgba(255,250,236,0) 80%); transform: rotate(14deg); filter: blur(14px); }
.offer__card::after { content: ""; position: absolute; inset: 10px; border: 1px solid rgba(110,69,53,.28); pointer-events: none; }
.offer__card:focus { outline: none; }
.offer__mark { display: block; width: 34px; aspect-ratio: var(--mark-ar, 1); margin: 0 auto 16px; background: #6E4535; -webkit-mask: var(--brand-mark) center / contain no-repeat; mask: var(--brand-mark) center / contain no-repeat; }
.offer__label { margin: 0 0 6px; font-family: var(--font-serif); font-style: italic; font-size: 19px; color: #6E4535; }
.offer__title { margin: 0 0 10px; font-family: var(--font-serif); font-weight: 400; font-size: clamp(76px, 12vw, 104px); line-height: .9; letter-spacing: -.03em; color: #6E4535; }
.offer__title em { font-style: italic; }
.offer.is-done .offer__title { font-size: 44px; line-height: 1.05; letter-spacing: -.01em; margin-bottom: 14px; }
.offer__line { margin: 0 auto 26px; max-width: 28ch; font-size: 15px; line-height: 1.5; }
.offer__form { position: relative; display: flex; align-items: center; border-bottom: 1px solid #6E4535; }
.offer__form input[type="email"] { flex: 1; min-width: 0; border: 0; background: transparent; color: inherit; font-size: 16px; padding: 12px 0; text-align: left; }
.offer__form input::placeholder { color: rgba(90,56,41,.55); }
.offer__btn { display: inline-flex; align-items: center; gap: 8px; background: none; border: 0; color: #6E4535; min-height: 44px; padding: 0 0 0 14px; font-size: 12px; letter-spacing: .14em; text-transform: uppercase; cursor: pointer; }
.offer__btn svg { transition: transform .4s cubic-bezier(.2,.7,.2,1); } .offer__btn:hover svg { transform: translateX(4px); }
.offer__code { margin: 4px auto 0; display: inline-block; padding: 12px 26px; border: 1px dashed rgba(110,69,53,.6); font-size: 20px; letter-spacing: .24em; text-indent: .24em; color: #6E4535; user-select: all; }
.offer__code[hidden] { display: none; }
.offer__note { margin: 16px 0 0; font-size: 12px; opacity: .75; }
.offer__skip { margin-top: 12px; background: none; border: 0; padding: 6px 10px; font-family: var(--font-serif); font-style: italic; font-size: 16px; color: inherit; opacity: .8; cursor: pointer; }
.offer__skip:hover { text-decoration: underline; text-underline-offset: 3px; }
.offer__close { position: absolute; z-index: 2; top: 14px; right: 14px; width: 40px; height: 40px; background: none; border: 0; color: #6E4535; font-size: 22px; line-height: 1; cursor: pointer; opacity: .7; }
.offer.is-done .offer__form, .offer.is-done .offer__skip { display: none; }
@media (max-width: 600px) { .offer { place-items: end center; padding: 0; } .offer__card { width: 100%; padding: 40px 28px calc(24px + env(safe-area-inset-bottom)); } }
@media (prefers-reduced-motion: no-preference) {
  .offer:not([hidden]) .offer__scrim { animation: offerFade .6s ease both; }
  .offer:not([hidden]) .offer__card { animation: offerRise .7s cubic-bezier(.2,.7,.2,1) both; }
  .offer:not([hidden]) .offer__card > :not(.offer__close) { animation: offerRise .7s cubic-bezier(.2,.7,.2,1) both; animation-delay: .18s; }
  .offer:not([hidden]) .offer__card > .offer__title { animation-delay: .26s; } .offer:not([hidden]) .offer__card > .offer__line { animation-delay: .34s; } .offer:not([hidden]) .offer__card > .offer__form { animation-delay: .42s; } .offer:not([hidden]) .offer__card > .offer__note, .offer:not([hidden]) .offer__card > .offer__skip { animation-delay: .5s; }
  @keyframes offerFade { from { opacity: 0; } }
  @keyframes offerRise { from { opacity: 0; transform: translateY(16px); } }
}
'''
JS = '''
/* Subscribe offer. Change the offer here: amount e.g. "10%" or "\\u20b9100", code e.g. "SEASONED". Empty amount = no number shown. */
(function () {
  var OFFER = { amount: '10%', code: 'WELCOME10', delay: 8 };
  var what = (OFFER.amount ? OFFER.amount : 'a little') + ' off your first order';
  var line = document.querySelector('[data-offer-line]'), head = document.querySelector('[data-offer-head]');
  var box = document.querySelector('[data-offer]'), open = document.querySelector('[data-offer-open]');
  if (!box || !open) return;
  line.textContent = 'Join the list. ' + what.charAt(0).toUpperCase() + what.slice(1) + '.';
  head.textContent = 'your first order, when you join the list.';
  document.querySelector('[data-offer-big]').textContent = OFFER.amount || 'a little';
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
    document.getElementById('offer-title').innerHTML = 'You\\u2019re on the <em>list.</em>'; box.querySelector('[data-offer-label]').textContent = 'thank you';
    head.textContent = OFFER.code ? 'Use this at checkout for ' + what + '.' : 'Your code is on its way to your inbox.';
    if (OFFER.code) { var c = box.querySelector('[data-offer-code]'); c.textContent = OFFER.code; c.hidden = false; }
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
