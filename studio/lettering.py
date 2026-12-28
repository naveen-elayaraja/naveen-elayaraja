"""Turn text into SVG outlines, so the lettering looks the same in every browser (GitHub blocks web fonts inside SVG)."""
import os, functools
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import uharfbuzz as hb
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.environ.get('RECURSIVE_DIR', os.path.join(HERE,'node_modules/@fontsource-variable/recursive/files'))
CACHE=os.path.join(HERE,'fonts'); os.makedirs(CACHE,exist_ok=True)
STYLES={                      # MONO CASL wght slnt CRSV
 'sign':   (0,1,760,-13,1),   # slanted sign-painter hand, like the writing in the gif
 'title':  (0,1,800,0,.5),
 'text':   (0,.35,440,0,.5),
 'textb':  (0,.35,640,0,.5),
 'label':  (0,.45,560,0,.5),
 'num':    (1,.45,600,0,.5),
}
def _ttf(style,sub):
    p=os.path.join(CACHE,f'{style}-{sub}.ttf')
    if not os.path.exists(p):
        f=TTFont(os.path.join(SRC,f'recursive-{sub}-full-normal.woff2')); f.flavor=None
        m,c,w,s,k=STYLES[style]
        f=instancer.instantiateVariableFont(f,{'MONO':m,'CASL':c,'wght':w,'slnt':s,'CRSV':k}); f.save(p)
    return p
@functools.lru_cache(None)
def _load(style,sub):
    p=_ttf(style,sub); t=TTFont(p); face=hb.Face(hb.Blob.from_file_path(p)); return t,t.getGlyphSet(),hb.Font(face),t['head'].unitsPerEm,t.getBestCmap()
def _runs(style,text):
    out=[]
    for ch in text:
        sub='latin' if ord(ch) in _load(style,'latin')[4] or ch==' ' else 'latin-ext'
        if out and out[-1][0]==sub: out[-1][1]+=ch
        else: out.append([sub,ch])
    return out
def shape(style,text,size,track=0):
    x=0; res=[]
    for sub,run in _runs(style,text):
        t,gs,font,upm,_=_load(style,sub); buf=hb.Buffer(); buf.add_str(run); buf.guess_segment_properties(); hb.shape(font,buf,{'kern':True,'liga':False})
        k=size/upm
        for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
            res.append((sub,t.getGlyphName(info.codepoint),x+pos.x_offset*k,pos.y_offset*k,k)); x+=pos.x_advance*k+track
    return res,x-(track if res else 0)
def width(style,text,size,track=0): return shape(style,text,size,track)[1]
def _n(v):
    s=f'{v:.2f}'.rstrip('0').rstrip('.'); return '0' if s in('-0','') else s
def outline(style,text,size,x=0,y=0,anchor='start',track=0):
    """One path string for the whole line."""
    g,w=shape(style,text,size,track); ox=x-(w if anchor=='end' else w/2 if anchor=='middle' else 0); d=''
    for sub,name,gx,gy,k in g:
        gs=_load(style,sub)[1]; pen=SVGPathPen(gs,ntos=_n); gs[name].draw(TransformPen(pen,(k,0,0,-k,ox+gx,y-gy))); d+=pen.getCommands()
    return d
def line(style,text,size,x=0,y=0,fill='#000',anchor='start',track=0,extra=''):
    return f'<path fill="{fill}" d="{outline(style,text,size,x,y,anchor,track)}"{extra}/>'
def wrap(style,text,size,maxw):
    out=[];cur=''
    for w in text.split(' '):
        t=(cur+' '+w).strip()
        if width(style,t,size)<=maxw or not cur: cur=t
        else: out.append(cur);cur=w
    return out+[cur]
class Glyphs:
    """Shared letters for many small labels: each letter is stored once and re-used."""
    def __init__(s,prefix='g'): s.p=prefix; s.ids={}; s.defs=[]
    def text(s,style,text,size,x,y,anchor='start',track=0):
        g,w=shape(style,text,size,track); ox=x-(w if anchor=='end' else w/2 if anchor=='middle' else 0); o=''
        for sub,name,gx,gy,k in g:
            key=(style,sub,name,round(size,2))
            if key not in s.ids:
                gs=_load(style,sub)[1]; pen=SVGPathPen(gs,ntos=_n); gs[name].draw(TransformPen(pen,(k,0,0,-k,0,0))); d=pen.getCommands()
                s.ids[key]=f'{s.p}{len(s.ids)}' if d else None
                if d: s.defs.append(f'<path id="{s.ids[key]}" d="{d}"/>')
            if s.ids[key]: o+=f'<use href="#{s.ids[key]}" x="{_n(ox+gx)}" y="{_n(y-gy)}"/>'
        return o
