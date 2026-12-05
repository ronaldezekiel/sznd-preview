# Subscribe offer: a second announcement line that opens a slim panel under the bar (no pop-up).
ITEM = '<div class="announcement__item"><button type="button" class="offer-open" data-offer-open aria-expanded="false" aria-controls="offer-panel"><span data-offer-line></span></button></div>'
PANEL = '''<div class="offer" id="offer-panel" data-offer hidden>
  <div class="offer__inner">
    <p class="offer__line" data-offer-head></p>
    <form class="offer__form" data-offer-form><label class="visually-hidden" for="offer-email">Email</label><input type="email" id="offer-email" placeholder="Your email" autocomplete="email" required><button type="submit" class="offer__btn">Join</button></form>
    <p class="offer__note" data-offer-note>One letter when a new season opens. Nothing else, no noise.</p>
    <button type="button" class="offer__close" data-offer-close aria-label="Close">&times;</button>
  </div>
</div>
'''
CSS = '''
/* Subscribe offer */
.announcement__item:first-child:not(.is-active) { display: none; }
.offer-open { background: none; border: 0; padding: 0; color: inherit; font: inherit; letter-spacing: inherit; text-transform: inherit; cursor: pointer; }
.offer-open span { border-bottom: 1px solid rgba(255,255,255,.45); padding-bottom: 1px; }
.offer { background: #1E1A17; color: var(--on-brown, #F7F4EE); border-top: 1px solid rgba(255,255,255,.12); }
.offer[hidden] { display: none; }
.offer__inner { position: relative; max-width: 560px; margin: 0 auto; padding: 18px 48px 20px; text-align: center; }
.offer__line { margin: 0 0 10px; font-size: 15px; }
.offer__form { display: flex; gap: 12px; align-items: flex-end; }
.offer__form input[type="email"] { flex: 1; color: inherit; border-bottom-color: rgba(255,255,255,.5); padding: 9px 0; font-size: 16px; }
.offer__form input::placeholder { color: rgba(255,255,255,.5); }
.offer__btn { background: none; border: 1px solid rgba(255,255,255,.6); color: inherit; font-size: 11px; letter-spacing: .14em; text-transform: uppercase; min-height: 40px; padding: 0 20px; cursor: pointer; }
.offer__note { margin: 10px 0 0; font-size: 12px; opacity: .65; }
.offer__close { position: absolute; top: 6px; right: 8px; width: 40px; height: 40px; background: none; border: 0; color: inherit; font-size: 22px; line-height: 1; cursor: pointer; opacity: .7; }
.offer.is-done .offer__form { display: none; }
@media (prefers-reduced-motion: no-preference) { .offer:not([hidden]) .offer__inner { animation: fadeUp .45s var(--ease); } }
'''
JS = '''
/* Subscribe offer. Change the offer here: amount e.g. "10%" or "\\u20b9100", code e.g. "SEASONED". Empty amount = no number shown. */
(function () {
  var OFFER = { amount: '', code: '' };
  var what = (OFFER.amount ? OFFER.amount : 'a little') + ' off your first piece';
  var line = document.querySelector('[data-offer-line]'), head = document.querySelector('[data-offer-head]');
  var panel = document.querySelector('[data-offer]'), open = document.querySelector('[data-offer-open]');
  if (!panel || !open) return;
  line.textContent = 'Join the list. ' + what.charAt(0).toUpperCase() + what.slice(1) + '.';
  head.textContent = 'Leave your email for ' + what + '.';
  var joined = false; try { joined = localStorage.getItem('szndJoined') === '1'; } catch (e) {}
  if (joined) { open.closest('.announcement__item').remove(); return; }
  var track = open.closest('[data-rotator]');
  var set = function (on) { panel.hidden = !on; if (track) { if (on) track.setAttribute('data-hold', ''); else track.removeAttribute('data-hold'); } open.setAttribute('aria-expanded', on ? 'true' : 'false'); if (on) { var f = panel.querySelector('input'); if (f) f.focus(); } window.dispatchEvent(new Event('resize')); };
  open.addEventListener('click', function () { set(panel.hidden); });
  panel.querySelector('[data-offer-close]').addEventListener('click', function () { set(false); open.focus(); });
  panel.addEventListener('keydown', function (e) { if (e.key === 'Escape') { set(false); open.focus(); } });
  panel.querySelector('[data-offer-form]').addEventListener('submit', function (e) {
    e.preventDefault(); panel.classList.add('is-done');
    head.textContent = "You're on the list.";
    panel.querySelector('[data-offer-note]').textContent = OFFER.code ? 'Use ' + OFFER.code + ' at checkout for ' + what + '.' : 'Your code is on its way to your inbox.';
    try { localStorage.setItem('szndJoined', '1'); } catch (err) {}
  });
})();
'''
