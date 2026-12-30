"""Draws the blinded journey maps for the field service case study as inline SVG."""
def curve(P):
    d=f"M{P[0][0]:.0f} {P[0][1]:.0f}"
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        h=(x1-x0)/2; d+=f"C{x0+h:.0f} {y0:.0f} {x1-h:.0f} {y1:.0f} {x1:.0f} {y1:.0f}"
    return d
def frame(uid,x0,x1,top,bot,base,P):
    d=curve(P); area=d+f"L{P[-1][0]:.0f} {base}L{P[0][0]:.0f} {base}Z"
    return f'''<defs><clipPath id="{uid}u"><rect x="{x0}" y="{top}" width="{x1-x0}" height="{base-top}"/></clipPath><clipPath id="{uid}d"><rect x="{x0}" y="{base}" width="{x1-x0}" height="{bot-base}"/></clipPath></defs>
<rect x="{x0}" y="{top}" width="{x1-x0}" height="{base-top}" fill="#EAF1EC"/><rect x="{x0}" y="{base}" width="{x1-x0}" height="{bot-base}" fill="#F8E9E6"/>
<path d="{area}" fill="#CFE2D6" clip-path="url(#{uid}u)"/><path d="{area}" fill="#F1CFCB" clip-path="url(#{uid}d)"/>
<path d="M{x0} {base}H{x1}" stroke="#C98F8B" stroke-dasharray="4 4"/>
<g clip-path="url(#{uid}u)"><path d="{d}" fill="none" stroke="#2A2526" stroke-width="3"/></g><g clip-path="url(#{uid}d)"><path d="{d}" fill="none" stroke="#8F2B27" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round"/></g>
<g class="mt" font-size="14" fill="#6A5F5F" text-anchor="middle"><text x="62" y="{top+22}">More</text><text x="62" y="{top+40}">positive</text><text x="62" y="{bot-30}">More</text><text x="62" y="{bot-12}">challenging</text></g>
<path d="M62 {top+56}V{bot-54}M57 {top+63}l5-7 5 7M57 {bot-61}l5 7 5-7" stroke="#6A5F5F" fill="none" stroke-width="1.4"/>'''
def dot(x,y,label,good,dx=0,dy=None,anchor="middle"):
    c="#2F6B4C" if good else "#8F2B27"; dy=(-18 if good else 30) if dy is None else dy
    return f'<circle cx="{x}" cy="{y}" r="6.5" fill="{c}"/><text x="{x+dx}" y="{y+dy}" text-anchor="{anchor}" font-size="17" font-weight="700" fill="{c}">{label}</text>'
def day():
    x0,x1,top,bot,base=130,1080,0,318,150; w=(x1-x0)/5; X=lambda f:round(x0+f*w)
    P=[(x0,160),(X(.48),60),(X(1.5),206),(X(2.55),236),(X(3.52),56),(X(4.3),202),(x1-14,44)]
    s=frame("dy",x0,x1,top,bot,base,P)
    s+="".join(f'<path d="M{X(i)} {top}V{bot}" stroke="#fff" stroke-width="2"/>' for i in range(1,5))
    s+=dot(P[1][0],60,"Prepared",1)+dot(P[2][0],206,"Uncertain",0,0,-16)+dot(P[3][0],236,"Stuck",0,0,-16)+dot(P[4][0],56,"Confident",1)+dot(P[5][0],202,"Drained",0,0,-16)+dot(P[6][0],44,"Proud",1,8,-16,"end")
    for px,py,t in((P[2][0],206,"Site wasn’t|expecting the visit"),(P[3][0],236,"Stuck, and no one|free to help"),(P[5][0],202,"Paperwork runs|into the evening")):
        bw=172; bx=min(px-bw/2,x1-bw-4); L=t.split("|")
        s+=f'<path d="M{px} {py+7}V264" stroke="#8F2B27"/><rect x="{bx:.0f}" y="264" width="{bw}" height="46" rx="9" fill="#F6D9D5"/><circle cx="{bx+20:.0f}" cy="287" r="10" fill="#8F2B27"/><text x="{bx+20:.0f}" y="292" text-anchor="middle" font-size="14" font-weight="800" fill="#fff">!</text>'+"".join(f'<text x="{bx+39:.0f}" y="{282+n*17}" font-size="14" font-weight="600" fill="#8F2B27">{l}</text>' for n,l in enumerate(L))
    rows=[("Phases",334,40,["Prepare","Coordinate &amp; travel","Diagnose","Repair &amp; resolve","Document &amp; close out"]),
     ("Key actions",386,54,["Review the ticket|Order parts","Confirm, call ahead|Travel","Run tests|Ask peers","Repair, validate|Update the customer","Debrief|Update records"]),
     ("Works well",452,54,["Past notes show|what to bring","The right contact|is on site","A colleague|answers fast","The customer is|kept in the loop","A clear debrief sets|up the next person"]),
     ("Touchpoints",518,54,["Ticket history|Parts","Scheduler|Site contact","Peers, team chat|Reference tools","Customer|Equipment, parts","Ticketing tool|Laptop"])]
    for i,(lab,y,h,cells) in enumerate(rows):
        s+=f'<text x="0" y="{y+h/2+5:.0f}" font-size="13" font-weight="700" letter-spacing=".8" fill="#B23A35">{lab.upper()}</text>'
        for k,c in enumerate(cells):
            f=["#8F2B27","#FDFCFC","#EAF1EC","#F2EBEA"][i]; tc=["#fff","#2A2526","#2F5A43","#5A4F4F"][i]
            s+=f'<rect x="{X(k)+3}" y="{y}" width="{w-6:.0f}" height="{h}" rx="9" fill="{f}"'+(' stroke="#E6DCDB"' if i==1 else '')+'/>'
            L=c.split("|"); cx=X(k)+w/2
            for n,l in enumerate(L): s+=f'<text x="{cx:.0f}" y="{y+h/2+5+(n-(len(L)-1)/2)*18:.0f}" text-anchor="middle" font-size="{15 if i==0 else 14}" font-weight="{700 if i==0 else 500}" fill="{tc}">{l}</text>'
    return f'<svg class="jmap" viewBox="0 0 1084 576" role="img" aria-label="Day in the life journey map. Five phases: prepare, coordinate and travel, diagnose, repair and resolve, document and close out. Emotion rises when prepared, falls to uncertain and stuck, rises to confident, dips to drained, and ends proud.">{s}</svg>'
def career():
    x0,x1,top,bot,base=130,1080,0,330,150; X=lambda f:round(x0+f*(x1-x0))
    P=[(x0,162),(X(.14),50),(X(.36),236),(X(.56),40),(X(.71),200),(X(.95),42)]
    s=frame("cr",x0,x1,top,bot,base,P)
    for a,b in((110,120),(172,165)):
        s+=f'<path d="{curve([(X(.14),50),(X(.36),a),(X(.56),40),(X(.71),b),(X(.95),42)])}" fill="none" stroke="#B9A5A3" stroke-width="1.6" stroke-dasharray="3 5"/>'
    s+=dot(P[1][0],50,"Excitement",1)+dot(P[2][0],236,"Uncertainty",0)+dot(P[3][0],40,"Optimism",1)+dot(P[4][0],200,"Feeling stuck",0)+dot(P[5][0],42,"Settled",1,0,-16)
    for px,py,l,t in((P[1][0],50,"N","The new hire"),(P[3][0],40,"E","The self-directed expert"),(X(.83),121,"V","The seasoned veteran")):
        bw=len(t)*8.2+30
        s+=f'<path d="M{px} {py+7}V262" stroke="#B23A35"/><circle cx="{px}" cy="268" r="14" fill="#8F2B27"/><text x="{px}" y="273" text-anchor="middle" font-size="14" font-weight="800" fill="#fff">{l}</text><rect x="{px-bw/2:.0f}" y="288" width="{bw:.0f}" height="32" rx="9" fill="#F6D9D5"/><text x="{px}" y="309" text-anchor="middle" font-size="15" font-weight="700" fill="#8F2B27">{t}</text>'
    s+=f'<rect x="{x0}" y="344" width="{x1-x0}" height="44" rx="10" fill="#8F2B27"/><text x="{(x0+x1)/2}" y="371" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">Early career  →  Established  →  Late career</text>'
    return f'<svg class="jmap" viewBox="0 0 1084 392" role="img" aria-label="Career life cycle map. Emotion runs from excitement to uncertainty, up to optimism, down to feeling stuck, and up to settled. Three archetypes sit along it: the new hire, the self-directed expert and the seasoned veteran. Dotted lines show other possible paths.">{s}</svg>'
def mini(n,pains):
    import math
    pts=[(20,70)]+[(20+(i+1)*(400/(n+.4)),(26 if i%2==0 else 104)) for i in range(n)]
    s=f'<rect width="440" height="130" rx="10" fill="#F2EBEA"/><path d="M0 66H440" stroke="#C98F8B" stroke-dasharray="4 4"/><path d="{curve(pts)}" fill="none" stroke="#2A2526" stroke-width="2.5"/>'
    s+="".join(f'<circle cx="{x:.0f}" cy="{y}" r="5" fill="{"#2F6B4C" if y<66 else "#8F2B27"}"/>' for x,y in pts[1:])
    s+="".join(f'<rect x="{12+(k%5)*85}" y="{140+(k//5)*24}" width="76" height="18" rx="5" fill="#F1CFCB"/>' for k in range(pains))
    return f'<svg viewBox="0 0 440 188" aria-hidden="true" style="width:100%;height:auto;display:block">{s}</svg>'
def cover():
    """Home cover: the journey line as a road through hills, with a service van climbing out of the low point."""
    import math
    P=[(-60,450),(230,372),(560,500),(965,352),(1270,430)]
    road=curve(P)
    a,b=P[2],P[3]; t=.54; h=(b[0]-a[0])/2
    q=[a,(a[0]+h,a[1]),(b[0]-h,b[1]),b]; u=1-t
    x=sum(c*p[0] for c,p in zip((u**3,3*u*u*t,3*u*t*t,t**3),q)); y=sum(c*p[1] for c,p in zip((u**3,3*u*u*t,3*u*t*t,t**3),q))
    dx=3*u*u*(q[1][0]-q[0][0])+6*u*t*(q[2][0]-q[1][0])+3*t*t*(q[3][0]-q[2][0]); dy=3*u*u*(q[1][1]-q[0][1])+6*u*t*(q[2][1]-q[1][1])+3*t*t*(q[3][1]-q[2][1])
    ang=math.degrees(math.atan2(dy,dx))
    ic={'doc':'<path d="M-9-12H5l6 6V12H-9ZM5-12v6h6M-4 0H6M-4 6H6"/>','help':'<path d="M-6-5a6 6 0 1 1 8.500 5.400C0 1.500 0 3 0 5M0 10v.5"/>','wrench':'<path d="M5-11a7 7 0 0 0-7 9L-11 7l4 4L2 2a7 7 0 0 0 9-7L6-1 1-6Z"/>','check':'<path d="M-9 0l6 7L10-8"/>'}
    def pin(px,py,label,icon,good,w):
        c="#2F6B4C" if good else "#8F2B27"
        return f'<path d="M{px} {py-10}V{py-66}" stroke="{c}" stroke-width="5"/><circle cx="{px}" cy="{py}" r="12" fill="#fff" stroke="{c}" stroke-width="7"/><g transform="translate({px-w/2:.0f} {py-134})"><rect y="5" width="{w}" height="70" rx="35" fill="#5B1B1A" opacity=".16"/><rect width="{w}" height="70" rx="35" fill="#fff"/><circle cx="36" cy="35" r="25" fill="{c}"/><g transform="translate(36 35)" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round">{ic[icon]}</g><text x="74" y="46" font-size="31" font-weight="700" fill="#2A2526">{label}</text></g>'
    def tree(px,py,k,c): return f'<g transform="translate({px} {py}) scale({k})"><path d="M0 0V-26" stroke="#5B1B1A" stroke-width="7"/><path d="M0-112L30-22H-30Z" fill="{c}" stroke="{c}" stroke-width="10" stroke-linejoin="round"/></g>'
    van=f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang:.1f}) translate(0 -30) scale(1.3)"><path d="M-84-88H22c10 0 17 4 23 12l22 30 13 6c7 3 10 8 10 15V-6H-94V-78c0-6 4-10 10-10Z" fill="#fff"/><path d="M-94-34H90V-6H-94Z" fill="#D9574F"/><path d="M8-76H22c6 0 10 2 14 8l15 24H8Z" fill="#BFD8DF"/><rect x="-78" y="-74" width="68" height="28" rx="6" fill="#F3E4E1"/><g transform="translate(-44 -60) scale(.85)" fill="none" stroke="#8F2B27" stroke-width="4" stroke-linejoin="round">{ic["wrench"]}</g><path d="M-1-76V-10" stroke="#E6DCDB" stroke-width="3"/><path d="M-72-96H0" stroke="#2A2526" stroke-width="5" stroke-linecap="round"/><path d="M-60-96v8M-14-96v8" stroke="#2A2526" stroke-width="4"/><rect x="82" y="-28" width="10" height="11" rx="4" fill="#FFD98A"/>'+"".join(f'<circle cx="{c}" cy="-3" r="19" fill="#2A2526"/><circle cx="{c}" cy="-3" r="8" fill="#E6DCDB"/>' for c in(-55,50))+'</g>'
    return f'''<svg viewBox="0 0 1200 675" preserveAspectRatio="xMidYMid slice" font-family="Work Sans,Helvetica,Arial,sans-serif"><defs><linearGradient id="cvs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBE9DD"/><stop offset="1" stop-color="#F2B9A9"/></linearGradient></defs>
<rect width="1200" height="675" fill="url(#cvs)"/><circle cx="690" cy="150" r="78" fill="#FFF6E9"/>
<path d="M-20 300C120 190 260 215 400 275S700 320 840 215S1080 150 1220 235V700H-20Z" fill="#E99C8E"/>
<path d="M-20 420C140 330 300 380 470 420S780 360 930 300S1130 300 1220 330V700H-20Z" fill="#D9736A"/>
{tree(345,372,.8,"#B9473F")}{tree(388,384,1.05,"#A93A34")}{tree(1150,330,.85,"#B9473F")}
<path d="{road}L1260 720H-60Z" fill="#A8322D"/><path d="{road}L1260 800H-60Z" transform="translate(0 96)" fill="#8F2B27"/>
<path d="{road}" fill="none" stroke="#2A2526" stroke-width="54"/><path d="{road}" fill="none" stroke="#FBE9DD" stroke-width="5" stroke-dasharray="26 22"/>
{tree(70,600,1.1,"#6F1F1C")}{tree(1030,610,1.2,"#6F1F1C")}{tree(1095,632,.95,"#7C2421")}
{van}{pin(230,372,"Prepared","doc",1,222)}{pin(484,490,"Stuck","help",0,178)}{pin(985,353,"Confident","wrench",1,230)}</svg>'''
