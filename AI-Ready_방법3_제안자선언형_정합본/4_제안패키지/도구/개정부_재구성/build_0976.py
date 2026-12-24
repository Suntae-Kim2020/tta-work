# -*- coding: utf-8 -*-
"""0976 개정부 재구성: 원 표준(제1판, 2017.03.30) 본문을 절 번호 그대로 옮기고 AI-Ready 개정 내용을 끼워 넣는다.
개정부 원천은 BASE 커밋의 md (재실행해도 같은 결과). build_1530.py와 같은 방식.

원 표준 목차에는 '부속서 A ··· 34'가 있으나 본문에는 부속서 쪽이 없다(본문 34쪽이 부록 Ⅰ-1, 이후 부록 쪽은
목차보다 한 쪽씩 앞선다). 따라서 원 표준에는 부속서가 없는 것으로 보고, 개정부 부속서 A~D의 번호를 그대로 둔다."""
import re, subprocess, hashlib, pathlib, sys, json
import fitz
sys.stdout.reconfigure(encoding="utf-8")

PKG = pathlib.Path(r"C:/R-TTA/AI-Ready_방법3_제안자선언형_정합본/4_제안패키지/0976_연구데이터메타")
ORIG = r"C:/R-TTA/RG/TTAK.KO-10.0976.pdf"
BASE = "62437eb"   # 개정부 원천을 이 커밋으로 고정(재구성 전 판)
REL = "AI-Ready_방법3_제안자선언형_정합본/4_제안패키지/0976_연구데이터메타/"
def head(path):
    return subprocess.run(["git", "-C", "C:/R-TTA", "show", f"{BASE}:{REL}{path}"], capture_output=True).stdout.decode("utf-8")

OLD = head("2_표준초안_AI-Ready개정부.md")
L = OLD.split("\n")

def sec(start, end=None):
    """start 제목 줄(정확히 일치) 다음부터 end 제목 줄 전까지."""
    i = L.index(start) + 1
    j = L.index(end) if end else len(L)
    return "\n".join(L[i:j]).strip("\n")

TBL = "6.2~6.4·7절"   # 요소 정의표가 놓이는 절
# ── 절 번호 참조 바꾸기 (개정부 산문·표에만 적용)
def R(s):
    s = s.replace("(원 표준 1절 참조)", "(이 절 앞의 원 표준 본문)")
    s = s.replace("<표 4-1>의 '원 표준 요소 ID'", "각 표 (가)의 '원 표준 요소 ID'")
    s = s.replace("<표 4-3>과 1:1로 대응", f"{TBL} 각 표의 (다)와 1:1로 대응")
    s = s.replace("<표 4-3>의 IRI", f"{TBL} 각 표 (다)의 IRI")
    s = s.replace('4.2에 "부속서 B sh:in"', '요소 정의표에 "부속서 B sh:in"')
    s = s.replace("요소 정의표는 4절 본문이며", f"요소 정의표는 {TBL} 본문이며")
    s = s.replace("각 요소의 정의는 4절에서", f"각 요소의 정의는 {TBL}에서")
    s = s.replace("4절 요소 정의표", f"{TBL} 요소 정의표")
    s = re.sub(r"(?<![\d.])4\.6(?!\d)", "8.2", s)
    s = re.sub(r"(?<![\d.])4\.5(?!\d)", "8.1", s)
    s = re.sub(r"(?<![\d.])4\.1(?!\d)", "6.1", s)
    s = s.replace("(5.1)", "(9.1)")
    return s

def RCODE(s):   # 부속서 실물 안의 참조
    s = s.replace("# 4절 요소 정의표(원천)", f"# {TBL} 요소 정의표(원천)")
    s = s.replace("통제어(4.5)", "통제어(8.1)")
    s = s.replace("조건부 필수(4.6)", "조건부 필수(8.2)")
    s = s.replace("4.5 허용값 중 하나", "8.1 허용값 중 하나")
    return s

# ── 부속서 실물 갱신 + 해시 (번호 A~D 유지)
hashes = {}; old_hashes = {}
for name in ["부속서A_TTAK.KO-10.0976_context.jsonld", "부속서B_TTAK.KO-10.0976_shapes.ttl",
             "부속서C_TTAK.KO-10.0976_prov.ttl", "부속서D_TTAK.KO-10.0976_policy.jsonld"]:
    o = head("부속서/" + name)
    t = RCODE(o)
    left = [x for x in t.split("\n") if re.search(r"(?<![\d.])4\.[1-7](?!\d)|4절|표 4-", x)]
    assert not left, (name, left)
    (PKG / "부속서" / name).write_bytes(t.encode("utf-8"))
    old_hashes[name] = hashlib.sha256(o.encode("utf-8")).hexdigest()
    hashes[name] = (t, hashlib.sha256(t.encode("utf-8")).hexdigest())

def annex(letter, start, end):
    """부속서 절: 산문은 R(), 코드블록은 갱신된 실물로, 해시 칸은 새 값으로."""
    body = sec(start, end)
    name = [n for n in hashes if n.startswith(f"부속서{letter}_")][0]
    text, h = hashes[name]
    parts = re.split(r"(```\n.*?```)", body, flags=re.S)
    assert sum(p.startswith("```") for p in parts) == 1
    out = []
    for p in parts:
        if p.startswith("```"): out.append("```\n" + text + "```")
        else: out.append(R(p))
    body = "".join(out)
    body = re.sub(r"`sha256:[0-9a-f]{64}`", f"`sha256:{h}`", body)
    return f"{start}\n\n{body}"

# ── 요소 정의표를 객체별로 나누기
def rows(start, end):
    t = sec(start, end).split("\n")
    tbl = [x for x in t if x.startswith("|")]
    pre = [x for x in t if not x.startswith("|") and x.strip()]
    return pre, tbl[0], tbl[1], {re.match(r"\| `(\w+)`", x).group(1): x for x in tbl[2:]}

P1, H1, S1, T1 = rows("### 4.2 요소 — 정의 <표 4-1>", "### 4.3 요소 — 값의 형식 <표 4-2>")
_, H2, S2, T2 = rows("### 4.3 요소 — 값의 형식 <표 4-2>", "### 4.4 요소 — 어휘 바인딩 <표 4-3>")
P3, H3, S3, T3 = rows("### 4.4 요소 — 어휘 바인딩 <표 4-3>", "### 4.5 코드·열거값")

SUBJ = ["Subject", "SubjectScheme", "SubjectID", "SubjectName"]
# 원 표준 부록 Ⅱ-2의 요소 순서를 따르고, AI-Ready 개정으로 붙는 요소는 표 끝에 둔다.
OBJ = {
    "6-1": ("컬렉션 메타데이터 요소", "C1~C12", "C1 `Collection`은",
            ["Identifier", "IdentifierType", "Title", "TitleType", "Date", "DateType", "Description", *SUBJ,
             "Creator", "Contact", "Rights", "Keyword", "AccessType", "AccessRestriction", "hasPart"]),
    "6-2": ("데이터셋 메타데이터 요소", "D1~D15", "D1 `Dataset`은",
            ["Identifier", "IdentifierType", "Title", "TitleType", "Creator", "Publisher", "PublicationYear",
             "Date", "DateType", "Description", *SUBJ, "Contributor", "ContributorType", "Contact", "Rights",
             "Keyword", "AccessType", "AccessRestriction", "License", "hasPart", "isPartOf", "wasGeneratedBy"]),
    "6-3": ("파일 메타데이터 요소", "F1~F19", "F1 `File`은",
            ["Identifier", "IdentifierType", "Title", "TitleType", "Creator", "Publisher", "PublicationYear",
             "Contributor", "ContributorType", "Date", "DateType", "Description", *SUBJ, "Contact", "Rights",
             "Keyword", "AccessType", "AccessRestriction", "Coverage", "Type", "Format", "Size", "Unit",
             "License", "isPartOf", "wasGeneratedBy"]),
    "7-1": ("리포지터리 메타데이터 요소", "R1~R21", "R1 `Repository`는",
            ["RepositoryUrl", "Identifier", "IdentifierType", "Title", "TitleType", "Type", "RepositoryLanguage",
             *SUBJ, "InstitutionName", "InstitutionCountry", "DatabaseAccessType", "AccessType", "LicenseName",
             "License", "DataUpload", "Versioning", "EnhancedPublication", "QualityManagement", "Description",
             "ResponsibilityType", "InstitutionContact", "Contact"]),
}
used = set()
def element_tables(no):
    title, ids, cls, names = OBJ[no]
    assert len(names) == len(set(names))
    used.update(names)
    out = [f"**[개정 대체]** 원 표준의 요소별 기술({ids})을 다음 요소 정의표 <표 {no}>로 대체한다. "
           f"{cls} 객체로 6.1에 적었다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.1)."]
    for tag, (hd, sp, T) in zip(["(가) 정의", "(나) 값의 형식", "(다) 어휘 바인딩"],
                                [(H1, S1, T1), (H2, S2, T2), (H3, S3, T3)]):
        out += ["", f"**<표 {no}> {title} — {tag}**", "", hd, sp] + [R(T[n]) for n in names]
    return "\n".join(out)

ALL = set(T1)
assert ALL == set(T2) == set(T3) and len(ALL) == 42, len(ALL)

# ── 원 표준 부록 Ⅱ-2·Ⅱ-3 (표) — 원 PDF에서 읽는다
D = fitz.open(ORIG)
def tokens(pages):
    t = []
    for i in pages:
        ls = [x.strip() for x in D[i].get_text().split("\n") if x.strip()]
        ls = ls[1:] if ls[0].isdigit() else ls[3:]   # 머리글(정보통신단체표준·표준번호·쪽 번호) 제거
        t += ls
    return t
def ann2_tables(tok, header):
    tabs = []; i = tok.index("ID") if header == "list" else tok.index("ID") - 1
    while i < len(tok):
        if header == "list" and tok[i] == "ID":
            tabs.append((tok[i + 1], [])); i += 5
        elif header == "index" and i + 1 < len(tok) and tok[i + 1] == "ID":
            tabs.append((tok[i], [])); i += 5
        else:
            tabs[-1][1].append(tok[i:i + 4]); i += 4
    out = []
    for cat, rs in tabs:
        assert all(len(r) == 4 for r in rs)
        if header == "list":
            out += [f"| ID | {cat}<br>요소이름 | M/R/O | page |", "|---|---|---|---|"]
        else:
            out += [f"| {cat}<br>요소이름 | ID | M/R/O | page |", "|---|---|---|---|"]
        out += ["| " + " | ".join(r) + " |" for r in rs] + [""]
    return "\n".join(out).strip(), [len(rs) for _, rs in tabs]
ANN22, n22 = ann2_tables(tokens([47, 48]), "list")
ANN23, n23 = ann2_tables(tokens([49, 50]), "index")
assert n22 == [18, 22, 27, 26] and n23 == [18, 22, 27, 26], (n22, n23)

# 그림 1-1 (원 표준 1쪽의 그림) — 나중에 그림 지시어가 생기면 쓸 수 있게 뽑아 둔다
_bb = fitz.Rect(D[5].get_image_info()[0]["bbox"])  # get_image_bbox는 이 PDF에서 좌표가 어긋남
D[5].get_pixmap(dpi=200, clip=_bb).save(str(PKG / "원표준_쪽그림" / "원표준_그림1-1.png"))

# ── 원 표준 부록 Ⅱ-1 통제어 (원 표준 40~42쪽, 왼쪽 단 → 오른쪽 단 순)
CV = [
    ("CollectionAccessRestrictionType", "참조: re3data.org의 dataAccessRestriction", ["feeRequired", "registration", "institutional membership", "non-registration", "free", "other"]),
    ("CollectionAccessType", "참조: re3data.org의 dataAccessType", ["open", "embargoed", "restricted", "closed"]),
    ("CollectionDateType", None, ["Created", "Updated", "Deleted"]),
    ("SubjectScheme", "참조: re3data.org의 subjectScheme", ["DFG"]),
    ("ContributorType", "참조: DataCite의 contributorType", ["ContactPerson", "DataCollector", "DataCurator", "DataManager", "Distributor", "Editor", "Funder", "HostingInstitution", "Producer", "ProjectLeader", "ProjectManager", "ProjectMember", "RegistrationAgency", "RegistrationAuthority", "RelatedPerson", "Researcher", "ResearchGroup", "RightsHolder", "Sponsor", "Supervisor", "WorkPackageLeader", "Other"]),
    ("DatabaseAccessType", "참조: re3data.org의 databaseAccessType", ["open", "restricted", "closed"]),
    ("DatasetAccessType", None, ["CollectionAccessType 참조"]),
    ("DatasetAccessRestrictionType", None, ["CollectionAccessRestrictionType 참조"]),
    ("DatasetDateType", "참조: DataCite의 dateType 참조", ["Accepted", "Available", "Copyrighted", "Collected", "Created", "Issued", "Submitted", "Updated", "Valid"]),
    ("DataUploadType", "참조: re3data.org의 dataUploadType", ["open", "restricted", "closed"]),
    ("EnhancedPublication", "참조: re3data.org의 enhancedPublication", ["yes", "no", "unknown"]),
    ("FileAccessRestrictionType", None, ["CollectionAccessRestrictionType 참조"]),
    ("FileAccessType", None, ["CollectionAccessType 참조"]),
    ("FileDateType", None, ["DatasetDateType 참조"]),
    ("FileSizeUnitType", None, ["Byte", "Mega Byte", "Giga Byte", "Tera Byte"]),
    ("FileType", "참조: DCMI", ["Event", "Image", "InteractiveResource", "MovingImage", "PhysicalObject", "Service", "Software", "Sound", "StillImage", "Text", "other"]),
    ("IdentifierType", "참조: DataCite의 relatedIdentifierType", ["ARK", "arXiv", "bibcode", "DOI", "EAN13", "EISSN", "Handle", "ISBN", "ISSN", "ISTC", "LISSN", "LSID", "PMID", "PURL", "UPC", "URL", "URN", "URI", "UCI"]),
    ("InstitutionCountry", None, ["ISO 3166 Alpha-2 code 참조"]),
    ("Language", "참조: re3data.org language", ["ISO-639-3 참조"]),
    ("QualityManagement", "참조: re3data.org의 qualityManagement", ["yes", "no", "unknown"]),
    ("RepositoryType", "참조: re3data.org의 type", ["disciplinary", "governmental", "institutional", "multidisciplinary", "project-related", "other"]),
    ("ResponsibilityType", "참조: re3data.org의 responsibilityType", ["funding", "general", "main", "sponsoring", "technical", "other"]),
    ("TitleType", "참조: DataCite", ["AlternativeTitle", "Subtitle", "TranslatedTitle", "other"]),
    ("Versioning", "참조: re3data.org versioning", ["yes", "no", "unknown"]),
]
ANN21 = "\n\n".join(f"| {n}{'<br>' + r if r else ''} |\n|---|\n" + "\n".join(f"| {v} |" for v in vs) for n, r, vs in CV)

NOTE = "(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)"
# 개정 표시 안내(목차 쪽 아래에 둔다)
NOTES = ("> 이 초안은 원 표준(제1판, 2017.03.30)의 본문을 **절 번호 그대로** 옮기고, 그 위에 AI-Ready 개정 내용을 더한 개정판 초안이다. "
         "원 표준 본문은 글자 그대로 옮겼으며(원문의 표기 포함), AI-Ready 개정으로 새로 넣는 부분에는 **[개정 추가]**, 원 표준의 내용을 바꾸는 부분에는 **[개정 대체]** 표시를 붙였다. "
         "원 표준 6.2~6.4와 7절의 요소별 기술은 같은 절의 요소 정의표(<표 6-1>~<표 6-3>, <표 7-1>)로 대체하고, 코드·열거값과 값 제약은 8절에, 기계가독 산출물은 9절과 부속서 A~D에 둔다. "
         "원 표준은 목차에 부속서 A를 두었으나 본문에 부속서가 없으므로 개정 부속서는 A부터 부여한다(9.2). "
         "표지와 그다음 쪽(위원회·발행 정보)은 원 표준 제1판의 쪽을 그대로 실었다. 절 번호와 양식은 「정보통신단체표준 작성지침(TTAR-09.0040)」과 그 AI-Ready 개정안(6.5.3·6.5.7·6.6·6.7)을 따른다."
         "\n\n" + L[5])
assert L[5].startswith("> **작성 주체.**")
# ══════════════════════════════════════════════════════════════════
doc = []
A = doc.append

A(L[0]); A("")
A("""<!-- hwpx:paper a4 -->
<!-- hwpx:notitle -->
<!-- hwpx:pageimage 원표준_쪽그림/원표준_1쪽.png -->
<!-- hwpx:skip -->
**[원 표준 표지]** TTA Standard · 정보통신단체표준(국문표준) · TTAK.KO-10.0976 · 제정일: 2017년 3월 30일

연구데이터 관리 및 공유를 위한 메타데이터

The metadata for the managing and sharing research data
<!-- hwpx:/skip -->
""")
A("""<!-- hwpx:pagebreak -->
<!-- hwpx:pageimage 원표준_쪽그림/원표준_2쪽.png -->
<!-- hwpx:skip -->
**표준초안 검토 위원회** 메타데이터 프로젝트그룹(PG606)

**표준안 심의 위원회** 소프트웨어/콘텐츠 기술위원회(TC6)

|  | 성명 | 소 속 | 직위 | 위원회 및 직위 | 표준번호 |
|---|---|---|---|---|---|
| 표준(과제) 제안 | 김선태 | 한국과학기술정보연구원 | 책임연구원 | PG606 위원 | TTAK.KO-10.0976 |
|  | 김기동 | 국립생태원 |  | - |  |
|  | 김나원 | 연세대학교 |  | - |  |
|  | 김혜민 | 기초과학연구원 |  | - |  |
|  | 나혜란 | 서울대학교 |  | - |  |
|  | 남은경 | 한국철도기술연구원 |  | - |  |
|  | 박준형 | 국가핵융합연구소 |  | - |  |
|  | 박희숙 | 한국과학기술원 |  | - |  |
|  | 안태경 | 대외경제정책연구원 |  | - |  |
|  | 이진솔 | 포항공과대학교 |  | - |  |
|  | 이희원 | 한국원자력연구원 |  | - |  |
|  | 채균식 | 한국표준과학연구원 |  | - |  |
|  | 최명석 | 한국과학기술정보연구원 |  | - |  |
|  | 최윤경 | 국립중앙도서관 |  | - |  |
|  | 최선희 | 한국과학기술정보연구원 |  | - |  |
|  | 한종규 | 한국지질자원연구원 |  | - |  |
| 표준 초안 작성자 | 김선태 | 한국과학기술정보연구원 | 책임연구원 | - |  |
| 사무국 담당 | 김재웅 | 한국정보통신기술협회 | 부장 | - |  |
|  | 이혜진 | 한국정보통신기술협회 | 책임연구원 |  |  |

본 문서에 대한 저작권은 TTA에 있으며, TTA와 사전 협의 없이 이 문서의 전체 또는 일부를 상업적 목적으로 복제 또는 배포해서는 안 됩니다.

본 표준 발간 이전에 접수된 지식재산권 확약서 정보는 본 표준의 ‘부록(지식재산권 확약서 정보)’에 명시하고 있으며, 이후 접수된 지식재산권 확약서는 TTA 웹사이트에서 확인할 수 있습니다.

본 표준과 관련하여 접수된 확약서 외의 지식재산권이 존재할 수 있습니다.

발행인 : 한국정보통신기술협회 회장<br>발행처 : 한국정보통신기술협회<br>13591, 경기도 성남시 분당구 분당로 47<br>Tel : 031-724-0114, Fax : 031-724-0109<br>발행일 : 2017.03
<!-- hwpx:/skip -->

<!-- hwpx:pagebreak -->
<!-- hwpx:pagenum roman -->
## 서   문

### 1 표준의 목적

본 표준은 연구 과제를 수행하며 생산되는 연구데이터들을 메타데이터 기반으로 효율적으로 관리, 공유 및 활용 할 수 있도록 메타데이터 관리체계, 요소 및 세부 사항을 표준(안)으로 명시하고자 한다. 연구데이터의 메타데이터 표준은 연구과제에서 발생하는 연구데이터를 효과적으로 관리, 공유하고 재활용함으로써 연구자 및 기관의 자산인 데이터를 보존하고 데이터의 재활용을 통해 연구의 효율성을 제고하는 도구로 활용될 것이다.

### 2 주요 내용 요약

본 표준은 연구데이터를 효율적으로 관리, 공유하기 위해 메타데이터의 관리체계를 정의하고 표준 요소, 요소별 기술 원칙 등을 제시한다.

### 3 인용 표준과의 비교

**3.1 인용 표준과의 관련성**

해당사항 없음

**3.2 인용 표준과 본 표준의 비교표**

해당사항 없음
""")
A("**[개정 추가] AI-Ready 개정의 목적**")
A("")
A(sec("## 서문", "## 1. 적용범위"))
A("""
<!-- hwpx:pagebreak -->
## Preface

### 1 Purpose

This standard is to offer a metadata management scheme, elements, and details for managing, sharing and reusing research data generated by research activities. The management by a metadata standard can increase efficiency in sharing and reusing data.

### 2 Summary

This standard defines a metadata management scheme for managing and sharing research data and includes a standard elements, description principles of elements.

### 3 Relationship to Reference Standards

None

@@TOC@@

<!-- hwpx:pagebreak -->
<!-- hwpx:pagenum digit -->
<!-- hwpx:center -->
!! 연구데이터 관리 및 공유를 위한 메타데이터
! (The metadata for the managing and sharing research data)
<!-- hwpx:/center -->

## 1 적용 범위

본 표준은 연구 과제를 수행하며 생산되는 연구데이터들을 효율적으로 관리, 공유 및 활용 할 수 있도록 메타데이터 관리체계, 요소 및 세부 사항을 표준(안)으로 명시한다. 연구자 및 기관의 자산인 데이터를 체계적으로 보존하고 데이터의 재활용을 보장하기 위해서 메타데이터 스키마를 설계할 때 본 표준이 활용될 수 있다. 본 표준은 연구데이터를 통합적으로 관리 및 공유할 수 있는 수단으로 활용되며, 향후 다양한 연구 분야들 간의 협업 환경을 조성하기 위해 필히 준수되어야 할 사항이다. 즉, 본 표준을 근간으로 연구데이터들의 일원화된 연계 관리 체계를 구축하여 연구데이터의 공유 및 협업 연구 환경의 조성을 촉진하고자 한다.

본 표준은 연구데이터 관리와 리포지터리 관리를 위해 필수적으로 기술되어야 할 메타데이터 요소를 다음의 4개 부문으로 나누어 언급하고자 한다.

- 컬렉션 메타데이터
- 데이터셋 메타데이터
- 파일 메타데이터
- 리포지터리 메타데이터

<!-- hwpx:skip -->
![(그림 1-1) 메타데이터 대상 자원](원표준_쪽그림/원표준_그림1-1.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/원표준_그림1-1.png -->

**(그림 1-1) 메타데이터 대상 자원**
""")
A("> **[개정 추가]** " + R(sec("## 1. 적용범위", "## 2. 인용 표준")))
A("")
A("## 2 인용 표준")
A("")
A("**[개정 대체]** 원 표준의 \"해당사항 없음\"을 다음으로 대체한다.")
A("")
A(R(sec("## 2. 인용 표준", "## 3. 용어, 정의 및 약어")))
A("")
A("""## 3 용어 정의

**3.1 연구데이터**

관찰, 관측, 실험, 조사, 측량, 분석 등의 연구 활동과정에서 생성되는 데이터를 의미 하며, 과학데이터로 혼용되어 사용된다.

**3.2 메타데이터**

메타데이터란 정보자원이나 정보자원의 묶음(collection, object)을 설명(기술, describe)한 데이터를 말한다. ‘데이터에 대한 데이터’가 메타데이터의 보편적 정의로 사용된다.

**3.3 요소**

메타데이터 구조를 집합적으로 형성하는 항목 중 하나로서 기술대상 자원에 대한 정보를 설명하기 위한 세세한 항목을 말한다. 일반적 요소로는 '제목(title)', '생산자(creator)', '날짜(date)', '주제(subject)' 등이 있다.

**3.4 요소 속성**

요소 값의 의미를 보다 구체적으로 만들기 위한 요소의 속성으로 사용된다. 하위요소와 달리 해당 요소의 속성(attribute)으로 사용된다.

**3.5 리포지터리**

연구데이터들을 보관, 저장, 서비스하는 저장소(시스템)을 의미한다.

**3.6 컬렉션**

본 표준에서 컬렉션은 데이터셋을 그룹화하기 위한 논리적 그룹으로 정의한다. 프로젝트, 부서, 연구과제 등으로 컬렉션을 자유롭게 구성할 수 있다.

**3.7 데이터셋**

본 표준에서 데이터셋은 연구데이터의 관리 및 공유, 재사용성을 높이기 위해 파일을 그룹화한 집합으로 정의한다. 하나의 데이터셋은 개별적인 파일들과 메타데이터의 그룹으로 구성되며, 메타데이터 단독으로도 구성이 가능하다.

**3.8 파일**

본 표준에서 파일은 관리 및 공유, 재사용의 가치가 있는 개별 단위의 연구데이터로 정의한다.
""")
terms = [x for x in sec("## 3. 용어, 정의 및 약어", "## 4. 데이터 요소 정의 (요소 정의표)").split("\n") if x.startswith("| ") and not x.startswith("| 용어")]
A(f"**[개정 추가]** AI-Ready 개정으로 다음 용어를 추가한다(3.9~3.{8 + len(terms)}).")
A("")
for k, row in enumerate(terms, 9):
    term, dfn = [c.strip() for c in row.strip("|").split("|")]
    A(f"**3.{k} {term}**"); A(""); A(R(dfn)); A("")

A("""## 4 약어

SEP Syntax Encoding Property

CVP Controlled Vocabulary Property

## 5 메타데이터 기술원칙

### 5.1 개요

본 표준에서는 컬렉션 메타데이터, 데이터셋 메타데이터, 파일 메타데이터, 리포지터리 메타데이터로 나누어 메타데이터 요소를 기술한다. 특별한 사유가 없는 이상 참조 표준에 정의된 요소명과 요소의 값으로 권고되는 사항을 준용하는 것을 원칙으로 하였다.

### 5.2 작성원칙

○ 참조 표준 요소를 참고하여 메타데이터 요소를 도출한다.

○ 컬렉션과 데이터셋, 파일, 리포지터리를 기술하기 위한 메타데이터 요소를 반복적으로 도출한다. 예를 들어, 자원의 명칭을 기술하기 위한 <title> 요소를 메타데이터 도출 대상별로 각각 정의한다.

○ 참조 표준 요소에서 제시하는 통제어 및 제한 조건을 그대로 재사용 한다.

○ 필수요소, 권고요소, 선택요소로 나누어 도출한다.

### 5.3 표기원칙

○ 본 표준에서 사용되는 ‘요소’는 메타데이터 용어(term)를 의미하며, 요소를 설명하기 위해 사용하는 항목에 대한 설명과 약어의 의미는 다음과 같다.

- ID       : 본 표준에서 정의되는 요소의 식별자
- 요소 이름 : 정의되는 요소의 이름
- 표시 상수 : 정의되는 요소의 표시상수
- 요소 유형 : 정의되는 요소의 유형을 의미함 (예: Property, SES, Class, CV)

| 요소 유형 | 의미 |
|---|---|
| Property | 일반적인 값을 갖는 요소 |
| SEP (Syntax Encoding Property) | 일정한 형식의 값을 갖는 요소 |
| Class | 기술 대상 자원을 의미하는 요소 |
| CVP (Controlled Vocabulary Property) | 주어진 값 중에 요소 값을 갖는 요소 |

- 요소 설명 : 요소의 의미와 요소 작성 방법
- 활용 예시 : 정의되는 요소의 값과 제한조건 등을 의미함
- 관련 출처 : 요소 및 요소설명의 인용 출처

○ 기술되는 요소의 순서는 기술대상에 필요한 필수요소, 권고요소, 선택요소 순으로 정한다. 부록 Ⅱ-3에서는 해당 요소의 필수, 권고, 선택 구분을 표현한다.

○ 요소명은 대문자로 시작하며 복합어로 구성되는 경우는 띄어쓰기 없이 복합어 시작 문자를 대문자로 표기하며, 약어의 경우, 반드시 대문자로 표기한다.

> **[개정 추가]** 6.2~6.4와 7절의 요소 정의표는 위의 항목을 작성지침 <표 6-5>의 컬럼으로 옮겨 적는다 — ID는 (가)의 '원 표준 요소 ID', 요소 이름은 '요소 이름', 요소 설명은 '정의', 활용 예시는 '예시'로, 관련 출처는 (다)의 '출처'와 '전역 어휘 식별자(IRI)'로 옮기며, 표시 상수 대신 한국어 '표시명'을 둔다. 요소 유형은 Class를 객체(6.1)로, CVP를 데이터 유형 '코드'(허용값은 8.1)로, SEP를 형식이 정해진 데이터 유형(날짜·연도 등)으로, Property를 문자열 또는 식별자(IRI)로 옮긴다. 필수요소·권고요소·선택요소의 구분은 (나)의 '필수 여부'에 적는다(원 표준 부록 Ⅱ-2의 M/R/O를 객체별로 옮김).

## 6 연구데이터 관리를 위한 메타데이터

### 6.1 연구데이터 관리 단위

여러 종류의 연구데이터를 효과적으로 수집, 저장, 관리, 재활용하기 위해서 본 표준에서는 컬렉션-데이터셋-파일 구조로 리포지터리 저장소 아키텍처의 구성을 제안한다. 연구데이터는 부서, 연구사업, 주제와 같은 컬렉션으로 구성되어 관리될 수 있다. 컬렉션 하위객체로서 생성되는 데이터셋은 공유와 활용을 위한 연구데이터 파일의 묶음이라고 할 수 있다. 파일은 공유 활용의 가치가 있는 개별 단위의 연구데이터로서 최종적으로 연구자들이 활용하는 대상이 된다. 파일 그 자체로도 공유 활용이 가능하며, 데이터셋과 같이 데이터 식별자 부여가 가능하다. 컬렉션, 데이터셋, 파일 메타데이터 활용예시는 에든버러 대학교 리포지터리에서 제공되는 ‘Centre for Clinical Brain Sciences collection’, ‘Biophysics’ 컬렉션 정보를 중심으로 기술되었으며, 리포지터리 메타데이터 활용예시는 re3data.org에서 제공되는 ‘Environmental data explorer’ 리포지터리 정보를 중심으로 기술되었다.

**[개정 추가] 요소 정의표**

6.2~6.4와 7절의 요소 정의표(<표 6-1>~<표 6-3>, <표 7-1>)가 AI-Ready 개정의 핵심이며, 모든 기계가독 부속서가 파생되는 원천이다. 원 표준 6·7절은 컬렉션(C)·데이터셋(D)·파일(F)·리포지터리(R)마다 요소를 따로 정의하여 요소 항목이 93개(C 18 · D 22 · F 27 · R 26)다. 이 표준은 같은 이름의 항목을 하나로 묶어 **객체 5개와 요소 42개**로 규정하고, 원 표준의 항목을 빠짐없이 대응시켰다(각 표 (가)의 '원 표준 요소 ID'). 원 표준에 없던 요소는 `hasPart`·`isPartOf`·`wasGeneratedBy` 셋이며 AI-Ready 개정으로 신설했다. 원 표준의 요소별 기술은 같은 절의 요소 정의표로 대체하며, 여러 객체에 쓰이는 같은 이름의 요소는 원 표준처럼 해당 표마다 같은 행을 적는다. 주제 개념(S)의 요소 `SubjectScheme`·`SubjectID`·`SubjectName`도 원 표준처럼 `Subject`가 있는 표마다 적는다.

컬럼이 14개로 많으므로 작성지침 <표 6-5>의 허용에 따라 각 표를 셋으로 나누었다 — (가)는 요소의 의미(요소 이름·표시명·정의·기본값·예시), (나)는 값의 형식(데이터 유형·값 영역·다중성·필수 여부·단위), (다)는 어휘 바인딩(출처·버전·전역 어휘 식별자·비고)이다. 세 표는 요소 이름으로 이어진다. (다)의 버전 컬럼은 이 개정이 채택될 때 부여되는 판(R1)을 적는다. 이 개정에서 모든 요소에 전역 어휘 식별자·값 형식 컬럼이 새로 붙으므로, 원 표준에 있던 요소도 마지막으로 바뀐 판은 R1이다.
""")
A("\n".join(x for x in L[L.index("## 4. 데이터 요소 정의 (요소 정의표)"):L.index("### 4.1 객체(클래스)")] if x.startswith(">")).replace("\n> **개정부", "\n\n> **개정부"))
A("")
A(R("\n".join(P1)))
A("")
A(R("\n".join(P3)))
A("")
A("**[개정 추가] 객체(클래스)**")
A("")
A(R(sec("### 4.1 객체(클래스)", "### 4.2 요소 — 정의 <표 4-1>")))
A("""
### 6.2 컬렉션 메타데이터 요소

컬렉션은 데이터셋의 논리적 그룹으로, 그룹 단위는 프로젝트, 부서, 연구과제 등 자유롭게 설정할 수 있다. 컬렉션을 설명하기 위한 메타데이터의 요소는 다음과 같다.
""")
A(element_tables("6-1"))
A("""
### 6.3 데이터셋 메타데이터 요소

데이터셋은 연구데이터의 관리 및 공유, 재사용성을 높이기 위해 특정한 속성에 따라 묶은 파일 그룹이다. 예를 들어, 관측과 면담 과정에서 생성된 파일은 연구 방법에 따라 관측 데이터셋, 면담 데이터셋 등으로 그룹핑할 수 있다. 이 때 각 그룹은 데이터셋 수준에서 기술하고, 개별 파일은 파일 메타데이터에서 기술한다.

하나의 데이터셋은 개별 파일들과 각 파일에 대한 메타데이터의 그룹으로 구성되며, 파일 없이 메타데이터 단독으로 구성이 가능하다.

데이터셋을 설명하기 위한 메타데이터의 요소는 다음과 같다.
""")
A(element_tables("6-2"))
A("""
### 6.4 파일 메타데이터 요소

파일은 관리 및 공유, 재사용의 가치가 있는 개별 단위의 연구데이터를 의미한다. 파일을 설명하기 위한 메타데이터의 요소는 다음과 같다.
""")
A(element_tables("6-3"))
A("""
## 7 리포지터리 관리를 위한 메타데이터

리포지터리는 기관에서 연구데이터를 수집, 저장, 관리, 출판하기 위한 시스템을 의미한다. 리포지터리를 설명하기 위한 메타데이터의 요소는 다음과 같다. 리포지터리 메타데이터 활용예시는 re3data.org에서 수집한 ‘Environmental data explorer’ 리포지터리 정보를 중심으로 기술되었다.
""")
A(element_tables("7-1"))
A("")
A("## 8 코드·열거값 및 값 제약 [개정 추가]")
A("")
A("### 8.1 코드·열거값")
A("")
A(R(sec("### 4.5 코드·열거값", "### 4.6 형상 전체에 걸리는 값 제약")))
A("")
A("### 8.2 형상 전체에 걸리는 값 제약")
A("")
A(R(sec("### 4.6 형상 전체에 걸리는 값 제약", "## 5. 기계가독 산출물 및 부속서")))
A("")
A("## 9 기계가독 산출물 및 부속서 [개정 추가]")
A("")
A(R(sec("## 5. 기계가독 산출물 및 부속서", "### 5.1 산출물의 이용조건")))
A("")
A("### 9.1 산출물의 이용조건"); A("")
A(R(sec("### 5.1 산출물의 이용조건", "### 5.2 부속서 번호"))); A("")
A("### 9.2 부속서 번호"); A("")
S52 = R(sec("### 5.2 부속서 번호", "## 부속서 A JSON-LD @context"))
OLD52 = "이 개정부 초안은 작성 편의상 A부터 적었다."
NEW52 = "원 표준은 목차에 부속서 A를 두었으나 본문에는 부속서가 없으므로(목차의 부속서 A 쪽에 해당하는 본문 쪽은 부록 Ⅰ-1이다) A부터 부여한다."
assert OLD52 in S52
A(S52.replace(OLD52, NEW52)); A("")
A(annex("A", "## 부속서 A JSON-LD @context", "## 부속서 B SHACL 형상(값 제약 검증)")); A("")
A(annex("B", "## 부속서 B SHACL 형상(값 제약 검증)", "## 부속서 C PROV-O 출처 그래프")); A("")
A(annex("C", "## 부속서 C PROV-O 출처 그래프", "## 부속서 D ODRL 이용정책")); A("")
A(annex("D", "## 부속서 D ODRL 이용정책", "## 부록 (자유 작성) 참조구현 안내")); A("")

A(f"""## 부록 Ⅰ-1 지식재산권 확약서 정보

{NOTE}

- 해당 사항 없음

## 부록 Ⅰ-2 시험인증 관련 사항

{NOTE}

- 해당 사항 없음

## 부록 Ⅰ-3 본 표준의 연계(family) 표준

{NOTE}

- 해당 사항 없음

## 부록 Ⅰ-4 참고 문헌

{NOTE}

[1] Joan Starr, DataCite Metadata Schema for the Publication and Citation of Research Data, 2015

[2] Australian National Data Service, registry Interchange Format - Collections and Services Schema Guidelines, 2014

[3] PREMIS Editorial Committee, PREMIS Data Dictionary for Preservation Metadata version2.2, 2012

[4] Library of congress, METS Schema 1.9 Documentation, 2015

[5] Paul Vierkant, Schema for the Description of Research Data Repositories, 2014

※ 상기 기재된 참고 문헌의 발간일이 기재된 경우, 해당 표준(문서)의 해당 버전에 대해서만 유효하며, 연도를 표시하지 않은 경우에는 해당 표준(권고)의 최신 버전을 따름

> **[개정 추가]** 요소의 전역 어휘 식별자(IRI)가 가리키는 외부 어휘는 요소 의미가 규범적으로 의존하므로 2절 인용 표준에 등재했다(DataCite는 DataCite Ontology(SPAR)로 등재). 위 참고 문헌은 원 표준 요소의 출처로 그대로 둔다.

## 부록 Ⅰ-5 영문표준 해설서

{NOTE}

- 해당 사항 없음

## 부록 Ⅰ-6 표준의 이력

{NOTE}

| 판수 | 채택일 | 표준번호 | 내용 | 담당 위원회 |
|---|---|---|---|---|
| 제1판 | 2017.3.30 | 제정<br>TTAK.KO-10.0976 | - | 메타데이터<br>PG(PG606) |

## 부록 Ⅱ-1 통제어

{NOTE}

> **[개정 추가]** 아래 통제어는 8.1의 코드·열거값으로 계승되며, 부속서 B의 `sh:in`·`sh:pattern`으로 검증한다. `InstitutionCountry`는 요소 설명(ISO 3166-1 alpha-3)을 따른다(부록 Ⅳ).

{ANN21}

## 부록 Ⅱ-2 요소 리스트

{NOTE}

○ M/R/O 컬럼은 본 표준에서 정의되는 메타데이터 요소를 이용하여 메타데이터 응용 프로파일 작성 시 스키마에 사용권고 되는 정보를 의미한다.

○ 요소의 사용에 있어 사용필수는 ‘M(Mandatory)’으로, 사용권고는 ‘R(Recommended)’, 사용선택은 ‘O(Optional)’을 의미한다.

> **[개정 추가]** page 열은 원 표준 제1판의 쪽 번호다. 이 개정판에서 각 요소는 <표 6-1>~<표 6-3>, <표 7-1>의 요소 정의표에 있으며, 요소 ID는 각 표 (가)의 '원 표준 요소 ID'로 찾는다.

{ANN22}

## 부록 Ⅱ-3 요소 인덱스

{NOTE}

> **[개정 추가]** page 열은 원 표준 제1판의 쪽 번호다(부록 Ⅱ-2 참조).

{ANN23}
""")
A(f"## 부록 Ⅲ 참조구현 안내 [개정 추가]\n\n{NOTE}\n")
A(R(sec("## 부록 (자유 작성) 참조구현 안내", "## 부록 (자유 작성) 원 표준 대비 교정 사항"))); A("")
A(f"## 부록 Ⅳ 원 표준 대비 교정 사항 [개정 추가]\n\n{NOTE}\n")
A(R(sec("## 부록 (자유 작성) 원 표준 대비 교정 사항"))); A("")

out = "\n".join(doc)
out = re.sub(r"\n(## (?:부속서 [A-D]|부록) )", r"\n<!-- hwpx:pagebreak -->\n\1", out)
PAGES = pathlib.Path(__file__).with_name("pages_0976.json")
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
print("written", len(out.split("\n")), "lines;", len(toc), "TOC entries")

# 수록본 = 파일 바이트 확인
for n, (t, h) in hashes.items():
    assert ("```\n" + t + "```") in out, n
    assert (PKG / "부속서" / n).read_bytes() == t.encode("utf-8")
    print(n, old_hashes[n][:12], "->", h[:12], "(same)" if old_hashes[n] == h else "(changed)")

# ── 자가점검표(3_)의 절 참조·해시
S3 = head("3_별지제21-1호서식_AI-Ready_자가점검표.md")
for a, b in [("4절 <표 4-1> 정의 · <표 4-3> 전역 어휘 식별자 컬럼", f"{TBL} 요소 정의표 (가) 정의 · (다) 전역 어휘 식별자 컬럼"),
             ("원 표준 통제어 전부를 4.5에 수록", "원 표준 통제어 전부를 8.1에 수록"),
             ("| 본문 4절 |", f"| 본문 {TBL} |")] + \
            [(f"sha256 {old_hashes[n][:12]}…", f"sha256 {h[:12]}…") for n, (_, h) in hashes.items() if old_hashes[n] != h]:
    assert S3.count(a) == 1, a
    S3 = S3.replace(a, b)
(PKG / "3_별지제21-1호서식_AI-Ready_자가점검표.md").write_text(S3, encoding="utf-8")

# 남은 옛 참조
for i, ln in enumerate(out.split("\n"), 1):
    if re.search(r"(?<![\d.])4\.[1-7](?!\d)|4절|표 4-|(?<![\d.])5\.[12](?!\d)|5절|원 표준 \d절 참조", ln):
        print("LEFT", i, ln[:160])
for i, ln in enumerate(S3.split("\n"), 1):
    if re.search(r"(?<![\d.])4\.[1-7](?!\d)|4절|표 4-|(?<![\d.])5\.[12](?!\d)", ln):
        print("LEFT3", i, ln[:160])
