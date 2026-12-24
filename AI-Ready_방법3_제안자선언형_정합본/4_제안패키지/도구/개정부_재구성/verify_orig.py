import fitz,re,sys,pathlib
sys.stdout.reconfigure(encoding="utf-8")
pdf,md,skip=sys.argv[1],sys.argv[2],{int(x) for x in sys.argv[3].split(",")}
def norm(s):
    s=s.replace("\u200b","").replace("oC","°C").replace("<br>","")
    s=re.sub(r"\*\*|`|\||^>|^#+","",s,flags=re.M)
    return re.sub(r"\s+","",s)
M=norm(pathlib.Path(md).read_text(encoding="utf-8"))
d=fitz.open(pdf); miss=0; tot=0
for i,p in enumerate(d,1):
    if i in skip: continue
    for ln in p.get_text().split("\n"):
        n=norm(ln)
        if not n or n in("정보통신단체표준(국문표준)",) or re.fullmatch(r"TTAK\.KO-[\d.]+|\d+|[ivx]+|부록Ⅰ-\d",n): continue
        tot+=1
        if n not in M: miss+=1; print(f"p{i}: {ln.strip()}")
print(f"-- {tot} lines, missing {miss}")
