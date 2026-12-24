# -*- coding: utf-8 -*-
"""1510 개정부 재구성: 원 표준(제1판) 본문을 절 번호 그대로 옮기고 AI-Ready 개정 내용을 끼워 넣는다.
- 원 표준 글자는 PDF에서 줄 번호(아래 TXT, 1510 PDF를 쪽마다 get_text 한 결과)로 잘라 이어 붙인다(글자 그대로).
- 개정부 원천은 BASE 커밋의 md (재실행해도 같은 결과).
- 원 표준에 부속서 A(코드리스트)가 있으므로 개정부 부속서 A·B·C를 B·C·D로 바꾸고 파일 이름·해시도 바꾼다.
- 선언서(1_)·자가점검표(3_)의 부속서 번호·파일 이름·해시·절 참조도 함께 고친다."""
import re, subprocess, hashlib, pathlib, sys, json
import fitz
sys.stdout.reconfigure(encoding="utf-8")

ROOT = pathlib.Path(r"C:/R-TTA")
PKG = ROOT / "AI-Ready_방법3_제안자선언형_정합본/4_제안패키지/1510_국토공통모델"
PDF = ROOT / "TG/03_TTAK.KO-10.1510_디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델.pdf"
BASE = "62437eb"   # 개정부 원천을 이 커밋으로 고정(재구성 전 판)
REL = "AI-Ready_방법3_제안자선언형_정합본/4_제안패키지/1510_국토공통모델/"
def head(path):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{BASE}:{REL}{path}"], capture_output=True).stdout.decode("utf-8")

# ── 원 표준 글자 (줄 번호는 1부터, 쪽 머리 "===== PAGE n =====" 줄 포함)
_d = fitz.open(str(PDF))
TXT = [""] + "".join(f"\n===== PAGE {i} =====\n" + p.get_text() for i, p in enumerate(_d, 1)).split("\n")
_SKIP = re.compile(r"=====.*|정보통신단체표준\(국문표준\)|TTAK\.KO-10\.1510|\d+|[ivx]+|")
def J(a, b=None):
    """a~b 줄을 한 문단으로: 앞 줄이 공백으로 끝나면 띄우고, 아니면(낱말 중간에서 끊긴 줄) 붙인다."""
    out, prev = "", ""
    for ln in TXT[a:(b or a) + 1]:
        if _SKIP.fullmatch(ln.strip()): continue
        out += (" " if out and prev[-1:].isspace() else "") + ln.strip()
        prev = ln
    return out
def CODE(*ranges):
    """코드 상자: 줄을 그대로(앞 들여쓰기 유지)."""
    ls = []
    for a, b in ranges:
        ls += [ln.rstrip() for ln in TXT[a:b + 1] if not _SKIP.fullmatch(ln.strip()) or ln.strip() == ""]
    return "```\n" + "\n".join(x for x in ls if x.strip()) + "\n```"
def P(*specs):
    """여러 문단."""
    return "\n\n".join(J(*s) if isinstance(s, tuple) else J(s) for s in specs)

def FIG(no, a, b=None):
    """원 표준 그림: md에는 잘라 낸 그림 파일 링크(hwpx에는 싣지 않음), 그림 제목·출처는 가운데 정렬로."""
    cap = J(a)
    title = re.sub(r"^\(그림 [^)]*\)\s*", "", cap).rstrip(" #")
    lines = [cap] + ([J(a + 1, b)] if b else [])
    return (f"<!-- hwpx:skip -->\n![그림 {no} {title}](원표준_쪽그림/그림_{no}.png)\n<!-- hwpx:/skip -->\n"
            f"<!-- hwpx:figure 원표준_쪽그림/그림_{no}.png 200 -->\n"
            "<!-- hwpx:center -->\n" + "\n".join(lines) + "\n<!-- hwpx:/center -->")

OLD = head("2_표준초안_AI-Ready개정부.md")
L = OLD.split("\n")
def sec(start, end=None):
    i = L.index(start) + 1
    j = L.index(end) if end else len(L)
    return "\n".join(L[i:j]).strip("\n")

# ── 부속서 번호 옮기기: 개정부의 기계가독 부속서 A·B·C → B·C·D (원 표준 부속서 A 코드리스트·A.n 참조는 그대로)
def _nx(c): return chr(ord(c) + 1)
def SHIFT(s):
    s = re.sub(r"(?<!원 표준 )부속서 ([A-C](?:·[A-C])*)(?![.A-Za-z0-9])(?! 코드리스트)",
               lambda m: "부속서 " + "·".join(_nx(c) for c in m.group(1).split("·")), s)
    s = re.sub(r"부속서([A-C])_TTAK", lambda m: f"부속서{_nx(m.group(1))}_TTAK", s)
    return s

# ── 절 번호 참조 바꾸기 (개정부 산문·표에만 적용)
def R(s):
    s = SHIFT(s)
    s = s.replace("(원 표준 1절 참조)", "(이 절 앞의 원 표준 본문)")
    s = s.replace("<표 4-3>과 1:1로 대응", "각 요소 정의표 (다)와 1:1로 대응")
    s = s.replace("<표 4-3>의 IRI", "각 요소 정의표 (다)의 IRI")
    s = s.replace("노드(4.1)", "노드(5.1.4)")
    s = s.replace("이 개정부 초안은 작성 편의상 A부터 적었다",
                  "원 표준에 부속서 A(코드리스트)가 있으므로 이 개정의 기계가독 산출물은 부속서 B부터 부여한다")
    s = re.sub(r"(?<![\d.])4\.5(?!\d)", "6.3", s)
    s = re.sub(r"(?<![\d.])4\.6(?!\d)", "6.4", s)
    s = s.replace("4절", "5·6절")
    s = s.replace("(5.1)", "(7.1)")
    return s

def RCODE(s):   # 부속서 실물 안의 참조
    s = SHIFT(s)
    s = s.replace("# 4절 요소 정의표(원천)", "# 5·6절 요소 정의표(원천)")
    s = s.replace("코드리스트(4.5, 원 표준 부속서 A)", "코드리스트(6.3, 원 표준 부속서 A)")
    return s

# ── 부속서 실물: 이름 바꾸기 + 갱신 + 해시
OLDNAMES = ["부속서A_TTAK.KO-10.1510_context.jsonld", "부속서B_TTAK.KO-10.1510_shapes.ttl", "부속서C_TTAK.KO-10.1510_prov.ttl"]
hashes, oldhash = {}, {}
for name in OLDNAMES:
    src = head("부속서/" + name)
    oldhash[name] = hashlib.sha256(src.encode("utf-8")).hexdigest()
    new = SHIFT(name)
    t = RCODE(src)
    (PKG / "부속서" / new).write_bytes(t.encode("utf-8"))
    hashes[new] = (t, hashlib.sha256(t.encode("utf-8")).hexdigest(), name)
for name in OLDNAMES:   # 옛 이름 파일 지우기(새 이름과 겹치지 않는 것만)
    p = PKG / "부속서" / name
    if name not in hashes and p.exists(): p.unlink()

def annex(letter, start, end):
    """부속서 절(개정부 문자 기준): 산문은 R(), 코드블록은 갱신된 실물로, 해시 칸은 새 값으로, 소절 번호도 옮김."""
    body = sec(start, end)
    name = [n for n in hashes if n.startswith(f"부속서{_nx(letter)}_")][0]
    text, h, _ = hashes[name]
    parts = re.split(r"(```\n.*?```)", body, flags=re.S)
    out = []
    for p in parts:
        if p.startswith("```"): out.append("```\n" + text + "```")
        else: out.append(R(p))
    body = "".join(out)
    body = re.sub(r"`sha256:[0-9a-f]{64}`", f"`sha256:{h}`", body)
    body = re.sub(rf"^### {letter}\.", f"### {_nx(letter)}.", body, flags=re.M)
    return f"{SHIFT(start)}\n\n{body}"

# ── 요소 정의표를 원 표준 표별로 나누기
def rows(start, end):
    t = sec(start, end).split("\n")
    tbl = [x for x in t if x.startswith("|")]
    pre = [x for x in t if not x.startswith("|") and x.strip()]
    return pre, tbl[0], tbl[1], {re.match(r"\| `(\w+)`", x).group(1): x for x in tbl[2:]}

P1, H1, S1, T1 = rows("### 4.2 요소 — 정의 <표 4-1>", "### 4.3 요소 — 값의 형식 <표 4-2>")
_, H2, S2, T2 = rows("### 4.3 요소 — 값의 형식 <표 4-2>", "### 4.4 요소 — 어휘 바인딩 <표 4-3>")
P3, H3, S3, T3 = rows("### 4.4 요소 — 어휘 바인딩 <표 4-3>", "### 4.5 코드·열거값")

OBJ = {
    "5-4": ("Building 모듈에 추가된 속성정보", "를", ["cityObjectMemberId", "gisBuildingId", "ufid", "jusoBuildingId", "dtmName", "dtmCode",
            "dtmObjName", "storeysAboveGround", "storeysBelowGround", "geometryType", "mapScale", "creationDate", "updateDate"]),
    "5-6": ("Dynamizer 모듈에 추가된 속성정보", "을", ["opendataId", "surfaceId", "cityObjectMemberId", "visValue", "xCoordinate",
            "yCoordinate", "zCoordinate", "storeyName", "observation", "observedAt"]),
    "5-7": ("기하 요소", None, ["geometry", "asWKT"]),
    "6-1": ("코드 요소", None, ["class", "function", "usage"]),
}
used = set()
def element_tables(no):
    title, pp, names = OBJ[no]
    used.update(names)
    if pp:
        head_ = f"**[개정 대체]** 원 표준의 <표 {no}>{pp} 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(5.1.4)."
    else:
        head_ = f"**[개정 추가]** 다음 요소 정의표 <표 {no}>를 둔다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(5.1.4)."
    out = [head_]
    for tag, (hd, sp, T) in zip(["(가) 정의", "(나) 값의 형식", "(다) 어휘 바인딩"],
                                [(H1, S1, T1), (H2, S2, T2), (H3, S3, T3)]):
        out += ["", f"**<표 {no}> {title} — {tag}**", "", hd, sp] + [R(T[n]) for n in names]
    return "\n".join(out)
ALL = set(T1)

# ── 원 표준 부속서 A 코드리스트: 개정부 4.5(원 표준 부속서 A를 그대로 계승한 표)에서 행을 만든다
T45 = [x for x in sec("### 4.5 코드·열거값", "### 4.6 형상 전체에 걸리는 값 제약").split("\n") if x.startswith("| `")]
CODES = {}
for row in T45:
    c = [x.strip() for x in row.strip("|").split("|")]
    k = re.search(r"부속서 A\.(\d)", c[1]).group(1)
    CODES[k] = [re.match(r"(\d{3}) (.+)", it).groups() for it in c[2].split(" · ")]
ATITLE = {"1": "Building class", "2": "Building function / usage", "3": "BuildingRoom class", "4": "BuildingRoom function / usage",
          "5": "Door class", "6": "Door function / usage", "7": "Window class", "8": "BuildingInstallation class"}
def annex_a():
    out = ["## 부속서 A 코드리스트", "", "(본 부속서는 표준 내용의 일부임)", ""]
    for k in "12345678":
        t = f"{ATITLE[k]} 속성의 코드리스트"
        out += [f"### A.{k} {t}", "", f"**<표 A.{k}-1> {t}**", "", "| 순번 | 명칭 | 코드값 |", "|---|---|---|"]
        out += [f"| {int(code)} | {name} | {code} |" for code, name in CODES[k]]
        out += [""]
    return "\n".join(out)

NOTE_APP = "(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)"

# 개정 표시 안내(목차 쪽 아래에 둔다)
NOTES = ("> 이 초안은 원 표준(제1판, 2024.12.06)의 본문을 **절 번호 그대로** 옮기고, 그 위에 AI-Ready 개정 내용을 더한 개정판 초안이다. "
         "원 표준 본문은 글자 그대로 옮겼으며(원문의 표기 포함), AI-Ready 개정으로 새로 넣는 부분에는 **[개정 추가]**, 원 표준의 내용을 바꾸는 부분에는 **[개정 대체]** 표시를 붙였다. "
         "원 표준의 <표 5-4>·<표 5-6>은 같은 번호의 요소 정의표로 대체하고(5.3·5.5), 기하 요소(<표 5-7>, 5.6)와 코드 요소(<표 6-1>, 6.2)의 요소 정의표를 새로 둔다. "
         "원 표준의 부속서 A(코드리스트)는 그대로 두고, 기계가독 산출물은 7절과 부속서 B~D에 둔다. 원 표준의 부록 Ⅳ-1~Ⅳ-6은 부록 Ⅵ-1~Ⅵ-6으로 번호를 바꾼다. "
         "표지와 그다음 쪽(위원회·발행 정보)은 원 표준 제1판의 쪽을 그대로 실었다. 원 표준의 그림은 원 표준 쪽에서 잘라 낸 그림 파일(원표준_쪽그림/)로 실었다. "
         "절 번호와 양식은 「정보통신단체표준 작성지침(TTAR-09.0040)」과 그 AI-Ready 개정안(6.5.3·6.5.7·6.6·6.7)을 따른다."
         "\n\n" + L[5])

def REQ(no, title, kind, name, dep, body):
    return (f"**<표 {no}> {title}**\n\n| {kind} 이름 | {name} |\n|---|---|\n| 의존성 | {dep} |\n| 내용 | {body} |")
DEP = lambda m: f"OGC, City Geography Markup Language Part 1: Conceptual Model Standard/{m} module"

# ══════════════════════════════════════════════════════════════════
doc = []
A = doc.append

A(L[0]); A("")
A("""<!-- hwpx:paper a4 -->
<!-- hwpx:notitle -->
<!-- hwpx:pageimage 원표준_쪽그림/원표준_1쪽.png -->
<!-- hwpx:skip -->
**[원 표준 표지]** 정보통신단체표준(국문표준) · TTAK.KO-10.1510 · 제정일 2024.12.06.

디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델

Common Data Model for Data Linkage in Digital Land Information Platform
<!-- hwpx:/skip -->
""")
A("""<!-- hwpx:pagebreak -->
<!-- hwpx:pageimage 원표준_쪽그림/원표준_2쪽.png -->
<!-- hwpx:skip -->
**표준초안 검토 위원회** 공간정보 프로젝트그룹(PG409)

**표준안 심의 위원회** ICT융합 기술위원회(TC4)

|  | 성명 | 소 속 | 직위 | 위원회 및 직위 |
|---|---|---|---|---|
| 표준(과제) 제안 | 나유경 | 건국대학교 산학협력단 | 선임연구원 | PG409 위원 |
|  | 김지영 | 건국대학교 산학협력단 | 학술연구교수 | PG409 위원 |
| 표준 초안 에디터 | 나유경 | 건국대학교 산학협력단 | 선임연구원 | PG409 위원 |
|  | 김지영 | 건국대학교 산학협력단 | 학술연구교수 | PG409 위원 |
| 사무국 담당 | 이혜진 | TTA | 책임연구원 | - |

""" + P((43, 44), (45, 47), 48) + """

발행인 : 한국정보통신기술협회 회장<br>발행처 : 한국정보통신기술협회<br>13591, 경기도 성남시 분당구 분당로 47<br>Tel : 031-724-0114, Fax : 031-724-0109<br>발행일 : 2024. 12. 06.
<!-- hwpx:/skip -->

<!-- hwpx:pagebreak -->
<!-- hwpx:pagenum roman -->
## 서문

### 1 표준의 목적

""" + J(66, 71) + """

### 2 주요 내용 요약

""" + J(73, 79) + """

### 3 인용 표준과의 비교

""" + J(81) + "\n")
A("**[개정 추가] AI-Ready 개정의 목적**")
A("")
A(sec("## 서문", "## 1. 적용범위"))
A("""
<!-- hwpx:pagebreak -->
## Preface

### 1 Purpose

""" + J(89, 105) + """

### 2 Summary

""" + J(107, 113) + """

### 3 Relationship to Reference Standards

""" + J(115) + """

@@TOC@@

<!-- hwpx:pagebreak -->
<!-- hwpx:pagenum digit -->
<!-- hwpx:center -->
!! 디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델
! (Common Data Model for Data Linkage in Digital Land Information Platform)
<!-- hwpx:/center -->

## 1 적용 범위

""" + P((154, 159), (160, 161), 162, 163, (164, 166)) + "\n")
A("> **[개정 추가]** " + R(sec("## 1. 적용범위", "## 2. 인용 표준")))
A("")
A("## 2 인용 표준")
A("")
A("**[개정 대체]** 원 표준의 \"해당 사항 없음\"을 다음으로 대체한다.")
A("")
_S2 = R(sec("## 2. 인용 표준", "## 3. 용어, 정의 및 약어"))
# 원 표준 1절이 "따라야 한다"고 정한 데이터 모델 표준 2종을 인용 표준에 올린다
_HDR = "| 인용 표준 · 어휘 | 발행 주체 | 이 표준에서의 용도(접두어) | 사용 방식 |\n|---|---|---|---|\n"
assert _S2.count(_HDR) == 1
_S2 = _S2.replace(_HDR, _HDR +
    "| OGC City Geography Markup Language (CityGML) Part 1: Conceptual Model Standard 3.0 (OGC 20-010) | OGC | 데이터 모델의 기반 — Construction·Building·CityFurniture·Dynamizer 모듈의 정의와 개념(1절·5.1.3) | 준수 대상 데이터 모델(프로파일) |\n"
    "| KS X 6808-1:2022 지리정보 - 디지털 트윈국토 건물 - 제1부: 데이터 모델 | 국가기술표준원 | Construction·Building 모듈의 요구사항·권장사항 준용(1절·5.1.3) | 준수 대상 데이터 모델(프로파일) |\n")
_NOTE = "> JSON-LD 1.1과 RDF 1.1 Turtle은"
assert _S2.count(_NOTE) == 1
_S2 = _S2.replace(_NOTE,
    "> OGC CityGML 3.0과 KS X 6808-1은 원 표준 1절이 이 표준을 따르는 데이터가 **따라야 한다**고 정한 데이터 모델 표준이다. 이 표준은 그 일부 모듈을 프로파일하고 속성과 코드리스트를 추가하여 확장하므로 규범적으로 의존한다(작성지침 6.5.3). 두 표준의 본문은 옮겨 적지 아니한다.\n>\n" + _NOTE)
A(_S2)
A("")
A(f"""## 3 용어 정의

**{J(170)}**

{J(171, 172)}

**{J(173)}**

{J(174, 176)}

**{J(182)}**

{J(183)}
""")
A("**[개정 추가]** AI-Ready 개정으로 다음 용어를 추가한다(3.4~3.8).")
A("")
terms = [x for x in sec("## 3. 용어, 정의 및 약어", "## 4. 데이터 요소 정의 (요소 정의표)").split("\n") if x.startswith("| ") and not x.startswith("| 용어")]
for k, row in enumerate(terms, 4):
    term, dfn = [c.strip() for c in row.strip("|").split("|")]
    A(f"**3.{k} {term}**"); A(""); A(R(dfn)); A("")

A("## 4 약어\n")
for i in range(185, 201, 2):
    A(f"{TXT[i].strip()}\u3000{TXT[i + 1].strip()}"); A("")

A("""## 5 디지털 국토정보 플랫폼 공통 데이터 모델

### 5.1 개요

#### 5.1.1 디지털 국토정보의 개념

""" + P((204, 205), 206, 207, 208, 209, (210, 212), (213, 219), 220) + """

#### 5.1.2 표기법

""" + J(227, 229) + "\n\n" + FIG("5-1", 230, 231) + "\n\n" +
  P(232, (233, 235), (236, 237), (238, 248), (249, 250), 251, (252, 253), (254, 255), 256, (257, 259), 260, (266, 268), (269, 270), (271, 272), (273, 274))
  + "\n\n" + FIG("5-2", 275) + "\n\n" + J(276, 277) + "\n\n" + FIG("5-3", 278) + "\n\n" + J(279, 280) + "\n\n" + FIG("5-4", 281) + """

#### 5.1.3 디지털 국토정보와 타 표준간의 관계

""" + J(283, 288) + "\n\n" + FIG("5-5", 294, 296) + "\n\n" + P((297, 306), (307, 308), (309, 310)) + "\n\n" + FIG("5-6", 311)
  + "\n\n" + P((312, 314), 315, 316, (317, 318)) + "\n")

A("#### 5.1.4 요소 정의표 [개정 추가]")
A("")
A("이 항의 요소 정의표가 AI-Ready 개정의 핵심이며, 모든 기계가독 부속서가 파생되는 원천이다. 원 표준은 OGC CityGML 3.0과 KS X 6808-1을 프로파일하고 그 위에 추가한 속성과 코드리스트만 정의한다 — <표 5-4> Building 모듈 추가 속성 13개(CityFurniture에도 같게 적용), <표 5-6> Dynamizer 모듈 추가 속성 8개(그중 cityObjectMemberId는 <표 5-4>와 같은 컬럼), 부속서 A 코드리스트 8종이다. 이 표준은 이를 빠짐없이 옮겨 **객체 8개와 요소 27개**로 규정한다 — 원 표준 속성 20개, 코드리스트를 담는 `class`·`function`·`usage` 3개, AI-Ready 개정으로 신설한 `geometry`·`asWKT`·`observation`·`observedAt` 4개다. 원 표준 근거는 각 표 (가)의 '원 표준 근거'에 적었다. 원 표준의 <표 5-4>·<표 5-6>은 같은 번호의 요소 정의표로 대체하고(5.3·5.5, `observation`·`observedAt`은 <표 5-6>에 둔다), `geometry`·`asWKT`는 <표 5-7>(5.6), `class`·`function`·`usage`는 <표 6-1>(6.2)에 둔다. 두 표에 쓰이는 `cityObjectMemberId`는 원 표준처럼 해당 표마다 같은 행을 적는다.")
A("")
A("컬럼이 14개로 많으므로 작성지침 <표 6-5>의 허용에 따라 각 표를 셋으로 나누었다 — (가)는 요소의 의미(요소 이름·표시명·정의·기본값·예시), (나)는 값의 형식(데이터 유형·값 영역·다중성·필수 여부·단위), (다)는 어휘 바인딩(출처·버전·전역 어휘 식별자·비고)이다. 세 표는 요소 이름으로 이어진다. (다)의 버전 컬럼은 이 개정이 채택될 때 부여되는 판(R1)을 적는다. 이 개정에서 모든 요소에 전역 어휘 식별자·값 형식 컬럼이 새로 붙으므로, 원 표준에 있던 요소도 마지막으로 바뀐 판은 R1이다.")
A("")
A("\n\n".join(R(x) for x in L[L.index("## 4. 데이터 요소 정의 (요소 정의표)"):L.index("### 4.1 객체(클래스)")] if x.startswith(">")))
A("")
A(R("\n".join(P1)))
A("")
A(R("\n".join(P3)))
A("")
A("**[개정 추가] 객체(클래스)**")
A("")
A(R(sec("### 4.1 객체(클래스)", "### 4.2 요소 — 정의 <표 4-1>")))
A("")

A("### 5.2 Construction 모듈\n")
A(J(325)); A(""); A(FIG("5-7", 326)); A(""); A(J(327, 328)); A("")
A(REQ("5-1", "Construction 모듈 – 요구사항", "요구사항", J(332), DEP("Construction"), J(337))); A("")
A(J(338, 341)); A("")
A(REQ("5-2", "Construction 모듈 – 권장사항", "권장사항", J(344), DEP("Construction"), J(349) + "<br>" + J(350))); A("")

A("### 5.3 Building 모듈\n")
A(J(357, 360)); A("")
A(REQ("5-3", "Building 모듈 – 요구사항", "요구사항", J(363), "KS X 6808-1", J(367, 368))); A("")
A(J(369, 373)); A(""); A(FIG("5-8", 374)); A("")
A(J(380, 384)); A("")
A(element_tables("5-4")); A("")

A("### 5.4 CityFurniture 모듈\n")
A(J(501, 503)); A("")
A(REQ("5-5", "CityFurniture 모듈 – 요구사항", "요구사항", J(511), DEP("CityFurniture"), J(516))); A("")
A(J(517, 519)); A(""); A(FIG("5-9", 520)); A("")

A("### 5.5 Dynamizer 모듈\n")
A(J(527, 535)); A(""); A(FIG("5-10", 536)); A("")
A(J(542, 547)); A("")
A(REQ("5-5", "Dynamizer 모듈 – 요구사항", "요구사항", J(550), DEP("CityFurniture"), J(555))); A("")
A(P((556, 558), 559)); A("")
A(element_tables("5-6")); A("")

A("### 5.6 기하 [개정 추가]\n")
A("**[개정 추가]** 원 표준은 OGC CityGML 3.0의 기하를 따른다. 이 개정은 객체의 공간 형상을 기계가 판독하도록 GeoSPARQL로 연결하는 요소를 둔다. `geometry`는 건물·건물 실·건물 설치물·도시 시설물·문·창이 그 공간 형상(`Geometry`, 5.1.4)을 가리키는 요소이고, `asWKT`는 `Geometry`의 값이다.")
A("")
A(element_tables("5-7")); A("")

A("## 6 컬럼 정의와 코드리스트\n")
A("### 6.1 컬럼 정의\n")
A(J(658)); A("")
for h, specs in [(660 - 1, [660]), (661, [(662, 665), 666, (667, 668)]), (669, [(670, 673)])]:
    A(f"#### {re.sub(r'  +', ' ', J(h))}"); A(""); A(P(*specs)); A("")
A(FIG("6-1", 674, 675)); A("")
for h, specs in [(681, [(682, 684), 685, (686, 687)]), (688, [689]), (690, [(691, 694)]), (695, [696, 697]), (698, [699, 700]),
                 (701, [702]), (703, [704]), (710, [711]), (712, [(713, 714)]), (715, [(716, 717)]), (718, [(719, 720)]), (721, [722])]:
    A(f"#### {re.sub(r'  +', ' ', J(h))}"); A(""); A(P(*specs)); A("")

A("### 6.2 코드리스트\n")
A(J(724, 726)); A(""); A(FIG("6-2", 732)); A("")
A(P((733, 734), (735, 737), (738, 739), (740, 747), (748, 750), 751)); A("")
A(element_tables("6-1")); A("")
A("### 6.3 코드·열거값 [개정 추가]")
A("")
A(R(sec("### 4.5 코드·열거값", "### 4.6 형상 전체에 걸리는 값 제약")))
A("")
A("### 6.4 형상 전체에 걸리는 값 제약 [개정 추가]")
A("")
A(R(sec("### 4.6 형상 전체에 걸리는 값 제약", "## 5. 기계가독 산출물 및 부속서")))
A("")

A("## 7 기계가독 산출물 및 부속서 [개정 추가]")
A("")
A(R(sec("## 5. 기계가독 산출물 및 부속서", "### 5.1 산출물의 이용조건")))
A("")
A("### 7.1 산출물의 이용조건"); A("")
A(R(sec("### 5.1 산출물의 이용조건", "### 5.2 부속서 번호"))); A("")
A("### 7.2 부속서 번호"); A("")
A(R(sec("### 5.2 부속서 번호", "## 부속서 A JSON-LD @context"))); A("")

A(annex_a())
A(annex("A", "## 부속서 A JSON-LD @context", "## 부속서 B SHACL 형상(값 제약 검증)")); A("")
A(annex("B", "## 부속서 B SHACL 형상(값 제약 검증)", "## 부속서 C PROV-O 출처 그래프")); A("")
A(annex("C", "## 부속서 C PROV-O 출처 그래프", "## 부록 (자유 작성) 참조구현 안내")); A("")

# ── 원 표준 부록 Ⅰ·Ⅱ·Ⅲ
A(f"## 부록 Ⅰ 3차원 건물 데이터와 지형 교차\n\n{NOTE_APP}\n")
A("### Ⅰ.1 CityGML 3.0의 지형 교차 곡선(Terrain Intersection Curve)\n")
A(P((1338, 1355), (1356, 1362))); A(""); A(FIG("Ⅰ.1-1", 1363, 1364)); A("")
A("### Ⅰ.2 지표면(Ground Surfaces)\n")
A(P((1366, 1367), (1368, 1377))); A(""); A(FIG("Ⅰ.2-1", 1381, 1382)); A("")
A(J(1383)); A(""); A(FIG("Ⅰ.2-2", 1400, 1401)); A("")

A(f"## 부록 Ⅱ CSV 파일 공공데이터 표현을 위한 Dynamazer 예제\n\n{NOTE_APP}\n")
A("### Ⅱ.1 표 형식의 시계열 데이터 예제\n")
A(P((1411, 1415), (1416, 1425), 1426)); A("")
A(f"**{J(1436)}**"); A(""); A(CODE((1427, 1435))); A("")
A(J(1437, 1445)); A("")
A(f"**{J(1474, 1475)}**"); A(""); A(CODE((1446, 1473))); A("")
A(P(1476, (1477, 1478), 1479, (1480, 1481), 1487, 1488, 1489, 1490, 1491, 1492, (1493, 1494), (1495, 1496), 1497, 1498, 1499, 1500, 1501,
    (1502, 1505), (1506, 1508), 1509)); A("")
A("### Ⅱ.2 Dynamizer 인코딩 예제\n")
A(J(1511, 1521)); A("")
A(f"**{J(1527, 1528)}**"); A(""); A(CODE((1529, 1550))); A("")

A(f"## 부록 Ⅲ 주소(Address) 인코딩 예제\n\n{NOTE_APP}\n")
A("### Ⅲ.1 CityGML 3.0의 주소\n")
A(P((1560, 1563), (1564, 1565), (1566, 1567))); A("")
A("### Ⅲ.2 GML 멀티포인트가 있는 주소의 GML 예제\n")
A(J(1569, 1570)); A("")
A(f"**{J(1571)}**"); A(""); A(CODE((1572, 1589), (1597, 1622))); A("")
A(J(1595)); A("")
A(f"**{J(1596)}**"); A(""); A(CODE((1623, 1634), (1645, 1679))); A("")
A("### Ⅲ.3 xAL:Address 유형 주소의 GML 예제\n")
A(P((1641, 1642), 1643, 1644))
A("")
for i in range(1685, 1692):     # 셋째~다섯째 줄 기준(들여 쓴 줄은 전각 공백으로 들여 씀)
    t = TXT[i]
    A(("\u3000\u3000" if t.startswith(" ") else "") + t.strip()); A("")
A(J(1692)); A("")
A(f"**{J(1693)}**"); A(""); A(CODE((1695, 1717))); A("")
A(J(1694)); A("")
A(f"**{J(1723)}**"); A(""); A(CODE((1724, 1759))); A("")

# ── 개정 추가 자유 작성 부록 Ⅳ·Ⅴ
A(f"## 부록 Ⅳ 참조구현 안내 [개정 추가]\n\n{NOTE_APP}\n")
A(R(sec("## 부록 (자유 작성) 참조구현 안내", "## 부록 (자유 작성) 원 표준 대비 교정 사항"))); A("")
A(f"## 부록 Ⅴ 원 표준 대비 교정 사항 [개정 추가]\n\n{NOTE_APP}\n")
A(R(sec("## 부록 (자유 작성) 원 표준 대비 교정 사항"))); A("")

# ── 원 표준 부록 Ⅳ-1~Ⅳ-6 → Ⅵ-1~Ⅵ-6
A(f"""> **[개정 대체]** 원 표준의 부록 Ⅳ-1~Ⅳ-6은 AI-Ready 개정으로 자유 작성 부록 Ⅳ·Ⅴ가 앞에 들어서므로 부록 Ⅵ-1~Ⅵ-6으로 번호를 바꾼다(내용은 원 표준과 같다).

## 부록 Ⅵ-1 지식재산권 확약서 정보

{NOTE_APP}

{J(1768, 1769)}

{J(1770)}

## 부록 Ⅵ-2 시험인증 관련 사항

{NOTE_APP}

#### {re.sub(r'  +', ' ', J(1779))}

{J(1780)}

#### {re.sub(r'  +', ' ', J(1781))}

{J(1782)}

## 부록 Ⅵ-3 본 표준의 연계(family) 표준

{NOTE_APP}

{J(1791)}

## 부록 Ⅵ-4 참고 문헌

{NOTE_APP}

{P((1800, 1801), 1802, (1803, 1804), (1805, 1806), (1807, 1808), (1809, 1810), (1811, 1812), (1813, 1814), 1815, (1816, 1817), (1818, 1819),
   (1820, 1821), 1822, (1823, 1826), (1827, 1828), (1829, 1838), (1839, 1840), (1841, 1842), 1843, 1844)}

## 부록 Ⅵ-5 영문표준 해설서

{NOTE_APP}

{J(1853)}

## 부록 Ⅵ-6 표준의 이력

{NOTE_APP}

| 판수 | 채택일 | 표준번호 | 내용 | 담당 위원회 |
|---|---|---|---|---|
| 제1판 | 2024.12.06 | 제정<br>TTAK.KO-10.1510 | - | 공간정보<br>프로젝트그룹<br>(PG409) |
""")

out = "\n".join(doc)
out = re.sub(r"\n(## (?:부속서 [A-D]|부록) )", r"\n<!-- hwpx:pagebreak -->\n\1", out)
PAGES = pathlib.Path(__file__).with_name("pages_1510.json")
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
for n, (_, h, o) in hashes.items(): print(o, "->", n, oldhash[o][:12], "->", h[:12])

# ── 선언서(1_)·자가점검표(3_) 갱신
def FORMS(s):
    s = SHIFT(s)
    s = re.sub(r"(?<![\w.])([A-C])\.3 수록", lambda m: f"{_nx(m.group(1))}.3 수록", s)
    s = s.replace("아래 번호는 개정부 초안 작성 편의상 A부터 적은 것이다.",
                  "원 표준에 부속서 A(코드리스트)가 있으므로 아래 번호는 B부터 부여한다.")
    s = s.replace("4절 <표 4-1> 정의 · <표 4-3> 전역 어휘 식별자 컬럼",
                  "5·6절 요소 정의표(<표 5-4>·<표 5-6>·<표 5-7>·<표 6-1>) (가) 정의 · (다) 전역 어휘 식별자 컬럼")
    s = s.replace("8종 전부를 4.5에 수록", "8종 전부를 6.3에 수록")
    s = s.replace("본문 4절", "본문 5·6절")
    for new, (_, h, o) in hashes.items():
        s = s.replace(oldhash[o][:12], h[:12]).replace(oldhash[o], h)
    return s
for f in ["1_별지제11-1호서식_기계가독산출물_선언서.md", "3_별지제21-1호서식_AI-Ready_자가점검표.md"]:
    (PKG / f).write_text(FORMS(head(f)), encoding="utf-8")

# 남은 옛 참조
for f in ["2_표준초안_AI-Ready개정부.md", "1_별지제11-1호서식_기계가독산출물_선언서.md", "3_별지제21-1호서식_AI-Ready_자가점검표.md"]:
    for i, ln in enumerate((PKG / f).read_text(encoding="utf-8").split("\n"), 1):
        if re.search(r"(?<![\d.])4\.[1-6](?!\d)|4절|표 4-|\(5\.[12]\)|A부터", ln):
            print("LEFT", f[:2], i, ln[:160])
