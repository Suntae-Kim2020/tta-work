# TTAK.KO-10.1510 AI-Ready 개정 표준초안(개정부) — 디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델

<!-- hwpx:paper a4 -->
<!-- hwpx:notitle -->
<!-- hwpx:pageimage 원표준_쪽그림/원표준_1쪽.png -->
<!-- hwpx:skip -->
**[원 표준 표지]** 정보통신단체표준(국문표준) · TTAK.KO-10.1510 · 제정일 2024.12.06.

디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델

Common Data Model for Data Linkage in Digital Land Information Platform
<!-- hwpx:/skip -->

<!-- hwpx:pagebreak -->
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

본 문서에 대한 저작권은 TTA에 있으며, TTA와 사전 협의 없이 이 문서의 전체 또는 일부를 상업적 목적으로 복제 또는 배포해서는 안 됩니다.

본 표준 발간 이전에 접수된 지식재산권 확약서 정보는 본 표준의 ‘부록(지식재산권 확약서 정보)’에 명시하고 있으며, 이후 접수된 지식재산권 확약서는 TTA 웹사이트에서 확인할 수 있습니다. 준용표준인 경우 해당 표준화기구 또는 단체의 웹사이트에서 이를 확인해야 합니다.

본 표준과 관련하여 접수된 확약서 외의 지식재산권이 존재할 수 있습니다.

발행인 : 한국정보통신기술협회 회장<br>발행처 : 한국정보통신기술협회<br>13591, 경기도 성남시 분당구 분당로 47<br>Tel : 031-724-0114, Fax : 031-724-0109<br>발행일 : 2024. 12. 06.
<!-- hwpx:/skip -->

<!-- hwpx:pagebreak -->
<!-- hwpx:pagenum roman -->
## 서문

### 1 표준의 목적

다양한 국토정보가 디지털 환경에서 초연결된 디지털 국토를 실현하기 위해서는 국토정보를 체계적으로 수집하고 안정적으로 활용할 수 있어야 한다. 국가 및 민간에서 생산되고 있는 2차원, 3차원 국토정보를 효율적이고 효과적으로 확보·활용하기 위하여 디지털 국토정보 플랫폼이 개발 중이다. 디지털 국토정보 플랫폼에 입력되는 데이터의 상호운용성 확보를 위하여 표준화된 데이터모델이 필요하다. 이 표준은 디지털 국토정보 플랫폼에서 사용하는 데이터의 관리를 위한 최소한의 요구사항을 정의한다.

### 2 주요 내용 요약

이 표준은 2차원, 3차원 국토정보를 건물 데이터를 중심으로 연계하여 가시화하기 위한 데이터모델을 정의한다. 기 제정된 OGC CITY GEOGRAPHY MARKUP LANGUAGE (CITYGML) PART 1: CONCEPTUAL MODEL STANDARD (OGC CityGML 3.0)과 지리정보 - 디지털 트윈국토 건물 - 제1부: 데이터 모델(KS X 6808-1:2022)을 프로파일하고, 데이터 모델의 속성 일부와 코드리스트를 추가하여 확장한다. 데이터의 상호운용성을 확보하기 위한 데이터 모델을 제시함으로써 데이터를 체계적으로 저장, 관리, 검색, 활용할 수 있도록 한다.

### 3 인용 표준과의 비교

해당 사항 없음.

**[개정 추가] AI-Ready 개정의 목적**

이 표준은 「디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델」의 개정판이다. 원 표준(제정 2024.12.06)의 적용범위와 데이터 구조를 계승하되, 데이터를 사람과 기계가 함께 읽을 수 있도록 각 데이터 요소의 의미를 전역 어휘 식별자(IRI)에 매핑하고, 그 매핑을 JSON-LD @context로 배포하며, 값 제약·출처·품질·이용조건을 기계가독 부속서로 제공한다. 이로써 이 표준을 따르는 데이터는 별도 해석 없이 상호운용·검증·재이용이 가능해진다.

**AI-Ready 목표 수준** — 기술 대상 프로파일 ② 자기기술형 레코드 (공간 객체 레코드) · 필수 시맨틱 · 신태틱 · 데이터 모델 · 권장 + 출처 (= L2). (근거: 첨부 「기계가독 산출물 선언서」 및 「AI-Ready 자가점검표」)

<!-- hwpx:pagebreak -->
## Preface

### 1 Purpose

To realize a hyper-connected digital land in a digital environment with diverse land information, it is essential to systematically collect and reliably utilize land information. To efficiently and effectively secure and utilize 2D and 3D land information produced by both public and private sectors, a digital land information platform is currently under development. To ensure the interoperability of the data input into the digital land information platform, a standardized data model is required. This standard adheres to the international standard OGC CityGML 3.0 and the National Digital Twin standards, defining the minimum requirements for managing data used by the land information platform.

### 2 Summary

The standard defines a data model for utilizing 2D and 3D digital land information centered on building data. The profile is created by applying the established City geographic markup language standard (OGC CityGML 3.0) and the national digital twin standard, and expanded by adding some of the data model properties and code list. By presenting a data model to ensure data interoperability, data can be systematically stored, managed, searched, and utilized.

### 3 Relationship to Reference Standards

None.

<!-- hwpx:pagebreak -->
## 목   차

| 절 | 쪽 |
|---|---|
| 1 적용 범위 | 1 |
| 2 인용 표준 | 2 |
| 3 용어 정의 | 4 |
| 4 약어 | 5 |
| 5 디지털 국토정보 플랫폼 공통 데이터 모델 | 5 |
| 　5.1 개요 | 5 |
| 　5.2 Construction 모듈 | 14 |
| 　5.3 Building 모듈 | 15 |
| 　5.4 CityFurniture 모듈 | 21 |
| 　5.5 Dynamizer 모듈 | 23 |
| 　5.6 기하 | 29 |
| 6 컬럼 정의와 코드리스트 | 30 |
| 　6.1 컬럼 정의 | 30 |
| 　6.2 코드리스트 | 34 |
| 　6.3 코드·열거값 | 37 |
| 　6.4 형상 전체에 걸리는 값 제약 | 39 |
| 7 기계가독 산출물 및 부속서 | 40 |
| 　7.1 산출물의 이용조건 | 40 |
| 　7.2 부속서 번호 | 41 |
| 부속서 A 코드리스트 | 42 |
| 부속서 B JSON-LD @context | 50 |
| 부속서 C SHACL 형상(값 제약 검증) | 54 |
| 부속서 D PROV-O 출처 그래프 | 61 |
| 부록 Ⅰ 3차원 건물 데이터와 지형 교차 | 65 |
| 부록 Ⅱ CSV 파일 공공데이터 표현을 위한 Dynamazer 예제 | 68 |
| 부록 Ⅲ 주소(Address) 인코딩 예제 | 73 |
| 부록 Ⅳ 참조구현 안내 | 80 |
| 부록 Ⅴ 원 표준 대비 교정 사항 | 81 |
| 부록 Ⅵ-1 지식재산권 확약서 정보 | 83 |
| 부록 Ⅵ-2 시험인증 관련 사항 | 84 |
| 부록 Ⅵ-3 본 표준의 연계(family) 표준 | 85 |
| 부록 Ⅵ-4 참고 문헌 | 86 |
| 부록 Ⅵ-5 영문표준 해설서 | 88 |
| 부록 Ⅵ-6 표준의 이력 | 89 |

> 이 초안은 원 표준(제1판, 2024.12.06)의 본문을 **절 번호 그대로** 옮기고, 그 위에 AI-Ready 개정 내용을 더한 개정판 초안이다. 원 표준 본문은 글자 그대로 옮겼으며(원문의 표기 포함), AI-Ready 개정으로 새로 넣는 부분에는 **[개정 추가]**, 원 표준의 내용을 바꾸는 부분에는 **[개정 대체]** 표시를 붙였다. 원 표준의 <표 5-4>·<표 5-6>은 같은 번호의 요소 정의표로 대체하고(5.3·5.5), 기하 요소(<표 5-7>, 5.6)와 코드 요소(<표 6-1>, 6.2)의 요소 정의표를 새로 둔다. 원 표준의 부속서 A(코드리스트)는 그대로 두고, 기계가독 산출물은 7절과 부속서 B~D에 둔다. 원 표준의 부록 Ⅳ-1~Ⅳ-6은 부록 Ⅵ-1~Ⅵ-6으로 번호를 바꾼다. 표지와 그다음 쪽(위원회·발행 정보)은 원 표준 제1판의 쪽을 그대로 실었다. 원 표준의 그림은 원 표준 쪽에서 잘라 낸 그림 파일(원표준_쪽그림/)로 실었다. 절 번호와 양식은 「정보통신단체표준 작성지침(TTAR-09.0040)」과 그 AI-Ready 개정안(6.5.3·6.5.7·6.6·6.7)을 따른다.

> **작성 주체.** 요소 정의표의 전역 어휘 식별자(IRI) 매핑과 모든 부속서는 **에디터**가 제안 단계의 「기계가독 산출물 선언서」(별지 제11-1호서식)에 따라 작성했다(운영요령 제19조의3제1항, 작성지침 6.5.7). 별도의 공동 에디터(어휘 전문가)를 두지 아니한다. 선언과의 일치는 상정 시 자가점검표(별지 제21-1호서식) 3부에서 확인한다.

<!-- hwpx:pagebreak -->
<!-- hwpx:pagenum digit -->
<!-- hwpx:center -->
!! 디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델
! (Common Data Model for Data Linkage in Digital Land Information Platform)
<!-- hwpx:/center -->

## 1 적용 범위

이 표준은 국가 및 민간에서 생산되고 있는 다양한 국토정보 중 디지털 국토정보 플랫폼에 입력하여 활용할 데이터를 대상으로 한다. 디지털 국토정보 플랫폼이란 초연결 디지털 국토 실현을 위하여 융복합 데이터를 통합 활용할 수 있도록 지원하고 운영 검증 체계를 마련하고자 디지털 국토정보 기술개발 사업단에서 구축한 연구전용 통합 플랫폼이다. 출처가 다양한 이종 데이터 연계 및 데이터 처리를 지원하기 위한 테스트베드 통합·실증 환경을 제공함으로써 디지털 국토정보 연계 및 공유환경 조성을 목적으로 한다.

이 표준은 디지털 국토정보 플랫폼에 입력되는 다양한 데이터의 연계를 위하여 필요한 최소한의 공통적인 요구사항을 정의한다. 이 표준에서 정의하는 내용은 다음과 같다.

a)  디지털 국토정보와 디지털 국토정보 플랫폼의 개념

b)  디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 요구사항

이 표준을 따르는 데이터는 OGC CityGML 3.0(20-010)과 지리정보 - 디지털 트윈국토 건물 - 제1부: 데이터 모델(KS X 6808-1:2022)표준을 따라야 한다. 이 표준은 디지털 국토정보를 연계하기 위하여 추가된 내용만을 다룬다.

> **[개정 추가]** 이 표준은 「디지털 국토정보 플랫폼의 데이터 연계를 위한 공통 데이터 모델」이 규정하는 데이터의 요소·구조·값 형식을 계승하며(이 절 앞의 원 표준 본문), 그 데이터 요소를 전역 어휘에 매핑하여 기계가독 형식으로 배포하기 위한 요소 정의·인용 표준·부속서 구성을 규정한다. 원 표준의 도메인 규정은 변경 없이 유지되고, 이 개정은 그 위에 기계가독 계층을 더한다.

## 2 인용 표준

**[개정 대체]** 원 표준의 "해당 사항 없음"을 다음으로 대체한다.

다음 표준·어휘는 이 표준의 적용에 필수적이며, 본문에서 인용되는 범위에서 이 표준의 일부를 구성한다. 선언서 2에서 선언한 외부 어휘를 **모두** 등재한다(작성지침 6.5.3 · 운영요령 제19조제1항제9호). 종전에 참고 문헌에 두었던 어휘도 요소 의미가 규범적으로 의존하므로 인용 표준으로 올린다.

| 인용 표준 · 어휘 | 발행 주체 | 이 표준에서의 용도(접두어) | 사용 방식 |
|---|---|---|---|
| OGC City Geography Markup Language (CityGML) Part 1: Conceptual Model Standard 3.0 (OGC 20-010) | OGC | 데이터 모델의 기반 — Construction·Building·CityFurniture·Dynamizer 모듈의 정의와 개념(1절·5.1.3) | 준수 대상 데이터 모델(프로파일) |
| KS X 6808-1:2022 지리정보 - 디지털 트윈국토 건물 - 제1부: 데이터 모델 | 국가기술표준원 | Construction·Building 모듈의 요구사항·권장사항 준용(1절·5.1.3) | 준수 대상 데이터 모델(프로파일) |
| JSON-LD 1.1 | W3C | 요소↔IRI 매핑의 규범 직렬화(부속서 B) | 직렬화 규격 |
| RDF 1.1 Turtle | W3C | 부속서 C·D의 규범 직렬화(.ttl) | 직렬화 규격 |
| GeoSPARQL 1.1 | OGC | geo: 기하 객체·기하 연결·WKT 리터럴 | IRI로 가리킴 |
| Simple Features Access (SFA) | OGC | sf: 부속서 B에서 사용 | IRI로 가리킴 |
| Semantic Sensor Network (SOSA/SSN) | W3C | sosa: Dynamizer 관측값·관측 시각 | IRI로 가리킴 |
| DCMI Metadata Terms | DCMI | dct: 객체 식별자·연계 지도 이름(출처) | IRI로 가리킴 |
| SKOS Simple Knowledge Organization System | W3C | skos: 부속서 B에서 사용 | IRI로 가리킴 |
| PROV-O: The PROV Ontology | W3C | prov: 데이터 생성 내력(권장) | IRI로 가리킴 |
| Shapes Constraint Language (SHACL) | W3C | sh: 값 검증 언어 — 부속서 C | 검증 언어 규격 |
| FOAF Vocabulary | FOAF Project | foaf: 부속서 D에서 사용 | IRI로 가리킴 |
| XML Schema Part 2: Datatypes | W3C | xsd: 데이터 유형(리터럴) | IRI로 가리킴 |

> OGC CityGML 3.0과 KS X 6808-1은 원 표준 1절이 이 표준을 따르는 데이터가 **따라야 한다**고 정한 데이터 모델 표준이다. 이 표준은 그 일부 모듈을 프로파일하고 속성과 코드리스트를 추가하여 확장하므로 규범적으로 의존한다(작성지침 6.5.3). 두 표준의 본문은 옮겨 적지 아니한다.
>
> JSON-LD 1.1과 RDF 1.1 Turtle은 기계가독 부속서를 기록하는 직렬화 규격이고, SHACL은 부속서 C의 형상을 해석하는 검증 언어 규격이다. 부속서가 그 규칙대로 읽혀야 성립하므로 규범적으로 의존하며(작성지침 6.5.3 셋째 문단), 규격의 본문은 옮겨 적지 아니한다.
>
> 모든 외부 어휘는 그 표준이 정의한 용어·클래스·속성·데이터 타입을 **IRI로 가리키기만** 하고 정의문을 옮겨 적지 아니한다. 따라서 작성지침 6.5.3 단서에 따라 직접 인용에 해당하지 아니하며, ISO/IEC 표준도 같은 방식으로 등재한다. 각 요소의 정의는 5·6절에서 **이 표준의 말로** 쓴다.

## 3 용어 정의

**3.1  디지털 국토정보(DLN, Digital land information)**

우리나라를 대상으로 하는 디지털 형태의 변화하는 공간정보 및 위치가 포함된 공공데이터, 차량, 보행자 등 이동체의 궤적정보

**3.2  디지털 국토정보 플랫폼(DLNP, Digital land information platform)**

초연결 디지털 국토 실현을 위하여 융복합 데이터를 통합 활용할 수 있도록 지원하고 운영 검증 체계를 마련하고자 디지털 국토정보 기술개발 사업단에서 구축한 연구전용 통합 플랫폼

**3.3  3차원 건물 데이터(3D building data)**

건물의 외관과 실내 정보를 포함하는 CityGML 데이터

**[개정 추가]** AI-Ready 개정으로 다음 용어를 추가한다(3.4~3.8).

**3.4 전역 어휘 식별자(IRI)**

요소의 의미를 전 세계적으로 유일하게 가리키는 식별자. 이 표준은 각 요소를 하나의 IRI에 매핑한다.

**3.5 @context**

JSON 키를 IRI에 연결하는 JSON-LD 규범 매핑 파일. 부속서 B로 배포한다.

**3.6 프로파일**

데이터의 성격에 따른 AI-Ready 적용 유형(① 지식정보 / ② 자기기술형 레코드 / ③ AI 데이터세트 / ④ 품질 지표).

**3.7 기계가독 산출물**

데이터의 구조·의미를 정의하여 기계가 직접 처리할 수 있는 형식으로 제공하는 표준의 규범 내용(운영요령 제2조제1항제8호). 이 표준에서는 부속서로 제공한다.

**3.8 병행형 · 참조형**

기계가독 산출물을 부속서에 전문 수록하고 파일로도 제공하는 형태(병행형)와, 부속서에 규범적 참조 명세를 두고 실물을 외부 저장소에 두는 형태(참조형). 작성지침 6.6.

## 4 약어

DLN　Digital Land Information

NDT　National Digital Twin

OGC　Open Geospatial Consortium

GML　Geography Markup Language

2D　Two Dimensional

3D　Three Dimensional

LOD　Levels of Detail

PK　Primary Key

## 5 디지털 국토정보 플랫폼 공통 데이터 모델

### 5.1 개요

#### 5.1.1 디지털 국토정보의 개념

디지털 국토정보는 초연결 디지털 국토 실현을 위한 융복합 데이터로, 출처가 다양한 아래와 같은 이종 데이터를 연계하여 가시화하기 위한 데이터이다.

a)  3차원 기반 객체인 BIM에서 생성된 GIS 데이터(CityGML 3.0)

b)  국토의 시계열적인 변화 정보 (3차원 건물, 도로, DEM)

c)  보행자, 차량 등 이동체의 고정밀 변화 정보 (궤적정보)

d)  행정에서 생성되는 변화 정보 (위치가 포함된 공공데이터)

데이터의 연계는 건물과 도로를 3차원으로 구현하고 각 객체의 실내와 실외를 가시화하거나 각 객체의 속성값으로 다양한 정보를 추가하여 표현한다. 실내 정보는 다양한 데이터를 연계하기 위하여 구현하는 것이며 내비게이션 용도는 아니다.

디지털 국토정보 플랫폼의 입력데이터는 CityGML 파일 형식이다. 파일 형식이 다른 경우에는 CityGML로 변환하여 입력한다. 위치가 포함된 공공데이터는 공공데이터 포털1) 등 정부에서 관리하는 tableau 형태의 데이터에 대하여 주소나 장소 이름 등을 바탕으로 지오코딩된 좌푯값을 포함하는 데이터이다. 위치가 포함된 공공데이터는 CSV 등의 파일 포맷이나 API로 연계될 수 있다. 위치가 포함된 공공데이터는 건물을 중심으로 했을 때 건물(Building), 방이나 복도(BuildingRoom), 그 안의 시설물(BuildingInstallation)로 그 위치가 한정된다.

1) opendata.go.kr

#### 5.1.2 표기법

이 표준에서 개념적 스키마 모델은 KS X ISO 19103의 지침에 따라 통합 모델링 언어(UML)(ISO/IEC 19505 참조)를 따른다. 이 표준에 나타난 다이어그램은 (그림 5-1)과 같은 UML 표기법을 사용한다.

<!-- hwpx:skip -->
![그림 5-1 UML 표기법](원표준_쪽그림/그림_5-1.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_5-1.png 200 -->
<!-- hwpx:center -->
(그림 5-1) UML 표기법 #
[출처: TTAK.KO-10.1292, p.2]
<!-- hwpx:/center -->

CityGML 개념적 모델에서 사용하는 스테레오타입(stereotype)은 다음과 같다.

a) <<ApplicationSchema>>는 하나 이상의 응용에 요구되는 데이터의 개념적 스키마를 나타낸다. CityGML 개념적 모델에서 모든 모듈은 모듈화(modularization)가 가능하도록 개별 응용 스키마로 정의한다.

b) <<FeatureType>>은 비슷하며 공통 특성을 나타내는 지형지물을 의미한다. 지형지물은 실세계 현상의 추상화이며 식별 특성을 가진다.

c) <<TopLevelFeatureType>>은 개념적 모델의 주요 구성요소를 표현하는 지형지물을 나타낸다. 최상위 지형지물은 의미론 및 공간 측면에서 부분으로 분해(decomposition)하고 하위 구조화할 수 있다.

d) <<Type>>은 직접 인스턴스화할 수 없지만 연산, 속성 및 관계 서명(relation signature)의 추상 컬렉션(abstract collection)으로 사용하는 클래스를 나타낸다.

e) <<ObjectType>>은 식별 특성을 갖지만 지형지물이 아닌 객체를 의미한다.

f) <<DataType>>은 식별 특성이 없는 특성의 집합을 정의한다. 데이터 유형은 연산이 없는 분류자(classifier)이며, 주요 목적은 정보를 저장하는 것이다.

g) <<Enumeration>>은 이름이 부여된 리터럴(literal) 값의 고정 목록에 유효한 속성 값을 열거한다. Enumeration은 CityGML 개념적 모델에 지정된다.

h) <<BasicType>>은 기본 데이터 유형을 정의한다.

i) <<CodeList>>는 유효한 속성 값을 열거한다. Enumeration과 달리 값 목록은 개방형이므로 CityGML UML 모델에 인라인(inline)으로 지정되지 않는다. 허용된 값은 외부 코드 목록 내에 제공될 수 있다.

j) <<Union>>은 속성 목록이다. 의미론적으로 한 번에 하나의 속성만 표현할 수 있다.

k) <<Property>>는 속성 및 연관 역할을 나타낸다. 이 스테레오타입은 개념적 모델에 의미론을 추가하지 않지만 부호화와 관련된 속성 및 연관 역할에 태그 값(tagged value)에 추가할 수 있어야 한다.

l) <<Version>>은 지형지물 유형의 끝에 있는 연관 역할의 값이 일반적으로 지형지물이 아닌 지형지물의 특정 버전임을 나타낸다.

이 표준은 디지털 국토정보 데이터의 UML 다이어그램에 대한 가독성을 높이기 위해 UML 클래스의 색상을 구분하여 표기하며, 색상의 구성은 다음과 같다.

이 표준에서 사용하는 노란색 클래스는 OGC CityGML 3.0(20-010)을 참조하여 사용하는 클래스이다.

<!-- hwpx:skip -->
![그림 5-2 OGC CityGML 3.0(20-010)을 참조하는 클래스](원표준_쪽그림/그림_5-2.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_5-2.png 200 -->
<!-- hwpx:center -->
(그림 5-2) OGC CityGML 3.0(20-010)을 참조하는 클래스
<!-- hwpx:/center -->

CityGML 3.0을 확장하여 제정한 국가표준인 디지털 트윈국토 건물 데이터모델 표준(KS X 6808-1)의 데이터모델을 따르는 클래스는 UML에서 파란색으로 표시한다.

<!-- hwpx:skip -->
![그림 5-3 디지털 트윈국토 건물 데이터모델(KS X 6808-1)을 참조하는 클래스](원표준_쪽그림/그림_5-3.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_5-3.png 200 -->
<!-- hwpx:center -->
(그림 5-3) 디지털 트윈국토 건물 데이터모델(KS X 6808-1)을 참조하는 클래스
<!-- hwpx:/center -->

OGC CityGML 3.0을 기반으로 디지털 국토정보 데이터의 요구사항을 반영하기 위해 추가로 확장한 클래스는 UML에서 분홍색으로 표시한다.

<!-- hwpx:skip -->
![그림 5-4 이 표준에서 확장한 클래스](원표준_쪽그림/그림_5-4.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_5-4.png 200 -->
<!-- hwpx:center -->
(그림 5-4) 이 표준에서 확장한 클래스
<!-- hwpx:/center -->

#### 5.1.3 디지털 국토정보와 타 표준간의 관계

디지털 국토정보 플랫폼에 입력되는 데이터는 기본적으로 OGC CityGML 3.0(20-010)의 정의와 개념을 따른다. 이 표준은 디지털 국토정보를 연계 관리하기 위하여 CityGML 3.0의 일부 모듈을 확장하여 사용한다. OGC CityGML 3.0의 17개 모듈 중 4개 모듈(Construction, Building, CityFurniture, Dynamizer)을 디지털 국토정보 구축 시 사용하기로 한다((그림 5-5) 참조). 이 표준은 디지털 국토정보 데이터 연계를 위하여 추가로 필요한 속성과 코드리스트에 대해서만 정의한다.

<!-- hwpx:skip -->
![그림 5-5 CityGML 3.0 모듈 중 이 표준에 사용되는 모듈](원표준_쪽그림/그림_5-5.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_5-5.png 200 -->
<!-- hwpx:center -->
(그림 5-5) CityGML 3.0 모듈 중 이 표준에 사용되는 모듈 #
[출처: OGC City Geography Markup Language (CityGML) Part 1: Conceptual Model Standard]
<!-- hwpx:/center -->

디지털 국토정보는 지리정보 - 디지털 트윈국토 건물 - 제1부: 데이터 모델(KS X 6808-1:2022) 표준의 요구사항 및 권장사항을 준용한다. Construction 모듈과 Building 모듈은 디지털 트윈국토 건물 데이터 모델 표준을 따르고, 디지털 국토정보 데이터 연계를 위하여 추가로 필요한 일부 속성을 확장한다. 다만, 데이터 구축 시 기존 데이터의 수정 작업을 최소화하기 위하여 코드리스트를 재정의하였다. 이는 3D 데이터 구축에 사용하는 기본도(Base map)의 차이에 기인한다. 디지털 트윈국토 건물 데이터 모델 표준이 국토지리정보원의 국가기본도 2D 건물 데이터 모델의 속성을 확장한 것이다. 이와 달리 디지털 국토정보는 국토지리정보원의 연속수치지형도2)의 건물, 국토교통부의 GIS건물통합정보3), 건물통합정보_마스터4), 행정안전부의 주소정보기본도(도로명주소 전자지도 건물)5) 등을 연계하여 사용한다.

CityFurniture 모듈은 디지털 트윈국토 건물 데이터 모델(KS X 6808-1:2022) 표준에서 다루지 않으므로 OGC CityGML 3.0을 따르고 일부 내용을 확장한다.

위치가 포함된 공공데이터는 일정한 주기나 실시간으로 변화하여 CityGML 3.0 Dynamizer 모듈을 따르고 속성 일부를 확장한다.

<!-- hwpx:skip -->
![그림 5-6 디지털 국토정보 플랫폼에 사용되는 CityGML 3.0 패키지 다이어그램](원표준_쪽그림/그림_5-6.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_5-6.png 200 -->
<!-- hwpx:center -->
(그림 5-6) 디지털 국토정보 플랫폼에 사용되는 CityGML 3.0 패키지 다이어그램
<!-- hwpx:/center -->

2) https://www.vworld.kr/dtmk/dtmk_ntads_s002.do?searchKeyword=건물&searchOrganization=&searchBrmCode=&searchTagList=&searchFrm=&pageIndex=1&gidmCd=&gidsCd=&sortType=00&svcCde=MK&dsId=30162&listPageIndex=2

3) https://www.vworld.kr/dtmk/dtmk_ntads_s002.do?svcCde=NA&dsId=18

4) https://www.vworld.kr/dtmk/dtmk_ntads_s001.do

5) https://business.juso.go.kr/addrlink/elctrnMapProvd/geoDBDwldList.do?menu=도로명 주소%20전자지도

#### 5.1.4 요소 정의표 [개정 추가]

이 항의 요소 정의표가 AI-Ready 개정의 핵심이며, 모든 기계가독 부속서가 파생되는 원천이다. 원 표준은 OGC CityGML 3.0과 KS X 6808-1을 프로파일하고 그 위에 추가한 속성과 코드리스트만 정의한다 — <표 5-4> Building 모듈 추가 속성 13개(CityFurniture에도 같게 적용), <표 5-6> Dynamizer 모듈 추가 속성 8개(그중 cityObjectMemberId는 <표 5-4>와 같은 컬럼), 부속서 A 코드리스트 8종이다. 이 표준은 이를 빠짐없이 옮겨 **객체 8개와 요소 27개**로 규정한다 — 원 표준 속성 20개, 코드리스트를 담는 `class`·`function`·`usage` 3개, AI-Ready 개정으로 신설한 `geometry`·`asWKT`·`observation`·`observedAt` 4개다. 원 표준 근거는 각 표 (가)의 '원 표준 근거'에 적었다. 원 표준의 <표 5-4>·<표 5-6>은 같은 번호의 요소 정의표로 대체하고(5.3·5.5, `observation`·`observedAt`은 <표 5-6>에 둔다), `geometry`·`asWKT`는 <표 5-7>(5.6), `class`·`function`·`usage`는 <표 6-1>(6.2)에 둔다. 두 표에 쓰이는 `cityObjectMemberId`는 원 표준처럼 해당 표마다 같은 행을 적는다.

컬럼이 14개로 많으므로 작성지침 <표 6-5>의 허용에 따라 각 표를 셋으로 나누었다 — (가)는 요소의 의미(요소 이름·표시명·정의·기본값·예시), (나)는 값의 형식(데이터 유형·값 영역·다중성·필수 여부·단위), (다)는 어휘 바인딩(출처·버전·전역 어휘 식별자·비고)이다. 세 표는 요소 이름으로 이어진다. (다)의 버전 컬럼은 이 개정이 채택될 때 부여되는 판(R1)을 적는다. 이 개정에서 모든 요소에 전역 어휘 식별자·값 형식 컬럼이 새로 붙으므로, 원 표준에 있던 요소도 마지막으로 바뀐 판은 R1이다.

> **작성 원칙.** 정의는 원 표준 5·6절의 정의와 컬럼 정의를 이 표준의 말로 계승하고, 외부 어휘(CityGML·GeoSPARQL 등)의 정의문은 옮겨 적지 않는다(작성지침 6.5.3). 예시는 원 표준의 [보기]와 부록 예제에서 가져왔고, 원 표준에 예시가 없는 요소는 '해당 없음'으로 적었다. 필수 여부는 원 표준 <표 5-4>·<표 5-6>의 의무(M)/선택(O)을 객체별로 옮겼고, 다중성은 원 표준의 최대발생횟수(1 또는 N)를 따른다(최대 1 / 여러 개). 객체 기호는 B 건물 · R 건물 실 · I 건물 설치물 · F 도시 시설물 · D 문 · W 창 · Y Dynamizer(공공데이터 연계) · G 기하이다.

> **개정부 초안의 범위.** 14개 컬럼을 모두 채웠다. 예시 데이터 인스턴스(문서 전체 예)는 통합본 작성 시 추가한다.

각 요소의 의미를 **이 표준의 말로** 적는다(작성지침 6.5.7 <표 6-5> '정의'). 코드리스트는 6.3에 수록했다.

전역 어휘 식별자(IRI) 컬럼은 에디터가 선언서 2의 어휘 범위 안에서 작성했다. 기존 어휘에 대응 용어가 없는 요소는 '자체 정의'로 적고 비고에 이 표준의 네임스페이스(`https://std.tta.or.kr/ns/dln#`)의 IRI를 밝힌다. 직렬화 키(@context의 키)는 요소 이름과 같다.

**[개정 추가] 객체(클래스)**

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

### 5.2 Construction 모듈

Construction 모듈은 모든 형태의 시설물의 공통적인 개념을 정의한다.

<!-- hwpx:skip -->
![그림 5-7 디지털 국토정보 플랫폼에 사용되는 CityGML 3.0 Construction 모듈](원표준_쪽그림/그림_5-7.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_5-7.png 200 -->
<!-- hwpx:center -->
(그림 5-7) 디지털 국토정보 플랫폼에 사용되는 CityGML 3.0 Construction 모듈
<!-- hwpx:/center -->

Construction 모듈은 OGC CityGML 3.0을 따라 작성하며, 설치물 중 문, 창문을 반드시 구현한다.

**<표 5-1> Construction 모듈 – 요구사항**

| 요구사항 이름 | 시설물 정보 |
|---|---|
| 의존성 | OGC, City Geography Markup Language Part 1: Conceptual Model Standard/Construction module |
| 내용 | Construction 모듈의 설치물 중 문과 창문을 구현하여야 한다. |

Construction 모듈에 정의된 추가 개념으로 건축물의 외부 또는 내부 모습에 강하게 영향을 미치고 이동이 불가능한 건축의 영구적인 설치물(보기: 발코니, 굴뚝 또는 계단)과 이동 가능 객체(보기: 탁자와 의자 등 가구)를 표현할 수 있다. 디지털 국토정보는 이동 가능 객체 중 소화기, CCTV 등을 표현할 수 있다.

**<표 5-2> Construction 모듈 – 권장사항**

| 권장사항 이름 | 시설물의 이동 가능 객체 |
|---|---|
| 의존성 | OGC, City Geography Markup Language Part 1: Conceptual Model Standard/Construction module |
| 내용 | Construction 모듈에 따라 건축물의 이동 가능 객체를 표현할 수 있다.<br>보기: 소화기, CCTV 등 |

### 5.3 Building 모듈

건물은 지붕이 있고 일반적으로 벽으로 둘러싸여 있으며 사람이 들어갈 수 있고 일반적으로 한 장소에 영구적으로 서도록 설계된 자립형 자립 건축물이다. 건물은 다양한 단위로 세분화하여 데이터로 구현할 수 있다. 디지털 국토정보 플랫폼의 건물 데이터는 층 단위로 세분화하여 구축한다.

**<표 5-3> Building 모듈 – 요구사항**

| 요구사항 이름 | 건물 층 정보 |
|---|---|
| 의존성 | KS X 6808-1 |
| 내용 | 디지털 국토정보 플랫폼의 건물 데이터는 층 단위로 세분화하여 구축한다. |

3D 건물 데이터에 2D 데이터를 연계하기 위하여 디지털 트윈국토 건물 데이터 모델 표준(KS X 6808-1:2022)의 Building2DProperty를 참조한다. 추가로, 디지털 국토정보의 건물에 국토교통부의 GIS건물통합정보, 건물통합정보_마스터, 국토지리정보원의 연속수치지형도, 행정안전부 주소정보기본도 등을 연계하기 위하여 속성정보 일부를 (그림5-8)과 같이 확장한다.

<!-- hwpx:skip -->
![그림 5-8 2D 지도의 연계를 위한 Building 모듈 확장](원표준_쪽그림/그림_5-8.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_5-8.png 200 -->
<!-- hwpx:center -->
(그림 5-8) 2D 지도의 연계를 위한 Building 모듈 확장
<!-- hwpx:/center -->

디지털 국토정보 데이터의 3D 건물 데이터에 2D 지도가 연계되도록 이 표준에서 추가하는 속성정보는 다음과 같다. storeysAboveGround(지면 위 층 수)와 storeysBelowGround (지면 아래 층 수)는 OGC CityGML 3.0에 선택항목(Optional)으로 정의되어 있으며, 이 표준에서는 디지털 국토정보 데이터의 가시화를 위하여 반드시 작성되어야 하므로 의무항목(Mandatory)으로 수정하였다.

**[개정 대체]** 원 표준의 <표 5-4>를 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(5.1.4).

**<표 5-4> Building 모듈에 추가된 속성정보 — (가) 정의**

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

**<표 5-4> Building 모듈에 추가된 속성정보 — (나) 값의 형식**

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

**<표 5-4> Building 모듈에 추가된 속성정보 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `cityObjectMemberId` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/identifier` (Dynamizer에서는 자체 정의 — 비고) | Dynamizer에서는 연계 대상을 가리키므로 형식 범위 @context로 자체 정의 `https://std.tta.or.kr/ns/dln#linkedCityObjectId`에 매핑. 원 표준 <표 5-4>의 표기 'cityObjectMemberIId'는 6.1.1의 cityObjectMemberId 오기 |
| `gisBuildingId` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#gisBuildingId`. 컬럼정의서: https://www.vworld.kr/dtmk/dtmk_ntads_s002.do?svcCde=NA&dsId=18 |
| `ufid` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#ufid` |
| `jusoBuildingId` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#jusoBuildingId` |
| `dtmName` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/source` | 연계 지도(출처)의 이름을 리터럴로 적는다 |
| `dtmCode` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#layerCode` |
| `dtmObjName` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#featureName` |
| `storeysAboveGround` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#storeysAboveGround` |
| `storeysBelowGround` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#storeysBelowGround` |
| `geometryType` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#geometryType`. 원 표준은 '점·선·면과 같이' 적도록 하여 닫힌 목록으로 정하지 않으므로 sh:in을 걸지 않는다 |
| `mapScale` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#mapScale` |
| `creationDate` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#mapCreationDate` |
| `updateDate` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#mapUpdateDate` |

### 5.4 CityFurniture 모듈

CityFurniture는 실외 환경에 설치된 시설물 또는 장비 중 도로 표지판, 교통신호기, 자전거 거치대, 가로등, 분수, 화단, 광고판, 벤치 등과 같이 상대적으로 작고 움직일 수 없는 개체를 다룬다. 디지털 국토정보 플랫폼은 실외에 설치된 CCTV, 자전거 대여소를 구현한다.

**<표 5-5> CityFurniture 모듈 – 요구사항**

| 요구사항 이름 | 실외 시설물 정보 |
|---|---|
| 의존성 | OGC, City Geography Markup Language Part 1: Conceptual Model Standard/CityFurniture module |
| 내용 | 도시 실외 환경에 설치된 시설물 중 CCTV, 소화전 등을 구현한다. |

공공데이터 중 건물이 아닌 실외 시설물 또는 장비와 관련된 데이터와의 연계를 위하여 Building 모듈에서 정의한 추가 속성을 사용한다. 추가되는 속성은 Building 모듈과 동일하다.

<!-- hwpx:skip -->
![그림 5-9 2D 지도의 연계를 위한 CityFurniture 모듈 확장](원표준_쪽그림/그림_5-9.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_5-9.png 200 -->
<!-- hwpx:center -->
(그림 5-9) 2D 지도의 연계를 위한 CityFurniture 모듈 확장
<!-- hwpx:/center -->

### 5.5 Dynamizer 모듈

준실시간으로 변화하는 데이터와 일정한 주기로 갱신되는 데이터 등의 시계열 데이터 관리는 CityGML 3.0의 Dynamizer 모듈을 확장하여 관리한다. Dynamizer는 동적 값을 다양한 일반 방식으로 표현하기 위한 데이터 구조이다. Dynamizer 모듈은 시계열 데이터로 도시 객체 특성을 표현하며 도시 객체 특성을 센서, 센서 데이터 서비스 또는 외부 파일과 연결하는 개념을 포함하며, 본 표준에서는 외부파일과 연결하는 것에 집중한다. 디지털 국토정보 중 실제 측위 결과에 대한 궤적정보나 일정한 주기로 갱신되는 공공데이터 등은 CityGML 3.0의 Dynamizer 모듈로 관리한다. 위치가 포함된 공공데이터의 속성정보 중 가시화를 위한 속성정보(보기: 병원에 입원한 환자 수나 병상 개수 등)가 시간에 따라 관측되는 값인 observation Property로 활용될 수 있다.

<!-- hwpx:skip -->
![그림 5-10 csv 파일 형태의 공공데이터 연계를 위한 Dynamizer 모듈 확장](원표준_쪽그림/그림_5-10.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_5-10.png 200 -->
<!-- hwpx:center -->
(그림 5-10) csv 파일 형태의 공공데이터 연계를 위한 Dynamizer 모듈 확장
<!-- hwpx:/center -->

건물, 도로, 식물 등과 같은 모든 도시 객체는 Dynamizer 기능에 대한 링크나 인라인으로 Dynamizer 기능을 포함할 수 있다. Dynamizer는 시계열 형태의 동적 데이터를 포함한다. 시계열 형태의 동적 데이터는 AbstractTimeseries로 모델링되며, 이를 통해 다양하고 일반적인 방식으로 시간 가변적 또는 동적 값을 표현할 수 있다. 시계열 형태의 동적 데이터는 AtomicTimeseries 방법 또는 CompositeTimeseries 방법으로 모델링할 수 있으며, 이 표준에서는 AtomicTimeseries 방법으로 시계열 데이터를 모델링한다.

**<표 5-5> Dynamizer 모듈 – 요구사항**

| 요구사항 이름 | 시계열 데이터의 연계 |
|---|---|
| 의존성 | OGC, City Geography Markup Language Part 1: Conceptual Model Standard/CityFurniture module |
| 내용 | 시계열 데이터는 AtomicTimeseries 방법을 사용하여 값을 표현한다. |

Dynamizer에서 위치가 포함된 공공데이터의 위치정보를 식별하기 위해서 공공데이터의 PK와 좌푯값이나 층으로 연계하며, 해당 공공데이터가 연계되는 CityGML Surface ID(gmlID)와 observation Property는 가시화하기 위한 속성정보로 정의한다.

공공데이터의 연계를 위하여 Dynamizer 모듈을 확장한 세부내용은 다음과 같다.

**[개정 대체]** 원 표준의 <표 5-6>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(5.1.4).

**<표 5-6> Dynamizer 모듈에 추가된 속성정보 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `opendataId` | 공공데이터 PK | 위치 포함 공공데이터의 PK값. 문자열로 적는다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | 6.1.11 · <표 5-6> |
| `surfaceId` | 표면 식별자 | 디지털 국토정보 데이터 객체의 Surface를 구분할 수 있는 고유값(gml:id). 위치 포함 공공데이터가 연계되는 Surface를 가리킨다. | 해당 없음 | wall1 (부록 Ⅱ 예제) | 6.1.5 · <표 5-6> |
| `cityObjectMemberId` | 객체 식별자 | 디지털 국토정보 데이터 객체를 구분할 수 있는 고유값(gml:id). 건물·도시 시설물에서는 그 객체 자신의 식별자이고, Dynamizer에서는 위치 포함 공공데이터가 연계되는 디지털 국토정보 데이터 객체의 식별자다. | 해당 없음 | building_6140 (부록 Ⅲ 예제의 gml:id) | 6.1.1 · <표 5-4> · <표 5-6> |
| `visValue` | 가시화 속성 | 공공데이터에서 가시화할 속성. 자유롭게 적으며 여러 개를 적을 수 있다. 시간에 따라 관측되는 값(observation Property)으로 활용될 수 있다. | 해당 없음 | 병원에 입원한 환자 수 · 병상 개수 | <표 5-6> (Array, 자유기재) · 5.5 |
| `xCoordinate` | x 좌표 | 위치 포함 공공데이터의 x 좌표. GRS80(EPSG:5186)으로 소수점 이하 6자리 이상 10자리 이내로 적는다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | 6.1.12 · <표 5-6> |
| `yCoordinate` | y 좌표 | 위치 포함 공공데이터의 y 좌표. GRS80(EPSG:5186)으로 소수점 이하 6자리 이상 10자리 이내로 적는다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | 6.1.13 · <표 5-6> |
| `zCoordinate` | z 좌표 | 위치 포함 공공데이터의 z 좌표. GRS80(EPSG:5186)으로 소수점 이하 6자리 이상 10자리 이내로 적는다. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | 6.1.14 · <표 5-6> |
| `storeyName` | 층 정보 | 위치 포함 공공데이터의 층 정보. | 해당 없음 | 해당 없음 (원 표준에 예시 없음) | 6.1.15 · <표 5-6> |
| `observation` | 관측값 | 가시화 속성이 시간에 따라 관측된 값(observation Property의 값). | 해당 없음 | 4293.446 (부록 Ⅱ 예제의 월별 태양 복사량) | 5.5 observation Property (AI-Ready 개정으로 요소화) |
| `observedAt` | 관측 시각 | 관측값이 얻어진 시각. | 해당 없음 | 2015-01-01T00:00:00Z (부록 Ⅱ 예제) | 5.5 시계열 타임스탬프 (AI-Ready 개정으로 요소화) |

**<표 5-6> Dynamizer 모듈에 추가된 속성정보 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `opendataId` | 공공데이터 PK | 문자열 | 제한 없음 | 최대 1 | Y 필수 | 해당 없음 |
| `surfaceId` | 표면 식별자 | 문자열 | 제한 없음 | 최대 1 | Y 필수 | 해당 없음 |
| `cityObjectMemberId` | 객체 식별자 | 문자열 | 제한 없음 | 최대 1 | B·F·Y 필수 | 해당 없음 |
| `visValue` | 가시화 속성 | 문자열 | 자유기재 | 여러 개 | Y 선택 | 해당 없음 |
| `xCoordinate` | x 좌표 | 문자열(좌표) | EPSG:5186 · 소수점 이하 6~10자리 | 최대 1 | Y 필수 | m (EPSG:5186) |
| `yCoordinate` | y 좌표 | 문자열(좌표) | EPSG:5186 · 소수점 이하 6~10자리 | 최대 1 | Y 필수 | m (EPSG:5186) |
| `zCoordinate` | z 좌표 | 문자열(좌표) | EPSG:5186 · 소수점 이하 6~10자리 (음수 허용) | 최대 1 | Y 선택 | m (EPSG:5186) |
| `storeyName` | 층 정보 | 문자열 | 제한 없음 | 최대 1 | Y 필수 | 해당 없음 |
| `observation` | 관측값 | 문자열 또는 수 | 제한 없음 | 여러 개 | Y 선택 | 해당 없음 |
| `observedAt` | 관측 시각 | 날짜시간 | ISO 8601 | 최대 1 | Y 선택 | 해당 없음 |

**<표 5-6> Dynamizer 모듈에 추가된 속성정보 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `opendataId` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#opendataId`. 원 표준 6.1.11의 표기 'opendataID'와 <표 5-6>의 'opendataId' 중 <표 5-6>을 따른다 |
| `surfaceId` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#surfaceId` |
| `cityObjectMemberId` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/identifier` (Dynamizer에서는 자체 정의 — 비고) | Dynamizer에서는 연계 대상을 가리키므로 형식 범위 @context로 자체 정의 `https://std.tta.or.kr/ns/dln#linkedCityObjectId`에 매핑. 원 표준 <표 5-4>의 표기 'cityObjectMemberIId'는 6.1.1의 cityObjectMemberId 오기 |
| `visValue` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#visValue` |
| `xCoordinate` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#xCoordinate`. 원 표준대로 문자열(CharacterString) |
| `yCoordinate` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#yCoordinate`. 원 표준대로 문자열(CharacterString) |
| `zCoordinate` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#zCoordinate`. 지하 위치를 위해 음수를 허용한다 |
| `storeyName` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#storeyName` |
| `observation` | Semantic Sensor Network (SOSA/SSN) | R1 | `http://www.w3.org/ns/sosa/hasSimpleResult` | 해당 없음 |
| `observedAt` | Semantic Sensor Network (SOSA/SSN) | R1 | `http://www.w3.org/ns/sosa/resultTime` | 해당 없음 |

### 5.6 기하 [개정 추가]

**[개정 추가]** 원 표준은 OGC CityGML 3.0의 기하를 따른다. 이 개정은 객체의 공간 형상을 기계가 판독하도록 GeoSPARQL로 연결하는 요소를 둔다. `geometry`는 건물·건물 실·건물 설치물·도시 시설물·문·창이 그 공간 형상(`Geometry`, 5.1.4)을 가리키는 요소이고, `asWKT`는 `Geometry`의 값이다.

**[개정 추가]** 다음 요소 정의표 <표 5-7>를 둔다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(5.1.4).

**<표 5-7> 기하 요소 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `geometry` | 기하 | 객체와 그 공간 형상(`Geometry`)을 잇는다. 원 표준은 CityGML 3.0의 기하를 따르며, 이 개정은 기계가 판독하도록 GeoSPARQL로 연결한다. | 해당 없음 | building_6140 → 기하 노드 | 원 표준에 없음 — AI-Ready 개정으로 신설 |
| `asWKT` | 기하값(WKT) | 기하의 WKT 표현. 좌표참조계를 밝힐 때는 WKT 앞에 좌표참조계 IRI를 둔다(보기: EPSG:5186이면 `<http://www.opengis.net/def/crs/EPSG/0/5186>`). | 해당 없음 | `<http://www.opengis.net/def/crs/EPSG/0/5186> POINT(25003.642010 715090.117617)` (부록 Ⅲ 예제 좌표) | 원 표준에 없음 — AI-Ready 개정으로 신설 |

**<표 5-7> 기하 요소 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `geometry` | 기하 | 객체(`Geometry`) | `Geometry` 객체 | 최대 1 | B 필수 · R·I·F·D·W 선택 | 해당 없음 |
| `asWKT` | 기하값(WKT) | WKT 리터럴 | 제한 없음 | 최대 1 | G 필수 | 해당 없음 |

**<표 5-7> 기하 요소 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `geometry` | GeoSPARQL 1.1 | R1 | `http://www.opengis.net/ont/geosparql#hasGeometry` | 값은 `Geometry` 노드(5.1.4) |
| `asWKT` | GeoSPARQL 1.1 | R1 | `http://www.opengis.net/ont/geosparql#asWKT` | 리터럴 유형 geo:wktLiteral |

## 6 컬럼 정의와 코드리스트

### 6.1 컬럼 정의

데이터유형이 CharacterString인 경우 아래에 정의한 바에 따라 작성한다.

#### 6.1.1 cityObjectMemberId

디지털 국토정보 데이터 객체를 구분할 수 있는 고유값이다.

#### 6.1.2 gisBuildingId

국토교통부에서 제공하는 GIS건물통합정보 데이터를 연계하여 사용하는 경우, A1 필드의 GIS건물통합식별번호를 기재한다. GIS건물통합식별번호는 28자리이며, 건축물생성년도 4자리, 위치정보(x,y) 16자리, 층별정보(지상_지하) 5자리, 호별정보 3자리로 구성된다. 층별번호, 호별번호는 '0'으로 통일되어 있다.

[보기] 2008196092914556429100000000

[비고] 데이터 및 컬럼정의서 다운로드 URL: https://www.vworld.kr/dtmk/dtmk_ntads_s002.do?svcCde=NA&dsId=18

#### 6.1.3 ufid

국토교통부에서 제공하는 건물통합정보_마스터 데이터는 연속수치지형도(수치지형도2.0의 건물레이어)의 건물공간정보와 건축행정시스템(세움터)의 건축물대장 속성정보를 건물단위로 통합하여 구축한 공간(토지)기반의 건물통합정보이다. 건물통합정보_마스터 데이터를 연계하여 사용하는 경우, 연속수치지형도 건물지형지물의 UFID를 기재한다.

<!-- hwpx:skip -->
![그림 6-1 연속수치지형도 데이터베이스의 UFID](원표준_쪽그림/그림_6-1.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_6-1.png 200 -->
<!-- hwpx:center -->
(그림 6-1) 연속수치지형도 데이터베이스의 UFID
[출처: 연속수치지형도 데이터베이스 설계서(v.5.1.9)]
<!-- hwpx:/center -->

#### 6.1.4 jusoBuildingId

행정안전부에서 제공하는 도로명주소 전자지도 건물 데이터를 연계하여 사용하는 경우, 건물관리번호인 BD_MGT_SN의 값을 기재한다. 건물관리번호는 생성 당시 기준의 필지번호와 연번으로 구성되며 변경되지 않는 고유값이다.

[보기] 1114016700100220008022804

[비고] 데이터 및 컬럼정의서 다운로드 URL: https://www.vworld.kr/dev/v4dv_2ddataguide2_s002.do

#### 6.1.5 surfaceId

디지털 국토정보 데이터 객체의 Surface를 구분할 수 있는 고유값이다.

#### 6.1.6 dtmName

연계되는 지도의 이름을 문자열로 자유기재한다. 기본적으로 연계하여 사용하는 지도는 연속수치지형도, GIS건물통합정보, 건물통합정보_마스터, 도로명주소 전자지도가 있으며 이 외에 다른 지도들도 연계될 수 있다. 브이월드(https://www.vworld.kr/)에서 제공하는 데이터명을 변경없이 기입하는 것을 권장한다.

#### 6.1.7 dtmCode

연계되는 지도의 레이어명을 자유기재한다.

[비고] 연속수치지형도의 레이어명은 “N1A_B0010000”형식으로 기재한다.

#### 6.1.8 dtmObjName

연계되는 지도의 지형지물 이름을 문자열로 자유기재한다.

[보기] 건물, 정거장

#### 6.1.9 geometryType

연계 데이터의 기하 유형을 “점”, “선”, “면” 과 같이 작성한다.

#### 6.1.10 mapScale

연계된 지도의 축척을 “1/1,000”, “1/5,000”, “1/25,000”과 같이 자유기재한다.

#### 6.1.11 opendataID

위치 포함된 공공데이터의 PK값을 문자열로 기재한다.

#### 6.1.12 xCoordinate

위치 포함 공공데이터의 x 좌표를 GRS80(EPSG:5186)로 소수점 6자리 이상, 10자리 이내를 기재한다.

#### 6.1.13 yCoordinate

위치 포함 공공데이터의 y좌표를 GRS80(EPSG:5186)로 소수점6자리 이상, 10자리 이내를 기재한다.

#### 6.1.14 zCoordinate

위치 포함 공공데이터의 z좌표를 GRS80(EPSG:5186)로 소수점6자리 이상, 10자리 이내를 기재한다.

#### 6.1.15 storeyName

위치 포함 공공데이터의 층 정보를 기재한다.

### 6.2 코드리스트

디지털 국토정보 플랫폼에서 데이터를 연계하기 위하여 코드리스트를 (그림 6-2)와 같이 확장하였다. 이 표준을 적용하여 데이터를 구축할 때 기존 데이터에서 변경할 사항이 최소화되도록 코드리스트를 작성하였다.

<!-- hwpx:skip -->
![그림 6-2 디지털 국토정보 데이터 코드리스트](원표준_쪽그림/그림_6-2.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_6-2.png 200 -->
<!-- hwpx:center -->
(그림 6-2) 디지털 국토정보 데이터 코드리스트
<!-- hwpx:/center -->

BuildingClass, BuildingUsage, BuildingFunction은 TTAR-10.0129 3차원 건물 데이터 모델을 위한 도시 지형 마크업 언어 프로파일링(기술보고서)의 코드리스트를 사용한다.

BuildingRoomClass, BuildingRoomUsage, BuildingRoomFunction은 「실내공간정보 구축 작업규정」(국토교통부고시 제2021-1445호) [별표 2] 실내공간정보 레이어 분류체계의 세부항목을 활용한다.

DoorClass, DoorFunction, DoorUsage는 서울특별시 출입구 관련 세부정의서6)를 활용한다.

BuildingInstallation class은 「실내공간정보 구축 작업규정」(국토교통부고시 제2021-1445호) [별표 5] 실내공간정보 레이어 명명규칙의 3차원 실내공간정보 시설구분코드를 활용한다.

자세한 코드리스트는 부속서 A를 참고하며, 이 표준에서 제공하지 않는 코드리스트는 OGC에서 제공하는 코드리스트를 https://www.sig3d.org/codelists/citygml/2.0/에서 다운로드 받아 사용한다.

6) https://data.seoul.go.kr/dataList/OA-21699/S/1/datasetView.do

**[개정 추가]** 다음 요소 정의표 <표 6-1>를 둔다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(5.1.4).

**<표 6-1> 코드 요소 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `class` | 분류 | 객체의 분류. 객체마다 정한 코드리스트(6.3)에서 코드값을 고른다. 이 표준이 코드리스트를 제공하지 않는 객체(도시 시설물)는 SIG3D CityGML 2.0 코드리스트를 쓴다. | 해당 없음 | 002 (건물 — 일반주택) | 6.2 · 부속서 A.1 · A.3 · A.5 · A.7 · A.8 (CityGML class) |
| `function` | 기능 | 객체가 계획된 기능. 객체마다 정한 코드리스트(6.3)에서 코드값을 고른다. 이 표준이 코드리스트를 제공하지 않는 객체는 SIG3D CityGML 2.0 코드리스트를 쓴다. | 해당 없음 | 012 (건물 — 업무시설) | 6.2 · 부속서 A.2 · A.4 · A.6 (CityGML function) |
| `usage` | 용도 | 객체가 실제로 쓰이는 용도. 객체마다 정한 코드리스트(6.3)에서 코드값을 고른다. 이 표준이 코드리스트를 제공하지 않는 객체는 SIG3D CityGML 2.0 코드리스트를 쓴다. | 해당 없음 | 009 (건물 실 — 화장실) | 6.2 · 부속서 A.2 · A.4 · A.6 (CityGML usage) |

**<표 6-1> 코드 요소 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `class` | 분류 | 코드 | 코드리스트 — 객체마다 다름(6.3) | 최대 1 | B·R·I·F·D·W 선택 | 해당 없음 |
| `function` | 기능 | 코드 | 코드리스트 — 객체마다 다름(6.3) | 여러 개 | B·R·I·F·D·W 선택 | 해당 없음 |
| `usage` | 용도 | 코드 | 코드리스트 — 객체마다 다름(6.3) | 여러 개 | B·R·I·F·D·W 선택 | 해당 없음 |

**<표 6-1> 코드 요소 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `class` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#class`. 코드값을 문자열로 적는다 |
| `function` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#function`. 원 표준은 function과 usage에 같은 코드리스트를 쓴다 |
| `usage` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/dln#usage` |

### 6.3 코드·열거값 [개정 추가]

`class`·`function`·`usage`의 허용 코드값이다. 원 표준 부속서 A의 코드리스트를 그대로 계승하며, 값은 코드값(세 자리 문자열)으로 적는다. 부속서 C의 SHACL 형상에서 객체별 `sh:in`으로 검증한다. 원 표준이 코드리스트를 제공하지 않는 조합(도시 시설물의 모든 속성, 건물 설치물·창의 기능·용도)은 SIG3D CityGML 2.0 코드리스트(https://www.sig3d.org/codelists/citygml/2.0/)를 쓰며 `sh:in`을 걸지 않는다.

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

### 6.4 형상 전체에 걸리는 값 제약 [개정 추가]

요소 하나에 대응하지 않는 규칙은 요소 정의표가 아니라 여기에 적는다. 원 표준 5절의 요구사항은 데이터 구축 요건이므로 SHACL로 검증하지 않는 것도 함께 적었다.

| 적용 대상 | 값 범위 · 유효 조건 | 검증 |
|---|---|---|
| `class`·`function`·`usage` | 객체마다 6.3의 코드리스트 값만 허용 | 형상별 sh:in |
| `xCoordinate`·`yCoordinate`·`zCoordinate` | GRS80(EPSG:5186), 소수점 이하 6~10자리 (원 표준 6.1.12~6.1.14) | sh:pattern |
| `gisBuildingId` | 28자리 (원 표준 6.1.2) | sh:minLength·sh:maxLength |
| Dynamizer | 공공데이터의 PK와 좌표값 또는 층으로 위치를 식별하고, 연계되는 Surface ID와 객체 ID를 적는다 (원 표준 5.5) | 필수 요소로 검증 |
| 시설물(Construction) | 설치물 중 문과 창문을 구현하여야 한다 (원 표준 <표 5-1>). 이동 가능 객체(보기: 소화기, CCTV)를 표현할 수 있다 (<표 5-2>) | 데이터 구축 요건 |
| 건물(Building) | 층 단위로 세분화하여 구축한다 (원 표준 <표 5-3>) | 데이터 구축 요건 |
| 도시 시설물(CityFurniture) | 실외 시설물 중 CCTV, 소화전 등을 구현한다 (원 표준 <표 5-5>) | 데이터 구축 요건 |
| 시계열 데이터 | AtomicTimeseries 방법으로 값을 표현한다 (원 표준 5.5 요구사항) | 데이터 구축 요건 |
| 입력 형식 | 입력 데이터는 CityGML 파일 형식이며, 다른 형식은 CityGML로 변환하여 입력한다. 이 표준을 따르는 데이터는 OGC CityGML 3.0과 KS X 6808-1을 따른다 (원 표준 1절·5.1.1) | 데이터 구축 요건 |

## 7 기계가독 산출물 및 부속서 [개정 추가]

이 표준을 따르는 데이터의 기계가독 표현은 다음 부속서로 제공한다(운영요령 제19조의3, 작성지침 6.6). 요소 정의표는 5·6절 본문이며 부속서가 아니다. 별표(★)는 이 표준의 기술 대상 프로파일에서 필수 산출물이다.

| 부속서 | 산출물 | 구성요소 | 형태 | 제공 파일 | 필수/권장 |
|---|---|---|---|---|---|
| 부속서 B | JSON-LD @context | ② 신태틱 | 병행형(작성지침 6.6 a) | `부속서/부속서B_TTAK.KO-10.1510_context.jsonld` | ★ 필수 |
| 부속서 C | SHACL 형상(값 제약 검증) | ③ 데이터 모델 | 병행형(작성지침 6.6 a) | `부속서/부속서C_TTAK.KO-10.1510_shapes.ttl` | ★ 필수 |
| 부속서 D | PROV-O 출처 그래프 | ④ 출처/계보 | 병행형(작성지침 6.6 a) | `부속서/부속서D_TTAK.KO-10.1510_prov.ttl` | 권장 |

**형태.** 병행형 부속서는 부속서에 전문을 수록하고 같은 내용을 파일로도 제공한다. **수록본이 정본**이며 파일은 기계가 직접 처리하기 위한 것이다. 어느 형태이든 파일 자체에 이용조건을 표시했다(7.1).

### 7.1 산출물의 이용조건

이 표준이 제공하는 모든 기계가독 산출물의 이용조건은 **CC BY 4.0**(https://creativecommons.org/licenses/by/4.0/)이다. Turtle 파일은 머리말 주석과 `<> dcterms:license` 트리플로, JSON-LD 파일은 최상위 `$comment` 키와 `http://purl.org/dc/terms/license` 키로 파일 안에 표시했다. 이는 **산출물 자체**의 이용조건이며, 이 표준을 따라 쌓이는 데이터의 이용조건(원 표준의 권리 요소)과는 별개다.

### 7.2 부속서 번호

부속서 번호는 작성지침 6.6의 A, B, C 순 부여 원칙에 따른다. 원 표준에 부속서가 있으면 그다음 알파벳부터 부여하며, 원 표준에 부속서 A(코드리스트)가 있으므로 이 개정의 기계가독 산출물은 부속서 B부터 부여한다. 기계가독 산출물이라 하여 특정 알파벳을 고정하지 아니한다.

<!-- hwpx:pagebreak -->
## 부속서 A 코드리스트

(본 부속서는 표준 내용의 일부임)

### A.1 Building class 속성의 코드리스트

**<표 A.1-1> Building class 속성의 코드리스트**

| 순번 | 명칭 | 코드값 |
|---|---|---|
| 1 | 미분류 | 001 |
| 2 | 일반주택 | 002 |
| 3 | 연립주택 | 003 |
| 4 | 아파트 | 004 |
| 5 | 주택외건물 | 005 |
| 6 | 무벽건물 | 006 |
| 7 | 온실 | 007 |
| 8 | 공사중건물 | 008 |
| 9 | 가건물 | 009 |

### A.2 Building function / usage 속성의 코드리스트

**<표 A.2-1> Building function / usage 속성의 코드리스트**

| 순번 | 명칭 | 코드값 |
|---|---|---|
| 1 | 미분류 | 001 |
| 2 | 근린생활시설 | 002 |
| 3 | 문화및집회시설 | 003 |
| 4 | 종교시설 | 004 |
| 5 | 판매시설 | 005 |
| 6 | 운수시설 | 006 |
| 7 | 의료시설 | 007 |
| 8 | 교육연구시설 | 008 |
| 9 | 노유자(노인및어린이)시설 | 009 |
| 10 | 수련시설 | 010 |
| 11 | 운동시설 | 011 |
| 12 | 업무시설 | 012 |
| 13 | 숙박시설 | 013 |
| 14 | 위락시설 | 014 |
| 15 | 공장 | 015 |
| 16 | 창고시설 | 016 |
| 17 | 위험물저장및처리시설 | 017 |
| 18 | 자동차관련시설 | 018 |
| 19 | 동물및식물관련시설 | 019 |
| 20 | 분뇨및쓰레기처리시설 | 020 |
| 21 | 교정및군사시설 | 021 |
| 22 | 방송통신시설 | 022 |
| 23 | 발전시설 | 023 |
| 24 | 묘지관련시설 | 024 |
| 25 | 관광휴게시설 | 025 |
| 26 | 장례시설 | 026 |
| 27 | 기타 시설 | 027 |

### A.3 BuildingRoom class 속성의 코드리스트

**<표 A.3-1> BuildingRoom class 속성의 코드리스트**

| 순번 | 명칭 | 코드값 |
|---|---|---|
| 1 | 이동 | 001 |
| 2 | 안내 | 002 |
| 3 | 편의 | 003 |
| 4 | 운수 | 004 |
| 5 | 안전 | 005 |
| 6 | 판매 | 006 |
| 7 | 의료 | 007 |
| 8 | 주거 | 008 |
| 9 | 업무 | 009 |
| 10 | 관리 | 010 |
| 11 | 기타 | 011 |

### A.4 BuildingRoom function / usage 속성의 코드리스트

**<표 A.4-1> BuildingRoom function / usage 속성의 코드리스트**

| 순번 | 명칭 | 코드값 |
|---|---|---|
| 1 | 실내주차장 | 001 |
| 2 | 민원실 | 002 |
| 3 | 고객센터 | 003 |
| 4 | 안내데스크 | 004 |
| 5 | 대합실 | 005 |
| 6 | 휴게실 | 006 |
| 7 | 흡연실 | 007 |
| 8 | 라운지 | 008 |
| 9 | 화장실 | 009 |
| 10 | 환전소 | 010 |
| 11 | 은행영업소 | 011 |
| 12 | 공연장 | 012 |
| 13 | 전시장 | 013 |
| 14 | 탈의실 | 014 |
| 15 | 욕실 | 015 |
| 16 | 휠체어대여소 | 016 |
| 17 | 유실물센터 | 017 |
| 18 | 수유실 | 018 |
| 19 | 갤러리 | 019 |
| 20 | 승강장 | 020 |
| 21 | 출국장 | 021 |
| 22 | 입국장 | 022 |
| 23 | 검역소 | 023 |
| 24 | 승차장 | 024 |
| 25 | 파출소 | 025 |
| 26 | 상가 | 026 |
| 27 | 식당 | 027 |
| 28 | 매표소 | 028 |
| 29 | 카페 | 029 |
| 30 | 면세점 | 030 |
| 31 | 약국 | 031 |
| 32 | 응급실 | 032 |
| 33 | 양호실 | 033 |
| 34 | 처치실 | 034 |
| 35 | 병실 | 035 |
| 36 | 침실 | 036 |
| 37 | 거실 | 037 |
| 38 | 부엌 | 038 |
| 39 | 사무실 | 039 |
| 40 | 회의실 | 040 |
| 41 | 탕비실 | 041 |
| 42 | 진료실 | 042 |
| 43 | 수술실 | 043 |
| 44 | 실험실 | 044 |
| 45 | 행정실 | 045 |
| 46 | 연구실 | 046 |
| 47 | 자료실 | 047 |
| 48 | 경비실 | 048 |
| 49 | 보일러실 | 049 |
| 50 | 변전실 | 050 |
| 51 | 관리실 | 051 |
| 52 | 공조실 | 052 |
| 53 | 복도 | 053 |
| 54 | 샤워실 | 054 |
| 55 | 기타 | 055 |

### A.5 Door class 속성의 코드리스트

**<표 A.5-1> Door class 속성의 코드리스트**

| 순번 | 명칭 | 코드값 |
|---|---|---|
| 1 | 단지 출입구 | 001 |
| 2 | 건물 출입구 | 002 |
| 3 | 방(실) 문 | 003 |
| 4 | 주차장 출입구 | 004 |
| 5 | 지하철 출입구 | 005 |
| 6 | 철도 출입구 | 006 |
| 7 | 지하도상가 출입구 | 007 |
| 8 | 기타 출입구 | 008 |

### A.6 Door function / usage 속성의 코드리스트

**<표 A.6-1> Door function / usage 속성의 코드리스트**

| 순번 | 명칭 | 코드값 |
|---|---|---|
| 1 | 출구 | 001 |
| 2 | 입구 | 002 |
| 3 | 출구/입구 | 003 |
| 4 | 특정 사용자(입주자) 전용 출입구 | 004 |
| 5 | 기타 | 005 |

### A.7 Window class 속성의 코드리스트

**<표 A.7-1> Window class 속성의 코드리스트**

| 순번 | 명칭 | 코드값 |
|---|---|---|
| 1 | 창 | 001 |
| 2 | 소방창 | 002 |
| 3 | 기타 | 003 |

### A.8 BuildingInstallation class 속성의 코드리스트

**<표 A.8-1> BuildingInstallation class 속성의 코드리스트**

| 순번 | 명칭 | 코드값 |
|---|---|---|
| 1 | 계단 | 001 |
| 2 | 에스컬레이터 | 002 |
| 3 | 무빙워크 | 003 |
| 4 | 엘리베이터 | 004 |
| 5 | 펜스 | 005 |
| 6 | 개찰구 | 006 |
| 7 | 장애인보도블럭 | 007 |
| 8 | 휠체어 리프트 | 008 |
| 9 | 경사로 | 009 |
| 10 | 점자길 | 010 |
| 11 | 표지판 | 011 |
| 12 | 안내도 | 012 |
| 13 | 전광판 | 013 |
| 14 | 디지털뷰 | 014 |
| 15 | 게시판 | 015 |
| 16 | 시각장애인용 안내장치 | 016 |
| 17 | 지하철 승하차위치 | 017 |
| 18 | 공중전화 | 018 |
| 19 | 사물함 | 019 |
| 20 | 즉석 사진기 | 020 |
| 21 | 생수대 | 021 |
| 22 | 현금인출기 | 022 |
| 23 | 휴지통 | 023 |
| 24 | 벤치 | 024 |
| 25 | 체육시설 | 025 |
| 26 | 물품보관함 | 026 |
| 27 | 출국심사대 | 027 |
| 28 | 개찰구 | 028 |
| 29 | 스크린도어 | 029 |
| 30 | 안전선 | 030 |
| 31 | 보안검색대 | 031 |
| 32 | CCTV | 032 |
| 33 | 구호물품보관함 | 033 |
| 34 | 긴급전화 | 034 |
| 35 | 비상벨 | 035 |
| 36 | 비상용모래함 | 036 |
| 37 | 소화기 | 037 |
| 38 | 비상조명 | 038 |
| 39 | 비상구 | 039 |
| 40 | 심장제세동기 | 040 |
| 41 | 소화전 | 041 |
| 42 | 방화셔터 | 042 |
| 43 | 완강기 | 043 |
| 44 | 자판기 | 044 |
| 45 | 매표기 | 045 |
| 46 | 기타 | 046 |

<!-- hwpx:pagebreak -->
## 부속서 B JSON-LD @context

**(본 부속서는 표준 내용의 일부임)**

### B.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ② 신태틱의 증빙이다.

### B.2 설계

5·6절 요소 정의표의 요소 이름을 키로, 전역 어휘 식별자(IRI)를 값으로 하는 JSON-LD 1.1 @context다. 각 요소 정의표 (다)와 1:1로 대응하며, 자체 정의 요소는 이 표준의 네임스페이스로 전개된다. 네임스페이스 접두어는 다음과 같다.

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

### B.3 수록본 (병행형 · 정본)

파일 `부속서/부속서B_TTAK.KO-10.1510_context.jsonld`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
{
  "$comment": "TTAK.KO-10.1510 부속서 B — JSON-LD @context (본 부속서는 표준 내용의 일부임). 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/. 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다(운영요령 제19조의3제2항). 근거: 운영요령 제19조의3제7항, 작성지침 6.6.",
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
    "note": "OGC CityGML 3.0·KS X 6808-1 프로파일의 추가 속성과 코드리스트. 기하는 GeoSPARQL(geo:hasGeometry/geo:asWKT), Dynamizer 시계열 관측값은 SOSA. Dynamizer 안의 cityObjectMemberId는 연계 대상 객체를 가리키므로 형식 범위 @context로 dln:linkedCityObjectId에 매핑. 코드값은 문자열로 적고 부속서 C의 sh:in으로 검증. dln 접두어는 본 표준 확장 네임스페이스."
  }
}
```

### B.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서B_TTAK.KO-10.1510_context.jsonld` |
| 형식 | JSON-LD |
| 무결성 확인 값 | `sha256:d5c6926440096c3da24e4979ceb24e4beade465902eeda7abb09ee6d30a4d048` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

<!-- hwpx:pagebreak -->
## 부속서 C SHACL 형상(값 제약 검증)

**(본 부속서는 표준 내용의 일부임)**

### C.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ③ 데이터 모델의 증빙이다.

### C.2 설계

5·6절 요소 정의표의 필수 여부·다중성·값 영역을 SHACL 형상으로 옮긴 것이다. 필수 여부와 다중성은 `sh:minCount`·`sh:maxCount`로, 값 범위는 `sh:minInclusive`·`sh:maxInclusive`로, 허용값(코드)은 `sh:in`으로, 길이·형식은 `sh:pattern`·`sh:minLength`·`sh:maxLength`로, 단위는 `sh:hasValue` 또는 `sh:in`으로 대응한다. 형상 전체에 걸리는 규칙(6.4)은 `sh:or`·`sh:closed`·`sh:targetNode`로 표현한다. 요소 정의표를 고치면 이 형상을 다시 생성한다.

### C.3 수록본 (병행형 · 정본)

파일 `부속서/부속서C_TTAK.KO-10.1510_shapes.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.1510 부속서 C — SHACL 형상(값 제약 검증)  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# SHACL 검증 스키마 — TTAK.KO-10.1510
# 5·6절 요소 정의표(원천)에서 생성: 객체별 의무(M)/선택(O) → sh:minCount, 최대발생횟수 1 → sh:maxCount,
# 코드리스트(6.3, 원 표준 부속서 A) → 객체별 sh:in, 좌표 형식(원 표준 6.1.12~6.1.14) → sh:pattern, 28자리(6.1.2) → sh:minLength/maxLength.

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

### C.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서C_TTAK.KO-10.1510_shapes.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:16d6425287bbe251df172e0e8c0c59b5db9c651b379890f9faaeecb85fd62bf7` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

<!-- hwpx:pagebreak -->
## 부속서 D PROV-O 출처 그래프

**(본 부속서는 표준 내용의 일부임)**

### D.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ④ 출처/계보의 증빙이다.

### D.2 설계

데이터가 누구에 의해 어떤 활동으로 생성·파생됐는지를 PROV-O의 세 축 — 엔티티(데이터·산출물)·활동(생성·처리)·주체(사람·기관) — 과 계보 관계로 형식화한다. 이 부속서는 그 설계를 따른 **예시 인스턴스**이며, 표의 예시 값(기관·데이터세트 이름)은 표준이 특정 대상을 규정하는 것이 아니다. 요소를 참조할 때는 각 요소 정의표 (다)의 IRI를 쓴다.

| PROV-O 구조 | 이 표준에서의 대응 | 예시 (부속서 D) |
|---|---|---|
| 엔티티 (prov:Entity) | 데이터셋·파일 등 산출물 | ex:building-0001, GIS건물통합정보, 연속수치지형도(건물통합정보_마스터) |
| 활동 (prov:Activity) | 데이터 생성·처리 활동 | 2D↔3D 건물 데이터 연계(ufid·gisBuildingId 매칭) |
| 주체 (prov:Agent) | 생성자·발행처·지원기관 | 국토교통부, 국토지리정보원, 디지털 국토정보 기술개발 사업단 |
| 계보 관계 | 위 세 축을 잇는 관계 | 생성(wasGeneratedBy) · 귀속(wasAttributedTo) · 파생(wasDerivedFrom) · 연관(wasAssociatedWith) · 사용(used) |

### D.3 수록본 (병행형 · 정본)

파일 `부속서/부속서D_TTAK.KO-10.1510_prov.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.1510 부속서 D — PROV-O 출처 그래프  (본 부속서는 표준 내용의 일부임)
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

### D.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서D_TTAK.KO-10.1510_prov.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:066434397b57ea567fd964b560cbdc9b2703f199729d7408dc80ac23c6fd9678` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

<!-- hwpx:pagebreak -->
## 부록 Ⅰ 3차원 건물 데이터와 지형 교차

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

### Ⅰ.1 CityGML 3.0의 지형 교차 곡선(Terrain Intersection Curve)

도시 모델링에서 중요한 문제는 3D 객체 및 지형의 통합이다. 3D 객체가 지형 위에 떠 있거나 지형 안으로 가라앉으면 문제가 발생한다. 이러한 문제는 특히 다양한 LOD의 지형 및 3D 객체가 결합될 때, 지형 및 3D 모델이 서로 독립적으로 갱신될 때 또는 여러 데이터 제공자가 제공할 때 발생한다. 이 문제를 극복하기 위해 3D 객체의 TerrainIntersectionCurve(TIC)를 도입한다. 지형 교차 곡선은 지형이 3D 객체와 접촉하는 정확한 위치를 의미한다((그림 Ⅰ.1-1) 참조). TIC는 건물, 교량, 터널, 도시 시설물, 식생 및 일반 도시 객체와 같이 AbstractPhysicalSpace에서 파생되는 모든 CityGML 지형지물 유형에 적용할 수 있다.

이러한 보기로 건물에 안마당이 있는 경우, TIC는 2가지 폐쇄 링인 안마당 경계를 표현하는 링과 건물의 바깥쪽 경계를 설명하는 링으로 구성된다. 이러한 정보는 주변 지형을 ‘위로 당기’거나 ‘아래로 당겨’ TerrainIntersectionCurve에 맞춰 건물 및 지형을 통합하는 데 사용할 수 있다. 디지털 지형 모델(DTM)은 TIC에 맞추기 위해 국소적으로 비틀 수 있다. 이러한 수단을 통해 TIC도 질감의 정확한 배치 또는 객체 질감과 DTM의 일치를 보장한다. 지형과의 교차는 LOD에 따라 다를 수 있으므로, 3D 객체는 LOD별로 다른 TerrainIntersectionCurve를 가질 수 있다.

<!-- hwpx:skip -->
![그림 Ⅰ.1-1 TerrainIntersectionCurve의 개념](원표준_쪽그림/그림_Ⅰ.1-1.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_Ⅰ.1-1.png 200 -->
<!-- hwpx:center -->
(그림 Ⅰ.1-1) TerrainIntersectionCurve의 개념
[출처: OGC, 2021, p.39]
<!-- hwpx:/center -->

### Ⅰ.2 지표면(Ground Surfaces)

지표면은 건물, 건물 부분 또는 건물의 외부에서 볼 수 있는 표면으로만 구성된다. 지표면의 고도는 데이터 가용성에 따라 달라진다.

지하실에 대한 정보가 있는 경우 지표면의 표고는 지하실 바닥의 아래쪽 가장자리로 설정된다((그림 Ⅰ.2-1)의 (a)). 건물의 지표면, 건물 설치의 건물 부분이 지형과의 교차로 생성되는 경우 와 같이 (수평) 지표면의 표고는 해당 지형 교차선의 가장 낮은 절대 높이로 설정된다((그림 Ⅰ.2-1)의 (b) 참조). 건물의 지표면, 건물 설치 부분을 지형과의 교차점에서 직접 생성하는 것은 권장되지 않는다((그림 Ⅰ.2-1)의 (c) 참조).

<!-- hwpx:skip -->
![그림 Ⅰ.2-1 데이터 가용성에 따른 지표면의 표고 설정 사례](원표준_쪽그림/그림_Ⅰ.2-1.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_Ⅰ.2-1.png 200 -->
<!-- hwpx:center -->
(그림 Ⅰ.2-1) 데이터 가용성에 따른 지표면의 표고 설정 사례 #
[출처: SIG3D, 2017]
<!-- hwpx:/center -->

사례는 (그림 Ⅰ.2-2)와 같다.

<!-- hwpx:skip -->
![그림 Ⅰ.2-2 건물과 지표면의 교차 사례](원표준_쪽그림/그림_Ⅰ.2-2.png)
<!-- hwpx:/skip -->
<!-- hwpx:figure 원표준_쪽그림/그림_Ⅰ.2-2.png 200 -->
<!-- hwpx:center -->
(그림 Ⅰ.2-2) 건물과 지표면의 교차 사례 #
[출처: SIG3D, 2017]
<!-- hwpx:/center -->

<!-- hwpx:pagebreak -->
## 부록 Ⅱ CSV 파일 공공데이터 표현을 위한 Dynamazer 예제

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

### Ⅱ.1 표 형식의 시계열 데이터 예제

다음 예제는 태양 잠재력 시뮬레이션에서 생성된 시계열 데이터를 외부 CSV 파일과 같은 표 형식 파일에 저장하여 표현하는 방법을 보여준다. 이 예제는 ID가 wall1인 건물 벽면을 참조하며, 여기에는 일반 속성 globalRadMonth(<표 Ⅱ.1-1> Global열)가 있다. 이 속성은 태양 잠재력 시뮬레이션을 통해 계산된 여러 달 동안 벽면의 전역 일사량 값을 나타낸다. 즉, 이 속성은 본질적으로 동적이며 시뮬레이션 결과에 따라 매달 값이 변경된다.

표 형식의 파일에 있는 시계열 데이터를 표현할 때, Dynamizer는 TabulatedFile Timeseries 객체를 사용하여 표 형식의 파일에 있는 동적 데이터를 city 객체의 속성과 연결한다. 건물 벽면의 월별 시뮬레이션 결과를 저장하는 results.csv라는 CSV 파일을 보여준다. CSV 파일에는 열 이름을 정의하는 헤더 줄이 있다. 첫 번째 열 Surface_ID에는 건물 표면의 gml:id가 포함된다. 두 번째 열 Time에는 YYYY-MM 형식의 각 조사 값에 대한 타임스탬프가 포함된다. 예를 들어, 2015-01은 2015년 1월에 계산된 조사 값을 나타낸다. 다음 열 Uom은 측정 단위를 나타내는데, 이 예제에서는 킬로와트시(kWh)이다. 마지막 세 열 Diffuse, Direct 및 Global은 개별 건물 표면에 대한 계산된 확산, 직접 및 전역 조사 값을 나타낸다. 주어진 CSV 파일에서 필드 구분 기호는 쉼표(,)이고 소수점 기호는 점(.)이다.

'results.csv'는 다양한 건물 표면에 대한 월별 태양 복사량 값을 저장한 CSV 파일이다.

**<표 Ⅱ.1-1> 월별 태양 복사량이 포함된 CSV 파일('results.csv')**

```
Surface_ID,Time,Uom,Diffuse,Direct,Global
wall1,2015-01,kWh,1454.653,3315.214,4293.446
wall1,2015-02,kWh,1866.883,4002.232,5563.502
.......................................
.......................................
wall1,2015-12,kWh,1341.543,3001.412,4010.239
wall2,2015-01,kWh,1313.344,3112.122,4109.742
.......................................
.......................................
```

Dynamizer가 TabulatedFileTimeseries 객체를 사용하여 CSV 파일 'results.csv'와 파일 내의 개별 열을 일반 속성 globalRadMonth에 연결하는 방법은 아래와 같다. 열 ID를 사용하여 외부 CSV 파일에 저장된 timeseries를 참조하기 위해 TabulatedFileTimeseries 객체를 사용하는 방법이다.

**<표 Ⅱ.1-2> 저장된 시계열을 참조하기 위해 TabulatedFileTimeseries 객체를 사용하는 Dynamizer 열 ID를 사용하는 외부 CSV 파일**

```
<dyn:Dynamizer gml:id="global_irradiation_Dynamizer">
  <dyn:attributeRef>
    <!--Single line without linebreaks and spaces-->
    //con:RoofSurface[@gml:id='wall1']/core:genericAttribute
    /gen:DoubleAttribute[gen:name='globalRadMonth']/gen:value
  </dyn:attributeRef>
  <dyn:startTime>2015-01-01T00:00:00Z</dyn:startTime>
  <dyn:endTime>2016-01-01T00:00:00Z</dyn:endTime>
  <dyn:dynamicData>
    <dyn:TabulatedFileTimeseries>
      <dyn:firstTimestamp>2015-01-01T00:00:00Z</dyn:firstTimestamp>
      <dyn:lastTimestamp>2016-01-01T00:00:00Z</dyn:lastTimestamp>
      <dyn:observationProperty>GlobalIrradiationPerMonth</dyn:observationProperty>
      <dyn:uom>kWh</dyn:uom>
      <dyn:fileLocation>file:///C:/Folder1/results.csv</dyn:fileLocation>
      <dyn:fileType>csv</dyn:fileType>
      <dyn:mimeType>application/csv</dyn:mimeType>
      <dyn:valueType>double</dyn:valueType>
      <dyn:numberOfHeaderLines>1</dyn:numberOfHeaderLines>
      <dyn:fieldSeparator>,</dyn:fieldSeparator>
      <dyn:decimalSymbol>.</dyn:decimalSymbol>
      <dyn:idColumnNo>1</dyn:idColumnNo>
      <dyn:idValue>wall1</dyn:idValue>
      <dyn:timeColumnNo>2</dyn:timeColumnNo>
      <dyn:valueColumnNo>6</dyn:valueColumnNo>
    </dyn:TabulatedFileTimeseries>
  </dyn:dynamicData>
</dyn:Dynamizer>
```

Dynamizer는 다음 매개변수를 정의한다.

a)  attributeRef는 gml:id가 wall1인 RoofSurface의 일반 속성 globalRadMonth를 참조한다.

b)  startTime과 endTime은 동적 값의 전체 시간 범위를 나타낸다.

CSV 파일에 대한 세부 정보가 있는 실제 매개변수는 Dynamizer가 TabulatedFileTimeseries 객체를 사용하여 지정한다.

a)  firstTimestamp와 lastTimestamp는 CSV 파일 내에 지정된 시간 범위를 나타낸다.

b)  observationProperty는 관찰된 속성을 나타낸다(여기서는 GlobalIrradiationPerMonth).

c)  uom은 관찰된 속성의 측정 단위를 지정한다(여기서는 kWh).

d)  fileLocation은 파일이 저장된 위치를 지정한다.

e)  fileType은 파일 유형을 나타낸다(여기서는 csv).

f)  mimeType은 파일 유형과 연결된 MIME 유형을 지정한다(여기서는 application/csv).

g)  valueType은 CSV 파일에 저장된 값의 유형을 지정한다. CSV 파일에 기록된 시뮬레이션 결과는 double 유형이다.

h)  numberOfHeaderLines는 CSV 파일의 헤더 줄 수를 나타낸다(여기서는 1). CSV 파일에 헤더 줄이 없는 경우 0으로 표시할 수 있다.

i)  fieldSeparator는 파일에서 사용된 필드 구분 기호 유형을 나타낸다(여기서는 ',').

j)  decimalSymbol은 파일에서 사용된 소수점 기호를 나타낸다(여기서는 '.').

k)  idColumnNo는 건물 표면의 ID가 포함된 열 번호를 나타낸다.

l)  timeColumnNo는 조사 값의 타임스탬프가 포함된 열 번호를 나타낸다.

m)  valueColumnNo는 조사 값이 포함된 열 번호를 나타낸다.

n)  idValue는 쿼리에 사용된 id 값을 나타낸다. 이 예에서 시뮬레이션 결과는 wall1, wall2, wall3 등과 같은 다양한 건물 표면에 저장된다. attributeRef 매개변수는 RoofSurface wall1을 참조하므로 idValue 매개변수는 wall1로 설정된다. ID wall1이 있는 표면만 이 TabulatedFileTimeseries 객체에서 사용하도록 정의할 수 있다.

이러한 매개변수를 지정하면 Dynamizer는 Time 열에 제공된 타임스탬프가 Dynamizer에서 정의한 startTime 및 endTime 내에 있고 Surface_ID 열의 ID가 wall1 값과 같은 Global 열에서만 조사 값을 검색한다.

열 ID를 제공하는 대신 열 이름을 지정할 수도 있다.

### Ⅱ.2 Dynamizer 인코딩 예제

외부 CSV 파일에 저장된 timeseries를 열 이름을 사용하여 참조하기 위해 TabulatedFileTimeseries 객체를 사용하는 Dynamizer 인코딩 예제는 아래와 같다.

**<표 Ⅱ.2-1> 저장된 시계열을 참조하기 위해 TabulatedFileTimeseries 객체를 사용하는 Dynamizer 열 이름을 사용하는 외부 CSV 파일**

```
<dyn:Dynamizer gml:id="global_irradiation_Dynamizer">
  <!-- attribute reference, start time and end time as in Listing 12 -->
  <dyn:dynamicData>
    <dyn:TabulatedFileTimeseries>
      <dyn:firstTimestamp>2015-01-01T00:00:00Z</dyn:firstTimestamp>
      <dyn:lastTimestamp>2016-01-01T00:00:00Z</dyn:lastTimestamp>
      <dyn:observationProperty>GlobalIrradiationPerMonth</dyn:observationProperty>
      <dyn:uom>kWh</dyn:uom>
      <dyn:fileLocation>file:///C:/Folder1/results.csv</dyn:fileLocation>
      <dyn:fileType>csv</dyn:fileType>
      <dyn:mimeType>application/csv</dyn:mimeType>
      <dyn:valueType>double</dyn:valueType>
      <dyn:numberOfHeaderLines>1</dyn:numberOfHeaderLines>
      <dyn:fieldSeparator>,</dyn:fieldSeparator>
      <dyn:decimalSymbol>.</dyn:decimalSymbol>
      <dyn:idColumnName>Surface_ID</dyn:idColumnName>
      <dyn:idValue>wall1</dyn:idValue>
      <dyn:timeColumnName>Time</dyn:timeColumnName>
      <dyn:valueColumnName>Global</dyn:valueColumnName>
    </dyn:TabulatedFileTimeseries>
  </dyn:dynamicData>
</dyn:Dynamizer>
```

<!-- hwpx:pagebreak -->
## 부록 Ⅲ 주소(Address) 인코딩 예제

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

### Ⅲ.1 CityGML 3.0의 주소

CityGML 3.0은 실제 피처의 주소 정보를 표현하는 기능을 제공한다. 주소는 해당 주소 속성과 Core 모듈의 주소 피처 유형을 사용하여 AbstractBridge, AbstractBuilding, BuildingUnit, Door 및 DoorSurface 피처 유형에 대해 선언할 수 있다. 주소는 인라인 또는 XLink 참조로 선언할 수 있다. 주소는 두 가지 속성으로 모델링된다.

a) 주소의 2D 또는 3D 위치를 지정하기 위한 gml:MultiPoint를 포함하는 선택적 multiPoint 속성

b) OASIS CIQ TC 확장 가능 주소 언어 표준(xAL)의 xAL:Address 유형을 포함하는 xalAddress 속성

### Ⅲ.2 GML 멀티포인트가 있는 주소의 GML 예제

여기에 제시된 CityGML 데이터 세트는 CityGML 3.0 GML 인코딩 GitHub에서 사용할 수 있으며, 추가 예제도 OASIS 문서 저장소에서 사용할 수 있다.

**<표 Ⅲ.2-1> GML MultiPoint를 사용한 구조화된 도로명주소 xAL 건물 주소의 GML 예**

```
<?xml version="1.0" encoding="UTF-8"?>
<core:CityModel ... Namespaces and Schema location ... >
  <core:cityObjectMember>
    <bldg:Building gml:id="DEBY_LOD2_5744682">
      <bldg:address>
        <core:Address>
          <!--
          강원특별자치도 고성군 거진읍 행랑골길 지하24      도로명주소
          -->
          <core:xalAddress>
            <xAL:Address>
              <xAL:Country>
                <xAL:NameElement xAL:NameType="Name">대한민국</xAL:NameElement>
              </xAL:Country>
              <xAL:AdministrativeArea>
                <xAL:NameElement xAL:NameType="Name">강원특별자치도</xAL:NameElement>
              </xAL:AdministrativeArea>
              <xAL:Locality>
                <xAL:NameElement xAL:NameType="Name">고성군</xAL:NameElement>
              <xAL:SubLocality>
                <xAL:NameElement xAL:NameType="Name">거진읍</xAL:NameElement>
              </xAL:SubLocality>
              </xAL:Locality>
              <xAL:Thoroughfare xAL:Type="Street">
                <xAL:NameElement xAL:NameType="Name">행랑골길</xAL:NameElement>
                <xAL:Number xAL:Type="Number">지하24</xAL:Number>
              </xAL:Thoroughfare>
            </xAL:Address>
          </core:xalAddress>
          <!-- UTM-K(GRS80) 25003.64201058296 715090.117617709 -->
          <core:multiPoint>
            <gml:MultiPoint srsName="urn:ogc:def:crs:EPSG::5179">
              <gml:pointMember>
                <gml:Point>
                  <gml:pos>25003.64201058296 715090.117617709</gml:pos>
                </gml:Point>
              </gml:pointMember>
            </gml:MultiPoint>
          </core:multiPoint>
        </core:Address>
      </bldg:address>
    </bldg:Building>
  </core:cityObjectMember>
</core:CityModel>
```

그 외 상세주소가 포함된 도로명주소나 지번은 아래와 같이 입력한다.

**<표 Ⅲ.2-2> 구조화된 도로명주소 및 지번 xAL 건물 주소의 GML 예**

```
      <bldg:address>
        <core:Address>
          <!--
          경상북도 구미시 1공단로10길 53-31, 다산아파트동 101호 (공단동, 다산아파트,세아아파트)      도로명주소
          -->
          <core:xalAddress>
            <xAL:Address>
              <xAL:Country>
                <xAL:NameElement xAL:NameType="Name">대한민국</xAL:NameElement>
              </xAL:Country>
              <xAL:AdministrativeArea>
                <xAL:NameElement xAL:NameType="Name">경상북도 </xAL:NameElement>
              </xAL:AdministrativeArea>
              <xAL:Locality>
                <xAL:NameElement xAL:NameType="Name">구미시</xAL:NameElement>
              </xAL:Locality>
              <xAL:Thoroughfare xAL:Type="Street">
                <xAL:NameElement xAL:NameType="Name">1공단로10길 </xAL:NameElement>
                <xAL:Number xAL:Type="Number">53-31</xAL:Number>
              </xAL:Thoroughfare>
              </xAL:Premise>
                </xAL:Premise xAL:Type="Number">101동 102호</xAL:Number>
              </xAL:Premise>
            </xAL:Address>
      <bldg:address>
        <core:Address>
          <!--
           강원특별자치도 고성군 토성면 봉포리 248-3        지번
          -->
          <core:xalAddress>
            <xAL:Address>
              <xAL:Country>
                <xAL:NameElement xAL:NameType="Name">대한민국</xAL:NameElement>
              </xAL:Country>
              <xAL:AdministrativeArea>
                <xAL:NameElement xAL:NameType="Name">강원특별자치도</xAL:NameElement>
              </xAL:AdministrativeArea>
              <xAL:Locality>
                <xAL:NameElement xAL:NameType="Name">고성군</xAL:NameElement>
              <xAL:SubLocality>
                <xAL:NameElement xAL:NameType="Name">토성면 봉포리</xAL:NameElement>
              </xAL:SubLocality>
              </xAL:Locality>
              </xAL:Premise>
                </xAL:Premise xAL:Type="Number">248-3</xAL:Number>
              </xAL:Premise>
            </xAL:Address>
```

### Ⅲ.3 xAL:Address 유형 주소의 GML 예제

xAL:Address의 FreeTextAddresses를 사용하여 아래와 같은 기준으로 도로명주소, 지번을 입력할 수 있다.

첫 번째 줄 : 대한민국

두 번째 줄 : 행정구역 이름

세 번째 줄 : (도로명주소) 도로명, “지하”, 건물본번, 건물부번

　　(지번) “산” , 본번, 부번, 블록, 롯트

네 번째 줄 : [상세주소 있을 때] 동수, 층수, 호수

　　[상세주소 없을 때] (도로명주소) 법정동 이름, 건물 이름

　　(지번) 건물 이름

다섯 번째 줄 : [상세주소 있을 때] (도로명주소) 법정동 이름, 건물 이름

　　(지번) 건물 이름

일반적인 도로명주소는 아래와 같이 입력한다.

**<표 Ⅲ.3-1> 도로명주소의 자유 텍스트 xAL 건물 주소의 GML 예**

```
<?xml version="1.0" encoding="utf-8"?>
<core:CityModel ... Namespaces and Schema location ... >
  <core:cityObjectMember>
    <bldg:Building gml:id="building_6140">
      <bldg:address>
        <core:Address>
          <!--
          강원특별자치도 고성군 토성면 학사촌길 지하49         도로명주소
          -->
          <core:xalAddress>
            <xAL:Address>
              <xAL:FreeTextAddress>
                <xAL:AddressLine>대한민국</xAL:AddressLine>
                <xAL:AddressLine>강원특별자치도 고성군 토성면</xAL:AddressLine>
                <xAL:AddressLine>학촌길 지하49</xAL:AddressLine>
              </xAL:FreeTextAddress>
            </xAL:Address>
          </core:xalAddress>
        </core:Address>
      </bldg:address>
    </bldg:Building>
  </core:cityObjectMember>
</core:CityModel>
```

그 외 상세주소가 포함된 도로명주소나 지번은 아래와 같이 입력한다.

**<표 Ⅲ.3-2> 상세주소 포함 도로명주소 및 지번의 자유 텍스트 xAL 건물 주소의 GML 예**

```
      <bldg:address>
        <core:Address>
          <!--
          경상북도 구미시 1공단로10길 53-31, 다산아파트동 101호 (공단동, 다산아파트,세아아파트)      도로명주소
          -->
          <core:xalAddress>
            <xAL:Address>
              <xAL:FreeTextAddress>
                <xAL:AddressLine>대한민국</xAL:AddressLine>
                <xAL:AddressLine>경상북도 구미시</xAL:AddressLine>
                <xAL:AddressLine>1공단로10길 53-31</xAL:AddressLine>
                <xAL:AddressLine>다산아파트동 101호</xAL:AddressLine>
                <xAL:AddressLine>공단동, 다산아파트,세아아파트</xAL:AddressLine>
              </xAL:FreeTextAddress>
            </xAL:Address>
          </core:xalAddress>
        </core:Address>
      </bldg:address>
      <bldg:address>
        <core:Address>
          <!--
          경상북도 구미시 공단동 265-11 다산아파트,세아아파트 (다산아파트동 101호)      지번
          -->
          <core:xalAddress>
            <xAL:Address>
              <xAL:FreeTextAddress>
                <xAL:AddressLine>대한민국</xAL:AddressLine>
                <xAL:AddressLine>경상북도 구미시 공단동</xAL:AddressLine>
                <xAL:AddressLine>265-11</xAL:AddressLine>
                <xAL:AddressLine>다산아파트동 101호</xAL:AddressLine>
                <xAL:AddressLine>다산아파트,세아아파트</xAL:AddressLine>
              </xAL:FreeTextAddress>
            </xAL:Address>
          </core:xalAddress>
        </core:Address>
      </bldg:address>
```

<!-- hwpx:pagebreak -->
## 부록 Ⅳ 참조구현 안내 [개정 추가]

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

이 표준은 참조구현을 공개하지 아니한다. 향후 공개하는 경우 이 부록에 위치·언어·라이선스를 적고, 참조구현은 표준의 일부가 아니며 협회는 그 내용에 대하여 보증하지 아니한다는 문구를 함께 둔다(운영요령 제19조의3제8항).

<!-- hwpx:pagebreak -->
## 부록 Ⅴ 원 표준 대비 교정 사항 [개정 추가]

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

원 표준의 현행 진단에서 확인된 정합성 결함(2건 — 인용표준 분류 오류 1건(GeoSPARQL을 참고문헌에 둠), 좌표계 EPSG 코드 표기 불일치 1건)을 이 개정에서 본문·부속서로 교정했다. 교정 결과는 자가점검표 2부에 적었다.

요소 정의표를 원 표준 5·6절과 부속서 B에 대조하여 다음을 바로잡았다.

| 구분 | 종전 초안 | 교정 |
|---|---|---|
| 요소 범위 | "29개 전체"로 적었으나 <표 5-4>의 `dtmObjName`(연계 지도 지형지물 이름, 의무)이 빠지고, 부속서 A 코드리스트 8종 가운데 건물 분류·용도 2종만 이름으로 두고 값은 수록하지 않음 | <표 5-4> 13개·<표 5-6> 8개 속성과 코드리스트 8종을 모두 옮겨 객체 8개·요소 27개로 규정. 코드리스트는 6.3에 코드값·명칭을 전부 수록하고 부속서 C `sh:in`으로 검증 |
| 필수 여부 | `dtmName`·`dtmCode`·`creationDate`·`updateDate`를 선택으로 기재 | 원 표준대로 의무(필수) |
| 다중성 | `geometryType`·`visValue`를 최대 1로 기재 | 원 표준 최대발생횟수(N)대로 여러 개 |
| `geometryType` 값 | 점·선·면 닫힌 목록(sh:in) | 원 표준은 "점·선·면과 같이" 적도록 하므로 닫힌 목록으로 두지 않음 |
| `creationDate`·`updateDate` IRI | `dct:created`·`dct:modified` — 객체 자체의 생성·갱신일로 읽힘 | 원 표준의 뜻(연계된 지도의 생성·최종 갱신일자)을 지키기 위해 자체 정의 `dln:mapCreationDate`·`dln:mapUpdateDate`로 옮김 |
| Dynamizer의 `cityObjectMemberId` | `dct:identifier` — Dynamizer 자신의 식별자로 읽힘 | 원 표준의 뜻(공공데이터가 연계되는 객체의 ID)대로 형식 범위 @context로 자체 정의 `dln:linkedCityObjectId`에 매핑 |
| 코드 요소 | `BuildingClass`·`BuildingUsage`를 별도 요소로 두고 @context에서 `"@type": "@vocab"`(값이 상대 IRI로 풀림) | CityGML 속성대로 `class`·`function`·`usage` 세 요소로 묶고 객체별 코드리스트를 적용. 값은 코드값 문자열 |
| 객체 | 건물·실·설치물·도시 시설물 4개. 부속서 C의 `dln:OpendataLink`는 @context에 없음 | 원 표준 <표 5-1>의 문·창(`Door`·`Window`)과 Dynamizer를 객체로 더하고, 기하 노드(`Geometry`)를 둠 |
| `zCoordinate` 형식 | 음수 불가 | 지하 위치를 위해 음수 허용 |
| 원 표준 5절 요구사항 | 요소 정의표에 반영하지 않음 | 6.4에 데이터 구축 요건(문·창 구현, 층 단위 구축, 실외 CCTV·소화전, AtomicTimeseries, CityGML 입력)으로 명시 |

원 표준 내부의 표기 불일치 — <표 5-4>의 'cityObjectMemberIId'(6.1.1은 cityObjectMemberId), 6.1.11의 'opendataID'(<표 5-6>은 opendataId), 부속서 A.8의 '개찰구' 중복(006·028), <표 5-5> 번호 중복(CityFurniture·Dynamizer)과 Dynamizer 요구사항의 의존성 표기(CityFurniture module) — 은 요소 이름을 6.1절·<표 5-6>에 맞추고 코드값은 원 표준 그대로 두었다.

> **[개정 대체]** 원 표준의 부록 Ⅳ-1~Ⅳ-6은 AI-Ready 개정으로 자유 작성 부록 Ⅳ·Ⅴ가 앞에 들어서므로 부록 Ⅵ-1~Ⅵ-6으로 번호를 바꾼다(내용은 원 표준과 같다).

<!-- hwpx:pagebreak -->
## 부록 Ⅵ-1 지식재산권 확약서 정보

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

아래에 기재된 지식재산권 확약서 이외에도 본 표준이 발간된 후 접수된 확약서가 있을 수 있으니, TTA 웹사이트에서 확인하시기 바랍니다.

해당 사항 없음.

<!-- hwpx:pagebreak -->
## 부록 Ⅵ-2 시험인증 관련 사항

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

#### Ⅰ-2.1 시험인증 대상 여부

해당 사항 없음.

#### Ⅰ-2.2 시험표준 제정 현황

해당 사항 없음.

<!-- hwpx:pagebreak -->
## 부록 Ⅵ-3 본 표준의 연계(family) 표준

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

해당 사항 없음.

<!-- hwpx:pagebreak -->
## 부록 Ⅵ-4 참고 문헌

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

아래 기재된 참고 문헌의 발간일이 기재된 경우, 해당 표준(문서)의 해당 버전에 대해서만 유효하며, 연도를 표시하지 않은 경우에는 해당 표준(권고)의 최신 버전을 따른다.

[1] 산업표준심의회, KS X 6807:2022 지리정보 – 디지털 트윈국토 –  참조모델, 2022

[2] 산업표준심의회, KS X 6808-1:2022 지리정보 – 디지털 트윈국토 건물 – 제1부: 데이터 모델, 2022

[3] 산업표준심의회, KS X 6808-4:2022 지리정보 – 디지털 트윈국토 건물 – 제4부: 데이터 제품 사양, 2022

[4] OGC, OGC City Geography Markup Language (CityGML) Part 1: Conceptual Model Standard(20-010), 2021, https://docs.ogc.org/is/20-010/20-010.html

[5] OGC, OGC City Geography Markup Language (CityGML) Part 2: GML Encoding Standard(21-006r2), 2023, https://docs.ogc.org/is/21-006r2/21-006r2.html

[6] SIG3D, Modeling Guide for 3D Objects Part 2: Modeling of Buildings (LoD1, LoD2, LoD3), 2017

[7] TTA, TTAR-10.0129 3차원 건물 데이터 모델을 위한 도시 지형 마크업 언어 프로파일링(기술보고서), 2020

[8] TTA, TTAK.KO-10.1292 실내 공간 데이터 모델, 2021

[9] CityGML 3.0 GML 인코딩 GitHub, https://github.com/opengeospatial/CityGML3.0-GML-Encoding (접속일 2024.8.25.)

[10] OASIS 문서 저장소, OASIS documentation repository, https://docs.oasis-open.org/ciq/v3.0/cs02/xsd/default/examples/xAL/

[11] SIG3D 코드리스트, https://www.sig3d.org/codelists/citygml/2.0/ (접속일 2024.8.25.)

[12] 공공데이터포털, opendata.go.kr

[13] 디지털트윈국토 웹사이트, 연속수치지형도 건물, https://www.vworld.kr/dtmk/dtmk_ntads_s002.do?searchKeyword=건물&searchOrganization=&searchBrmCode=&searchTagList=&searchFrm=&pageIndex=1&gidmCd=&gidsCd=&sortType=00&svcCde=MK&dsId=30162&listPageIndex=2

[14] 디지털트윈국토 웹사이트, GIS건물통합정보, https://www.vworld.kr/dtmk/dtmk_ntads_s002.do?svcCde=NA&dsId=18

[15] 디지털트윈국토 웹사이트, 건물통합정보 마스터, https://www.vworld.kr/dtmk/dtmk_ntads_s002.do?searchKeyword=%EA%B1%B4%EB%AC%BC%ED%86%B5%ED%95%A9%EC%A0%95%EB%B3%B4_%EB%A7%88%EC%8A%A4%ED%84%B0&searchOrganization=&searchBrmCode=&searchTagList=&searchFrm=&pageIndex=1&gidmCd=&gidsCd=&sortType=00&svcCde=MK&dsId=30524&listPageIndex=1

[16] 주소기반산업지원서비스 웹사이트, 주소정보기본도, https://business.juso.go.kr/addrlink/elctrnMapProvd/geoDBDwldList.do?menu=도로명 주소%20전자지도

[17] 국토교통부, 「실내공간정보 구축 작업규정」(국토교통부고시 제2021-1445호),

[18] 브이월드, 국가중점데이터_컬럼정의서(24.08.02)), 2024

[19] 브이월드, 연속수치지형도 데이터베이스 설계서(Ver 5.1.9.)), 2017

<!-- hwpx:pagebreak -->
## 부록 Ⅵ-5 영문표준 해설서

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

해당 사항 없음.

<!-- hwpx:pagebreak -->
## 부록 Ⅵ-6 표준의 이력

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

| 판수 | 채택일 | 표준번호 | 내용 | 담당 위원회 |
|---|---|---|---|---|
| 제1판 | 2024.12.06 | 제정<br>TTAK.KO-10.1510 | - | 공간정보<br>프로젝트그룹<br>(PG409) |
