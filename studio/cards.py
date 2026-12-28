"""Intro panel, buttons and project cards."""
import os, sys, math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lettering import line, wrap, width, outline, _n, Glyphs
GL=[Glyphs('t')]
def small(style,text,size,x,y,fill,anchor='start'): return f'<g fill="{fill}">{GL[0].text(style,text,size,x,y,anchor)}</g>'
INK='#0B0A0D'; WALL='#12171F'; WALL0='#10151D'; CREAM='#FCF0D8'; SAND='#C9BBA6'; TAUPE='#7D716C'; TAUPE2='#9C8F88'; STEEL='#2B3B4E'; DENIM='#3A506A'; AMBER='#E88D23'
O=f' stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"'
RM='@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
def rect(x,y,w,h,f,e=''): return f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" fill="{f}"{e}/>'
def doc(W,H,title,css,body,defs=''):
    defs+=''.join(GL[0].defs); GL[0]=Glyphs('t')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{title}</title><style>{css}{RM}</style><defs>{defs}</defs>{body}</svg>'
# ---------------- intro: the wall goes on under the gif, a passing light shows its bricks ----------------
STATEMENT='I build robots, and the apps and servers behind them.'
def brickwall(W,H,bw=58,bh=21):
    d='';y=0;r=0
    while y<=H:
        d+=f'M0 {y}H{W}'; x=-(bw/2 if r%2 else 0)
        while x<W:
            if x>0: d+=f'M{_n(x)} {y}v{bh}'
            x+=bw
        y+=bh;r+=1
    return d
def intro(W,H,size,lines,x,y0,lh,sub,subsize,sy,sublh,dur):
    o=rect(0,0,W,H,WALL0)
    o+=f'<g class="lamp"><ellipse cx="0" cy="{_n(H*.46)}" rx="{_n(W*.3 if W>500 else W*.5)}" ry="{_n(H*.95)}" fill="url(#beam)"/></g>'
    o+=f'<path d="{brickwall(W,H)}" fill="none" stroke="{WALL0}" stroke-width="2"/>'
    o+=rect(0,0,W,3,INK)
    for i,l in enumerate(lines): o+=line('sign',l,size,x,y0+i*lh,CREAM)
    for i,l in enumerate(sub): o+=small('text',l,subsize,x+1,sy+i*sublh,SAND)
    css=f'.lamp{{transform:translateX({_n(W*.3)}px);animation:lamp {dur}s cubic-bezier(.45,.05,.55,.95) infinite}}@keyframes lamp{{0%{{transform:translateX({_n(-W*.45)}px)}}62%,100%{{transform:translateX({_n(W*1.45)}px)}}}}'
    defs='<radialGradient id="beam"><stop stop-color="#F6C678" stop-opacity=".34"/><stop offset=".45" stop-color="#E88D23" stop-opacity=".16"/><stop offset="1" stop-color="#E88D23" stop-opacity="0"/></radialGradient>'
    return doc(W,H,STATEMENT+' '+' '.join(sub),css,o,defs)
SUB='Computer science student at IIT Madras × VIT, in Chennai.'
def intro_desktop(): return intro(846,190,42,['I build robots, and the apps','and servers behind them.'],40,68,52,[SUB],18,159,24,11)
def intro_phone(): return intro(320,208,26,['I build robots,','and the apps and','servers behind them.'],20,45,35,['Computer science student at','IIT Madras × VIT, in Chennai.'],15.5,157,23,8)
# ---------------- buttons ----------------
def button(label,kind):
    W,H=150,46; f,t,d=(AMBER,INK,'#B9681A') if kind=='mail' else (DENIM,CREAM,'#273A50')
    ic=('<g transform="translate(24,21)" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><rect x="-9" y="-6.500" width="18" height="13" rx="1.500"/><path d="M-8.500-5.500L0 1.500l8.500-7"/></g>'%t if kind=='mail'
        else f'<g transform="translate(24,21)" fill="{t}"><circle cx="-6.200" cy="-6.300" r="2"/><path d="M-7.900-2.700h3.400V7.700h-3.400zM-1.900-2.700h3.300v1.500c.700-1.100 1.900-1.800 3.500-1.800 3.200 0 4.200 2 4.200 5.100v5.600H5.700V2.700C5.700 1.200 5.300.300 4 .300S1.500 1.200 1.500 2.800v4.900h-3.400z"/></g>')
    o=rect(1.5,1.5,W-3,H-3,d,f' rx="3" stroke="{INK}" stroke-width="3"')+f'<path d="M3 4.500a1.500 1.500 0 0 1 1.500-1.500h{W-9}a1.500 1.500 0 0 1 1.500 1.500V{H-8}H3z" fill="{f}"/>{ic}'
    o+=small('textb',label,17,(W+34)/2,27.2,t,'middle')
    return doc(W,H,label,'',o)
# ---------------- project cards ----------------
CW,CH,IH=416,312,192
def card(title,status,desc,tech,art,css='',defs='',field=AMBER):
    o=f'<g clip-path="url(#art)">{rect(0,0,CW,IH,field)}{art}</g>'+rect(0,IH,CW,CH-IH,WALL)+rect(0,IH-1.100,CW,2.200,INK)+text_block(title,status,desc,tech)
    return doc(CW,CH,f'{title}. {desc} {tech}. {status}.',css,o,f'<clipPath id="art"><rect width="{CW}" height="{IH}"/></clipPath>'+defs)
def text_block(title,status,desc,tech,x=22,y=IH):
    o=line('title',title,23,x,y+34,CREAM)+small('label',status,13,CW-x,y+33,AMBER,'end')
    L=wrap('text',desc,15,CW-2*x); assert len(L)<=2,(title,L)
    for i,l in enumerate(L): o+=small('text',l,15,x,y+58+i*20,'#E3D7C3')
    return o+small('label',tech,12.5,x,y+103,'#A2968A')
def mochi():
    art=rect(0,158,CW,40,'#A85A17')+rect(0,156.900,CW,2.200,INK)
    # laptop on the left, mug on the right
    art+=f'<g{O}><path d="M34 158L52 84h92l14 74z" fill="{TAUPE2}"/><path d="M26 158h142v5H26z" fill="{TAUPE}"/></g><circle cx="98" cy="122" r="6" fill="{TAUPE}"/>'
    art+=f'<g transform="translate(354,158)"><g{O}><path d="M22-28h6q9 0 9 8t-9 8h-6" fill="none" stroke-width="5.500"/><path d="M-20-38h42v30q0 8-8 8h-26q-8 0-8-8z" fill="{CREAM}"/></g><path d="M-19-28h40" stroke="{DENIM}" stroke-width="4"/><g fill="none" stroke="{CREAM}" stroke-width="3" stroke-linecap="round" opacity=".75"><path class="st s1" d="M-8-46c-5-6 5-9 0-16"/><path class="st s2" d="M9-46c-5-6 5-9 0-16"/></g></g>'
    # the robot
    cx,cy=226,96
    art+=(f'<g transform="translate({cx},{cy})"><g{O}><path d="M-34 52l-6 10h24l2-10zM34 52l6 10h-24l-2-10z" fill="#1A2029"/><path d="M-62-8C-62-46-40-62 0-62S62-46 62-8V22C62 46 48 56 0 56S-62 46-62 22z" fill="#2A323E"/></g>'
      f'<path d="M-52-20C-50-42-34-53-6-54" fill="none" stroke="#4A5667" stroke-width="3.500" stroke-linecap="round"/><circle r="47" cy="-2" fill="#05070A" stroke="{INK}" stroke-width="2.200"/><circle r="43.500" cy="-2" fill="none" stroke="#1B222C" stroke-width="2"/>'
      '<g class="look"><g class="open"><g class="lid"><rect x="-24" y="-18" width="17" height="27" rx="8" fill="#D6F5FB"/></g><g class="lid"><rect x="7" y="-18" width="17" height="27" rx="8" fill="#D6F5FB"/></g></g>'
      '<g class="joy" fill="none" stroke="#D6F5FB" stroke-width="6.500" stroke-linecap="round" opacity="0"><path d="M-25 0q9-13 18 0M7 0q9-13 18 0"/></g></g></g>')
    art+=f'<g fill="none" stroke="{INK}" stroke-width="3.200" stroke-linecap="round"><path class="sp p1" d="M299 76q8 13 0 26"/><path class="sp p2" d="M309 67q14 22 0 44"/></g>'
    css=('.look{animation:look 9s cubic-bezier(.5,0,.2,1) infinite}@keyframes look{0%,4%{transform:translate(-9px,5px)}22%{transform:translate(-9px,5px)}27%,64%{transform:none}69%,84%{transform:translate(8px,-3px)}90%,100%{transform:translate(-9px,5px)}}'
      '.lid{transform-box:fill-box;transform-origin:center;animation:lid 9s linear infinite}@keyframes lid{0%,11%{transform:none}12%{transform:scaleY(.08)}13.300%,24%{transform:none}25%{transform:scaleY(.08)}26.300%,70%{transform:none}71%{transform:scaleY(.08)}72.300%,74%{transform:none}75%{transform:scaleY(.08)}76.300%,100%{transform:none}}'
      '.open{animation:open 9s step-end infinite}@keyframes open{0%{opacity:1}38%{opacity:0}58%{opacity:1}}.joy{animation:joy 9s step-end infinite}@keyframes joy{0%{opacity:0}38%{opacity:1}58%{opacity:0}}'
      '.sp{opacity:0;animation:sp 9s linear infinite}.p2{animation-delay:.14s}@keyframes sp{0%,38%{opacity:0}40%{opacity:1}43%{opacity:.15}46%{opacity:1}49%{opacity:.15}52%{opacity:1}57%{opacity:0}100%{opacity:0}}'
      '.st{animation:st 3.200s ease-in-out infinite}.s2{animation-delay:-1.500s}@keyframes st{0%{transform:translateY(5px);opacity:0}40%{opacity:1}100%{transform:translateY(-8px);opacity:0}}')
    return card('MOCHI','In development','A desk robot with a face and a voice. It talks with you, and reacts when you tilt or shake it.','ESP32-S3, C++, its own voice server',art,css)
def trolley():
    F=DENIM
    art=rect(0,160,CW,40,'#26374A')+rect(0,158.900,CW,2.200,INK)
    # shelves behind
    art+=f'<g opacity=".55">'+''.join(rect(x,28,2.500,131,'#2C4058') for x in (18,120,296,398))+rect(18,62,102,3,'#2C4058')+rect(18,104,102,3,'#2C4058')+rect(296,62,102,3,'#2C4058')+rect(296,104,102,3,'#2C4058')+''.join(rect(x,y,w,h,c) for x,y,w,h,c in [(26,40,14,22,'#4C6684'),(44,46,18,16,'#58728F'),(68,36,12,26,'#4C6684'),(86,44,20,18,'#58728F'),(28,84,20,20,'#58728F'),(54,78,12,26,'#4C6684'),(72,86,22,18,'#4C6684'),(98,80,14,24,'#58728F'),(304,38,12,24,'#4C6684'),(322,46,22,16,'#58728F'),(350,40,14,22,'#4C6684'),(370,44,18,18,'#58728F'),(306,82,18,22,'#58728F'),(330,88,22,16,'#4C6684'),(358,78,12,26,'#58728F'),(376,84,14,20,'#4C6684')])+'</g>'
    item=lambda cls,inner:f'<g class="it {cls}">{inner}</g>'
    milk=f'<g{O}><path d="M-10-15L-6-23H6L10-15V15H-10z" fill="{CREAM}"/><path d="M-10-3h20v10h-20z" fill="#5C93B8"/><path d="M-10-15h20" fill="none"/></g>'
    box=f'<g{O}><path d="M-16-9h32v18h-32z" fill="#B5623F"/><path d="M-9-3h18v6h-18z" fill="{CREAM}" stroke-width="1.500"/></g>'
    jar=f'<g{O}><path d="M-10-8q0-4 3-5h14q3 1 3 5V13h-20z" fill="#7F9A4E"/><path d="M-8-19h16v6h-16z" fill="{TAUPE2}"/></g>'
    X=196
    tro=f'<g class="go"><g transform="translate({X},0)">'
    tro+=f'<g{O}><path d="M66 74L82 50h20" fill="none" stroke-width="8"/><path d="M66 74L82 50h20" fill="none" stroke="{TAUPE2}" stroke-width="4"/></g>'
    tro+=item('i1',milk)+item('i2',box)+item('i3',jar)
    tro+=(f'<g{O}><path d="M-66 78H66L52 134H-50z" fill="{TAUPE2}"/><path d="M-46 134l-4 14H54l-2-14" fill="none"/><g class="wh" style="transform-origin:-36px 152px"><circle cx="-36" cy="152" r="8.500" fill="#1A2029"/><path d="M-36 147.500v9" stroke="{TAUPE2}"/></g><g class="wh" style="transform-origin:42px 152px"><circle cx="42" cy="152" r="8.500" fill="#1A2029"/><path d="M42 147.500v9" stroke="{TAUPE2}"/></g></g>'
      f'<path d="M-60 91H60M-57 104H57M-54 117H54M-40 80l6 52M-14 80l3 52M14 80l-3 52M40 80l-6 52" stroke="{TAUPE}" stroke-width="2.400"/>'
      f'<g class="lidL"{O}><path d="M-68 74H0v6H-68z" fill="{AMBER}"/></g><g class="lidR"{O}><path d="M0 74H68v6H0z" fill="{AMBER}"/></g>')
    # bill screen on the handle
    tro+=f'<g transform="translate(112,42)"><g{O}><path d="M-32-17h64v34h-64z" fill="#0F1620"/></g>'
    for i,t in enumerate(['₹0','₹62','₹107','₹182']): tro+=f'<path class="b b{i}" fill="#8FE0A4" opacity="{1 if i==3 else 0}" d="{outline("num",t,19,0,6.500,"middle")}"/>'
    tro+='</g></g></g>'
    art+=tro
    D=12
    def drop(n,t0):
        a=t0/D*100; k=100/D
        return (f'.i{n}{{animation:i{n} {D}s linear infinite}}@keyframes i{n}{{0%{{transform:translate(0,-30px);opacity:1}}{_n(a)}%{{transform:translate(0,-30px);animation-timing-function:cubic-bezier(.5,0,.9,.6)}}{_n(a+.55*k)}%{{transform:translate(0,112px)}}100%{{transform:translate(0,112px)}}}}')
    lid=lambda s:'0%{transform:none}'+''.join(f'{_n((t-.25)/D*100)}%{{transform:none;animation-timing-function:cubic-bezier(.2,.8,.3,1)}}{_n((t+.05)/D*100)}%{{transform:rotate({s*78}deg)}}{_n((t+.62)/D*100)}%{{transform:rotate({s*78}deg);animation-timing-function:cubic-bezier(.4,0,.6,1.300)}}{_n((t+1.05)/D*100)}%{{transform:none}}' for t in (1.4,4.2,7))+'100%{transform:none}'
    bill=lambda a,b:f'0%{{opacity:{1 if a==0 else 0}}}'+(f'{_n(a/D*100)}%{{opacity:1}}' if a else '')+(f'{_n(b/D*100)}%{{opacity:0}}' if b<D else '')
    css=('.it{transform:translate(0,112px)}'+drop(1,1.4)+drop(2,4.2)+drop(3,7)+f'.lidL{{transform-origin:-68px 77px;animation:lL {D}s linear infinite}}.lidR{{transform-origin:68px 77px;animation:lR {D}s linear infinite}}@keyframes lL{{{lid(-1)}}}@keyframes lR{{{lid(1)}}}'
      f'.b{{animation:{D}s step-end infinite}}.b0{{animation-name:b0}}.b1{{animation-name:b1}}.b2{{animation-name:b2}}.b3{{animation-name:b3}}@keyframes b0{{{bill(0,2.500)}}}@keyframes b1{{{bill(2.500,5.300)}}}@keyframes b2{{{bill(5.300,8.100)}}}@keyframes b3{{{bill(8.100,12)}}}'
      f'.go{{animation:go {D}s cubic-bezier(.5,0,.3,1) infinite}}@keyframes go{{0%{{transform:translateX(-420px);animation-timing-function:cubic-bezier(.2,.7,.3,1)}}8%,81%{{transform:none;animation-timing-function:cubic-bezier(.6,0,.9,.5)}}92%,100%{{transform:translateX(420px)}}}}'
      f'.wh{{animation:wh {D}s linear infinite}}@keyframes wh{{0%{{transform:rotate(-900deg);animation-timing-function:cubic-bezier(.2,.7,.3,1)}}8%,81%{{transform:none;animation-timing-function:cubic-bezier(.6,0,.9,.5)}}92%,100%{{transform:rotate(900deg)}}}}')
    return card('Smart Trolley','Prototype','A supermarket trolley that opens its own lid, weighs what goes in and keeps the bill.','ESP32, FastAPI, PostgreSQL, Next.js',art,css,field=F)
def elevate():
    art=rect(0,0,CW,IH,'#0C131C'); ux,uy=9.1,4.55; ox,oy=208,33
    def pr(x,y,z=0): return ox+(x-y)*ux, oy+(x+y)*uy-z
    # heights: a person and a bag close by, a car further out, a block far away
    def z(x,y,s):
        cx,cy=x+s/2,y+s/2; h=2.2+1.2*math.sin(cx*.55)*math.cos(cy*.5)
        if s==1:
            if 11<=cx<13 and 13<=cy<15: h=34 if (11.0<=cx<13 and 13<=cy<14) else 26
            if 14<=cx<15.9 and 10<=cy<11: h=13
        if s==2 and 9<=cx<11.1 and 4.9<=cy<7.1: h=16
        if s==2 and 4.9<=cx<7.1 and 9<=cy<11.1: h=9
        if s==4 and cx<4 and cy<4: h=26
        if s==4 and cx<4 and 4<cy<8: h=12
        return h
    cells=[(x,y,1) for x in range(8,16) for y in range(8,16)]+[(x,y,2) for x in range(4,16,2) for y in range(4,16,2) if not(x>=8 and y>=8)]+[(x,y,4) for x in range(0,16,4) for y in range(0,16,4) if not(x>=4 and y>=4)]
    cells.sort(key=lambda c:(c[0]+c[1]+c[2]))
    RAMP=[(0,(255,226,160)),(.2,(240,166,62)),(.42,(214,98,52)),(.62,(150,62,72)),(.82,(82,66,104)),(1,(52,80,112))]
    def tone(t,k=1):
        t=max(0,min(1,t))
        for (a,ca),(b,cb) in zip(RAMP,RAMP[1:]):
            if t<=b: u=(t-a)/(b-a); return '#'+''.join(f'{int((p+(q-p)*u)*k):02X}' for p,q in zip(ca,cb))
    for x,y,s in cells:
        h=z(x,y,s); g=.12 if s==1 else .16; t=(math.hypot(16-(x+s/2),16-(y+s/2))-1)/19.5; a,b,c=tone(t),tone(t,.66),tone(t,.46)
        p=[pr(x+g,y+g,h),pr(x+s-g,y+g,h),pr(x+s-g,y+s-g,h),pr(x+g,y+s-g,h)]; q=[pr(x+s-g,y+g),pr(x+s-g,y+s-g),pr(x+g,y+s-g)]
        P=lambda L:'M'+'L'.join(f'{_n(u)} {_n(v)}' for u,v in L)+'z'
        art+=f'<path d="{P([p[3],p[2],q[1],q[2]])}" fill="{b}"/><path d="{P([p[1],p[2],q[1],q[0]])}" fill="{c}"/><path d="{P(p)}" fill="{a}"/>'
        d=math.hypot(16-(x+s/2),16-(y+s/2)); art+=f'<path class="w" style="animation-delay:{_n(d*.13)}s" d="{P(p)}" fill="#fff" opacity="0"/>'
    # the sensor at the near corner
    sx,sy=pr(16.7,16.7); art+=f'<g transform="translate({_n(sx)},{_n(sy)})"><circle r="4.500" fill="{CREAM}"/><circle class="pg" r="4.500" fill="none" stroke="{CREAM}" stroke-width="1.600"/></g>'
    css='.w{animation:w 4.500s linear infinite}@keyframes w{0%{opacity:0}2%{opacity:.75}16%{opacity:0}100%{opacity:0}}.pg{animation:pg 4.500s cubic-bezier(.2,.7,.3,1) infinite}@keyframes pg{0%{transform:scale(1);opacity:1}30%,100%{transform:scale(4);opacity:0}}'
    return card('ELEVATE-X','Prototype','Turns a camera view into a 2.5D map, with fine detail close by and less detail far away.','Python, OpenCV, YOLO, depth estimation',art,css,field='#0C131C')
def merged(title,pr,branch,commits,desc,phase):
    W,H=416,168; y0,y1=26,50; x0,x1=70,300
    path=f'M{x0} {y0}C{x0+22} {y0} {x0+18} {y1} {x0+42} {y1}H{x1-42}C{x1-18} {y1} {x1-22} {y0} {x1} {y0}'
    o=rect(0,0,W,H,WALL)+f'<path d="M0 {y0}H{W}" stroke="{TAUPE}" stroke-width="3"/>'
    for x in (28,352,392): o+=f'<circle cx="{x}" cy="{y0}" r="5" fill="{TAUPE2}" stroke="{WALL}" stroke-width="2.500"/>'
    o+=f'<path d="{path}" fill="none" stroke="#8A5516" stroke-width="3"/><path class="run" d="{path}" fill="none" stroke="{AMBER}" stroke-width="3.400" stroke-linecap="round" pathLength="100" stroke-dasharray="100 100"/>'
    o+=f'<circle cx="{x0}" cy="{y0}" r="5" fill="{TAUPE2}" stroke="{WALL}" stroke-width="2.500"/>'
    a,b=x0+58,x1-58
    for i in range(commits):
        x=(a+b)/2 if commits==1 else a+(b-a)*i/(commits-1); o+=f'<circle cx="{_n(x)}" cy="{y1}" r="5.500" fill="{AMBER}" stroke="{WALL}" stroke-width="2.500"/>'
    o+=f'<circle class="ring" cx="{x1}" cy="{y0}" r="9" fill="none" stroke="{AMBER}" stroke-width="2" opacity="0"/><circle cx="{x1}" cy="{y0}" r="10" fill="{AMBER}" stroke="{WALL}" stroke-width="2.500"/><path d="M{x1-4.200} {y0+.3}l3 3 5.600-6.200" fill="none" stroke="{INK}" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round"/>'
    o+=small('num',branch,11.5,(x0+x1)/2,y1+21,'#9A8E83','middle')
    o+=line('title',title,19,22,106,CREAM)+small('label',f'Merged, #{pr}',13,W-22,105,AMBER,'end')
    L=wrap('text',desc,14.5,W-44); assert len(L)<=2,L
    for i,l in enumerate(L): o+=small('text',l,14.5,22,129+i*19.5,'#E3D7C3')
    css=(f'.run{{animation:run 7s {phase}s cubic-bezier(.45,0,.4,1) infinite both}}@keyframes run{{0%,6%{{stroke-dashoffset:100}}48%,92%{{stroke-dashoffset:0;opacity:1}}97%{{stroke-dashoffset:0;opacity:0}}97.100%,100%{{stroke-dashoffset:100;opacity:0}}}}'
      f'.ring{{transform-origin:{x1}px {y0}px;animation:ring 7s {phase}s cubic-bezier(.2,.7,.3,1) infinite both}}@keyframes ring{{0%,45%{{transform:scale(1);opacity:0}}46%{{transform:scale(1);opacity:1}}70%,100%{{transform:scale(2.300);opacity:0}}}}')
    return doc(W,H,f'{title}, pull request {pr}, merged. {desc}',css,o)
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out')
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    for n,s in dict([('intro',intro_desktop()),('intro-phone',intro_phone()),('email',button('Email me','mail')),('linkedin',button('LinkedIn','in')),('mochi',mochi()),('trolley',trolley()),('elevate-x',elevate()),('pr-ums',merged('Universal Media Server',6475,'fix/arabic-language-flag',3,'Arabic had the flag of Argentina. Now it has Saudi Arabia’s, and a test keeps it that way.',0)),('pr-zap',merged('OWASP ZAP',9558,'fix/title-case-labels',2,'Reworded an option in the Alerts settings, so it reads as a proper sentence.',1.2))]).items():
        open(f'{OUT}/{n}.svg','w').write(s); print(n,len(s))
