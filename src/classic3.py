"""Icons redrawn from the KDE 3 originals (2026-12-22): KAlarm's alarm clock, the Tips light bulb, the password key,
Go To's footprints, the System category's gears, KNotes' pad and pen, the Perl clam and the TeX lion; and Blur, Ellipse,
Rectangle and Contrast, which were too flat for the set. Runs last in the build and replaces the earlier drawings.

ktouch() is here but not built: KTouch belongs to the optional KDE Apps set. Its hand needs a future revision (see
docs/ROADMAP.md).
"""
import math
import os
import random
from gen import Icon, INK, LW, circle, rrect
from filetypes import page, e_label, e_perf

GOLD = [(0, "#fff3b0"), (.35, "#fcd44c"), (.7, "#e09a14"), (1, "#8a4c04")]
CR = [(0, '#6b4204'), (0.2, '#cf8c10'), (0.46, '#ffe07c'), (0.64, '#f8b020'), (1, '#7a4a04')]          # one rib of the clam, across its width


def P(cx, cy, r, a):
    """The point r from (cx, cy) at a degrees clockwise from twelve o'clock."""
    return (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))


def rot(p, a, cx=0, cy=0):
    a = math.radians(a); x, y = p[0] - cx, p[1] - cy
    return cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)


def _interp(x, xs, ys):
    for i in range(len(xs) - 1):
        if x <= xs[i + 1]:
            return ys[i] + (ys[i + 1] - ys[i]) * max(0, x - xs[i]) / (xs[i + 1] - xs[i])
    return ys[-1]


def fit(fn, k, dx, dy):
    def f(ic):
        ic.add(f'<g transform="translate({dx},{dy}) scale({k})">'); fn(ic); ic.add("</g>")
    return f


def alarm(ic):
    cx,cy=31,34.6; br=[(0,"#ffdca0"),(.4,"#eda84c"),(1,"#8c5414")]
    feet="M17,52L11.4,60.6H20.6L25,55.6ZM45,52L50.6,60.6H41.4L37,55.6Z"
    ic.shadow(circle(cx,cy,23.2),2.6,2.2); ic.shadow(feet,2.4,1.6)
    ic.path(feet,ic.lg(br),INK,LW)
    for s in (-1,1):
        x,y=cx+s*18.6,10; b=f'transform="rotate({s*42} {x} {y})"'
        ic.add(f'<path d="M{cx+s*12},15.6L{x},{y}" stroke="{INK}" stroke-width="3"/>')
        for k in (3,2,1): ic.path(rrect(x-8.2+k*.7,y-4.8+k*.6,16.4,9.6,4.6),"#000",None,0,f' fill-opacity=".14" {b}')
        ic.path(rrect(x-8.2,y-4.8,16.4,9.6,4.6),ic.lg(br),INK,LW," "+b)
        ic.path(rrect(x-5.6,y-3.2,10.6,2.2,1.1),"#fff",None,0,f' fill-opacity=".5" {b}')
    ic.path(circle(cx,cy,23.2),ic.lg(br,0,0,1,1),INK,LW)
    ic.path(circle(cx,cy,18.2),ic.lg([(0,"#ffffff"),(.5,"#f2f2f4"),(1,"#b4b8c0")],0,0,1,1),"#6a3c0c",1.1)
    t="".join("M%.1f,%.1fL%.1f,%.1f"%(P(cx,cy,16,a)+P(cx,cy,12.4 if a%90==0 else 13.8,a)) for a in range(0,360,30))
    ic.add(f'<path d="{t}" stroke="#6c7078" stroke-width="1.5"/>')
    ic.add(f'<path d="M{cx},{cy-12.4}V{cy}L{cx-5.4},{cy+7.8}" fill="none" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/>')
    ic.add(f'<path d="M12.6,26.6A20.4,20.4 0 0 1 24,15.6" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="1.5" stroke-linecap="round"/>')


def bulbf(fil):
    def f(ic):
        ang=11; T=f'transform="rotate({ang} 32 32)"'
        g="M32,2.8C42.6,2.8 50.4,10.6 50.4,20.4C50.4,27 47,31.2 43.8,35.2C41.4,38.2 40.2,40.6 39.8,44H24.2C23.8,40.6 22.6,38.2 20.2,35.2C17,31.2 13.6,27 13.6,20.4C13.6,10.6 21.4,2.8 32,2.8Z"
        s="M24.2,43.4H39.8Q41.6,45 39.8,46.7Q41.6,48.4 39.8,50.1Q41.4,51.8 39.4,53.5L36.4,58.2Q35.6,60.4 32,60.4Q28.4,60.4 27.6,58.2L24.6,53.5Q22.6,51.8 24.2,50.1Q22.4,48.4 24.2,46.7Q22.4,45 24.2,43.4Z"
        for k in (3,2,1):
            for d in (g,s): ic.add(f'<path d="{d}" fill="#000" fill-opacity=".14" transform="translate({k*.9} {k*.75}) rotate({ang} 32 32)"/>')
        ic.path(s,ic.lg([(0,"#80786c"),(.28,"#fffaf0"),(.62,"#beb6aa"),(1,"#554f47")],0,0,1,0),INK,LW," "+T)
        ic.add(f'<path d="M24.4,46.9L39.6,46M24.4,50.3L39.6,49.4M25.2,53.7L39,52.8" stroke="#4c463e" stroke-width="1.2" stroke-linecap="round" {T}/>')
        ic.path("M26.4,56.2H37.6L36.4,58.2Q35.6,60.4 32,60.4Q28.4,60.4 27.6,58.2Z",INK,None,0," "+T)
        ic.path(g,ic.rg([(0,"#ffffff"),(.3,"#fafbfb"),(.7,"#d6d9dd"),(1,"#959ba3")],.33,.3,.76),INK,LW," "+T)
        if fil: ic.add(f'<path d="M29.4,43.4V37L26.6,25.6L29.3,28.4L32,25L34.7,28.4L37.4,25.6L34.6,37V43.4" fill="none" stroke="#c87808" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" {T}/>')
        ic.add(f'<path d="M18.4,19.6Q18.8,10 28.6,7.6Q31,7.6 29.4,9.8Q23.6,12.6 22.4,19.6Q20.4,23 18.4,19.6Z" fill="#fff" {T}/>')
        ic.add(f'<path d="M46.8,22.4Q46,27.4 42.4,31.6" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="1.6" stroke-linecap="round" {T}/>')
    return f


def smooth(pts,first=True):
    d="M%.2f,%.2f"%pts[0] if first else ""; n=len(pts)
    for i in range(n-1):
        p0,p1,p2,p3=pts[max(i-1,0)],pts[i],pts[i+1],pts[min(i+2,n-1)]
        d+="C%.2f,%.2f %.2f,%.2f %.2f,%.2f"%(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1])
    return d


def poly(p): return "M"+"L".join("%.2f,%.2f"%q for q in p)+"Z"


def ellp(cx,cy,rx,ry,a):
    pt=lambda t:rot((cx+rx*math.cos(t),cy+ry*math.sin(t)),a,cx,cy); k=4/3*math.tan(math.pi/8); d=""
    for i in range(4):
        t=i*math.pi/2; c,s=math.cos(t),math.sin(t); c2,s2=math.cos(t+math.pi/2),math.sin(t+math.pi/2)
        q=[rot((cx+rx*u,cy+ry*v),a,cx,cy) for u,v in ((c,s),(c-k*s,s+k*c),(c2+k*s2,s2-k*c2),(c2,s2))]
        d+=("M%.2f,%.2f"%q[0] if not i else "")+"C%.2f,%.2f %.2f,%.2f %.2f,%.2f"%(q[1]+q[2]+q[3])
    return d+"Z"


hexc=lambda c:tuple(int(c[i:i+2],16) for i in (1,3,5))
def blend(stops,t):
    for (a,ca),(b,cb) in zip(stops,stops[1:]):
        if t<=b: k=(t-a)/(b-a); return "#%02x%02x%02x"%tuple(round(x+(y-x)*k) for x,y in zip(hexc(ca),hexc(cb)))
    return stops[-1][1]
# The bow's three ovals, fitted to the outline traced from 48x48/apps/password.png: centre, half-width, half-height.
# All three lean alike.
LEAN=-11.2
OUTER,INNER,GAP=(50.2,39.15,10.5,17.8),(48.6,40.4,4.4,10.1),(49.95,39.3,2.25,7.8)
def key(outline=INK):
    """The password key, traced over KDE 3's: same proportions and shading, with square-cut notches."""
    def f(ic):
        u=(.871,.491); n=(-u[1],u[0]); sw=2.95; q=lambda p,w,t=0:(p[0]+n[0]*w+u[0]*t,p[1]+n[1]*w+u[1]*t)
        a,b=(6.6,17.2),(40.5,36.4)
        A1,A2,B1,B2=q(a,-sw),q(a,sw),q(b,-sw),q(b,sw); c1,c2=q(a,-sw-.1,-3.4),q(a,sw,-3.6)
        shaft="M%.2f,%.2fL%.2f,%.2fL%.2f,%.2fL%.2f,%.2fC%.2f,%.2f %.2f,%.2f %.2f,%.2fZ"%(A1+B1+B2+A2+c2+c1+A1)
        k=.53; y=lambda x,y0:y0+(x-4.8)*k
        fr=[(4.8,18.4),(4.8,30.8),(6.9,y(6.9,30.8)),(6.9,26.4),(9.3,27.7),(9.3,y(9.3,31.2)),(11.9,y(11.9,31.2)),(11.9,29),(14.1,30.2),(14.1,y(14.1,31.4)),(16.5,y(16.5,31.4)),(16.5,23)]
        dv=(1.7,.35); mv=lambda p:(p[0]+dv[0],p[1]+dv[1])
        cop=[[mv(p) for p in fr]]+[[p,r,mv(r),mv(p)] for p,r in zip(fr,fr[1:]+fr[:1])]      # the back, and a side for every edge
        ro=ellp(*OUTER,LEAN); gp=ellp(*GAP,LEAN)
        for d,e in ((poly(cop[0]),False),(shaft,False)): ic.shadow(d,2.2,1.9,evenodd=e)
        ic.shadow(ro+gp,2.2,1.9,evenodd=True)
        # one outline round the whole key, everything else painted inside it
        bits="".join(f'<path d="{poly(c)}"/>' for c in cop)
        ic.add(f'<g fill="{outline}" stroke="{outline}" stroke-width="{LW*1.6:.2f}" stroke-linejoin="round">{bits}<path d="{shaft}"/></g>')
        ic.add(f'<path d="{ro}" fill="none" stroke="{outline}" stroke-width="{LW*1.6:.2f}"/>'); ic.path(ro+gp,outline,None,0,' fill-rule="evenodd"')
        # the bit: its thickness, then its face, in the shade under the shaft and lighter towards the teeth
        ic.add(f'<g fill="{ic.lgu([(0,"#380600"),(.5,"#6c2004"),(1,"#b06808")],0,25,0,39)}">{bits}</g>')
        ic.path(poly(fr),ic.lgu([(0,"#742004"),(.3,"#a85c04"),(.6,"#d49c0c"),(1,"#ffe03c")],12.4,20.6,8.6,33.6),None)
        ic.add('<path d="M5.3,24.5V30.4M9.8,28.8V33M14.6,31.2V35.6" stroke="#fff08c" stroke-width=".8" stroke-opacity=".8" stroke-linecap="round" fill="none"/>')
        # the shaft, a round bar
        c=(24,27.05)
        ic.path(shaft,ic.lgu([(0,"#b87408"),(.13,"#ecc01c"),(.26,"#fff69c"),(.34,"#ffffff"),(.43,"#fff04c"),(.58,"#eebc14"),(.74,"#bc7408"),(.88,"#842c04"),(1,"#5c1000")],*q(c,-sw),*q(c,sw)),None)
        ic.path("M%.2f,%.2fC%.2f,%.2f %.2f,%.2f %.2f,%.2fL%.2f,%.2fZ"%(A1+c1+c2+A2+q(a,sw,3)),ic.lgu([(0,"#6c1c00",.75),(1,"#6c1c00",0)],*q(a,2,-3),*q(a,-.5,.6)),None)
        # the bow: bands from the outer edge in to the hole, each running from light at the top left to dark at the lower right
        ED=[(0,"#dca010"),(.4,"#b46c06"),(.7,"#7c2c02"),(1,"#4c0c00")]
        MO=[(0,"#fff04c"),(.4,"#f4c818"),(.7,"#b06004"),(1,"#7c2c02")]
        CR_=[(0,"#fffc80"),(.38,"#ffe628"),(.64,"#ecb814"),(1,"#ac6004")]
        IN=[(0,"#ffe838"),(.35,"#f4cc1c"),(.62,"#cc900c"),(1,"#b06c06")]
        LP=[(0,"#e8b814"),(.4,"#c48408"),(.7,"#a85c04"),(1,"#c48408")]
        rad=[(0,ED),(.22,MO),(.52,CR_),(.8,IN),(1,LP)]
        B=26
        for j in range(B+1):
            t=j/B; lo=next(i for i in range(len(rad)-1) if t<=rad[i+1][0]); kk=(t-rad[lo][0])/(rad[lo+1][0]-rad[lo][0])
            st=[(s,blend([(0,blend(rad[lo][1],s)),(1,blend(rad[lo+1][1],s))],kk)) for s in (0,.2,.4,.6,.8,1)]
            band=ellp(*(o+(i-o)*t for o,i in zip(OUTER,INNER)),LEAN)
            ic.path(band+gp,ic.lgu(st,42.5,25,59,52.5),None,0,' fill-rule="evenodd"')
        # the wall inside the hole: dark at the top, catching the light at the bottom
        ic.path(ellp(*INNER,LEAN)+gp,ic.lgu([(0,"#3c0400"),(.2,"#642004"),(.45,"#a45804"),(.7,"#eab814"),(.85,"#ffec50"),(1,"#c48408")],46,31,49,50.4),None,0,' fill-rule="evenodd"')
        ic.path(gp,"none","#4c1c00",.9)
        # where the shaft runs into the bow, without an edge
        ic.add(f'<ellipse cx="40.4" cy="35.6" rx="3" ry="4.4" fill="{ic.rg([(0,"#ffe838",.95),(.55,"#ffe02c",.7),(1,"#ffe02c",0)],.5,.5,.5)}"/>')
        # highlights
        ic.path("M42.2,28.4C42.6,25.6 45.2,23.9 48.6,23.9C50.4,24 50.2,25.6 48.6,26C46,26.6 44.6,27.4 43.4,29C42.7,29.8 42,29.5 42.2,28.4Z","#ffffff",None)
        ic.path("M47.2,46.6C48.6,46.6 50.2,47.8 50.6,48.8C50.5,49.7 49.2,49.7 48.4,49C47.4,48.2 46.6,47.2 47.2,46.6Z","#ffffff",None)
    return f


def steps(ic):
    br=[(0,"#d0b08c"),(.45,"#96775a"),(1,"#5a432e")]
    def one(cx,cy,a,m):
        t=f'transform="translate({cx} {cy}) rotate({a}) scale({m} 1)"'
        sole="M-6.2,8.4C-8,2 -8.8,-5 -7.4,-10C-5.8,-15.4 -.6,-17.8 3.8,-15.6C8.6,-13 9,-6.4 7.6,-.6C6.8,3 6,6 5.6,9C2,11.4 -3,11 -6.2,8.4Z"
        heel="M-5.4,14C-2,16.2 2,16.4 5,14.6C6.6,18 6,24 .8,24.6C-4.6,24.8 -6.8,19 -5.4,14Z"
        for k in (3,2,1): ic.path(sole+heel,"#000",None,0,f' fill-opacity=".14" transform="translate({cx+k*.8} {cy+k*.7}) rotate({a}) scale({m} 1)"')
        g=ic.lg(br,.1,0,.9,1)
        ic.path(sole,g,INK,LW," "+t); ic.path(heel,g,INK,LW," "+t)
        ic.add(f'<path d="M-4.6,-9.4H4.8M-5.4,-5.4H5M-5.2,-1.4H4.6M-4.4,2.6H3.8" stroke="#2c2016" stroke-opacity=".55" stroke-width="1.2" {t}/>')
        ic.add(f'<path d="M-5.6,-7.4Q-5.2,-12.6 -.4,-14.4" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="1.3" stroke-linecap="round" {t}/>')
    one(26.6,18,46,1); one(41,43.2,38,-1)


def gear(cx,cy,ro,ri,rh,n,a0):
    st=360/n; d=""
    for i in range(n):
        a=a0+i*st; p=[P(cx,cy,ri,a-st*.5),P(cx,cy,ri*1.04,a-st*.27),P(cx,cy,ro,a-st*.13),P(cx,cy,ro,a+st*.13),P(cx,cy,ri*1.04,a+st*.27),P(cx,cy,ri,a+st*.5)]
        c=[P(cx,cy,ro*1.03,a)]
        d+=("M%.2f,%.2f"%p[0] if not i else "")+"Q%.2f,%.2f %.2f,%.2f"%(p[1]+p[2])+"Q%.2f,%.2f %.2f,%.2f"%(c[0]+p[3])+"Q%.2f,%.2f %.2f,%.2f"%(p[4]+p[5])
    return d+"Z"+circle(cx,cy,rh)


def gears(ic):
    for (cx,cy,ro,ri,rh,a),st in (((46.6,16,13.6,9.8,4.8,12),GOLD),((23.6,39.4,21.6,15.8,8,0),[(0,"#ffffff"),(.4,"#e0ddd6"),(.7,"#8c8ca8"),(1,"#4a4a70")])):
        d=gear(cx,cy,ro,ri,rh,8,a); ic.shadow(d,2.4,2,evenodd=True)
        ic.path(d,ic.lg(st,.1,0,.85,1),INK,LW,' fill-rule="evenodd"')
        k=(ri+rh)/2
        ic.add(f'<path d="M{P(cx,cy,k,-95)[0]:.2f},{P(cx,cy,k,-95)[1]:.2f}A{k},{k} 0 0 1 {P(cx,cy,k,15)[0]:.2f},{P(cx,cy,k,15)[1]:.2f}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="{ro*.09:.2f}" stroke-linecap="round"/>')


def dots(ic):
    B=[(0,"#e8f6ff"),(.35,"#6cb4f0"),(1,"#123c84")]
    c=31.5
    for r,n,rad,op,a0 in ((26.4,12,2.1,.75,0),(16.2,8,4,.92,0),(0,1,6.6,1,0)):
        for i in range(n):
            x,y=P(c,c,r,a0+i*360/n); ic.shadow(circle(round(x,2),round(y,2),rad),1.4,1.2,steps=2)
            ic.path(circle(round(x,2),round(y,2),rad),ic.rg(B,.34,.3,.75),INK,1.3 if rad>3 else 1)


def ell(ic):
    d="M32,13C47,13 58.6,21 58.6,32C58.6,43 47,51 32,51C17,51 5.4,43 5.4,32C5.4,21 17,13 32,13Z"
    ic.shadow(d,2.6,2.2); ic.path(d,ic.lg([(0,"#e8ffd8"),(.45,"#84d060"),(1,"#2c7c1c")],0,0,1,1),INK,LW)
    ic.add('<path d="M10,29.4Q13,18.4 30,16.8" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="2" stroke-linecap="round"/>')


def rec(ic):
    d="M6,14H58V50H6Z"; ic.shadow(d,2.6,2.2); ic.path(d,ic.lg([(0,"#e0f0ff"),(.45,"#74acec"),(1,"#20509c")],0,0,1,1),INK,LW)
    ic.add('<path d="M8.6,45V16.6H52" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="1.6"/>')


def contrast(ic):
    ic.shadow(circle(31,31,26),2.6,2.2)
    ic.path(circle(31,31,26),ic.lg([(0,"#ffffff"),(.5,"#f0f1f3"),(1,"#a4a9b0")],0,0,1,1),None)
    ic.path("M31,5A26,26 0 0 1 31,57Z",ic.lg([(0,"#6c727a"),(.5,"#2c3036"),(1,"#08090b")],0,0,1,1),None)
    ic.path(circle(31,31,26),"none",INK,LW)
    ic.add('<path d="M9.4,25Q12.6,12.6 24,9.4" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/><path d="M52.6,37Q49.4,49.4 38,52.6" fill="none" stroke="#a8b0b8" stroke-opacity=".6" stroke-width="1.6" stroke-linecap="round"/>')


def pad(mark):
    def f(ic):
        # corners of the top sheet: left, back, right, front
        l,b,r,fr=(3.4,38.6),(31,23.4),(58.4,35.2),(30.4,51.6); h=9
        base=f"M{l[0]},{l[1]}L{b[0]},{b[1]}L{r[0]},{r[1]}V{r[1]+h}L{fr[0]},{fr[1]+h}L{l[0]},{l[1]+h}Z"
        ic.shadow(base,2.6,2)
        ic.path(f"M{l[0]},{l[1]}V{l[1]+h}L{fr[0]},{fr[1]+h}V{fr[1]}Z",ic.lg([(0,"#fdf47c"),(1,"#d8c42c")],0,0,1,0),None)
        ic.path(f"M{fr[0]},{fr[1]}V{fr[1]+h}L{r[0]},{r[1]+h}V{r[1]}Z",ic.lg([(0,"#c8b424"),(1,"#8c7a10")],0,0,1,0),None)
        ic.add('<path d="'+"".join(f"M{l[0]},{l[1]+k}L{fr[0]},{fr[1]+k}L{r[0]},{r[1]+k}" for k in (3,6))+'" fill="none" stroke="#6c5c08" stroke-width=".9"/>')
        ic.path(base,"none",INK,LW)
        # sheet under the lifted one, then the top sheet with its right-hand corner curling up
        ic.path(f"M{l[0]},{l[1]}L{b[0]},{b[1]}L{r[0]},{r[1]}L{fr[0]},{fr[1]}Z",ic.lg([(0,"#f4e65c"),(.6,"#d8c634"),(1,"#887810")],0,0,1,0),INK,1)
        top=f"M{l[0]},{l[1]}L{b[0]},{b[1]}Q46,29.6 60.2,28.4Q52,39.6 {fr[0]},{fr[1]}Z"
        ic.path(top,ic.lg([(0,"#fffbb8"),(.6,"#fdf27a"),(.82,"#ecdc50"),(1,"#fffde0")],0,0,1,.1),INK,1.2)
        ic.add(f'<path d="M6,38.4L31,24.8" stroke="#fff" stroke-width="1.1" stroke-opacity=".9"/>')
        mark(ic)
        # pen: nib on the paper, barrel up to the right
        def q(x,y): X,Y=rot((x,y),-46); return "%.2f,%.2f"%(34.4+X,37+Y)
        nib="M"+"L".join(q(*p) for p in [(0,0),(6.4,-2.1),(6.4,2.1)])+"Z"
        grip="M"+"L".join(q(*p) for p in [(6.2,-2.8),(15.4,-4),(15.4,4),(6.2,2.8)])+"Z"
        bar=f"M{q(15.4,-4.4)}L{q(36,-4.4)}Q{q(39.4,-4)} {q(39.4,0)}Q{q(39.4,4)} {q(36,4.4)}L{q(15.4,4.4)}Z"
        for d in (nib,grip,bar): ic.shadow(d,2.4,2)
        X=lambda x,y:tuple(float(v) for v in q(x,y).split(","))
        def g(st,w): a,b=X(20,-w),X(20,w); return ic.lgu(st,*a,*b)
        ic.path(nib,g([(0,"#8c9298"),(.4,"#e8ecf0"),(1,"#2c3036")],2.1),INK,1.1)
        ic.path(grip,g([(0,"#4c5158"),(.3,"#a4aab2"),(.6,"#30343a"),(1,"#101214")],4),INK,LW)
        ic.path(bar,g([(0,"#c8ccd2"),(.28,"#ffffff"),(.62,"#d4d8dc"),(1,"#7c828a")],4.4),INK,LW)
        ic.add(f'<path d="M{q(19,-4.4)}L{q(19,4.4)}" stroke="{INK}" stroke-width="1"/>')
    return f


def letter_k(ic,w=2.8):
    """K written along the sheet as on the original: its back to the lower left edge, arms opening to the far side"""
    T,B=(12.4,36.8),(25.2,44.6); x=(13.2,-6.6); J=(18.6,40.4)
    U=(T[0]+x[0],T[1]+x[1]); R=(B[0]+x[0]*.98,B[1]+x[1]*.98)
    J2=(J[0]+(U[0]-J[0])*.3,J[1]+(U[1]-J[1])*.3)
    d=(f"M{T[0]},{T[1]}Q19.2,40.2 {B[0]},{B[1]}M{U[0]:.2f},{U[1]:.2f}Q22.6,36.4 {J[0]},{J[1]}M{J2[0]:.2f},{J2[1]:.2f}Q29.4,38.6 {R[0]:.2f},{R[1]:.2f}")
    ic.add(f'<path d="{d}" fill="none" stroke="#c80c10" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def wedge(ic,a,b,tip,h0,h1,stops,k=.5):
    """one rib: from the hub edge h0-h1 out to rim points a-b, its rim bulging through tip; lit across its width"""
    mx,my=(h0[0]+h1[0])/2,(h0[1]+h1[1])/2; ax,ay=tip[0]-mx,tip[1]-my; L=math.hypot(ax,ay); nx,ny=-ay/L,ax/L
    s=lambda p:(p[0]-mx)*nx+(p[1]-my)*ny
    lo,hi=s(a),s(b); c=((a[0]+b[0])/2,(a[1]+b[1])/2)
    sc=s(c)
    g=ic.lgu(stops,c[0]+(lo-sc)*nx,c[1]+(lo-sc)*ny,c[0]+(hi-sc)*nx,c[1]+(hi-sc)*ny)
    q=(2*tip[0]-c[0],2*tip[1]-c[1])
    ic.path(f"M{h0[0]:.2f},{h0[1]:.2f}L{a[0]:.2f},{a[1]:.2f}Q{q[0]:.2f},{q[1]:.2f} {b[0]:.2f},{b[1]:.2f}L{h1[0]:.2f},{h1[1]:.2f}Z",g,g,.35)


def _out(n,t): 
    c=((n[0][0]+n[1][0])/2,(n[0][1]+n[1][1])/2); return (2*t[0]-c[0],2*t[1]-c[1])


def clam3(hub=(31.6,12.6),n=4):
    def f(ic):
        N=[(11.5,22.6),(5.6,25.6),(1.7,31),(1,37.6),(4.6,43.2),(11.2,46.6),(18.4,49.3),(25.6,49.2),(32,46.6),(37,42.2),(39.6,37)]
        Pk=[(8,23.2),(2.9,27.6),(.2,34.2),(1.8,41),(6.8,46.9),(14.2,50),(22,51.6),(29.4,50),(35.2,46.6),(39.6,41)]; H=(23.5,30)
        d=f"M{N[0][0]},{N[0][1]}"
        for i,t in enumerate(Pk): q=_out((N[i],N[i+1]),t); d+=f"Q{q[0]:.2f},{q[1]:.2f} {N[i+1][0]},{N[i+1][1]}"
        d+="Q40.6,34.2 36.6,32.6L31,24Q22,20 11.5,22.6Z"
        tipL,tipR=(7,10.8),(45.2,30.6)
        if n==4: V=[tipL,(15.4,17.6),(24.8,21.4),(34.2,27.2),tipR]; T=[(10.4,15.2),(19.8,20.6),(29.6,25.2),(39.6,30.2)]
        else: V=[tipL,(13.4,16.4),(20.6,20),(28,23.2),(35.6,28),tipR]; T=[(9.6,14.4),(16.8,19.2),(24.2,22.6),(31.8,26.4),(40.4,30.4)]
        top=f"M{tipL[0]},{tipL[1]}Q19,9.4 28.6,11Q35.4,12.4 39,19Q41,24.6 {tipR[0]},{tipR[1]}"
        lip=""
        for i in range(n-1,-1,-1): q=_out((V[i],V[i+1]),T[i]); lip+=f"Q{q[0]:.2f},{q[1]:.2f} {V[i][0]},{V[i][1]}"
        shell=top+lip+"Z"
        full=top+"Q42,32.6 35.6,32L33,34L17,24Q10.4,19 7,10.8Z"
        ic.shadow(full,2.4,2); ic.shadow(d,2.6,2.2)
        ic.path(full,ic.lg([(0,"#d8b09c"),(.45,"#9c6e58"),(1,"#2e1804")],0,0,1,.7),INK,LW)
        ic.path(shell,ic.lg([(0,"#e8a820"),(.6,"#c88414"),(1,"#7a4a04")],0,0,1,.8),None)
        CC=[(0x6e,0x42,4),(0xb4,0x74,0xc),(0xec,0x9e,0x18),(0xfc,0xc6,0x40),(0xff,0xea,0x9c)]
        mix=lambda t:"#%02x%02x%02x"%tuple(round(CC[j][m]+(CC[j+1][m]-CC[j][m])*(t*4-j)) for j in [min(3,int(t*4))] for m in range(3))
        # each ridge springs from the hub along a gentle curve that follows the swell of the shell
        def ctrl(p):
            mx,my=(p[0]+hub[0])/2,(p[1]+hub[1])/2
            return (mx+(-1.8 if p[0]<hub[0] else 2.6)*1.0,my-(2.6 if p[0]<20 else 1.6 if p[0]<34 else 2.4))
        for i in range(n):
            o0,o1=V[i],V[i+1]; q=_out((o0,o1),T[i])
            e=lambda k:tuple((1-k)**2*o0[m]+2*(1-k)*k*q[m]+k*k*o1[m] for m in (0,1))
            for s in range(14):
                t=s/13; k0,k1=t*.42,1-t*.46; A,B,M=e(k0),e(k1),e((k0+k1)/2); qq=(2*M[0]-(A[0]+B[0])/2,2*M[1]-(A[1]+B[1])/2)
                cb,ca=ctrl(B),ctrl(A)
                ic.path("M%.2f,%.2fQ%.2f,%.2f %.2f,%.2fQ%.2f,%.2f %.2f,%.2fQ%.2f,%.2f %.2f,%.2fZ"%(A+qq+B+cb+hub+ca+A),mix(t),None)
        ic.path(shell,ic.lg([(0,"#ffffff",0),(.6,"#6a3000",0),(1,"#6a3000",.4)],.2,0,.7,1),INK,1)
        ic.path(top,"none",INK,LW,' stroke-linecap="round"')
        ic.path(d,"#e8b890",INK,LW)
        for i in range(10): wedge(ic,N[i],N[i+1],Pk[i],H,H,CR)
        ic.path("M11.5,22.6Q22,20 31,24L36.6,32.6L23.5,30Z",ic.lg([(0,"#f0c8a0"),(1,"#7a4a20")],0,0,1,1),None)
        ic.path("M23.5,30L31,24L36.6,32.6Q38.6,34 39.6,37Q36,38.6 31,40Q27,38 23.5,30Z",ic.lg([(0,"#5a3c08",.75),(1,"#5a3c08",0)],0,0,.7,1),None)
        ic.add(f'<ellipse cx="17.5" cy="31.5" rx="13.5" ry="8.8" fill="{ic.rg([(0,"#fff0e0",.95),(.5,"#ffecd0",.7),(1,"#ffe8b0",0)],.5,.5,.5)}"/>')
        ic.path(d,"none",INK,LW)
        ic.path(circle(24.8,32.4,7.9),"#3a1c00",None,0,' fill-opacity=".3"')
        ic.path(circle(23.6,30.8,7.6),ic.rg([(0,"#ffffff"),(.4,"#fff4f4"),(.78,"#fcccd0"),(1,"#d08c98")],.36,.32,.75),"#4a2418",1)
        ic.path("M18.6,29.4Q18.8,25.8 22,25.6Q23.8,25.8 22.6,27.8Q20.6,28.6 20,30.6Q18.8,31.4 18.6,29.4Z","#ffffff",None)
    return f


MC = (26.5, 30.5)         # middle of the lion's head


def mane(R,n,a0,a1,depth,seed,droop=9):
    """locks of hair round the head: each a pointed tuft swept downwards"""
    rnd=random.Random(seed); pts=[]
    out=""
    st=(a1-a0)/n
    for i in range(n+1):
        a=a0+i*st; r=R(a)-depth; x,y=P(*MC,r,a)
        if not i: out=f"M{x:.2f},{y:.2f}"; continue
        am=a-st*.12+droop*(1 if a<180 else -1); rt=R(a)+rnd.uniform(-.7,1.1)
        tx,ty=P(*MC,rt,am); cx,cy=P(*MC,R(a-st*.7)+.4,a-st*.6)
        kx,ky=P(*MC,rt-depth*.7,a+st*.02)
        out+=f"Q{cx:.2f},{cy:.2f} {tx:.2f},{ty:.2f}Q{kx:.2f},{ky:.2f} {x:.2f},{y:.2f}"
    return out


def lion():
    def f(ic):
        A=[-60,-40,-20,0,30,60,90,120,150,180,205,232]; V=[17,21.6,23.6,23.4,21.4,19,17.8,18.4,20.6,23.6,24,18]
        R=lambda a:_interp(a,A,V)
        m=mane(R,20,-40,228,3.2,4)+"Q10,42 10,36L13,20Z"
        ic.shadow(m,2.6,2.2)
        ic.path(m,ic.lg([(0,"#d8a848"),(.45,"#9c6a20"),(1,"#543408")],0,0,1,1),INK,LW)
        # strands, dark then light, swept back from the face
        rnd=random.Random(7); dk=lt=""
        for i in range(46):
            a=-34+i*5.5+rnd.uniform(-2,2); r1=R(a)-rnd.uniform(2.4,4); r0=r1-rnd.uniform(4,7)
            p0=P(*MC,r0,a-7); p1=P(*MC,r1,a+(6 if a<180 else -6)); c=P(*MC,(r0+r1)/2+1,a-5)
            seg="M%.2f,%.2fQ%.2f,%.2f %.2f,%.2f"%(p0+c+p1)
            if i%2: dk+=seg
            else: lt+=seg
        ic.add(f'<path d="{dk}" fill="none" stroke="#3c2206" stroke-width=".9" stroke-linecap="round"/><path d="{lt}" fill="none" stroke="#f0c86c" stroke-width=".9" stroke-linecap="round" stroke-opacity=".85"/>')
        # ear
        ic.path("M33,20.6Q32.6,15.8 36.4,15.4Q40.4,16 40,20.4Q39.6,24.6 36.2,25.4Q33.6,24.2 33,20.6Z",ic.lg([(0,"#e8b860"),(1,"#7c4c14")],0,0,1,1),"#3c2206",1)
        ic.path("M34.6,20.6Q34.8,17.8 36.8,17.6Q38.8,18.2 38.2,20.8Q37.4,23.2 36,23.2Q34.8,22.4 34.6,20.6Z","#4c2806",None,0,' fill-opacity=".85"')
        ic.add('<path d="M33.4,24.6Q35,21.6 34.6,19.6M34.8,25.4Q36.6,23.4 36.4,21.4M37,25.2Q38.4,23.4 38,21.8" fill="none" stroke="#e8bc64" stroke-width="1" stroke-linecap="round"/>')
        # face, three-quarters to the left, with the long muzzle of the original
        fc=("M13.4,17.6Q15.6,12.4 22,12.2Q29.2,12.6 31,19.6Q32.6,26 31.4,32Q33,38.6 28.6,43.4Q24,48.6 17.4,48Q12.6,47.2 11.4,44"
            "Q7.4,41.6 7,37.6Q6.8,33.8 9.6,31.6Q12.4,29 12.8,24.6Q12.6,20.4 13.4,17.6Z")
        ic.path(fc,ic.lg([(0,"#ffe69c"),(.45,"#e6bc58"),(1,"#a06a1c")],0,0,1,.8),"#4c2c08",1)
        ic.add(f'<path d="M12.8,23.6Q12.4,29 9.6,31.6Q6.8,33.8 7,37.6Q7.4,41.6 11.4,44Q12,46.4 14,47.4" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>')
        # cheek ruff: tufts from the mane overlapping the right side of the face
        ic.path("M31.4,17Q32.6,24 30.2,28.6L31.6,28.4Q31,32.4 28.8,35L30.6,35Q29.8,39.4 26.8,42.4L28.8,42.2Q26,47 20.4,49.6L22.4,50.4Q28,51 33,45Q37,38 36,28Q35,20 31.4,17Z",ic.lg([(0,"#c08c34"),(1,"#6c4410")],0,0,1,1),"#4c2c08",.9)
        ic.add('<path d="M33.4,24Q33.8,30 32,34M34,32Q33.4,37.6 31,41.4M31.6,43Q28.6,47 25,48.8" fill="none" stroke="#f0c86c" stroke-width=".9" stroke-linecap="round"/><path d="M34.6,27Q34.8,33 32.8,37.4M32.6,40.4Q30.4,44.6 27.4,47.4" fill="none" stroke="#3c2206" stroke-width=".8" stroke-linecap="round"/>')
        # forelock tufts over the brow
        ic.path("M12.4,20.4Q12.2,13 17,9.8Q24,6.6 31,12.2Q34,16.4 32.6,22.6Q30.8,19.4 28.8,17.8Q28.8,19.8 27.8,21Q26.4,17.6 24,16.4Q23.8,18.4 22.6,19.4Q21.2,16.8 19.2,16Q18.6,18 17.2,19Q16.6,17.4 15.4,17Q13.4,18 12.4,20.4Z",ic.lg([(0,"#e0b050"),(.6,"#b07c28"),(1,"#7a4c10")],0,0,.6,1),None)
        ic.add('<path d="M12.4,20.4Q13.4,18 15.4,17Q16.6,17.4 17.2,19Q18.6,18 19.2,16Q21.2,16.8 22.6,19.4Q23.8,18.4 24,16.4Q26.4,17.6 27.8,21Q28.8,19.8 28.8,17.8Q30.8,19.4 32.6,22.6" fill="none" stroke="#4c2c08" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/>'
               '<path d="M15.2,14.8Q16.4,11.6 19.4,10M19.6,13.8Q20.8,11 23.4,9.6M24.2,14Q25.4,11.8 27.4,11M28.6,15.8Q29.2,13.8 30.4,13" fill="none" stroke="#5c3808" stroke-width=".9" stroke-linecap="round"/><path d="M17.2,14.4Q18.4,11.6 21,10M22,13.6Q23,11.2 25.2,10.2M26.6,14.8Q27.4,12.8 29,12" fill="none" stroke="#ffdc84" stroke-width=".9" stroke-linecap="round"/>')
        # muzzle
        ic.path("M8,38Q8.2,33.6 13,32.6Q20.6,31.8 25.4,36.4Q28.8,40.4 25.6,42.6Q18.4,46 11.6,42.8Q8.2,41 8,38Z",ic.rg([(0,"#fff8dc"),(.6,"#fbe3a4"),(1,"#e4b860",.0)],.36,.35,.7),None)
        ic.add(f'<path d="M9.8,41.2Q12.4,45 18.4,44.6Q25.4,44 29,38.6M28,37.4Q29.6,38 30.2,39.6M13.6,39.4Q13.4,42 14.4,43.8" fill="none" stroke="{INK}" stroke-width="1.2" stroke-linecap="round"/>')
        ic.add('<path d="M12.4,46.4Q15,47.4 18.6,46.8" fill="none" stroke="#7a4a10" stroke-width="1" stroke-linecap="round"/>')
        ic.path("M9.2,36.4Q9.6,33.6 13,33.2Q16.6,33.4 17,35.8Q16.6,38.6 13.4,39.8Q9.8,39.2 9.2,36.4Z",ic.rg([(0,"#8c98a8"),(.4,"#3c444e"),(1,"#0c0e12")],.36,.28,.7),INK,.9)
        ic.path(circle(11.8,35,.8),"#fff",None)
        for x,y in ((19.6,39.4),(21.8,40.6),(22.4,38.2)): ic.path(circle(x,y,.55),"#7a4a10",None)
        # eyes looking over the top of the glasses
        for x,y,rx,ry in ((16.9,24.4,2.7,3.9),(22.6,25.2,2.9,3.9)):
            ic.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" stroke="{INK}" stroke-width="1"/>')
            ic.path(circle(x-.5,y+1,1.6),"#2c64b4",None); ic.path(circle(x-.5,y+1.1,.9),"#0a0c10",None); ic.path(circle(x-1,y+.4,.45),"#fff",None)
        ic.add('<path d="M14.4,20.6Q16.4,18.8 18.6,20.2M20.8,20.8Q23.4,19.2 25.6,21.4" fill="none" stroke="#5c3408" stroke-width="1.3" stroke-linecap="round"/>')
        if True:
            red=lambda d,w,fill="none": (ic.add(f'<path d="{d}" fill="none" stroke="#3c0408" stroke-width="{w+1.2}" stroke-linejoin="round" stroke-linecap="round"/>'),ic.add(f'<path d="{d}" fill="{fill}" stroke="#d81c28" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'))
            lens=lambda: ic.lg([(0,"#f0fbff",.95),(.5,"#a8d4ec",.8),(1,"#6ca0c4",.75)],0,0,1,1)
            red("M12.4,20.4L4.8,27.4",1.5)
            red("M4.6,27.6L12.4,28.8Q12.8,32.6 9.4,34.6Q5.6,33 4.6,27.6Z",1.7,lens())
            red("M12.6,29.6Q14.8,28.2 16.8,29.8",1.6)
            red("M16.8,29.6L27.2,28.6Q27.6,34.6 23.6,36.2Q18,35.6 16.8,29.6Z",1.7,lens())
            red("M27.2,28.8L32.4,20.4",1.6)
            ic.add('<path d="M18.8,30.6L25.4,29.8M6,28.8L10.8,29.6" stroke="#fff" stroke-width=".9" stroke-linecap="round" stroke-opacity=".9"/><path d="M28.2,26.2L31.8,20.4" stroke="#ff9098" stroke-width=".6" stroke-linecap="round"/>')
    return f


def lerp(P,s):
    x=max(0,min(1,s))*(len(P)-1); i=min(int(x),len(P)-2); x-=i; return tuple(P[i][m]+(P[i+1][m]-P[i][m])*x for m in (0,1))
FIST=[ # each finger past its knuckle: the side nearer the keyboard, then the side nearer the little finger, both running to the end
 ([(20.8,38.2),(21.8,36.4),(23.4,35.4),(25.4,35.1),(27.3,35.7),(28.8,37.2),(29.5,39.9)],[(22.4,44),(23.7,43.2),(25,42.4),(26.5,41.6),(27.9,40.9),(29,40.4),(29.5,39.9)]),
 ([(23.4,43.8),(25,42.6),(26.9,41.5),(29,40.6),(31,40.7),(32.4,42.4),(32.6,44.4),(31.8,46.4)],[(25,49),(26.2,48.3),(27.4,47.8),(28.6,47.4),(29.7,47.1),(30.6,46.9),(31.3,46.7),(31.8,46.4)]),
 ([(26,48.7),(27.4,48),(28.9,47.5),(30.4,47.2),(31.6,47.3),(32,48.5),(31.6,49.7),(30.9,50.5)],[(25.8,53.6),(26.7,53.2),(27.6,52.8),(28.5,52.4),(29.2,52),(29.8,51.5),(30.4,51),(30.9,50.5)])]
def fist(ic,ramp,bow=.24):
    def arc(U,L,s,b):       # a line across the finger, bowed towards its end like a hoop round it
        p,q=lerp(U,s),lerp(L,s); m=((p[0]+q[0])/2,(p[1]+q[1])/2); e=U[-1]; d=math.hypot(e[0]-m[0],e[1]-m[1]) or 1
        k=b*math.hypot(p[0]-q[0],p[1]-q[1]); return p,(m[0]+(e[0]-m[0])/d*k,m[1]+(e[1]-m[1])/d*k),q
    def cap(U,L,s,b):       # everything beyond that line
        p,c,q=arc(U,L,s,b); up=[lerp(U,s+(1-s)*j/14) for j in range(14,-1,-1)]
        return "M%.2f,%.2fQ%.2f,%.2f %.2f,%.2fL%.2f,%.2fL"%(p+c+q+U[-1])+"L".join("%.2f,%.2f"%x for x in up)+"Z"
    for n,(U,L) in enumerate(FIST):
        # over the knuckle the finger drops away and darkens, the middle joint catches a little light, and past it
        # the rest is folded back under, in deep shadow. Solid bands in small steps; the first few melt into the hand.
        lo,hi=ramp[0][0],ramp[-1][0]; N=30
        for j in range(N):
            t=lo+(hi-lo)*j/(N-1); o=min(1,.18+.16*j)
            ic.path(cap(U,L,t,bow),blend(ramp,t),None,0,f' fill-opacity="{o:.2f}"' if o<1 else "")


FIST_RAMP=[(0.04, "#deb07e"), (0.15, "#b98350"), (0.28, "#835330"), (0.44, "#56331b"), (0.62, "#38200f"), (0.96, "#221106")]      # knuckle to finger end


def hand(tan=True,shoulder=0,shift=(1,2)):
    """The hand traced over KDE 3's ktouch.png (32 px): back of a right hand, index finger out, the rest in a fist.
    shoulder=1 keeps the original's bulge where the index finger meets the hand, 0 runs straight to the wrist;
    tan=False uses pinker skin."""
    if tan: C=dict(hi="#fbe8cc",lt="#f0cfa4",md="#dcae7c",dk="#a8744a",dd="#6a4224",f0="#d2a070",f1="#94623c",f2="#4c2c16")
    else:   C=dict(hi="#ffeedb",lt="#f8d0aa",md="#e6aa7c",dk="#b4703f",dd="#7a4424",f0="#dc9c6a",f1="#a4683c",f2="#5a2e14")
    def f(ic):
        k=(1-shoulder)
        ic.add(f'<g transform="translate({shift[0]},{shift[1]})">')
        own=[(4.3,66),(4.2,60),(4.4,54),(5,49.4),(6.3,45),(7.9,41.2),(9.7,37.7),(11.7,34.7),(14.1,32.2),(16.9,29.8),(19.7,26.1),(22.6,21.6),(25.2,17.6)]
        flat=[(4.3,66),(4.2,60),(4.7,54),(5.9,49.4),(7.7,45),(9.7,41.2),(11.7,37.8),(13.5,35),(15.1,32.6),(17.1,29.8),(19.7,26.1),(22.6,21.6),(25.2,17.6)]
        left=[(p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k) for p,q in zip(own,flat)]
        tip="C26.2,15.9 28.2,15.4 29.3,16.5C30.3,17.6 30.2,19.2 29.6,20.8"
        right=[(29.6,20.8),(27.8,25),(25.6,29.4),(23.4,33.2),(21.8,36.8)]
        knk=("C22,35.6 23.8,34.9 25.6,35.1C28,35.4 29.7,37.2 29.5,39.9C31.5,40.1 32.8,41.8 32.6,43.9C32.5,45.1 32.1,46 31.5,46.7"
             "C32.2,47.8 31.9,49.3 30.9,50.5")
        heel=[(30.9,50.5),(28.8,52.4),(25.2,54.2),(21.6,56),(18.2,58.4),(16.2,61.6),(15.6,66)]
        body=smooth(left)+tip+smooth(right,False)+knk+smooth(heel,False)+"Z"
        for q in (3,2,1): ic.path(body,"#000",None,0,f' fill-opacity=".13" transform="translate({q*.72:.2f},{q*.62:.2f})"')
        ic.path(body,ic.lgu([(0,C["dk"]),(.10,C["lt"]),(.26,C["hi"]),(.5,C["lt"]),(.74,C["md"]),(1,C["dk"])],4.6,41,27,55),None)
        soft=lambda x,y,rx,ry,a,c,o: ic.add(f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" transform="translate({x} {y}) rotate({a})" fill="{ic.rg([(0,c,o),(.45,c,round(o*.6,2)),(1,c,0)],.5,.5,.5)}"/>')
        # finger: round, lit along its left of centre, darker down the right, fading into the hand
        A,B=(18.4,34.6),(28.2,17.6)
        mix=lambda p,q,t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
        ln=lambda ps:"L".join("%.2f,%.2f"%p for p in ps)
        ax=[(27.4,17.4),(25.4,21.2),(23.4,24.8),(20.9,28.9),(18.6,32.6),(17.2,35.6)]      # the lit line down the finger
        rt=[(29.9,17.4),(29,22.2),(27.2,26.2),(25,30.4),(23.1,33.8),(21.8,36.8)]; lt=[(25.6,17),(22.9,21.2),(20.8,24.4),(17.9,28.5),(16.2,30.6),(14.4,33)]
        N=9
        for j in range(N):      # thin overlapping slices, so the shade deepens smoothly towards each edge
            r2=[mix(p,q,j/N) for p,q in zip(ax,rt)]; l2=[mix(p,q,.3+.7*j/N) for p,q in zip(ax,lt)]
            ic.path("M"+ln(rt+r2[::-1])+"Z",ic.lgu([(0,C["dd"],0),(.3,C["dd"],.13),(1,C["dd"],.15)],*A,*B),None)
            ic.path("M"+ln(lt+l2[::-1])+"Z",ic.lgu([(0,C["dk"],0),(.35,C["dk"],.09),(1,C["dk"],.11)],*A,*B),None)
        # each bent finger turns away past its knuckle, so it darkens towards its end and its lower side
        ic.path("M29.5,39.9L24,42.8C25.6,41 27.6,39.6 29.6,38.4Z",C["f2"],None,0,' fill-opacity=".25"')
        ic.path("M31.5,46.7L26.6,47.8C28,46 30,45.2 32.4,44.8Z",C["f2"],None,0,' fill-opacity=".25"')
        # soft hollows between the tendons, a lit dome on each knuckle
        soft(18.9,41.2,1.3,4.6,28,C["dd"],.34); soft(21.6,45.6,1.2,4,42,C["dd"],.26); soft(24.2,49.6,1,3.2,56,C["dd"],.2)
        soft(14.6,41,2.4,7,24,C["hi"],.7)
        soft(21.2,40.6,3.4,2.2,68,C["hi"],.8); soft(24,45.8,3,2,72,C["hi"],.75); soft(25.6,50.2,2.4,1.7,78,C["lt"],.6)
        fist(ic,FIST_RAMP)
        # the gaps between the fingers: dark at the edge, closing to nothing at the knuckles
        ic.path("M29.9,39.3L30,40.5C27.6,41.3 25.4,42.3 23.4,43.8C24.9,41.8 27.2,40.2 29.9,39.3Z",C["f2"],None)
        ic.path("M32,46.1L31.8,47.3C29.8,47.3 27.8,47.7 25.8,48.6C27.4,47 29.6,46.2 32,46.1Z",C["f2"],None)
        ic.path("M22.5,36.2L21.4,36.2C20.6,37.8 19.8,39.4 18.6,41C20.4,39.8 21.8,38.2 22.5,36.2Z",C["f2"],None)
        soft(9.6+.8*k,50,2.6,8,14+4*k,C["hi"],.9)
        # underside, in shade
        top=[(30.9,50.5),(26.4,49.6),(21.6,50.6),(16.8,53),(12.8,57),(10.8,61.6),(10.4,66)]
        for j in range(8):
            ic.path(smooth(heel)+"L"+smooth([mix(p,q,j/9) for p,q in zip(top,heel)][::-1])[1:]+"Z",ic.lgu([(0,C["dd"],.03),(.5,C["dd"],.1),(1,C["dd"],.17)],17.4,51,21,58.4),None)
        ic.add(f'<path d="{smooth(left)+tip+smooth(right,False)+knk+smooth(heel,False)}" fill="none" stroke="{INK}" stroke-width="1.25" stroke-linejoin="round" stroke-linecap="round"/>')
        # joints and nail
        ic.add(f'<path d="M23.6,23.4C24.8,23.2 25.8,23.8 26.6,24.8M20.4,28.4C21.6,28.2 22.8,28.8 23.8,30" fill="none" stroke="{C["dd"]}" stroke-opacity=".7" stroke-width=".8" stroke-linecap="round"/>')
        ic.path("M25.9,19.6L26.8,17.9C27.2,17.2 27.8,17 28.3,17.3C28.9,17.6 29,18.2 28.7,18.9L28,20.6C27.2,20.8 26.4,20.4 25.9,19.6Z","#f8dcc4",C["dd"],.5)
        ic.add("</g>")
    return f


def silver_keyboard(ic):
    """The Keyboard settings icon's keyboard in KTouch's grey and silver."""
    ic.shadow("M3,24Q3,20 7,20H57Q61,20 61,24V48Q61,52 57,52H7Q3,52 3,48Z", 2.6, 2.2)
    ic.path("M3,46H61V48Q61,52 57,52H7Q3,52 3,48Z", "#6c727a", INK, LW)
    ic.path("M3,24Q3,20 7,20H57Q61,20 61,24V46H3Z", ic.lg([(0, "#f4f5f7"), (1, "#a8adb4")]), INK, LW)
    for r in range(3):
        for k in range(8):
            x = 6.5 + r * 1.6 + k * 6.1; y = 23 + r * 5.5
            ic.path(rrect(round(x, 2), y, 5.2, 4.6, .9), ic.lg([(0, "#ffffff"), (1, "#c3c7cd")]), "#5c6168", .6)
    ic.path(rrect(18, 40.5, 26, 4, .9), ic.lg([(0, "#ffffff"), (1, "#c3c7cd")]), "#5c6168", .6)


def ktouch(ic):
    """KTouch: the silver keyboard with an index finger pressing a key."""
    ic.add('<g transform="translate(0,-15)">'); silver_keyboard(ic); ic.add("</g>")
    hand()(ic)


def on_page(fn, perforated=True, label=None, dx=0, dy=0, k=1):
    """A file type: fn's picture on the page, the slots tucked under the folded corner, the tag on top."""
    def f(ic):
        page(ic)
        if perforated:
            i = next(j for j, b in enumerate(ic.body) if 'd="M44,1V13.2' in b)
            ic.body.insert(i, e_perf(ic))
        ic.add(f'<g transform="translate({dx},{dy}) scale({k})">'); fn(ic); ic.add("</g>")
        if label:
            e_label(label, "brown")(ic)
    return f


ICONS = {
    "apps": {"applications-system": gears, "ktip": bulbf(1), "dialog-password": key(), "kalarm": alarm,
             "knotes": fit(pad(letter_k), .95, .6, 1.6)},
    "actions": {"go-jump": steps, "blur": dots, "draw-ellipse": ell, "draw-rectangle": rec, "contrast": contrast},
    "mimetypes": {"application-x-perl": on_page(clam3(), dx=1.6, dy=1),
                  "text-x-tex": on_page(lion(), label="tex", k=.97),
                  "application-x-dvi": on_page(lion(), False, "dvi", k=.97)},
}
# names that used to share a drawing with one of these: where they point now
LINKS = {
    "preferences-desktop-user-password": "dialog-password", "go-jump-locationbar": "go-next",
    "knotes-symbolic": "knotes", "org.kde.plasma.notes": "knotes", "note": "edit-comment", "note-symbolic": "edit-comment",
    "org.kde.kinfocenter": "kinfocenter",
}


def _find(out, name):
    return [f"{out}/scalable/{c}/{name}.svg" for c in sorted(os.listdir(f"{out}/scalable"))
            if os.path.lexists(f"{out}/scalable/{c}/{name}.svg")]


def _repoint(out, name, new):
    """Links that led to name's old drawing keep that drawing: used where name itself moves to a new one."""
    for p in _find(out, name):
        os.remove(p)
    c = os.path.basename(os.path.dirname(_find(out, new)[0]))
    os.symlink(f"{new}.svg", f"{out}/scalable/{c}/{name}.svg")


def write(out):
    # Info Centre keeps the computer it shared with Tips; the people shared with the password key stay on Users
    kc = _find(out, "kinfocenter")
    drawing = open(_find(out, "ktip")[0]).read()
    for p in kc:
        os.remove(p)
    open(f"{out}/scalable/apps/kinfocenter.svg", "w").write(drawing)
    for ctx, icons in ICONS.items():
        for name, fn in icons.items():
            old = _find(out, name)
            ic = Icon(); fn(ic)
            for p in old:
                os.remove(p)
            open(f"{out}/scalable/{ctx}/{name}.svg", "w").write(ic.svg(64))
    for name, target in LINKS.items():
        _repoint(out, name, target)
    # links that named the old place of a drawing that changed folder
    for c in os.listdir(f"{out}/scalable"):
        for f in os.listdir(f"{out}/scalable/{c}"):
            p = f"{out}/scalable/{c}/{f}"
            if os.path.islink(p) and not os.path.exists(p):
                t = os.path.basename(os.readlink(p))[:-4]
                os.remove(p)
                d = os.path.dirname(_find(out, t)[0])
                os.symlink(f"{t}.svg" if d.endswith("/" + c) else f"../{os.path.basename(d)}/{t}.svg", p)
