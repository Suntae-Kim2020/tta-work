# TTAK.KO-10.1510 AI-Ready 개정 표준초안(개정부) — 디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델
정보통신단체표준(국문표준) · TTAK.KO-10.1510 · 제정 2024.12.06 · AI-Ready 개정 제안 · 소관 PG409 (공간정보) · 에디터 건국대학교 산학협력단

> 이 초안은 **AI-Ready 개정부 중심**으로 작성되었다. 원 표준의 도메인 본문(적용범위·용어·요소 상세)은 원 표준을 계승·참조하고, AI-Ready 개정으로 새로 추가·강화되는 부분 — 인용 표준 보강(2절), 요소 정의표의 정의·전역 어휘 식별자(4절), 기계가독 부속서(5절·부속서), 참조구현 안내(부록) — 을 실제로 채웠다. 절 번호와 양식은 「정보통신단체표준 작성지침(TTAR-09.0040)」과 그 AI-Ready 개정안(6.5.3·6.5.7·6.6·6.7)을 따른다.

> **작성 주체.** 요소 정의표의 전역 어휘 식별자(IRI) 매핑과 모든 부속서는 **에디터**가 제안 단계의 「기계가독 산출물 선언서」(별지 제11-1호서식)에 따라 작성했다(운영요령 제19조의3제1항, 작성지침 6.5.7). 별도의 공동 에디터(어휘 전문가)를 두지 아니한다. 선언과의 일치는 상정 시 자가점검표(별지 제21-1호서식) 3부에서 확인한다.

## 서문

이 표준은 「디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델」의 개정판이다. 원 표준(제정 2024.12.06)의 적용범위와 데이터 구조를 계승하되, 데이터를 사람과 기계가 함께 읽을 수 있도록 각 데이터 요소의 의미를 전역 어휘 식별자(IRI)에 매핑하고, 그 매핑을 JSON-LD @context로 배포하며, 값 제약·출처·품질·이용조건을 기계가독 부속서로 제공한다. 이로써 이 표준을 따르는 데이터는 별도 해석 없이 상호운용·검증·재이용이 가능해진다.

**AI-Ready 목표 수준** — 기술 대상 프로파일 ② 자기기술형 레코드 (공간 객체 레코드) · 필수 시맨틱 · 신태틱 · 데이터 모델 · 권장 + 출처 (= L2). (근거: 첨부 「기계가독 산출물 선언서」 및 「AI-Ready 자가점검표」)

## 1. 적용범위

이 표준은 「디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델」이 규정하는 데이터의 요소·구조·값 형식을 계승하며(원 표준 1절 참조), 그 데이터 요소를 전역 어휘에 매핑하여 기계가독 형식으로 배포하기 위한 요소 정의·인용 표준·부속서 구성을 규정한다. 원 표준의 도메인 규정은 변경 없이 유지되고, 이 개정은 그 위에 기계가독 계층을 더한다.

## 2. 인용 표준

다음 표준·어휘는 이 표준의 적용에 필수적이며, 본문에서 인용되는 범위에서 이 표준의 일부를 구성한다. 선언서 2에서 선언한 외부 어휘를 **모두** 등재한다(작성지침 6.5.3 · 운영요령 제19조제1항제9호). 종전에 참고 문헌에 두었던 어휘도 요소 의미가 규범적으로 의존하므로 인용 표준으로 올린다.

| 인용 표준 · 어휘 | 발행 주체 | 이 표준에서의 용도(접두어) | 사용 방식 |
|---|---|---|---|
| JSON-LD 1.1 | W3C | 요소↔IRI 매핑의 규범 직렬화(부속서 A) | 직렬화 규격 |
| RDF 1.1 Turtle | W3C | 부속서 B·C의 규범 직렬화(.ttl) | 직렬화 규격 |
| GeoSPARQL 1.1 | OGC | geo: 기하 객체·기하 연결·WKT 리터럴 | IRI로 가리킴 |
| Simple Features Access (SFA) | OGC | sf: 부속서 A에서 사용 | IRI로 가리킴 |
| Semantic Sensor Network (SOSA/SSN) | W3C | sosa: Dynamizer 관측값·관측 시각 | IRI로 가리킴 |
| DCMI Metadata Terms | DCMI | dct: 객체 식별자·연계 지도 이름(출처) | IRI로 가리킴 |
| SKOS Simple Knowledge Organization System | W3C | skos: 부속서 A에서 사용 | IRI로 가리킴 |
| PROV-O: The PROV Ontology | W3C | prov: 데이터 생성 내력(권장) | IRI로 가리킴 |
| Shapes Constraint Language (SHACL) | W3C | sh: 값 검증 언어 — 부속서 B | 검증 언어 규격 |
| FOAF Vocabulary | FOAF Project | foaf: 부속서 C에서 사용 | IRI로 가리킴 |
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

이 절이 AI-Ready 개정의 핵심이며, 모든 기계가독 부속서가 파생되는 원천이다. 원 표준은 OGC CityGML 3.0과 KS X 6808-1을 프로파일하고 그 위에 추가한 속성과 코드리스트만 정의한다 — <표 5-4> Building 모듈 추가 속성 13개(CityFurniture에도 같게 적용), <표 5-6> Dynamizer 모듈 추가 속성 8개(그중 cityObjectMemberId는 <표 5-4>와 같은 컬럼), 부속서 A 코드리스트 8종이다. 이 표준은 이를 빠짐없이 옮겨 **객체 8개와 요소 27개**로 규정한다 — 원 표준 속성 20개, 코드리스트를 담는 `class`·`function`·`usage` 3개, AI-Ready 개정으로 신설한 `geometry`·`asWKT`·`observation`·`observedAt` 4개다. 원 표준 근거는 <표 4-1>의 '원 표준 근거'에 적었다.

컬럼이 14개로 많으므로 <표 6-5>의 허용에 따라 표를 셋으로 나누었다 — <표 4-1>은 요소의 의미(요소 이름·표시명·정의·기본값·예시), <표 4-2>는 값의 형식(데이터 유형·값 영역·다중성·필수 여부·단위), <표 4-3>은 어휘 바인딩(출처·버전·전역 어휘 식별자·비고)이다. 세 표는 요소 이름으로 이어진다.

> **작성 원칙.** 정의는 원 표준 5·6절의 정의와 컬럼 정의를 이 표준의 말로 계승하고, 외부 어휘(CityGML·GeoSPARQL 등)의 정의문은 옮겨 적지 않는다(작성지침 6.5.3). 예시는 원 표준의 [보기]와 부록 예제에서 가져왔고, 원 표준에 예시가 없는 요소는 '해당 없음'으로 적었다. 필수 여부는 원 표준 <표 5-4>·<표 5-6>의 의무(M)/선택(O)을 객체별로 옮겼고, 다중성은 원 표준의 최대발생횟수(1 또는 N)를 따른다(최대 1 / 여러 개). 객체 기호는 B 건물 · R 건물 실 · I 건물 설치물 · F 도시 시설물 · D 문 · W 창 · Y Dynamizer(공공데이터 연계) · G 기하이다.

> **개정부 초안의 범위.** 14개 컬럼을 모두 채웠다. 예시 데이터 인스턴스(문서 전체 예)는 통합본 작성 시 추가한다.

### 4.1 객체(클래스)

요소가 소속되는 객체다. 객체는 값을 갖지 않으므로 다중성·필수 여부는 해당 없음이다. 원 표준이 프로파일하는 CityGML 3.0 클래스에 대응하며, `Geometry`만 AI-Ready 개정으로 더했다.

| 객체 이름 | 표시명 | 정의 | 원 표준 근거 | 출처 | 전역 어휘 식별자(IRI) |
|---|---|---|---|---|---|
| `Building` | 건물 | 지붕이 있고 일반적으로 벽으로 둘러싸여 사람이 들어갈 수 있으며 한 장소에 영구적으로 서도록 설계된 자립형 건축물. 이 표준의 건물 데이터는 층 단위로 세분화하여 구축한다. | 5.3 Building 모듈 (CityGML 3.0 · KS X 6808-1) | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/dln#Building`) |
| `BuildingRoom` | 건물 실 | 건물 안의 방이나 복도. 위치가 포함된 공공데이터가 건물 내부에서 한정되는 단위의 하나다. | 5.1.1 · 부속서 A.3·A.4 (CityGML 3.0 BuildingRoom) | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/dln#BuildingRoom`) |
| `BuildingInstallation` | 건물 설치물 | 건축물의 외부 또는 내부 모습에 영향을 미치는 설치물과 그 안의 시설물(보기: 계단·엘리베이터·소화기·CCTV). 이동 가능 객체 중 소화기·CCTV 등을 표현할 수 있다. | 5.1.1 · 5.2 · 부속서 A.8 (CityGML 3.0 BuildingInstallation) | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/dln#BuildingInstallation`) |
| `CityFurniture` | 도시 시설물 | 실외 환경에 설치된 상대적으로 작고 움직일 수 없는 시설물 또는 장비(보기: 도로 표지판·교통신호기·가로등·벤치). 이 표준은 실외 CCTV·소화전·자전거 대여소 등을 구현한다. | 5.4 CityFurniture 모듈 (CityGML 3.0) | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/dln#CityFurniture`) |
| `Door` | 문 | 시설물의 설치물 중 문(출입구). Construction 모듈에 따라 반드시 구현한다. | 5.2 Construction 모듈 · 부속서 A.5·A.6 (CityGML 3.0 Door) | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/dln#Door`) |
| `Window` | 창 | 시설물의 설치물 중 창. Construction 모듈에 따라 반드시 구현한다. | 5.2 Construction 모듈 · 부속서 A.7 (CityGML 3.0 Window) | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/dln#Window`) |
| `Dynamizer` | Dynamizer(공공데이터 연계) | 위치가 포함된 공공데이터처럼 준실시간 또는 일정 주기로 변화하는 시계열 값을 도시 객체의 속성과 연결하는 데이터 구조. 이 표준은 외부 파일(CSV 등)과의 연결에 집중하며 AtomicTimeseries 방법으로 모델링한다. | 5.5 Dynamizer 모듈 (CityGML 3.0 Dynamizer) | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/dln#Dynamizer`) |
| `Geometry` | 기하 | 객체의 공간 형상. WKT 리터럴로 값을 가진다. | 원 표준에 없음 — AI-Ready 개정으로 신설(CityGML 기하를 GeoSPARQL로 연결) | GeoSPARQL 1.1 | `http://www.opengis.net/ont/geosparql#Geometry` |

### 4.2 요소 — 정의 <표 4-1>

각 요소의 의미를 **이 표준의 말로** 적는다(작성지침 6.5.7 <표 6-5> '정의'). 코드리스트는 4.5에 수록했다.

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `cityObjectMemberId` | 객체 식별자 | 디지털 국토정보 데이터 객체를 구분할 수 있는 고유값(gml:id). 건물·도시 시설물에서는 그 객체 자신의 식별자이고, Dynamizer에서는 위치 포함 공공데이터가 연계되는 디지털 국토정보 데이터 객체의 식별자다. | 해당 없음 | building_6140 (부록 Ⅲ 예제의 gml:id) | 6.1.1 · <표 5-4> · <표 5-6> |
| `gisBuildingId` | GIS건물통합식별번호 | 국토교통부 GIS건물통합정보 데이터를 연계하는 경우 A1 필드의 GIS건물통합식별번호. 28자리이며 건축물생성년도 4자리, 위치정보(x,y) 16자리, 층별정보(지상_지하) 5자리, 호별정보 3자리로 구성된다. 층별번호·호별번호는 '0'으로 통일되어 있다. | 해당 없음 | 2008196092914556429100000000 | 6.1.2 · <표 5-4> |
| `ufid` | UFID | 국토교통부 건물통합정보_마스터 데이터를 연계하는 경우, 연속수치지형도 건물지형지물의 UFID. 건물통합정보_마스터는 연속수치지형도(수치지형도 2.0 건물 레이어)의 건물공간정보와 건축물대장 속성정보를 건물 단위로 통합한 것이다. | 해당 없음 | 해당 없음 (원 표준은 (그림 6-1) 연속수치지형도 데이터베이스의 UFID 구조로 설명) | 6.1.3 · <표 5-4> |
| `jusoBuildingId` | 건물관리번호 | 행정안전부 도로명주소 전자지도(주소정보기본도 TL_SPBD_BULD) 건물 데이터를 연계하는 경우 건물관리번호(BD_MGT_SN). 생성 당시 기준의 필지번호와 연번으로 구성되며 변경되지 않는 고유값이다. | 해당 없음 | 1114016700100220008022804 | 6.1.4 · <표 5-4> |
| `dtmName` | 연계 지도 이름 | 연계되는 지도의 이름. 문자열로 자유롭게 적는다. 기본 연계 지도는 연속수치지형도·GIS건물통합정보·건물통합정보_마스터·도로명주소 전자지도이며 다른 지도도 연계할 수 있다. 브이월드가 제공하는 데이터명을 변경 없이 적을 것을 권장한다. | 해당 없음 | 연속수치지형도 · GIS건물통합정보 | 6.1.6 · <표 5-4> |
| `dtmCode` | 연계 지도 레이어명 | 연계되는 지도의 레이어명. 자유롭게 적되, 연속수치지형도의 레이어명은 'N1A_B0010000' 형식으로 적는다. | 해당 없음 | N1A_B0010000 | 6.1.7 · <표 5-4> |
| `dtmObjName` | 연계 지도 지형지물 이름 | 연계되는 지도의 지형지물 이름. 문자열로 자유롭게 적는다. | 해당 없음 | 건물 · 정거장 | 6.1.8 · <표 5-4> |
| `storeysAboveGround` | 지면 위 층 수 | 객체의 지면 위 층 수. OGC CityGML 3.0은 선택 항목으로 두지만, 이 표준은 디지털 국토정보 데이터의 가시화를 위하여 반드시 적도록 한다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | <표 5-4> (OGC CityGML 3.0, 의무 항목으로 변경) |
| `storeysBelowGround` | 지면 아래 층 수 | 객체의 지면 아래 층 수. OGC CityGML 3.0은 선택 항목으로 두지만, 이 표준은 가시화를 위하여 반드시 적도록 한다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | <표 5-4> (OGC CityGML 3.0, 의무 항목으로 변경) |
| `geometryType` | 연계 데이터 기하 유형 | 연계 데이터의 기하 유형. '점', '선', '면'과 같이 적는다. | 해당 없음 | 점 · 선 · 면 | 6.1.9 · <표 5-4> |
| `mapScale` | 연계 지도 축척 | 연계된 지도의 축척. 자유롭게 적는다. | 해당 없음 | 1/1,000 · 1/5,000 · 1/25,000 | 6.1.10 · <표 5-4> |
| `creationDate` | 연계 지도 생성일자 | 연계된 지도의 생성일자. YYYY-MM-DD 형식으로 적는다. 객체 자체가 아니라 연계 지도의 날짜다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | <표 5-4> (KS X ISO 19103 date) |
| `updateDate` | 연계 지도 최종 갱신일자 | 연계된 지도의 최종 갱신일자. YYYY-MM-DD 형식으로 적는다. 객체 자체가 아니라 연계 지도의 날짜다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | <표 5-4> (KS X ISO 19103 date) |
| `class` | 분류 | 객체의 분류. 객체마다 정한 코드리스트(4.5)에서 코드값을 고른다. 이 표준이 코드리스트를 제공하지 않는 객체(도시 시설물)는 SIG3D CityGML 2.0 코드리스트를 쓴다. | 해당 없음 | 002 (건물 — 일반주택) | 6.2 · 부속서 A.1 · A.3 · A.5 · A.7 · A.8 (CityGML class) |
| `function` | 기능 | 객체가 계획된 기능. 객체마다 정한 코드리스트(4.5)에서 코드값을 고른다. 이 표준이 코드리스트를 제공하지 않는 객체는 SIG3D CityGML 2.0 코드리스트를 쓴다. | 해당 없음 | 012 (건물 — 업무시설) | 6.2 · 부속서 A.2 · A.4 · A.6 (CityGML function) |
| `usage` | 용도 | 객체가 실제로 쓰이는 용도. 객체마다 정한 코드리스트(4.5)에서 코드값을 고른다. 이 표준이 코드리스트를 제공하지 않는 객체는 SIG3D CityGML 2.0 코드리스트를 쓴다. | 해당 없음 | 009 (건물 실 — 화장실) | 6.2 · 부속서 A.2 · A.4 · A.6 (CityGML usage) |
| `opendataId` | 공공데이터 PK | 위치 포함 공공데이터의 PK값. 문자열로 적는다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | 6.1.11 · <표 5-6> |
| `surfaceId` | 표면 식별자 | 디지털 국토정보 데이터 객체의 Surface를 구분할 수 있는 고유값(gml:id). 위치 포함 공공데이터가 연계되는 Surface를 가리킨다. | 해당 없음 | wall1 (부록 Ⅱ 예제) | 6.1.5 · <표 5-6> |
| `visValue` | 가시화 속성 | 공공데이터에서 가시화할 속성. 자유롭게 적으며 여러 개를 적을 수 있다. 시간에 따라 관측되는 값(observation Property)으로 활용될 수 있다. | 해당 없음 | 병원에 입원한 환자 수 · 병상 개수 | <표 5-6> (Array, 자유기재) · 5.5 |
| `xCoordinate` | x 좌표 | 위치 포함 공공데이터의 x 좌표. GRS80(EPSG:5186)으로 소수점 이하 6자리 이상 10자리 이내로 적는다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | 6.1.12 · <표 5-6> |
| `yCoordinate` | y 좌표 | 위치 포함 공공데이터의 y 좌표. GRS80(EPSG:5186)으로 소수점 이하 6자리 이상 10자리 이내로 적는다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | 6.1.13 · <표 5-6> |
| `zCoordinate` | z 좌표 | 위치 포함 공공데이터의 z 좌표. GRS80(EPSG:5186)으로 소수점 이하 6자리 이상 10자리 이내로 적는다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | 6.1.14 · <표 5-6> |
| `storeyName` | 층 정보 | 위치 포함 공공데이터의 층 정보. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | 6.1.15 · <표 5-6> |
| `geometry` | 기하 | 객체와 그 공간 형상(`Geometry`)을 잇는다. 원 표준은 CityGML 3.0의 기하를 따르며, 이 개정은 기계가 판독하도록 GeoSPARQL로 연결한다. | 해당 없음 | building_6140 → 기하 노드 | 원 표준에 없음 — AI-Ready 개정으로 신설 |
| `asWKT` | 기하값(WKT) | 기하의 WKT 표현. 좌표참조계를 밝힐 때는 WKT 앞에 좌표참조계 IRI를 둔다(보기: EPSG:5186이면 `<http://www.opengis.net/def/crs/EPSG/0/5186>`). | 해당 없음 | `<http://www.opengis.net/def/crs/EPSG/0/5186> POINT(25003.642010 715090.117617)` (부록 Ⅲ 예제 좌표) | 원 표준에 없음 — AI-Ready 개정으로 신설 |
| `observation` | 관측값 | 가시화 속성이 시간에 따라 관측된 값(observation Property의 값). | 해당 없음 | 4293.446 (부록 Ⅱ 예제의 월별 태양 복사량) | 5.5 observation Property (AI-Ready 개정으로 요소화) |
| `observedAt` | 관측 시각 | 관측값이 얻어진 시각. | 해당 없음 | 2015-01-01T00:00:00Z (부록 Ⅱ 예제) | 5.5 시계열 타임스탬프 (AI-Ready 개정으로 요소화) |

### 4.3 요소 — 값의 형식 <표 4-2>

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `cityObjectMemberId` | 객체 식별자 | 문자열 | 제한 없음 | 최대 1 | B·F·Y 필수 | 해당 없음 |
| `gisBuildingId` | GIS건물통합식별번호 | 문자열 | 28자리 (연도 4 + 위치 16 + 층별 5 + 호별 3) | 최대 1 | B·F 선택 | 해당 없음 |
| `ufid` | UFID | 문자열 | 제한 없음 | 최대 1 | B·F 필수 | 해당 없음 |
| `jusoBuildingId` | 건물관리번호 | 문자열 | 제한 없음 | 최대 1 | B·F 선택 | 해당 없음 |
| `dtmName` | 연계 지도 이름 | 문자열 | 제한 없음 | 최대 1 | B·F 필수 | 해당 없음 |
| `dtmCode` | 연계 지도 레이어명 | 문자열 | 제한 없음 | 최대 1 | B·F 필수 | 해당 없음 |
| `dtmObjName` | 연계 지도 지형지물 이름 | 문자열 | 제한 없음 | 최대 1 | B·F 필수 | 해당 없음 |
| `storeysAboveGround` | 지면 위 층 수 | 정수 | 0 이상 | 최대 1 | B·F 필수 | 해당 없음 |
| `storeysBelowGround` | 지면 아래 층 수 | 정수 | 0 이상 | 최대 1 | B·F 필수 | 해당 없음 |
| `geometryType` | 연계 데이터 기하 유형 | 문자열 | '점'·'선'·'면' 등 | 여러 개 | B·F 필수 | 해당 없음 |
| `mapScale` | 연계 지도 축척 | 문자열 | 제한 없음 | 최대 1 | B·F 선택 | 축척 비(1/N) |
| `creationDate` | 연계 지도 생성일자 | 날짜 | YYYY-MM-DD | 최대 1 | B·F 필수 | 해당 없음 |
| `updateDate` | 연계 지도 최종 갱신일자 | 날짜 | YYYY-MM-DD | 최대 1 | B·F 필수 | 해당 없음 |
| `class` | 분류 | 코드 | 코드리스트 — 객체마다 다름(4.5) | 최대 1 | B·R·I·F·D·W 선택 | 해당 없음 |
| `function` | 기능 | 코드 | 코드리스트 — 객체마다 다름(4.5) | 여러 개 | B·R·I·F·D·W 선택 | 해당 없음 |
| `usage` | 용도 | 코드 | 코드리스트 — 객체마다 다름(4.5) | 여러 개 | B·R·I·F·D·W 선택 | 해당 없음 |
| `opendataId` | 공공데이터 PK | 문자열 | 제한 없음 | 최대 1 | Y 필수 | 해당 없음 |
| `surfaceId` | 표면 식별자 | 문자열 | 제한 없음 | 최대 1 | Y 필수 | 해당 없음 |
| `visValue` | 가시화 속성 | 문자열 | 자유기재 | 여러 개 | Y 선택 | 해당 없음 |
| `xCoordinate` | x 좌표 | 문자열(좌표) | EPSG:5186 · 소수점 이하 6~10자리 | 최대 1 | Y 필수 | m (EPSG:5186) |
| `yCoordinate` | y 좌표 | 문자열(좌표) | EPSG:5186 · 소수점 이하 6~10자리 | 최대 1 | Y 필수 | m (EPSG:5186) |
| `zCoordinate` | z 좌표 | 문자열(좌표) | EPSG:5186 · 소수점 이하 6~10자리 (음수 허용) | 최대 1 | Y 선택 | m (EPSG:5186) |
| `storeyName` | 층 정보 | 문자열 | 제한 없음 | 최대 1 | Y 필수 | 해당 없음 |
| `geometry` | 기하 | 객체(`Geometry`) | `Geometry` 객체 | 최대 1 | B 필수 · R·I·F·D·W 선택 | 해당 없음 |
| `asWKT` | 기하값(WKT) | WKT 리터럴 | 제한 없음 | 최대 1 | G 필수 | 해당 없음 |
| `observation` | 관측값 | 문자열 또는 수 | 제한 없음 | 여러 개 | Y 선택 | 해당 없음 |
| `observedAt` | 관측 시각 | 날짜시간 | ISO 8601 | 최대 1 | Y 선택 | 해당 없음 |

### 4.4 요소 — 어휘 바인딩 <표 4-3>

전역 어휘 식별자(IRI) 컬럼은 에디터가 선언서 2의 어휘 범위 안에서 작성했다. 기존 어휘에 대응 용어가 없는 요소는 '자체 정의'로 적고 비고에 이 표준의 네임스페이스(`https://std.tta.or.kr/ns/dln#`)의 IRI를 밝힌다. 직렬화 키(@context의 키)는 요소 이름과 같다.

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `cityObjectMemberId` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/identifier` (Dynamizer에서는 자체 정의 — 비고) | Dynamizer에서는 연계 대상을 가리키므로 형식 범위 @context로 자체 정의 `https://std.tta.or.kr/ns/dln#linkedCityObjectId`에 매핑. 원 표준 <표 5-4>의 표기 'cityObjectMemberIId'는 6.1.1의 cityObjectMemberId 오기 |
| `gisBuildingId` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#gisBuildingId`. 컬럼정의서: https://www.vworld.kr/dtmk/dtmk_ntads_s002.do?svcCde=NA&dsId=18 |
| `ufid` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#ufid` |
| `jusoBuildingId` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#jusoBuildingId` |
| `dtmName` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/source` | 연계 지도(출처)의 이름을 리터럴로 적는다 |
| `dtmCode` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#layerCode` |
| `dtmObjName` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#featureName` |
| `storeysAboveGround` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#storeysAboveGround` |
| `storeysBelowGround` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#storeysBelowGround` |
| `geometryType` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#geometryType`. 원 표준은 '점·선·면과 같이' 적도록 하여 닫힌 목록으로 정하지 않으므로 sh:in을 걸지 않는다 |
| `mapScale` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#mapScale` |
| `creationDate` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#mapCreationDate` |
| `updateDate` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#mapUpdateDate` |
| `class` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#class`. 코드값을 문자열로 적는다 |
| `function` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#function`. 원 표준은 function과 usage에 같은 코드리스트를 쓴다 |
| `usage` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#usage` |
| `opendataId` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#opendataId`. 원 표준 6.1.11의 표기 'opendataID'와 <표 5-6>의 'opendataId' 중 <표 5-6>을 따른다 |
| `surfaceId` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#surfaceId` |
| `visValue` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#visValue` |
| `xCoordinate` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#xCoordinate`. 원 표준대로 문자열(CharacterString) |
| `yCoordinate` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#yCoordinate`. 원 표준대로 문자열(CharacterString) |
| `zCoordinate` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#zCoordinate`. 지하 위치를 위해 음수를 허용한다 |
| `storeyName` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#storeyName` |
| `geometry` | GeoSPARQL 1.1 | 이번 AI-Ready 개정판 | `http://www.opengis.net/ont/geosparql#hasGeometry` | 값은 `Geometry` 노드(4.1) |
| `asWKT` | GeoSPARQL 1.1 | 이번 AI-Ready 개정판 | `http://www.opengis.net/ont/geosparql#asWKT` | 리터럴 유형 geo:wktLiteral |
| `observation` | Semantic Sensor Network (SOSA/SSN) | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/sosa/hasSimpleResult` | 해당 없음 |
| `observedAt` | Semantic Sensor Network (SOSA/SSN) | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/sosa/resultTime` | 해당 없음 |

### 4.5 코드·열거값

`class`·`function`·`usage`의 허용 코드값이다. 원 표준 부속서 A의 코드리스트를 그대로 계승하며, 값은 코드값(세 자리 문자열)으로 적는다. 부속서 B의 SHACL 형상에서 객체별 `sh:in`으로 검증한다. 원 표준이 코드리스트를 제공하지 않는 조합(도시 시설물의 모든 속성, 건물 설치물·창의 기능·용도)은 SIG3D CityGML 2.0 코드리스트(https://www.sig3d.org/codelists/citygml/2.0/)를 쓰며 `sh:in`을 걸지 않는다.

| 요소 · 적용 객체 | 원 표준 코드리스트 (근거) | 코드값 — 명칭 |
|---|---|---|
| `class` · B | BuildingClass — 원 표준 부속서 A.1 (TTAR-10.0129) | 001 미분류 · 002 일반주택 · 003 연립주택 · 004 아파트 · 005 주택외건물 · 006 무벽건물 · 007 온실 · 008 공사중건물 · 009 가건물 |
| `function` · B / `usage` · B | BuildingFunction · BuildingUsage — 원 표준 부속서 A.2 (TTAR-10.0129) | 001 미분류 · 002 근린생활시설 · 003 문화및집회시설 · 004 종교시설 · 005 판매시설 · 006 운수시설 · 007 의료시설 · 008 교육연구시설 · 009 노유자(노인및어린이)시설 · 010 수련시설 · 011 운동시설 · 012 업무시설 · 013 숙박시설 · 014 위락시설 · 015 공장 · 016 창고시설 · 017 위험물저장및처리시설 · 018 자동차관련시설 · 019 동물및식물관련시설 · 020 분뇨및쓰레기처리시설 · 021 교정및군사시설 · 022 방송통신시설 · 023 발전시설 · 024 묘지관련시설 · 025 관광휴게시설 · 026 장례시설 · 027 기타 시설 |
| `class` · R | BuildingRoomClass — 원 표준 부속서 A.3 (실내공간정보 구축 작업규정 [별표 2]) | 001 이동 · 002 안내 · 003 편의 · 004 운수 · 005 안전 · 006 판매 · 007 의료 · 008 주거 · 009 업무 · 010 관리 · 011 기타 |
| `function` · R / `usage` · R | BuildingRoomFunction · BuildingRoomUsage — 원 표준 부속서 A.4 (실내공간정보 구축 작업규정 [별표 2]) | 001 실내주차장 · 002 민원실 · 003 고객센터 · 004 안내데스크 · 005 대합실 · 006 휴게실 · 007 흡연실 · 008 라운지 · 009 화장실 · 010 환전소 · 011 은행영업소 · 012 공연장 · 013 전시장 · 014 탈의실 · 015 욕실 · 016 휠체어대여소 · 017 유실물센터 · 018 수유실 · 019 갤러리 · 020 승강장 · 021 출국장 · 022 입국장 · 023 검역소 · 024 승차장 · 025 파출소 · 026 상가 · 027 식당 · 028 매표소 · 029 카페 · 030 면세점 · 031 약국 · 032 응급실 · 033 양호실 · 034 처치실 · 035 병실 · 036 침실 · 037 거실 · 038 부엌 · 039 사무실 · 040 회의실 · 041 탕비실 · 042 진료실 · 043 수술실 · 044 실험실 · 045 행정실 · 046 연구실 · 047 자료실 · 048 경비실 · 049 보일러실 · 050 변전실 · 051 관리실 · 052 공조실 · 053 복도 · 054 샤워실 · 055 기타 |
| `class` · D | DoorClass — 원 표준 부속서 A.5 (서울특별시 출입구 관련 세부정의서) | 001 단지 출입구 · 002 건물 출입구 · 003 방(실) 문 · 004 주차장 출입구 · 005 지하철 출입구 · 006 철도 출입구 · 007 지하도상가 출입구 · 008 기타 출입구 |
| `function` · D / `usage` · D | DoorFunction · DoorUsage — 원 표준 부속서 A.6 (서울특별시 출입구 관련 세부정의서) | 001 출구 · 002 입구 · 003 출구/입구 · 004 특정 사용자(입주자) 전용 출입구 · 005 기타 |
| `class` · W | WindowClass — 원 표준 부속서 A.7 (—) | 001 창 · 002 소방창 · 003 기타 |
| `class` · I | BuildingInstallationClass — 원 표준 부속서 A.8 (실내공간정보 구축 작업규정 [별표 5]) | 001 계단 · 002 에스컬레이터 · 003 무빙워크 · 004 엘리베이터 · 005 펜스 · 006 개찰구 · 007 장애인보도블럭 · 008 휠체어 리프트 · 009 경사로 · 010 점자길 · 011 표지판 · 012 안내도 · 013 전광판 · 014 디지털뷰 · 015 게시판 · 016 시각장애인용 안내장치 · 017 지하철 승하차위치 · 018 공중전화 · 019 사물함 · 020 즉석 사진기 · 021 생수대 · 022 현금인출기 · 023 휴지통 · 024 벤치 · 025 체육시설 · 026 물품보관함 · 027 출국심사대 · 028 개찰구 · 029 스크린도어 · 030 안전선 · 031 보안검색대 · 032 CCTV · 033 구호물품보관함 · 034 긴급전화 · 035 비상벨 · 036 비상용모래함 · 037 소화기 · 038 비상조명 · 039 비상구 · 040 심장제세동기 · 041 소화전 · 042 방화셔터 · 043 완강기 · 044 자판기 · 045 매표기 · 046 기타 |

### 4.6 형상 전체에 걸리는 값 제약

요소 하나에 대응하지 않는 규칙은 요소 정의표가 아니라 여기에 적는다. 원 표준 5절의 요구사항은 데이터 구축 요건이므로 SHACL로 검증하지 않는 것도 함께 적었다.

| 적용 대상 | 값 범위 · 유효 조건 | 검증 |
|---|---|---|
| `class`·`function`·`usage` | 객체마다 4.5의 코드리스트 값만 허용 | 형상별 sh:in |
| `xCoordinate`·`yCoordinate`·`zCoordinate` | GRS80(EPSG:5186), 소수점 이하 6~10자리 (원 표준 6.1.12~6.1.14) | sh:pattern |
| `gisBuildingId` | 28자리 (원 표준 6.1.2) | sh:minLength·sh:maxLength |
| Dynamizer | 공공데이터의 PK와 좌표값 또는 층으로 위치를 식별하고, 연계되는 Surface ID와 객체 ID를 적는다 (원 표준 5.5) | 필수 요소로 검증 |
| 시설물(Construction) | 설치물 중 문과 창문을 구현하여야 한다 (원 표준 <표 5-1>). 이동 가능 객체(보기: 소화기, CCTV)를 표현할 수 있다 (<표 5-2>) | 데이터 구축 요건 |
| 건물(Building) | 층 단위로 세분화하여 구축한다 (원 표준 <표 5-3>) | 데이터 구축 요건 |
| 도시 시설물(CityFurniture) | 실외 시설물 중 CCTV, 소화전 등을 구현한다 (원 표준 <표 5-5>) | 데이터 구축 요건 |
| 시계열 데이터 | AtomicTimeseries 방법으로 값을 표현한다 (원 표준 5.5 요구사항) | 데이터 구축 요건 |
| 입력 형식 | 입력 데이터는 CityGML 파일 형식이며, 다른 형식은 CityGML로 변환하여 입력한다. 이 표준을 따르는 데이터는 OGC CityGML 3.0과 KS X 6808-1을 따른다 (원 표준 1절·5.1.1) | 데이터 구축 요건 |

## 5. 기계가독 산출물 및 부속서

이 표준을 따르는 데이터의 기계가독 표현은 다음 부속서로 제공한다(운영요령 제19조의3, 작성지침 6.6). 요소 정의표는 4절 본문이며 부속서가 아니다. 별표(★)는 이 표준의 기술 대상 프로파일에서 필수 산출물이다.

| 부속서 | 산출물 | 구성요소 | 형태 | 제공 파일 | 필수/권장 |
|---|---|---|---|---|---|
| 부속서 A | JSON-LD @context | ② 신태틱 | 병행형(작성지침 6.6 a) | `부속서/부속서A_TTAK.KO-10.1510_context.jsonld` | ★ 필수 |
| 부속서 B | SHACL 형상(값 제약 검증) | ③ 데이터 모델 | 병행형(작성지침 6.6 a) | `부속서/부속서B_TTAK.KO-10.1510_shapes.ttl` | ★ 필수 |
| 부속서 C | PROV-O 출처 그래프 | ④ 출처/계보 | 병행형(작성지침 6.6 a) | `부속서/부속서C_TTAK.KO-10.1510_prov.ttl` | 권장 |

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

4절 요소 정의표의 요소 이름을 키로, 전역 어휘 식별자(IRI)를 값으로 하는 JSON-LD 1.1 @context다. <표 4-3>과 1:1로 대응하며, 자체 정의 요소는 이 표준의 네임스페이스로 전개된다. 네임스페이스 접두어는 다음과 같다.

| 접두어 | 네임스페이스 IRI |
|---|---|
| geo | `http://www.opengis.net/ont/geosparql#` |
| sf | `http://www.opengis.net/ont/sf#` |
| sosa | `http://www.w3.org/ns/sosa/` |
| dct | `http://purl.org/dc/terms/` |
| skos | `http://www.w3.org/2004/02/skos/core#` |
| prov | `http://www.w3.org/ns/prov#` |
| dln | `https://std.tta.or.kr/ns/dln#` |
| xsd | `http://www.w3.org/2001/XMLSchema#` |

### A.3 수록본 (병행형 · 정본)

파일 `부속서/부속서A_TTAK.KO-10.1510_context.jsonld`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
{
  "$comment": "TTAK.KO-10.1510 부속서 A — JSON-LD @context (본 부속서는 표준 내용의 일부임). 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/. 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다(운영요령 제19조의3제2항). 근거: 운영요령 제19조의3제7항, 작성지침 6.6.",
  "http://purl.org/dc/terms/license": { "@id": "https://creativecommons.org/licenses/by/4.0/" },
  "@context": {
    "@version": 1.1,
    "geo": "http://www.opengis.net/ont/geosparql#",
    "sf": "http://www.opengis.net/ont/sf#",
    "sosa": "http://www.w3.org/ns/sosa/",
    "dct": "http://purl.org/dc/terms/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "prov": "http://www.w3.org/ns/prov#",
    "dln": "https://std.tta.or.kr/ns/dln#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",

    "Building": "dln:Building",
    "BuildingRoom": "dln:BuildingRoom",
    "BuildingInstallation": "dln:BuildingInstallation",
    "CityFurniture": "dln:CityFurniture",
    "Door": "dln:Door",
    "Window": "dln:Window",
    "Dynamizer": { "@id": "dln:Dynamizer", "@context": { "cityObjectMemberId": "dln:linkedCityObjectId" } },
    "Geometry": "geo:Geometry",

    "cityObjectMemberId": "dct:identifier",
    "gisBuildingId": "dln:gisBuildingId",
    "ufid": "dln:ufid",
    "jusoBuildingId": "dln:jusoBuildingId",
    "dtmName": "dct:source",
    "dtmCode": "dln:layerCode",
    "dtmObjName": "dln:featureName",
    "storeysAboveGround": { "@id": "dln:storeysAboveGround", "@type": "xsd:integer" },
    "storeysBelowGround": { "@id": "dln:storeysBelowGround", "@type": "xsd:integer" },
    "geometryType": "dln:geometryType",
    "mapScale": "dln:mapScale",
    "creationDate": { "@id": "dln:mapCreationDate", "@type": "xsd:date" },
    "updateDate": { "@id": "dln:mapUpdateDate", "@type": "xsd:date" },
    "class": "dln:class",
    "function": "dln:function",
    "usage": "dln:usage",
    "opendataId": "dln:opendataId",
    "surfaceId": "dln:surfaceId",
    "visValue": "dln:visValue",
    "xCoordinate": "dln:xCoordinate",
    "yCoordinate": "dln:yCoordinate",
    "zCoordinate": "dln:zCoordinate",
    "storeyName": "dln:storeyName",
    "geometry": { "@id": "geo:hasGeometry", "@type": "@id" },
    "asWKT": { "@id": "geo:asWKT", "@type": "geo:wktLiteral" },
    "observation": "sosa:hasSimpleResult",
    "observedAt": { "@id": "sosa:resultTime", "@type": "xsd:dateTime" }
  },
  "_meta": {
    "standard": "TTAK.KO-10.1510",
    "title": "디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델",
    "profile": "② 자기기술형 레코드(공간객체)",
    "note": "OGC CityGML 3.0·KS X 6808-1 프로파일의 추가 속성과 코드리스트. 기하는 GeoSPARQL(geo:hasGeometry/geo:asWKT), Dynamizer 시계열 관측값은 SOSA. Dynamizer 안의 cityObjectMemberId는 연계 대상 객체를 가리키므로 형식 범위 @context로 dln:linkedCityObjectId에 매핑. 코드값은 문자열로 적고 부속서 B의 sh:in으로 검증. dln 접두어는 본 표준 확장 네임스페이스."
  }
}
```

### A.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서A_TTAK.KO-10.1510_context.jsonld` |
| 형식 | JSON-LD |
| 무결성 확인 값 | `sha256:04e3026f521a338f94d86a47615250b3fd328b0c88f605891b8c7f21daf59e7a` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부속서 B SHACL 형상(값 제약 검증)

**(본 부속서는 표준 내용의 일부임)**

### B.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ③ 데이터 모델의 증빙이다.

### B.2 설계

4절 요소 정의표의 필수 여부·다중성·값 영역을 SHACL 형상으로 옮긴 것이다. 필수 여부와 다중성은 `sh:minCount`·`sh:maxCount`로, 값 범위는 `sh:minInclusive`·`sh:maxInclusive`로, 허용값(코드)은 `sh:in`으로, 길이·형식은 `sh:pattern`·`sh:minLength`·`sh:maxLength`로, 단위는 `sh:hasValue` 또는 `sh:in`으로 대응한다. 형상 전체에 걸리는 규칙(4.6)은 `sh:or`·`sh:closed`·`sh:targetNode`로 표현한다. 요소 정의표를 고치면 이 형상을 다시 생성한다.

### B.3 수록본 (병행형 · 정본)

파일 `부속서/부속서B_TTAK.KO-10.1510_shapes.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.1510 부속서 B — SHACL 형상(값 제약 검증)  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# SHACL 검증 스키마 — TTAK.KO-10.1510
# 4절 요소 정의표(원천)에서 생성: 객체별 의무(M)/선택(O) → sh:minCount, 최대발생횟수 1 → sh:maxCount,
# 코드리스트(4.5, 원 표준 부속서 A) → 객체별 sh:in, 좌표 형식(원 표준 6.1.12~6.1.14) → sh:pattern, 28자리(6.1.2) → sh:minLength/maxLength.

@prefix dct: <http://purl.org/dc/terms/> .
@prefix dln: <https://std.tta.or.kr/ns/dln#> .
@prefix geo: <http://www.opengis.net/ont/geosparql#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dct:license <https://creativecommons.org/licenses/by/4.0/> .

dln:BuildingShape a sh:NodeShape ; ;
  sh:targetClass dln:Building ;
  sh:property [ sh:path dct:identifier ; sh:name "객체 식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "객체 식별자(dct:identifier): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:gisBuildingId ; sh:name "GIS건물통합식별번호" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:minLength 28 ; sh:maxLength 28 ; sh:message "GIS건물통합식별번호(dln:gisBuildingId): 최대 1개 · 28자리" ] ;
  sh:property [ sh:path dln:ufid ; sh:name "UFID" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "UFID(dln:ufid): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:jusoBuildingId ; sh:name "건물관리번호" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "건물관리번호(dln:jusoBuildingId): 최대 1개" ] ;
  sh:property [ sh:path dct:source ; sh:name "연계 지도 이름" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "연계 지도 이름(dct:source): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:layerCode ; sh:name "연계 지도 레이어명" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "연계 지도 레이어명(dln:layerCode): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:featureName ; sh:name "연계 지도 지형지물 이름" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "연계 지도 지형지물 이름(dln:featureName): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:storeysAboveGround ; sh:name "지면 위 층 수" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "지면 위 층 수(dln:storeysAboveGround): 필수 · 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path dln:storeysBelowGround ; sh:name "지면 아래 층 수" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "지면 아래 층 수(dln:storeysBelowGround): 필수 · 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path dln:geometryType ; sh:name "연계 데이터 기하 유형" ; sh:minCount 1 ; sh:datatype xsd:string ; sh:message "연계 데이터 기하 유형(dln:geometryType): 필수" ] ;
  sh:property [ sh:path dln:mapScale ; sh:name "연계 지도 축척" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "연계 지도 축척(dln:mapScale): 최대 1개" ] ;
  sh:property [ sh:path dln:mapCreationDate ; sh:name "연계 지도 생성일자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:date ; sh:message "연계 지도 생성일자(dln:mapCreationDate): 필수 · 최대 1개 · YYYY-MM-DD 날짜" ] ;
  sh:property [ sh:path dln:mapUpdateDate ; sh:name "연계 지도 최종 갱신일자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:date ; sh:message "연계 지도 최종 갱신일자(dln:mapUpdateDate): 필수 · 최대 1개 · YYYY-MM-DD 날짜" ] ;
  sh:property [ sh:path dln:class ; sh:name "분류" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "001" "002" "003" "004" "005" "006" "007" "008" "009" ) ; sh:message "분류(dln:class): 최대 1개 · 원 표준 부속서 A.1 코드값" ] ;
  sh:property [ sh:path dln:function ; sh:name "기능" ; sh:datatype xsd:string ; sh:in ( "001" "002" "003" "004" "005" "006" "007" "008" "009" "010" "011" "012" "013" "014" "015" "016" "017" "018" "019" "020" "021" "022" "023" "024" "025" "026" "027" ) ; sh:message "기능(dln:function): 원 표준 부속서 A.2 코드값" ] ;
  sh:property [ sh:path dln:usage ; sh:name "용도" ; sh:datatype xsd:string ; sh:in ( "001" "002" "003" "004" "005" "006" "007" "008" "009" "010" "011" "012" "013" "014" "015" "016" "017" "018" "019" "020" "021" "022" "023" "024" "025" "026" "027" ) ; sh:message "용도(dln:usage): 원 표준 부속서 A.2 코드값" ] ;
  sh:property [ sh:path geo:hasGeometry ; sh:name "기하" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node dln:GeometryShape ; sh:message "기하(geo:hasGeometry): 필수 · 최대 1개 · Geometry 객체(asWKT 필수)" ] .

dln:BuildingRoomShape a sh:NodeShape ; ;
  sh:targetClass dln:BuildingRoom ;
  sh:property [ sh:path dln:class ; sh:name "분류" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "001" "002" "003" "004" "005" "006" "007" "008" "009" "010" "011" ) ; sh:message "분류(dln:class): 최대 1개 · 원 표준 부속서 A.3 코드값" ] ;
  sh:property [ sh:path dln:function ; sh:name "기능" ; sh:datatype xsd:string ; sh:in ( "001" "002" "003" "004" "005" "006" "007" "008" "009" "010" "011" "012" "013" "014" "015" "016" "017" "018" "019" "020" "021" "022" "023" "024" "025" "026" "027" "028" "029" "030" "031" "032" "033" "034" "035" "036" "037" "038" "039" "040" "041" "042" "043" "044" "045" "046" "047" "048" "049" "050" "051" "052" "053" "054" "055" ) ; sh:message "기능(dln:function): 원 표준 부속서 A.4 코드값" ] ;
  sh:property [ sh:path dln:usage ; sh:name "용도" ; sh:datatype xsd:string ; sh:in ( "001" "002" "003" "004" "005" "006" "007" "008" "009" "010" "011" "012" "013" "014" "015" "016" "017" "018" "019" "020" "021" "022" "023" "024" "025" "026" "027" "028" "029" "030" "031" "032" "033" "034" "035" "036" "037" "038" "039" "040" "041" "042" "043" "044" "045" "046" "047" "048" "049" "050" "051" "052" "053" "054" "055" ) ; sh:message "용도(dln:usage): 원 표준 부속서 A.4 코드값" ] ;
  sh:property [ sh:path geo:hasGeometry ; sh:name "기하" ; sh:maxCount 1 ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node dln:GeometryShape ; sh:message "기하(geo:hasGeometry): 최대 1개 · Geometry 객체(asWKT 필수)" ] .

dln:BuildingInstallationShape a sh:NodeShape ; ;
  sh:targetClass dln:BuildingInstallation ;
  sh:property [ sh:path dln:class ; sh:name "분류" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "001" "002" "003" "004" "005" "006" "007" "008" "009" "010" "011" "012" "013" "014" "015" "016" "017" "018" "019" "020" "021" "022" "023" "024" "025" "026" "027" "028" "029" "030" "031" "032" "033" "034" "035" "036" "037" "038" "039" "040" "041" "042" "043" "044" "045" "046" ) ; sh:message "분류(dln:class): 최대 1개 · 원 표준 부속서 A.8 코드값" ] ;
  sh:property [ sh:path dln:function ; sh:name "기능" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path dln:usage ; sh:name "용도" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path geo:hasGeometry ; sh:name "기하" ; sh:maxCount 1 ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node dln:GeometryShape ; sh:message "기하(geo:hasGeometry): 최대 1개 · Geometry 객체(asWKT 필수)" ] .

dln:CityFurnitureShape a sh:NodeShape ; ;
  sh:targetClass dln:CityFurniture ;
  sh:property [ sh:path dct:identifier ; sh:name "객체 식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "객체 식별자(dct:identifier): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:gisBuildingId ; sh:name "GIS건물통합식별번호" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:minLength 28 ; sh:maxLength 28 ; sh:message "GIS건물통합식별번호(dln:gisBuildingId): 최대 1개 · 28자리" ] ;
  sh:property [ sh:path dln:ufid ; sh:name "UFID" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "UFID(dln:ufid): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:jusoBuildingId ; sh:name "건물관리번호" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "건물관리번호(dln:jusoBuildingId): 최대 1개" ] ;
  sh:property [ sh:path dct:source ; sh:name "연계 지도 이름" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "연계 지도 이름(dct:source): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:layerCode ; sh:name "연계 지도 레이어명" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "연계 지도 레이어명(dln:layerCode): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:featureName ; sh:name "연계 지도 지형지물 이름" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "연계 지도 지형지물 이름(dln:featureName): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:storeysAboveGround ; sh:name "지면 위 층 수" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "지면 위 층 수(dln:storeysAboveGround): 필수 · 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path dln:storeysBelowGround ; sh:name "지면 아래 층 수" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "지면 아래 층 수(dln:storeysBelowGround): 필수 · 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path dln:geometryType ; sh:name "연계 데이터 기하 유형" ; sh:minCount 1 ; sh:datatype xsd:string ; sh:message "연계 데이터 기하 유형(dln:geometryType): 필수" ] ;
  sh:property [ sh:path dln:mapScale ; sh:name "연계 지도 축척" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "연계 지도 축척(dln:mapScale): 최대 1개" ] ;
  sh:property [ sh:path dln:mapCreationDate ; sh:name "연계 지도 생성일자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:date ; sh:message "연계 지도 생성일자(dln:mapCreationDate): 필수 · 최대 1개 · YYYY-MM-DD 날짜" ] ;
  sh:property [ sh:path dln:mapUpdateDate ; sh:name "연계 지도 최종 갱신일자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:date ; sh:message "연계 지도 최종 갱신일자(dln:mapUpdateDate): 필수 · 최대 1개 · YYYY-MM-DD 날짜" ] ;
  sh:property [ sh:path dln:class ; sh:name "분류" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "분류(dln:class): 최대 1개" ] ;
  sh:property [ sh:path dln:function ; sh:name "기능" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path dln:usage ; sh:name "용도" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path geo:hasGeometry ; sh:name "기하" ; sh:maxCount 1 ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node dln:GeometryShape ; sh:message "기하(geo:hasGeometry): 최대 1개 · Geometry 객체(asWKT 필수)" ] .

dln:DoorShape a sh:NodeShape ; ;
  sh:targetClass dln:Door ;
  sh:property [ sh:path dln:class ; sh:name "분류" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "001" "002" "003" "004" "005" "006" "007" "008" ) ; sh:message "분류(dln:class): 최대 1개 · 원 표준 부속서 A.5 코드값" ] ;
  sh:property [ sh:path dln:function ; sh:name "기능" ; sh:datatype xsd:string ; sh:in ( "001" "002" "003" "004" "005" ) ; sh:message "기능(dln:function): 원 표준 부속서 A.6 코드값" ] ;
  sh:property [ sh:path dln:usage ; sh:name "용도" ; sh:datatype xsd:string ; sh:in ( "001" "002" "003" "004" "005" ) ; sh:message "용도(dln:usage): 원 표준 부속서 A.6 코드값" ] ;
  sh:property [ sh:path geo:hasGeometry ; sh:name "기하" ; sh:maxCount 1 ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node dln:GeometryShape ; sh:message "기하(geo:hasGeometry): 최대 1개 · Geometry 객체(asWKT 필수)" ] .

dln:WindowShape a sh:NodeShape ; ;
  sh:targetClass dln:Window ;
  sh:property [ sh:path dln:class ; sh:name "분류" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "001" "002" "003" ) ; sh:message "분류(dln:class): 최대 1개 · 원 표준 부속서 A.7 코드값" ] ;
  sh:property [ sh:path dln:function ; sh:name "기능" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path dln:usage ; sh:name "용도" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path geo:hasGeometry ; sh:name "기하" ; sh:maxCount 1 ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node dln:GeometryShape ; sh:message "기하(geo:hasGeometry): 최대 1개 · Geometry 객체(asWKT 필수)" ] .

dln:DynamizerShape a sh:NodeShape ; ;
  sh:targetClass dln:Dynamizer ;
  sh:property [ sh:path dln:linkedCityObjectId ; sh:name "객체 식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "객체 식별자(dln:linkedCityObjectId): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:opendataId ; sh:name "공공데이터 PK" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "공공데이터 PK(dln:opendataId): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:surfaceId ; sh:name "표면 식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "표면 식별자(dln:surfaceId): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dln:visValue ; sh:name "가시화 속성" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path dln:xCoordinate ; sh:name "x 좌표" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:pattern "^[0-9]+\\.[0-9]{6,10}$" ; sh:message "x 좌표(dln:xCoordinate): 필수 · 최대 1개 · EPSG:5186 소수점 이하 6~10자리" ] ;
  sh:property [ sh:path dln:yCoordinate ; sh:name "y 좌표" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:pattern "^[0-9]+\\.[0-9]{6,10}$" ; sh:message "y 좌표(dln:yCoordinate): 필수 · 최대 1개 · EPSG:5186 소수점 이하 6~10자리" ] ;
  sh:property [ sh:path dln:zCoordinate ; sh:name "z 좌표" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:pattern "^-?[0-9]+\\.[0-9]{6,10}$" ; sh:message "z 좌표(dln:zCoordinate): 최대 1개 · EPSG:5186 소수점 이하 6~10자리" ] ;
  sh:property [ sh:path dln:storeyName ; sh:name "층 정보" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "층 정보(dln:storeyName): 필수 · 최대 1개" ] ;
  sh:property [ sh:path sosa:hasSimpleResult ; sh:name "관측값" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path sosa:resultTime ; sh:name "관측 시각" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "관측 시각(sosa:resultTime): 최대 1개 · 날짜시간" ] .

dln:GeometryShape a sh:NodeShape ; ;
  sh:targetClass geo:Geometry ;
  sh:targetObjectsOf geo:hasGeometry ;
  sh:property [ sh:path geo:asWKT ; sh:name "기하값(WKT)" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype geo:wktLiteral ; sh:message "기하값(WKT)(geo:asWKT): 필수 · 최대 1개 · WKT 리터럴" ] .
```

### B.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서B_TTAK.KO-10.1510_shapes.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:1282823d9507dbdc25f52b97ed42839057a89057c85d28a5d75e552ccdc61c9b` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부속서 C PROV-O 출처 그래프

**(본 부속서는 표준 내용의 일부임)**

### C.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ④ 출처/계보의 증빙이다.

### C.2 설계

데이터가 누구에 의해 어떤 활동으로 생성·파생됐는지를 PROV-O의 세 축 — 엔티티(데이터·산출물)·활동(생성·처리)·주체(사람·기관) — 과 계보 관계로 형식화한다. 이 부속서는 그 설계를 따른 **예시 인스턴스**이며, 표의 예시 값(기관·데이터세트 이름)은 표준이 특정 대상을 규정하는 것이 아니다. 요소를 참조할 때는 <표 4-3>의 IRI를 쓴다.

| PROV-O 구조 | 이 표준에서의 대응 | 예시 (부속서 C) |
|---|---|---|
| 엔티티 (prov:Entity) | 데이터셋·파일 등 산출물 | ex:building-0001, GIS건물통합정보, 연속수치지형도(건물통합정보_마스터) |
| 활동 (prov:Activity) | 데이터 생성·처리 활동 | 2D↔3D 건물 데이터 연계(ufid·gisBuildingId 매칭) |
| 주체 (prov:Agent) | 생성자·발행처·지원기관 | 국토교통부, 국토지리정보원, 디지털 국토정보 기술개발 사업단 |
| 계보 관계 | 위 세 축을 잇는 관계 | 생성(wasGeneratedBy) · 귀속(wasAttributedTo) · 파생(wasDerivedFrom) · 연관(wasAssociatedWith) · 사용(used) |

### C.3 수록본 (병행형 · 정본)

파일 `부속서/부속서C_TTAK.KO-10.1510_prov.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.1510 부속서 C — PROV-O 출처 그래프  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# PROV-O 계보 예시 — TTAK.KO-10.1510 (연계 지도 출처, 출처/계보 L2)
# 건물 객체가 어떤 정부 지도(GIS건물통합·연속수치지형도·주소정보기본도)로부터 연계·생성됐는지 PROV-O로 형식화.
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix dln:  <https://std.tta.or.kr/ns/dln#> .
@prefix dct:  <http://purl.org/dc/terms/> .
@prefix foaf: <http://xmlns.com/foaf/0.1/> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix ex:   <https://example.org/dln/> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dct:license <https://creativecommons.org/licenses/by/4.0/> .

ex:building-0001 a prov:Entity, dln:Building ;
  dct:identifier "B-0001" ;
  dct:created "2024-06-28"^^xsd:date ;
  dct:modified "2024-12-06"^^xsd:date ;
  prov:wasGeneratedBy ex:linkage-activity ;
  prov:wasDerivedFrom ex:gis-building, ex:continuous-map ;
  prov:wasAttributedTo ex:project-team .

ex:linkage-activity a prov:Activity ;
  dct:description "2D↔3D 건물 데이터 연계(ufid·gisBuildingId 매칭)" ;
  prov:used ex:gis-building, ex:continuous-map ;
  prov:generated ex:building-0001 ;
  prov:wasAssociatedWith ex:project-team ;
  prov:endedAtTime "2024-12-06T00:00:00"^^xsd:dateTime .

ex:gis-building a prov:Entity ;
  dct:title "GIS건물통합정보" ;
  dct:publisher ex:molit ;
  dln:gisBuildingId "2008196092914556429100000000" .

ex:continuous-map a prov:Entity ;
  dct:title "연속수치지형도(건물통합정보_마스터)" ;
  dct:publisher ex:ngii ;
  dln:ufid "..." .

ex:molit a prov:Agent, prov:Organization ; foaf:name "국토교통부" .
ex:ngii a prov:Agent, prov:Organization ; foaf:name "국토지리정보원" .
ex:project-team a prov:Agent, prov:Organization ; foaf:name "디지털 국토정보 기술개발 사업단" .
```

### C.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서C_TTAK.KO-10.1510_prov.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:2da5c23b51ab22e1e53c8aa3dc4030d00a7c9b4596cfc06ab44bdf38da9bf414` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부록 (자유 작성) 참조구현 안내

이 표준은 참조구현을 공개하지 아니한다. 향후 공개하는 경우 이 부록에 위치·언어·라이선스를 적고, 참조구현은 표준의 일부가 아니며 협회는 그 내용에 대하여 보증하지 아니한다는 문구를 함께 둔다(운영요령 제19조의3제8항).

## 부록 (자유 작성) 원 표준 대비 교정 사항

원 표준의 현행 진단에서 확인된 정합성 결함(2건 — 인용표준 분류 오류 1건(GeoSPARQL을 참고문헌에 둠), 좌표계 EPSG 코드 표기 불일치 1건)을 이 개정에서 본문·부속서로 교정했다. 교정 결과는 자가점검표 2부에 적었다.

요소 정의표를 원 표준 5·6절과 부속서 A에 대조하여 다음을 바로잡았다.

| 구분 | 종전 초안 | 교정 |
|---|---|---|
| 요소 범위 | "29개 전체"로 적었으나 <표 5-4>의 `dtmObjName`(연계 지도 지형지물 이름, 의무)이 빠지고, 부속서 A 코드리스트 8종 가운데 건물 분류·용도 2종만 이름으로 두고 값은 수록하지 않음 | <표 5-4> 13개·<표 5-6> 8개 속성과 코드리스트 8종을 모두 옮겨 객체 8개·요소 27개로 규정. 코드리스트는 4.5에 코드값·명칭을 전부 수록하고 부속서 B `sh:in`으로 검증 |
| 필수 여부 | `dtmName`·`dtmCode`·`creationDate`·`updateDate`를 선택으로 기재 | 원 표준대로 의무(필수) |
| 다중성 | `geometryType`·`visValue`를 최대 1로 기재 | 원 표준 최대발생횟수(N)대로 여러 개 |
| `geometryType` 값 | 점·선·면 닫힌 목록(sh:in) | 원 표준은 "점·선·면과 같이" 적도록 하므로 닫힌 목록으로 두지 않음 |
| `creationDate`·`updateDate` IRI | `dct:created`·`dct:modified` — 객체 자체의 생성·갱신일로 읽힘 | 원 표준의 뜻(연계된 지도의 생성·최종 갱신일자)을 지키기 위해 자체 정의 `dln:mapCreationDate`·`dln:mapUpdateDate`로 옮김 |
| Dynamizer의 `cityObjectMemberId` | `dct:identifier` — Dynamizer 자신의 식별자로 읽힘 | 원 표준의 뜻(공공데이터가 연계되는 객체의 ID)대로 형식 범위 @context로 자체 정의 `dln:linkedCityObjectId`에 매핑 |
| 코드 요소 | `BuildingClass`·`BuildingUsage`를 별도 요소로 두고 @context에서 `"@type": "@vocab"`(값이 상대 IRI로 풀림) | CityGML 속성대로 `class`·`function`·`usage` 세 요소로 묶고 객체별 코드리스트를 적용. 값은 코드값 문자열 |
| 객체 | 건물·실·설치물·도시 시설물 4개. 부속서 B의 `dln:OpendataLink`는 @context에 없음 | 원 표준 <표 5-1>의 문·창(`Door`·`Window`)과 Dynamizer를 객체로 더하고, 기하 노드(`Geometry`)를 둠 |
| `zCoordinate` 형식 | 음수 불가 | 지하 위치를 위해 음수 허용 |
| 원 표준 5절 요구사항 | 요소 정의표에 반영하지 않음 | 4.6에 데이터 구축 요건(문·창 구현, 층 단위 구축, 실외 CCTV·소화전, AtomicTimeseries, CityGML 입력)으로 명시 |

원 표준 내부의 표기 불일치 — <표 5-4>의 'cityObjectMemberIId'(6.1.1은 cityObjectMemberId), 6.1.11의 'opendataID'(<표 5-6>은 opendataId), 부속서 A.8의 '개찰구' 중복(006·028), <표 5-5> 번호 중복(CityFurniture·Dynamizer)과 Dynamizer 요구사항의 의존성 표기(CityFurniture module) — 은 요소 이름을 6.1절·<표 5-6>에 맞추고 코드값은 원 표준 그대로 두었다.
