"""Render an HTML string or SVG file in Chrome and save PNGs at chosen animation times."""
import sys, json, pathlib
from playwright.sync_api import sync_playwright
CH=next((p for p in ('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/usr/bin/google-chrome') if __import__('os').path.exists(p)),None)
def html_png(html, out, w=900, h=700, scale=1, wait=200):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH,args=['--no-sandbox']); pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=scale)
        pg.set_content(html); pg.wait_for_timeout(wait); pg.screenshot(path=out); b.close()
def svg_times(svgfile, times, outprefix, scale=1, bg='#0d1117', clip=None):
    """Load the svg inline, freeze every animation (CSS and SMIL) at each time, and shoot."""
    svg=pathlib.Path(svgfile).read_text()
    import re
    m=re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',svg); w,h=float(m[1]),float(m[2])
    outs=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH,args=['--no-sandbox']); pg=b.new_page(viewport={'width':int(w)+0,'height':int(h)+0},device_scale_factor=scale)
        pg.set_content(f'<style>html,body{{margin:0;background:{bg}}}svg{{display:block}}</style>'+svg); pg.wait_for_timeout(120)
        for t in times:
            pg.evaluate("""t=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});document.querySelectorAll('svg').forEach(s=>{if(s.pauseAnimations){s.pauseAnimations();s.setCurrentTime(t)}})}""",t)
            o=f'{outprefix}_{t:05.2f}.png'; kw={'clip':clip} if clip else {}
            pg.screenshot(path=o,**kw); outs.append(o)
        b.close()
    return outs
