"""The 28 tools: shapes from open icon sets (gilbarbara/logos CC0, Devicon MIT, Simple Icons CC0),
cut into parts so that each one can do a small move of its own. Everything is centred on 0,0 in a 46 px box."""
import json, os, re
from svgelements import Path, Matrix
HERE=os.path.dirname(os.path.abspath(__file__)); NM=os.path.join(HERE,'node_modules')
def _lib(n): return json.load(open(os.path.join(NM,'@iconify-json',n,'icons.json')))
L=_lib('logos'); SI=_lib('simple-icons'); SK=_lib('skill-icons')
def _n(v):
    s=f'{v:.2f}'.rstrip('0').rstrip('.'); return '0' if s in('-0','') else s
def body(lib,n): return lib['icons'][n]['body']
def paths(src): return [(m.group(0),re.search(r'\bd="([^"]+)"',m.group(0)).group(1)) for m in re.finditer(r'<path[^>]*>',src)]
def dev(n): return open(os.path.join(NM,'devicon/icons',n+'.svg')).read()
def fmt(p):
    o=''
    for s in p:
        k=type(s).__name__
        e=s.end
        if k=='Move': o+=f'M{_n(e.x)} {_n(e.y)}'
        elif k=='Close': o+='Z'
        elif k=='Line': o+=f'L{_n(e.x)} {_n(e.y)}'
        elif k=='CubicBezier': o+=f'C{_n(s.control1.x)} {_n(s.control1.y)} {_n(s.control2.x)} {_n(s.control2.y)} {_n(e.x)} {_n(e.y)}'
        elif k=='QuadraticBezier': o+=f'Q{_n(s.control.x)} {_n(s.control.y)} {_n(e.x)} {_n(e.y)}'
        elif k=='Arc':
            for c in s.as_cubic_curves(): o+=f'C{_n(c.control1.x)} {_n(c.control1.y)} {_n(c.control2.x)} {_n(c.control2.y)} {_n(c.end.x)} {_n(c.end.y)}'
    return o
class Box:
    """Moves a drawing from its own size into the 46 px box."""
    def __init__(s,w,h,size=46,cx=None,cy=None): s.k=size/max(w,h); s.cx=w/2 if cx is None else cx; s.cy=h/2 if cy is None else cy
    def __call__(s,d,sub=None):
        p=Path(d)*Matrix(s.k,0,0,s.k,-s.cx*s.k,-s.cy*s.k); p.reify()
        if sub is not None: p=[x for i,q in enumerate(p.as_subpaths()) if i in sub for x in Path(q)]
        return fmt(p)
    def x(s,v): return (v-s.cx)*s.k
    def y(s,v): return (v-s.cy)*s.k
def P(d,fill,cls='',extra=''): return f'<path{" class="+chr(34)+"a "+cls+chr(34) if cls else ""} fill="{fill}"{extra} d="{d}"/>'
def G(cls,inner,extra=''): return f'<g class="a {cls}"{extra}>{inner}</g>'

# ---- moves -------------------------------------------------------------------
T=24.0           # seconds for one full round of the street
SLOTS=(.011,.43) # each tool moves right after its light comes on, and once more later
LEN=.095         # one move takes about 2.3 s
KF={}; ORIGIN={}
def act(name,frames,rest='transform:none',ease='cubic-bezier(.45,0,.2,1)',origin=None,slots=SLOTS,length=LEN):
    """frames: (time 0..1, css, easing up to the next frame)"""
    k=f'0%{{{rest}}}'
    for s in slots:
        for f in frames:
            t,css=f[0],f[1]; e=f[2] if len(f)>2 else ease
            k+=f'{(s+t*length)*100:.2f}%{{{css};animation-timing-function:{e}}}'
    KF[name]=k+f'100%{{{rest}}}'
    if origin: ORIGIN[name]=f'{_n(origin[0])}px {_n(origin[1])}px'
OUT='cubic-bezier(.2,.8,.3,1)'; IN='cubic-bezier(.5,0,.9,.4)'; BACK='cubic-bezier(.3,1.5,.5,1)'; IO='cubic-bezier(.5,0,.3,1)'; LIN='linear'
ICONS={}
def icon(key,label,light,svg,dress='plain'): ICONS[key]=dict(label=label,light=light,svg=svg,dress=dress)
def tr(x=0,y=0,r=0,sx=None,sy=None,k=0):
    o='transform:'
    if x or y: o+=f'translate({_n(x)}px,{_n(y)}px) '
    if r: o+=f'rotate({_n(r)}deg) '
    if k: o+=f'skewX({_n(k)}deg) '
    if sx is not None: o+=f'scale({_n(sx)},{_n(sx if sy is None else sy)})'
    o=o.strip(); return o if o!='transform:' else 'transform:none'

# Python: the two snakes slide apart, turn round each other and lock again
b=Box(256,255); p=paths(body(L,'python'))
act('py',[(0,tr()),(.18,tr(),IO),(.78,tr(r=360)),(.781,tr()),(1,tr())])
act('pyA',[(0,tr(),OUT),(.18,tr(-3.6,-3.6),IO),(.74,tr(-3.6,-3.6),BACK),(1,tr())])
act('pyB',[(0,tr(),OUT),(.18,tr(3.6,3.6),IO),(.74,tr(3.6,3.6),BACK),(1,tr())])
icon('python','Python','warm',G('py',P(b(p[0][1]),'url(#pyA)','pyA')+P(b(p[1][1]),'url(#pyB)','pyB')),'curtain-denim')

# Java: steam rises from the cup
b=Box(128,128,47); p=[x[1] for x in paths(dev('java/java-original'))]
steam=[(0,'transform:none;opacity:1',IN),(.22,'transform:translate(1.2px,-6px) skewX(-7deg);opacity:0'),(.23,'transform:translate(-1px,6px) skewX(8deg);opacity:0',OUT),(.46,'transform:none;opacity:1',IN),(.68,'transform:translate(1.2px,-6px) skewX(-7deg);opacity:0'),(.69,'transform:translate(-1px,6px) skewX(8deg);opacity:0',OUT),(1,'transform:none;opacity:1')]
act('jvA',steam,'transform:none;opacity:1'); act('jvB',[(min(1,t+.1) if 0<t<1 else t,*r) for t,*r in steam],'transform:none;opacity:1')
icon('java','Java','warm',''.join(P(b(d),'#0074BD') for i,d in enumerate(p) if i in(0,2,4))+P(b(p[1]),'#EA2D2E','jvB')+P(b(p[3]),'#EA2D2E','jvA'),'blind')

# C: the letter turns once inside its hexagon
b=Box(256,288,46); p=paths(body(L,'c'))
act('cR',[(0,tr(),'cubic-bezier(.6,-.2,.2,1.15)'),(.7,tr(r=360)),(.701,tr()),(1,tr())])
icon('c','C','cool',P(b(p[0][1]),'#A9B9CB')+P(b(p[1][1]),'#7F8B99')+P(b(p[2][1]),'#fff','cR'),'plain')

# C++: plus, plus
b=Box(256,288,46); p=paths(body(L,'c-plusplus')); w=b(p[4][1]); 
subs=[fmt(Path(q)) for q in Path(w).as_subpaths()]
from svgelements import Path as _P
plus=[s for s in subs if (_P(s).bbox()[2]-_P(s).bbox()[0])<6]; big=[s for s in subs if s not in plus]
plus.sort(key=lambda s:_P(s).bbox()[0])
def mid(s): q=_P(s).bbox(); return (q[0]+q[2])/2,(q[1]+q[3])/2
for i,s in enumerate(plus):
    q=.05+.3*i; act('pp'+'AB'[i],[(0,tr()),(q,tr(),OUT),(q+.12,tr(0,-2.2,0,1.75),IO),(q+.34,tr()),(1,tr())],origin=mid(s))
icon('cpp','C++','warm',P(b(p[0][1]),'#649AD2')+P(b(p[1][1]),'#004482')+P(b(p[2][1]),'#1A4674')+P(b(p[3][1]),'#01589C')+P(''.join(big),'#fff')+P(plus[0],'#fff','ppA')+P(plus[1],'#fff','ppB'),'transom')

# JavaScript: J hops, S hops
b=Box(256,256,41); p=paths(body(L,'javascript')); d=p[1][1]
hop=lambda q:[(0,tr()),(q,tr(sx=1.08,sy=.86),OUT),(q+.17,tr(0,-11,-6),IN),(q+.34,tr(sx=1.1,sy=.84),OUT),(q+.48,tr()),(1,tr())]
js=[b(d,[0]),b(d,[1])]
for i,s in enumerate(js):
    q=_P(s).bbox(); act('js'+'AB'[i],hop(.02+.26*i),origin=((q[0]+q[2])/2,q[3]))
icon('javascript','JavaScript','warm',P(b(p[0][1]),'#F7DF1E')+P(js[0],'#111','jsA')+P(js[1],'#111','jsB'),'plain')

# TypeScript: the letters drop into their exact places
b=Box(256,256,41); p=paths(body(L,'typescript-icon')); d=p[1][1]
act('tsA',[(0,'transform:none;opacity:1',IN),(.14,'transform:translateY(5px);opacity:0'),(.16,'transform:translateY(-34px);opacity:0','step-end'),(.22,'transform:translateY(-34px);opacity:1','cubic-bezier(.4,0,.6,1.35)'),(.5,'transform:none;opacity:1'),(1,'transform:none;opacity:1')],'transform:none;opacity:1')
act('tsB',[(0,'transform:none;opacity:1',IN),(.14,'transform:translateY(5px);opacity:0'),(.16,'transform:translateY(-34px);opacity:0','step-end'),(.42,'transform:translateY(-34px);opacity:1','cubic-bezier(.4,0,.6,1.35)'),(.72,'transform:none;opacity:1'),(1,'transform:none;opacity:1')],'transform:none;opacity:1')
icon('typescript','TypeScript','warm',P(b(p[0][1]),'#3178C6')+'<g clip-path="url(#tsc)">'+P(b(d,[1]),'#fff','tsA')+P(b(d,[0]),'#fff','tsB')+'</g>','curtain-brick')

# HTML: the shield opens like a page
b=Box(128,128,47); p=[x[1] for x in paths(dev('html5/html5-original'))]
act('htA',[(0,tr(),IN),(.24,tr(sx=0,sy=1),OUT),(.52,tr(sx=1.06,sy=1),IO),(.7,tr()),(1,tr())]); act('htB',[(0,tr()),(.2,tr(),IN),(.44,tr(sx=0,sy=1),OUT),(.74,tr(sx=1.06,sy=1),IO),(.92,tr()),(1,tr())])
half='M19.037 113.876L9.032 1.661H64.4V126.23L63.933 126.339z'; halfR='M64 1.661H118.968L108.952 113.859L63.933 126.339L64 126.3z'
icon('html','HTML','cool',G('htA',P(b(half),'#E44D26')+P(b(p[2]),'#EBEBEB'))+G('htB',P(b(halfR),'#E44D26')+P(b(p[1]),'#F16529')+P(b(p[3]),'#fff')),'blind')

# CSS: the letters come down in a cascade
b=Box(128,128,41); p=[x[1] for x in paths(dev('css/css-original'))]
for i in range(3):
    q=.02+.1*i; act('cs'+'ABC'[i],[(0,tr()),(q,tr(),IN),(q+.16,tr(0,12)),(q+.161,tr(0,-32),'cubic-bezier(.3,.7,.4,1.3)'),(q+.52,tr()),(1,tr())])
icon('css','CSS','warm',P(b(p[0]),'#663399')+f'<g clip-path="url(#cssc)">'+''.join(P(b(p[1],[i]),'#fff','cs'+'ABC'[i]) for i in range(3))+'</g>','transom')
CSS_CLIP=b(p[0])

# React: always turning, with a quick spin and a beat in the middle
b=Box(128,128,47); d=paths(dev('react/react-original')); 
act('reB',[(0,tr(),OUT),(.18,tr(sx=1.5),IO),(.4,tr(sx=.9),IO),(.58,tr(sx=1.3),IO),(.8,tr()),(1,tr())])
act('reA',[(0,tr(),IO),(.85,tr(r=360)),(.851,tr()),(1,tr())])
icon('react','React','night',f'<g class="spin">{G("reA",P(b(d[0][1]),"#61DAFB"))}</g><circle class="a reB" r="4.2" fill="#61DAFB"/>','plain')

# Next.js: the N is drawn again
b=Box(128,128,45); p=[x[1] for x in paths(dev('nextjs/nextjs-original'))]
act('nxA',[(0,'transform:none;opacity:1',IN),(.16,'transform:translate(7px,9px);opacity:0'),(.18,'transform:translate(-9px,-12px);opacity:0',OUT),(.55,'transform:none;opacity:1'),(1,'transform:none;opacity:1')],'transform:none;opacity:1')
act('nxB',[(0,tr(),IN),(.14,tr(sx=1,sy=0)),(.5,tr(sx=1,sy=0),OUT),(.86,tr()),(1,tr())],origin=(b.x(86),b.y(38.4)))
icon('nextjs','Next.js','cool','<circle r="22.5" fill="#000"/>'+P(b(p[0]),'url(#nxA)','nxA')+P(b(p[1]),'url(#nxB)','nxB'),'curtain-olive')

# Tailwind: a gust moves both waves
b=Box(128,128,49); d=paths(dev('tailwindcss/tailwindcss-original'))[0][1]
gust=lambda q:[(0,tr()),(q,tr(),IO),(q+.2,tr(5.5,-1,0,1.06,.9,-14),IO),(q+.42,tr(-3,.6,0,.97,1.05,9),IO),(q+.62,tr(1,0,0,None,None,-3),IO),(q+.74,tr()),(1,tr())]
act('twA',gust(.02)); act('twB',gust(.14))
icon('tailwind','Tailwind CSS','night',P(b(d,[0]),'#38BDF8','twA')+P(b(d,[1]),'#38BDF8','twB'),'plain')

# Node.js: a light runs round the hexagon like an event loop, then the letters answer
b=Box(256,289,48); d=paths(body(L,'nodejs-icon'))[0][1]
hx=[(0,-22.4),(19.4,-11.2),(19.4,11.2),(0,22.4),(-19.4,11.2),(-19.4,-11.2)]
def rnd(pts,r=3):
    o='';n=len(pts)
    for i in range(n):
        x,y=pts[i];x0,y0=pts[i-1];x1,y1=pts[(i+1)%n]
        l0=((x0-x)**2+(y0-y)**2)**.5;l1=((x1-x)**2+(y1-y)**2)**.5
        o+=f'{"M" if i==0 else "L"}{_n(x+(x0-x)*r/l0)} {_n(y+(y0-y)*r/l0)}Q{_n(x)} {_n(y)} {_n(x+(x1-x)*r/l1)} {_n(y+(y1-y)*r/l1)}'
    return o+'Z'
act('ndR',[(0,'stroke-dashoffset:0;opacity:0','step-end'),(.02,'stroke-dashoffset:0;opacity:1','cubic-bezier(.5,0,.5,1)'),(.74,'stroke-dashoffset:-262;opacity:1','step-end'),(.75,'stroke-dashoffset:0;opacity:0'),(1,'stroke-dashoffset:0;opacity:0')],'stroke-dashoffset:0;opacity:0')
act('ndS',[(0,tr()),(.66,tr(),OUT),(.76,tr(0,-1.5,0,1.14),BACK),(.96,tr()),(1,tr())],origin=(6,1))
icon('nodejs','Node.js','warm',P(b(d,[0]),'#539E43')+f'<path class="a ndR" opacity="0" d="{rnd(hx)}" fill="none" stroke="#D9F7C8" stroke-width="2.9" stroke-linecap="round" stroke-dasharray="13 118"/>'+P(b(d,[1]),'#539E43','ndS'),'plant-l')

# FastAPI: the bolt strikes and the circle answers
b=Box(256,256,45)
bolt='M121.33 230.605V150.317H76.699L140.827 25.395V105.683H183.793z'
act('faB',[(0,'transform:none;opacity:1',IN),(.1,'transform:translate(-9px,18px);opacity:0'),(.2,'transform:translate(12px,-27px);opacity:0','step-end'),(.24,'transform:translate(12px,-27px);opacity:1','cubic-bezier(.7,0,1,.6)'),(.34,'transform:none;opacity:1'),(1,'transform:none;opacity:1')],'transform:none;opacity:1')
act('faR',[(0,'transform:scale(1);opacity:0'),(.33,'transform:scale(1);opacity:.75',OUT),(.8,'transform:scale(1.5);opacity:0'),(1,'transform:scale(1);opacity:0')],'transform:scale(1);opacity:0')
act('faC',[(0,tr()),(.33,tr(),OUT),(.4,tr(sx=.9),BACK),(.7,tr()),(1,tr())])
icon('fastapi','FastAPI','warm','<circle class="a faR" opacity="0" r="22.5" fill="none" stroke="#009688" stroke-width="2.5"/>'+G('faC','<circle r="22.5" fill="#009688"/>'+f'<g clip-path="url(#c225)">{P(b(bolt),"#fff","faB")}</g>'),'blind')

# PostgreSQL: the elephant nods
b=Box(256,264,47); p=paths(body(L,'postgresql'))
act('pg',[(0,tr(),IO),(.16,tr(0,1,9),IO),(.34,tr(0,-1,-7),IO),(.52,tr(0,1,8),IO),(.7,tr(0,0,-3),IO),(.86,tr()),(1,tr())],origin=(8,18))
icon('postgresql','PostgreSQL','warm',G('pg',''.join(P(b(q),c) for (_,q),c in zip(p,['#0B1016','#336791','#fff','#fff','#fff']))),'curtain-denim')

# SQLite: the feather writes
b=Box(128,128,46); p=[x[1] for x in paths(dev('sqlite/sqlite-original'))]
act('sq',[(0,tr(),IO)]+[(.1+.11*i,tr([1.4,-2.6,1.2,-2.8,1,-1.6][i],[-1.8,-.6,-1.6,-.4,-1.4,-.6][i],[7,-7,6,-6,5,-4][i]),IO) for i in range(6)]+[(.84,tr()),(1,tr())],origin=(b.x(71),b.y(126)))
icon('sqlite','SQLite','cool',P(b(p[0]),'#0B7FCC')+P(b(p[1]),'url(#sqA)')+P(b(p[2]),'#003956','sq'),'transom')

# MongoDB: a leaf in the wind
b=Box(256,549,50); p=paths(body(L,'mongodb-icon')); d=p[0][1]
act('mg',[(0,tr(),IO),(.16,tr(r=15),IO),(.34,tr(r=-12),IO),(.52,tr(r=8),IO),(.7,tr(r=-5),IO),(.86,tr()),(1,tr())],origin=(0,25))
icon('mongodb','MongoDB','night',G('mg',P(b(d),'#01EC64',extra=' fill-rule="evenodd"')),'plant-r')

# Raspberry Pi: the berry bounces, the leaves flap
b=Box(128,128,47); p=[x[1] for x in paths(dev('raspberrypi/raspberrypi-original'))]
act('rp',[(0,tr(),IN),(.1,tr(sx=1.12,sy=.84),OUT),(.28,tr(0,-8,0,.93,1.1),IN),(.46,tr(sx=1.13,sy=.83),OUT),(.6,tr(0,-2,0,.97,1.04),IO),(.74,tr(sx=1.03,sy=.96),IO),(.88,tr()),(1,tr())],origin=(0,23))
icon('raspberrypi','Raspberry Pi','warm',G('rp',P(b(p[0]),'#0B0A0D')+P(b(p[1]),'#63C54D')+P(b(p[2]),'#C51850')),'plain')

# Arduino: current runs round the loop, minus and plus blink
b=Box(24,24,47); d=re.search(r'd="([^"]+)"',body(SI,'arduino')).group(1); n=len(list(Path(d).as_subpaths()))
subs=[b(d,[i]) for i in range(n)]
w=lambda s:_P(s).bbox()[2]-_P(s).bbox()[0]
sign=[s for s in subs if w(s)<9]; ring=[s for s in subs if s not in sign]; sign.sort(key=lambda s:_P(s).bbox()[0])
R=7.9; X=11.6
loop=f'M0 0C{_n(-3.1)} {_n(-5.2)} {_n(-7)} {_n(-R)} {_n(-X)} {_n(-R)}A{R} {R} 0 0 0 {_n(-X)} {R}C-7 {R} -3.1 5.2 0 0C3.1 -5.2 7 {_n(-R)} {X} {_n(-R)}A{R} {R} 0 0 1 {X} {R}C7 {R} 3.1 5.2 0 0Z'
act('ar',[(0,'stroke-dashoffset:0;opacity:0','step-end'),(.03,'stroke-dashoffset:0;opacity:1',LIN),(.92,'stroke-dashoffset:-203;opacity:1','step-end'),(.93,'stroke-dashoffset:0;opacity:0'),(1,'stroke-dashoffset:0;opacity:0')],'stroke-dashoffset:0;opacity:0')
act('arM',[(0,tr()),(.18,tr(),OUT),(.26,tr(sx=1.35),IO),(.4,tr()),(1,tr())],origin=mid(sign[0])); act('arP',[(0,tr()),(.62,tr(),OUT),(.7,tr(sx=1.35),IO),(.84,tr()),(1,tr())],origin=mid(sign[1]))
icon('arduino','Arduino','warm',P(''.join(ring),'#00979D',extra=' fill-rule="evenodd"')+f'<path class="a ar" opacity="0" d="{loop}" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="9 92.5"/>'+P(sign[0],'#00979D','arM')+P(sign[1],'#00979D','arP'),'curtain-brick')

# ESP32 (Espressif): the waves go out one after another
b=Box(24,24,45); d=re.search(r'd="([^"]+)"',body(SI,'espressif')).group(1); subs=[b(d,[i]) for i in range(len(list(Path(d).as_subpaths())))]
subs.sort(key=lambda s:(mid(s)[0]-b.x(6.2))**2+(mid(s)[1]-b.y(17.9))**2)
ESP=[]
for i,s in enumerate(subs):
    q=.02+.09*i; nm='es'+'ABCDEFG'[i]
    act(nm,[(0,'opacity:1'),(q,'opacity:1',OUT),(q+.05,'opacity:.12',IO),(q+.2,'opacity:1'),(min(q+.42,.9),'opacity:1',OUT),(min(q+.47,.93),'opacity:.12',IO),(1,'opacity:1')],'opacity:1'); ESP.append(P(s,'#E7352C',nm))
icon('esp32','ESP32','cool',''.join(ESP),'plain')

# OpenCV: three rings turn like a lens
b=Box(128,128,45,cy=64); p=[x[1] for x in paths(dev('opencv/opencv-original'))]
cen=[(97.46,92.8),(30.57,92.98),(63.45,35.43)]
for i,nm in enumerate(['cvB','cvC','cvA']):
    q=[.26,.5,.02][i]; act(nm,[(0,tr()),(q,tr(),'cubic-bezier(.6,0,.2,1.1)'),(q+.42,tr(r=360)),(q+.421,tr()),(1,tr())],origin=(b.x(cen[i][0]),b.y(cen[i][1])))
icon('opencv','OpenCV','warm',P(b(p[0]),'#128DFF','cvB')+P(b(p[1]),'#6CC644','cvC')+P(b(p[2]),'#FF2A44','cvA'),'transom')

# CoppeliaSim: no open icon exists, so this is a small robot arm of our own that lifts a block
ink='#12171F'; am='#E88D23'
act('coA',[(0,tr(),IO),(.22,tr(r=16),IO),(.36,tr(r=16),IO),(.62,tr(r=-34),IO),(.74,tr(r=-34),IO),(1,tr())],origin=(-9,15))
act('coB',[(0,tr(),IO),(.22,tr(r=22),IO),(.36,tr(r=22),IO),(.62,tr(r=30),IO),(.74,tr(r=30),IO),(1,tr())],origin=(-3,-8))
arm=(f'<path d="M-20 22v-3.5q0-4 4-4h14q4 0 4 4V22z" fill="#2B3B4E"/>'
 +G('coA',f'<path d="M-9 15L-3-8" stroke="{am}" stroke-width="7" stroke-linecap="round"/>'
   +G('coB',f'<path d="M-3-8L14-3" stroke="{am}" stroke-width="5.6" stroke-linecap="round"/><path d="M14-3v5m-4.5 6.500V4.200q0-2.200 2.200-2.200h4.600q2.200 0 2.200 2.200V8.500" stroke="{ink}" stroke-width="2.400" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="10.700" y="6.600" width="6.600" height="6.600" rx="1" fill="#00979D"/><circle cx="-3" cy="-8" r="4.300" fill="{ink}"/><circle cx="-3" cy="-8" r="1.500" fill="#FCF0D8"/>')
   +f'<circle cx="-9" cy="15" r="4.800" fill="{ink}"/><circle cx="-9" cy="15" r="1.700" fill="#FCF0D8"/>'))
icon('coppelia','CoppeliaSim','cool',arm,'blind')

# Linux: Tux waddles
b=Box(256,295,49); src=body(L,'linux-tux'); pp=[(re.search(r'fill="([^"]+)"',t),re.search(r'transform="translate\(10\)"',t),d) for t,d in paths(src)]
def tx(i,fill,extra=''):
    f,m,d=pp[i]; 
    if m: q=Path(d)*Matrix(1,0,0,1,10,0); q.reify(); d=q.d()
    return P(b(d),fill,extra=extra)
# order in the source: 0 shadow,1 body,2 wing light,3 wing,4 shine,5 eye,6 eye,7 pupils,8,9 shine,10 belly,11 side light,12 side,13.. shine, feet, beak
TUX=[(1,'#0B0A0D'),(3,'#0B0A0D'),(5,'#fff'),(6,'#fff'),(7,'#0B0A0D'),(10,'#F6EBDD'),(12,'#0B0A0D')]
tux=''.join(tx(i,f) for i,f in TUX)
feet=[i for i,(f,m,d) in enumerate(pp) if f and f.group(1) in('url(#SVG83oHF3vg)','url(#SVGehok0c3p)')]; beak=[i for i,(f,m,d) in enumerate(pp) if f and f.group(1)=='url(#SVGp3HnSbuR)'][0]
flip=[i for i,(f,m,d) in enumerate(pp) if d.startswith('M209.588')][0]
tux+=''.join(tx(i,'#FFB81C',' stroke="#D9831F" stroke-width=".9"') for i in feet)+tx(flip,'#0B0A0D')+tx(beak,'#FFB81C',' stroke="#D9831F" stroke-width=".6"')
act('tu',[(0,tr(),IO)]+[(.09+.105*i,tr([3,-3][i%2]*.8,-1.2,[9,-9][i%2]),IO) for i in range(7)]+[(.9,tr()),(1,tr())],origin=(0,23))
icon('linux','Linux','warm',G('tu',tux),'plain')

# Ubuntu: the circle of friends turns
b=Box(256,256,45); p=paths(body(L,'ubuntu'))
act('ub',[(0,tr(),'cubic-bezier(.6,-.25,.2,1.2)'),(.82,tr(r=360)),(.821,tr()),(1,tr())])
icon('ubuntu','Ubuntu','cool',P(b(p[0][1]),'#E95420')+P(b(p[1][1]),'#fff','ub'),'curtain-denim')

# Apple: the leaf flicks, the apple hops
b=Box(128,128,46,cx=62,cy=64); d=paths(dev('apple/apple-original'))[0][1]
act('apA',[(0,tr(),IN),(.08,tr(sx=1.07,sy=.9),OUT),(.24,tr(0,-6.5,-5),IN),(.4,tr(sx=1.08,sy=.89),OUT),(.56,tr()),(1,tr())],origin=(0,22))
act('apL',[(0,tr(),IO),(.3,tr(r=-28),IO),(.48,tr(r=22),IO),(.64,tr(r=-12),IO),(.8,tr()),(1,tr())],origin=(b.x(65),b.y(30)))
icon('macos','macOS','cool',G('apA',P(b(d,[0]),'#0B0A0D')+P(b(d,[1]),'#0B0A0D','apL')),'blind')

# Git: a commit travels up the branch
b=Box(128,128,47); d=paths(dev('git/git-original'))[0][1]
base=(b.x(64.3),b.y(89.3)); top=(b.x(64.3),b.y(37.9)); side=(b.x(90),b.y(63.8))
vec=lambda q:tr(q[0]-base[0],q[1]-base[1])
act('gtA',[(0,'transform:none;opacity:0','step-end'),(.04,'transform:none;opacity:1',IO),(.42,vec(top)+';opacity:1',IO),(.8,vec(side)+';opacity:1',OUT),(.96,vec(side)+';opacity:0'),(1,'transform:none;opacity:0')],'transform:none;opacity:0')
def pop(q,at): return [(0,tr()),(at,tr(),OUT),(at+.07,tr(sx=1.4),IO),(at+.22,tr()),(1,tr())]
act('gt1',pop(base,.02),origin=base); act('gt2',pop(top,.4),origin=top); act('gt3',pop(side,.77),origin=side)
dot=lambda q,c:f'<circle class="a {c}" cx="{_n(q[0])}" cy="{_n(q[1])}" r="3.45" fill="#fff"/>'
sol=b(d); 
icon('git','Git','warm',f'<path d="M0-22.6L22.600 0L0 22.600L-22.600 0z" fill="#fff" transform="scale(.8)"/>'+P(sol,'#F34F29')+dot(base,'gt1')+dot(top,'gt2')+dot(side,'gt3')+f'<circle class="a gtA" cx="{_n(base[0])}" cy="{_n(base[1])}" r="2.500" fill="#12171F" opacity="0"/>','plant-l')

# GitHub: ducks below the window sill and peeks back
b=Box(256,250,45); d=paths(body(L,'github-icon'))[0][1]; n=len(list(Path(d).as_subpaths()))
act('gh',[(0,tr(),IN),(.16,tr(0,56)),(.4,tr(0,56),OUT),(.52,tr(0,27),IO),(.62,tr(0,27,-7),IO),(.72,tr(0,27,7),IO),(.8,tr(0,27),'cubic-bezier(.3,1.4,.5,1)'),(.98,tr()),(1,tr())])
icon('github','GitHub','warm',P(b(d,[0]),'#161614','gh'),'plain')

# VS Code: folds shut and opens again
b=Box(256,256,60); p=paths(body(SK,'vscode-light')); 
act('vsA',[(0,tr(),IN),(.18,tr(-10,-9)+';opacity:0'),(.2,tr(-10,-9)+';opacity:0',OUT),(.46,tr()+';opacity:1'),(1,tr()+';opacity:1')],'transform:none;opacity:1')
act('vsB',[(0,tr(),IN),(.18,tr(-10,9)+';opacity:0'),(.32,tr(-10,9)+';opacity:0',OUT),(.58,tr()+';opacity:1'),(1,tr()+';opacity:1')],'transform:none;opacity:1')
act('vsC',[(0,tr(),IN),(.16,tr(sx=0,sy=1)),(.54,tr(sx=0,sy=1),'cubic-bezier(.3,1.4,.5,1)'),(.8,tr()),(1,tr())],origin=(b.x(180),0))
icon('vscode','VS Code','cool',P(b(p[0][1]),'#2489CA','vsA')+G('vsB',P(b(p[1][1]),'#1070B3')+P(b(p[2][1]),'#0877B9'))+P(b(p[3][1]),'#3C99D4','vsC'),'transom')

# Postman: flies off with the request and comes back with the answer
b=Box(256,256,45); p=paths(body(L,'postman-icon')); 
fl=lambda t:re.search(r'fill="([^"]+)"',t).group(1)
act('po',[(0,tr(),IN),(.22,tr(38,-38)),(.221,tr(-40,40)),(.42,tr(-40,40),'cubic-bezier(.2,.8,.3,1.08)'),(.76,tr()),(1,tr())])
icon('postman','Postman','warm','<circle r="22.500" fill="#FF6C37"/>'+f'<g clip-path="url(#c225)">{G("po","".join(P(b(d),fl(t)) for t,d in p[1:]))}</g>','curtain-olive')

ORDER=['python','java','c','cpp','javascript','typescript','html','css','react','nextjs','tailwind','nodejs','fastapi','postman','postgresql','sqlite','mongodb','raspberrypi','arduino','esp32','opencv','coppelia','linux','ubuntu','macos','git','github','vscode']
assert len(ORDER)==28 and set(ORDER)==set(ICONS)
DEFS=('<linearGradient id="pyA" x1=".13" y1=".12" x2=".8" y2=".78"><stop stop-color="#387EB8"/><stop offset="1" stop-color="#366994"/></linearGradient>'
 '<linearGradient id="pyB" x1=".19" y1=".2" x2=".9" y2=".88"><stop stop-color="#FFE052"/><stop offset="1" stop-color="#FFC331"/></linearGradient>'
 '<linearGradient id="nxA" x1=".58" y1=".62" x2=".94" y2=".98"><stop stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
 '<linearGradient id="nxB" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
 '<linearGradient id="sqA" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#95D7F4"/><stop offset=".92" stop-color="#0F7FCC"/></linearGradient>'
 '<clipPath id="tsc"><rect x="-20.5" y="-20.5" width="41" height="41" rx="3.2"/></clipPath>'
 f'<clipPath id="cssc"><path d="{CSS_CLIP}"/></clipPath><clipPath id="c225"><circle r="22.5"/></clipPath>')
def css(used=None):
    o=f'.a{{animation:0s linear var(--d) infinite both;animation-duration:{T:g}s}}.spin{{animation:spin 16s linear infinite}}@keyframes spin{{to{{transform:rotate(360deg)}}}}'
    for k,v in KF.items(): o+=f'.{k}{{animation-name:{k}{";transform-origin:"+ORIGIN[k] if k in ORIGIN else ""}}}@keyframes {k}{{{v}}}'
    return o
if __name__=='__main__': print({k:len(v['svg']) for k,v in ICONS.items()}, sum(len(v['svg']) for v in ICONS.values()), len(css()))
