# About page for the advisor pass: the same sunlit wall as the home hero, serif headline,
# no photos of people, no placeholders. Text only says things that are already decided.
HTML = '''<section class="ab" aria-labelledby="ab-h">
  <div class="ab__light" aria-hidden="true"><div class="ab__win"><i></i><i></i><i></i><i></i></div><div class="ab__branch"><b></b><b></b><b></b><b></b><b></b><b></b><b></b></div></div>
  <div class="ab__first">
    <h1 class="ab__h" id="ab-h">sznd. is read as <em>seasoned.</em></h1>
    <p class="ab__lead">It's for people who have been through things, been weathered, and moved through more than one season of life.</p>
  </div>
  <div class="ab__more">
    <figure class="ab__piece"><img src="img/wall/lamb.webp" width="684" height="532" alt="The back of an off-white tee with a stippled lamb print" loading="lazy"></figure>
    <div class="ab__prose">
      <h2 class="ab__h2">Seasoned, not finished.</h2>
      <p>Every piece starts with a story: a season someone walked through and what it left behind. The art carries it quietly. If you know, you know.</p>
      <p>Tees, raglans, waffle knits and hoodies. A big line on the back, a small word on the front.</p>
      <p>Each one is made after you order, so nothing is made that isn't wanted. It ships across India in 1–2 weeks.</p>
      <p>It began in Bengaluru, as a creative outlet and a quiet act of faith.</p>
      <p class="ab__go"><a href="#shop">See season 01</a></p>
    </div>
  </div>
</section>
'''

CSS = '''
html:has(.view[data-view="about"]:not([hidden])) .site-header--overlay:not(.is-solid) { color: #6E4535; }
html:has(.view[data-view="about"]:not([hidden])) .site-header--overlay:not(.is-solid) .cart-count { background: #6E4535; color: #F7F4EE; }
.ab { position: relative; overflow: hidden; background: #EEE7DB; color: #4A2E22; margin-top: calc(-1 * var(--header-h, 0px)); }
.ab::after { content: ""; position: absolute; inset: 0; background: url(img/wall/noise.png); background-size: 220px; opacity: .05; mix-blend-mode: multiply; pointer-events: none; }
.ab__light { position: absolute; top: 0; right: 0; width: min(62vw, 980px); height: min(100svh, 900px); pointer-events: none; }
.ab__win { position: absolute; top: 12%; right: 9%; width: 56%; aspect-ratio: 5 / 6; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 2fr 3fr; gap: 2.2% 2.6%; transform: skewY(-9deg) skewX(-14deg); filter: blur(7px); }
.ab__win i { background: linear-gradient(160deg, #FFF8E6, #FBEFD3); opacity: .92; }
.ab__branch { position: absolute; top: 6%; right: 2%; width: 52%; height: 62%; filter: blur(10px); opacity: .36; transform-origin: 100% 0; }
.ab__branch b { position: absolute; width: 17%; aspect-ratio: 5 / 2; border-radius: 50%; background: #B9A990; }
.ab__branch b:nth-child(1) { top: 8%; right: 6%; transform: rotate(28deg); }
.ab__branch b:nth-child(2) { top: 20%; right: 24%; transform: rotate(-18deg); }
.ab__branch b:nth-child(3) { top: 31%; right: 9%; transform: rotate(52deg); }
.ab__branch b:nth-child(4) { top: 40%; right: 33%; transform: rotate(12deg); }
.ab__branch b:nth-child(5) { top: 54%; right: 17%; transform: rotate(-34deg); }
.ab__branch b:nth-child(6) { top: 63%; right: 42%; transform: rotate(40deg); width: 13%; }
.ab__branch b:nth-child(7) { top: 74%; right: 27%; transform: rotate(-8deg); width: 12%; }
.ab__first { position: relative; z-index: 1; min-height: min(100svh, 900px); display: flex; flex-direction: column; justify-content: flex-end; padding: calc(var(--header-h, 80px) + 3rem) var(--gutter, 2rem) clamp(3rem, 9vh, 6rem); }
.ab__h { font: 400 clamp(3.1rem, 6.6vw, 6.4rem)/.95 'Instrument Serif', 'Times New Roman', Georgia, serif; letter-spacing: -.015em; max-width: 9ch; margin: 0; color: inherit; }
.ab__h em { font-style: italic; }
.ab__lead { margin: 1.6rem 0 0; max-width: 34ch; font-size: clamp(1.05rem, 1.35vw, 1.3rem); line-height: 1.5; }
.ab__more { position: relative; z-index: 1; display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 6fr); gap: clamp(2rem, 6vw, 7rem); align-items: center; padding: clamp(3rem, 8vw, 7rem) var(--gutter, 2rem) clamp(4rem, 10vw, 9rem); border-top: 1px solid rgba(74, 46, 34, .14); }
.ab__piece { margin: 0; justify-self: center; width: min(100%, 460px); }
.ab__piece img { display: block; width: 100%; height: auto; filter: drop-shadow(-5px 7px 7px rgba(74, 46, 34, .22)); }
.ab__prose { max-width: 46ch; }
.ab__h2 { font: 400 clamp(2rem, 3.4vw, 3rem)/1.05 'Instrument Serif', 'Times New Roman', Georgia, serif; letter-spacing: -.01em; margin: 0 0 1.4rem; color: inherit; }
.ab__prose p { margin: 0 0 1.05rem; font-size: 1.06rem; line-height: 1.65; }
.ab__go { margin-top: 2rem !important; }
.ab__go a { color: inherit; text-decoration: underline; text-underline-offset: .3em; text-decoration-thickness: 1px; }
.ab__go a:hover { text-decoration-thickness: 2px; }
.ab__go a:focus-visible { outline: 2px solid currentColor; outline-offset: 4px; }
@media (prefers-reduced-motion: no-preference) {
  .ab__win { animation: abDrift 16s ease-in-out infinite alternate; }
  .ab__branch { animation: abSway 7s ease-in-out infinite alternate; }
  .ab__light { animation: abDawn 1.8s ease-out both; }
}
@keyframes abDrift { to { translate: -14px 8px; } }
@keyframes abSway { from { rotate: -1.6deg; } to { rotate: 2deg; translate: 5px 3px; } }
@keyframes abDawn { from { opacity: 0; } }
@media (max-width: 760px) {
  .ab__light { width: 100vw; height: 78svh; }
  .ab__win { top: 13%; right: 6%; width: 62%; }
  .ab__first { min-height: 88svh; }
  .ab__h { font-size: clamp(3rem, 14vw, 4rem); }
  .ab__more { grid-template-columns: 1fr; }
  .ab__piece { width: min(78%, 340px); }
}
'''
