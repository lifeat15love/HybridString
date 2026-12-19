# -*- coding: utf-8 -*-
import sys, os, json, asyncio, time
sys.path.insert(0, '/home/claude/work')
import render_v3 as R
from scenes import scenes
from playwright.async_api import async_playwright
FPS = 30
TL = {x['id']: x for x in json.load(open('/home/claude/work/timeline.json'))}
ANIM_CSS = """
@keyframes up{from{opacity:0;transform:translateY(34px)}to{opacity:1;transform:none}}
@keyframes pin{from{transform:translateY(260px)}to{transform:none}}
@keyframes pop{0%{opacity:0;transform:scale(.6)}70%{opacity:1;transform:scale(1.06)}100%{transform:scale(1)}}
@keyframes inimg{from{opacity:0;transform:translateY(40px) scale(.94)}to{opacity:1}}
@keyframes drift{from{transform:scale(1)}to{transform:scale(1.045)}}
"""
JS = """
(dur)=>{
 const E=(el,a)=>{el.style.animation=a};
 let i=0;
 document.querySelectorAll('body > div.a, body > .img').forEach(el=>{ if(el.textContent.includes('LIFE AT 15 LOVE')) return;
   if(el.classList.contains('img')){ E(el,`inimg .7s cubic-bezier(.2,.8,.2,1) ${0.10+i*0.09}s both`); const im=el.querySelector('img'); if(im) E(im,`drift ${dur}s linear both`);}
   else E(el,`up .55s cubic-bezier(.2,.8,.2,1) ${0.04+i*0.08}s both`);
   i++;});
 const p=document.querySelector('.panel');
 if(p){ E(p,`pin .6s cubic-bezier(.2,.8,.2,1) .12s both`);
   let j=0; p.querySelectorAll(':scope > *').forEach(el=>{ if(!el.classList.contains('img')) E(el,`up .5s cubic-bezier(.2,.8,.2,1) ${0.35+j*0.12}s both`); else E(el,`inimg .7s cubic-bezier(.2,.8,.2,1) ${0.5+j*0.1}s both`); j++;});
   p.querySelectorAll('.num').forEach((el,k)=>E(el,`pop .5s cubic-bezier(.2,.8,.2,1) ${0.95+k*0.12}s both`));
 }
 document.getAnimations().forEach(a=>a.pause());
}
"""
async def main():
    only = sys.argv[1:]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        for s in scenes:
            if only and s['id'] not in only: continue
            d = TL[s['id']]['dur']; n = round(d * FPS)
            out = f"/home/claude/work/seq/{s['id']}"; os.makedirs(out, exist_ok=True)
            html = R.frame(s).replace("</style>", ANIM_CSS + "</style>", 1)
            f = f"/home/claude/work/seq/{s['id']}.html"; open(f, "w").write(html)
            await pg.goto("file://" + f); await pg.wait_for_timeout(300)
            await pg.evaluate(JS, d)
            t0 = time.time(); last = None
            for k in range(n):
                t = k / FPS * 1000
                await pg.evaluate(f"document.getAnimations().forEach(a=>a.currentTime={t})")
                await pg.screenshot(path=f"{out}/{k:05d}.jpg", type="jpeg", quality=92)
            print(s['id'], n, round(time.time() - t0, 1), flush=True)
        await b.close()
asyncio.run(main())
