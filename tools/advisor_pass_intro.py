# Site intro "Blinds": a venetian blind in front of the wall. Head rail, ladder cords, slats with a lit top edge.
# The slats tilt open, striped light falls on the wall, then the blind is pulled up and the slats stack under the rail.
# Once per visit, tap or key to skip, off for reduced motion.
N = 18
HEAD = """<script>(function(){try{if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;var k='szndIntro';try{if(sessionStorage.getItem(k)==='1')return;sessionStorage.setItem(k,'1')}catch(e){}document.documentElement.classList.add('pre-on')}catch(e){}})();</script>
"""
BODY = ('<div class="pre" data-pre aria-hidden="true" style="--n:%d"><div class="pre__dark"></div><div class="pre__stripes"></div><div class="pre__blind">' % N
        + ''.join('<b style="--i:%d"><i></i></b>' % i for i in range(N))
        + '<span class="pre__cord pre__cord--l"></span><span class="pre__cord pre__cord--r"></span><span class="pre__pull"></span><div class="pre__rail"></div></div></div>' + """
<script>(function(){var p=document.querySelector('[data-pre]');if(!p)return;var done=function(){p.classList.add('is-done')};if(!document.documentElement.classList.contains('pre-on')){done();return}p.addEventListener('pointerdown',done);document.addEventListener('keydown',done,{once:true});setTimeout(done,3000)})();</script>
""")
CSS = """
/* Site intro: venetian blind */
.pre { display: none; }
html.pre-on .pre { display: block; position: fixed; inset: 0; z-index: 999; cursor: pointer; overflow: hidden; --rail: 30px; --pitch: calc((100vh - var(--rail)) / var(--n)); }
html.pre-on .pre.is-done { display: none; }
.pre__dark { position: absolute; inset: 0; background: #17110d; animation: preDark 1.15s ease-in-out .45s both; }
.pre__stripes { position: absolute; inset: -20% -20%; opacity: 0; transform: rotate(-7deg); filter: blur(5px); mix-blend-mode: multiply;
  background: repeating-linear-gradient(180deg, rgba(60,40,26,.62) 0, rgba(60,40,26,.62) calc(var(--pitch) * .42), rgba(60,40,26,0) calc(var(--pitch) * .5), rgba(60,40,26,0) calc(var(--pitch) * .92), rgba(60,40,26,.62) var(--pitch));
  animation: preStripes 2.1s ease-in-out .55s both; }
.pre__blind { position: absolute; inset: 0; animation: preAway .6s cubic-bezier(.6,0,.4,1) 2.25s both; }
.pre__rail { position: absolute; left: 0; right: 0; top: 0; height: var(--rail); background: linear-gradient(180deg, #5a4435 0%, #3b2b21 45%, #241912 100%); box-shadow: inset 0 1px 0 rgba(255,235,205,.35), 0 6px 14px rgba(0,0,0,.45); z-index: 3; }
.pre__blind b { position: absolute; left: 0; right: 0; top: calc(var(--rail) + var(--i) * var(--pitch)); height: var(--pitch); display: flex; align-items: center; animation: preStack .95s cubic-bezier(.55,0,.25,1) 1.4s both; z-index: 1; }
.pre__blind b i { display: block; width: 100%; height: calc(100% + 1px); border-radius: 2px / 40%; background: linear-gradient(180deg, #7a5f4c 0, #58412f 9%, #3e2d22 55%, #241912 100%); box-shadow: inset 0 2px 0 rgba(255,232,196,.5), inset 0 -3px 4px rgba(0,0,0,.45), 0 5px 8px rgba(0,0,0,.4); animation: preTilt .95s cubic-bezier(.6,0,.2,1) both; animation-delay: calc(.45s + var(--i) * .012s); }
.pre__cord { position: absolute; top: 0; bottom: 0; width: 3px; z-index: 2; background: linear-gradient(90deg, #cbb89c, #f1e4cc 45%, #a8947a); box-shadow: 2px 0 3px rgba(0,0,0,.35); transform-origin: 50% 0; animation: preCord .95s cubic-bezier(.55,0,.25,1) 1.4s both; }
.pre__cord--l { left: 18%; } .pre__cord--r { right: 18%; }
.pre__pull { position: absolute; top: 0; right: 7%; width: 2px; height: 46vh; z-index: 2; background: #e6d8bf; box-shadow: 2px 0 3px rgba(0,0,0,.3); transform-origin: 50% 0; animation: prePull .95s cubic-bezier(.55,0,.25,1) 1.4s both; }
.pre__pull::after { content: ""; position: absolute; left: -4px; bottom: -22px; width: 10px; height: 24px; border-radius: 4px 4px 6px 6px; background: linear-gradient(90deg, #6b5240, #3b2b21); }
@keyframes preTilt { to { height: 17%; box-shadow: inset 0 2px 0 rgba(255,232,196,.85), inset 0 -2px 2px rgba(0,0,0,.4), 0 3px 5px rgba(0,0,0,.28); } }
@keyframes preStack { to { transform: translateY(calc(var(--i) * (4px - var(--pitch)) - var(--pitch) * .38)); } }
@keyframes preCord { to { transform: scaleY(.1); } }
@keyframes prePull { to { transform: scaleY(1.9); } }
@keyframes preDark { to { opacity: 0; } }
@keyframes preStripes { 0% { opacity: 0; } 35% { opacity: .9; } 65% { opacity: .8; } 100% { opacity: 0; } }
@keyframes preAway { to { transform: translateY(-105vh); } }
"""
