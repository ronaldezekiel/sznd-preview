import re, json, subprocess, sys
sys.path.insert(0, '/tmp/rev/build')
import hero
import offer
import intro
import about
REPO = '/home/user/sznd-preview'
SEASON = sys.argv[1] if len(sys.argv) > 1 else '2'
subprocess.run(['git', 'checkout', '60e1d82', '--', 'index.html'], cwd=REPO, check=True)  # the page as it was before the advisor pass was merged
s = open(REPO + '/index.html').read()

def rep(a, b, count=1):
    global s
    n = s.count(a)
    assert n >= 1, 'missing: ' + a[:80]
    if count and n != count: raise AssertionError('count %d != %d: %s' % (n, count, a[:80]))
    s = s.replace(a, b)
def cut(start, end, keep_end=False, repl=''):
    """remove from first `start` to the following `end`"""
    global s
    i = s.index(start); j = s.index(end, i)
    s = s[:i] + repl + (s[j:] if keep_end else s[j + len(end):])

# ---- intro screen off ----
cut('<div class="intro" data-intro', '\n', keep_end=True)

# ---- top bar: one line ----
rep('<div class="announcement__item is-active"><a href="#preorder">season 01 opens in November. Join the waitlist.</a></div>\n    <div class="announcement__item"><p>Made to order. Shipping across India.</p></div>',
    '<div class="announcement__item is-active"><a href="#preorder">Made to order. Ships across India in 1–2 weeks.</a></div>\n    ' + offer.ITEM)
rep('<div class="announcement__track" data-rotator data-interval="4">', '<div class="announcement__track" data-rotator data-interval="5">')
rep("    setInterval(function () {\n      items[i].classList.remove('is-active');", "    setInterval(function () {\n      if (track.matches(':hover, :focus-within') || track.hasAttribute('data-hold')) return;\n      items[i].classList.remove('is-active');")
rep('<div class="pv-header-wrap"', offer.PANEL + '<div class="pv-header-wrap"')

# ---- one menu: Shop, About ----
cut('<a class="mega__promo"', '</a>')
rep('<li><a href="#preorder">Made to order</a></li></ul></div>', '<li><a href="#preorder">How it works</a></li></ul></div>')
cut('          <li class="nav__item"><a class="nav__link" href="#journal">', '</li>\n')
rep('<span class="header__label">Index</span>', '<span class="header__label">Menu</span>')
cut('    <div class="index" data-index>', '    <ul class="menu-drawer__list">', keep_end=True)
rep('menu-drawer menu-drawer--index', 'menu-drawer')
rep('<li style="--i: 0"><details><summary>Shop</summary>', '<li style="--i: 0"><details open><summary>Shop</summary>')
rep('      <li style="--i: 2"><a href="#journal">Journal</a></li>\n      <li style="--i: 3"><a href="#preorder">Made to order</a></li>',
    '      <li style="--i: 2"><a href="#preorder">How it works</a></li>')

# ---- home: the wall hero, eight pieces ----
i = s.index('  <section class="hero hero--full hero--light'); j = s.index('</section>', i) + len('</section>')
s = s[:i] + hero.HTML.lstrip('\n') + s[j:]
rep('<div class="bar"><h2 class="bar__title">season 01<sup class="bar__count">8</sup></h2><p class="note note--bar">everything here is made after you order.</p><a class="link-arrow" href="#shop">View all ',
    '<div class="bar"><h2 class="bar__title">season 01<sup class="bar__count">14</sup></h2><p class="note note--bar">everything here is made after you order.</p><a class="link-arrow" href="#shop">View all 14 ', count=2)
rep('<div class="grid" style="--cols-d: 4" data-cards="drop"></div>',
    '<div class="grid" style="--cols-d: 4" data-cards="drop" data-limit="8"></div>\n    <p class="more-row"><a class="btn btn--line" href="#shop">See all 14 pieces</a></p>')

# ---- shop: no photo-style switch, no grid toggles ----
cut('        <div class="view-toggle" role="group"', '        </div>\n      </div>\n      <div class="board"', keep_end=False, repl='      </div>\n      <div class="board"')
cut('      <div class="board" data-board hidden>', '\n')
rep('''            <li><label class="check"><input type="checkbox" name="color" value="off white"><span class="swatch" style="background:#ebe6da"></span><span>Off white</span></label></li>
            <li><label class="check"><input type="checkbox" name="color" value="brown"><span class="swatch" style="background:#6B4A35"></span><span>Brown</span></label></li>
            <li><label class="check"><input type="checkbox" name="color" value="acid wash"><span class="swatch" style="background:#8d918a"></span><span>Acid wash</span></label></li></ul></details>''',
    '''            <li><label class="check"><input type="checkbox" name="color" value="off-white"><span class="swatch" style="background:#ebe6da"></span><span>Off-white</span></label></li></ul></details>''')
cut('          <details class="accordion"><summary>Size</summary>', '</ul></details>\n')

# ---- product page ----
cut('        <div class="story-hold" data-story-hold>', '        </div>\n      </div>\n      <div class="product__info">', repl='      </div>\n      <div class="product__info">')
cut('        <p class="trust-line">', '\n')
cut('<button type="button" class="text-link option__chart"', '</button>')
cut('          <dialog id="SizeChart"', '          </dialog>\n')
cut('        <ul class="product-trust">', '</ul>\n')
def take(start, end):
    global s
    i = s.index(start); j = s.index(end, i) + len(end)
    blk = s[i:j]; s = s[:i] + s[j:]; return blk
chips = take('        <ul class="chips">', '</ul>\n')
note = take('        <div class="preorder-note">', '</div>\n')
pair = take('        <div class="pair">', '          </div>\n        </div>\n')
i = s.index('        <div class="product__story rte">')
s = s[:i] + note.replace('Ships in 1–2 weeks.', 'Ships across India in 1–2 weeks.') + chips + s[i:]
i = s.index('        <div class="share">')
s = s[:i] + pair + s[i:]

# ---- about: text only, no giving-back block yet ----
cut('  <img class="about-hero__img about-hero__img--mobile"', '  <h1 class="visually-hidden">About sznd.</h1>', keep_end=True)
rep('<section class="about-hero about-hero--overlay"', '<section class="about-hero about-hero--overlay about-hero--plain"')
cut('    <div class="spread__media" data-reveal="image"', '</div>\n')
rep('<section class="spread spread--right">', '<section class="spread spread--right spread--text">')
cut('  <section class="statement">\n    <p class="label" data-reveal>giving back</p>', '  </section>\n')
rep("Leave your email and we'll tell you when the drop opens. Nothing else, no noise.", "Leave your email and we'll write when the next season opens. Nothing else, no noise.", count=2)
# the whole About view is replaced by the wall version (tools/advisor_pass_about.py)
cut('<section class="about-hero about-hero--overlay about-hero--plain"', '</div>\n\n<!-- PRE-ORDER -->', keep_end=True, repl=about.HTML)
# Instagram only: no WhatsApp link in the footer or the menu
rep('<li><a href="#" data-pv-todo="Your WhatsApp link goes here (Theme settings, Social)."><span class="roll"><span class="roll__a">WhatsApp</span><span class="roll__b" aria-hidden="true">WhatsApp</span></span></a></li>', '')
rep('<a href="#" data-pv-todo="Your WhatsApp link goes here (Theme settings, Social).">WhatsApp</a>', '')

# ---- how it works (was pre-order) ----
rep('<p class="label" data-reveal>made to order</p>', '<p class="label" data-reveal>how it works</p>')
rep('<p>season 01 opens in November. Every piece is made to order, so you get something made for you, not pulled off a pile. It ships within 1–2 weeks.</p>',
    '<p>Every piece is made to order, so you get something made for you, not pulled off a pile. It ships within 1–2 weeks.</p>')
i = s.index('<div class="view" data-view="preorder" hidden>'); a = s.index('  <section class="block block--tight">', i); b = s.index('  </section>\n', a) + len('  </section>\n')
s = s[:a] + s[b:]

# ---- journal off until there is a real post ----
a = s.index('<!-- JOURNAL -->'); b = s.index('<!-- POLICY -->'); s = s[:a] + s[b:]

# ---- no placeholder policies ----
rep("<h2>Rates and partner</h2><p>[TBD]</p><h2>Returns and exchanges</h2><p>[TBD]</p>", "")
cut('<li><a href="#policy/privacy">', '</li>'); cut('<li><a href="#policy/terms">', '</li>')

# ---- size chart per product (garment measurements in inches, sizes the shop sells) ----
rep('<details class="accordion"><summary>Fabric</summary>', '<details class="accordion"><summary>Size chart</summary><div class="rte" data-size-chart></div></details>\n        <details class="accordion"><summary>Fabric</summary>')
rep("var acc = v.querySelectorAll('.accordion .rte');", """var acc = v.querySelectorAll('.accordion .rte:not([data-size-chart])');
    var SIZES = {
      tees: { cols: ['Chest', 'Length'], rows: { S: [46, 24], M: [48, 25], L: [50, 26], XL: [52, 27] }, tol: 1 },
      'baby-tees': { cols: ['Bust', 'Waist', 'Length'], rows: { S: [29, 28, 19], M: [31, 30, 19], L: [33, 32, 20], XL: [35, 34, 20] }, tol: 0.5 },
      raglans: { cols: ['Chest', 'Length', 'Shoulder'], rows: { S: [45, 24, 23], M: [47, 25, 24], L: [49, 26, 25], XL: [51, 27, 26] }, tol: 1 },
      hoodies: { cols: ['Chest', 'Length', 'Shoulder'], rows: { S: [53, 25.5, 25.5], M: [55, 26.5, 27], L: [56, 27.5, 27], XL: [58, 28, 28] }, tol: 1 },
      'waffle-knits': { cols: ['Chest', 'Length', 'Shoulder'], rows: { S: [45, 24, 23], M: [47, 25, 24], L: [49, 26, 25], XL: [51, 27, 26] }, tol: p.id === 'a-table-even-here' ? 2 : 1 }
    }[p.type];
    var sc = v.querySelector('[data-size-chart]');
    if (sc) { var det = sc.closest('details'); det.hidden = !SIZES; if (SIZES) sc.innerHTML = '<table><thead><tr><th>Size</th>' + SIZES.cols.map(function (c) { return '<th>' + c + '</th>'; }).join('') + '</tr></thead><tbody>' + Object.keys(SIZES.rows).map(function (k) { return '<tr><td>' + k + '</td>' + SIZES.rows[k].map(function (n) { return '<td>' + n + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table><p class="size-note">Garment measurements in inches. Each piece is made to order, so allow about ' + (SIZES.tol === 0.5 ? 'half an inch' : SIZES.tol + (SIZES.tol === 1 ? ' inch' : ' inches')) + ' either way.</p>'; }""")
# ---- features off: evening tint ----
rep("    dayScroll: { from: '#F7F4EE', to: '#EADFCD' },\n", "")

# ---- products: order, single price, no scene photos ----
a = s.index('  var P = ['); b = s.index('    ];\n  var byId = {};', a)
P = json.loads(s[a + len('  var P = '):b + len('    ]')])
# first row (Ron + advisor, 6 Dec): lamb, Underdog, FAITH baby tee, Made for more off-white; out-of-stock pieces last
order = ['left-the-ninety-nine', 'underdog', 'faith-baby-tee', 'made-for-more-off-white', 'long-story-short', 'second-wind', 'rest-day',
         'a-table-even-here', 'dropped-the-ball-off-white', 'lost-count', 'faith-tee', 'dropped-the-ball-black', 'made-for-more-black', 'faith-hoodie']
by = {p['id']: p for p in P}
assert set(order) == set(by), set(by) ^ set(order)
# Underdog: approved design (5 Dec): hand with five stones on the back, ONLY NEEDED ONE on the chest
by['underdog'].update({
    'line': 'five stones. only needed one.',
    'story': 'A shepherd kid picked five smooth stones out of a stream and walked out to meet a giant. Everyone had already picked the winner. UNDERDOG across the back, over an open hand holding the five stones. ONLY NEEDED ONE on the chest.',
    'notes': ['the back. five stones in an open hand.', 'the front: only needed one.'],
    'back': 'UNDERDOG over a hand holding five stones, 1 SAM 17 : 40',
    'front': 'ONLY NEEDED ONE',
})
newP = []
for pid in order:
    p = by[pid]
    p['imgs'] = [x for x in p['imgs'] if 'scene' not in x]
    assert p['imgs'], pid
    p['alt'] = p['imgs'][1] if len(p['imgs']) > 1 else p['imgs'][0]
    p['compare'] = 0
    p['tag'] = ['', '']
    newP.append(p)
assert 'scene' not in json.dumps(newP)
s = s[:a] + '  var P = ' + json.dumps(newP, indent=1, ensure_ascii=False) + s[b + len('    ]'):]
s, _n = re.subn(r"/\* Season 01 launch line-up \(5 Dec\)\.[^*]*\*/", "/* Season 01 launch line-up. Photos are print mockups (back, front) until real photos of the samples. */", s); assert _n == 1
s, _n = re.subn(r"/\* sizes: [^*]*\*/", "/* sizes run S to XL */", s); assert _n == 1
rep("var money = function (n) { return '₹' + n.toLocaleString('en-IN') + '.00'; };", "var money = function (n) { return '₹' + n.toLocaleString('en-IN'); };")
rep("document.querySelectorAll('[data-cards]').forEach(function (el) { el.innerHTML = P.map(function (p, i) { return card(p, i); }).join(''); });",
    "document.querySelectorAll('[data-cards]').forEach(function (el) { var lim = +el.getAttribute('data-limit') || P.length; el.innerHTML = P.slice(0, lim).map(function (p, i) { return card(p, i); }).join(''); });")
rep("""'<div class="card__info"><span class="tags"><span class="tag' + (p.tag[1] ? ' tag--' + p.tag[1] : '') + '">' + p.tag[0] + '</span></span>' +""", """'<div class="card__info">' +""")
cut("  var idx = document.querySelector('[data-pv-index]');", "  document.querySelectorAll('[data-rail-cards]')", keep_end=True)
rep("pair.querySelector('.pair__info .price').innerHTML = '<span class=\"price__current\">' + money(pr.price) + '</span><s class=\"price__compare\">' + money(pr.compare) + '</s>';",
    "pair.querySelector('.pair__info .price').innerHTML = '<span class=\"price__current\">' + money(pr.price) + '</span>';")
rep("var c = v.querySelector('[data-compare]'); if (c && (c.hidden || c.textContent !== money(cur.compare))) { c.textContent = money(cur.compare); c.hidden = false; }",
    "var c = v.querySelector('[data-compare]'); if (c && !c.hidden) c.hidden = true;")
rep("var cmp = q('[data-compare]'); cmp.textContent = money(p.compare); cmp.hidden = !p.compare;", "var cmp = q('[data-compare]'); cmp.textContent = ''; cmp.hidden = true;")
rep("colors.querySelector('.option__label .muted').textContent = p.color;", "colors.hidden = !sib;\n    colors.querySelector('.option__label .muted').textContent = p.color;")
rep("var prog = q('[data-gallery-progress]'); if (prog) prog.style.setProperty('--n', imgs.length);", "var prog = q('[data-gallery-progress]'); if (prog) prog.style.setProperty('--n', imgs.length);\n    q('[data-gallery]').setAttribute('data-n', imgs.length);")
cut("    q('.story-hold__img').src", "    q('.product__story').innerHTML", keep_end=True)
rep("""q('.product__story').innerHTML = '<p>' + esc(p.story) + '</p><p class="muted small">Back: ' + esc(p.back) + '. Front: ' + esc(p.front) + '.</p>';""",
    """q('.product__story').innerHTML = '<p>' + esc(p.story) + '</p>';""")
rep("var pairId = { tees: 'rest-day', 'baby-tees': 'faith-hoodie', raglans: 'long-story-short', hoodies: 'made-for-more-off-white', 'waffle-knits': 'faith-tee' }[p.type];",
    "var pairId = { tees: 'rest-day', 'baby-tees': 'a-table-even-here', raglans: 'long-story-short', hoodies: 'made-for-more-off-white', 'waffle-knits': 'left-the-ninety-nine' }[p.type];")
# the wall redraws when you come back to the home page
rep("    setTimeout(function () { window.dispatchEvent(new Event('scroll')); window.dispatchEvent(new Event('resize')); }, 30);",
    "    setTimeout(function () { window.dispatchEvent(new Event('scroll')); window.dispatchEvent(new Event('resize')); if (name === 'home' && window.SZNDWall) window.SZNDWall.fit(); }, 30);")
rep("    if (!document.querySelector('.view[data-view=\"' + name + '\"]')) name = '404';\n    if (name === 'shop')", "    if (!document.querySelector('.view[data-view=\"' + name + '\"]')) name = '404';\n    if (name === 'shop')")

rep("if (driftHero && !reduceMotion) {", "if (driftHero && driftHero.querySelector('.hero__media') && !reduceMotion) {")
# ---- preview pill: fewer switches ----
cut('  <div class="pv-look__row">\n    <span class="pv-look__label">photos</span>', '  </div>\n')

# ---- styles and hero script ----
CSS = hero.CSS + offer.CSS + intro.CSS + about.CSS + '''
.size-note { margin: 10px 0 0; font-size: 12px; color: var(--muted); }
.rte[data-size-chart] td, .rte[data-size-chart] th { font-variant-numeric: tabular-nums; }

/* Honest-shop pass */
.more-row { text-align: center; margin: 8px 0 0; padding: 0 var(--gutter) 8px; }
.price__compare, s.price__compare { display: none !important; }
.toolbar { justify-content: space-between; }
.about-hero--plain { background: var(--about-bg); }
.about-hero.about-hero--plain:not(:has(.about-hero__img))::before { content: ""; position: absolute; z-index: 0; pointer-events: none; height: min(130vh, 130vw); aspect-ratio: var(--mark-ar, 1); right: -14vw; bottom: -38%; background: var(--about-logo, #F7F4EE); opacity: 0.08; -webkit-mask: var(--brand-mark) center / contain no-repeat; mask: var(--brand-mark) center / contain no-repeat; }
.spread--text { display: block; }
.spread--text .spread__text { max-width: 720px; margin-inline: auto; text-align: center; padding-block: clamp(56px, 9vw, 120px); }
.product__info .preorder-note { margin: 16px 0 18px; }
.product__info .colors[hidden] { display: none; }
@media (min-width: 990px) {
  .header__menu-toggle--index { display: none !important; }
  .view[data-launch] .gallery:not([data-n="1"]) { grid-template-columns: 1fr 1fr; }
  .view[data-launch] .gallery[data-n="1"] { max-width: 640px; margin-inline: auto; }
  .view[data-launch] .product { grid-template-columns: 1.5fr 1fr; }
}
@media (max-width: 989px) {
  .view[data-launch] .gallery:not([data-n="1"]) { grid-auto-columns: 76%; }
  .view[data-launch] .gallery[data-n="1"] .gallery__item { aspect-ratio: 1 / 1; }
  .view[data-launch] .product__info { padding-top: 18px; }
  .view[data-launch] .product__title { margin-bottom: 8px; }
  .view[data-launch] .product__price { margin-bottom: 12px; }
}
'''
i = s.index('</style>\n\n<div class="announcement"') if '</style>\n\n<div class="announcement"' in s else None
# put the css right before the last </style> of the main theme block (before <body> content)
k = s.index('<div class="announcement"'); j = s.rfind('</style>', 0, k)
s = s[:j] + CSS + s[j:]
JS = hero.JS.replace('__SEASON__', SEASON) + offer.JS
k = s.index('<script src="assets/sznd-polish.js"></script>')
s = s[:k] + '<script>\n/* Home hero: light on the wall. Drawn live: plaster, window light, branch shadow, one piece on a hanger. */\n' + JS + '</script>\n' + s[k:]


# ---- no placeholder text left in the page source either ----
s = s.replace('<p class="trust-line">Returns and exchanges: [TBD]</p>', '')
s = re.sub(r'\[(?:name |GSM |fit |Story )?TBD\]\s?', '', s)
s = s.replace(' From the custom.fabric metafield.', '').replace(' From the custom.fit metafield.', '').replace(' From the custom.care metafield.', '')

s = re.sub(r'img/card-0\d(?:-alt)?\.webp', 'img/s01c/01_lamb_offwhite-tee_back.webp', s)

for bad in ['[TBD', 'TBD]', 'opens in November', 'Example post', 'awaiting your OK', 'scene3', 'href="#journal', 'Journal<']:
    if bad in s: print('STILL PRESENT:', bad, s.count(bad), [s[m.start()-60:m.start()+40].replace('\n', ' ') for m in re.finditer(re.escape(bad), s)][:4])
assert s.count('<body>')==1 and s.count('</head>')==1
s = s.replace('</head>', intro.HEAD + '</head>').replace('<body>', '<body>\n' + intro.BODY)
open(REPO + '/index.html', 'w').write(s)
print('written', len(s))
