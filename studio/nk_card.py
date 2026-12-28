"""The NK Real Estate card. It uses the real frames from the website (site/img/turn in the Nk-real-estate repo)."""
import os, sys, io, glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from PIL import Image, ImageFilter
import cards as C
from shot import html_png
SRC=os.environ.get('NK_TURN',os.path.expanduser('~/Nk-real-estate/site/img/turn')); K=2
W,H,IH=C.CW*K,C.CH*K,C.IH*K
def base(tmp='/tmp/nk_text.png'):
    body=C.rect(0,C.IH,C.CW,C.CH-C.IH,C.WALL)+C.rect(0,C.IH-1.1,C.CW,2.2,C.INK)+C.text_block('NK Real Estate','Live','A website for a land business in Tamil Nadu. Every land is a 3D model that turns.','JavaScript, Cloudflare Workers, Blender')
    svg=C.doc(C.CW,C.CH,'x','',body); html_png(f'<style>html,body{{margin:0;background:#12171F}}svg{{display:block}}</style>{svg}',tmp,C.CW,C.CH,K)
    im=np.array(Image.open(tmp).convert('RGB')).astype(np.float32)
    # deep green from the brand, lighter where the land floats
    yy,xx=np.mgrid[0:IH,0:W].astype(np.float32); r=np.sqrt(((xx-W*.5)/(W*.62))**2+((yy-IH*.42)/(IH*.95))**2); r=np.clip(r,0,1)[...,None]
    a=np.array([28,99,79],np.float32); b=np.array([9,46,36],np.float32); im[:IH]=a*(1-r)+b*r+np.random.default_rng(3).uniform(-1.6,1.6,(IH,W,1)).astype(np.float32)
    im[IH-2:IH+2]=np.array([11,10,13],np.float32)
    return im
def frames():
    bg=base(); out=[]; fw=388
    for f in sorted(glob.glob(f'{SRC}/l-*.webp')):
        im=Image.open(f).convert('RGBA'); s=fw/im.width; im=im.resize((fw,round(im.height*s)),Image.LANCZOS); a=np.array(im).astype(np.float32); h=a.shape[0]
        x=(W-fw)//2; y=IH//2-h//2+2; fr=bg.copy()
        al=np.zeros((H,W),np.float32); al[y:y+h,x:x+fw]=a[...,3]/255
        sh=cv2.GaussianBlur(np.roll(al,(26,0),(0,1)),(0,0),15); sh[IH-2:]=0; fr*=1-.5*sh[...,None]
        A=al[...,None].copy(); A[IH-2:]=0; L=np.zeros_like(fr); L[y:y+h,x:x+fw]=a[...,:3]; fr=fr*(1-A)+L*A
        out.append(Image.fromarray(np.clip(fr,0,255).astype(np.uint8)))
    return out
def save(path,q=74):
    F=frames(); n=len(F); seq=list(range(n))+list(range(n-2,0,-1))
    def d(i): # slow at both ends, quicker in the middle
        t=i/(n-1); return int(52+70*(2*t-1)**4)
    dur=[d(i) for i in seq]; dur[0]=1700; dur[n-1]=1100
    F[0].save(path,save_all=True,append_images=[F[i] for i in seq[1:]],duration=dur,loop=0,quality=q,method=6,minimize_size=True,allow_mixed=False)
    print(path,os.path.getsize(path),len(seq),sum(dur)/1000,'s')
if __name__=='__main__': save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','nk-real-estate.webp'))
