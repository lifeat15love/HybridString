# -*- coding: utf-8 -*-
"""Scene plan for Hybrid String Special EP — 2:58 cut (condensed from repo 7:35)."""
import csv, os
REPO = "/home/claude/lifeat15love/hybridstring"

combos = list(csv.DictReader(open(f"{REPO}/data/shopee_combos.csv", encoding="utf-8")))
rackets = list(csv.DictReader(open(f"{REPO}/data/racquet_matching.csv", encoding="utf-8")))
# Override per owner (19 Dec 2026): ReString Sync 2 lbs lower → C09/C10 cross 45
for _c in combos:
    if _c["combo_id"]=="C09":
        _c["starting_cross_lbs"]="45"
    if _c["combo_id"]=="C10":
        _c["starting_main_lbs"]="48"; _c["starting_cross_lbs"]="46"
        _c["tension_rationale"]=_c["tension_rationale"]+" · ปรับเส้นนอน Sync ลง 2 lbs ตามคำแนะนำ ReString"

def tc(s):
    return f"{int(s)//60}:{int(s)%60:02d}"

# VO lines (Thai, ค่ะ). Numbers spelled out for TTS later; on-screen keeps digits.
VO_COMBO = {
 "C01": "คู่แรก Mach-เท็น กับ Hyper-G Round โพลีทั้งคู่ แต่ฟีลไม่แข็งจัด เหมาะกับคนที่ใช้โพลีอยู่แล้วค่ะ",
 "C02": "X-One Biphase กับ อะลู Power มัลติเป็นเส้นตั้งให้ฟีลนุ่ม โพลีเป็นเส้นนอนช่วยคุมลูก แต่มัลติอาจขาดเร็วขึ้น",
 "C03": "MSV Focus Hex กับ Bussard ค่ายเดียวกัน เส้นตั้งเหลี่ยมกัดลูก เส้นนอนเน้นคอนโทรล สำหรับสายท็อปสปินค่ะ",
 "C04": "Triax กับ ReString Sync ทางสายกลาง ระหว่างฟีลแบบมัลติ กับความกระชับของโพลี",
 "C05": "Hyper-G กับ PolyTour Pro เส้นตั้งเหลี่ยมกัดลูก เส้นนอนกลม สำหรับคนตีท้ายขอดที่ชอบหมุนลูกค่ะ",
 "C06": "PolyTour Spin กับ PolyTour Pro ของ Yonex ทั้งคู่ สปินบวกคอนโทรล สำหรับคนสวิงเร็วที่ถนัดโพลี",
 "C07": "X-One Biphase กับ Sync มัลติเป็นเส้นตั้ง เส้นนอนเป็นโพลีกลมผิวลื่น ได้ฟีลลูก แต่ยังมีคอนโทรล",
 "C08": "X-One Biphase กับ โฟร์ จี Rough ฟีลมัลติบวกความกระชับ แต่ผิว Rough อาจทำให้มัลติสึกเร็วนะคะ",
 "C09": "O-Toro Tour กับ Sync เน้นสปินและความนิ่ง เหมาะกับคนสวิงเร็วที่คุ้นกับโพลีแล้วค่ะ",
 "C10": "คู่ที่สิบ Tour Bite กับ Sync สำหรับสายสวิงหนักที่ชอบฟีลกระชับ แต่ไม่ได้นุ่มเท่ามัลตินะคะ",
}
VO_RACKET = {
 "R01": "มาจับคู่กับไม้กันค่ะ Wilson Blade สีเขียว ใช้ NXT สีดำเป็นเส้นตั้ง กับ อะลู Power Lime เป็นเส้นนอน ดำตัดเขียว รับกับเฟรมพอดี",
 "R02": "ดีฟายเอ้อร์ แดงสด จับ RPM Rough สีแดงฟลูออเรสเซนต์ กับ Hawk Touch สีแดง แดงสองเฉด สายสปินและคอนโทรลค่ะ",
 "R03": "HEAD สปี่ด ขาวดำ ใช้ Triax สีธรรมชาติ กับ Sync สีเงิน ลุคคลีน ฟีลกลาง ๆ ระหว่างนุ่มกับคุมลูก",
 "R04": "HEAD Extreme เขียวนีออน จับ Hyper-G สีเขียว กับ PolyTour Pro สีเหลือง เข้ากับสายท็อปสปินค่ะ",
 "R05": "บาโบแหลต Pure Aero หนึ่งร้อย โทนเทาเหลือง ใช้ PolyTour Spin สีดำ กับ PolyTour Pro สีเหลือง รับกับเฟรมพอดี",
 "R06": "Pure Aero เก้าสิบแปด ใช้ Tour Bite กับ Sync สีเงินทั้งคู่ ลุคเทาเมทัลลิก เน้นสปินและคอนโทรล",
 "R07": "Yonex VCORE สีแดงรูบี้ ใช้ Focus Hex สีแดงเป็นเส้นตั้ง กับ Bussard สีเงินเป็นสีตัดค่ะ",
 "R08": "EZONE สี Espresso Brown ใช้ X-One สีธรรมชาติ กับ โฟร์ จี Rough สีทอง ดูคลาสสิก แต่ระวังมัลติสึกเร็วนะคะ",
}

RACKET_REF = {
 "R01": "Wilson stringing instructions (Blade 98 V10)",
 "R02": "Wilson stringing instructions (Defyer 98 Pro V1)",
 "R03": "Tennis Warehouse · HEAD Speed MP 2026",
 "R04": "Tennis Warehouse · HEAD Extreme MP 2026",
 "R05": "Babolat official · Pure Aero Gen9",
 "R06": "Babolat official · Pure Aero 98 Gen9",
 "R07": "Yonex official · VCORE 98 Gen8",
 "R08": "Yonex official · EZONE 100",
}
SHORT = {"R01":"Wilson Blade 98","R02":"Wilson Defyer 98 Pro","R03":"HEAD Speed MP","R04":"HEAD Extreme MP",
         "R05":"Babolat Pure Aero 100","R06":"Babolat Pure Aero 98","R07":"Yonex VCORE 98","R08":"Yonex EZONE 100"}
SWATCH = {"ดำ":"#141414","เขียวไลม์":"#B8E62A","แดงสว่าง":"#FF3346","แดงเข้ม":"#A8122A","ธรรมชาติ":"#EADBB8",
          "เงิน":"#C3C9CF","เขียว":"#3DBA4E","เหลือง":"#F6E62B","ครีม":"#EFE3C4","ทอง":"#D6AA3E"}
RACKET_SWATCH = {"R01":("ดำ","เขียวไลม์"),"R02":("แดงสว่าง","แดงเข้ม"),"R03":("ธรรมชาติ","เงิน"),"R04":("เขียว","เหลือง"),
                 "R05":("ดำ","เหลือง"),"R06":("เงิน","เงิน"),"R07":("แดง","เงิน"),"R08":("ธรรมชาติ","ทอง")}
SWATCH["แดง"] = "#D7263D"

scenes = []
def add(sid, kind, dur, vo, onscreen, files, **kw):
    scenes.append(dict(id=sid, kind=kind, dur=dur, vo=vo, onscreen=onscreen, files=files, **kw))

add("S00", "hook", 7,
    "เอ็นสองเส้นในไม้เดียว จับคู่ยังไงให้เข้ากับเกม และเข้ากับสีไม้ด้วย วันนี้มีสิบคู่ กับไม้แปดรุ่นค่ะ",
    ["HYBRID STRING", "จับคู่เอ็นให้เข้าเกม × เข้าสีไม้", "10 คู่เอ็น · 8 ไม้"],
    ["racquets/blade_98.webp","racquets/defyer_98_pro.jpg","racquets/ezone_100.jpg","strings/x_one_biphase.jpg","strings/hyper_g.jpg"])
add("S01", "principle", 12,
    "Hybrid คือการใช้เอ็นต่างกัน ระหว่างเส้นตั้ง หรือ Main กับเส้นนอน หรือ Cross เส้นตั้งมีผลกับฟีลโดยรวม ส่วนเส้นนอนช่วยให้เส้นตั้งเคลื่อนตัวและคืนตัว",
    ["Hybrid = เอ็น 2 ชนิดในไม้เดียว", "เส้นตั้ง (Main) · ฟีลโดยรวม", "เส้นนอน (Cross) · การเคลื่อนตัว / ความกระชับ"],
    ["(กราฟิกหน้าไม้อธิบาย — ไม่ใช่ภาพสินค้า)"])
add("S02", "material", 11,
    "เริ่มจากถามตัวเองว่าอยากได้อะไร พลัง สปิน คอนโทรล หรือฟีล โพลีเหมาะกับคนสวิงเร็วที่อยากคุมลูก มัลติให้สัมผัสนุ่มและแรงส่งมากกว่า เลือกคุณสมบัติก่อน แล้วค่อยเลือกสีค่ะ",
    ["1 อยากได้อะไร: Power · Spin · Control · Feel", "2 วัสดุ: Poly = คุมลูก / Multi = นุ่ม + แรงส่ง", "3 คุณสมบัติก่อน → แล้วค่อยเลือกสี"],
    ["strings/x_one_biphase.jpg (Multi)","strings/hyper_g.jpg (Poly)"])
add("S03", "tension", 10,
    "เรื่องความตึง ถ้าโพลีทั้งคู่ ลองเริ่มเท่ากันก่อน ถ้าผสมโพลีกับมัลติ ลองให้โพลีต่ำกว่าประมาณสองปอนด์ และต้องอยู่ในช่วงที่ไม้ระบุเสมอค่ะ",
    ["HYBRID TENSION · เส้นตั้ง (Main) / เส้นนอน (Cross)", "Poly × Poly 48/48 · Poly × Multi 48/50 · Multi × Poly 52/50 lbs", "Sources: Wilson · Tennis Warehouse · ReString"],
    ["production/tension_reference_card.md","data/tension_guide.md"])
for c in combos:
    add(c["combo_id"], "combo", 6, VO_COMBO[c["combo_id"]],
        [f'{c["combo_id"]} · {c["suggested_main"]} × {c["suggested_cross"]}', f'{c["category"]} · {c["focus"]}',
         f'ตัวอย่างค่าเริ่มต้น: เส้นตั้ง (Main) {c["starting_main_lbs"]} / เส้นนอน (Cross) {c["starting_cross_lbs"]} lbs'],
        [c["main_asset"].replace("assets/",""), c["cross_asset"].replace("assets/","")], data=c)
for _r in rackets:
    if _r["id"]=="R06": _r["starting_main_lbs"]="48"; _r["starting_cross_lbs"]="46"
for r in rackets:
    add(r["id"], "racket", 8, VO_RACKET[r["id"]],
        [f'{SHORT[r["id"]]} · {r["colorway"]}', f'{r["suggested_main"]} × {r["suggested_cross"]} · {r["string_palette"]}',
         f'ตัวอย่างค่าเริ่มต้น {r["starting_main_lbs"]}/{r["starting_cross_lbs"]} lbs · ช่วงความตึงอ้างอิงของไม้ {r["frame_reference_range_lbs"]} lbs ({RACKET_REF[r["id"]]})'],
        [r["racquet_asset"].replace("assets/",""), r["main_asset"].replace("assets/",""), r["cross_asset"].replace("assets/","")], data=r)
add("CTA", "cta", 14,
    "ทั้งหมดนี้เป็นแค่แนวทางเบื้องต้นนะคะ จากเรฟที่คนส่วนใหญ่ใช้กัน การจับคู่เอ็นไม่มีเกณฑ์ตายตัว ลองถามที่ร้านหรือผู้เชี่ยวชาญดู หรือจะลองเองก็ได้ ถ้าเป็นอีกหนึ่งความสุขของการตีเทนนิส ก็ทำเลยค่ะ ใครใช้ไม้สีอะไร ขึ้นเอ็นคู่ไหนอยู่ มาคอมเมนต์แชร์กันนะคะ ถ้าชอบคลิปนี้ อย่าลืมกดไลก์ กดแชร์ แล้วติดตามกันด้วยนะคะ",
    ["เลือกฟีลให้ตรงเกม • จับสีให้ตรงไม้", "แนวทางเบื้องต้น · ไม่มีเกณฑ์ตายตัว · ถามร้านหรือลองเองเลย", "LIKE · SHARE · FOLLOW / TikTok @lifeat15_love / FB · IG @lifeat15love"],
    ["racquets/ (ทั้ง 8 รุ่น)"])

t = 0
for s in scenes:
    s["start"], s["end"] = t, t + s["dur"]; t += s["dur"]
TOTAL = t
