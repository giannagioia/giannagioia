"""Rebuilds index.html from the page sources. Run from anywhere: python3 src/build.py
Pages edited here: usability, field, nike, beary. Everything else is kept as it is in index.html."""
import re, pathlib, sys
R=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(R)); import maps
f=R.parent/'index.html'; s=f.read_text()
PAGES=[('usability','Usability testing','Software Usability Testing'),('field','Field ethnography','Field Service Ethnography'),('beary','Beary','Beary'),('nike','Nike','Nike'),('rally','Rally','Rally'),('fuelem','Fuel Em','Fuel Em')]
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
    return (a.start(), s.index('</article>',a.start())+10) if a else None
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
imgs={k:re.search(rf'<a class="card" href="#{k}">.*?(<img .*?>)',s,re.S).group(1) for k in('rally','fuelem')}
ARW='<span class="cta">View case study<span class="cta-arrow" aria-hidden="true"><svg viewBox="0 0 20 20"><path d="M4 10h11M11 5l5 5-5 5"/></svg></span></span>'
def tc(bg,ink,ac,mu,e,t,d): return f'<div class="tcover" style="background:{bg};color:{ink}"><p class="te" style="color:{ac}">{e}</p><p class="tt">{t}</p><p class="ts" style="color:{mu};border-color:{ac}">{d}</p></div>'
def card(i,kind,cover,h,meta,p,when): return f'<a class="card" href="#{i}"><div class="thumb">{cover}</div><div class="cap"><span class="kind {"client" if kind=="Client work" else ""}">{kind}</span><h3>{h}</h3><p class="meta">{meta}</p><p>{p}</p><p class="when">{when}</p>{ARW}</div></a>'
client=card('usability','Client work',tc('#F6F7F9','#1F2430','#2F55A4','#586070','Usability testing · Bentley UXC','Do people see the value, and do they trust it?','The full process, shown on a stand-in product.'),'Software Usability Testing','Moderated research · Qualitative synthesis · Client communication','From recruiting script to findings readout, blinded to protect the client.','Client research · Bentley UXC · Fall 2026')+card('field','Client work',tc('#F8F6F6','#2A2526','#B23A35','#6A5F5F','Field service ethnography · Bentley UXC','Understanding the work behind the work','Seven ride-alongs, turned into two journey maps.'),'Field Service Ethnography','Contextual inquiry · Ride-alongs · Journey mapping','Mapping one service call and one whole career, blinded to protect the client.','Client research · Bentley UXC · Fall 2026')
klass=card('beary','Class project','<img src="img/beary-poster.webp" alt="Meet Beary: a small white bear in a blue hat on a night sky background">','Beary','Conversational AI · Usability testing · Built with Claude','A companion that helps people living with bipolar disorder see their patterns and prepare for a visit.','Class project · HF 764 · Fall 2026')+card('nike','Class project',tc('#1E1C1A','#F5F3EE','#D8F046','#CFC9BE','Qualitative research · AI workflow','What makes clothing feel relevant?','And where does AI belong in finding out?'),'Nike','Interviews · Observation · Diary study · Prompting','Three qualitative methods on one brief, with the real prompts I used along the way.','Class project · HF 780 · Fall 2026')+card('rally','Class project',imgs['rally'],'Rally','User interviews · Competitive analysis · Product strategy','Exploring how routines, social support, and everyday movement shape activity, then translating the findings into a testable product concept.','Senior thesis · Jan – May 2026')+card('fuelem','Class project',imgs['fuelem'],'Fuel Em','Conversational UX · Exploratory feedback · AI interaction design','Designing a conversational assistant to support everyday fueling decisions, with attention to tone, trust, and appropriate boundaries.','Studio 7 · Jan – Apr 2026')
i0=s.index('<div class="tabs" role="tablist"'); i1=s.index('</div></section>',i0)
s=s[:i0]+f'<div class="tabs" role="tablist" aria-label="Projects"><button role="tab" id="tab-now" aria-selected="true" aria-controls="panel-now">Client work</button><button role="tab" id="tab-past" aria-selected="false" aria-controls="panel-past" tabindex="-1">Class projects</button></div><div class="grid" role="tabpanel" id="panel-now" aria-labelledby="tab-now">{client}</div><div class="grid" role="tabpanel" id="panel-past" aria-labelledby="tab-past" hidden>{klass}</div>'+s[i1:]
coach=R.parent/'img'/'coach-gi.webp'
BALL='<svg viewBox="0 0 400 400" role="img" aria-label="A basketball"><rect width="400" height="400" fill="#D9742B"/><g fill="none" stroke="#3A2113" stroke-width="7"><path d="M200 0V400M0 200H400M62 0C150 110 150 290 62 400M338 0C250 110 250 290 338 400"/></g></svg>'
intro=(R/'intro.html').read_text().strip().replace('{{coach}}','<img src="img/coach-gi.webp" alt="Gianna coaching high school girls basketball">' if coach.exists() else BALL)
if '<!--intro-->' in s: s=re.sub(r'<!--intro-->.*?<!--/intro-->',lambda m:intro,s,count=1,flags=re.S)
else: s=re.sub(r'<div class="wrap intro">.*?</div>',lambda m:intro,s,count=1,flags=re.S)
FLIP="""  // intro: scrolling spins the photo from Gianna to Coach Gi
  (function(){ var r=document.getElementById('intro'); if(!r) return; var st=r.querySelector('.fi-stage'), spin=r.querySelector('.fi-in'), sides=r.querySelectorAll('.fi-side'), still=matchMedia('(prefers-reduced-motion: reduce)'), q=0;
    function draw(){ q=0; var room=r.offsetHeight-st.offsetHeight; if(room<=0) return;
      var p=Math.min(1,Math.max(0,(20-r.getBoundingClientRect().top)/room)), k=Math.min(1,Math.max(0,(p-.15)/.5)), e=k*k*(3-2*k), on=k>.5;
      spin.style.transform='rotateY('+(still.matches?(on?180:0):e*180)+'deg)';
      sides.forEach(function(x){ x.inert=(x.getAttribute('data-side')==='back')!==on; }); }
    function ask(){ if(!q) q=requestAnimationFrame(draw); }
    window.addEventListener('scroll',ask,{passive:true}); window.addEventListener('resize',ask); draw(); })();
"""
def shell(t):
    t=re.sub(r'  // intro: .*?(?=  // tabs\n)','',t,count=1,flags=re.S); t=t.replace("  // tabs\n",FLIP+"  // tabs\n",1)
    css=(R/'additions.css').read_text()
    if '/* Added Dec 2026' in t: t=re.sub(r'\n/\* Added Dec 2026.*?(?=</style>)',lambda m:css,t,count=1,flags=re.S)
    else: k=t.index('</style>',t.index('.sr-only{position')); t=t[:k]+css+t[k:]
    menu='<div class="dropmenu" aria-label="Work sections">\n          <a href="#client-work">Client work</a>\n'+''.join(f'          <a href="#{i}">{l}</a>\n' for i,l,_ in PAGES[:2])+'          <span class="dsep" role="separator"></span>\n          <a href="#class-projects">Class projects</a>\n'+''.join(f'          <a href="#{i}">{l}</a>\n' for i,l,_ in PAGES[2:])+'        </div>'
    t=re.sub(r'<div class="dropmenu".*?</div>',lambda m:menu,t,count=1,flags=re.S)
    t=re.sub(r"usability:'[^']*'","usability:'Software Usability Testing · Gianna Gioia'",t)
    if "beary:'Beary" not in t: t=t.replace("fuelem:'Fuel Em ·","beary:'Beary · Gianna Gioia', nike:'Nike · Gianna Gioia', fuelem:'Fuel Em ·",1)
    t=t.replace("if(h==='in-progress' || h==='past-projects'){","if(h==='client-work' || h==='class-projects' || h==='in-progress' || h==='past-projects'){").replace("h==='in-progress'?'tab-now':'tab-past'","(h==='client-work' || h==='in-progress')?'tab-now':'tab-past'")
    if 'data-src' not in t.split('<script>')[-1]: t=t.replace("      current = name;\n","      current = name;\n      document.querySelectorAll('video').forEach(function(x){ x.pause(); });\n      if(name==='beary') document.querySelectorAll('iframe[data-src]').forEach(function(x){ x.src=x.getAttribute('data-src'); x.removeAttribute('data-src'); });\n",1)
    return t
for i,_,_ in PAGES:
    s=re.sub(rf'(data-view="{i}".*?<a class="back" href=")#[a-z-]+',lambda m:m.group(1)+('#client-work' if i in('usability','field') else '#class-projects'),s,count=1,flags=re.S)
s=shell(s); f.write_text(s)
g=R/'shell.html'; g.write_text(shell(g.read_text())); print('built',len(s))
