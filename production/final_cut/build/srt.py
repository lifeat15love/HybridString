import json, sys
sys.path.insert(0,'.')
from scenes import scenes
tl={x['id']:x for x in json.load(open('timeline.json'))}
fix=[("Mach-เท็น","Mach-10"),("โฟร์ จี","4G"),("อะลู","ALU"),("บาโบแหลต","Babolat"),("สปี่ด","Speed"),("ดีฟายเอ้อร์","Defyer"),("Pure Aero หนึ่งร้อย","Pure Aero 100"),("Pure Aero เก้าสิบแปด","Pure Aero 98"),("ท้ายขอด","ท้ายคอร์ต"),("สองปอนด์","2 ปอนด์"),("จากเรฟที่","จาก Ref ที่"),("มีสิบคู่","มี 10 คู่"),("ไม้แปดรุ่น","ไม้ 8 รุ่น"),("คู่ที่สิบ","คู่ที่ 10")]
def ts(t):
    ms=int(round(t*1000)); h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
out=[]; n=1
for s in scenes:
    txt=s['vo']
    for a,b in fix: txt=txt.replace(a,b)
    chunks=[]; cur=''
    for w in txt.split(' '):
        if len(cur)+len(w)+1>38 and cur: chunks.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    if cur: chunks.append(cur)
    x=tl[s['id']]; t0=x['vo_at']; L=x['vo_len']; tot=sum(len(c) for c in chunks)
    for c in chunks:
        d=L*len(c)/tot; out.append(f"{n}\n{ts(t0)} --> {ts(t0+d)}\n{c}\n"); n+=1; t0+=d
open('out/Hybrid String Special EP.srt','w',encoding='utf-8').write("\n".join(out)); print('srt',n-1)
