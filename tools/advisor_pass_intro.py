# Site intro "Blinds": a dark window blind; the slats tilt open, light comes through in stripes, the blind lifts and the hero wall is lit.
# Once per visit, tap or key to skip, off for reduced motion.
N = 14
HEAD = """<script>(function(){try{if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;var k='szndIntro';try{if(sessionStorage.getItem(k)==='1')return;sessionStorage.setItem(k,'1')}catch(e){}document.documentElement.classList.add('pre-on')}catch(e){}})();</script>
"""
BODY = '<div class="pre" data-pre aria-hidden="true"><div class="pre__blind">' + ''.join('<i style="--i:%d"></i>' % i for i in range(N)) + """</div></div>
<script>(function(){var p=document.querySelector('[data-pre]');if(!p)return;var done=function(){p.classList.add('is-done')};if(!document.documentElement.classList.contains('pre-on')){done();return}p.addEventListener('pointerdown',done);document.addEventListener('keydown',done,{once:true});setTimeout(done,2700)})();</script>
"""
CSS = """
/* Site intro: blinds */
.pre { display: none; }
html.pre-on .pre { display: block; position: fixed; inset: 0; z-index: 999; cursor: pointer; overflow: hidden; }
html.pre-on .pre.is-done { display: none; }
.pre__blind { position: absolute; inset: 0; display: flex; flex-direction: column; perspective: 1400px; animation: preLift .8s cubic-bezier(.7,0,.25,1) 1.75s both; }
.pre__blind::before { content: ""; position: absolute; inset: 0; z-index: -1; background: #EFE3CC; animation: preGlow 1.3s ease .35s both; }
.pre__blind i { flex: 1; display: block; margin-bottom: -1px; background: linear-gradient(180deg, #4a382c 0%, #33261d 55%, #241a14 100%); box-shadow: inset 0 1px 0 rgba(255,236,205,.18), 0 2px 5px rgba(0,0,0,.35); transform-origin: 50% 50%; backface-visibility: hidden; animation: preSlat 1.05s cubic-bezier(.65,0,.2,1) both; animation-delay: calc(.4s + var(--i) * .035s); }
@keyframes preSlat { 0% { transform: rotateX(0deg); } 100% { transform: rotateX(79deg); background-color: #6b5444; } }
@keyframes preGlow { from { opacity: 1; } to { opacity: 0; } }
@keyframes preLift { to { transform: translateY(-104%); } }
"""
