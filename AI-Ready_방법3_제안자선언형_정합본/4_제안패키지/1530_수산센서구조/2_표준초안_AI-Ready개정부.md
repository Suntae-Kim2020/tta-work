# TTAK.KO-10.1530 AI-Ready 개정 표준초안(개정부) — 유수식 스마트 수산양식 시스템의 센서 데이터 구조
정보통신단체표준(국문표준) · TTAK.KO-10.1530 · 제정 2024.12.06 · AI-Ready 개정 제안 · 소관 PG426 (스마트 수산) · 에디터 ETRI(한국전자통신연구원)

> 이 초안은 **AI-Ready 개정부 중심**으로 작성되었다. 원 표준의 도메인 본문(적용범위·용어·요소 상세)은 원 표준을 계승·참조하고, AI-Ready 개정으로 새로 추가·강화되는 부분 — 인용 표준 보강(2절), 요소 정의표의 전역 어휘 식별자(4절), 기계가독 부속서(5절·부속서), 참조구현 안내(부록) — 을 실제로 채웠다. 절 번호와 양식은 「정보통신단체표준 작성지침(TTAR-09.0040)」과 그 AI-Ready 개정안(6.5.3·6.5.7·6.6·6.7)을 따른다.

> **작성 주체.** 요소 정의표의 전역 어휘 식별자(IRI) 매핑과 모든 부속서는 **에디터**가 제안 단계의 「기계가독 산출물 선언서」(별지 제11-1호서식)에 따라 작성했다(운영요령 제19조의3제1항, 작성지침 6.5.7). 별도의 공동 에디터(어휘 전문가)를 두지 아니한다. 선언과의 일치는 상정 시 자가점검표(별지 제21-1호서식) 3부에서 확인한다.

## 서문

이 표준은 「유수식 스마트 수산양식 시스템의 센서 데이터 구조」의 개정판이다. 원 표준(제정 2024.12.06)의 적용범위와 데이터 구조를 계승하되, 데이터를 사람과 기계가 함께 읽을 수 있도록 각 데이터 요소의 의미를 전역 어휘 식별자(IRI)에 매핑하고, 그 매핑을 JSON-LD @context로 배포하며, 값 제약·출처·품질·이용조건을 기계가독 부속서로 제공한다. 이로써 이 표준을 따르는 데이터는 별도 해석 없이 상호운용·검증·재이용이 가능해진다.

**AI-Ready 목표 수준** — 기술 대상 프로파일 ② 자기기술형 레코드 (센서 관측 레코드) · 필수 시맨틱 · 신태틱 · 데이터 모델 · 권장 + 출처 (= L2). (근거: 첨부 「기계가독 산출물 선언서」 및 「AI-Ready 자가점검표」)

## 1. 적용범위

이 표준은 「유수식 스마트 수산양식 시스템의 센서 데이터 구조」이 규정하는 데이터의 요소·구조·값 형식을 계승하며(원 표준 1절 참조), 그 데이터 요소를 전역 어휘에 매핑하여 기계가독 형식으로 배포하기 위한 요소 정의·인용 표준·부속서 구성을 규정한다. 원 표준의 도메인 규정은 변경 없이 유지되고, 이 개정은 그 위에 기계가독 계층을 더한다.

## 2. 인용 표준

다음 표준·어휘는 이 표준의 적용에 필수적이며, 본문에서 인용되는 범위에서 이 표준의 일부를 구성한다. 선언서 2에서 선언한 외부 어휘를 **모두** 등재한다(작성지침 6.5.3 · 운영요령 제19조제1항제9호). 종전에 참고 문헌에 두었던 어휘도 요소 의미가 규범적으로 의존하므로 인용 표준으로 올린다.

| 인용 표준 · 어휘 | 발행 주체 | 이 표준에서의 용도(접두어) | 사용 방식 |
|---|---|---|---|
| JSON-LD 1.1 | W3C | 요소↔IRI 매핑의 규범 직렬화(부속서 A) | 직렬화 규격 |
| RDF 1.1 Turtle | W3C | 부속서 B·C·D의 규범 직렬화(.ttl) | 직렬화 규격 |
| Semantic Sensor Network (SOSA/SSN) | W3C | sosa: 디바이스·관측 클래스, 센싱 시각·센싱값 / 부속서 A·B·D에서 사용 | IRI로 가리킴 |
| QUDT Schema | QUDT.org | qudt: 센싱값 단위(IRI)·단위 코드(UCUM) | IRI로 가리킴 |
| QUDT Units Vocabulary | QUDT.org | unit: `ValueUnit`의 값(4.7) / 부속서 A·B·C에서 사용 | IRI로 가리킴 |
| DCMI Metadata Terms | DCMI | dct: 수조·디바이스 식별자·이름, 설치 일시 | IRI로 가리킴 |
| PROV-O: The PROV Ontology | W3C | prov: 부속서 D에서 사용 | IRI로 가리킴 |
| SKOS Simple Knowledge Organization System | W3C | skos: 부속서 C에서 사용 | IRI로 가리킴 |
| Shapes Constraint Language (SHACL) | W3C | sh: 값 검증 언어 — 부속서 B | 검증 언어 규격 |
| FOAF Vocabulary | FOAF Project | foaf: 부속서 D에서 사용 | IRI로 가리킴 |
| XML Schema Part 2: Datatypes | W3C | xsd: 데이터 유형(리터럴) | IRI로 가리킴 |

> JSON-LD 1.1과 RDF 1.1 Turtle은 기계가독 부속서를 기록하는 직렬화 규격이고, SHACL은 부속서 B의 형상을 해석하는 검증 언어 규격이다. 부속서가 그 규칙대로 읽혀야 성립하므로 규범적으로 의존하며(작성지침 6.5.3 셋째 문단), 규격의 본문은 옮겨 적지 아니한다.
>
> 모든 외부 어휘는 그 표준이 정의한 용어·클래스·속성·데이터 타입을 **IRI로 가리키기만** 하고 정의문을 옮겨 적지 아니한다. 따라서 작성지침 6.5.3 단서에 따라 직접 인용에 해당하지 아니하며, ISO/IEC 표준도 같은 방식으로 등재한다. 각 요소의 정의는 4절에서 **이 표준의 말로** 쓴다.

## 3. 용어, 정의 및 약어

원 표준의 용어·정의를 계승한다(원 표준 3절 참조). AI-Ready 개정으로 다음 용어를 추가한다.

| 용어 | 정의 |
|---|---|
| 전역 어휘 식별자(IRI) | 요소의 의미를 전 세계적으로 유일하게 가리키는 식별자. 이 표준은 각 요소를 하나의 IRI에 매핑한다. |
| @context | JSON 키를 IRI에 연결하는 JSON-LD 규범 매핑 파일. 부속서 A로 배포한다. |
| 프로파일 | 데이터의 성격에 따른 AI-Ready 적용 유형(① 지식정보 / ② 자기기술형 레코드 / ③ AI 데이터세트 / ④ 품질 지표). |
| 기계가독 산출물 | 데이터의 구조·의미를 정의하여 기계가 직접 처리할 수 있는 형식으로 제공하는 표준의 규범 내용(운영요령 제2조제1항제8호). 이 표준에서는 부속서로 제공한다. |
| 병행형 · 참조형 | 기계가독 산출물을 부속서에 전문 수록하고 파일로도 제공하는 형태(병행형)와, 부속서에 규범적 참조 명세를 두고 실물을 외부 저장소에 두는 형태(참조형). 작성지침 6.6. |

## 4. 데이터 요소 정의 (요소 정의표)

이 절이 AI-Ready 개정의 핵심이며, 모든 기계가독 부속서가 파생되는 원천이다. 원 표준 7절의 세 표 — <표 7-1> 수조 정보(8) · <표 7-2> 센싱 디바이스 정보(17) · <표 7-3> 센싱값 및 센서 상태 정보(6) — 는 요소 항목이 31개다. 이 표준은 여러 표에 되풀이되는 같은 이름의 항목(`SectionID` 3회 · `DeviceID` 2회)을 하나로 묶어 **객체 3개와 요소 28개**로 규정하고, 원 표준의 항목을 빠짐없이 대응시켰다(<표 4-1>의 '원 표준 근거'). 여기에 AI-Ready 개정으로 `ValueUnitCode` 1개를 신설하여 요소는 모두 29개다. 원 표준 <표 6-1>(센서 종류별 측정 범위·단위·타입)은 4.6과 4.7에 옮겼다.

컬럼이 14개로 많으므로 <표 6-5>의 허용에 따라 표를 셋으로 나누었다 — <표 4-1>은 요소의 의미(요소 이름·표시명·정의·기본값·예시), <표 4-2>는 값의 형식(데이터 유형·값 영역·다중성·필수 여부·단위), <표 4-3>은 어휘 바인딩(출처·버전·전역 어휘 식별자·비고)이다. 세 표는 요소 이름으로 이어진다.

> **작성 원칙.** 정의는 원 표준 <표 7-1>~<표 7-3>의 '정의/의미'를 이 표준의 말로 계승한다. 원 표준에는 활용 예시가 없으므로, 예시는 원 표준의 코드표·형식과 부속서 D의 예시 값으로 작성했다. 필수 여부와 다중성은 원 표준의 '지원' 열을 그대로 옮겼다 — M(1)은 필수·1, O(0-1)은 선택·0..1이다. 데이터 유형 컬럼에는 원 표준의 XML Schema 타입을 함께 적었다. 객체 기호는 S 수조 · D 디바이스 · O 관측이다.

> **객체별로 뜻이 다른 같은 이름.** 원 표준은 `SectionID`를 수조 정보에서는 수조 자신의 식별자로, 디바이스 정보·관측에서는 소속 수조의 식별자로 쓴다. `DeviceID`도 같다. 원 표준의 키 이름을 바꾸지 않기 위해 부속서 A는 JSON-LD 1.1의 객체별 범위(type-scoped context)로 두 뜻을 구분한다. 따라서 이 표준을 따르는 JSON-LD 레코드는 `@type`(`Section`·`Device`·`Observation`)을 적어야 한다.

### 4.1 객체(클래스)

요소가 소속되는 객체다. 객체는 값을 갖지 않으므로 다중성·필수 여부는 해당 없음이다.

| 객체 이름 | 표시명 | 정의 | 원 표준 근거 | 출처 | 전역 어휘 식별자(IRI) |
|---|---|---|---|---|---|
| `Section` (S) | 수조 | 유수식 스마트 수산양식장에서 어종을 사육하는 수조. 수조에 속한 센서들을 식별하기 위해 각 수조를 먼저 식별한다. | <표 7-1> 수조 정보 데이터 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#WaterTank`) |
| `Device` (D) | 디바이스(센싱 디바이스) | 수조 또는 그 주변에 실장되어 <표 6-1>의 센서 종류별로 센싱하는 디바이스. 디바이스 속성 정보(분류·종류·모델·센싱 주기·단위·설치 정보·상태)를 가진다. | <표 7-2> 센싱 디바이스 정보 데이터 | Semantic Sensor Network (SOSA/SSN) | `http://www.w3.org/ns/sosa/Sensor` |
| `Observation` (O) | 관측(센싱값 및 센서 상태) | 디바이스가 측정한 센싱값 1건과 그 시점의 센서 값 수준·센서 상태. | <표 7-3> 센싱값 및 센서 상태 정보 데이터 | Semantic Sensor Network (SOSA/SSN) | `http://www.w3.org/ns/sosa/Observation` |

### 4.2 요소 — 정의 <표 4-1>

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `SectionID` | 수조 식별자 | 수조를 구분하는 식별자. 수조 정보에서는 그 수조 자신의 식별자이며, 데이터의 수명주기 동안 변경되어서는 안 된다. 디바이스 정보와 관측에서는 그 디바이스가 속한 수조(<표 7-1>)의 식별자를 가리킨다. | 해당 없음 | TANK-01 | <표 7-1> · <표 7-2> · <표 7-3> SectionID |
| `SectionName` | 수조명 | 수조의 이름. 사용자가 직관적으로 장치를 식별할 수 있는 이름이다. | 해당 없음 | 1번 넙치 수조 | <표 7-1> SectionName |
| `FishType` | 어종 | 수조 내에서 사육 중인 어종. | 해당 없음 | 넙치 | <표 7-1> FishType |
| `FishNum` | 사육수량 | 수조 내에서 사육 중인 어종의 사육수량. 마리 수로 나타낸다. | 해당 없음 | 1200 | <표 7-1> FishNum |
| `FishAge` | 사육연령 | 수조 내에서 사육 중인 어종의 사육연령. 년, 월 또는 일로 나타낸다. | 해당 없음 | 8 (월로 나타낸 경우) | <표 7-1> FishAge |
| `Area` | 사육면적 | 사육 중인 수조의 사육면적. m²로 나타낸다. | 해당 없음 | 25.0 | <표 7-1> Area |
| `Density` | 사육밀도 | 사육 중인 수조의 사육밀도. 단위 면적 또는 단위 용적 중에 사육하고 있는 사육생물의 밀도(원 표준 3.17)이며 kg/m³로 나타낸다. | 해당 없음 | 18.5 | <표 7-1> Density |
| `WaterTankType` | 수조 형태 | 사육 중인 수조의 형태. 코드 값으로 적는다(4.5). | 해당 없음 | 0x01 (원형) | <표 7-1> WaterTankType |
| `DeviceID` | 디바이스 식별자 | 디바이스를 구분하는 식별자. 데이터의 수명주기 동안 변경되어서는 안 된다. 관측에서는 그 센싱값을 측정한 디바이스(<표 7-2>)의 식별자를 가리킨다. | 해당 없음 | DEV-PH-01 | <표 7-2> · <표 7-3> DeviceID |
| `Class` | 디바이스 분류 | 디바이스의 대분류(센서·구동기·그 외 기타). 코드 값으로 적는다(4.5). | 해당 없음 | 0x01 (센서) | <표 7-2> Class |
| `Type` | 센서 종류 | 디바이스 대분류 내의 세부 종류. 센서 종류는 <표 6-1>의 11종이며 여러 장치가 같은 종류로 설정될 수 있다. 코드 값으로 적는다(4.5). | 해당 없음 | 2 (0x02, 수소 이온 농도 센서) | <표 7-2> Type |
| `DeviceName` | 디바이스 이름 | 디바이스 이름. 사용자가 직관적으로 장치를 식별할 수 있는 이름이다. | 해당 없음 | 1번 수조 pH 센서 | <표 7-2> DeviceName |
| `ModelName` | 모델명 | 디바이스 모델명. 제어 기능 모듈의 UI에 단순 표출하기 위한 필드로 한글 기입이 가능하며, 여러 장치가 같은 모델명으로 설정될 수 있다. | 해당 없음 | 수질 pH 센서 S-100 | <표 7-2> ModelName |
| `ModelNum` | 모델 번호 | 디바이스 모델 번호. 제조사가 자체 관리하는 해당 제품의 모델번호를 영문과 숫자를 조합한 문자열로 적는다. | 해당 없음 | S100PH | <표 7-2> ModelNum |
| `ManufName` | 제조사 이름 | 디바이스 제조사 이름. 사용자가 제조사를 쉽게 구분할 수 있는 이름이다. | 해당 없음 | OO계측 | <표 7-2> ManufName |
| `ReptIntrv` | 센싱 주기 | 센싱값의 주기. 분 단위로 적는다. | 해당 없음 | 10 | <표 7-2> ReptIntrv |
| `ValueUnit` | 센싱값 단위 | 센싱값의 단위. 디폴트는 표준에서 정한 단위이며, 디폴트를 선택하면 디바이스 종류별로 <표 6-1>에서 정한 단위를 쓴다. | <표 6-1>의 센서 종류별 단위 | `http://qudt.org/vocab/unit/PH` (코드 0x02, pH) | <표 7-2> ValueUnit |
| `ValueUnitCode` | 센싱값 단위 코드(UCUM) | 센싱값 단위의 UCUM 코드. @context를 해석하지 않는 소비자(센서 게이트웨이·기존 계측 시스템)가 단위를 읽을 수 있게 `ValueUnit`과 함께 적는다. | 해당 없음 | [pH] | 원 표준에 없음 — AI-Ready 개정으로 신설(부속서 C) |
| `ValueType` | 센싱값 타입 | 센싱값의 타입(integer·float). 코드 값으로 적는다(4.5). | 2 (0x02, float) | 2 (0x02, float) | <표 7-2> ValueType |
| `InstallTime` | 설치 일시 | 디바이스의 설치 일시. CCYY-MM-DDThh:mm:ss.sss 형식으로 적는다(원 표준 <표 5-1>). | 해당 없음 | 2024-01-01T09:00:00 | <표 7-2> InstallTime |
| `LocX` | 설치 위치 x 좌표(위도) | 디바이스가 설치된 장소의 x 좌표(위도). | 해당 없음 | 35 | <표 7-2> LocX |
| `LocY` | 설치 위치 y 좌표(경도) | 디바이스가 설치된 장소의 y 좌표(경도). | 해당 없음 | 129 | <표 7-2> LocY |
| `InstallName` | 설치 위치 이름 | 디바이스 설치 위치의 이름. | 해당 없음 | A동 1번 수조 배수구 | <표 7-2> InstallName |
| `InstallStatus` | 설치 상태 | 디바이스의 설치 상태(설치 전·설치 완료·준비 완료·삭제). 코드 값으로 적는다(4.5). | 해당 없음 | 0x02 (Installed, 설치 완료 상태) | <표 7-2> InstallStatus |
| `DevOperStatus` | 운용 상태 | 디바이스의 운용 상태(장비 discovery 전·연동준비 완료). 코드 값으로 적는다(4.5). | 해당 없음 | 0x02 (장비 discovery 완료 및 연동준비 완료) | <표 7-2> DevOperStatus |
| `SensingTime` | 센싱 시각 | 디바이스를 등록하여 디바이스 데이터(센싱값)가 생성된 시간. 데이터의 수명주기 동안 변경되어서는 안 된다. | 해당 없음 | 2024-01-31T13:20:00.5 | <표 7-3> SensingTime |
| `Value` | 센싱값 | 센서 종류에 해당하는 센싱값. 데이터 타입은 디바이스의 `ValueType`을, 값 범위와 단위는 <표 6-1>의 센서 종류별 범위와 디바이스의 `ValueUnit`을 따른다. float로 표현하는 경우 4바이트 IEEE 754 단정밀도를 따른다. | 해당 없음 | 7.8 (pH 센서) | <표 7-3> Value |
| `ValueState` | 센서 값 수준 | 센싱값이 <표 6-1>의 센서 값 범위에 비추어 어느 수준(최소값 미만·범위 안·최대값 초과)인지. 코드 값으로 적는다(4.5). | 해당 없음 | 2 (0x02, normal) | <표 7-3> ValueState |
| `Status` | 센서 상태 | 센서의 상태(정상 및 고장 여부 등). 코드 값으로 적으며, 0x0A~0x15는 제조사가 정의하는 에러코드다(4.5). | 해당 없음 | 0x02 (정상) | <표 7-3> Status |

### 4.3 요소 — 값의 형식 <표 4-2>

| 요소 이름 | 표시명 | 데이터 유형 (원 표준 타입) | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `SectionID` | 수조 식별자 | 식별자(문자열) (xs:ID) | 제한 없음 | S 1 · D 1 · O 1 | S 필수 · D 필수 · O 필수 | 해당 없음 |
| `SectionName` | 수조명 | 문자열 (xs:string) | 제한 없음 | 0..1 | S 선택 | 해당 없음 |
| `FishType` | 어종 | 문자열 (xs:string) | 제한 없음 | 1 | S 필수 | 해당 없음 |
| `FishNum` | 사육수량 | 정수 (xs:integer) | 0 이상 | 1 | S 필수 | 마리 |
| `FishAge` | 사육연령 | 정수 (xs:integer) | 제한 없음 | 1 | S 필수 | 년·월 또는 일 |
| `Area` | 사육면적 | 실수(십진수) (xs:decimal) | 0 이상 | 1 | S 필수 | m² (`http://qudt.org/vocab/unit/M2`) |
| `Density` | 사육밀도 | 실수(십진수) (xs:decimal) | 0 이상 | 1 | S 필수 | kg/m³ (`http://qudt.org/vocab/unit/KiloGM-PER-M3`) |
| `WaterTankType` | 수조 형태 | 코드(문자열) (xs:NMTOKEN) | 0x01 원형 · 0x02 사각 · 0x03 팔각 · 0x04 그 외 기타 | 0..1 | S 선택 | 해당 없음 |
| `DeviceID` | 디바이스 식별자 | 식별자(문자열) (xs:ID) | 제한 없음 | D 1 · O 1 | D 필수 · O 필수 | 해당 없음 |
| `Class` | 디바이스 분류 | 코드(문자열) (xs:NMTOKEN) | 0x01 센서 · 0x02 구동기 · 0x03 그 외 기타 | 1 | D 필수 | 해당 없음 |
| `Type` | 센서 종류 | 코드(정수) (xs:short) | 코드 11개(4.5) | 1 | D 필수 | 해당 없음 |
| `DeviceName` | 디바이스 이름 | 문자열 (xs:string) | 제한 없음 | 0..1 | D 선택 | 해당 없음 |
| `ModelName` | 모델명 | 문자열 (xs:string) | 제한 없음 | 0..1 | D 선택 | 해당 없음 |
| `ModelNum` | 모델 번호 | 문자열 (xs:string) | 제한 없음 | 0..1 | D 선택 | 해당 없음 |
| `ManufName` | 제조사 이름 | 문자열 (xs:string) | 제한 없음 | 0..1 | D 선택 | 해당 없음 |
| `ReptIntrv` | 센싱 주기 | 정수(short) (xs:short) | 1 이상 | 1 | D 필수 | 분 (`http://qudt.org/vocab/unit/MIN`) |
| `ValueUnit` | 센싱값 단위 | 식별자(QUDT 단위 IRI) (xs:short) | 4.7의 단위 IRI 13종 | 1 | D 필수 | 해당 없음 |
| `ValueUnitCode` | 센싱값 단위 코드(UCUM) | 문자열(UCUM 코드) ((신설)) | 4.7의 UCUM 코드 | 0..1 | D 조건부 — `ValueUnit`이 NTU가 아니면 필수 | 해당 없음 |
| `ValueType` | 센싱값 타입 | 코드(정수) (xs:short) | 1 integer · 2 float | 1 | D 필수 | 해당 없음 |
| `InstallTime` | 설치 일시 | 날짜시간 (xs:dateTime) | CCYY-MM-DDThh:mm:ss(.sss) | 1 | D 필수 | 해당 없음 |
| `LocX` | 설치 위치 x 좌표(위도) | 정수 (xs:integer) | 제한 없음 | 1 | D 필수 | 해당 없음 |
| `LocY` | 설치 위치 y 좌표(경도) | 정수 (xs:integer) | 제한 없음 | 1 | D 필수 | 해당 없음 |
| `InstallName` | 설치 위치 이름 | 문자열 (xs:string) | 제한 없음 | 0..1 | D 선택 | 해당 없음 |
| `InstallStatus` | 설치 상태 | 코드(문자열) (xs:NMTOKEN) | 0x01 Empty(설치 전 상태) · 0x02 Installed(설치 완료 상태) · 0x03 Ready(준비 완료 상태) · 0x04 Removed(삭제 상태) | 1 | D 필수 | 해당 없음 |
| `DevOperStatus` | 운용 상태 | 코드(문자열) (xs:NMTOKEN) | 0x01 OFF, 장비 discovery 전 · 0x02 장비 discovery 완료 및 연동준비 완료 | 1 | D 필수 | 해당 없음 |
| `SensingTime` | 센싱 시각 | 날짜시간 (xs:dateTime) | CCYY-MM-DDThh:mm:ss(.sss) | 1 | O 필수 | 해당 없음 |
| `Value` | 센싱값 | 정수 또는 실수 (타입에 따라 적용됨) | 센서 종류·단위별 범위(4.6, <표 6-1>) | 1 | O 필수 | 디바이스의 `ValueUnit` |
| `ValueState` | 센서 값 수준 | 코드(정수) (xs:short) | 1 low (< 최소값) · 2 normal (최소~최대) · 3 high (> 최대값) | 0..1 | O 선택 | 해당 없음 |
| `Status` | 센서 상태 | 코드(문자열) (xs:NMTOKEN) | 코드 21개(4.5) | 1 | O 필수 | 해당 없음 |

### 4.4 요소 — 어휘 바인딩 <표 4-3>

전역 어휘 식별자(IRI) 컬럼은 에디터가 선언서 2의 어휘 범위 안에서 작성했다. 기존 어휘에 대응 용어가 없는 요소는 '자체 정의'로 적고 비고에 이 표준의 네임스페이스(`https://std.tta.or.kr/ns/koai#`)의 IRI를 밝힌다. 직렬화 키(@context의 키)는 요소 이름과 같다.

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `SectionID` | DCMI Metadata Terms / 이 표준 | 이번 AI-Ready 개정판 | S: `http://purl.org/dc/terms/identifier` · DO: 자체 정의 | 객체마다 IRI가 다르다 — 수조: dct:identifier(자신의 식별자), 디바이스·관측: `https://std.tta.or.kr/ns/koai#sectionRef`(소속 수조 참조). @context의 객체별 범위(type-scoped context)로 구분하므로 레코드에 `@type`이 있어야 한다 |
| `SectionName` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/title` | 해당 없음 |
| `FishType` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#fishType` |
| `FishNum` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#fishCount` |
| `FishAge` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#fishAge`. 원 표준은 년·월·일 중 어느 단위를 썼는지 적는 방법을 정하지 않았다(아래 검토 사항) |
| `Area` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#rearingArea` |
| `Density` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#rearingDensity` |
| `WaterTankType` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#waterTankType` |
| `DeviceID` | DCMI Metadata Terms / 이 표준 | 이번 AI-Ready 개정판 | D: `http://purl.org/dc/terms/identifier` · O: 자체 정의 | 객체마다 IRI가 다르다 — 디바이스: dct:identifier(자신의 식별자), 관측: `https://std.tta.or.kr/ns/koai#deviceRef`(측정 디바이스 참조) |
| `Class` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#deviceClass` |
| `Type` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#sensorType`. 원 표준 타입 xs:short에 따라 정수로 적는다 |
| `DeviceName` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/title` | 해당 없음 |
| `ModelName` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#modelName` |
| `ModelNum` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#modelNumber` |
| `ManufName` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#manufacturer` |
| `ReptIntrv` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#reportInterval` |
| `ValueUnit` | QUDT Schema | 이번 AI-Ready 개정판 | `http://qudt.org/schema/qudt/unit` | 원 표준의 코드 값(0x01~0x0E)을 QUDT 단위 IRI로 적는다. 코드↔IRI 대응은 4.7·부속서 C. 바이너리 인코딩은 원 표준의 코드 값을 그대로 쓴다 |
| `ValueUnitCode` | QUDT Schema | 이번 AI-Ready 개정판 | `http://qudt.org/schema/qudt/ucumCode` | 리터럴 유형 qudt:UCUMcs. UCUM에 정의가 없는 NTU는 적지 않는다 |
| `ValueType` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#valueType`. 원 표준 타입 xs:short에 따라 정수로 적는다 |
| `InstallTime` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/created` | 해당 없음 |
| `LocX` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#locX`. 원 표준이 정수로 정의하여 그대로 따른다(아래 검토 사항) |
| `LocY` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#locY`. 원 표준이 정수로 정의하여 그대로 따른다(아래 검토 사항) |
| `InstallName` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#installLocationName` |
| `InstallStatus` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#installStatus` |
| `DevOperStatus` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#operationStatus` |
| `SensingTime` | Semantic Sensor Network (SOSA/SSN) | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/sosa/resultTime` | 해당 없음 |
| `Value` | Semantic Sensor Network (SOSA/SSN) | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/sosa/hasSimpleResult` | 값 범위는 4.6(<표 6-1>). 부속서 B가 디바이스 정보와 대조하여 검증한다 |
| `ValueState` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#validityLevel`. 원 표준 타입 xs:short에 따라 정수로 적는다 |
| `Status` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#sensorStatus` |

### 4.5 코드·열거값

코드 유형 요소의 허용값이다. 원 표준의 코드표를 그대로 계승한다. 원 표준 타입이 xs:NMTOKEN인 요소는 코드 값 문자열(예: `0x01`)을, xs:short인 요소는 그 정수 값(예: 0x0A → 10)을 데이터 값으로 적는다. 부속서 B의 SHACL 형상에서 `sh:in`으로 검증한다. `ValueUnit`의 코드는 4.7에 둔다.

| 요소 | 원 표준 코드 값 | 데이터 값 | 의미 (원 표준 표기) |
|---|---|---|---|
| `WaterTankType` | 0x01 | `0x01` | 원형 |
| `WaterTankType` | 0x02 | `0x02` | 사각 |
| `WaterTankType` | 0x03 | `0x03` | 팔각 |
| `WaterTankType` | 0x04 | `0x04` | 그 외 기타 |
| `Class` | 0x01 | `0x01` | 센서 |
| `Class` | 0x02 | `0x02` | 구동기 |
| `Class` | 0x03 | `0x03` | 그 외 기타 |
| `Type` | 0x01 | `1` | 유량 센서 |
| `Type` | 0x02 | `2` | 수소 이온 농도 센서 |
| `Type` | 0x03 | `3` | 수온 센서 |
| `Type` | 0x04 | `4` | 용존 이산화탄소 센서 |
| `Type` | 0x05 | `5` | 용존 산소 센서 |
| `Type` | 0x06 | `6` | 염도 센서 |
| `Type` | 0x07 | `7` | 산화 환원 전위 센서 |
| `Type` | 0x08 | `8` | 전도도 센서 |
| `Type` | 0x09 | `9` | 탁도 센서 |
| `Type` | 0x0A | `10` | 부유물 센서 |
| `Type` | 0x0B | `11` | 수위 센서 |
| `ValueType` | 0x01 | `1` | integer |
| `ValueType` | 0x02 | `2` | float |
| `InstallStatus` | 0x01 | `0x01` | Empty(설치 전 상태) |
| `InstallStatus` | 0x02 | `0x02` | Installed(설치 완료 상태) |
| `InstallStatus` | 0x03 | `0x03` | Ready(준비 완료 상태) |
| `InstallStatus` | 0x04 | `0x04` | Removed(삭제 상태) |
| `DevOperStatus` | 0x01 | `0x01` | OFF, 장비 discovery 전 |
| `DevOperStatus` | 0x02 | `0x02` | 장비 discovery 완료 및 연동준비 완료 |
| `ValueState` | 0x01 | `1` | low (< 최소값) |
| `ValueState` | 0x02 | `2` | normal (최소~최대) |
| `ValueState` | 0x03 | `3` | high (> 최대값) |
| `Status` | 0x01 | `0x01` | 준비 |
| `Status` | 0x02 | `0x02` | 정상 |
| `Status` | 0x03 | `0x03` | 동작 전압 이상 |
| `Status` | 0x04 | `0x04` | 동작 전류 이상 |
| `Status` | 0x05 | `0x05` | 동작 온도 이상 |
| `Status` | 0x06 | `0x06` | 센서 및 소모품 교체 요망 |
| `Status` | 0x07 | `0x07` | 센서 교정 요망 |
| `Status` | 0x08 | `0x08` | 센서 점검 필요 |
| `Status` | 0x09 | `0x09` | 그 외 오작동 원인 |
| `Status` | 0x0A~0x15 | `0x0A` ~ `0x15` (12개) | 제조사 정의 에러코드 |

### 4.6 형상 전체에 걸리는 값 제약 — 센서 종류별 측정 범위

원 표준 <표 6-1>을 옮긴 것이다. 센서 종류에 따라 허용 단위가 하나 이상이고, 단위마다 측정 범위가 다르다. 디바이스의 `Type`·`ValueUnit`·`ValueType` 조합은 부속서 B의 디바이스 형상이 `sh:or`로, 관측의 `Value`는 측정한 디바이스(`DeviceID`)의 센서 종류·단위·값 타입과 대조하여 부속서 B의 SPARQL 제약(`sh:sparql`)으로 검증한다. 관측 검증은 해당 디바이스 정보를 함께 담은 데이터에서 수행한다.

| 센서 종류 (`Type`) | 데이터 측정 범위 | 데이터 단위 (`ValueUnit`) | 데이터 타입 (`ValueType`) |
|---|---|---|---|
| 유량 센서 (1) | 2~3600 L/min | L/min | xs:integer (1) |
| 수소 이온 농도 센서 (2) | 0~14 pH | pH | xs:float (2) |
| 수온 센서 (3) | 0~50 ℃ | ℃ | xs:float (2) |
| 용존 이산화탄소 센서 (4) | 0~20 mg/L / 0~20 ppm / 0~200 % | mg/L, ppm, % | xs:float (2) |
| 용존 산소 센서 (5) | 0~50 mg/L / 0~200 % | mg/L, % | xs:float (2) |
| 염도 센서 (6) | 5~60 g/kg / 0~50 ppt / 0~50000 ppm | g/kg, ppt, ppm | xs:float (2) |
| 산화 환원 전위 센서 (7) | -1000~1400 mV | mV | xs:float (2) |
| 전도도 센서 (8) | 0~200 μS/cm | μS/cm | xs:float (2) |
| 탁도 센서 (9) | 0~4000 NTU / 0~4500 mg/L | NTU, mg/L | xs:float (2) |
| 부유물 센서 (10) | 0 mg/L ~ 50 g/L (mg/L로 0~50000, g/L로 0~50) | mg/L, g/L | xs:float (2) |
| 수위 센서 (11) | 1~20 m | m | xs:float (2) |

| 적용 대상 | 값 범위 · 유효 조건 |
|---|---|
| D의 `ValueUnit`·`ValueUnitCode` | `ValueUnitCode`는 `ValueUnit`에 대응하는 UCUM 코드(4.7)여야 하며, NTU에는 적지 않는다(sh:or) |
| O의 `Value`·`ValueType` | 디바이스의 `ValueType`이 1(integer)이면 정수, 2(float)이면 수 값이어야 한다(sh:sparql) |

### 4.7 단위

원 표준 <표 7-2> `ValueUnit`의 코드 값을 QUDT 단위 IRI(규범)와 UCUM 코드(비-RDF 소비자용)에 결합한다(작성지침 부속서 B.4). 부속서 C에 같은 내용을 기계가독 형식으로 둔다. UCUM 코드는 QUDT 공식 어휘의 `qudt:ucumCode` 값이다.

| 원 표준 코드 값 | 표기 | QUDT 단위 IRI | UCUM 코드 | 쓰이는 센서 (<표 6-1>) |
|---|---|---|---|---|
| 0x01 | L/min | `http://qudt.org/vocab/unit/L-PER-MIN` | L.min-1 | 유량 |
| 0x02 | pH | `http://qudt.org/vocab/unit/PH` | [pH] | 수소 이온 농도 |
| 0x03 | ℃ | `http://qudt.org/vocab/unit/DEG_C` | Cel | 수온 |
| 0x04 | mg/L | `http://qudt.org/vocab/unit/MilliGM-PER-L` | mg.L-1 | 용존 이산화탄소, 용존 산소, 탁도, 부유물 |
| 0x05 | g/L | `http://qudt.org/vocab/unit/GM-PER-L` | g.L-1 | 부유물 |
| 0x06 | ppm | `http://qudt.org/vocab/unit/PPM` | [ppm] | 용존 이산화탄소, 염도 |
| 0x07 | ppt | `http://qudt.org/vocab/unit/PPTH` | [ppth] | 염도 |
| 0x08 | mV | `http://qudt.org/vocab/unit/MilliV` | mV | 산화 환원 전위 |
| 0x09 | μS/cm | `http://qudt.org/vocab/unit/MicroS-PER-CentiM` | uS.cm-1 | 전도도 |
| 0x0A | NTU | `http://qudt.org/vocab/unit/NTU` | — (UCUM 미정의) | 탁도 |
| 0x0B | m/L | 대응 단위 없음 | — | <표 6-1>에 쓰이지 않음 — 원 표준 확인 필요(부록 검토 사항) |
| 0x0C | m | `http://qudt.org/vocab/unit/M` | m | 수위 |
| 0x0D | % | `http://qudt.org/vocab/unit/PERCENT` | % | 용존 이산화탄소, 용존 산소 |
| 0x0E | g/kg | `http://qudt.org/vocab/unit/GM-PER-KiloGM` | g.kg-1 | 염도 |

## 5. 기계가독 산출물 및 부속서

이 표준을 따르는 데이터의 기계가독 표현은 다음 부속서로 제공한다(운영요령 제19조의3, 작성지침 6.6). 요소 정의표는 4절 본문이며 부속서가 아니다. 별표(★)는 이 표준의 기술 대상 프로파일에서 필수 산출물이다.

| 부속서 | 산출물 | 구성요소 | 형태 | 제공 파일 | 필수/권장 |
|---|---|---|---|---|---|
| 부속서 A | JSON-LD @context | ② 신태틱 | 병행형(작성지침 6.6 a) | `부속서/부속서A_TTAK.KO-10.1530_context.jsonld` | ★ 필수 |
| 부속서 B | SHACL 형상(값 제약 검증) | ③ 데이터 모델 | 병행형(작성지침 6.6 a) | `부속서/부속서B_TTAK.KO-10.1530_shapes.ttl` | ★ 필수 |
| 부속서 C | QUDT/UCUM 단위 정의 | ③ 데이터 모델 | 병행형(작성지침 6.6 a) | `부속서/부속서C_TTAK.KO-10.1530_units.ttl` | ★ 필수 |
| 부속서 D | PROV-O 출처 그래프 | ④ 출처/계보 | 병행형(작성지침 6.6 a) | `부속서/부속서D_TTAK.KO-10.1530_prov.ttl` | 권장 |

**형태.** 병행형 부속서는 부속서에 전문을 수록하고 같은 내용을 파일로도 제공한다. **수록본이 정본**이며 파일은 기계가 직접 처리하기 위한 것이다. 어느 형태이든 파일 자체에 이용조건을 표시했다(5.1).

### 5.1 산출물의 이용조건

이 표준이 제공하는 모든 기계가독 산출물의 이용조건은 **CC BY 4.0**(https://creativecommons.org/licenses/by/4.0/)이다. Turtle 파일은 머리말 주석과 `<> dcterms:license` 트리플로, JSON-LD 파일은 최상위 `$comment` 키와 `http://purl.org/dc/terms/license` 키로 파일 안에 표시했다. 이는 **산출물 자체**의 이용조건이며, 이 표준을 따라 쌓이는 데이터의 이용조건(원 표준의 권리 요소)과는 별개다.

### 5.2 부속서 번호

부속서 번호는 작성지침 6.6의 A, B, C 순 부여 원칙에 따른다. 원 표준에 부속서가 있으면 그다음 알파벳부터 부여하며, 이 개정부 초안은 작성 편의상 A부터 적었다. 기계가독 산출물이라 하여 특정 알파벳을 고정하지 아니한다.

## 부속서 A JSON-LD @context

**(본 부속서는 표준 내용의 일부임)**

### A.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ② 신태틱의 증빙이다.

### A.2 설계

4절 요소 정의표의 요소 이름을 키로, 전역 어휘 식별자(IRI)를 값으로 하는 JSON-LD 1.1 @context다. <표 4-3>과 1:1로 대응하며, 자체 정의 요소는 이 표준의 네임스페이스로 전개된다. 원 표준에서 객체마다 뜻이 다른 `SectionID`·`DeviceID`는 클래스 용어 안의 객체별 범위(`@context`)로 매핑한다(4절 머리말). 네임스페이스 접두어는 다음과 같다.

| 접두어 | 네임스페이스 IRI |
|---|---|
| sosa | `http://www.w3.org/ns/sosa/` |
| qudt | `http://qudt.org/schema/qudt/` |
| unit | `http://qudt.org/vocab/unit/` |
| dct | `http://purl.org/dc/terms/` |
| koai | `https://std.tta.or.kr/ns/koai#` |
| xsd | `http://www.w3.org/2001/XMLSchema#` |

### A.3 수록본 (병행형 · 정본)

파일 `부속서/부속서A_TTAK.KO-10.1530_context.jsonld`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
{
  "$comment": "TTAK.KO-10.1530 부속서 A — JSON-LD @context (본 부속서는 표준 내용의 일부임). 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/. 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다(운영요령 제19조의3제2항). 근거: 운영요령 제19조의3제7항, 작성지침 6.6.",
  "http://purl.org/dc/terms/license": { "@id": "https://creativecommons.org/licenses/by/4.0/" },
  "@context": {
    "@version": 1.1,
    "sosa": "http://www.w3.org/ns/sosa/",
    "qudt": "http://qudt.org/schema/qudt/",
    "unit": "http://qudt.org/vocab/unit/",
    "dct": "http://purl.org/dc/terms/",
    "koai": "https://std.tta.or.kr/ns/koai#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",

    "Section": { "@id": "koai:WaterTank", "@context": { "SectionID": "dct:identifier" } },
    "Device": { "@id": "sosa:Sensor", "@context": { "SectionID": "koai:sectionRef", "DeviceID": "dct:identifier" } },
    "Observation": { "@id": "sosa:Observation", "@context": { "SectionID": "koai:sectionRef", "DeviceID": "koai:deviceRef" } },

    "SectionName": "dct:title",
    "FishType": "koai:fishType",
    "FishNum": { "@id": "koai:fishCount", "@type": "xsd:integer" },
    "FishAge": { "@id": "koai:fishAge", "@type": "xsd:integer" },
    "Area": { "@id": "koai:rearingArea", "@type": "xsd:decimal" },
    "Density": { "@id": "koai:rearingDensity", "@type": "xsd:decimal" },
    "WaterTankType": "koai:waterTankType",
    "Class": "koai:deviceClass",
    "Type": { "@id": "koai:sensorType", "@type": "xsd:short" },
    "DeviceName": "dct:title",
    "ModelName": "koai:modelName",
    "ModelNum": "koai:modelNumber",
    "ManufName": "koai:manufacturer",
    "ReptIntrv": { "@id": "koai:reportInterval", "@type": "xsd:short" },
    "ValueUnit": { "@id": "qudt:unit", "@type": "@id" },
    "ValueUnitCode": { "@id": "qudt:ucumCode", "@type": "qudt:UCUMcs" },
    "ValueType": { "@id": "koai:valueType", "@type": "xsd:short" },
    "InstallTime": { "@id": "dct:created", "@type": "xsd:dateTime" },
    "LocX": { "@id": "koai:locX", "@type": "xsd:integer" },
    "LocY": { "@id": "koai:locY", "@type": "xsd:integer" },
    "InstallName": "koai:installLocationName",
    "InstallStatus": "koai:installStatus",
    "DevOperStatus": "koai:operationStatus",
    "SensingTime": { "@id": "sosa:resultTime", "@type": "xsd:dateTime" },
    "Value": "sosa:hasSimpleResult",
    "ValueState": { "@id": "koai:validityLevel", "@type": "xsd:short" },
    "Status": "koai:sensorStatus"
  },
  "_meta": {
    "standard": "TTAK.KO-10.1530",
    "title": "유수식 스마트 수산양식 시스템의 센서 데이터 구조",
    "profile": "② 자기기술형 레코드",
    "note": "SectionID·DeviceID는 객체마다 뜻이 달라 객체별 범위(type-scoped context)로 매핑한다 — 레코드에 @type(Section·Device·Observation)이 있어야 한다. 코드 값은 원 표준 코드표를 따른다(xs:NMTOKEN은 0x01 형식 문자열, xs:short는 정수).",
    "unitNote": "단위는 두 경로로 표기한다. ValueUnit=qudt:unit(QUDT 단위 IRI, 규범) / ValueUnitCode=qudt:ucumCode(UCUM 코드 문자열). 후자는 이 @context를 해석하지 않는 소비자(센서 게이트웨이·기존 계측 시스템)를 위한 것이다. 원 표준 ValueUnit 코드 값(0x01~0x0E)과의 대응은 부속서 C. 탁도(NTU)는 UCUM 미정의로 IRI 경로만 가능."
  }
}
```

### A.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서A_TTAK.KO-10.1530_context.jsonld` |
| 형식 | JSON-LD |
| 무결성 확인 값 | `sha256:07f7b00ecefc923061936787e52cb858afd318003576feef5d71e5786c9963da` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부속서 B SHACL 형상(값 제약 검증)

**(본 부속서는 표준 내용의 일부임)**

### B.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ③ 데이터 모델의 증빙이다.

### B.2 설계

4절 요소 정의표의 필수 여부·다중성·값 영역을 SHACL 형상으로 옮긴 것이다. 필수 여부와 다중성은 `sh:minCount`·`sh:maxCount`로, 값 범위는 `sh:minInclusive`·`sh:maxInclusive`로, 허용값(코드)은 `sh:in`으로, 길이·형식은 `sh:pattern`·`sh:minLength`·`sh:maxLength`로, 단위는 `sh:hasValue` 또는 `sh:in`으로 대응한다. 형상 전체에 걸리는 규칙(4.6)은 `sh:or`로 표현하고, 관측의 센싱값처럼 다른 객체(측정 디바이스)의 값과 대조해야 하는 규칙은 SHACL의 SPARQL 제약(`sh:sparql`)으로 표현한다. 요소 정의표를 고치면 이 형상을 다시 생성한다.

### B.3 수록본 (병행형 · 정본)

파일 `부속서/부속서B_TTAK.KO-10.1530_shapes.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.1530 부속서 B — SHACL 형상(값 제약 검증)  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# SHACL 검증 스키마 — TTAK.KO-10.1530
# 4절 요소 정의표(원천)에서 생성: 객체별 필수 여부 → sh:minCount, 다중성 → sh:maxCount,
# 코드표(4.5) → sh:in, 원 표준 XML Schema 타입 → sh:datatype.
# 센서 종류별 측정 범위(4.6 = 원 표준 <표 6-1>)는 두 단계로 검증한다.
#   ① 디바이스: (센서 종류, 단위, 값 타입) 조합과 (단위, UCUM 코드) 짝 — sh:or
#   ② 관측: 측정 디바이스(DeviceID)의 종류·단위·값 타입과 대조한 센싱값 범위 — sh:sparql
#      (관측 검증은 해당 디바이스 정보를 함께 담은 데이터에서 수행한다)

@prefix dct: <http://purl.org/dc/terms/> .
@prefix koai: <https://std.tta.or.kr/ns/koai#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dct:license <https://creativecommons.org/licenses/by/4.0/> .

koai:Prefixes sh:declare
  [ sh:prefix "dct" ; sh:namespace "http://purl.org/dc/terms/"^^xsd:anyURI ] ,
  [ sh:prefix "koai" ; sh:namespace "https://std.tta.or.kr/ns/koai#"^^xsd:anyURI ] ,
  [ sh:prefix "qudt" ; sh:namespace "http://qudt.org/schema/qudt/"^^xsd:anyURI ] ,
  [ sh:prefix "sosa" ; sh:namespace "http://www.w3.org/ns/sosa/"^^xsd:anyURI ] ,
  [ sh:prefix "unit" ; sh:namespace "http://qudt.org/vocab/unit/"^^xsd:anyURI ] ,
  [ sh:prefix "xsd" ; sh:namespace "http://www.w3.org/2001/XMLSchema#"^^xsd:anyURI ] .

koai:SectionShape a sh:NodeShape ;
  sh:targetClass koai:WaterTank ;
  sh:property [ sh:path dct:identifier ; sh:name "수조 식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:minLength 1 ; sh:message "수조 식별자(dct:identifier): 필수 · 최대 1개 · 문자열" ] ;
  sh:property [ sh:path dct:title ; sh:name "수조명" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "수조명(dct:title): 최대 1개 · 문자열" ] ;
  sh:property [ sh:path koai:fishType ; sh:name "어종" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "어종(koai:fishType): 필수 · 최대 1개 · 문자열" ] ;
  sh:property [ sh:path koai:fishCount ; sh:name "사육수량" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "사육수량(koai:fishCount): 필수 · 최대 1개 · 정수 · 0 이상" ] ;
  sh:property [ sh:path koai:fishAge ; sh:name "사육연령" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:message "사육연령(koai:fishAge): 필수 · 최대 1개 · 정수" ] ;
  sh:property [ sh:path koai:rearingArea ; sh:name "사육면적" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:decimal ; sh:minInclusive 0 ; sh:message "사육면적(koai:rearingArea): 필수 · 최대 1개 · 십진수 · 0 이상" ] ;
  sh:property [ sh:path koai:rearingDensity ; sh:name "사육밀도" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:decimal ; sh:minInclusive 0 ; sh:message "사육밀도(koai:rearingDensity): 필수 · 최대 1개 · 십진수 · 0 이상" ] ;
  sh:property [ sh:path koai:waterTankType ; sh:name "수조 형태" ; sh:maxCount 1 ; sh:in ( "0x01" "0x02" "0x03" "0x04" ) ; sh:message "수조 형태(koai:waterTankType): 최대 1개 · 4.5의 코드 값" ] .

koai:DeviceShape a sh:NodeShape ;
  sh:targetClass sosa:Sensor ;
  sh:property [ sh:path koai:sectionRef ; sh:name "수조 식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:minLength 1 ; sh:message "수조 식별자(koai:sectionRef): 필수 · 최대 1개 · 문자열" ] ;
  sh:property [ sh:path dct:identifier ; sh:name "디바이스 식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:minLength 1 ; sh:message "디바이스 식별자(dct:identifier): 필수 · 최대 1개 · 문자열" ] ;
  sh:property [ sh:path koai:deviceClass ; sh:name "디바이스 분류" ; sh:minCount 1 ; sh:maxCount 1 ; sh:in ( "0x01" "0x02" "0x03" ) ; sh:message "디바이스 분류(koai:deviceClass): 필수 · 최대 1개 · 4.5의 코드 값" ] ;
  sh:property [ sh:path koai:sensorType ; sh:name "센서 종류" ; sh:minCount 1 ; sh:maxCount 1 ; sh:in ( "1"^^xsd:short "2"^^xsd:short "3"^^xsd:short "4"^^xsd:short "5"^^xsd:short "6"^^xsd:short "7"^^xsd:short "8"^^xsd:short "9"^^xsd:short "10"^^xsd:short "11"^^xsd:short ) ; sh:message "센서 종류(koai:sensorType): 필수 · 최대 1개 · 4.5의 코드 값" ] ;
  sh:property [ sh:path dct:title ; sh:name "디바이스 이름" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "디바이스 이름(dct:title): 최대 1개 · 문자열" ] ;
  sh:property [ sh:path koai:modelName ; sh:name "모델명" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "모델명(koai:modelName): 최대 1개 · 문자열" ] ;
  sh:property [ sh:path koai:modelNumber ; sh:name "모델 번호" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "모델 번호(koai:modelNumber): 최대 1개 · 문자열" ] ;
  sh:property [ sh:path koai:manufacturer ; sh:name "제조사 이름" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "제조사 이름(koai:manufacturer): 최대 1개 · 문자열" ] ;
  sh:property [ sh:path koai:reportInterval ; sh:name "센싱 주기" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:short ; sh:minInclusive 1 ; sh:message "센싱 주기(koai:reportInterval): 필수 · 최대 1개 · 정수(short) · 1 이상" ] ;
  sh:property [ sh:path qudt:unit ; sh:name "센싱값 단위" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:in ( unit:L-PER-MIN unit:PH unit:DEG_C unit:MilliGM-PER-L unit:GM-PER-L unit:PPM unit:PPTH unit:MilliV unit:MicroS-PER-CentiM unit:NTU unit:M unit:PERCENT unit:GM-PER-KiloGM ) ; sh:message "센싱값 단위(qudt:unit): 필수 · 최대 1개 · 4.7의 단위 IRI" ] ;
  sh:property [ sh:path qudt:ucumCode ; sh:name "센싱값 단위 코드(UCUM)" ; sh:maxCount 1 ; sh:datatype qudt:UCUMcs ; sh:message "센싱값 단위 코드(UCUM)(qudt:ucumCode): 최대 1개 · UCUM 코드" ] ;
  sh:property [ sh:path koai:valueType ; sh:name "센싱값 타입" ; sh:minCount 1 ; sh:maxCount 1 ; sh:in ( "1"^^xsd:short "2"^^xsd:short ) ; sh:message "센싱값 타입(koai:valueType): 필수 · 최대 1개 · 4.5의 코드 값" ] ;
  sh:property [ sh:path dct:created ; sh:name "설치 일시" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "설치 일시(dct:created): 필수 · 최대 1개 · 날짜시간" ] ;
  sh:property [ sh:path koai:locX ; sh:name "설치 위치 x 좌표(위도)" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:message "설치 위치 x 좌표(위도)(koai:locX): 필수 · 최대 1개 · 정수" ] ;
  sh:property [ sh:path koai:locY ; sh:name "설치 위치 y 좌표(경도)" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:message "설치 위치 y 좌표(경도)(koai:locY): 필수 · 최대 1개 · 정수" ] ;
  sh:property [ sh:path koai:installLocationName ; sh:name "설치 위치 이름" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "설치 위치 이름(koai:installLocationName): 최대 1개 · 문자열" ] ;
  sh:property [ sh:path koai:installStatus ; sh:name "설치 상태" ; sh:minCount 1 ; sh:maxCount 1 ; sh:in ( "0x01" "0x02" "0x03" "0x04" ) ; sh:message "설치 상태(koai:installStatus): 필수 · 최대 1개 · 4.5의 코드 값" ] ;
  sh:property [ sh:path koai:operationStatus ; sh:name "운용 상태" ; sh:minCount 1 ; sh:maxCount 1 ; sh:in ( "0x01" "0x02" ) ; sh:message "운용 상태(koai:operationStatus): 필수 · 최대 1개 · 4.5의 코드 값" ] ;
  sh:or (
    [ sh:property [ sh:path koai:sensorType ; sh:hasValue "1"^^xsd:short ] ; sh:property [ sh:path qudt:unit ; sh:in ( unit:L-PER-MIN ) ] ; sh:property [ sh:path koai:valueType ; sh:hasValue "1"^^xsd:short ] ]  # 유량 센서
    [ sh:property [ sh:path koai:sensorType ; sh:hasValue "2"^^xsd:short ] ; sh:property [ sh:path qudt:unit ; sh:in ( unit:PH ) ] ; sh:property [ sh:path koai:valueType ; sh:hasValue "2"^^xsd:short ] ]  # 수소 이온 농도 센서
    [ sh:property [ sh:path koai:sensorType ; sh:hasValue "3"^^xsd:short ] ; sh:property [ sh:path qudt:unit ; sh:in ( unit:DEG_C ) ] ; sh:property [ sh:path koai:valueType ; sh:hasValue "2"^^xsd:short ] ]  # 수온 센서
    [ sh:property [ sh:path koai:sensorType ; sh:hasValue "4"^^xsd:short ] ; sh:property [ sh:path qudt:unit ; sh:in ( unit:MilliGM-PER-L unit:PPM unit:PERCENT ) ] ; sh:property [ sh:path koai:valueType ; sh:hasValue "2"^^xsd:short ] ]  # 용존 이산화탄소 센서
    [ sh:property [ sh:path koai:sensorType ; sh:hasValue "5"^^xsd:short ] ; sh:property [ sh:path qudt:unit ; sh:in ( unit:MilliGM-PER-L unit:PERCENT ) ] ; sh:property [ sh:path koai:valueType ; sh:hasValue "2"^^xsd:short ] ]  # 용존 산소 센서
    [ sh:property [ sh:path koai:sensorType ; sh:hasValue "6"^^xsd:short ] ; sh:property [ sh:path qudt:unit ; sh:in ( unit:GM-PER-KiloGM unit:PPTH unit:PPM ) ] ; sh:property [ sh:path koai:valueType ; sh:hasValue "2"^^xsd:short ] ]  # 염도 센서
    [ sh:property [ sh:path koai:sensorType ; sh:hasValue "7"^^xsd:short ] ; sh:property [ sh:path qudt:unit ; sh:in ( unit:MilliV ) ] ; sh:property [ sh:path koai:valueType ; sh:hasValue "2"^^xsd:short ] ]  # 산화 환원 전위 센서
    [ sh:property [ sh:path koai:sensorType ; sh:hasValue "8"^^xsd:short ] ; sh:property [ sh:path qudt:unit ; sh:in ( unit:MicroS-PER-CentiM ) ] ; sh:property [ sh:path koai:valueType ; sh:hasValue "2"^^xsd:short ] ]  # 전도도 센서
    [ sh:property [ sh:path koai:sensorType ; sh:hasValue "9"^^xsd:short ] ; sh:property [ sh:path qudt:unit ; sh:in ( unit:NTU unit:MilliGM-PER-L ) ] ; sh:property [ sh:path koai:valueType ; sh:hasValue "2"^^xsd:short ] ]  # 탁도 센서
    [ sh:property [ sh:path koai:sensorType ; sh:hasValue "10"^^xsd:short ] ; sh:property [ sh:path qudt:unit ; sh:in ( unit:MilliGM-PER-L unit:GM-PER-L ) ] ; sh:property [ sh:path koai:valueType ; sh:hasValue "2"^^xsd:short ] ]  # 부유물 센서
    [ sh:property [ sh:path koai:sensorType ; sh:hasValue "11"^^xsd:short ] ; sh:property [ sh:path qudt:unit ; sh:in ( unit:M ) ] ; sh:property [ sh:path koai:valueType ; sh:hasValue "2"^^xsd:short ] ]  # 수위 센서
  ) ;
  sh:or (
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:L-PER-MIN ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "L.min-1"^^qudt:UCUMcs ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:PH ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "[pH]"^^qudt:UCUMcs ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:DEG_C ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "Cel"^^qudt:UCUMcs ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:MilliGM-PER-L ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "mg.L-1"^^qudt:UCUMcs ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:GM-PER-L ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "g.L-1"^^qudt:UCUMcs ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:PPM ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "[ppm]"^^qudt:UCUMcs ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:PPTH ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "[ppth]"^^qudt:UCUMcs ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:MilliV ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "mV"^^qudt:UCUMcs ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:MicroS-PER-CentiM ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "uS.cm-1"^^qudt:UCUMcs ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:NTU ] ; sh:property [ sh:path qudt:ucumCode ; sh:maxCount 0 ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:M ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "m"^^qudt:UCUMcs ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:PERCENT ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "%"^^qudt:UCUMcs ] ]
    [ sh:property [ sh:path qudt:unit ; sh:hasValue unit:GM-PER-KiloGM ] ; sh:property [ sh:path qudt:ucumCode ; sh:minCount 1 ; sh:hasValue "g.kg-1"^^qudt:UCUMcs ] ]
  ) ;
  sh:message "디바이스: 센서 종류·단위·값 타입 조합은 4.6(<표 6-1>), 단위와 UCUM 코드 짝은 4.7을 따른다" .

koai:ObservationShape a sh:NodeShape ;
  sh:targetClass sosa:Observation ;
  sh:property [ sh:path koai:sectionRef ; sh:name "수조 식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:minLength 1 ; sh:message "수조 식별자(koai:sectionRef): 필수 · 최대 1개 · 문자열" ] ;
  sh:property [ sh:path koai:deviceRef ; sh:name "디바이스 식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:minLength 1 ; sh:message "디바이스 식별자(koai:deviceRef): 필수 · 최대 1개 · 문자열" ] ;
  sh:property [ sh:path sosa:resultTime ; sh:name "센싱 시각" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "센싱 시각(sosa:resultTime): 필수 · 최대 1개 · 날짜시간" ] ;
  sh:property [ sh:path sosa:hasSimpleResult ; sh:name "센싱값" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "센싱값(sosa:hasSimpleResult): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:validityLevel ; sh:name "센서 값 수준" ; sh:maxCount 1 ; sh:in ( "1"^^xsd:short "2"^^xsd:short "3"^^xsd:short ) ; sh:message "센서 값 수준(koai:validityLevel): 최대 1개 · 4.5의 코드 값" ] ;
  sh:property [ sh:path koai:sensorStatus ; sh:name "센서 상태" ; sh:minCount 1 ; sh:maxCount 1 ; sh:in ( "0x01" "0x02" "0x03" "0x04" "0x05" "0x06" "0x07" "0x08" "0x09" "0x0A" "0x0B" "0x0C" "0x0D" "0x0E" "0x0F" "0x10" "0x11" "0x12" "0x13" "0x14" "0x15" ) ; sh:message "센서 상태(koai:sensorStatus): 필수 · 최대 1개 · 4.5의 코드 값" ] ;
  sh:sparql [
    sh:message "센싱값이 측정 디바이스의 센서 종류·단위별 측정 범위(4.6, <표 6-1>) 또는 값 타입(ValueType)에 맞지 않는다" ;
    sh:prefixes koai:Prefixes ;
    sh:select """
    SELECT $this ?v WHERE {
      $this koai:deviceRef ?id ; sosa:hasSimpleResult ?v .
      ?dev a sosa:Sensor ; dct:identifier ?id ; koai:sensorType ?t ; qudt:unit ?u ; koai:valueType ?vt .
      FILTER ( !isNumeric(?v) || (?vt = 1 && datatype(?v) != xsd:integer) ||
        !( (?t = 1 && ?u = unit:L-PER-MIN && ?v >= 2 && ?v <= 3600)
        || (?t = 2 && ?u = unit:PH && ?v >= 0 && ?v <= 14)
        || (?t = 3 && ?u = unit:DEG_C && ?v >= 0 && ?v <= 50)
        || (?t = 4 && ?u = unit:MilliGM-PER-L && ?v >= 0 && ?v <= 20)
        || (?t = 4 && ?u = unit:PPM && ?v >= 0 && ?v <= 20)
        || (?t = 4 && ?u = unit:PERCENT && ?v >= 0 && ?v <= 200)
        || (?t = 5 && ?u = unit:MilliGM-PER-L && ?v >= 0 && ?v <= 50)
        || (?t = 5 && ?u = unit:PERCENT && ?v >= 0 && ?v <= 200)
        || (?t = 6 && ?u = unit:GM-PER-KiloGM && ?v >= 5 && ?v <= 60)
        || (?t = 6 && ?u = unit:PPTH && ?v >= 0 && ?v <= 50)
        || (?t = 6 && ?u = unit:PPM && ?v >= 0 && ?v <= 50000)
        || (?t = 7 && ?u = unit:MilliV && ?v >= -1000 && ?v <= 1400)
        || (?t = 8 && ?u = unit:MicroS-PER-CentiM && ?v >= 0 && ?v <= 200)
        || (?t = 9 && ?u = unit:NTU && ?v >= 0 && ?v <= 4000)
        || (?t = 9 && ?u = unit:MilliGM-PER-L && ?v >= 0 && ?v <= 4500)
        || (?t = 10 && ?u = unit:MilliGM-PER-L && ?v >= 0 && ?v <= 50000)
        || (?t = 10 && ?u = unit:GM-PER-L && ?v >= 0 && ?v <= 50)
        || (?t = 11 && ?u = unit:M && ?v >= 1 && ?v <= 20) ) )
    }
    """ ] .
```

### B.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서B_TTAK.KO-10.1530_shapes.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:6a3404d56d1f21053a7a09081421045551bce99217afe4340dae0b353c3e51b8` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부속서 C QUDT/UCUM 단위 정의

**(본 부속서는 표준 내용의 일부임)**

### C.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ③ 데이터 모델의 증빙이다.

### C.2 설계

4.7의 단위 결합을 기계가독 형식으로 둔 것이다. 각 단위 개념의 `skos:notation`은 원 표준 `ValueUnit`의 코드 값이다. 각 단위를 `qudt:unit`(QUDT 단위 IRI, 규범)과 `qudt:ucumCode`(UCUM 코드, 비-RDF 소비자용)로 함께 기술하며, UCUM 코드는 QUDT 공식 어휘의 값을 그대로 옮겼다. 원 표준이 단위를 복수 허용하는 요소는 허용 단위를 모두 등재하고, (단위, 범위) 짝의 검증은 SHACL 형상이 `sh:or`로 수행한다.

### C.3 수록본 (병행형 · 정본)

파일 `부속서/부속서C_TTAK.KO-10.1530_units.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.1530 부속서 C — QUDT/UCUM 단위 정의  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# 단위 매핑 부속서 — TTAK.KO-10.1530 (유수식 스마트 수산양식 시스템의 센서 데이터 구조)
# 프로파일 ② 자기기술형 레코드 · AI-Ready 구성요소: 데이터 모델(L2) / 시맨틱(L1)
#
# [해결하는 문제]
#   원 표준의 ValueUnit은 코드 값(0x01~0x0E)으로만 정의되어 기계가 단위를 해석할 수 없다.
#
# [해결 방식 — 두 경로를 함께 둔다]
#   1) RDF/그래프 경로 : qudt:unit 으로 QUDT 단위 IRI를 가리킨다 (규범).
#   2) 비-RDF 경로     : qudt:ucumCode 로 UCUM 코드 문자열을 싣는다.
#   각 단위 개념의 skos:notation 은 원 표준 <표 7-2> ValueUnit의 코드 값이다(바이너리 인코딩용).
#
# [출처] ucumCode 값은 QUDT 공식 vocab(http://qudt.org/vocab/unit/<local>)의 qudt:ucumCode 를 옮긴 것이다.
#        UCUM은 지수 표기를 쓰므로 'mg/L'이 아니라 "mg.L-1" 이다 — 표 6-1의 표시 문자열과 다르다.
#
# [미해결 — 원 표준의 후속 조치 필요]
#   ① 탁도(NTU)는 UCUM에 정의가 없어 QUDT IRI(unit:NTU)만 둔다. UCUM 코드 없음이 정상이다.
#   ② 코드 0x0B 'm/L'은 <표 6-1>의 어느 센서에도 쓰이지 않고 대응하는 QUDT 단위가 없다.
#      원 표준 표기를 4.7에 그대로 기록하되 이 부속서에는 단위 개념을 두지 않는다(원 표준 확인 필요).

@prefix koai: <https://std.tta.or.kr/ns/koai#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix dcterms: <http://purl.org/dc/terms/> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dcterms:license <https://creativecommons.org/licenses/by/4.0/> .

koai:ValueUnitScheme a skos:ConceptScheme ;
  skos:prefLabel "TTAK.KO-10.1530 센서 측정 단위"@ko ;
  rdfs:comment "원 표준 <표 7-2> ValueUnit 코드와 <표 6-1> 센서별 측정 단위를 QUDT 단위 IRI 및 UCUM 코드에 결합한 목록."@ko .

koai:unit-LPerMin a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x01" ; skos:prefLabel "L/min"@ko ;
  rdfs:comment "표 6-1 표기: L/min · 유량 2~3600"@ko ;
  qudt:unit unit:L-PER-MIN ; qudt:ucumCode "L.min-1"^^qudt:UCUMcs .

koai:unit-pH a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x02" ; skos:prefLabel "pH"@ko ;
  rdfs:comment "표 6-1 표기: pH · 수소 이온 농도 0~14"@ko ;
  qudt:unit unit:PH ; qudt:ucumCode "[pH]"^^qudt:UCUMcs .

koai:unit-degC a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x03" ; skos:prefLabel "℃"@ko ;
  rdfs:comment "표 6-1 표기: ℃ · 수온 0~50"@ko ;
  qudt:unit unit:DEG_C ; qudt:ucumCode "Cel"^^qudt:UCUMcs .

koai:unit-mgPerL a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x04" ; skos:prefLabel "mg/L"@ko ;
  rdfs:comment "표 6-1 표기: mg/L · 용존 이산화탄소 0~20, 용존 산소 0~50, 탁도 0~4500, 부유물 0 mg/L~50 g/L"@ko ;
  qudt:unit unit:MilliGM-PER-L ; qudt:ucumCode "mg.L-1"^^qudt:UCUMcs .

koai:unit-gPerL a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x05" ; skos:prefLabel "g/L"@ko ;
  rdfs:comment "표 6-1 표기: g/L · 부유물 0 mg/L~50 g/L"@ko ;
  qudt:unit unit:GM-PER-L ; qudt:ucumCode "g.L-1"^^qudt:UCUMcs .

koai:unit-ppm a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x06" ; skos:prefLabel "ppm"@ko ;
  rdfs:comment "표 6-1 표기: ppm · 용존 이산화탄소 0~20, 염도 0~50000"@ko ;
  qudt:unit unit:PPM ; qudt:ucumCode "[ppm]"^^qudt:UCUMcs .

koai:unit-ppt a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x07" ; skos:prefLabel "ppt"@ko ;
  rdfs:comment "표 6-1 표기: ppt · 염도 0~50"@ko ;
  qudt:unit unit:PPTH ; qudt:ucumCode "[ppth]"^^qudt:UCUMcs .

koai:unit-mV a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x08" ; skos:prefLabel "mV"@ko ;
  rdfs:comment "표 6-1 표기: mV · 산화 환원 전위 -1000~1400"@ko ;
  qudt:unit unit:MilliV ; qudt:ucumCode "mV"^^qudt:UCUMcs .

koai:unit-uSPerCm a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x09" ; skos:prefLabel "μS/cm"@ko ;
  rdfs:comment "표 6-1 표기: μS/cm · 전도도 0~200"@ko ;
  qudt:unit unit:MicroS-PER-CentiM ; qudt:ucumCode "uS.cm-1"^^qudt:UCUMcs .

koai:unit-NTU a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x0A" ; skos:prefLabel "NTU"@ko ;
  rdfs:comment "표 6-1 표기: NTU · 탁도 0~4000. UCUM에 정의가 없어 QUDT IRI만 사용한다."@ko ;
  qudt:unit unit:NTU .

koai:unit-m a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x0C" ; skos:prefLabel "m"@ko ;
  rdfs:comment "표 6-1 표기: m · 수위 1~20"@ko ;
  qudt:unit unit:M ; qudt:ucumCode "m"^^qudt:UCUMcs .

koai:unit-percent a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x0D" ; skos:prefLabel "%"@ko ;
  rdfs:comment "표 6-1 표기: % · 용존 이산화탄소 0~200, 용존 산소 0~200"@ko ;
  qudt:unit unit:PERCENT ; qudt:ucumCode "%"^^qudt:UCUMcs .

koai:unit-gPerKg a skos:Concept ; skos:inScheme koai:ValueUnitScheme ;
  skos:notation "0x0E" ; skos:prefLabel "g/kg"@ko ;
  rdfs:comment "표 6-1 표기: g/kg · 염도 5~60"@ko ;
  qudt:unit unit:GM-PER-KiloGM ; qudt:ucumCode "g.kg-1"^^qudt:UCUMcs .
```

### C.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서C_TTAK.KO-10.1530_units.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:55cceaab8a520bb0cc936377c3b7ce3ac337ff297ce3e008b526012c94150635` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부속서 D PROV-O 출처 그래프

**(본 부속서는 표준 내용의 일부임)**

### D.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ④ 출처/계보의 증빙이다.

### D.2 설계

데이터가 누구에 의해 어떤 활동으로 생성·파생됐는지를 PROV-O의 세 축 — 엔티티(데이터·산출물)·활동(생성·처리)·주체(사람·기관) — 과 계보 관계로 형식화한다. 이 부속서는 그 설계를 따른 **예시 인스턴스**이며, 표의 예시 값(기관·데이터세트 이름)은 표준이 특정 대상을 규정하는 것이 아니다. 요소를 참조할 때는 <표 4-3>의 IRI를 쓴다.

| PROV-O 구조 | 이 표준에서의 대응 | 예시 (부속서 D) |
|---|---|---|
| 엔티티 (prov:Entity) | 데이터셋·파일 등 산출물 | ex:obs-20240131-1320, ex:tank-01 |
| 활동 (prov:Activity) | 데이터 생성·처리 활동 | pH 센서 주기 센싱 |
| 주체 (prov:Agent) | 생성자·발행처·지원기관 | ex:ph-sensor-01, OO계측(주) |
| 계보 관계 | 위 세 축을 잇는 관계 | 생성(wasGeneratedBy) · 귀속(wasAttributedTo) · 연관(wasAssociatedWith) · 사용(used) |

### D.3 수록본 (병행형 · 정본)

파일 `부속서/부속서D_TTAK.KO-10.1530_prov.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.1530 부속서 D — PROV-O 출처 그래프  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# PROV-O 계보 예시 — TTAK.KO-10.1530 (센서 관측 출처, 출처/계보 L2 신설)
# 현재 출처/계보 0(미충족). 관측값이 어느 센서에서·언제 생성됐는지, 센서 제조·설치 이력을 PROV-O로 신설.
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix koai: <https://std.tta.or.kr/ns/koai#> .
@prefix dct:  <http://purl.org/dc/terms/> .
@prefix foaf: <http://xmlns.com/foaf/0.1/> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix ex:   <https://example.org/aqua/> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dct:license <https://creativecommons.org/licenses/by/4.0/> .

ex:obs-20240131-1320 a prov:Entity, sosa:Observation ;
  sosa:observedProperty ex:ph ;
  sosa:hasSimpleResult "7.8"^^xsd:float ;
  sosa:resultTime "2024-01-31T13:20:00"^^xsd:dateTime ;
  prov:wasGeneratedBy ex:sensing-activity ;
  prov:wasAttributedTo ex:ph-sensor-01 .

ex:sensing-activity a prov:Activity ;
  dct:description "pH 센서 주기 센싱" ;
  prov:startedAtTime "2024-01-31T13:20:00"^^xsd:dateTime ;
  prov:used ex:ph-sensor-01 ;
  prov:wasAssociatedWith ex:ph-sensor-01 .

ex:ph-sensor-01 a prov:Agent, sosa:Sensor ;
  dct:identifier "DEV-PH-01" ;
  koai:manufacturer "OO계측" ;
  dct:created "2024-01-01T00:00:00"^^xsd:dateTime ;    # InstallTime → 설치 이력
  prov:wasAttributedTo ex:manufacturer .

ex:manufacturer a prov:Agent, prov:Organization ;
  foaf:name "OO계측(주)" .

ex:tank-01 a prov:Entity, koai:WaterTank ;
  dct:identifier "TANK-01" .
ex:ph-sensor-01 prov:atLocation ex:tank-01 .
```

### D.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서D_TTAK.KO-10.1530_prov.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:d817108776a960b7316a0a402418998a647c82da677b54b643d614930b0ea812` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부록 (자유 작성) 참조구현 안내

이 표준은 참조구현을 공개하지 아니한다. 향후 공개하는 경우 이 부록에 위치·언어·라이선스를 적고, 참조구현은 표준의 일부가 아니며 협회는 그 내용에 대하여 보증하지 아니한다는 문구를 함께 둔다(운영요령 제19조의3제8항).

## 부록 (자유 작성) 원 표준 대비 교정 사항

원 표준의 현행 진단에서 확인된 정합성 결함(6건 — 데이터 타입 오기 2건(xs:short 비트폭·xs:float 정밀도), 단위 어휘 미결합, 코드 유효값 오류, 절 번호·요소명 불일치 등 6건)을 이 개정에서 본문·부속서로 교정했다. 교정 결과는 자가점검표 2부에 적었다.

요소 정의표를 원 표준 <표 6-1>·<표 7-1>~<표 7-3>과 대조하여 다음을 바로잡았다.

| 구분 | 종전 초안 | 교정 |
|---|---|---|
| 요소 범위 | 원 표준 유래 요소 23개(와 신설 `ValueUnitCode`)만 규정하면서 "27개 전체"로 기재. `FishAge`·`WaterTankType`·`Class`·`ModelNum`·`InstallName`이 빠지고, 디바이스·관측의 `SectionID`(소속 수조)와 관측의 `DeviceID`(측정 디바이스)가 없음 | 원 표준 항목 31개를 모두 대응시켜 객체 3개·요소 28개로 규정(신설 `ValueUnitCode` 포함 29개) |
| 필수 여부 | `FishType`·`FishNum`·`Area`·`Density`·`ReptIntrv`·`ValueType`·`InstallTime`·`LocX`·`LocY`·`InstallStatus`·`DevOperStatus`·`Status`를 선택으로 기재, `FishType` 다중성 0..n | 원 표준 '지원' 열대로 M(1)은 필수·1, O(0-1)은 선택·0..1 |
| `ReptIntrv` 단위 | 초(s) | 원 표준대로 분 |
| `LocX`·`LocY` | 문자열, 단위 °, IRI `geo:lat`·`geo:long`(GeoSPARQL에 없는 용어) | 원 표준대로 정수. 자체 정의 `koai:locX`·`koai:locY` |
| `Type` | 관측 대상 10종을 한글 이름으로 나열(부유물 센서 누락), IRI `sosa:observedProperty`에 문자열 값 | 원 표준 센서 종류 코드 11종(0x01~0x0B). 자체 정의 `koai:sensorType` |
| `ValueType` | 문자열, 제한 없음 | 원 표준대로 코드 1(integer)·2(float), 기본값 float |
| 코드 값 | `InstallStatus`의 값 미기재, `DevOperStatus`를 OFF·READY로, `Status`를 한글 이름 9종으로 축약(제조사 정의 에러코드 0x0A~0x15 누락) | 원 표준 코드표 전체를 4.5에 수록하고 코드 값을 데이터 값으로 씀 |
| `Status` IRI | `sosa:hasResultQuality`(W3C SOSA 권고에 없는 용어) | 자체 정의 `koai:sensorStatus` |
| <표 6-1> 측정 범위 | 부유물 센서(0 mg/L~50 g/L) 누락, 단위 g/L 누락 | 11종 전부를 4.6에, 단위 13종을 4.7·부속서 C에 수록 |
| `ValueUnit` 코드 | 코드 값과 단위의 대응을 확정하지 않음 | 원 표준 코드 0x01~0x0E를 QUDT IRI·UCUM에 대응(4.7, 부속서 C `skos:notation`) |
| 범위 검증 방식 | 원 표준에 없는 관측 하위 클래스(`koai:PHObservation` 등)를 대상으로 하고 단위를 관측에 둠 | 원 표준대로 단위·종류는 디바이스에 두고, 관측값은 측정 디바이스와 대조하여 검증(부속서 B `sh:sparql`) |

원 표준을 그대로 따르되 확인이 필요한 사항 — 원 표준 개정 시 검토한다.

| 항목 | 내용 |
|---|---|
| `ValueUnit` 코드 0x0B 'm/L' | <표 6-1>의 어느 센서에도 쓰이지 않고 대응하는 단위가 없다. 4.7에 원 표준 표기대로 기록하고 부속서 C·B에서는 제외했다 |
| `LocX`·`LocY` 정수형 | 위도·경도를 정수(xs:integer)로 정의하여 소수 이하 좌표를 담을 수 없다 |
| `FishAge` 단위 | 년·월·일 중 어느 단위로 적었는지 밝히는 방법이 없다 |
| `ValueUnit` 정의의 참조 | "디바이스 종류별 <표 7-1>에서 정한 단위"는 <표 6-1>을 뜻하는 것으로 보아 4절에 <표 6-1>로 적었다 |
