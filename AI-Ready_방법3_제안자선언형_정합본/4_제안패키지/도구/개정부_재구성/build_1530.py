# -*- coding: utf-8 -*-
"""1530 개정부 재구성: 원 표준(제1판) 본문을 절 번호 그대로 옮기고 AI-Ready 개정 내용을 끼워 넣는다.
개정부 원천은 git HEAD의 md (재실행해도 같은 결과)."""
import re, subprocess, hashlib, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")

PKG = pathlib.Path(r"C:/R-TTA/AI-Ready_방법3_제안자선언형_정합본/4_제안패키지/1530_수산센서구조")
BASE = "62437eb"   # 개정부 원천을 이 커밋으로 고정(재구성 전 판)
REL = "AI-Ready_방법3_제안자선언형_정합본/4_제안패키지/1530_수산센서구조/"
def head(path):
    return subprocess.run(["git", "-C", "C:/R-TTA", "show", f"{BASE}:{REL}{path}"], capture_output=True).stdout.decode("utf-8")

OLD = head("2_표준초안_AI-Ready개정부.md")
L = OLD.split("\n")

def sec(start, end=None):
    """start 제목 줄(정확히 일치) 다음부터 end 제목 줄 전까지."""
    i = L.index(start) + 1
    j = L.index(end) if end else len(L)
    return "\n".join(L[i:j]).strip("\n")

# ── 절 번호 참조 바꾸기 (개정부 산문·표에만 적용)
def R(s):
    s = s.replace("(4절 머리말)", "(7.1)")
    s = s.replace("(원 표준 1절 참조)", "(이 절 앞의 원 표준 본문)")
    s = s.replace("11종 전부를 4.6에", "11종 전부를 <표 6-2>에")
    s = s.replace("4절에 <표 6-1>로 적었다", "7절 요소 정의표에 <표 6-1>로 적었다")
    s = s.replace("<표 4-3>과 1:1로 대응", "7.3~7.5 각 표의 (다)와 1:1로 대응")
    s = s.replace("<표 4-3>의 IRI", "7.3~7.5 각 표 (다)의 IRI")
    s = s.replace("(아래 검토 사항)", "(부록 Ⅱ 검토 사항)")
    s = s.replace("(부록 검토 사항)", "(부록 Ⅱ 검토 사항)")
    s = re.sub(r"(?<![\d.])4\.6(?!\d)", "6절", s)
    s = re.sub(r"(?<![\d.])4\.5(?!\d)", "7.6", s)
    s = re.sub(r"(?<![\d.])4\.7(?!\d)", "7.7", s)
    s = s.replace("4절", "7절")
    s = s.replace("(5.1)", "(8.1)")
    return s

def RCODE(s):   # 부속서 실물 안의 참조
    s = s.replace("# 4절 요소 정의표(원천)", "# 7절 요소 정의표(원천)")
    s = s.replace("코드표(4.5)", "코드표(7.6)")
    s = s.replace("(4.6 = 원 표준 <표 6-1>)", "(6절 = 원 표준 <표 6-1>)")
    s = s.replace("4.5의 코드 값", "7.6의 코드 값")
    s = s.replace("4.7의 단위 IRI", "7.7의 단위 IRI")
    s = s.replace("4.6(<표 6-1>)", "6절(<표 6-1>)")
    s = s.replace("(4.6, <표 6-1>)", "(6절, <표 6-1>)")
    s = s.replace("4.7을 따른다", "7.7을 따른다")
    s = s.replace("원 표준 표기를 4.7에", "원 표준 표기를 7.7에")
    return s

# ── 부속서 실물 갱신 + 해시
hashes = {}
for name in ["부속서A_TTAK.KO-10.1530_context.jsonld", "부속서B_TTAK.KO-10.1530_shapes.ttl",
             "부속서C_TTAK.KO-10.1530_units.ttl", "부속서D_TTAK.KO-10.1530_prov.ttl"]:
    t = RCODE(head("부속서/" + name))
    (PKG / "부속서" / name).write_bytes(t.encode("utf-8"))
    hashes[name] = (t, hashlib.sha256(t.encode("utf-8")).hexdigest())

def annex(letter, start, end):
    """부속서 절: 산문은 R(), 코드블록은 갱신된 실물로, 해시 칸은 새 값으로."""
    body = sec(start, end)
    name = [n for n in hashes if n.startswith(f"부속서{letter}_")][0]
    text, h = hashes[name]
    parts = re.split(r"(```\n.*?```)", body, flags=re.S)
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

_, H1, S1, T1 = rows("### 4.2 요소 — 정의 <표 4-1>", "### 4.3 요소 — 값의 형식 <표 4-2>")
_, H2, S2, T2 = rows("### 4.3 요소 — 값의 형식 <표 4-2>", "### 4.4 요소 — 어휘 바인딩 <표 4-3>")
P3, H3, S3, T3 = rows("### 4.4 요소 — 어휘 바인딩 <표 4-3>", "### 4.5 코드·열거값")

OBJ = {
    "7-1": ("수조 정보 데이터", ["SectionID", "SectionName", "FishType", "FishNum", "FishAge", "Area", "Density", "WaterTankType"]),
    "7-2": ("센싱 디바이스 정보 데이터", ["DeviceID", "SectionID", "Class", "Type", "DeviceName", "ModelName", "ModelNum", "ManufName",
                                  "ReptIntrv", "ValueUnit", "ValueUnitCode", "ValueType", "InstallTime", "LocX", "LocY",
                                  "InstallName", "InstallStatus", "DevOperStatus"]),
    "7-3": ("센싱값 및 센서 상태 정보 데이터", ["DeviceID", "SectionID", "SensingTime", "Value", "ValueState", "Status"]),
}
used = set()
def element_tables(no):
    title, names = OBJ[no]
    used.update(names)
    out = [f"**[개정 대체]** 원 표준의 <표 {no}>{dict(zip(["7-1","7-2","7-3"],["을","를","을"]))[no]} 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(7.1)."]
    for tag, (hd, sp, T) in zip(["(가) 정의", "(나) 값의 형식", "(다) 어휘 바인딩"],
                                [(H1, S1, T1), (H2, S2, T2), (H3, S3, T3)]):
        out += ["", f"**<표 {no}> {title} — {tag}**", "", hd, sp] + [R(T[n]) for n in names]
    return "\n".join(out)

# 확인: 개정부 요소 29개가 모두 쓰였는가
ALL = set(T1)

# 개정 표시 안내(목차 쪽 아래에 둔다)
NOTES = "> 이 초안은 원 표준(제1판, 2024.12.06)의 본문을 **절 번호 그대로** 옮기고, 그 위에 AI-Ready 개정 내용을 더한 개정판 초안이다. 원 표준 본문은 글자 그대로 옮겼으며(원문의 표기 포함), AI-Ready 개정으로 새로 넣는 부분에는 **[개정 추가]**, 원 표준의 내용을 바꾸는 부분에는 **[개정 대체]** 표시를 붙였다. 원 표준의 <표 7-1>~<표 7-3>은 같은 번호의 요소 정의표로 대체하고(7.3~7.5), 기계가독 산출물은 8절과 부속서 A~D에 둔다. 표지와 그다음 쪽(위원회·발행 정보)은 원 표준 제1판의 쪽을 그대로 실었다. 절 번호와 양식은 「정보통신단체표준 작성지침(TTAR-09.0040)」과 그 AI-Ready 개정안(6.5.3·6.5.7·6.6·6.7)을 따른다." + '\n\n' + "" + '\n\n' + L[5]
# ══════════════════════════════════════════════════════════════════
doc = []
A = doc.append

A(L[0]); A("")
A("""<!-- hwpx:paper a4 -->
<!-- hwpx:notitle -->
<!-- hwpx:pageimage 원표준_쪽그림/원표준_1쪽.png -->
<!-- hwpx:skip -->
**[원 표준 표지]** 정보통신단체표준(국문표준) · TTAK.KO-10.1530 · 제정일 2024.12.06.

유수식 스마트 수산양식 시스템의 센서 데이터 구조

Sensor Data Structure of Flowing-Water Smart Aquaculture System
<!-- hwpx:/skip -->
""")
A("""<!-- hwpx:pagebreak -->
<!-- hwpx:pageimage 원표준_쪽그림/원표준_2쪽.png -->
<!-- hwpx:skip -->
**표준초안 검토 위원회** 스마트농축수산 프로젝트그룹(PG426)

**표준안 심의 위원회** ICT융합 기술위원회(TC4)

|  | 성명 | 소 속 | 직위 | 위원회 및 직위 |
|---|---|---|---|---|
| 표준(과제) 제안 | 박현 | 한국전자통신연구원 | 책임연구원 | PG426 위원 |
| 표준 초안 에디터 | 정재영 | 한국전자통신연구원 | 책임연구원 | PG426 위원 |
|  | 신학종 | 한국전자통신연구원 | 박사후연구원 | PG426 위원 |
|  | 조성균 | 한국전자통신연구원 | 책임연구원 | PG426 위원 |
|  | 권기원 | 한국전자기술연구원 | 수석연구원 | PG426 부의장 |
|  | 조성윤 | 한국전자기술연구원 | 책임연구원 | PG426 위원 |
| 사무국 담당 | 이혜진 | TTA | 책임연구원 | - |

본 문서에 대한 저작권은 TTA에 있으며, TTA와 사전 협의 없이 이 문서의 전체 또는 일부를 상업적 목적으로 복제 또는 배포해서는 안 됩니다.

본 표준 발간 이전에 접수된 지식재산권 확약서 정보는 본 표준의 ‘부록(지식재산권 확약서 정보)’에 명시하고 있으며, 이후 접수된 지식재산권 확약서는 TTA 웹사이트에서 확인할 수 있습니다. 준용표준인 경우 해당 표준화기구 또는 단체의 웹사이트에서 이를 확인해야 합니다.

본 표준과 관련하여 접수된 확약서 외의 지식재산권이 존재할 수 있습니다.

발행인 : 한국정보통신기술협회 회장<br>발행처 : 한국정보통신기술협회<br>13591, 경기도 성남시 분당구 분당로 47<br>Tel : 031-724-0114, Fax : 031-724-0109<br>발행일 : 2024. 12. 06.
<!-- hwpx:/skip -->

<!-- hwpx:pagebreak -->
<!-- hwpx:pagenum roman -->
## 서문

### 1 표준의 목적

유수식 스마트 수산양식 시스템에서 센서를 위한 센싱값(센서의 측정값) 및 센싱값 정보 획득을 위한 표현 방식이 각 장치별로 서로 상이하여, 장치 간 상호 연동에 어려움이 있다.

이 표준은 이를 해결하기 위한 유수식 스마트 수산양식 시스템의 센서에 대한 센서 정보, 센싱값 및 센서 상태 정보의 내용과 구조에 대한 것이다. 이를 통해 각 장치 간 상호 연동을 위한 프로토콜 개발 시 전송되는 데이터 정의나 응용 프로그램(웹 가시화, 분석 알고리즘, 시스템 운영 엔진 프로그램 등) 개발 시 제공되는 센서 데이터 정보로 활용될 수 있다.

### 2 주요 내용 요약

이 표준은 유수식 스마트 수산양식 시스템의 센서를 위한 디바이스 속성 정보, 센서를 통해 측정되는 센싱값 및 센서 상태 등에 대한 센서 데이터 구조로 센서 데이터에 사용 되는 데이터 타입, 센서 종류별 데이터 측정 범위, 센서별 센서 정보 데이터, 센서 상태 정보 데이터와 같은 내용을 포함한다.

### 3 인용 표준과의 비교

해당 사항 없음.
""")
A("**[개정 추가] AI-Ready 개정의 목적**")
A("")
A(sec("## 서문", "## 1. 적용범위"))
A("""
<!-- hwpx:pagebreak -->
## Preface

### 1 Purpose

In a flowing-water smart aquaculture system, the expression methods for obtaining sensing values (sensor measurement values) and sensing value information for sensors are different for each device, making it difficult to interconnect devices.

This standard is about the content and structure of sensor information, sensing values, and sensor status information for sensors in a flowing-water smart aquaculture system to solve this problem. Through this, it can be used as data definition transmitted when developing a protocol for interconnection between each device, or as sensor data information provided when developing an application program (web visualization, analysis algorithm, system operation engine program, etc.).

### 2 Summary

This standard is a sensor data structure for device attribute information, sensing values measured by sensors, and sensor status for sensors in a flowing-water smart aquaculture system, including contents such as data types used in sensor data, data measurement ranges by sensor type, sensor information data by sensor, and sensor status information data.

### 3 Relationship to Reference Standards

None

@@TOC@@

<!-- hwpx:pagebreak -->
<!-- hwpx:pagenum digit -->
<!-- hwpx:center -->
!! 유수식 스마트 수산양식 시스템의 센서 데이터 구조
! (Sensor Data Structure of Flowing-Water Smart Aquaculture System)
<!-- hwpx:/center -->

## 1 적용 범위

유수식 스마트 수산양식 시스템은 ICT 기반 센서들을 통하여 양식장 환경 상태를 측정하며, 수집된 정보는 네트워크를 통해 데이터베이스에 저장되거나 분석되어, 최적의 양식 환경을 유지하도록 한다. 유수식 스마트 수산양식 서비스에 대한 요구가 증가함에 따라 이러한 센서들의 데이터 활용성과 효과를 높이기 위해 센서 데이터의 정립이 필요하다.

본 표준에서는 유수식 스마트 수산양식 시스템에서 운영 중인 센서별 측정된 센싱 데이터의 측정 범위와 이를 기반으로 각 센서에 대한 디바이스 속성 정보, 센싱값 및 센서 상태에 대한 속성 정보 등에 대한 데이터의 항목, 타입 및 구조를 정의하고자 한다.

본 표준에서의 센서 데이터는 유수식 스마트 수산양식 시스템 운용에 필요한 센서를 대상으로 한다. 이는 유수식 스마트 수산 양식장에 실장 되는 일반 환경 센서 (측정 범위가 유수식 스마트 양식장에 맞춰 정의할 수 있어 다른 도메인과 차이가 있을 수 있다.) 및 유수식 양식 방법에 따른 11종의 센서로 다음과 같다.

- 센서 종류: 유량 센서, 수소 이온 농도 센서, 수온 센서, 용존 이산화탄소 센서, 용존 산소 센서, 염도 센서, 산화 환원 전위 센서, 전도도 센서, 탁도 센서, 부유물 센서, 수위 센서
""")
A("> **[개정 추가]** " + R(sec("## 1. 적용범위", "## 2. 인용 표준")))
A("")
A("## 2 인용 표준")
A("")
A("**[개정 대체]** 원 표준의 \"해당 사항 없음\"을 다음으로 대체한다.")
A("")
A(R(sec("## 2. 인용 표준", "## 3. 용어, 정의 및 약어")))
A("")

A("""## 3 용어 정의

**3.1 유수식 양식시스템(flow-through aquaculture system 또는 raceway)**

사육지에 물을 연속적으로 통과하게 하는 양식 방법

비고 : 취수 펌프 및 취수관을 이용하여 못이나 바다의 물을 끌고와 사육 수조를 통과한 후 다시 자연으로 돌아가도록 설계된 시스템

[출처] TTAK.KO-10.1443

**3.2 센서(Sensor)**

빛, 온도, 상대 습도 등의 물리적인 양을 계측하는 소자 또는 그 조사를 갖춘 장치

비고: 환경 정보를 수집하는 장치로서 온도 센서, 습도 센서, CO2 센서, 풍향 센서, 감우 센서, EC 센서 또는 pH 센서 등을 말함

[출처] TTAK.KO-10.1164-part1

**3.3 유량 센서(flow rate sensor)**

하천, 수로 또는 관 등에 흐르는 유량을 측정하는 장치

**3.4 수소 이온 농도 센서(pH sensor, potential of Hydrogen Exponent sensor)**

수용액 중의 수소 이온 농도를 측정하는 장치

**3.5 수온 센서(water temperature sensor)**

수중의 온도를 측정하는 장치

[출처] TTAK.KO-10.1443

**3.6 용존 이산화탄소 센서(CO2 sensor, Carbon Dioxide sensor)**

수중의 CO2 농도를 측정하는 장치

**3.7 용존 산소 센서(DO sensor, Dissolved Oxygen sensor)**

물속에 녹아있는 유리산소(가스 상태로 있는 산소)를 측정하는 장치

**3.8 염도 센서(Salinity sensor)**

물속에 녹아 있는 총 염류의 농도, 해수 1kg 속에 녹아 있는 총 염류 (salts)의 g을 측정하는 장치

**3.9 산화 환원 전위 센서(ORP sensor, Oxidation Reduction Potential sensor)**

물속에 들어있는 여러 가지 원소들의 산화 환원 평형 전위 변화를 측정하는 장치

**3.10 전도도 센서(Conductivity sensor)**

물속에서 전기를 전달하는 전도율을 측정하는 장치

**3.11 탁도 센서(Turbidity sensor)**

수중의 부유물질 등에 의하여 물이 혼탁한 정도를 측정하는 장치로, 물속의 미립자나 부유물질의 양을 측정하는 장치

**3.12 부유물 센서(SS sensor, Suspended sensor)**

물속에 쌓인 부유물질을 측정하는 장치

**3.13 수위 센서**

수조의 수위를 측정하는 장치

**3.14 데이터베이스(database)**

주어진 목적이나 주어진 자료 처리 시스템에 사용하기에 적합하도록 자료를 구조화하여 자료 검색 및 갱신을 효율화한 자료의 집합

비고 : 여러 사람이 공유하여 사용할 목적으로 통합하여 관리되는 데이터의 집합 또는 여러 응용 시스템들의 통합된 정보들을 저장하여 운영할 수 있는 공용 데이터들의 묶음

[출처] 정보통신용어사전

**3.15 모니터링(monitoring)**

환경의 상태와 그 변화를 기록하기 위한 과학적으로 계획된 연속적 측정과 관측

[출처] TTAR-06.0032

**3.16 스마트 수산양식(smart aquaculture)**

4차 산업혁명 기술을 접목하여 자동화·지능화를 통한 생산 효율 극대화 및 규모화, 친환경화가 구현된 양식 시스템

[출처] 해양수산부

**3.17 사육밀도(rearing density)**

단위 면적 또는 단위 용적 중에 사육하고 있는 사육생물의 밀도로 수조 내 양식 생물의 어체량

[출처] TTAK.KO-10.1443

**3.18 구동기(actuator)**

동력을 이용하여 기계 등을 동작시키는 구동 장치

[출처] TTAK.KO-10.1164-part1
""")
A("**[개정 추가]** AI-Ready 개정으로 다음 용어를 추가한다(3.19~3.23).")
A("")
terms = [x for x in sec("## 3. 용어, 정의 및 약어", "## 4. 데이터 요소 정의 (요소 정의표)").split("\n") if x.startswith("| ") and not x.startswith("| 용어")]
for k, row in enumerate(terms, 19):
    term, dfn = [c.strip() for c in row.strip("|").split("|")]
    A(f"**3.{k} {term}**"); A(""); A(R(dfn)); A("")

A("""## 4 약어

해당 사항 없음.

## 5 센서 데이터 타입 관례

본 표준에서 사용되는 데이터 타입은 <표 5-1>에 기술되어 있으며, [W3C XMLSchema] [3]에서 정의된 데이터 타입을 기반으로 한다. 이는 해당 데이터 구조를 명확하게 기술하기 위해 사용된다.

**<표 5-1> 본 표준에서 사용되는 데이터 타입**

| 데이터 타입 | 기술 |
|---|---|
| xs:float | 부동 소수점을 표시하는 데 사용된다. IEEE 단정밀도 32비트 부동 소수점(IEEE single-precision 32-bit floating point) 유형 [IEEE 754-1985]을 따른다. float의 기본 값 공간은 m × 2^e 값으로 구성된다. 여기서 m은 절대 값이 2^24보다 작은 정수이고 e는 –149에서 104 사이의 정수이다. |
| xs:ID | 식별자를 명시하는 데 사용된다. 정의한 데이터 식별자내에서 유일한 값이다. |
| xs:integer | 분수 부분(fractional component)이 없는 수의 값을 명시하는 데 사용된다. 소수점 이하로 표시할 자릿수(fraction digits)의 값을 0으로 고정하고 후행 소수점을 허용하지 않는다. 정수의 값 범위는 무한 집합 {...,-2,-1,0,1,2,...}이다. 정수의 기본 유형은 십진수이다. |
| xs:short | 8비트 정수형으로 값의 범위는 –32768 ~ 32768 이다. short의 기본 유형은 integer 이다. |
| xs:decimal | 십진수로 표현될 수 있는 실수의 부분 집합을 나타낸다. 십진수의 값 범위는 정수에 양수가 아닌 10의 거듭제곱을 곱하여 얻을 수 있는 숫자 집합이며, i × 10^-n으로 표현된다. 여기서 i와 n은 정수이고 n >= 0 이다. |
| xs:string | 문자(characters), 줄 바꿈(line feeds), 캐리지 리턴(carriage returns), 탭 문자(tab characters) 등을 포함하는 스트링 값을 명시하는 데 사용된다. |
| xs:dateTime | 정수 값의 연도, 월, 일, 시, 분 속성, 소수 값의 초 속성, 부울 시간대 속성이 있는 객체를 표시한다. CCYY-MM-DDThh:mm:ss.sss 형식으로 특정 날짜 및 시간을 나타낸다. 여기서 리터럴 문자 "T"로 구분된 날짜 및 시간 형식의 연결 이다.(예: 2024-01-31T13:20:00.5) |
| xs:NMTOKEN | 단일 문자열 토큰을 나타낸다. xs:NMTOKEN 값은 문자, 숫자, 마침표( . ), 하이픈( - ), 밑줄( _ ) 및 콜론( : )으로 구성될 수 있으며, 이러한 문자로 시작할 수 있다. |

## 6 센서 종류별 데이터 범위

센서는 타입에 따라 센싱 데이터 측정 범위가 다르다. <표 6-1>은 각 센서 종류별 유수식 스마트 수산양식 시스템을 위한 센싱 데이터 측정 범위, 센싱 데이터 단위, 데이터 타입 등을 기술한다.

**<표 6-1> 센서 종류 별 데이터 측정 범위, 단위 및 타입**

| 센서종류 | 데이터 측정 범위 | 데이터 단위 | 데이터 타입 |
|---|---|---|---|
| 유량 센서 | 2~3600 L/min | L/min | xs:integer |
| 수소 이온 농도 센서 | 0~14 pH | pH | xs:float |
| 수온 센서 | 0~50 °C | °C | xs:float |
| 용존 이산화탄소 센서 | 0~20 mg/L<br>0~20 ppm<br>0~200 % | mg/L,<br>ppm,<br>% | xs:float |
| 용존 산소 센서 | 0~50 mg/L<br>0~200 % | mg/L,<br>% | xs:float |
| 염도 센서 | 5~60 g/kg<br>0~50 ppt<br>0~50000 ppm | g/kg,<br>ppt,<br>ppm | xs:float |
| 산화 환원 전위 센서 | -1000~1400 mV | mV | xs:float |
| 전도도 | 0~200 μS/cm | μS/cm | xs:float |
| 탁도 | 0~4000 NTU<br>0~4500 mg/L | NTU,<br>mg/L | xs:float |
| 부유물 센서 | 0 mg/L~50 g/L | mg/L,<br>g/L | xs:float |
| 수위 | 1~20 m | m | xs:float |
""")
A("**[개정 추가] 형상 전체에 걸리는 값 제약 — 센서 종류별 측정 범위**")
A("")
s46 = R(sec("### 4.6 형상 전체에 걸리는 값 제약 — 센서 종류별 측정 범위", "### 4.7 단위")).split("\n")
k = next(i for i, x in enumerate(s46) if x.startswith("|"))
A("\n".join(s46[:k]).strip()); A("")
A("**<표 6-2> 센서 종류별 측정 범위의 코드 대응**"); A("")
A("\n".join(s46[k:]).strip()); A("")

A("""## 7 센서 데이터 구조

### 7.1 개요

본 절에서는 유수식 스마트 수산양식 시스템에서 사용되는 내부 센서에 대한 데이터구조를 기술한다. 유수식 스마트 수산 양식장에는 다량의 수조가 존재하며, 각 수조 또는 그 수조의 주변에는 같은 종류, 혹은 다른 종유의 다량의 센서들이 실장되어 있다. 이로 인해 센서들을 수조별로 식별할 필요가 있다. 각 수조에 속한 센서들의 식별과 각 센서에 대한 속성 정보, 센서에서 보유하고 있는 센싱값 및 센서 상태 등을 기술한다.

본 표준에서 정의된 센서 데이터는 프로토콜에 따라 바이너리 인코딩 포맷 또는 JSON 인코딩 포맷 등 다양하게 적용될 수 있다. 따라서 센서 데이터 기술 시 각 값은 바이너리 인코딩을 위한 값과 JSON 인코딩을 위한 값들을 기술한다.

**[개정 추가] 요소 정의표**

이 절의 요소 정의표(7.3~7.5)가 AI-Ready 개정의 핵심이며, 모든 기계가독 부속서가 파생되는 원천이다. 원 표준 7절의 세 표 — <표 7-1> 수조 정보(8) · <표 7-2> 센싱 디바이스 정보(17) · <표 7-3> 센싱값 및 센서 상태 정보(6) — 는 요소 항목이 31개다. 이 표준은 여러 표에 되풀이되는 같은 이름의 항목(`SectionID` 3회 · `DeviceID` 2회)을 하나로 묶어 **객체 3개와 요소 28개**로 규정하고, 원 표준의 항목을 빠짐없이 대응시켰다(각 표 (가)의 '원 표준 근거'). 여기에 AI-Ready 개정으로 `ValueUnitCode` 1개를 신설하여 요소는 모두 29개다. 원 표준 <표 6-1>(센서 종류별 측정 범위·단위·타입)은 6절에 그대로 두고 코드 대응을 <표 6-2>에, 단위 결합을 7.7에 두었다. 원 표준의 <표 7-1>~<표 7-3>은 같은 번호의 요소 정의표로 대체하며, 여러 객체에 쓰이는 `SectionID`·`DeviceID`는 원 표준처럼 해당 표마다 같은 행을 적는다.

컬럼이 14개로 많으므로 작성지침 <표 6-5>의 허용에 따라 각 표를 셋으로 나누었다 — (가)는 요소의 의미(요소 이름·표시명·정의·기본값·예시), (나)는 값의 형식(데이터 유형·값 영역·다중성·필수 여부·단위), (다)는 어휘 바인딩(출처·버전·전역 어휘 식별자·비고)이다. 세 표는 요소 이름으로 이어진다. (다)의 버전 컬럼은 이 개정이 채택될 때 부여되는 판(R1)을 적는다. 이 개정에서 모든 요소에 전역 어휘 식별자·값 형식 컬럼이 새로 붙으므로, 원 표준에 있던 요소도 마지막으로 바뀐 판은 R1이다.
""")
A("\n".join(x for x in L[L.index("## 4. 데이터 요소 정의 (요소 정의표)"):L.index("### 4.1 객체(클래스)")] if x.startswith(">")).replace("\n> **객체별", "\n\n> **객체별"))
A("")
A(R("\n".join(P3)))
A("")
A("**[개정 추가] 객체(클래스)**")
A("")
A(R(sec("### 4.1 객체(클래스)", "### 4.2 요소 — 정의 <표 4-1>")))
A("""
### 7.2 센서 데이터 요소 선택 정보

본 표준에서 언급되는 센서 데이터는 데이터 각각을 필수적으로 또는 선택적으로 활용 할 수 있다. 센서 데이터 기술시 각 표에서 기술하는 ‘지원’ 열(column)은 해당 요소의 요구 수준 및 발생 횟수를 기술한다. 요구 수준에 대한 표기법은 다음과 같다.

- M: 필수 항목(mandatory)을 의미한다.
- O: 선택 항목(optional)을 의미한다.

해당 요소의 발생 횟수에 대한 표기법은 다음과 같다.

- 1: 해당요소의 한번 발생을 의미한다.
- 0-1: 해당 요소가 발생되지 않거나 또는 한번 발생을 의미한다.

> **[개정 추가]** 7.3~7.5의 요소 정의표는 '지원' 열을 (나) 값의 형식 표의 '필수 여부'와 '다중성' 열로 나누어 적는다. M(1)은 필수·1, O(0-1)은 선택·0..1이다.

### 7.3 수조 정보

유수식 스마트 수산양식 내 각 수조에서의 센서를 식별하기 위해서는 우선 각 수조가 식별 되어야 한다. <표 7-1>은 수조 식별자를 포함한 수조 정보 데이터 구조이다.
""")
A(element_tables("7-1"))
A("""
### 7.4 센서 정보

<표 6-1>의 센서 종류별로 센싱되는 대상 디바이스의 센서 정보에 대한 데이터 구조는 <표 7-2>와 같다.
""")
A(element_tables("7-2"))
A("""
### 7.5 센싱값 및 센서 상태 정보

센서의 센싱값 및 센서 상태 정보에 대한 데이터 구조는 <표 7-3>과 같다.
""")
A(element_tables("7-3"))
A("")
A("### 7.6 코드·열거값 [개정 추가]")
A("")
A(R(sec("### 4.5 코드·열거값", "### 4.6 형상 전체에 걸리는 값 제약 — 센서 종류별 측정 범위")))
A("")
A("### 7.7 단위 [개정 추가]")
A("")
A(R(sec("### 4.7 단위", "## 5. 기계가독 산출물 및 부속서")))
A("")
A("## 8 기계가독 산출물 및 부속서 [개정 추가]")
A("")
A(R(sec("## 5. 기계가독 산출물 및 부속서", "### 5.1 산출물의 이용조건")))
A("")
A("### 8.1 산출물의 이용조건"); A("")
A(R(sec("### 5.1 산출물의 이용조건", "### 5.2 부속서 번호"))); A("")
A("### 8.2 부속서 번호"); A("")
A(R(sec("### 5.2 부속서 번호", "## 부속서 A JSON-LD @context"))); A("")
A(annex("A", "## 부속서 A JSON-LD @context", "## 부속서 B SHACL 형상(값 제약 검증)")); A("")
A(annex("B", "## 부속서 B SHACL 형상(값 제약 검증)", "## 부속서 C QUDT/UCUM 단위 정의")); A("")
A(annex("C", "## 부속서 C QUDT/UCUM 단위 정의", "## 부속서 D PROV-O 출처 그래프")); A("")
A(annex("D", "## 부속서 D PROV-O 출처 그래프", "## 부록 (자유 작성) 참조구현 안내")); A("")

NOTE = "(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)"
A(f"## 부록 Ⅰ 참조구현 안내 [개정 추가]\n\n{NOTE}\n")
A(R(sec("## 부록 (자유 작성) 참조구현 안내", "## 부록 (자유 작성) 원 표준 대비 교정 사항"))); A("")
A(f"## 부록 Ⅱ 원 표준 대비 교정 사항 [개정 추가]\n\n{NOTE}\n")
A(R(sec("## 부록 (자유 작성) 원 표준 대비 교정 사항"))); A("")
A(f"""> **[개정 대체]** 원 표준의 부록 Ⅰ-1~Ⅰ-6은 AI-Ready 개정으로 자유 작성 부록 Ⅰ·Ⅱ가 앞에 들어서므로 부록 Ⅲ-1~Ⅲ-6으로 번호를 바꾼다(내용은 원 표준과 같다).

## 부록 Ⅲ-1 지식재산권 확약서 정보

{NOTE}

아래에 기재된 지식재산권 확약서 이외에도 본 표준이 발간된 후 접수된 확약서가 있을 수 있으니, TTA 웹사이트에서 확인하시기 바랍니다.

해당 사항 없음.

## 부록 Ⅲ-2 시험인증 관련 사항

{NOTE}

해당 사항 없음.

## 부록 Ⅲ-3 본 표준의 연계(family) 표준

{NOTE}

해당 사항 없음.

## 부록 Ⅲ-4 참고 문헌

{NOTE}

아래 기재된 참고 문헌의 발간일이 기재된 경우, 해당 표준(문서)의 해당 버전에 대해서만 유효하며, 연도를 표시하지 않은 경우에는 해당 표준(권고)의 최신 버전을 따른다.

[1] 한국정보통신기술협회, “정보통신용어사전”(http://terms.tta.or.kr/)

[2] IEEE 754, IEEE Standard for Floating-Point Arithmetic

[3] W3C XMLSchema, W3C Recommendation (2004), XML Schema Part 2: Datatypes Second Edition(http://www.w3.org/TR/2004/REC-xmlschema-2-20041028/)

> **[개정 대체]** [3] W3C XMLSchema는 요소 의미가 규범적으로 의존하므로 2절 인용 표준(XML Schema Part 2: Datatypes)으로 올린다.

## 부록 Ⅲ-5 영문표준 해설서

{NOTE}

해당 사항 없음.

## 부록 Ⅲ-6 표준의 이력

{NOTE}

| 판수 | 채택일 | 표준번호 | 내용 | 담당 위원회 |
|---|---|---|---|---|
| 제1판 | 2024.12.06 | 제정<br>TTAK.KO-10.1530 | - | 스마트농축수산<br>프로젝트그룹<br>(PG426) |
""")

out = "\n".join(doc)
out = re.sub(r"\n(## (?:부속서 [A-D]|부록) )", r"\n<!-- hwpx:pagebreak -->\n\1", out)
import json
PAGES = pathlib.Path(__file__).with_name("pages_1530.json")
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
for n, (_, h) in hashes.items(): print(n, h)
# 남은 옛 참조
for i, ln in enumerate(out.split("\n"), 1):
    if re.search(r"(?<![\d.])4\.[1-7](?!\d)|4절|표 4-|(?<![\d.])5\.[12](?!\d)|5절|원 표준 \d절 참조", ln):
        print("LEFT", i, ln[:160])
