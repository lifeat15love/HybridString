import asyncio
from playwright.async_api import async_playwright
F="file:///home/claude/work/fonts/"; C="file:///home/claude/work/cut/"
ff="".join(f"@font-face{{font-family:K;src:url('{F}Kanit-{n}.ttf');font-weight:{w}}}" for n,w in [("Bold",700),("ExtraBold",800),("SemiBold",600)])
rk=lambda f,x,y,w,h,r: f"<img src='{C}racquets/{f}.png' style='position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:contain;transform:rotate({r}deg);filter:drop-shadow(0 30px 34px rgba(10,25,70,.45))'>"
pk=lambda f,x,y,w,r: f"<img src='{C}strings/{f}.png' style='position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);filter:drop-shadow(0 24px 28px rgba(10,25,70,.45))'>"
H=f"""<html><head><style>{ff}*{{margin:0;padding:0}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:K;background:radial-gradient(110% 70% at 50% 30%,#3A72E3,#2459C9 55%,#1C4AAE)}}
.t{{position:absolute;left:0;right:0;text-align:center;line-height:1}}</style></head><body>
<svg style='position:absolute;inset:0;opacity:.14' width='1080' height='1920' fill='none' stroke='#fff' stroke-width='5'><path d='M140 240L940 240L1040 1900L40 1900Z'/><path d='M230 240L170 1900M850 240L910 1900M200 820H880M540 820V1900'/></svg>
<div class='t' style='top:150px;font-size:34px;font-weight:700;letter-spacing:8px;color:#DDF247'>LIFE AT 15 LOVE · SPECIAL EP</div>
<div class='t' style='top:250px;font-size:150px;font-weight:800;color:#fff;letter-spacing:-3px;line-height:.95'>HYBRID<br>STRING</div>
{rk('blade_98',90,410,330,1060,-12)}{rk('defyer_98_pro',375,380,330,1100,0)}{rk('ezone_100',660,410,330,1060,12)}
<div class='t' style='top:1170px;font-size:150px;font-weight:800;color:#DDF247;letter-spacing:-2px;text-shadow:0 10px 30px rgba(10,25,70,.45)'>จับคู่เอ็น</div>
<div class='t' style='top:1350px;font-size:96px;font-weight:800;color:#fff;text-shadow:0 10px 30px rgba(10,25,70,.45)'>เข้าเกม × เข้าสีไม้</div>
{pk('x_one_biphase',90,1500,270,-8)}{pk('hyper_g',720,1500,260,8)}
<div class='t' style='top:1560px'><span style='display:inline-block;background:#F5C65A;color:#13284A;font-size:46px;font-weight:700;padding:10px 34px;border-radius:50px'>10 คู่เอ็น · 8 ไม้</span></div>
</body></html>"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"]); pg=await b.new_page(viewport={"width":1080,"height":1920})
    open('cover.html','w').write(H); await pg.goto("file:///home/claude/work/cover.html"); await pg.wait_for_timeout(400)
    await pg.screenshot(path="out/Hybrid String Special EP cover.jpg",type="jpeg",quality=94); await b.close()
asyncio.run(m())
