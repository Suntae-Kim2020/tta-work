# -*- coding: utf-8 -*-
"""1594 개정부 재구성: 원 표준(제1판, 2025.12.05) 본문을 절 번호 그대로 옮기고 AI-Ready 개정 내용을 끼워 넣는다.
원 표준 본문은 RG/TTAK.KO-10.1594.pdf에서 PyMuPDF로 단락 단위로 뽑는다(표 칸·머리말·꼬리말 제외).
개정부 원천은 커밋 BASE의 md (재실행해도 같은 결과)."""
import re, subprocess, hashlib, pathlib, sys, json
import fitz
sys.stdout.reconfigure(encoding="utf-8")

PKG = pathlib.Path(r"C:/R-TTA/AI-Ready_방법3_제안자선언형_정합본/4_제안패키지/1594_AI모델메타")
PDF = r"C:/R-TTA/RG/TTAK.KO-10.1594.pdf"
BASE = "62437eb"   # 개정부 원천을 이 커밋으로 고정(재구성 전 판)
REL = "AI-Ready_방법3_제안자선언형_정합본/4_제안패키지/1594_AI모델메타/"
def head(path):
    return subprocess.run(["git", "-C", "C:/R-TTA", "show", f"{BASE}:{REL}{path}"], capture_output=True).stdout.decode("utf-8")

OLD = head("2_표준초안_AI-Ready개정부.md")
L = OLD.split("\n")

def sec(start, end=None):
    """start 제목 줄(정확히 일치) 다음부터 end 제목 줄 전까지."""
    i = L.index(start) + 1
    j = L.index(end) if end else len(L)
    return "\n".join(L[i:j]).strip("\n")

# ══ 원 표준 본문 뽑기 ═════════════════════════════════════════════
DOC = fitz.open(PDF)
def _asc(c): return c.isascii() and c.isalnum()
def page_paras(i):
    """i쪽(0부터)의 표 밖 글줄을 단락으로 잇는다. 오른쪽 끝이 짧은 줄에서 단락이 끝난다.
    쪽 끝에서 끝나지 않은 단락은 '…'를 앞에 붙여 돌려준다."""
    p = DOC[i]
    rects = [fitz.Rect(t.bbox) for t in p.find_tables().tables]
    lines = []
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            r = fitz.Rect(l["bbox"])
            if any(r.intersects(x) for x in rects) or r.y0 < 75 or r.y0 > 780: continue
            t = "".join(s["text"] for s in l["spans"])
            if t.strip(): lines.append((round(r.y0), r.x0, r.x1, t))
    lines.sort()
    m = []
    for y, x0, x1, t in lines:
        if m and abs(m[-1][0] - y) < 3: m[-1] = (m[-1][0], m[-1][1], x1, m[-1][3] + t)
        else: m.append((y, x0, x1, t))
    out, para = [], ""
    for y, x0, x1, t in m:
        if para:
            if para.endswith(" "): para = para.rstrip() + " "
            elif _asc(para[-1]) and (_asc(t.lstrip()[0]) or "\uac00" <= t.lstrip()[0] <= "\ud7a3"): para += " "
        para += t.lstrip() if para else t
        if x1 < 505:
            out.append(re.sub(r" {2,}", " ", para).strip()); para = ""
    if para: out.append("…" + re.sub(r" {2,}", " ", para).strip())
    return out

# 본문 6~24쪽을 하나의 단락 흐름으로. 쪽을 넘는 단락은 잇는다(이음 자리의 띄어쓰기는 쪽 그림으로 확인).
JOIN = {7: " ", 9: "", 18: "", 22: " "}   # 쪽 번호(0부터) → 다음 쪽 첫 단락과 잇는 글자. 21쪽 끝(AccessService)은 새 단락
STREAM = []
for i in range(5, 24):
    ps = page_paras(i)
    if STREAM and STREAM[-1].startswith("…"):
        prev = STREAM.pop()[1:]
        if (i - 1) in JOIN: ps[0] = prev + JOIN[i - 1] + ps[0]
        else: STREAM.append(prev)
    STREAM += ps
assert not any(s.startswith("…") for s in STREAM)
PRE = page_paras(2) + ["@@"] + page_paras(3)   # 서문 · Preface

def take(start, end):
    """STREAM에서 start 단락 다음부터 end 단락 전까지."""
    i = STREAM.index(start) + 1
    j = STREAM.index(end, i) if end else len(STREAM)
    return STREAM[i:j]

# 원 표준 부록 Ⅰ의 RDF 예(20~21쪽 상자). 빈 줄은 쪽 그림대로 주석 줄 앞에 둔다.
def rdf_example():
    out = []
    for i in (24, 25):
        for ln in DOC[i].get_text().split("\n"):
            if ln.strip(): out.append(ln.strip())
    k = next(n for n, x in enumerate(out) if x.startswith("@prefix rdf:"))
    out = [x for x in out[k:] if not re.fullmatch(r"정보통신단체표준\(국문표준\)|TTAK\.KO-10\.1594|\d+|<표 I\.1-20>.*", x)]
    code = []
    for x in out:
        if x.startswith("#") and code and not code[-1].startswith("#"): code.append("")
        code.append(x)
    return "\n".join(code)

# ══ 절 번호 참조 바꾸기 (개정부 산문·표에만 적용) ════════════════════
# 개정부 4절 → 6.2절(요소 정의표, 6.2.1~6.2.19 각 표) · 4.5 → 6.3 · 4.6 → 6.4 · 4.7 → 6.5 · 5절 → 7절 · 5.1 → 7.1
def R(s):
    s = s.replace("(원 표준 1절 참조)", "(이 절 앞의 원 표준 본문)")
    s = s.replace("<표 6-5>의 허용에 따라 표를 셋으로 나누었다 — <표 4-1>은", "작성지침 <표 6-5>의 허용에 따라 각 표를 셋으로 나누었다 — (가)는")
    s = s.replace("<표 4-2>는 값의 형식", "(나)는 값의 형식").replace("<표 4-3>은 어휘 바인딩", "(다)는 어휘 바인딩")
    s = s.replace("<표 4-3>의 버전 컬럼", "(다)의 버전 컬럼")
    s = s.replace("(<표 4-1>의 '원 표준 근거')", "(6.2.1~6.2.19 각 표 (가)의 '원 표준 근거')")
    s = s.replace("(<표 4-1> '원 표준 근거')", "(6.2.1~6.2.19 각 표 (가)의 '원 표준 근거')")
    s = s.replace("<표 4-2>의 단위 컬럼", "6.2절 각 표 (나)의 단위 컬럼")
    s = s.replace("<표 4-3>과 1:1로 대응", "6.2.1~6.2.19 각 표의 (다)와 1:1로 대응")
    s = s.replace("원 표기는 <표 4-3> 비고에 남김", "원 표기는 6.2절 각 표 (다)의 비고에 남김")
    s = s.replace("<표 4-3>의", "6.2절 각 표 (다)의")
    s = s.replace("4.5 단위 표의 행이 잘려", "@@OLD45@@ 단위 표의 행이 잘려")   # 종전 초안의 절 번호(바꾸지 않음)
    s = s.replace("4.6으로 다시 씀", "6.4로 다시 씀").replace("4.6과", "6.4와").replace("(4.7)은", "(6.5)는")
    s = re.sub(r"(?<![\d.])4\.5(?!\d)", "6.3", s)
    s = re.sub(r"(?<![\d.])4\.6(?!\d)", "6.4", s)
    s = re.sub(r"(?<![\d.])4\.7(?!\d)", "6.5", s)
    s = s.replace("4절", "6.2절")
    s = s.replace("(5.1)", "(7.1)")
    return s.replace("@@OLD45@@", "4.5")

def RCODE(s):   # 부속서 실물 안의 참조
    s = s.replace("(4절 <표 4-3> 비고)", "(6.2절 각 표 (다)의 비고)")
    s = s.replace("단위별 대응은 4.6과 부속서 C", "단위별 대응은 6.4와 부속서 C")
    s = s.replace("# 4절 요소 정의표(원천)", "# 6.2절 요소 정의표(원천)")
    s = s.replace("코드(4.5)", "코드(6.3)").replace("단위(4.6)", "단위(6.4)")
    s = s.replace("함께 둔다(4.7).", "함께 둔다(6.5).")
    s = s.replace("4.5 허용값 중 하나", "6.3 허용값 중 하나")
    return s

# ── 부속서 실물 갱신 + 해시
NAMES = ["부속서A_TTAK.KO-10.1594_context.jsonld", "부속서B_TTAK.KO-10.1594_shapes.ttl",
         "부속서C_TTAK.KO-10.1594_units.ttl", "부속서D_TTAK.KO-10.1594_prov.ttl",
         "부속서E_TTAK.KO-10.1594_croissant.json", "부속서F_TTAK.KO-10.1594_quality.ttl",
         "부속서G_TTAK.KO-10.1594_policy.jsonld"]
hashes, oldhash = {}, {}
for name in NAMES:
    o = head("부속서/" + name)
    oldhash[name] = hashlib.sha256(o.encode("utf-8")).hexdigest()
    t = RCODE(o)
    (PKG / "부속서" / name).write_bytes(t.encode("utf-8"))
    hashes[name] = (o, t, hashlib.sha256(t.encode("utf-8")).hexdigest())

def annex(letter, start, end):
    """부속서 절: 산문은 R(), 코드블록은 갱신된 실물로(종전 수록본이 종전 실물과 같은지 확인), 해시 칸은 새 값으로."""
    body = sec(start, end)
    name = [n for n in hashes if n.startswith(f"부속서{letter}_")][0]
    o, text, h = hashes[name]
    parts = re.split(r"(```\n.*?```)", body, flags=re.S)
    out = []
    for p in parts:
        if p.startswith("```"):
            assert p == "```\n" + o + "```", f"부속서 {letter} 수록본이 종전 실물과 다름"
            out.append("```\n" + text + "```")
        else: out.append(R(p))
    body = "".join(out)
    body = body.replace(f"sha256:{oldhash[name]}", f"sha256:{h}")
    assert not re.search(r"`sha256:(?!%s)[0-9a-f]{64}`" % h, body)
    return f"{start}\n\n{body}"

# ── 요소 정의표를 원 표준 표별로 나누기
def rows(start, end):
    t = sec(start, end).split("\n")
    tbl = [x for x in t if x.startswith("|")]
    pre = [x for x in t if not x.startswith("|") and x.strip()]
    return pre, tbl[0], tbl[1], {re.match(r"\| `(\w+)`", x).group(1): x for x in tbl[2:]}

P1, H1, S1, T1 = rows("### 4.2 요소 — 정의 <표 4-1>", "### 4.3 요소 — 값의 형식 <표 4-2>")
_, H2, S2, T2 = rows("### 4.3 요소 — 값의 형식 <표 4-2>", "### 4.4 요소 — 어휘 바인딩 <표 4-3>")
P3, H3, S3, T3 = rows("### 4.4 요소 — 어휘 바인딩 <표 4-3>", "### 4.5 코드·열거값")

# 원 표준 근거('<표 6-n> #k')로 표마다 원 표준의 행 순서대로 모은다.
TAB = {n: [] for n in range(1, 20)}
for name, row in T1.items():
    basis = row.strip().strip("|").split("|")[-1]
    for n, k in re.findall(r"<표 6-(\d+)> #(\d+)", basis):
        TAB[int(n)].append((int(k), name))
# 원 표준 표에 없는 요소(본문 서술·신설)는 필수 여부 컬럼의 객체에 따라 그 객체의 표 끝에 둔다.
EXTRA = {1: ["hasFile", "hasConfiguration", "accessService", "wasDerivedFrom"], 3: ["accessRights"]}
for n, names in EXTRA.items():
    for name in names:
        assert "<표 6-" not in T1[name].split("|")[-2], name
        TAB[n].append((999, name))
ORDER = {n: [nm for _, nm in sorted(v, key=lambda x: x[0])] for n, v in TAB.items()}

def josa(n): return "를" if n % 10 in (2, 4, 5, 9) else "을"
used = set()
def element_tables(n, caption):
    names = ORDER[n]
    used.update(names)
    line = (f"**[개정 대체]** 원 표준의 <표 6-{n}>{josa(n)} 다음 요소 정의표로 대체한다. "
            "표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).")
    if n in EXTRA:
        line += " 표 끝의 " + "·".join(f"`{x}`" for x in EXTRA[n]) + "는 원 표준의 표에 없는 요소다((가)의 '원 표준 근거')."
    if n == 15:
        line += " 원 표준 <표 6-15>는 <표 6-14>의 행을 그대로 반복하므로 같은 요소를 적으며, 실행 환경 형상에는 적용하지 않는다(6.5)."
    out = [line]
    for tag, (hd, sp, T) in zip(["(가) 정의", "(나) 값의 형식", "(다) 어휘 바인딩"],
                                [(H1, S1, T1), (H2, S2, T2), (H3, S3, T3)]):
        out += ["", f"**{caption} — {tag}**", "", hd, sp] + [R(T[x]) for x in names]
    return "\n".join(out)
ALL = set(T1)

# ══ 원 표준 쪽 그림 · 본문 그림(200dpi) ═════════════════════════════
IMG = PKG / "원표준_쪽그림"; IMG.mkdir(exist_ok=True)
for pg in (1, 2):
    DOC[pg - 1].get_pixmap(dpi=200).save(IMG / f"원표준_{pg}쪽.png")
FIGS = {"그림5-1": (7, (71, 519, 524, 707)), "그림5-2": (8, (77, 226, 518, 410)), "그림5-3": (8, (71, 504, 516, 750))}
for f, (pg, bb) in FIGS.items():
    DOC[pg].get_pixmap(dpi=200, clip=fitz.Rect(*bb)).save(IMG / f"{f}.png")
def figure(f, alt):
    # hwpx에는 figure 지시어로 싣고, md 미리보기용 그림 링크는 skip 안에 둔다.
    return (f"<!-- hwpx:figure 원표준_쪽그림/{f}.png 200 -->\n"
            f"<!-- hwpx:skip -->\n![{alt}](원표준_쪽그림/{f}.png)\n<!-- hwpx:/skip -->")

NOTES = ("> 이 초안은 원 표준(제1판, 2025.12.05)의 본문을 **절 번호 그대로** 옮기고, 그 위에 AI-Ready 개정 내용을 더한 개정판 초안이다. "
         "원 표준 본문은 글자 그대로 옮겼으며(원문의 표기 포함), AI-Ready 개정으로 새로 넣는 부분에는 **[개정 추가]**, 원 표준의 내용을 바꾸는 부분에는 **[개정 대체]** 표시를 붙였다. "
         "원 표준의 <표 6-1>~<표 6-19>는 같은 번호의 요소 정의표로 대체하고(6.2.1~6.2.19), 코드·단위·형상 제약은 6.3~6.5에, 기계가독 산출물은 7절과 부속서 A~G에 둔다. "
         "원 표준의 그림 5-1~5-3은 원 표준에서 오려 낸 그림으로 싣는다. 표지와 그다음 쪽(위원회·발행 정보)은 원 표준 제1판의 쪽을 그대로 실었다. "
         "절 번호와 양식은 「정보통신단체표준 작성지침(TTAR-09.0040)」과 그 AI-Ready 개정안(6.5.3·6.5.7·6.6·6.7)을 따른다."
         + "\n\n" + L[5])

# ══════════════════════════════════════════════════════════════════
doc = []
A = doc.append

A(L[0]); A("")
A("""<!-- hwpx:paper a4 -->
<!-- hwpx:notitle -->
<!-- hwpx:pageimage 원표준_쪽그림/원표준_1쪽.png -->
<!-- hwpx:skip -->
**[원 표준 표지]** 정보통신단체표준(국문표준) · TTAK.KO-10.1594 · 제정일 2025.12.05.

AI 모델의 학습 데이터세트 관리와 상호운용성 지원을 위한 메타데이터

Metadata for Supporting the Management and Interoperability of Training Datasets for AI Models
<!-- hwpx:/skip -->
""")
A("""<!-- hwpx:pagebreak -->
<!-- hwpx:pageimage 원표준_쪽그림/원표준_2쪽.png -->
<!-- hwpx:skip -->
**표준초안 검토 위원회** 메타데이터 프로젝트그룹(PG606)

**표준안 심의 위원회** 소프트웨어/콘텐츠 기술위원회(TC6)

|  | 성명 | 소 속 | 직위 | 위원회 및 직위 |
|---|---|---|---|---|
| 표준(과제) 제안 | 서태설 | 한국과학기술정보연구원 | 전문위원 | PG606 부의장 |
|  | 김장원 | 국립군산대학교 | 교수 | PG606 위원 |
|  | 지능정보기술포럼 |  |  |  |
| 표준 초안 에디터 | 김장원 | 국립군산대학교 | 교수 | PG606 위원 |
|  | 서태설 | 한국과학기술정보연구원 | 전문위원 | PG606 부의장 |
| 사무국 담당 | 정국현 | TTA | 전임 | - |

본 표준에 대한 저작권은 TTA에 있으며, TTA와 사전 협의 없이 이 문서의 전체 또는 일부를 상업적 목적으로 복제 또는 배포해서는 안 됩니다.

본 표준 발간 이전에 접수된 지식재산권 확약서 정보는 본 표준의 ‘부록(지식재산권 확약서 정보)’에 명시하고 있으며, 이후 접수된 지식재산권 확약서는 TTA 웹사이트에서 확인할 수 있습니다. 준용표준인 경우 해당 표준화기구 또는 단체의 웹사이트에서 이를 확인해야 합니다.

본 표준과 관련하여 접수된 확약서 외의 지식재산권이 존재할 수 있습니다.

발행인 : 한국정보통신기술협회 회장<br>발행처 : 한국정보통신기술협회<br>13591, 경기도 성남시 분당구 분당로 47<br>Tel : 1551-1774, Fax : 031-724-0109<br>발행일 : 2025. 12. 05.
<!-- hwpx:/skip -->
""")

# 서문 · Preface (원 표준 i·ii쪽)
def front(ps):
    out = []
    for x in ps:
        if x in ("서 문", "Preface"): continue
        m = re.match(r"^(\d) (.+)$", x)
        out += [f"### {m.group(1)} {m.group(2)}" if m else x, ""]
    return "\n".join(out)
k = PRE.index("@@")
A("<!-- hwpx:pagebreak -->\n<!-- hwpx:pagenum roman -->\n## 서문\n")
A(front(PRE[:k]))
A("**[개정 추가] AI-Ready 개정의 목적**")
A("")
A(sec("## 서문", "## 1. 적용범위"))
A("\n<!-- hwpx:pagebreak -->\n## Preface\n")
A(front(PRE[k + 1:]))
A("@@TOC@@")
A("""
<!-- hwpx:pagebreak -->
<!-- hwpx:pagenum digit -->
<!-- hwpx:center -->
!! AI 모델의 학습 데이터세트 관리와 상호운용성 지원을 위한 메타데이터
! (Metadata for supporting the Management and Interoperability of Training Datasets for AI Models)
<!-- hwpx:/center -->
""")
assert STREAM[0] == "AI 모델의 학습 데이터세트 관리와 상호운용성 지원을 위한 메타데이터" and STREAM[1].startswith("(Metadata")

A("## 1 적용 범위\n")
A("\n\n".join(take("1 적용 범위", "2 인용 표준"))); A("")
A("> **[개정 추가]** " + R(sec("## 1. 적용범위", "## 2. 인용 표준"))); A("")

A("## 2 인용 표준\n")
assert take("2 인용 표준", "3 용어 정의") == ["해당 없음"]
A("**[개정 대체]** 원 표준의 \"해당 없음\"을 다음으로 대체한다.\n")
A(R(sec("## 2. 인용 표준", "## 3. 용어, 정의 및 약어"))); A("")

A("## 3 용어 정의\n")
for x in take("3 용어 정의", "4 약어"):
    m = re.match(r"^(3\.\d+) ?(.+)$", x)
    A(f"**{m.group(1)} {m.group(2)}**" if m else x); A("")
terms = [x for x in sec("## 3. 용어, 정의 및 약어", "## 4. 데이터 요소 정의 (요소 정의표)").split("\n") if x.startswith("| ") and not x.startswith("| 용어")]
A(f"**[개정 추가]** AI-Ready 개정으로 다음 용어를 추가한다(3.10~3.{9 + len(terms)}).\n")
for k, row in enumerate(terms, 10):
    term, dfn = [c.strip() for c in row.strip("|").split("|")]
    A(f"**3.{k} {term}**"); A(""); A(R(dfn)); A("")

A("## 4 약어\n")
pairs = []
for x in take("4 약어", "5 AI 모델 및 데이터세트의 상호운용을 위한 메타데이터 요소"):
    m = re.match(r"^(DCAT|RDF|SKOS|KOAI|URI)(.+)$", x); pairs.append(f"{m.group(1)}\u3000{m.group(2)}")
assert len(pairs) == 5
A("<br>".join(pairs)); A("")

A("## 5 AI 모델 및 데이터세트의 상호운용을 위한 메타데이터 요소\n")
A("### 5.1 메타데이터 어휘 개요\n")
s51 = take("5.1 메타데이터 어휘 개요", "5.2 메타데이터 표기 원칙")
cap1 = "(그림 5-1) 허깅페이스에서 제안하고 있는 파이프라인 기반의 AI 모델의 재현성 방안"
cap3 = "(그림 5-3) AI 모델, 데이터세트 및 프로세스를 위한 클래스들 간 관계도"
assert len(s51) == 5 and s51[1] == cap1 and s51[4] == cap3, s51
A(s51[0]); A("")
A(figure("그림5-1", cap1)); A(""); A(cap1); A("")
A(s51[2]); A("")
A(figure("그림5-2", "그림 5-2 (원 표준에 표제 없음)")); A("")
A(s51[3]); A("")
A(figure("그림5-3", cap3)); A(""); A(cap3); A("")

A("### 5.2 메타데이터 표기 원칙\n")
s52 = take("5.2 메타데이터 표기 원칙", "6 AI 모델의 학습 데이터세트 및 프로세스에 대한 메타데이터 스키마")
assert s52[1] == "<표 5-1> 메타데이터 표기 속성"
A(s52[0]); A("")
A("**<표 5-1> 메타데이터 표기 속성**\n")
A("""| 항목명 | 설명 |
|---|---|
| 번호 | 각 속성 항목의 고유 번호를 나타내며, 본 표준 내에서 참조하거나 식별할 때 사용된다. |
| 속성명 | 메타데이터에서 정의된 속성의 이름으로 일반적으로 RDF 속성의 로컬 이름을 구성하는데 사용된다. |
| 접두어(prefix) | 속성이 소속된 네임스페이스의 접두어를 표기하는데 사용된다.<br>예시: koai, dct, dcat, skos, schema 등 |
| 범위(Range) | 해당 속성(Property)이 가질 수 있는 값의 데이터 타입 또는 클래스 유형을 정의하는 제약 조건이다. 예시로 rdfs:Literal(일반 텍스트)이나 xsd:dateTime(날짜/시간)과 같은 단순 데이터 형식일 수도 있고, 다른 클래스의 인스턴스가 되어 클래스 간의 관계를 표현할 수도 있다. |
| 설명 | 해당 용어가 법률에 있으면 우선적으로 적용하고, 정의를 수정하지 않는다. |
| 필수여부 | 각 속성에 필수 여부를 명시하고 ‘필수(Mandatory, M)’, ‘권장(Recommended, R)’, ‘선택(Optional, O)’ 으로 구분하여 표기된다. |
""")
A("> **[개정 추가]** 6.2.1~6.2.19의 요소 정의표는 <표 5-1>의 항목을 작성지침 <표 6-5>의 컬럼으로 나누어 적는다. "
  "번호는 (가)의 '원 표준 근거'(`<표 6-n> #k`)로, 속성명은 요소 이름으로, 접두어는 (다)의 출처·전역 어휘 식별자(IRI)로, "
  "범위는 (나)의 데이터 유형·값 영역으로, 설명은 (가)의 정의로, 필수여부는 (나)의 필수 여부로 옮긴다. "
  "M은 필수, R은 선택(권장), O는 선택이다(6.2)."); A("")

A("## 6 AI 모델의 학습 데이터세트 및 프로세스에 대한 메타데이터 스키마\n")
A("### 6.1 목적\n")
A("\n\n".join(take("6.1 목적", "6.2 클래스와 속성에 대한 메타데이터 표현"))); A("")
A("### 6.2 클래스와 속성에 대한 메타데이터 표현\n")
assert take("6.2 클래스와 속성에 대한 메타데이터 표현", "6.2.1 AIModel 클래스") == []
A("**[개정 추가] 요소 정의표**\n")
intro = sec("## 4. 데이터 요소 정의 (요소 정의표)", "### 4.1 객체(클래스)").split("\n")
A(R("\n".join(x for x in intro if not x.startswith(">")).strip())); A("")
A(R("\n".join(x for x in intro if x.startswith(">")).replace("\n> **개정부", "\n\n> **개정부"))); A("")
A(R("\n".join(P1))); A("")
A(R("\n".join(P3))); A("")
A("**[개정 추가] 객체(클래스)**\n")
A(R(sec("### 4.1 객체(클래스)", "### 4.2 요소 — 정의 <표 4-1>"))); A("")

# 6.2.1 ~ 6.2.19
heads = [x for x in STREAM if re.match(r"^6\.2\.\d+ ", x)]
assert len(heads) == 19
for n, h in enumerate(heads, 1):
    body = take(h, heads[n]) if n < 19 else STREAM[STREAM.index(h) + 1:]
    caps = [x for x in body if x.startswith(f"<표 6-{n}> ")]
    assert len(caps) == 1, (n, caps)
    A(f"#### {h}\n")
    for x in body:
        if x != caps[0]: A(x); A("")
    A(element_tables(n, caps[0])); A("")

A("### 6.3 코드·열거값 [개정 추가]\n")
A(R(sec("### 4.5 코드·열거값", "### 4.6 단위"))); A("")
A("### 6.4 단위 [개정 추가]\n")
A(R(sec("### 4.6 단위", "### 4.7 형상 전체에 걸리는 값 제약"))); A("")
A("### 6.5 형상 전체에 걸리는 값 제약 [개정 추가]\n")
A(R(sec("### 4.7 형상 전체에 걸리는 값 제약", "## 5. 기계가독 산출물 및 부속서"))); A("")

A("## 7 기계가독 산출물 및 부속서 [개정 추가]\n")
A(R(sec("## 5. 기계가독 산출물 및 부속서", "### 5.1 산출물의 이용조건"))); A("")
A("### 7.1 산출물의 이용조건\n")
A(R(sec("### 5.1 산출물의 이용조건", "### 5.2 부속서 번호"))); A("")
A("### 7.2 부속서 번호\n")
A(R(sec("### 5.2 부속서 번호", "## 부속서 A JSON-LD @context"))); A("")
AN = ["## 부속서 A JSON-LD @context", "## 부속서 B SHACL 형상(값 제약 검증)", "## 부속서 C QUDT/UCUM 단위 정의",
      "## 부속서 D PROV-O 출처 그래프", "## 부속서 E Croissant ML 계층(학습·검증·시험 분할)", "## 부속서 F DQV 품질 측도",
      "## 부속서 G ODRL 이용정책", "## 부록 (자유 작성) 참조구현 안내"]
for a, b in zip(AN, AN[1:]):
    A(annex(a.split()[2], a, b)); A("")

NOTE = "(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)"
p25 = page_paras(24)
s_i1 = p25[p25.index("Ⅰ.1 AI모델, 데이터세트, 프로세스에 대한 RDF 표현 예") + 1]
A(f"## 부록 Ⅰ 메타데이터 어휘에 대한 RDF 표현\n\n{NOTE}\n")
A("### Ⅰ.1 AI모델, 데이터세트, 프로세스에 대한 RDF 표현 예\n")
A(s_i1); A("")
A("**<표 I.1-20> 메타데이터에 대한 RDF 표현 일부 예**\n")
A("```\n" + rdf_example() + "\n```"); A("")
A(f"## 부록 Ⅱ 참조구현 안내 [개정 추가]\n\n{NOTE}\n")
A(R(sec("## 부록 (자유 작성) 참조구현 안내", "## 부록 (자유 작성) 원 표준 대비 교정 사항"))); A("")
A(f"## 부록 Ⅲ 원 표준 대비 교정 사항 [개정 추가]\n\n{NOTE}\n")
A(R(sec("## 부록 (자유 작성) 원 표준 대비 교정 사항"))); A("")
A(f"""> **[개정 대체]** 원 표준의 부록 Ⅱ-1~Ⅱ-6은 AI-Ready 개정으로 자유 작성 부록 Ⅱ·Ⅲ이 그 자리에 들어서므로 부록 Ⅳ-1~Ⅳ-6으로 번호를 바꾼다(내용은 원 표준과 같다).

## 부록 Ⅳ-1 지식재산권 확약서 정보

{NOTE}

아래에 기재된 지식재산권 확약서 이외에도 본 표준이 발간된 후 접수된 확약서가 있을 수 있으니, TTA 웹사이트에서 확인하시기 바랍니다. 단, 준용 표준인 경우 해당 표준화 기구 및 단체의 웹사이트에서 이를 확인해야 합니다.

해당 사항 없음.

## 부록 Ⅳ-2 시험인증 관련 사항

{NOTE}

해당 사항 없음.

## 부록 Ⅳ-3 본 표준의 연계(family) 표준

{NOTE}

해당 사항 없음.

## 부록 Ⅳ-4 참고 문헌

{NOTE}

아래 기재된 참고 문헌의 발간일이 기재된 경우, 해당 표준(문서)의 해당 버전에 대해서만 유효하며, 연도를 표시하지 않은 경우에는 해당 표준(권고)의 최신 버전을 따른다.

[1] Huggingface, https://huggingface.co/

[2] DCAT(Data Catalog Vocabulary (DCAT) - Version 3), W3Chttps://www.w3.org/TR/vocab-dcat-3/

[3] SKOS(Simple Knowledge Organization System), https://www.w3.org/2004/02/skos/

[4] Mitchell, Margaret, Simone Wu, Andrew Zaldivar, Parker Barnes, Lucy Vasserman, Ben Hutchinson, Elena Spitzer, Inioluwa Deborah Raji, and Timnit Gebru. "Model cards for model reporting." In Proceedings of the conference on fairness, accountability, and transparency, pp. 220-229. 2019.

[5] Anna, S. M. E. K. H. O. V. "Implementing the OECD AI Principles:-Challenges and Best Practices." (2022).

[6] Pedregosa, F., G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, O. Grisel, M. Blondel, P. Prettenhofer, R. Weiss, and V. Dubourg. "Scikit-learn: machine learning in python, journal of machine learning research. vol 12 (Oct)." (2011): 2825-2830.

> **[개정 대체]** [2] DCAT와 [3] SKOS는 요소 의미가 규범적으로 의존하므로 2절 인용 표준(Data Catalog Vocabulary (DCAT) 3 · SKOS Simple Knowledge Organization System)으로 올린다.

## 부록 Ⅳ-5 영문표준 해설서

{NOTE}

해당 사항 없음.

## 부록 Ⅳ-6 표준의 이력

{NOTE}

| 판수 | 채택일 | 표준번호 | 내용 | 담당 위원회 |
|---|---|---|---|---|
| 제1판 | 2025.12.05 | 제정<br>TTAK.KO-10.1594 | - | 메타데이터<br>프로젝트그룹<br>(PG606) |
""")

out = "\n".join(doc)
out = re.sub(r"\n(## (?:부속서 [A-G]|부록) )", r"\n<!-- hwpx:pagebreak -->\n\1", out)
PAGES = pathlib.Path(__file__).with_name("pages_1594.json")
pages = json.loads(PAGES.read_text(encoding="utf-8")) if PAGES.exists() else {}
toc = []
body_started = False
for ln in out.split("\n"):
    m = re.match(r"^(##|###) (.+)$", ln)
    if not m: continue
    t = m.group(2).replace(" [개정 추가]", "")
    if t == "1 적용 범위": body_started = True
    if not body_started: continue
    if m.group(1) == "###" and not re.match(r"^\d+\.\d+ ", t): continue
    toc.append((("\u3000" if m.group(1) == "###" else "") + t, pages.get(t, "00")))
TOC = ("<!-- hwpx:pagebreak -->\n## 목   차\n\n| 절 | 쪽 |\n|---|---|\n" +
       "\n".join(f"| {t} | {pg} |" for t, pg in toc))
out = out.replace("@@TOC@@", TOC + "\n\n" + NOTES)
out = re.sub(r"\n{3,}", "\n\n", out)
assert used == ALL, (ALL - used, used - ALL)
(PKG / "2_표준초안_AI-Ready개정부.md").write_text(out, encoding="utf-8")
print("written", len(out.split("\n")), "lines")
for n, (o, t, h) in hashes.items(): print(n, "changed" if o != t else "same", oldhash[n][:12], "->", h[:12])

# 자가점검표(3_) 갱신: 요소 정의표 위치와 해시 앞 12자리
p3 = PKG / "3_별지제21-1호서식_AI-Ready_자가점검표.md"
s3 = head("3_별지제21-1호서식_AI-Ready_자가점검표.md")
s3 = s3.replace("| 4절 <표 4-1> 정의 · <표 4-3> 전역 어휘 식별자 컬럼 |", "| 6.2.1~6.2.19 요소 정의표 (가) 정의 · (다) 전역 어휘 식별자 컬럼 |")
s3 = s3.replace("| 본문 4절 |", "| 본문 6.2.1~6.2.19 |")
for n, (o, t, h) in hashes.items(): s3 = s3.replace(f"sha256 {oldhash[n][:12]}…", f"sha256 {h[:12]}…")
assert "4절" not in s3 and "<표 4-" not in s3
p3.write_text(s3, encoding="utf-8")

# 확인: 본문 수록본 = 실물, 해시 = 실물
for n, (o, t, h) in hashes.items():
    disk = (PKG / "부속서" / n).read_bytes()
    assert hashlib.sha256(disk).hexdigest() == h, n
    assert ("```\n" + disk.decode("utf-8") + "```") in out, n
    assert f"sha256:{h}" in out, n
    if not n.startswith("부속서E"): assert f"sha256 {h[:12]}" in s3, n
# 남은 옛 참조
for i, ln in enumerate(out.split("\n"), 1):
    if re.search(r"(?<![\d.])4\.[1-7](?!\d)|4절|표 4-|(?<![\d.])5\.[12](?!\d)|5절|원 표준 \d절 참조", ln):
        print("LEFT", i, ln[:160])
