# Site intro: the mark grows like rings on the wall colour, then opens into the page. Once per visit, tap to skip, off for reduced motion.
HEAD = """<script>(function(){try{if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;var k='szndIntro';try{if(sessionStorage.getItem(k)==='1')return;sessionStorage.setItem(k,'1')}catch(e){}document.documentElement.classList.add('pre-on')}catch(e){}})();</script>
"""
BODY = """<div class="pre" data-pre aria-hidden="true"><span class="pre__mark"></span></div>
<script>(function(){var p=document.querySelector('[data-pre]');if(!p)return;var done=function(){p.classList.add('is-done')};if(!document.documentElement.classList.contains('pre-on')){done();return}p.addEventListener('pointerdown',done);document.addEventListener('keydown',done,{once:true});setTimeout(done,2100)})();</script>
"""
CSS = """
/* Site intro */
.pre { display: none; }
html.pre-on .pre { display: grid; place-items: center; position: fixed; inset: 0; z-index: 999; background: #E4D8C6; cursor: pointer; animation: preOut .75s cubic-bezier(.4,0,.2,1) 1.25s both; }
html.pre-on .pre.is-done { display: none; }
.pre__mark { width: clamp(72px, 9vw, 112px); aspect-ratio: var(--mark-ar, 1); background: #6E4535; -webkit-mask: var(--brand-mark) center / contain no-repeat; mask: var(--brand-mark) center / contain no-repeat; animation: preGrow 1.15s cubic-bezier(.3,.6,.2,1) .1s both, preLift .75s cubic-bezier(.4,0,.2,1) 1.25s both; }
@keyframes preGrow { from { clip-path: circle(0% at 50% 50%); opacity: .4; } to { clip-path: circle(75% at 50% 50%); opacity: 1; } }
@keyframes preLift { to { transform: scale(1.5); opacity: 0; } }
@keyframes preOut { to { opacity: 0; visibility: hidden; } }
"""
