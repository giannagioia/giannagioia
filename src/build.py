"""Rebuilds index.html from the page sources. Run from anywhere: python3 src/build.py
Pages edited here: usability, field, nike, beary. Everything else is kept as it is in index.html."""
import re, pathlib, sys
R=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(R)); import maps, art
f=R.parent/'index.html'; s=f.read_text()
PAGES=[('field','Field ethnography','Field Ethnography'),('beary','Beary','Beary'),('usability','Usability testing','Usability Testing'),('nike','Nike','Nike'),('fuelem','Fuel Em','Fuel Em'),('rally','Rally','Rally')]
STY={'usability':('#F6F7F9','#1F2430','#586070','--bg:#F6F7F9;--bg2:#EEF1F6;--ink:#1F2430;--mute:#586070;--acc:#2F55A4;--lab:#2F55A4;--soft:#EAEEF5;--card:#FCFCFD;--line:#D6DBE3;--line2:#A9B1BE;--deep:#1B2640;--slate:#586070;--slatebg:#E7EBF1;--panel:#EAEEF5;--light:#8FA6D6;--tagc:#1F2430'),
'field':('#F8F6F6','#2A2526','#6A5F5F','--bg:#F8F6F6;--bg2:#F2EBEA;--ink:#2A2526;--mute:#6A5F5F;--acc:#B23A35;--lab:#B23A35;--soft:#F8E4E1;--card:#FDFCFC;--line:#E6DCDB;--line2:#C9BFBE;--deep:#8F2B27;--slate:#4F5D73;--slatebg:#E7EBF1;--panel:#F2EBEA;--light:#D9A3A0;--tagc:#2A2526'),
'nike':('#F5F3EE','#1E1C1A','#5A554D','--bg:#F5F3EE;--bg2:#ECE8E0;--ink:#1E1C1A;--mute:#5A554D;--acc:#1E1C1A;--lab:#5A554D;--soft:#EEF7B8;--card:#FBFAF7;--line:#DDD7CC;--line2:#BDB6A9;--deep:#1E1C1A;--slate:#5A554D;--slatebg:#E6E1D7;--panel:#ECE8E0;--light:#A79F91;--tagc:#1E1C1A;--dbg:#1E1C1A'),
'beary':('#F6F6FD','#1C2050','#565B85','--bg:#F6F6FD;--bg2:#ECEDFA;--ink:#1C2050;--mute:#565B85;--acc:#3442A6;--lab:#3442A6;--soft:#E3E6FA;--card:#FFFFFF;--line:#D8DBF1;--line2:#AEB4DE;--deep:#28348C;--slate:#565B85;--slatebg:#E3E6FA;--panel:#ECEDFA;--light:#9AA6E8;--tagc:#1C2050;--dbg:#141945')}
LINKS={'beary':'<p class="plinks"><a href="beary-prototype/index.html?mode=alex" target="_blank" rel="noopener">Try the interactive prototype ↗︎</a></p>'}
def pills(cur): return '<div class="pills">'+''.join(f'<a href="#{i}"'+(' class="on" aria-current="page"' if i==cur else '')+f'>{l}</a>' for i,l,_ in PAGES)+'</div>'
def foot(cur):
    k=[p[0] for p in PAGES].index(cur); a=PAGES[k-1]; b=PAGES[(k+1)%len(PAGES)]
    return f'<nav class="pfoot wrap" aria-label="More projects"><a class="prev" href="#{a[0]}"><span>Previous project</span>{a[2]}</a><a class="next" href="#{b[0]}"><span>Next project</span>{b[2]}</a></nav>'
def article(i):
    body=(R/f'{i}.html').read_text().replace('{{map:day}}',maps.day()).replace('{{map:career}}',maps.career()).replace('{{mini:early}}',maps.mini(10,10)).replace('{{mini:final}}',maps.mini(6,3))
    bg,ink,mute,v=STY[i]
    return f'<article class="view project" data-view="{i}" data-bg="{bg}" data-ink="{ink}" data-mute="{mute}" style="{v}" hidden><nav class="pswitch" aria-label="Projects"><div class="wrap"><a class="back" href="#work">All work</a>{pills(i)}</div></nav><div class="phead wrap">{LINKS.get(i,"")}</div>{body}{foot(i)}</article>'
def find(i):
    a=re.search(rf'<article class="view project" data-view="{i}"',s)
    if not a: return None
    d=0  # pages can hold nested <article> cards, so match the closing tag by depth
    for m in re.finditer(r'<article[ >]|</article>',s[a.start():]):
        d+=-1 if m[0].startswith('</') else 1
        if d==0: return (a.start(), a.start()+m.end())
arts={}
for i,_,_ in PAGES:
    p=find(i)
    if i in STY: arts[i]=article(i)
    else:
        t=s[p[0]:p[1]]; t=re.sub(r'<div class="pills">.*?</div>',lambda m:pills(i),t,count=1,flags=re.S); arts[i]=re.sub(r'<nav class="pfoot.*?</nav>',lambda m:foot(i),t,count=1,flags=re.S)
spans=[p for p in (find(i) for i,_,_ in PAGES) if p]
A,B=min(p[0] for p in spans),max(p[1] for p in spans)
s=s[:A]+''.join(arts[i] for i,_,_ in PAGES)+s[B:]
# home cards
imgs={k:re.sub(r' style="object-position:[^"]*"','',re.search(rf'<a class="(?:hcard|sq|w-sq(?: c-\w+)?)" href="#{k}">.*?(<img .*?>)',s,re.S).group(1)) for k in('rally','fuelem')}
ARW='<span class="cta-arrow" aria-hidden="true"><svg viewBox="0 0 20 20"><path d="M4 10h11M11 5l5 5-5 5"/></svg></span>'
def card(i,kind,cover,h,p): return f'<a class="hcard" href="#{i}"><div class="thumb"><span class="kind {"client" if kind=="Client work" else ""}">{kind}</span>{cover}</div><div class="hrow"><div><h3>{h}</h3><p>{p}</p></div>{ARW}</div></a>'
rate=''.join(f'<span>{n}<i style="--v:{v}"></i></span>' for n,v in(('Value',60),('Ease',86),('Clarity',83),('Trust',54)))
CU=f'<div class="cv u" aria-hidden="true"><img class="scr" src="img/jp-home.webp" alt=""><div class="rate">{rate}</div></div>'
CF='<div class="cv f" aria-hidden="true">'+re.sub(r'<path d="M230 362V306.*?(?=<path d="M484 480)|<path d="M985 343.*?(?=</svg>)','',maps.cover(),flags=re.S).replace('fill="#A8322D"','fill="#D4594E"').replace('translate(0 96)" fill="#8F2B27"','translate(0 96)" fill="#C24338"')+'</div>'
CN='<div class="cv n" aria-hidden="true"><svg viewBox="0 0 1200 675" preserveAspectRatio="xMidYMid slice" font-family="Work Sans,Helvetica,Arial,sans-serif"><g fill="none" stroke="#6B655B" stroke-width="5">'+''.join(f'<path d="M430 {y}C590 {y} 560 372 700 372"/>' for y in(222,372,522))+'</g>'+''.join(f'<g transform="translate(84 {y-54})"><rect width="350" height="108" rx="30" fill="#33302B"/><text x="34" y="66" font-size="34" font-weight="700" fill="#D8F046">{a}</text><text x="132" y="65" font-size="31" fill="#EEEBE4">{b}</text></g>' for y,a,b in((222,'Say','interviews'),(372,'Do','in store'),(522,'Live','diary')))+'<rect x="700" y="222" width="416" height="300" rx="44" fill="#D8F046"/><text font-size="47" font-weight="700" fill="#1E1C1A" letter-spacing="-1"><tspan x="742" y="322">Comfort is</tspan><tspan x="742" y="376">required.</tspan><tspan x="742" y="438" font-weight="500">Expression is</tspan><tspan x="742" y="488" font-weight="500">conditional.</tspan></text></svg></div>'
CN='<div class="cv n" aria-hidden="true"><svg viewBox="0 0 700 560" preserveAspectRatio="xMidYMid slice" font-family="Work Sans,Helvetica,Arial,sans-serif"><g fill="none" stroke="#6B655B" stroke-width="5">'+''.join(f'<path d="M{x} 150C{x} 240 350 210 350 290"/>' for x in(133,350,567))+'</g>'+''.join(f'<g transform="translate({x-92} 76)"><rect width="184" height="82" rx="26" fill="#33302B"/><text x="92" y="53" text-anchor="middle" font-size="35" font-weight="700" fill="#D8F046">{t}</text></g>' for x,t in((133,'Say'),(350,'Do'),(567,'Live')))+'<rect x="110" y="270" width="480" height="180" rx="40" fill="#D8F046"/><text text-anchor="middle" font-size="43" font-weight="700" fill="#1E1C1A" letter-spacing="-1"><tspan x="350" y="350">Comfort is required.</tspan><tspan x="350" y="406" font-weight="500">Expression isn’t.</tspan></text></svg></div>'
CB='<div class="cv b" aria-hidden="true"><img src="img/beary-bear.webp" alt=""></div>'
def pick(k,pos): return re.sub(r'alt="[^"]*"','alt=""',imgs[k]).replace('<img ',f'<img style="object-position:{pos}" ',1)
def square(n,i,name,cover,when,kind,skills,story): return f'<a class="w-sq c-{i}" href="#{i}"><div class="w-sqc">{cover}</div><div class="w-sqp"><div class="w-sqt"><h3><span class="w-no">{n:02d} </span>{name}</h3><span class="w-sk">{kind.split(" · ")[0]}</span></div><div class="w-sqd"><div><p class="sm1">{when}<br>{kind}</p><p class="sm2">{story}</p><p class="sm3">{skills}</p></div></div></div></a>'
SQ=''.join(square(k+1,*r) for k,r in enumerate([
('field','Field ethnography',CF,'Fall 2026','Client work · Bentley UXC','Ride-alongs · Journey mapping · Storyboarding','The part of an engineer’s day nobody sees.'),
('beary','Beary',CB,'Fall 2026','Class project · Immersive and Conversational Design','Conversation design · Usability testing · Building with AI','For people living with a diagnosis nobody explained.'),
('usability','Usability testing',CU,'Fall 2026','Client work · Bentley UXC','Moderation · Interviewing · Synthesis','What people expected, and what got in their way.'),
('nike','Nike',CN,'Fall 2026','Class project · Qualitative Research Methods','Interviews · Observation · Diary study','How a brand can lose relevance without ever being rejected.'),
('fuelem','Fuel Em',pick('fuelem','0% 50%'),'Spring 2026','Class project · Studio 7','Conversational UX · Interaction design','For young female athletes, and how they feel about food.'),
('rally','Rally',pick('rally','0% 50%;transform:scale(1.3);transform-origin:0 52%'),'Spring 2026','Class project · Industrial design thesis','UX design · User interviews · Product strategy','For people who don’t see themselves in gym culture.')]))
COURT='<svg class="court" viewBox="0 0 500 600" aria-hidden="true"><circle cx="250" cy="300" r="240"/><path d="M250 60V540M10 300H490M88 122C190 230 190 370 88 478M412 122C310 230 310 370 412 478"/></svg>'
CLOSE='<section class="hwrap hsec talk" id="talk"><h2>Tell me a story I haven’t heard.</h2><div class="cbtns"><a href="mailto:ggioia@falcon.bentley.edu?subject=Let%27s%20Connect">Email me</a><a href="https://www.linkedin.com/in/gianna-gioia-bentley/" target="_blank" rel="noopener">LinkedIn</a><a href="resume.pdf" target="_blank" rel="noopener">Resume</a></div></section>'
H=(R/'home.html').read_text()
for k,v in {'squares':SQ,'bed':art.BED,'slides':art.SLIDES,'close':CLOSE,'court':COURT,'wall':art.WALL,'bed0':art.BED_BEFORE,'bed1':art.BED_AFTER}.items(): H=H.replace('{{'+k+'}}',v)
home='<!--work-->'+H+'<!--/work-->'
if '<!--work-->' in s: s=re.sub(r'<!--work-->.*?<!--/work-->',lambda m:home,s,count=1,flags=re.S)
else:
    i0=s.index('<div class="wrap"><div class="tabs"'); s=s[:i0]+home+s[s.index('</section>',i0):]
coach=R.parent/'img'/'coach-gi.webp'
BALL='<svg viewBox="0 0 400 400" role="img" aria-label="A basketball"><rect width="400" height="400" fill="#D9742B"/><g fill="none" stroke="#3A2113" stroke-width="7"><path d="M200 0V400M0 200H400M62 0C150 110 150 290 62 400M338 0C250 110 250 290 338 400"/></g></svg>'
intro=(R/'intro.html').read_text().strip().replace('{{coach}}','<img src="img/coach-gi.webp" alt="Gianna coaching high school girls basketball">' if coach.exists() else BALL)
if '<!--intro-->' in s: s=re.sub(r'<!--intro-->.*?<!--/intro-->',lambda m:intro,s,count=1,flags=re.S)
else: s=re.sub(r'<div class="wrap intro">.*?</div>',lambda m:intro,s,count=1,flags=re.S)
FLIP="""  // intro: the photo spins down and lands as Coach Gi, then both stay
  // touch tablets: first tap opens a square, second tap goes to the project
  if(matchMedia('(hover:none) and (min-width:700px)').matches) document.addEventListener('click',function(e){ var q=e.target.closest&&e.target.closest('.w-sq'); document.querySelectorAll('.w-sq.open').forEach(function(x){ if(x!==q) x.classList.remove('open'); }); if(q && !q.classList.contains('open')){ e.preventDefault(); q.classList.add('open'); } },true);
  (function(){ var r=document.getElementById('intro'); if(!r || !r.animate || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var a=r.querySelector('.p1'), z=r.querySelector('.p2'), coin=r.querySelector('.coin'); r.classList.add('wait');
    function land(){ r.classList.remove('wait','fall'); r.classList.add('landed'); }
    function drop(){ var o=r.getBoundingClientRect(), f=a.getBoundingClientRect(), t=z.getBoundingClientRect(); if(!f.width){ land(); return; }
      coin.style.width=coin.style.height=f.width+'px'; r.classList.add('fall');
      var x0=f.left-o.left, y0=f.top-o.top, x1=t.left-o.left, y1=t.top-o.top, k=t.width/f.width, n=[0,.25,.5,.75,1];
      var go=coin.animate(n.map(function(v){ var e=v*v*(3-2*v); return {offset:v, transform:'translate('+(x0+(x1-x0)*e)+'px,'+(y0+(y1-y0)*Math.pow(v,1.5))+'px) perspective(1400px) rotateX('+(-2160*v)+'deg) scale('+(1+(k-1)*v)+')'}; }),{duration:1900,easing:'cubic-bezier(.35,0,.25,1)',fill:'forwards'});
      // one photo at a time: it starts as Gianna and changes to Coach Gi once, edge-on, halfway down
      coin.querySelectorAll('span').forEach(function(c,i){ var g=i<2?1:0; c.animate([{offset:0,opacity:g},{offset:.5415,opacity:g},{offset:.5418,opacity:1-g},{offset:1,opacity:1-g}],{duration:1900,easing:'cubic-bezier(.35,0,.25,1)',fill:'forwards'}); });
      go.onfinish=function(){ land(); go.cancel(); }; go.oncancel=land; }
    var io=new IntersectionObserver(function(es){ if(!es[0].isIntersecting) return; io.disconnect(); var im=r.querySelectorAll('.dp img'), w=Promise.all([].map.call(im,function(i){ return i.decode?i.decode().catch(function(){}):0; })); Promise.race([w,new Promise(function(q){ setTimeout(q,2500); })]).then(function(){ setTimeout(drop,650); }); },{threshold:.2});
    io.observe(a); })();
"""
def shell(t):
    t=re.sub(r'  // intro: .*?(?=  // tabs\n)','',t,count=1,flags=re.S); t=t.replace("  // tabs\n",FLIP+"  // tabs\n",1)
    css=(R/'additions.css').read_text()
    if '/* Added Dec 2026' in t: t=re.sub(r'\n/\* Added Dec 2026.*?(?=</style>)',lambda m:css,t,count=1,flags=re.S)
    else: k=t.index('</style>',t.index('.sr-only{position')); t=t[:k]+css+t[k:]
    menu='<div class="dropmenu" aria-label="Work">\n          <a href="#projects">Selected Work</a>\n          <span class="dsep" role="separator"></span>\n'+''.join(f'          <a href="#{i}">{l}</a>\n' for i,l,_ in PAGES[:2])+''.join(f'          <a href="#{i}">{l}</a>\n' for i,l,_ in PAGES[2:])+'          <span class="dsep" role="separator"></span>\n          <a href="#process">How I Think</a>\n          <a href="#questions">What I’m Curious About</a>\n          <a href="#beyond">Beyond the Screen</a>\n'+'        </div>'
    t=re.sub(r'<div class="dropmenu".*?</div>',lambda m:menu,t,count=1,flags=re.S)
    t=re.sub(r"var tb=document.*?if\(tb\) tb\.click\(\);\s*var tl=document\.querySelector\('\.tabs'\);","var tl=document.getElementById((h==='client-work' || h==='in-progress')?'sec-client':'sec-class');",t,count=1,flags=re.S)
    t=re.sub(r"if\(h==='client-work'[^{]*\{","if(/^(projects|story|questions|process|beyond|aboutme|client-work|class-projects|in-progress|past-projects)$/.test(h)){",t,count=1)
    t=re.sub(r"var tl=document\.getElementById\(.*?\);(?= if\(tl\))","var tl=document.getElementById(/^(story|questions|process|beyond|aboutme)$/.test(h)?h:'projects');",t,count=1)
    t=re.sub(r"usability:'[^']*'","usability:'Software Usability Testing · Gianna Gioia'",t)
    if "beary:'Beary" not in t: t=t.replace("fuelem:'Fuel Em ·","beary:'Beary · Gianna Gioia', nike:'Nike · Gianna Gioia', fuelem:'Fuel Em ·",1)
    t=t.replace("if(h==='in-progress' || h==='past-projects'){","if(h==='client-work' || h==='class-projects' || h==='in-progress' || h==='past-projects'){").replace("h==='in-progress'?'tab-now':'tab-past'","(h==='client-work' || h==='in-progress')?'tab-now':'tab-past'")
    if 'data-src' not in t.split('<script>')[-1]: t=t.replace("      current = name;\n","      current = name;\n      document.querySelectorAll('video').forEach(function(x){ x.pause(); });\n      if(name==='beary') document.querySelectorAll('iframe[data-src]').forEach(function(x){ x.src=x.getAttribute('data-src'); x.removeAttribute('data-src'); });\n",1)
    return t
for i,_,_ in PAGES:
    s=re.sub(rf'(data-view="{i}".*?<a class="back" href=")#[a-z-]+',lambda m:m.group(1)+'#projects',s,count=1,flags=re.S)
s=shell(s); f.write_text(s)
g=R/'shell.html'; g.write_text(shell(g.read_text())); print('built',len(s))
