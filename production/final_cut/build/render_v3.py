# -*- coding: utf-8 -*-
"""v3 — Style A: light sky top + Court Blue panel. Anuphan in-clip. Cutout products."""
import os, sys, html, asyncio, re
sys.path.insert(0, os.path.dirname(__file__))
from scenes import *
from playwright.async_api import async_playwright

CUT = "file:///home/claude/work/cut/"
def P(p): return CUT + re.sub(r"\.(jpg|png|webp)$", ".png", p.replace("assets/", ""))
FONT = "file:///home/claude/work/fonts/Anuphan.ttf"
OUT = "/home/claude/work/frames"; os.makedirs(OUT, exist_ok=True)
NAVY, BLUE, Y, HONEY, MUT = "#13284A", "#2459C9", "#DDF247", "#F5C65A", "#3A5585"
e = html.escape

CSS = f"""@font-face{{font-family:A;src:url('{FONT}');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;font-family:A;color:{NAVY};overflow:hidden;position:relative;background:linear-gradient(#EAF1FF,#D3E2FF 60%)}}
.a{{position:absolute}}
.pill{{display:inline-block;padding:7px 20px;border-radius:30px;font-weight:700;font-size:26px}}
.pm{{background:{Y};color:{NAVY}}} .pc{{background:{BLUE};color:#fff}} .ph{{background:{HONEY};color:{NAVY}}}
.img{{position:absolute;filter:drop-shadow(0 24px 28px rgba(19,40,74,.30))}}
.img img{{width:100%;height:100%;object-fit:contain;display:block}}
.panel{{position:absolute;left:0;right:0;bottom:0;background:{BLUE};border-radius:56px 56px 0 0;color:#fff;padding:52px 80px}}
.k{{font-size:24px;font-weight:700;letter-spacing:3px}}
.num{{font-weight:800;line-height:.9;letter-spacing:-2px}}
.fn{{font-size:22px;line-height:1.45;opacity:.78}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@keyframes colin{{from{{opacity:0;transform:translateY(30px)}}to{{opacity:1;transform:none}}}}
"""
COURT = f"<svg class='a' style='inset:0;opacity:.10' width='1080' height='1920' fill='none' stroke='{BLUE}' stroke-width='4'><path d='M140 240L940 240L1040 1900L40 1900Z'/><path d='M230 240L170 1900M850 240L910 1900M200 820H880M540 820V1900'/></svg>"

def page(body):
    return f"""<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{COURT}
<div class='a' style='top:128px;left:80px;right:80px;display:flex;justify-content:space-between;font-weight:800;font-size:24px;letter-spacing:5px'><span style='color:{BLUE}'>LIFE AT 15 LOVE</span><span>HYBRID STRING</span></div>{body}</body></html>"""

def img(src, x, y, w, h, rot=0):
    return f"<div class='img' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)'><img src='{src}'></div>"

def nums(m, c, size=150, lab=True):
    l = lambda t: f"<div style='font-size:28px;font-weight:700;margin-top:10px'>{t}</div>" if lab else ""
    return f"""<div style='display:flex;align-items:flex-end;gap:30px;margin-top:10px'>
<div><div class='num' style='font-size:{size}px;color:{Y}'>{m}</div>{l('เส้นตั้ง (Main)')}</div>
<div class='num' style='font-size:{int(size*.66)}px;opacity:.4;padding-bottom:{50 if lab else 6}px'>/</div>
<div><div class='num' style='font-size:{size}px'>{c}</div>{l('เส้นนอน (Cross)')}</div></div>"""

def weave(mc, cc, w=170, h=124):
    xs, ys = list(range(8, w, 26)), list(range(8, h, 26))
    hz = "".join(f"<rect x='0' y='{y}' width='{w}' height='9' fill='{cc}'/>" for y in ys)
    v = "".join(f"<rect x='{x}' y='0' width='9' height='{h}' fill='{mc}'/>" for x in xs)
    un = "".join(f"<rect x='{x}' y='{y}' width='9' height='9' fill='{cc}'/>" for i, x in enumerate(xs) for j, y in enumerate(ys) if (i + j) % 2)
    return f"<svg width='{w}' height='{h}' style='flex:none;filter:drop-shadow(0 8px 12px rgba(19,40,74,.25))'><rect width='{w}' height='{h}' rx='16' fill='#fff'/>{hz}{v}{un}</svg>"

def face(w=460, h=570, tm=2.6, tc=3.9):
    rx, ry = w/2-12, h/2-12
    xs = list(range(int(w/2-6*32), int(w/2+6*32)+1, 32)); ys = list(range(int(h/2-8*32), int(h/2+8*32)+1, 32))
    ms = "".join(f"<line x1='{x}' y1='0' x2='{x}' y2='{h}' pathLength='1' stroke='{Y}' stroke-width='8' style='stroke-dasharray:1;animation:draw .45s cubic-bezier(.3,.7,.2,1) {tm+i*0.05:.2f}s both'/>" for i, x in enumerate(xs))
    cs = "".join(f"<line x1='0' y1='{y}' x2='{w}' y2='{y}' pathLength='1' stroke='#fff' stroke-width='8' style='stroke-dasharray:1;animation:draw .45s cubic-bezier(.3,.7,.2,1) {tc+j*0.04:.2f}s both'/>" for j, y in enumerate(ys))
    return f"""<svg width="{w}" height="{h+140}" style="filter:drop-shadow(0 24px 28px rgba(19,40,74,.3))"><defs><clipPath id="f"><ellipse cx="{w/2}" cy="{h/2}" rx="{rx}" ry="{ry}"/></clipPath></defs>
<g clip-path="url(#f)"><rect width="{w}" height="{h}" fill="{NAVY}"/>{cs}{ms}</g>
<ellipse cx="{w/2}" cy="{h/2}" rx="{rx}" ry="{ry}" fill="none" stroke="{BLUE}" stroke-width="24"/>
<path d="M{w/2-130} {h-60} Q{w/2-26} {h+34} {w/2-13} {h+76}H{w/2+13} Q{w/2+26} {h+34} {w/2+130} {h-60}" fill="none" stroke="{BLUE}" stroke-width="20"/>
<rect x="{w/2-22}" y="{h+72}" width="44" height="68" rx="8" fill="{NAVY}"/></svg>"""

SUB = {'R08': 'Gen 8 · Espresso Brown (สีปี 2026 ของเฟรมรุ่นปี 2025)'}

def frame(s):
    k = s["kind"]
    if k == "hook":
        rk = "".join(img(P('racquets/' + f), x, 560, 320, 820, r) for x, r, f in [(60, -8, "blade_98.webp"), (380, 0, "defyer_98_pro.jpg"), (700, 8, "ezone_100.jpg")])
        return page(f"""<div class='a' style='left:80px;top:220px;font-size:150px;font-weight:900;line-height:1;letter-spacing:-4px'>HYBRID<br><span style='color:{BLUE}'>STRING</span></div>{rk}
<div class='panel' style='top:1330px'>{img(P('strings/x_one_biphase.jpg'), 560, -190, 200, 230, -6)}{img(P('strings/hyper_g.jpg'), 790, -200, 200, 240, 6)}
<div style='font-size:50px;font-weight:800;line-height:1.2;margin-top:40px'>จับคู่เอ็นให้เข้าเกม<br><span style='color:{Y}'>× เข้าสีไม้</span></div>
<div style='font-size:34px;font-weight:700;margin-top:22px'>10 คู่เอ็น · 8 ไม้</div></div>""")
    if k == "principle":
        return page(f"""<div class='a' style='left:80px;top:230px'><div class='k' style='color:{MUT}'>BASICS</div><div style='font-size:84px;font-weight:800;line-height:1.05;margin-top:8px'>Hybrid<br><span style='color:{BLUE}'>คืออะไร?</span></div>
<div style='font-size:36px;color:{MUT};margin-top:18px'>เอ็น 2 ชนิดในไม้เดียว</div></div>
<div class='a' style='left:540px;top:330px;transform:rotate(12deg)'>{face()}</div>
<div class='panel' style='top:1180px'><div style='display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:10px'>
<div style='animation:colin .5s cubic-bezier(.2,.8,.2,1) 2.55s both'><div style='height:10px;width:120px;background:{Y};border-radius:5px'></div><div style='font-size:46px;font-weight:800;margin-top:18px'>เส้นตั้ง (Main)</div><div style='font-size:31px;margin-top:8px;line-height:1.35;opacity:.9'>แนวตั้ง<br>คุมฟีลโดยรวม</div></div>
<div style='animation:colin .5s cubic-bezier(.2,.8,.2,1) 3.85s both'><div style='height:10px;width:120px;background:#fff;border-radius:5px'></div><div style='font-size:46px;font-weight:800;margin-top:18px'>เส้นนอน (Cross)</div><div style='font-size:31px;margin-top:8px;line-height:1.35;opacity:.9'>แนวนอน<br>การเคลื่อนตัว · ความกระชับ</div></div></div>
<div class='fn' style='margin-top:60px'>กราฟิกอธิบาย ไม่ใช่ภาพสินค้า · สีใช้แยกแนวเท่านั้น</div></div>""")
    if k == "material":
        goals = "".join(f"<span class='pill' style='background:{c};color:{t};font-size:32px;margin-right:12px'>{g}</span>" for g, c, t in [("Power", HONEY, NAVY), ("Spin", Y, NAVY), ("Control", BLUE, "#fff"), ("Feel", "#E8789A", NAVY)])
        return page(f"""<div class='a' style='left:80px;top:230px'><div class='k' style='color:{MUT}'>HOW TO PICK</div><div style='font-size:76px;font-weight:800;margin-top:8px'>เลือกยังไงดี?</div></div>
<div class='a' style='left:80px;top:400px'><div style='font-size:34px;font-weight:700'><span style='color:{BLUE}'>1</span>&nbsp; อยากเพิ่มอะไรในเกม</div><div style='margin-top:18px'>{goals}</div></div>
<div class='a' style='left:80px;top:590px;font-size:34px;font-weight:700'><span style='color:{BLUE}'>2</span>&nbsp; เลือกวัสดุ</div>
{img(P('strings/x_one_biphase.jpg'), 90, 670, 420, 470, -3)}{img(P('strings/hyper_g.jpg'), 590, 660, 400, 480, 3)}
<div class='panel' style='top:1200px'><div style='display:grid;grid-template-columns:1fr 1fr;gap:40px'>
<div><div style='font-size:52px;font-weight:800'>Multi</div><div style='font-size:30px;opacity:.9'>สัมผัสนุ่ม · แรงส่งมากกว่า</div></div>
<div><div style='font-size:52px;font-weight:800;color:{Y}'>Poly</div><div style='font-size:30px;opacity:.9'>สวิงเร็ว · คุมลูก</div></div></div>
<div style='font-size:36px;font-weight:700;margin-top:50px'><span style='color:{Y}'>3</span>&nbsp; คุณสมบัติก่อน แล้วค่อยเลือกสี</div>
<div class='fn' style='margin-top:40px'>ภาพซอง: Tecnifibre X-One Biphase (Multi) · Solinco Hyper-G (Poly)</div></div>""")
    if k == "tension":
        rows = "".join(f"<div style='display:flex;justify-content:space-between;align-items:baseline;padding:20px 0;border-top:2px solid rgba(255,255,255,.3)'><div style='font-size:38px;font-weight:700'>{a}</div><div class='num' style='font-size:72px;letter-spacing:-1px'><span style='color:{Y}'>{m}</span><span style='opacity:.4'> / </span>{c}</div></div>"
                       for a, m, c in [("Poly × Poly", 48, 48), ("Poly × Multi", 48, 50), ("Multi × Poly", 52, 50)])
        return page(f"""<div class='a' style='left:80px;top:230px'><div class='k' style='color:{MUT}'>TENSION</div><div style='font-size:76px;font-weight:800;line-height:1.05;margin-top:8px'>ตึงเท่าไหร่ดี?</div>
<div style='margin-top:18px'><span class='pill pm'>เส้นตั้ง (Main)</span> <span class='pill pc'>เส้นนอน (Cross)</span></div></div>
<div class='a' style='left:80px;right:80px;top:560px;font-size:38px;line-height:1.75;font-weight:600'>
Poly × Poly → ลองเริ่ม<b style='color:{BLUE}'>เท่ากัน</b><br>Poly × Multi → Poly <b style='color:{BLUE}'>ต่ำกว่าราว 2 lbs</b><br>ต้องอยู่ใน<b style='color:{BLUE}'>ช่วงที่ไม้ระบุ</b> เสมอ<br><span style='font-size:30px;color:{MUT};font-weight:500'>เส้นตั้งไม่จำเป็นต้องตึงกว่าเส้นนอนเสมอ</span></div>
<div class='panel' style='top:1010px'><div class='k' style='opacity:.85'>ตัวอย่างค่าเริ่มต้น · lbs</div><div style='margin-top:10px'>{rows}<div style='border-top:2px solid rgba(255,255,255,.3)'></div></div>
<div class='fn' style='margin-top:28px'><b>Ref:</b> Wilson – How to Choose a Tennis Racquet · Tennis Warehouse – How to Choose String Tension · ReString – Sync<br>ReString: ลด 2 lbs เทียบกับเซ็ตอัปโพลีเดิมของผู้เล่น ไม่ใช่ลดจากอีกเส้นโดยอัตโนมัติ · ไม่ใช่ผลทดสอบ</div></div>""")
    if k == "combo":
        c = s["data"]
        return page(f"""<div class='a' style='right:60px;top:190px;font-size:360px;font-weight:900;color:transparent;-webkit-text-stroke:3px rgba(36,89,201,.16);line-height:.8'>{c['combo_id'][1:]}</div>
<div class='a' style='left:80px;top:230px'><span class='pill ph'>{c['combo_id']}</span></div>
<div class='a' style='left:80px;right:80px;top:300px;font-size:56px;font-weight:800;line-height:1.12'>{e(c['suggested_main'])}<br><span style='color:{BLUE}'>× </span>{e(c['suggested_cross'])}</div>
<div class='a' style='left:96px;top:520px'><span class='pill pm'>เส้นตั้ง (Main)</span></div><div class='a' style='left:590px;top:520px'><span class='pill pc'>เส้นนอน (Cross)</span></div>
{img(P(c['main_asset']), 80, 585, 440, 480, -3)}{img(P(c['cross_asset']), 560, 585, 440, 480, 3)}
<div class='panel' style='top:1090px'><div style='font-size:28px;font-weight:700;color:{Y}'>{e(c['category'])}</div>
<div style='font-size:41px;font-weight:700;margin-top:6px;line-height:1.25'>{e(c['focus'])}</div>
<div style='font-size:29px;margin-top:10px;opacity:.88;line-height:1.35'>เหมาะกับ {e(c['player'])}</div>
<div class='k' style='margin-top:36px;opacity:.8'>ตัวอย่างค่าเริ่มต้น · lbs</div>{nums(c['starting_main_lbs'], c['starting_cross_lbs'])}
<div class='fn' style='margin-top:30px'>⚠ {e(c['caution'])}<br>ตำแหน่ง Main/Cross เป็นข้อเสนอ · ปรับตามกรอบไม้และฟีลผู้เล่น · ไม่ใช่ผลทดสอบ</div></div>""")
    if k == "racket":
        r = s["data"]; rid = r["id"]; sm, sc = [x.strip() for x in r['string_palette'].split('×')]
        sub = SUB.get(rid) or (r['racquet'].replace(SHORT[rid], '').strip() + ' · ' + r['colorway'])
        tag = "ตัวอย่างเพิ่มเติม · ไม่ใช่คู่ Shopee ที่คัด" if rid in ("R01", "R02") else f"เอ็นคู่เดียวกับ {r['relationship_to_shopee'].split(' ')[0]}"
        def row(cls, role, a, name):
            return f"""<div style='display:flex;gap:22px;align-items:center'><div class='img' style='position:relative;width:190px;height:210px;flex:none'><img src='{P(a)}'></div>
<div><span class='pill {cls}' style='font-size:22px'>{role}</span><div style='font-size:30px;font-weight:700;line-height:1.2;margin-top:10px'>{e(name)}</div></div></div>"""
        return page(f"""<div class='a' style='left:80px;top:230px'><span class='pill ph'>{rid} · จับคู่กับไม้</span></div>
<div class='a' style='left:80px;right:80px;top:300px;font-size:64px;font-weight:800;line-height:1.05'>{e(SHORT[rid])}</div>
<div class='a' style='left:82px;right:80px;top:385px;font-size:28px;color:{MUT}'>{e(sub)}</div>
<div class='a' style='left:520px;top:470px;width:500px;display:flex;flex-direction:column;gap:26px'>
{row('pm', 'เส้นตั้ง (Main)', r['main_asset'], r['suggested_main'])}{row('pc', 'เส้นนอน (Cross)', r['cross_asset'], r['suggested_cross'])}
<div style='display:flex;gap:22px;align-items:center;margin-top:4px'>{weave(SWATCH.get(sm, '#ccc'), SWATCH.get(sc, '#ccc'))}<div><div style='font-size:34px;font-weight:800'>{sm} × {sc}</div><div style='font-size:22px;color:{MUT};margin-top:4px'>แถบสีเอ็น · ไม่ใช่ภาพขึ้นเอ็นจริง</div></div></div></div>
<div class='panel' style='top:1290px'>
<div style='font-size:30px;font-weight:700;color:{Y};margin-left:400px;min-height:80px;line-height:1.3'>{e(r['playability_hypothesis'])}</div>
<div style='display:flex;justify-content:space-between;align-items:flex-end;margin-top:18px'>
<div><div class='k' style='opacity:.8'>ตัวอย่างค่าเริ่มต้น · lbs</div>{nums(r['starting_main_lbs'], r['starting_cross_lbs'], size=110)}</div>
<div style='text-align:right'><div class='k' style='opacity:.8'>ช่วงความตึงอ้างอิงของไม้</div><div class='num' style='font-size:84px;margin-top:14px;letter-spacing:-1px'>{r['frame_reference_range_lbs']}</div><div style='font-size:26px;font-weight:700;margin-top:6px'>lbs</div></div></div>
<div class='fn' style='margin-top:24px'>Ref: {e(RACKET_REF[rid])} · ภาพไม้ไม่ใช่ผลการขึ้นเอ็นสูตรนี้<br>{tag}</div></div>
{img(P(r['racquet_asset']), 70, 450, 400, 920, 0)}""")
    if k == "cta":
        files = ["blade_98.webp", "defyer_98_pro.jpg", "speed_mp.png", "extreme_mp.jpg", "pure_aero_100.png", "pure_aero_98.png", "vcore_98.png", "ezone_100.jpg"]
        grid = "".join(img(P('racquets/' + f), 70 + (i % 4) * 240, 230 + (i // 4) * 470, 220, 450) for i, f in enumerate(files))
        return page(f"""{grid}<div class='panel' style='top:1210px'>
<div style='font-size:56px;font-weight:800;line-height:1.15'>เลือกฟีลให้ตรงเกม<br><span style='color:{Y}'>จับสีให้ตรงไม้</span></div>
<div style='font-size:30px;margin-top:14px;opacity:.92;line-height:1.4'>แนวทางเบื้องต้นจาก Ref ที่คนส่วนใหญ่ใช้ · ไม่มีเกณฑ์ตายตัว<br>ถามร้านหรือผู้เชี่ยวชาญ หรือลองเองเลย ถ้าเป็นความสุขของการตีเทนนิส</div>
<div style='border-top:2px solid rgba(255,255,255,.3);margin-top:34px;padding-top:26px'><div style='font-size:48px;font-weight:800;letter-spacing:3px'>LIKE · SHARE · FOLLOW</div>
<div style='font-size:34px;font-weight:700;margin-top:10px'>TikTok @lifeat15_love &nbsp;·&nbsp; FB · IG @lifeat15love</div></div></div>""")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        only = sys.argv[1:]
        for s in scenes:
            if only and s["id"] not in only: continue
            f = f"{OUT}/{s['id']}.html"; open(f, "w").write(frame(s))
            await pg.goto("file://" + f); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f"{OUT}/{s['id']}.png")
        await b.close()
if __name__=="__main__": asyncio.run(main())
