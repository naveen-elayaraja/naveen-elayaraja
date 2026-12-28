"""The tools board: an apartment block at night. Every lit window is one tool."""
import random, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import icons as I
from icons import T,_n
from lettering import Glyphs
INK='#0B0A0D'; SKY='#0D1117'; WALL='#1C2632'; WALL2='#17202A'; LINE='#2A3746'; STEEL='#2B3B4E'; STEEL2='#40566E'; TAUPE='#7D716C'; TAUPE2='#9C8F88'; CREAM='#FCF0D8'; AMBER='#E88D23'
LABEL='#D8CAB4'
def rect(x,y,w,h,f,extra=''): return f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" fill="{f}"{extra}/>'
OUTL=f' stroke="{INK}" stroke-width="2"'
CUR={'denim':('#3F5A78','#33496380'),'brick':('#A8563F','#8A432F'),'olive':('#717B4C','#5C653C')}
CUR['denim']=('#3F5A78','#334963')
def dress_back(kind,light):
    if kind=='blind':
        a,b=('#E8CF9C','#CDB07A') if light=='warm' else ('#BFD0DA','#9DB3C0')
        return rect(-34,-34,68,9.5,a)+rect(-34,-25.500,68,2.200,b)+f'<path d="M25-23.300v9" stroke="{b}" stroke-width="1"/><circle cx="25" cy="-13.300" r="1.700" fill="{b}"/>'
    if kind.startswith('curtain'):
        a,b=CUR[kind.split('-')[1]]
        one=f'<path d="M-34-34h10.500c-.500 22-2 40-7 52c1.500 6 1 11 .500 16h-4z" fill="{a}"/><path d="M-30.500-34c0 20-.500 36-2.500 48M-26.800-34c-.200 16-1.200 30-3.400 41" stroke="{b}" stroke-width="1.100" fill="none"/>'
        return one+f'<g transform="scale(-1,1)">{one}</g>'
    if kind=='transom': return rect(-34,-27,68,2.6,TAUPE)+rect(-1.300,-34,2.600,8,TAUPE)
    return ''
def plant(side):
    x=-27 if side=='l' else 27
    return (f'<g transform="translate({x},39)"><path d="M0-7C-6-10-9-15-7.500-19C-3-18-.500-13 0-7C.500-14 3-19 7.500-20.500C9-15 5-10 0-7C1-10-2-16-1-22C3-20 2.500-12 0-7z" fill="#5F8F4E" stroke="{INK}" stroke-width="1"/>'
            f'<path d="M-5.500-7.500h11l-1.500 7.500h-8z" fill="#B5623F" stroke="{INK}" stroke-width="1.400" stroke-linejoin="round"/></g>')
SHIFT={'blind':3,'transom':3.4}
def window(cx,cy,ic,phase,order,sc=1):
    lt=ic['light']; k=ic['dress']; dy=SHIFT.get(k,0); s=f'<g transform="translate({_n(cx)},{_n(cy)}){f" scale({sc:g})" if sc!=1 else ""}" style="--d:{_n(-phase)}s;--i:{_n(order)}s">'
    s+=rect(-39,-39,78,78,TAUPE,OUTL)+f'<path d="M-36.500 37V-36.500H37" fill="none" stroke="{TAUPE2}" stroke-width="1.600"/>'
    s+=rect(-34,-34,68,68,f'url(#l{lt[0]})')
    s+=f'<g clip-path="url(#gl)">{dress_back(k,lt)}<g transform="translate(0,{dy})">{ic["svg"]}</g>'
    s+=rect(-34,-34,68,68,'#0A1626',f' class="a n{lt[0]}" opacity="0"')+rect(-34,-34,68,68,'#0A1626',' class="n0" opacity="0"')+'</g>'
    s+=f'<path d="M-34 34V-34H34V34z" fill="none" stroke="{INK}" stroke-width="1.600"/>'
    s+=rect(-43,39,86,6,TAUPE2,OUTL)
    if k.startswith('plant'): s+=plant(k[-1])
    return s+'</g>'
def glow(cx,cy,ic,phase,order,sc=1):
    r=78*sc; return rect(cx-r,cy-r,2*r,2*r,f'url(#g{ic["light"][0]})',f' class="a gw" style="--d:{_n(-phase)}s"')
def bricks(x,y,seed):
    r=random.Random(seed); w=r.choice([30,38,46]); o=f'M{_n(x)} {_n(y)}h{w}m-{w-6} 9h{w+4}m-{w} 9h{w-8}'
    o+=f'M{_n(x+w*.55)} {_n(y)}v9M{_n(x+w*.3)} {_n(y+9)}v9M{_n(x+w*.9)} {_n(y+9)}v9'
    return o
def spread(n):
    """Phases that keep neighbours apart, so the lights go on and off all over the building."""
    g=.6180339887; return [((i*g+.13)%1)*T for i in range(n)]
def scene(W,H,cols,rows,x0,px,y0,py,sc,body,roof,ground,label,roofkit,street,labdy):
    G=Glyphs('g'); n=cols*rows; ph=spread(n); rnd=random.Random(5); order=[i*2.3/n for i in range(n)]; rnd.shuffle(order)
    bx,bw=body; o=''
    o+=rect(0,0,W,H,SKY)+rect(0,0,W,H,'url(#sky)')
    o+=roofkit['behind']
    # neighbours
    o+=roofkit['sides']
    # body
    o+=rect(bx,roof+10,bw,ground-roof-10,WALL)
    o+=rect(bx,roof+10,bw,ground-roof-10,'url(#shade)')
    b=''
    for r in range(rows):
        for c in range(cols+1):
            if (r*7+c*5+r*c)%3!=1:
                x=x0+px*(c-.5)-15; y=y0+py*r-22+((r*13+c*17)%5)*9
                x=max(bx+3,min(x,bx+bw-52)); b+=bricks(x,y,r*31+c)
    o+=f'<g clip-path="url(#body)"><path d="{b}" fill="none" stroke="{LINE}" stroke-width="1.300"/>'
    ks=[I.ICONS[k] for k in I.ORDER]
    pos=[(x0+px*(i%cols),y0+py*(i//cols)) for i in range(n)]
    o+='<g class="g0">'+''.join(glow(x,y,k,p,q,sc) for (x,y),k,p,q in zip(pos,ks,ph,order))+'</g></g>'
    o+=f'<path d="M{bx} {ground}V{roof+10}M{bx+bw} {ground}V{roof+10}" stroke="{INK}" stroke-width="2.500"/>'
    # roof edge
    o+=rect(bx-7,roof,bw+14,11,STEEL,OUTL)+rect(bx-6,roof+1.2,bw+12,2,STEEL2)
    o+=roofkit['front']
    lab=''
    for (x,y),k,p,q in zip(pos,ks,ph,order):
        o+=window(x,y,k,p,q,sc); lab+=G.text('label',k['label'],label,x,y+45*sc+labdy,'middle')
    o+=f'<g fill="{LABEL}">{lab}</g>'
    o+=street
    css=(f'.nw,.nc,.nn{{animation-timing-function:linear}}'
      # warm lamp: soft; cool tube: blinks twice before it holds; night room: soft
      '.nw{animation-name:nw}@keyframes nw{0%{opacity:.86}1.6%{opacity:0}87%{opacity:0}88.2%{opacity:.86}100%{opacity:.86}}'
      '.nn{animation-name:nw}'
      '.nc{animation-name:nc}@keyframes nc{0%{opacity:.86}.35%{opacity:.1}.6%{opacity:.8}1.1%{opacity:.8}1.4%{opacity:.05}1.65%{opacity:.6}2%{opacity:0}87.6%{opacity:0}87.9%{opacity:.86}100%{opacity:.86}}'
      '.gw{animation-name:gw}@keyframes gw{0%{opacity:.08}1.8%{opacity:1}87%{opacity:1}88.2%{opacity:.08}100%{opacity:.08}}'
      # the evening falls once, when the page opens
      '.g0{animation:g0 2.8s cubic-bezier(.5,0,.8,.7) backwards}@keyframes g0{from{opacity:.06}}.n0{animation:n0 .55s linear var(--i) backwards}@keyframes n0{0%{opacity:.9}20%{opacity:.25}34%{opacity:.8}60%{opacity:.8}100%{opacity:0}}')
    defs=(I.DEFS+f'<clipPath id="gl"><rect x="-34" y="-34" width="68" height="68"/></clipPath><clipPath id="body"><rect x="{bx}" y="{roof}" width="{bw}" height="{ground-roof}"/></clipPath>'
      '<radialGradient id="lw" cx=".5" cy=".08" r="1.05"><stop stop-color="#FFF6E0"/><stop offset=".55" stop-color="#FBE5B9"/><stop offset="1" stop-color="#EFC078"/></radialGradient>'
      '<radialGradient id="lc" cx=".5" cy=".05" r="1.1"><stop stop-color="#F6FBFD"/><stop offset=".55" stop-color="#DBE7ED"/><stop offset="1" stop-color="#A9C1CE"/></radialGradient>'
      '<radialGradient id="ln" cx=".5" cy=".45" r=".8"><stop stop-color="#1F4560"/><stop offset="1" stop-color="#0F2433"/></radialGradient>'
      '<radialGradient id="mo"><stop offset=".2" stop-color="#F6E3BE" stop-opacity=".26"/><stop offset=".5" stop-color="#F6E3BE" stop-opacity=".08"/><stop offset="1" stop-color="#F6E3BE" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="gw"><stop offset=".45" stop-color="#F6B656" stop-opacity=".34"/><stop offset="1" stop-color="#F6B656" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="gc"><stop offset=".45" stop-color="#BFD9E6" stop-opacity=".24"/><stop offset="1" stop-color="#BFD9E6" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="gn"><stop offset=".45" stop-color="#4FA8D8" stop-opacity=".22"/><stop offset="1" stop-color="#4FA8D8" stop-opacity="0"/></radialGradient>'
      f'<radialGradient id="sky" gradientUnits="userSpaceOnUse" cx="{W/2}" cy="{H*.62}" r="{W*.62}"><stop stop-color="#22303F"/><stop offset=".72" stop-color="#151E29"/><stop offset="1" stop-color="{SKY}"/></radialGradient>'
      '<linearGradient id="shade"><stop stop-color="#0B0A0D" stop-opacity=".34"/><stop offset=".18" stop-color="#0B0A0D" stop-opacity="0"/><stop offset=".85" stop-color="#0B0A0D" stop-opacity="0"/><stop offset="1" stop-color="#0B0A0D" stop-opacity=".3"/></linearGradient>'
      +''.join(G.defs))
    names=', '.join(I.ICONS[k]['label'] for k in I.ORDER)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>Tools: {names}</title>'
      f'<style>{I.css()}{css}{roofkit["css"]}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs>{defs}</defs>{o}</svg>')
# ---- small things on the roof and in the street ---------------------------------
def moon(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r*4.2}" fill="url(#mo)"/><circle cx="{x}" cy="{y}" r="{r}" fill="#F3E2BF"/><path d="M{x-r*.45} {y-r*.3}a{r*.22} {r*.2} 0 1 0 .1 0M{x+r*.25} {y+r*.2}a{r*.3} {r*.27} 0 1 0 .1 0M{x+r*.1} {y-r*.65}a{r*.14} {r*.13} 0 1 0 .1 0" fill="#DCC9A4"/>'
def palm(x,y,s=1,cls='pa',col='#1A2532'):
    fr=''
    for a,l in [(-168,44),(-150,50),(-128,46),(-100,40),(-74,40),(-46,48),(-24,50),(-6,42),(14,34),(-190,34)]:
        import math
        t=math.radians(a); ex,ey=l*math.cos(t),l*math.sin(t)*.75+abs(math.cos(t))*16; mx,my=l*.55*math.cos(t),l*.62*math.sin(t)-6
        nx,ny=-math.sin(t),math.cos(t); wd=6.5
        fr+=f'M0 0Q{_n(mx+nx*wd)} {_n(my+ny*wd-3)} {_n(ex)} {_n(ey)}Q{_n(mx-nx*wd)} {_n(my-ny*wd+4)} 0 0z'
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-2 0C2 60 6 120 3 260h10C14 120 9 60 4 0z" fill="{col}"/><g class="{cls}"><path d="{fr}" fill="{col}"/><circle cx="-3" cy="5" r="4" fill="{col}"/><circle cx="4" cy="6" r="4" fill="{col}"/></g></g>'
def tank(x,y,s=1):
    """the black water tank that sits on every Chennai roof"""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-24 0v-6M24 0v-6M0 0v-6" stroke="{INK}" stroke-width="4"/><path d="M-27-6h54" stroke="{STEEL2}" stroke-width="3"/>'
      f'<path d="M-24-7v-30c0-6 8-8 12-9v-4h24v4c4 1 12 3 12 9v30z" fill="#11161D" stroke="{INK}" stroke-width="2"/>'
      '<path d="M-24-15h48M-24-23h48M-24-31h48" stroke="#26303C" stroke-width="2"/><path d="M-18-9v-27" stroke="#3A4756" stroke-width="2.400" opacity=".8"/></g>')
def shirt(): # the grey shirt from the gif, drying
    return (f'<g stroke="{INK}" stroke-width="1.500" stroke-linejoin="round"><path d="M-6 0L-15 3-19 15l5.500 2L-10.500 11V29H10.500V11l3 6L19 15 15 3 6 0C4 3.500-4 3.500-6 0z" fill="{TAUPE}"/><path d="M-6 0c2 3.500 10 3.500 12 0l-2.500 6L0 3.500-3.500 6z" fill="{TAUPE2}"/><path d="M0 4v25" fill="none"/></g>')
def jeans(): return f'<g stroke="{INK}" stroke-width="1.500" stroke-linejoin="round"><path d="M-9 0H9L11 33H2.500L0 11-2.500 33H-11z" fill="#3A506A"/><path d="M-9 4H9M0 4v7" fill="none"/></g>'
def towel(c): return f'<g stroke="{INK}" stroke-width="1.500"><path d="M-10 0h20v22h-20z" fill="{c}"/><path d="M-10 17h20" stroke="{CREAM}" stroke-width="2" opacity=".8"/></g>'
def clothesline(x1,x2,y,h,items):
    o=f'<path d="M{x1} {y}v-{h}m-7 3h14M{x2} {y}v-{h}m-7 3h14" stroke="{STEEL2}" stroke-width="3" fill="none"/>'
    m=(x1+x2)/2; sag=7; o+=f'<path d="M{x1} {y-h+3}Q{m} {y-h+3+sag*2} {x2} {y-h+3}" stroke="#8D98A5" stroke-width="1" fill="none"/>'
    for i,(f,t) in enumerate(items):
        x=x1+(x2-x1)*t; yy=y-h+3+4*sag*t*(1-t); o+=f'<g transform="translate({_n(x)},{_n(yy)})"><g class="cl" style="animation-delay:{_n(-1.1*i)}s">{f}</g></g>'
    return o
def headroom(x,y,w,h):
    return (rect(x,y-h,w,h,'#1A2430',OUTL)+rect(x-4,y-h-5,w+8,6,STEEL,OUTL)+rect(x+w-30,y-30,18,30,'#2F2622',OUTL)+f'<circle cx="{x+w-27+11}" cy="{y-15}" r="1.200" fill="{AMBER}"/>'
      +f'<circle cx="{x+w-40}" cy="{y-28}" r="13" fill="{AMBER}" opacity=".16"/><circle cx="{x+w-40}" cy="{y-28}" r="6.500" fill="{AMBER}" opacity=".3"/><path d="M{x+w-43} {y-31}h6l1.500 5h-9z" fill="{CREAM}"/>')
def cat(x,y,s=1):
    """his avatar, off duty: the cat with the dark glasses"""
    c='#33475E'; d='#25364A'
    return (f'<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="1.500" stroke-linejoin="round"><path class="ta" d="M9-3C20-4 22 6 18 16" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path class="ta" d="M9-3C20-4 22 6 18 16" fill="none" stroke="{c}" stroke-width="4.200" stroke-linecap="round"/>'
      f'<path d="M-10 0C-12-12-8-20 0-20S12-12 10 0z" fill="{c}"/><path d="M-4 0c-1-7 9-7 8 0z" fill="#E9E1D3" stroke="none"/>'
      f'<g class="hd"><path d="M-10.500-26L-11-38l6.500 5h9l6.500-5 .500 12c0 6-5 9-11 9s-11-3-11-9z" fill="{c}"/><path d="M-9.500-30.500h19v3.500c0 3-2 4-4.500 4S1-25 0-27c-1 2-2.500 4-5 4s-4.500-1-4.500-4z" fill="#11161D"/><path d="M-7-28.500h4M3-28.500h4" stroke="#7BD88F" stroke-width="1.300"/><path d="M-1-21.500h2" stroke="{INK}"/></g></g>')
def rat(cls='rt'):
    g='#4B4A50'
    return (f'<g class="{cls}"><g class="bob"><path d="M-14-7C-22-10-27-3-36-7" fill="none" stroke="#C98079" stroke-width="2.200" stroke-linecap="round"/>'
      f'<g stroke="{INK}" stroke-width="1.300" stroke-linejoin="round"><path class="lA" d="M-9-4l-5 5M7-4l5 5" stroke="{g}" stroke-width="2.600" stroke-linecap="round"/><path class="lB" d="M-9-4l3 5M7-4l-3 5" stroke="{g}" stroke-width="2.600" stroke-linecap="round"/>'
      f'<path d="M-15-6C-15-13-6-15 1-14c4 .500 6-1 10-1 5 0 9 5 11 8-3 2.500-7 4-12 4C2-2-15 0-15-6z" fill="{g}"/><circle cx="9.500" cy="-14.500" r="3" fill="#A96F6B"/></g><circle cx="15" cy="-10" r="1.500" fill="{CREAM}"/></g></g>')
KIT=('.pa{transform-origin:0 0;animation:pa 7s ease-in-out infinite alternate}@keyframes pa{from{transform:rotate(-2.200deg)}to{transform:rotate(2.600deg)}}'
 '.cl{animation:cl 3.200s ease-in-out infinite alternate}@keyframes cl{from{transform:rotate(-4deg) skewX(2deg)}to{transform:rotate(4.500deg) skewX(-3deg)}}'
 '.ta{transform-origin:9px -3px;animation:ta 2.600s ease-in-out infinite alternate}@keyframes ta{from{transform:rotate(-9deg)}to{transform:rotate(13deg)}}'
 '.lA{animation:lA .24s steps(1) infinite}.lB{animation:lA .24s steps(1) -.12s infinite}@keyframes lA{0%{opacity:1}50%{opacity:0}}'
 '.bob{animation:bb .24s ease-in-out infinite alternate}@keyframes bb{to{transform:translateY(-1.500px)}}')
def desktop():
    W,H=846,652; bx,bw=52,734; roof=112; ground=622
    kit=dict(behind=moon(112,40,17)+palm(16,92,1.15)+palm(812,132,.95,'pa'),
      sides=rect(-4,214,52,420,'#121923')+rect(796,250,60,400,'#121923')+''.join(rect(x,y,7,9,c,' opacity=".55"') for x,y,c in [(8,240,'#E9B65E'),(28,240,'#2A3746'),(8,284,'#2A3746'),(28,284,'#C99243'),(8,372,'#A9C1CE'),(28,416,'#E9B65E'),(8,504,'#C99243'),(812,276,'#2A3746'),(830,276,'#E9B65E'),(812,320,'#C99243'),(830,364,'#2A3746'),(812,452,'#A9C1CE'),(830,496,'#E9B65E'),(812,540,'#2A3746')]),
      front=clothesline(196,392,roof,54,[(shirt(),.2),(jeans(),.42),(towel('#B5623F'),.62),(towel('#3F5A78'),.8)])+headroom(588,roof,112,46)+tank(632,roof-51,.92)+cat(496,roof+1,1.12),
      css=KIT+'.hd{transform-origin:0 -20px;animation:hd 24s ease-in-out infinite}@keyframes hd{0%,8%{transform:rotate(-9deg)}14%,24%{transform:rotate(9deg)}30%,62%{transform:none}68%,80%{transform:rotate(7deg)}88%,100%{transform:rotate(-9deg)}}'
        '.rt{transform:translate(300px,642px);animation:rt 24s linear infinite}@keyframes rt{0%{transform:translate(-40px,642px)}27%{transform:translate(890px,642px)}100%{transform:translate(890px,642px)}}')
    street=rect(0,ground,W,H-ground,'#12161D')+f'<path d="M0 {ground}H{W}" stroke="{INK}" stroke-width="2.500"/><path d="M0 {ground+22}H{W}" stroke="#1E252F" stroke-width="2"/><path d="M60 {ground+9}h70M210 {ground+13}h40M330 {ground+8}h90M520 {ground+13}h50M640 {ground+9}h80" stroke="#1B222C" stroke-width="2"/>'+rat()
    pipe=f'<g fill="none"><path d="M{bx+bw+9} {ground}V{roof+32}q0-12-12-12h-6" stroke="{INK}" stroke-width="11"/><path d="M{bx+bw+9} {ground}V{roof+32}q0-12-12-12h-6" stroke="{STEEL}" stroke-width="7"/><path d="M{bx+bw+7} {ground}V{roof+34}" stroke="{STEEL2}" stroke-width="1.500"/><path d="M{bx+bw+2} {roof+120}h14M{bx+bw+2} {roof+300}h14M{bx+bw+2} {roof+460}h14" stroke="{INK}" stroke-width="7"/><path d="M{bx+bw+3} {roof+120}h12M{bx+bw+3} {roof+300}h12M{bx+bw+3} {roof+460}h12" stroke="{STEEL2}" stroke-width="3.500"/></g>'
    kit['front']+=pipe
    return scene(W,H,7,4,x0=107,px=104,y0=176,py=119,sc=1,body=(bx,bw),roof=roof,ground=ground,label=12.6,roofkit=kit,street=street,labdy=17)
def mobile():
    W,H=320,836; bx,bw=9,302; roof=82; ground=812
    kit=dict(behind=moon(40,28,11)+palm(292,56,.8),sides='',
      front=clothesline(70,176,roof,44,[(f'<g transform="scale(.82)">{shirt()}</g>',.24),(f'<g transform="scale(.82)">{jeans()}</g>',.54),(f'<g transform="scale(.8)">{towel("#B5623F")}</g>',.8)])+tank(256,roof,.8)+cat(210,roof+1,.92),
      css=KIT+'.hd{transform-origin:0 -20px;animation:hd 24s ease-in-out infinite}@keyframes hd{0%,8%{transform:rotate(-9deg)}14%,24%{transform:rotate(9deg)}30%,100%{transform:rotate(-9deg)}}'
        '.rt{transform:translate(90px,828px);animation:rt 24s linear infinite}@keyframes rt{0%{transform:translate(-40px,828px)}18%{transform:translate(360px,828px)}100%{transform:translate(360px,828px)}}')
    street=rect(0,ground,W,H-ground,'#12161D')+f'<path d="M0 {ground}H{W}" stroke="{INK}" stroke-width="2.500"/><path d="M0 {ground+18}H{W}" stroke="#1E252F" stroke-width="2"/>'+rat()
    return scene(W,H,4,7,x0=48.5,px=74.3,y0=132,py=101,sc=.77,body=(bx,bw),roof=roof,ground=ground,label=11,roofkit=kit,street=street,labdy=14.5)
if __name__=='__main__':
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out'); os.makedirs(out,exist_ok=True)
    for n,f in (('tools',desktop),('tools-phone',mobile)):
        s=f(); open(f'{out}/{n}.svg','w').write(s); print(n,len(s))
