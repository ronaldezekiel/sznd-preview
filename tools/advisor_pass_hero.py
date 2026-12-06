"""Build the trimmed Light on the wall hero (markup, css, js) for the preview."""
import re
src = open('/tmp/rev/hero_script.txt').read()
# script body is between the first "{" line and the closing "}" before </script>
body = src.split('</script>')[0]
def rep(a, b, n=1):
    global body
    assert body.count(a) >= 1, a[:60]
    body = body.replace(a, b) if n == 0 else body.replace(a, b, n)
for i in ['wall','shade','stage','year','secret','pin','vfile','peek','live','say','ideas']:
    rep("getElementById('%s')" % i, "getElementById('lw-%s')" % i)
rep("'#seasons b'", "'#lw-seasons b'"); rep("'#tod button'", "'#lw-tod button'"); rep("'#verse span'", "'#lw-verse span'")
rep("'.holdhint'", "'#lw-holdhint'")
rep("'.shop .grid > a'", "'.lw-none > a'", 0)
rep("let IDEA=1;document.body.dataset.idea=IDEA;", "let IDEA=1;")
# one fixed season, no scroll-through-the-year
rep("function onScroll(){const r=year.getBoundingClientRect(),span=year.offsetHeight-innerHeight;progRaw=Math.max(0,Math.min(1,-r.top/span));progT=Math.min(1,progRaw/.86);\n kick();paintSay()}\naddEventListener('scroll',onScroll,{passive:true});",
    "function onScroll(){const r=year.getBoundingClientRect(),span=year.offsetHeight-stage.offsetHeight;if(span<=0){kick();return}progRaw=Math.max(0,Math.min(1,-r.top/span));progT=Math.min(1,progRaw/.86);kick()}\naddEventListener('scroll',onScroll,{passive:true});")
# no drag, tap or hold
a = body.index("// drag moves the sun, tap is a gust"); b = body.index("new IntersectionObserver")
body = body[:a] + "let px0=null,moved=false;\n" + body[b:]
# a leaf falls now and then
rep("if(p.fall>.3&&falling.length<5&&Math.random()<p.fall*dt*1.1)spawn(1);", "if(p.fall>.3&&falling.length<2&&Math.random()<p.fall*dt*.22)spawn(1);")
# ---- shadows that sit on the wall: the tee's shadow hangs and sways with it, tight at the cloth, soft further out ----
rep("x.globalAlpha=.34*ga;x.drawImage(shc,(cx-gw/2-shc.pad-14-sunX*22)*D,(top-shc.pad+22)*D);\n", "")
rep("x.translate(nx*D,ny*D);x.rotate(sw);x.translate(-nx*D,-ny*D);\n",
    "x.translate(nx*D,ny*D);x.rotate(sw);x.translate(-nx*D,-ny*D);\n"
    " {const k2=sk+'|c';let sh2=shCacheG.get(k2);if(!sh2){const pad=30;sh2=mk((gw+pad*2)*D,(gh+pad*2)*D);const c3=sh2.getContext('2d');c3.filter=`blur(${8*D}px)`;c3.drawImage(im,pad*D,pad*D,gw*D,gh*D);c3.filter='none';c3.globalCompositeOperation='source-in';c3.fillStyle='rgb(52,34,22)';c3.fillRect(0,0,sh2.width,sh2.height);sh2.pad=pad;shCacheG.set(k2,sh2)}\n"
    "  const lx2=-(2.5+sunX*3),ly2=4;x.globalAlpha=.2*ga;x.drawImage(shc,(cx-gw/2-shc.pad+lx2*1.9)*D,(top-shc.pad+ly2*1.9)*D);x.globalAlpha=.26*ga;x.drawImage(sh2,(cx-gw/2-sh2.pad+lx2)*D,(top-sh2.pad+ly2)*D);\n"
    "  x.globalAlpha=.18*ga;x.strokeStyle='rgb(52,34,22)';x.lineCap='round';x.lineWidth=Math.max(1.4,gw*.008)*D;x.beginPath();x.moveTo((nx-4)*D,(hy+5)*D);x.lineTo((nx-4)*D,(ny+gw*.05+5)*D);x.arc((nx-4+gw*.022)*D,(ny+gw*.05+5)*D,gw*.022*D,Math.PI,Math.PI*1.9);x.stroke();x.globalAlpha=ga}\n")
# ---- quiet motion: leaves stir a little more, the tee sways, the light drifts, a leaf falls now and then ----
rep("const a1=sway*1.6*(", "const a1=sway*3*(")
rep("const a2=sway*1.6*(", "const a2=sway*3*(")
rep("sw=RM?0:(Math.sin(tm*.7)*.005+Math.sin(tm*1.9+1)*.002+", "sw=RM?0:(Math.sin(tm*.7)*.012+Math.sin(tm*1.9+1)*.004+")
rep("const dt=Math.min(.05,(now-last)/1000);last=now;", "const dt=Math.min(.05,(now-last)/1000);last=now;if(!RM)sunT=Math.sin(now/1000*.11)*.1+Math.sin(now/1000*.047+1)*.06;")

# garments come from files, each one links to its piece
rep("const PIECES=__PIECES__;", "const PIECES={lamb:'img/wall/lamb.webp','second-wind':'img/wall/second-wind.webp',table:'img/wall/table.webp','rest-day':'img/wall/rest-day.webp','faith-tee':'img/wall/faith-tee.webp','made-for-more':'img/wall/made-for-more.webp',underdog:'img/wall/underdog.webp','long-story-short':'img/wall/long-story-short.webp'};")
rep("const FLOW=__FLOW__;", "")
rep("const shopCards=[['lamb','Left the ninety-nine','₹1,099'],['second-wind','Second wind','₹1,199'],['table','A table, even here','₹1,499'],['rest-day','Rest day','₹1,399']].map(([k,n,pr])=>[PIECES[k],n,pr,'']);",
    "const shopCards=[['made-for-more','Made for more','₹1,099','made-for-more-off-white'],['underdog','Underdog','₹1,199','underdog'],['long-story-short','Long story short','₹1,099','long-story-short'],['second-wind','Second wind','₹1,199','second-wind']].map(([k,n,pr,id])=>[PIECES[k],n,pr,id]);")
rep("pk.innerHTML=list.map(([src,n,pr,se])=>`<figure><figcaption><span>${n}</span><span>${pr}</span></figcaption><img src=\"${src}\" alt=\"\"></figure>`).join('')",
    "pk.innerHTML=list.map(([src,n,pr,id])=>`<a class=\"lw-piece\" href=\"#product/${id}\"><img src=\"${src}\" alt=\"\" width=\"340\" height=\"270\"><span>${n}</span><span>${pr}</span></a>`).join('')")
rep("setIdea(i){IDEA=i;", "setIdea(i){return;IDEA=i;")
rep("history.replaceState(null,'','?idea='+i);", "")
# phone: tee sits above the headline, never under it
rep("return{gw,gh,cx:ph?W*.56:W*.665,top:ph?H*.17:H*.27}}", "return{gw:ph?Math.min(W*.56,H*.3/ar):gw,gh,cx:ph?W*.56:W*.665,top:ph?H*.165:H*.2}}")
rep("resize();onScroll();kick();", "resize();onScroll();kick();\nwindow.SZNDWall={fit(){if(stage.clientWidth&&(stage.clientWidth!==W||stage.clientHeight!==H)){resize();onScroll()}else kick()}};")
rep("function resize(){\n", "function resize(){if(!stage.clientWidth||!stage.clientHeight)return;\n")
rep("function draw(now){\n", "function draw(now){if(!W||!H||!plaster||!stage.offsetParent)return;if(!(prog>=0&&prog<=1))prog=0;\n")
# ---- no drawn folds on the tee (they read as a pale V and a tab), hanger hook rests on the nail ----
rep("const mkL=(col,lw,off,al)=>{const c=mk(w,h)", "const mkL=(col,lw,off,al)=>{al=0;const c=mk(w,h)")
HOOK = "const hr=gw*.03,hcy=ny+hr-(3.2+Math.max(1.4,gw*.008)/2);"
def hookpath(dx, dy):
    X = lambda e: "(%s%s)*D" % (e, ("%+d" % dx) if dx else "")
    Y = lambda e: "(%s%s)*D" % (e, ("%+d" % dy) if dy else "")
    return ("x.beginPath();x.moveTo(%s,%s);x.lineTo(%s,%s);x.quadraticCurveTo(%s,%s,%s,%s);x.arc(%s,%s,hr*D,Math.PI,Math.PI*2.2);x.stroke();"
            % (X("nx"), Y("hy"), X("nx"), Y("hcy+hr*2.4"), X("nx-hr"), Y("hcy+hr*1.6"), X("nx-hr"), Y("hcy"), X("nx"), Y("hcy")))
rep("x.beginPath();x.moveTo((nx-4)*D,(hy+5)*D);x.lineTo((nx-4)*D,(ny+gw*.05+5)*D);x.arc((nx-4+gw*.022)*D,(ny+gw*.05+5)*D,gw*.022*D,Math.PI,Math.PI*1.9);x.stroke();", hookpath(-4, 5))
rep("const nx=cx,ny=top-gw*.16,hy=top+gw*.03;", "const nx=cx,ny=top-gw*.16,hy=top+gw*.03;" + HOOK)
rep("x.beginPath();x.moveTo(nx*D,(hy)*D);x.lineTo(nx*D,(ny+gw*.05)*D);x.arc((nx+gw*.022)*D,(ny+gw*.05)*D,gw*.022*D,Math.PI,Math.PI*1.9);x.stroke();", hookpath(0, 0))
# ---- the tee hangs ON the hanger: wooden arms stay hidden inside the shirt, only the hook comes out of the collar ----
rep("x.strokeStyle='#9b7653';x.lineWidth=gw*.03*D;x.beginPath();x.moveTo((cx-gw*.31)*D,(hy+gw*.06)*D);x.quadraticCurveTo(cx*D,(hy-gw*.03)*D,(cx+gw*.31)*D,(hy+gw*.06)*D);x.stroke();", "")
rep("x.strokeStyle='rgba(255,240,220,.35)';x.lineWidth=gw*.006*D;x.beginPath();x.moveTo((cx-gw*.29)*D,(hy+gw*.05)*D);x.quadraticCurveTo(cx*D,(hy-gw*.04)*D,(cx+gw*.29)*D,(hy+gw*.05)*D);x.stroke();", "")
rep("x.strokeStyle='#7d756c';x.lineWidth=Math.max(1.4,gw*.008)*D;", "x.strokeStyle='#6f675f';x.lineWidth=Math.max(1.6,gw*.01)*D;")
rep("const nx=cx,ny=top-gw*.16,hy=top+gw*.03;", "const nx=cx,ny=top-gw*.13,hy=top+gw*.035;")
# ---- entrance: the light comes up on the wall (about 2 s, never blocks the page, off for reduced motion) ----
rep("function draw(now){if(!W||!H||!plaster||!stage.offsetParent)return;if(!(prog>=0&&prog<=1))prog=0;\n", "let intro0=0;const introT=n=>{if(RM)return 1;if(!intro0)intro0=n;const t=Math.min(1,Math.max(0,(n-intro0-150-(LW_PRE?1250:0))/1900));return t*t*(3-2*t)};\nfunction draw(now){if(!W||!H||!plaster||!stage.offsetParent)return;if(!(prog>=0&&prog<=1))prog=0;\n")
rep("const d=+p.d.toFixed(2);", "const introK=introT(now);p.ls*=introK;const d=+p.d.toFixed(2);")
rep("sc.globalAlpha=Math.min(.62,.34+p.ls*.33)", "sc.globalAlpha=introK*Math.min(.62,.34+p.ls*.33)")
body = body.replace("{\nconst RM=", "{\nconst LW_SEASON=__SEASON__;\nconst LW_PRE=document.documentElement.classList.contains('pre-on');\nconst RM=", 1)
JS = body

HTML = '''  <section class="lw hero--first" id="lw-year" aria-label="season 01">
    <div class="lw__stage" id="lw-stage">
      <canvas id="lw-wall"></canvas>
      <div class="lw__copy">
        <h1 class="lw__h">Some seasons are <em>long.</em></h1>
        <p class="lw__what">clothes for people with stories. season 01 is out now.</p>
        <a class="lw__cta" href="#shop">Shop season 01 <span aria-hidden="true">&rarr;</span></a>
      </div>
      <nav class="lw__peek" id="lw-peek" aria-label="Four pieces from season 01"></nav>
      <canvas id="lw-shade" class="lw__shade" aria-hidden="true"></canvas>
      <div class="lw__grain" aria-hidden="true"></div><div class="lw__vig" aria-hidden="true"></div>
    </div>
    <div hidden><div id="lw-secret"></div><button id="lw-pin" type="button"></button><div id="lw-tod"></div><input id="lw-vfile" type="file"><p id="lw-verse"><span></span><span></span><span></span><span></span><span></span></p><span id="lw-seasons"><b></b><b></b><b></b><b></b></span><span id="lw-live"></span><p id="lw-say"></p><div id="lw-ideas"></div><span id="lw-holdhint"></span></div>
  </section>'''

CSS = '''
/* Home hero: light on the wall, trimmed (one headline, one line, one link, four pieces) */
.lw { position: relative; height: 340vh; background: #E9E1D3; }
.lw__stage { position: sticky; top: 0; height: 100vh; height: 100svh; min-height: 560px; transform-origin: 50% 40%; overflow: hidden; --pk: clamp(112px, 18svh, 190px); background: #EEE7DB; }
.lw__stage canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.lw__shade { mix-blend-mode: multiply; pointer-events: none; z-index: 3; }
.lw__grain { position: absolute; inset: 0; z-index: 4; pointer-events: none; opacity: .06; background-image: url(img/wall/noise.png); background-size: 80px 80px; }
.lw__vig { position: absolute; inset: 0; z-index: 4; pointer-events: none; background: radial-gradient(120% 90% at 60% 40%, transparent 55%, rgba(60,40,25,.10) 100%); }
.lw__copy { position: absolute; z-index: 5; left: var(--gutter, 32px); bottom: calc(var(--pk) + 105px + clamp(20px, 4vh, 44px)); color: #6E4535; max-width: min(46vw, 640px); }
.lw__h em { font-style: italic; }
.lw__h { font: 400 clamp(3.1rem, 6.6vw, 6.4rem)/.95 'Instrument Serif', 'Times New Roman', Georgia, serif; letter-spacing: -.015em; max-width: 10ch; text-wrap: balance; margin: 0; color: inherit; }
.lw__what { margin: 14px 0 0; font: 500 clamp(.95rem, 1.1vw, 1.05rem)/1.4 var(--font-sans, 'Instrument Sans', sans-serif); color: inherit; }
.lw__cta { display: inline-block; margin-top: 22px; font: 500 12px/1 var(--font-sans, 'Instrument Sans', sans-serif); letter-spacing: .12em; text-transform: uppercase; color: inherit; text-decoration: none; border-bottom: 1px solid currentColor; padding-bottom: 5px; }
.lw__cta:hover { opacity: .7; }
.lw__peek { position: absolute; z-index: 5; right: var(--gutter, 32px); bottom: calc(35px + clamp(16px, 3vh, 30px)); display: flex; justify-content: flex-end; align-items: flex-end; gap: clamp(18px, 2.6vw, 40px); }
.lw-piece { display: flex; flex-direction: column; align-items: center; width: calc(var(--pk) * 1.12); color: #6E4535; text-decoration: none; font: 11px/1.3 var(--font-sans, 'Instrument Sans', sans-serif); letter-spacing: .03em; white-space: nowrap; text-align: center; transition: transform .5s cubic-bezier(.2,.7,.2,1); }
.lw-piece:hover { transform: translateY(-4px); }
.lw-piece img { display: block; width: 100%; height: var(--pk); object-fit: contain; object-position: 50% 100%; margin-bottom: 10px; filter: drop-shadow(-2px 3px 2px rgba(52,34,22,.30)) drop-shadow(-7px 10px 9px rgba(52,34,22,.16)); }
.lw-piece span:last-child { opacity: .65; font-variant-numeric: tabular-nums; margin-top: 2px; }
html:has(.view[data-view="home"]:not([hidden])) .site-header--overlay:not(.is-solid) { color: #6E4535; }
html:has(.view[data-view="home"]:not([hidden])) .site-header--overlay:not(.is-solid) .cart-count { background: #6E4535; color: #F7F4EE; }
@media (prefers-reduced-motion: no-preference) {
  #lw-wall { animation: lwDawn 2.1s ease-out both; }
  .lw__copy > * { animation: lwRise 1.1s cubic-bezier(.2,.7,.2,1) .55s both; }
  .lw__copy > :nth-child(2) { animation-delay: .67s; } .lw__copy > :nth-child(3) { animation-delay: .79s; }
  .lw-piece { animation: lwRise 1s cubic-bezier(.2,.7,.2,1) both; }
  .lw-piece:nth-child(1) { animation-delay: .95s; } .lw-piece:nth-child(2) { animation-delay: 1.05s; } .lw-piece:nth-child(3) { animation-delay: 1.15s; } .lw-piece:nth-child(4) { animation-delay: 1.25s; }
  .lw-piece img { transition: transform .6s cubic-bezier(.2,.7,.2,1); } .lw-piece:hover img { transform: rotate(-1.2deg); }
  .card__media img { transition: transform .9s cubic-bezier(.2,.7,.2,1), opacity .5s; } .card:hover .card__media img { transform: translateY(-4px) scale(1.015); }
}
html.pre-on #lw-wall { animation-delay: 1.25s; }
html.pre-on .lw__copy > * { animation-delay: 1.8s; } html.pre-on .lw__copy > :nth-child(2) { animation-delay: 1.92s; } html.pre-on .lw__copy > :nth-child(3) { animation-delay: 2.04s; }
html.pre-on .lw-piece:nth-child(1) { animation-delay: 2.2s; } html.pre-on .lw-piece:nth-child(2) { animation-delay: 2.3s; } html.pre-on .lw-piece:nth-child(3) { animation-delay: 2.4s; } html.pre-on .lw-piece:nth-child(4) { animation-delay: 2.5s; }
@keyframes lwDawn { from { filter: brightness(.78) saturate(.8); } to { filter: none; } }
@keyframes lwRise { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
@media (max-width: 749px) {
  .lw__stage { --pk: clamp(92px, 13svh, 124px); min-height: 520px; }
  .lw__copy { left: 16px; right: 16px; max-width: none; bottom: calc(var(--pk) + 93px + 22px); }
  .lw__h { font-size: clamp(3rem, 14vw, 4rem); }
  .lw__what { font-size: 14px; margin-top: 10px; max-width: 30ch; }
  .lw__cta { margin-top: 16px; }
  .lw__peek { left: 0; right: 0; justify-content: flex-start; overflow-x: auto; scrollbar-width: none; padding: 0 16px; gap: 14px; bottom: 49px; }
  .lw__peek::-webkit-scrollbar { display: none; }
  .lw-piece { flex: 0 0 calc(var(--pk) * 1.1); font-size: 10px; }
}
'''
