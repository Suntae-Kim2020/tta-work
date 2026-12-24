import fitz,re,sys,json,pathlib
sys.stdout.reconfigure(encoding="utf-8")
pdf,md,out=sys.argv[1:4]
d=fitz.open(pdf)
lines=pathlib.Path(md).read_text(encoding="utf-8").split("\n")
k=lines.index("## 목   차")+4
toc=[]
while lines[k].startswith("|"):
    toc.append(lines[k].strip("|").rsplit("|",1)[0].strip().lstrip("\u3000")); k+=1
# 본문 첫 쪽 = 쪽 번호 '1'이 찍힌 첫 쪽
def foot(p):
    t=[x.strip() for x in p.get_text().split("\n") if x.strip()]
    return t[0] if t else ""
start=next(i for i,p in enumerate(d) if foot(p)=="1")
res={}; i=start
for t in toc:
    while i<len(d):
        ls=[x.strip() for x in d[i].get_text().split("\n")]
        if any(x==t or x.startswith(t+" [") for x in ls): break
        i+=1
    if i==len(d): print("NOT FOUND",t); sys.exit(1)
    res[t]=str(i-start+1)
json.dump(res,open(out,"w",encoding="utf-8"),ensure_ascii=False,indent=0)
for t,p in res.items(): print(p.rjust(3),t)
