# TTAK.KO-11.0310 AI-Ready 개정 표준초안(개정부) — JSON 형태의 자율주행 학습용 데이터 품질 검증 지침 — 정확성 및 다양성
정보통신단체표준(국문표준) · TTAK.KO-11.0310 · 제정 2022.12.07 · AI-Ready 개정 제안 · 소관 PG604 (소프트웨어 품질평가) · 에디터 에스에스엘㈜

> 이 초안은 **AI-Ready 개정부 중심**으로 작성되었다. 원 표준의 도메인 본문(적용범위·용어·요소 상세)은 원 표준을 계승·참조하고, AI-Ready 개정으로 새로 추가·강화되는 부분 — 인용 표준 보강(2절), 요소 정의표의 정의·전역 어휘 식별자(4절), 기계가독 부속서(5절·부속서), 참조구현 안내(부록) — 을 실제로 채웠다. 절 번호와 양식은 「정보통신단체표준 작성지침(TTAR-09.0040)」과 그 AI-Ready 개정안(6.5.3·6.5.7·6.6·6.7)을 따른다.

> **작성 주체.** 요소 정의표의 전역 어휘 식별자(IRI) 매핑과 모든 부속서는 **에디터**가 제안 단계의 「기계가독 산출물 선언서」(별지 제11-1호서식)에 따라 작성했다(운영요령 제19조의3제1항, 작성지침 6.5.7). 별도의 공동 에디터(어휘 전문가)를 두지 아니한다. 선언과의 일치는 상정 시 자가점검표(별지 제21-1호서식) 3부에서 확인한다.

## 서문

이 표준은 「JSON 형태의 자율주행 학습용 데이터 품질 검증 지침 — 정확성 및 다양성」의 개정판이다. 원 표준(제정 2022.12.07)의 적용범위와 데이터 구조를 계승하되, 데이터를 사람과 기계가 함께 읽을 수 있도록 각 데이터 요소의 의미를 전역 어휘 식별자(IRI)에 매핑하고, 그 매핑을 JSON-LD @context로 배포하며, 값 제약·출처·품질·이용조건을 기계가독 부속서로 제공한다. 이로써 이 표준을 따르는 데이터는 별도 해석 없이 상호운용·검증·재이용이 가능해진다.

**AI-Ready 목표 수준** — 기술 대상 프로파일 ④ 품질 지표 · 필수 시맨틱 · 신태틱 (= L1) · 권장 + 품질 (DQV). (근거: 첨부 「기계가독 산출물 선언서」 및 「AI-Ready 자가점검표」)

## 1. 적용범위

이 표준은 「JSON 형태의 자율주행 학습용 데이터 품질 검증 지침 — 정확성 및 다양성」이 규정하는 데이터의 요소·구조·값 형식을 계승하며(원 표준 1절 참조), 그 데이터 요소를 전역 어휘에 매핑하여 기계가독 형식으로 배포하기 위한 요소 정의·인용 표준·부속서 구성을 규정한다. 원 표준의 도메인 규정은 변경 없이 유지되고, 이 개정은 그 위에 기계가독 계층을 더한다.

## 2. 인용 표준

다음 표준·어휘는 이 표준의 적용에 필수적이며, 본문에서 인용되는 범위에서 이 표준의 일부를 구성한다. 선언서 2에서 선언한 외부 어휘를 **모두** 등재한다(작성지침 6.5.3 · 운영요령 제19조제1항제9호). 종전에 참고 문헌에 두었던 어휘도 요소 의미가 규범적으로 의존하므로 인용 표준으로 올린다.

| 인용 표준 · 어휘 | 발행 주체 | 이 표준에서의 용도(접두어) | 사용 방식 |
|---|---|---|---|
| TTAK.KO-10.1339 지도학습을 위한 데이터 품질 관리 요구사항 (2021.12) | TTA | 데이터 구축 단계 품질지표 · 통계적 충분성·균일성의 정의 출처(원 표준 인용 표준) | 원 표준 인용 표준 계승 |
| TTAK.KO-11.0262/R1 자율주행 인지 소프트웨어 평가를 위한 객체 속성 정의 (2020.12.10) | TTA | 어노테이션의 객체 분류·속성 정보(`label`·`attributes`)의 기준(원 표준 인용 표준) | 원 표준 인용 표준 계승 |
| JSON-LD 1.1 | W3C | 요소↔IRI 매핑의 규범 직렬화(부속서 A) | 직렬화 규격 |
| RDF 1.1 Turtle | W3C | 부속서 B·C의 규범 직렬화(.ttl) | 직렬화 규격 |
| Data Quality Vocabulary (DQV) | W3C | dqv: 품질 측정·지표·차원 | IRI로 가리킴 |
| Data Catalog Vocabulary (DCAT) 3 | W3C | dcat: 데이터세트·배포본 | IRI로 가리킴 |
| DCMI Metadata Terms | DCMI | dct: 식별자·데이터명·생성일·준거·포함·설명 | IRI로 가리킴 |
| SKOS Simple Knowledge Organization System | W3C | skos: 품질 지표·차원의 표시명·정의·ISO/IEC 5259-2 정렬(부속서 C) | IRI로 가리킴 |
| Shapes Constraint Language (SHACL) | W3C | sh: 형상 적합성 · 값 검증 언어(부속서 B) | 검증 언어 규격 · IRI로 가리킴 |
| Web Annotation Data Model | W3C | oa: 어노테이션(객체) | IRI로 가리킴 |
| XML Schema Part 2: Datatypes | W3C | xsd: 데이터 유형(리터럴) | IRI로 가리킴 |
| ISO/IEC 5259-2 (데이터 품질 — 데이터 품질 측도) | ISO/IEC | 품질 차원 정렬(부속서 C) | 차원 이름·번호를 가리킴(정의문 전재 없음) |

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

이 절이 AI-Ready 개정의 핵심이며, 모든 기계가독 부속서가 파생되는 원천이다. 원 표준은 요소를 번호로 나열하지 않고 세 곳에서 내용을 규정한다 — ① 부록 Ⅰ <표 Ⅰ.1-1>의 JSON 스키마 사전규격 예시(7행: annotations · attributes(자동차) · id · label · type · size(height) · size(width)), ② 5·6절의 품질지표(지표 4 · 차원 2 · 오류율 산식 · 품질목표 99% · 검증 단계 6 · 오류 구분 5 · 검증기준 6), ③ 부록 Ⅰ.2·Ⅰ.3의 분석 결과 항목 16개(데이터명 · 제공된 파일 수 · 오류 파일 수 · 총 분류체계, <표 Ⅰ.2-1> 5열, <표 Ⅰ.2-2> 3열, <표 Ⅰ.3> 4열). 이 표준은 이를 빠짐없이 **객체 9개와 요소 38개**, 그리고 4.5의 품질 지표 5개 · 품질 차원 2개 · 코드 목록으로 규정한다(<표 4-1>의 '원 표준 근거'). 원 표준에 없던 요소는 `datasetId`·`created`·`distribution`·`shape` 넷이며 AI-Ready 개정으로 신설했다.

컬럼이 14개로 많으므로 <표 6-5>의 허용에 따라 표를 셋으로 나누었다 — <표 4-1>은 요소의 의미(요소 이름·표시명·정의·기본값·예시), <표 4-2>는 값의 형식(데이터 유형·값 영역·다중성·필수 여부·단위), <표 4-3>은 어휘 바인딩(출처·버전·전역 어휘 식별자·비고)이다. 세 표는 요소 이름으로 이어진다.

> **작성 원칙.** 정의는 원 표준의 용어 정의(3절)·지표 정의(<표 6-1>·<표 6-2>)·사전규격의 설명을 이 표준의 말로 계승하고, 외부 어휘의 정의문은 옮겨 적지 않는다(작성지침 6.5.3). 예시는 원 표준 부록 Ⅰ에서 가져왔다. 어노테이션 요소의 필수 여부는 <표 Ⅰ.1-1>의 필수값 여부(Y)를 따르며, 같은 표의 Null 불가(N)는 4.6에 규정한다. 요소 이름은 원 표준 JSON의 Key를 그대로 쓴다(예: `size(height)`). 다중성은 한 객체에 올 수 있는 **최대 개수**이고, 최소 개수는 필수 여부를 따른다(필수이면 1개 이상).

> **예시 사전규격의 지위.** 원 표준 6.3.4에 따라 JSON 스키마 사전규격은 데이터 획득 단계에서 활용 목적에 맞게 데이터별로 정한다. 원 표준은 부록 Ⅰ에 그 예시를 보였다. 이 표준은 그 예시를 어노테이션 요소의 기준으로 규정하고, 유효값·허용범위(label · attributes · type · size)는 '예시 사전규격'으로 표시한다. 데이터별 사전규격을 정하면 그 값으로 바꾸어 적용한다(4.6).

> **개정부 초안의 범위.** 14개 컬럼을 모두 채웠다. 예시 데이터 인스턴스는 부속서 C에 원 표준 부록 Ⅰ의 분석 예시로 수록했다.

### 4.1 객체(클래스)

요소가 소속되는 객체다. 객체는 값을 갖지 않으므로 다중성·필수 여부는 해당 없음이다.

| 객체 이름 | 표시명 | 정의 | 원 표준 근거 | 출처 | 전역 어휘 식별자(IRI) |
|---|---|---|---|---|---|
| `Dataset` | 데이터세트 | 품질 검증의 대상이 되는 자율주행 데이터(구축이 완료된 JSON 형태의 라벨 데이터 묶음). 구문적 정확성과 통계적 충분성·균일성을 전수검사로 검증한다. | 5.1 검증 대상 · 부록 Ⅰ.2·Ⅰ.3 '데이터명' | Data Catalog Vocabulary (DCAT) 3 | `http://www.w3.org/ns/dcat#Dataset` |
| `LabelData` | 라벨 데이터 | 원천데이터에 라벨이 부착된 데이터로, 참값·파일형식·해상도 등의 속성과 설명·주석 등의 스키마 정보를 포함하는 반정형 데이터. 이 표준에서는 JSON 파일 1건이다. | 3.1 라벨 데이터 · 부록 <표 Ⅰ.1-2> | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/adq#LabelData`) |
| `Annotation` | 어노테이션 | 라벨 데이터의 `annotations` 배열을 이루는 항목 하나. 인지 대상 객체 하나에 대한 분류·속성·어노테이션 타입·크기를 담는다. | 부록 <표 Ⅰ.1-1> 레벨1 annotations(object) | Web Annotation Data Model | `http://www.w3.org/ns/oa#Annotation` |
| `QualityMeasurement` | 품질 측정 | 품질 지표 하나를 데이터세트에 적용해 얻은 측정 결과 하나. | 6.4 정확성·다양성 분석 결과 | Data Quality Vocabulary (DQV) | `http://www.w3.org/ns/dqv#QualityMeasurement` |
| `Metric` | 품질 지표 | 데이터 품질을 정량적으로 검증하는 지표. 이 표준이 정한 지표는 4.5의 품질 지표 목록과 같다. | 5.3 검증지표 · <표 6-1> · <표 6-2> | Data Quality Vocabulary (DQV) | `http://www.w3.org/ns/dqv#Metric` |
| `Dimension` | 품질 차원 | 품질 지표를 묶는 품질 특성. 이 표준은 데이터 정확성과 데이터 다양성 두 차원을 둔다(4.5). | <표 6-1> 데이터 정확성 · <표 6-2> 데이터 다양성 | Data Quality Vocabulary (DQV) | `http://www.w3.org/ns/dqv#Dimension` |
| `ErrorCount` | 오류 집계 | 구문적 정확성 검증 결과를 검증기준별로 집계한 한 행. 오류 구분·검증기준·오류 수·오류 세부항목 비율로 이루어진다. | 6.3.2 <표 6-4> · 부록 <표 Ⅰ.2-1> | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/adq#ErrorCount`) |
| `ErrorRecord` | 오류 내역 | 구문적 정확성 검증에서 발견된 오류 하나의 내역. 파일명·오류 필드·검증기준으로 이루어진다. | 부록 <표 Ⅰ.2-2> 주요 오류 내역 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/adq#ErrorRecord`) |
| `ClassDistribution` | 분포 분석 | 통계적 충분성·균일성 검증을 위해 클래스(Key)의 분류체계(Value)별 데이터 수와 비율을 산출한 한 행. | 6.4.2 · 부록 <표 Ⅰ.3-1>·<표 Ⅰ.3-2> | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/adq#ClassDistribution`) |

### 4.2 요소 — 정의 <표 4-1>

각 요소의 의미를 **이 표준의 말로** 적는다(작성지침 6.5.7 <표 6-5> '정의'). 코드 값과 품질 지표·차원은 4.5에 수록했다.

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `datasetId` | 데이터세트 식별자 | 검증 대상 데이터세트를 가리키는 식별자. | 해당 없음 | `https://example.org/adq/autonomous-dataset` | AI-Ready 개정으로 신설 |
| `title` | 데이터명 | 검증 대상 데이터세트의 이름. | 해당 없음 | 자율자동차 안전 위험 시설물 데이터 | 부록 Ⅰ.2·Ⅰ.3 '데이터명' |
| `created` | 생성일 | 데이터세트가 구축 완료된 날짜. | 해당 없음 | 2022-01-11 | AI-Ready 개정으로 신설 |
| `distribution` | 배포본 | 데이터세트를 내려받거나 접근할 수 있는 배포 형태. | 해당 없음 | `https://example.org/adq/autonomous-dataset.zip` | AI-Ready 개정으로 신설 |
| `conformsTo` | 준거 스키마 | 데이터세트의 라벨 데이터가 따르는 JSON 스키마 사전규격 또는 이 표준. | 해당 없음 | `https://example.org/adq/schema-spec.json` | 6.3.4 JSON 스키마 사전규격 |
| `hasLabelData` | 라벨 데이터 포함 | 데이터세트를 이루는 라벨 데이터(JSON 파일). | 해당 없음 | `https://example.org/adq/20211222_151357_맑음_오후_1774.json` | 5.1 · 3.1 라벨 데이터 |
| `fileCount` | 제공된 파일 수 | 검증을 위해 제공된 라벨 데이터 파일의 수. 오류율 산식의 검사 총 건수가 된다. | 해당 없음 | 10000 | 부록 Ⅰ.2 '제공된 파일 수' · 6.3.1 계산식(검사 총 건수) |
| `errorFileCount` | 오류 파일 수 | 구문적 정확성 검증에서 오류가 하나 이상 발견된 파일의 수. 오류율 산식의 오류 건수가 된다. | 해당 없음 | 500 | 부록 Ⅰ.2 '오류 파일 수' · 6.3.1 계산식(오류 건수) |
| `classCount` | 총 분류체계 수 | 데이터세트에 정의된 분류체계(카테고리)의 수. | 해당 없음 | 7 | 부록 Ⅰ.3 '총 분류체계' |
| `hasQualityMeasurement` | 품질 측정 | 데이터세트에 대해 수행한 품질 측정 결과. | 해당 없음 | 구문적 정확성 측정 `ex:m-accuracy` | 6.4 정확성·다양성 분석 |
| `hasErrorCount` | 오류 집계 | 데이터세트의 구문적 정확성 검증 결과를 검증기준별로 집계한 행. | 해당 없음 | <표 Ⅰ.2-1>의 각 행 | 6.4.1 · 부록 <표 Ⅰ.2-1> |
| `hasErrorRecord` | 오류 내역 | 데이터세트의 구문적 정확성 검증에서 발견된 주요 오류의 내역. | 해당 없음 | <표 Ⅰ.2-2>의 각 행 | 부록 <표 Ⅰ.2-2> |
| `hasClassDistribution` | 분포 분석 | 데이터세트의 클래스(Key)별 분류체계(Value) 분포 분석 결과 행. | 해당 없음 | <표 Ⅰ.3-1>·<표 Ⅰ.3-2>의 각 열 | 6.4.2 · 부록 <표 Ⅰ.3-1>·<표 Ⅰ.3-2> |
| `shape` | 형상 적합 | 데이터세트가 부속서 B의 SHACL 형상 검증을 통과했는지 여부. | 해당 없음 | true | AI-Ready 개정으로 신설 |
| `annotations` | 어노테이션 | 라벨 데이터가 담는 어노테이션의 배열. 원 표준 JSON 스키마 사전규격의 레벨1 객체다. | 해당 없음 | `"annotations": [ { … } ]` | 부록 <표 Ⅰ.1-1> 레벨1 annotations |
| `attributes` | 속성 | 객체 소분류(또는 속성값). 클래스(객체 대분류)를 Key로, 그 소분류를 Value로 하는 객체로 적는다. | 해당 없음 | `{ "자동차": "버스" }` | 부록 <표 Ⅰ.1-1> 레벨2 attributes · 레벨3 자동차(string, 필수, Null 불가) |
| `id` | 어노테이션ID | 어노테이션을 구별하는 식별 문자열. | 해당 없음 | TTA-001 | 부록 <표 Ⅰ.1-1> id(string, 필수, Null 불가) |
| `label` | 객체 대분류 | 어노테이션이 가리키는 객체의 대분류(클래스). | 해당 없음 | 자동차 | 부록 <표 Ⅰ.1-1> label(string, 필수, Null 불가) |
| `type` | 어노테이션 타입 | 어노테이션의 표현 방식. | 해당 없음 | Bbox | 부록 <표 Ⅰ.1-1> type(string, 필수, Null 불가) |
| `size(height)` | 이미지 높이 | 이미지의 높이. | 해당 없음 | 200 | 부록 <표 Ⅰ.1-1> size(height)(int, 필수, Null 불가) |
| `size(width)` | 이미지 너비 | 이미지의 너비. | 해당 없음 | 300 | 부록 <표 Ⅰ.1-1> size(width)(int, 필수, Null 불가) |
| `isMeasurementOf` | 측정 지표 | 측정이 적용한 품질 지표. | 해당 없음 | `adq:SyntacticAccuracy` | 5.3 · <표 6-1> · <표 6-2> |
| `value` | 측정값 | 품질 지표를 적용해 얻은 값. 값의 범위와 단위는 지표에 따른다(4.6). | 해당 없음 | 0.95 (구문적 정확성) · 5.0 (오류율) | 6.3.1 계산식 · 부록 <표 Ⅰ.2-1> |
| `computedOn` | 측정 대상 | 측정을 수행한 데이터세트. | 해당 없음 | `ex:autonomous-dataset` | 6.4 (전수검사 대상) |
| `description` | 측정 설명 | 측정 결과에 대한 설명. | 해당 없음 | 제공 10,000건 중 오류 500건 | 부록 Ⅰ.2 |
| `hasDimension` | 품질 차원 | 품질 지표가 속하는 품질 차원. | 해당 없음 | `adq:AccuracyDimension` | <표 6-1> · <표 6-2> 구분 |
| `verificationStep` | 검증 단계 | 품질 지표를 검증하는 세부 프로세스. 구문적 정확성은 JSON 구조 분석·Data type 분석·Value 유효범위 검사로, 통계적 충분성·균일성은 Key, Value 분석·Value 분류 및 통계·통계 및 오류 정리로 검증한다. | 해당 없음 | JSON 구조 분석 | 5.2 <표 5-1> · 6.3.1 <표 6-3> · 6.3.3 <표 6-5> |
| `qualityTarget` | 품질목표 | 품질 지표가 달성해야 하는 최솟값. 구문적 정확성의 품질목표는 0.99(99% 이상)다. 통계적 충분성·균일성은 데이터별로 전문가 자문을 거쳐 정한다. | 해당 없음 | 0.99 (구문적 정확성) | 6.3.1 <표 6-3> 품질목표 · 6.4.1 |
| `errorCategory` | 오류 구분 | 구문적 정확성 오류의 범주(품질목표). 파일 오류·데이터 구조 오류·데이터 입력값 오류·데이터 형식 오류·기타 오류의 다섯이다. | 해당 없음 | 데이터 입력값 오류 | 6.3.2 <표 6-4> 품질목표 · <표 Ⅰ.2-1> 오류 구분 |
| `criterion` | 검증기준 | 오류 데이터를 도출하는 검증기준. 비정상적인 JSON 파일이라 열리지 않으면 파일 오류, 필수 Key가 없으면 필수 Key 오류, Value가 설정한 유효값이 아니면 Value 유효값 오류, 숫자 Value가 설정한 유효 범위를 벗어나면 Value 유효 범위 오류, Value의 타입이 틀리면 Value 타입 오류, 그 밖의 오류는 기타 오류다. | 해당 없음 | Value 유효 범위 오류 | 6.3.2 <표 6-4> 검증기준·오류내용 · <표 Ⅰ.2-2> 오류 구분 |
| `errorCount` | 오류 수 | 검증기준에 해당하는 오류의 수. | 해당 없음 | 350 | <표 Ⅰ.2-1> 오류 수(개) |
| `errorRatio` | 오류 세부항목 비율 | 전체 오류 가운데 이 검증기준의 오류가 차지하는 비율. | 해당 없음 | 70.0 | <표 Ⅰ.2-1> 오류 세부항목 비율 |
| `fileName` | 파일명 | 오류가 발견된 라벨 데이터 파일의 이름. | 해당 없음 | 20211222_151357_맑음_오후_1774.json | <표 Ⅰ.2-2> 파일명 |
| `errorField` | 오류 필드 | 오류가 발견된 필드의 Key 경로. | 해당 없음 | annotation.bbox · images.collect_time | <표 Ⅰ.2-2> 오류 필드 |
| `classKey` | 클래스 Key | 분포를 산출한 클래스의 Key 경로. | 해당 없음 | info.is_scripted · description.violation_type | <표 Ⅰ.3-1>·<표 Ⅰ.3-2> ID |
| `category` | 분류체계 | 클래스 Key의 값(분류체계·카테고리) 하나. | 해당 없음 | 실증영상 · 신호 위반 | <표 Ⅰ.3-1>·<표 Ⅰ.3-2> 분류체계 |
| `dataCount` | 데이터 수 | 분류체계에 해당하는 데이터의 수. | 해당 없음 | 6500 | <표 Ⅰ.3-1>·<표 Ⅰ.3-2> 데이터 수(건) |
| `ratio` | 비율 | 클래스 Key 전체 데이터 가운데 분류체계의 데이터가 차지하는 비율. | 해당 없음 | 65.0 | <표 Ⅰ.3-1>·<표 Ⅰ.3-2> 비율 |

### 4.3 요소 — 값의 형식 <표 4-2>

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `datasetId` | 데이터세트 식별자 | 식별자(IRI) | 제한 없음 | 최대 1 | 데이터세트 필수 | 해당 없음 |
| `title` | 데이터명 | 문자열 | 제한 없음 | 최대 1 | 데이터세트 선택(권장) | 해당 없음 |
| `created` | 생성일 | 날짜 | YYYY-MM-DD | 최대 1 | 데이터세트 선택 | 해당 없음 |
| `distribution` | 배포본 | 식별자(IRI) | 제한 없음 | 여러 개 | 데이터세트 선택 | 해당 없음 |
| `conformsTo` | 준거 스키마 | 식별자(IRI) | 제한 없음 | 여러 개 | 데이터세트 선택 | 해당 없음 |
| `hasLabelData` | 라벨 데이터 포함 | 식별자(IRI) | 제한 없음 | 여러 개 | 데이터세트 선택 | 해당 없음 |
| `fileCount` | 제공된 파일 수 | 정수 | 0 이상 | 최대 1 | 데이터세트 선택(권장) | 개 |
| `errorFileCount` | 오류 파일 수 | 정수 | 0 이상 | 최대 1 | 데이터세트 선택(권장) | 개 |
| `classCount` | 총 분류체계 수 | 정수 | 0 이상 | 최대 1 | 데이터세트 선택 | 종 |
| `hasQualityMeasurement` | 품질 측정 | 식별자(IRI) | 제한 없음 | 여러 개 | 데이터세트 필수 | 해당 없음 |
| `hasErrorCount` | 오류 집계 | 객체 | `ErrorCount` 객체 | 여러 개 | 데이터세트 선택 | 해당 없음 |
| `hasErrorRecord` | 오류 내역 | 객체 | `ErrorRecord` 객체 | 여러 개 | 데이터세트 선택 | 해당 없음 |
| `hasClassDistribution` | 분포 분석 | 객체 | `ClassDistribution` 객체 | 여러 개 | 데이터세트 선택 | 해당 없음 |
| `shape` | 형상 적합 | 불리언 | true · false | 최대 1 | 데이터세트 선택 | 해당 없음 |
| `annotations` | 어노테이션 | 객체 | `Annotation` 객체 | 여러 개 | 라벨 데이터 필수 | 해당 없음 |
| `attributes` | 속성 | 객체(클래스 Key → 소분류 값) | 버스 · 택시 · 트럭 · 자가용 (예시 사전규격) | 여러 개 | 어노테이션 필수 | 해당 없음 |
| `id` | 어노테이션ID | 문자열 | 제한 없음 | 최대 1 | 어노테이션 필수 | 해당 없음 |
| `label` | 객체 대분류 | 코드 | 자동차 (예시 사전규격) | 최대 1 | 어노테이션 필수 | 해당 없음 |
| `type` | 어노테이션 타입 | 코드 | Bbox · Seg (예시 사전규격) | 최대 1 | 어노테이션 필수 | 해당 없음 |
| `size(height)` | 이미지 높이 | 정수 | 200~400 (예시 사전규격) | 최대 1 | 어노테이션 필수 | 원 표준에 명시 없음 |
| `size(width)` | 이미지 너비 | 정수 | 300~600 (예시 사전규격) | 최대 1 | 어노테이션 필수 | 원 표준에 명시 없음 |
| `isMeasurementOf` | 측정 지표 | 코드(IRI) | 4.5 목록 | 최대 1 | 품질 측정 필수 | 해당 없음 |
| `value` | 측정값 | 수 | 지표에 따름(4.6) | 최대 1 | 품질 측정 필수 | 지표에 따름 — 구문적 정확성은 비율(0~1), 오류율은 %(0~100) |
| `computedOn` | 측정 대상 | 식별자(IRI) | 제한 없음 | 최대 1 | 품질 측정 선택(권장) | 해당 없음 |
| `description` | 측정 설명 | 문자열 | 제한 없음 | 최대 1 | 품질 측정 선택 | 해당 없음 |
| `hasDimension` | 품질 차원 | 코드(IRI) | 4.5 목록 | 최대 1 | 품질 지표 필수 | 해당 없음 |
| `verificationStep` | 검증 단계 | 코드 | JSON 구조 분석 · Data type 분석 · Value 유효범위 검사 · Key, Value 분석 · Value 분류 및 통계 · 통계 및 오류 정리 | 여러 개 | 품질 지표 선택(권장) | 해당 없음 |
| `qualityTarget` | 품질목표 | 수 | 0~1 | 최대 1 | 품질 지표 선택 | 비율(0~1) |
| `errorCategory` | 오류 구분 | 코드 | 파일 오류 · 데이터 구조 오류 · 데이터 입력값 오류 · 데이터 형식 오류 · 기타 오류 | 최대 1 | 오류 집계 필수 | 해당 없음 |
| `criterion` | 검증기준 | 코드 | 파일 오류 · 필수 Key 오류 · Value 유효값 오류 · Value 유효 범위 오류 · Value 타입 오류 · 기타 오류 | 최대 1 | 오류 집계·오류 내역 필수 | 해당 없음 |
| `errorCount` | 오류 수 | 정수 | 0 이상 | 최대 1 | 오류 집계 필수 | 개 |
| `errorRatio` | 오류 세부항목 비율 | 수 | 0~100 | 최대 1 | 오류 집계 필수 | % |
| `fileName` | 파일명 | 문자열 | 제한 없음 | 최대 1 | 오류 내역 필수 | 해당 없음 |
| `errorField` | 오류 필드 | 문자열 | 제한 없음 | 최대 1 | 오류 내역 필수 | 해당 없음 |
| `classKey` | 클래스 Key | 문자열 | 제한 없음 | 최대 1 | 분포 분석 필수 | 해당 없음 |
| `category` | 분류체계 | 문자열 | 제한 없음 | 최대 1 | 분포 분석 필수 | 해당 없음 |
| `dataCount` | 데이터 수 | 정수 | 0 이상 | 최대 1 | 분포 분석 필수 | 건 |
| `ratio` | 비율 | 수 | 0~100 | 최대 1 | 분포 분석 필수 | % |

### 4.4 요소 — 어휘 바인딩 <표 4-3>

전역 어휘 식별자(IRI) 컬럼은 에디터가 선언서 2의 어휘 범위 안에서 작성했다. 기존 어휘에 대응 용어가 없는 요소는 '자체 정의'로 적고 비고에 이 표준의 네임스페이스(`https://std.tta.or.kr/ns/adq#`)의 IRI를 밝힌다. 직렬화 키(@context의 키)는 요소 이름과 같다.

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `datasetId` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/identifier` | 해당 없음 |
| `title` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/title` | 해당 없음 |
| `created` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/created` | 해당 없음 |
| `distribution` | Data Catalog Vocabulary (DCAT) 3 | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/dcat#distribution` | 해당 없음 |
| `conformsTo` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/conformsTo` | 해당 없음 |
| `hasLabelData` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/hasPart` | 해당 없음 |
| `fileCount` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#fileCount` |
| `errorFileCount` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#errorFileCount` |
| `classCount` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#classCount` |
| `hasQualityMeasurement` | Data Quality Vocabulary (DQV) | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/dqv#hasQualityMeasurement` | 해당 없음 |
| `hasErrorCount` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 값은 `ErrorCount` 객체. 네임스페이스 `https://std.tta.or.kr/ns/adq#hasErrorCount` |
| `hasErrorRecord` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 값은 `ErrorRecord` 객체. 네임스페이스 `https://std.tta.or.kr/ns/adq#hasErrorRecord` |
| `hasClassDistribution` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 값은 `ClassDistribution` 객체. 네임스페이스 `https://std.tta.or.kr/ns/adq#hasClassDistribution` |
| `shape` | Shapes Constraint Language (SHACL) | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/shacl#conforms` | 해당 없음 |
| `annotations` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 값은 `Annotation` 객체. 원 표준 표는 필수 표시를 하위 Key에 두었으며, 하위 Key가 모두 필수이므로 상위 배열도 필수로 둔다 |
| `attributes` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | Key는 클래스, Value는 인스턴스(5.2 <표 5-1> 주). 예시 사전규격의 유효값을 따른다 |
| `id` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/identifier` | 해당 없음 |
| `label` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#label`. 객체 분류는 TTAK.KO-11.0262/R1을 참조한다(6.3.4) |
| `type` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#annotationType` |
| `size(height)` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#sizeHeight`. 허용범위 200~400(예시 사전규격) |
| `size(width)` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#sizeWidth`. 허용범위 300~600(예시 사전규격) |
| `isMeasurementOf` | Data Quality Vocabulary (DQV) | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/dqv#isMeasurementOf` | 값은 4.5 품질 지표 목록의 IRI |
| `value` | Data Quality Vocabulary (DQV) | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/dqv#value` | 해당 없음 |
| `computedOn` | Data Quality Vocabulary (DQV) | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/dqv#computedOn` | 해당 없음 |
| `description` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/description` | 해당 없음 |
| `hasDimension` | Data Quality Vocabulary (DQV) | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/dqv#inDimension` | 값은 4.5 품질 차원 목록의 IRI |
| `verificationStep` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#verificationStep` |
| `qualityTarget` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#qualityTarget` |
| `errorCategory` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#errorCategory` |
| `criterion` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#verificationCriterion`. 오류 구분과의 대응은 4.6 |
| `errorCount` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#errorCount` |
| `errorRatio` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#errorRatio` |
| `fileName` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#fileName` |
| `errorField` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#errorField` |
| `classKey` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#classKey` |
| `category` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#category` |
| `dataCount` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#dataCount` |
| `ratio` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/adq#ratio` |

### 4.5 코드·열거값

코드 유형 요소의 허용값이다. 부속서 B의 SHACL 형상에서 `sh:in`으로 검증한다. 품질 지표와 품질 차원은 IRI로 적으며, 그 정의는 부속서 C에 기계가독 형식으로도 수록했다.

| 요소 | 허용값 | 원 표준 근거 |
|---|---|---|
| `label` | 자동차 (예시 사전규격) | <표 Ⅰ.1-1> label 유효값 |
| `attributes` | 버스 · 택시 · 트럭 · 자가용 (예시 사전규격, Key `자동차`) | <표 Ⅰ.1-1> attributes 유효값 |
| `type` | Bbox · Seg (예시 사전규격) | <표 Ⅰ.1-1> type 유효값 |
| `errorCategory` | 파일 오류 · 데이터 구조 오류 · 데이터 입력값 오류 · 데이터 형식 오류 · 기타 오류 | <표 6-4> 품질목표 |
| `criterion` | 파일 오류 · 필수 Key 오류 · Value 유효값 오류 · Value 유효 범위 오류 · Value 타입 오류 · 기타 오류 | <표 6-4> 검증기준 |
| `verificationStep` | JSON 구조 분석 · Data type 분석 · Value 유효범위 검사 · Key, Value 분석 · Value 분류 및 통계 · 통계 및 오류 정리 | <표 5-1> 프로세스 |

**품질 지표** (`isMeasurementOf`의 값, 객체 `Metric`)

| IRI | 표시명 | 품질 차원 | 검증 단계 | 품질목표 | 정의 | ISO/IEC 5259-2 정렬 |
|---|---|---|---|---|---|---|
| `adq:SyntacticAccuracy` | 구문적 정확성 | 데이터 정확성 | JSON 구조 분석 · Data type 분석 · Value 유효범위 검사 | 0.99 (99% 이상) | 라벨 데이터의 구조·속성·값이 사전에 정의한 구문 규칙(스키마의 데이터 형식·입력 범위·값)에 따라 누락 없이 정확하게 입력되어 있는 정도. 1 − 오류율/100으로 산출하며 품질목표는 99% 이상이다. | `iso5259:syntacticAccuracyRate` |
| `adq:ErrorRate` | 오류율 | 데이터 정확성 | JSON 구조 분석 · Data type 분석 · Value 유효범위 검사 | 해당 없음 | 구문적 정확성 검증에서 오류가 발생한 데이터의 비율. 오류율(%) = 오류 건수(데이터 수) ÷ 검사 총 건수(데이터 수) × 100. | 해당 없음 |
| `adq:SemanticAccuracy` | 의미적 정확성 | 데이터 정확성 | 해당 없음(이 표준에서 검증하지 않음) | 해당 없음 | 수집·정제된 데이터에 라벨링이 잘 수행되었는지 정확도·정밀도·재현율 등으로 확인하는 지표. 데이터 구축 단계에서 확인하며 이 표준에서는 검증하지 않는다. | 해당 없음 |
| `adq:StatisticalSufficiency` | 통계적 충분성 | 데이터 다양성 | Key, Value 분석 · Value 분류 및 통계 · 통계 및 오류 정리 | 데이터별 전문가 자문으로 선정 | 라벨에 명시되는 클래스와 인스턴스 등 특성 정보를 지도학습에 활용하기에 유의미한 수량으로 확보한 정도. 적정 기준은 자율주행 전문가 자문으로 데이터별로 정한다. | `iso5259:classCoverage` |
| `adq:StatisticalUniformity` | 통계적 균일성 | 데이터 다양성 | Key, Value 분석 · Value 분류 및 통계 · 통계 및 오류 정리 | 데이터별 전문가 자문으로 선정 | 클래스 분포도·인스턴스 분포도를 측정하여 클래스별 인스턴스 수량의 적정 비율을 확보한 정도. 데이터의 편향성을 방지하기 위한 지표이며, 적정 기준은 자율주행 전문가 자문으로 데이터별로 정한다. | `iso5259:classBalanceIndex` |

**품질 차원** (`hasDimension`의 값, 객체 `Dimension`)

| IRI | 표시명 | 정의 |
|---|---|---|
| `adq:AccuracyDimension` | 데이터 정확성 | 데이터가 학습에 쓰기에 정확한지를 보는 품질 차원. 의미적 정확성과 구문적 정확성으로 나뉜다. |
| `adq:DiversityDimension` | 데이터 다양성 | 데이터가 편향 없이 다양한지를 보는 품질 차원. 통계적 충분성·균일성을 뜻한다. |

### 4.6 형상 전체에 걸리는 값 제약

요소 하나에 대응하지 않는 규칙은 요소 정의표가 아니라 여기에 적고, SHACL 형상에서 `sh:or`·`sh:lessThanOrEquals` 등으로 표현한다.

| 적용 대상 | 값 범위 · 유효 조건 |
|---|---|
| 어노테이션의 모든 요소 | Null을 허용하지 않는다(<표 Ⅰ.1-1> Null N). JSON의 null은 값이 없는 것으로 보아 필수 Key 오류로 검출한다 |
| 예시 사전규격의 값 | `label`·`attributes`·`type`의 유효값과 `size(height)` 200~400 · `size(width)` 300~600은 원 표준 부록 Ⅰ 예시 사전규격의 값이다. 데이터별 JSON 스키마 사전규격(원 표준 6.3.4)을 정하면 부속서 B의 해당 `sh:in`·`sh:minInclusive`·`sh:maxInclusive`를 그 값으로 바꾼다 |
| `criterion` ↔ `errorCategory` | 검증기준과 오류 구분은 <표 6-4>대로 짝을 이룬다 — 파일 오류→파일 오류 · 필수 Key 오류→데이터 구조 오류 · Value 유효값 오류→데이터 입력값 오류 · Value 유효 범위 오류→데이터 입력값 오류 · Value 타입 오류→데이터 형식 오류 · 기타 오류→기타 오류 (sh:or) |
| `value` (측정값) | 구문적 정확성은 0~1, 오류율은 0~100(%) (지표별 sh:or) |
| 구문적 정확성의 품질목표 | 측정값이 0.99(99%) 미만이면 품질목표 미달이다. 부속서 B는 이를 경고(`sh:Warning`)로 보고하며, 미달이면 수집·정제·가공 단계를 재수행한다(원 표준 부록 Ⅱ) |
| 오류율 산식 | 오류율(%) = 오류 파일 수(`errorFileCount`) ÷ 제공된 파일 수(`fileCount`) × 100, 구문적 정확성 = 1 − 오류율/100. `errorFileCount`는 `fileCount`를 넘을 수 없다(sh:lessThanOrEquals) |
| 통계적 충분성·균일성 | 수치 기준을 이 표준이 정하지 않는다. 클래스·인스턴스 분포와 계산 방법의 적정 기준은 자율주행 전문가 자문으로 데이터별로 정한다(원 표준 <표 6-5> 주). 분포는 `ClassDistribution`으로 보고한다 |

## 5. 기계가독 산출물 및 부속서

이 표준을 따르는 데이터의 기계가독 표현은 다음 부속서로 제공한다(운영요령 제19조의3, 작성지침 6.6). 요소 정의표는 4절 본문이며 부속서가 아니다. 별표(★)는 이 표준의 기술 대상 프로파일에서 필수 산출물이다.

| 부속서 | 산출물 | 구성요소 | 형태 | 제공 파일 | 필수/권장 |
|---|---|---|---|---|---|
| 부속서 A | JSON-LD @context | ② 신태틱 | 병행형(작성지침 6.6 a) | `부속서/부속서A_TTAK.KO-11.0310_context.jsonld` | ★ 필수 |
| 부속서 B | SHACL 형상(값 제약 검증) | ③ 데이터 모델 | 병행형(작성지침 6.6 a) | `부속서/부속서B_TTAK.KO-11.0310_shapes.ttl` | 권장 |
| 부속서 C | DQV 품질 측도 | ⑥ 품질 측도 | 병행형(작성지침 6.6 a) | `부속서/부속서C_TTAK.KO-11.0310_quality.ttl` | 권장 |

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
| dqv | `http://www.w3.org/ns/dqv#` |
| dcat | `http://www.w3.org/ns/dcat#` |
| dct | `http://purl.org/dc/terms/` |
| skos | `http://www.w3.org/2004/02/skos/core#` |
| sh | `http://www.w3.org/ns/shacl#` |
| oa | `http://www.w3.org/ns/oa#` |
| adq | `https://std.tta.or.kr/ns/adq#` |
| xsd | `http://www.w3.org/2001/XMLSchema#` |

### A.3 수록본 (병행형 · 정본)

파일 `부속서/부속서A_TTAK.KO-11.0310_context.jsonld`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
{
  "$comment": "TTAK.KO-11.0310 부속서 A — JSON-LD @context (본 부속서는 표준 내용의 일부임). 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/. 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다(운영요령 제19조의3제2항). 근거: 운영요령 제19조의3제7항, 작성지침 6.6.",
  "http://purl.org/dc/terms/license": { "@id": "https://creativecommons.org/licenses/by/4.0/" },
  "@context": {
    "@version": 1.1,
    "dqv": "http://www.w3.org/ns/dqv#",
    "dcat": "http://www.w3.org/ns/dcat#",
    "dct": "http://purl.org/dc/terms/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "sh": "http://www.w3.org/ns/shacl#",
    "oa": "http://www.w3.org/ns/oa#",
    "adq": "https://std.tta.or.kr/ns/adq#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",

    "Dataset": "dcat:Dataset",
    "LabelData": "adq:LabelData",
    "Annotation": "oa:Annotation",
    "QualityMeasurement": "dqv:QualityMeasurement",
    "Metric": "dqv:Metric",
    "Dimension": "dqv:Dimension",
    "ErrorCount": "adq:ErrorCount",
    "ErrorRecord": "adq:ErrorRecord",
    "ClassDistribution": "adq:ClassDistribution",

    "datasetId": { "@id": "dct:identifier", "@type": "@id" },
    "title": "dct:title",
    "created": { "@id": "dct:created", "@type": "xsd:date" },
    "distribution": { "@id": "dcat:distribution", "@type": "@id" },
    "conformsTo": { "@id": "dct:conformsTo", "@type": "@id" },
    "hasLabelData": { "@id": "dct:hasPart", "@type": "@id" },
    "fileCount": "adq:fileCount",
    "errorFileCount": "adq:errorFileCount",
    "classCount": "adq:classCount",
    "hasQualityMeasurement": { "@id": "dqv:hasQualityMeasurement", "@type": "@id" },
    "hasErrorCount": { "@id": "adq:hasErrorCount", "@type": "@id" },
    "hasErrorRecord": { "@id": "adq:hasErrorRecord", "@type": "@id" },
    "hasClassDistribution": { "@id": "adq:hasClassDistribution", "@type": "@id" },
    "shape": "sh:conforms",
    "annotations": { "@id": "adq:hasAnnotation", "@container": "@set" },
    "attributes": { "@id": "adq:attributes", "@container": "@index" },
    "id": "dct:identifier",
    "label": "adq:label",
    "type": "adq:annotationType",
    "size(height)": "adq:sizeHeight",
    "size(width)": "adq:sizeWidth",
    "isMeasurementOf": { "@id": "dqv:isMeasurementOf", "@type": "@id" },
    "value": "dqv:value",
    "computedOn": { "@id": "dqv:computedOn", "@type": "@id" },
    "description": "dct:description",
    "hasDimension": { "@id": "dqv:inDimension", "@type": "@id" },
    "verificationStep": "adq:verificationStep",
    "qualityTarget": "adq:qualityTarget",
    "errorCategory": "adq:errorCategory",
    "criterion": "adq:verificationCriterion",
    "errorCount": "adq:errorCount",
    "errorRatio": "adq:errorRatio",
    "fileName": "adq:fileName",
    "errorField": "adq:errorField",
    "classKey": "adq:classKey",
    "category": "adq:category",
    "dataCount": "adq:dataCount",
    "ratio": "adq:ratio"
  },
  "_meta": {
    "standard": "TTAK.KO-11.0310",
    "title": "JSON 형태의 자율주행 학습용 데이터 품질 검증 지침 — 정확성 및 다양성",
    "profile": "④ 품질 지표",
    "note": "키는 원 표준 JSON 스키마 사전규격(부록 Ⅰ <표 Ⅰ.1-1>)의 Key를 그대로 쓴다. 품질은 dqv:QualityMeasurement로, 지표·차원은 부속서 C의 dqv:Metric·dqv:Dimension IRI로 가리킨다. 지표·차원 값은 adq: 접두어의 축약 IRI로 적는다(예: adq:SyntacticAccuracy). attributes는 클래스 Key를 색인으로 두는 @index 컨테이너다."
  }
}
```

### A.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서A_TTAK.KO-11.0310_context.jsonld` |
| 형식 | JSON-LD |
| 무결성 확인 값 | `sha256:aec8dc51533e501c3042e55f2a0e64aec92f76f3a2ca2ec8f2e4ada4e46cae99` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부속서 B SHACL 형상(값 제약 검증)

**(본 부속서는 표준 내용의 일부임)**

### B.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ③ 데이터 모델의 증빙이다.

### B.2 설계

4절 요소 정의표의 필수 여부·다중성·값 영역을 SHACL 형상으로 옮긴 것이다. 필수 여부와 다중성은 `sh:minCount`·`sh:maxCount`로, 값 범위는 `sh:minInclusive`·`sh:maxInclusive`로, 허용값(코드)은 `sh:in`으로, 길이·형식은 `sh:pattern`·`sh:minLength`·`sh:maxLength`로, 단위는 `sh:hasValue` 또는 `sh:in`으로 대응한다. 형상 전체에 걸리는 규칙(4.6)은 `sh:or`·`sh:lessThanOrEquals`로 표현한다. 원 표준 <표 6-4>의 검증기준은 필수 Key 오류 → `sh:minCount`, Value 유효값 오류 → `sh:in`, Value 유효 범위 오류 → `sh:minInclusive`·`sh:maxInclusive`, Value 타입 오류 → `sh:datatype`으로 대응하며, 파일 오류(열리지 않는 JSON)는 JSON-LD 파싱 단계에서 검출된다. 구문적 정확성의 품질목표(0.99) 미달은 데이터의 오류가 아니라 품질 판정이므로 `sh:severity sh:Warning`으로 보고한다. `label`·`attributes`·`type`·`size`의 허용값은 원 표준 부록 Ⅰ의 예시 사전규격이며 데이터별 사전규격으로 바꾸어 쓴다(4.6). 요소 정의표를 고치면 이 형상을 다시 생성한다.

### B.3 수록본 (병행형 · 정본)

파일 `부속서/부속서B_TTAK.KO-11.0310_shapes.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-11.0310 부속서 B — SHACL 형상(값 제약 검증)  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# SHACL 검증 스키마 — TTAK.KO-11.0310
# 4절 요소 정의표(원천)에서 생성: 필수 여부 → sh:minCount, 다중성(최대 1) → sh:maxCount, 코드(4.5) → sh:in,
# 데이터 유형·허용범위 → sh:datatype·sh:minInclusive·sh:maxInclusive, 형상 전체 규칙(4.6) → sh:or·sh:lessThanOrEquals.
# label·attributes·type의 sh:in과 size(height)·size(width)의 범위는 원 표준 부록 Ⅰ 예시 사전규격의 값이다(4.6).
# 오류기준 대응: 필수 Key 오류 → sh:minCount · Value 유효값 오류 → sh:in · Value 유효 범위 오류 → sh:min/maxInclusive · Value 타입 오류 → sh:datatype.

@prefix adq: <https://std.tta.or.kr/ns/adq#> .
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dct: <http://purl.org/dc/terms/> .
@prefix dqv: <http://www.w3.org/ns/dqv#> .
@prefix oa: <http://www.w3.org/ns/oa#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dct:license <https://creativecommons.org/licenses/by/4.0/> .

adq:DatasetShape a sh:NodeShape ; ;
  sh:targetClass dcat:Dataset ;
  sh:property [ sh:path dct:identifier ; sh:name "데이터세트 식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "데이터세트 식별자(dct:identifier): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:title ; sh:name "데이터명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터명(dct:title): 최대 1개" ] ;
  sh:property [ sh:path dct:created ; sh:name "생성일" ; sh:maxCount 1 ; sh:datatype xsd:date ; sh:message "생성일(dct:created): 최대 1개 · YYYY-MM-DD 날짜" ] ;
  sh:property [ sh:path dcat:distribution ; sh:name "배포본" ; sh:nodeKind sh:IRI ; sh:message "배포본(dcat:distribution): IRI" ] ;
  sh:property [ sh:path dct:conformsTo ; sh:name "준거 스키마" ; sh:nodeKind sh:IRI ; sh:message "준거 스키마(dct:conformsTo): IRI" ] ;
  sh:property [ sh:path dct:hasPart ; sh:name "라벨 데이터 포함" ; sh:nodeKind sh:IRI ; sh:message "라벨 데이터 포함(dct:hasPart): IRI" ] ;
  sh:property [ sh:path adq:fileCount ; sh:name "제공된 파일 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "제공된 파일 수(adq:fileCount): 최대 1개 · 정수 · 0 이상" ] ;
  sh:property [ sh:path adq:errorFileCount ; sh:name "오류 파일 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "오류 파일 수(adq:errorFileCount): 최대 1개 · 정수 · 0 이상" ] ;
  sh:property [ sh:path adq:classCount ; sh:name "총 분류체계 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "총 분류체계 수(adq:classCount): 최대 1개 · 정수 · 0 이상" ] ;
  sh:property [ sh:path dqv:hasQualityMeasurement ; sh:name "품질 측정" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "품질 측정(dqv:hasQualityMeasurement): 필수 · IRI" ] ;
  sh:property [ sh:path adq:hasErrorCount ; sh:name "오류 집계" ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node adq:ErrorCountShape ; sh:message "오류 집계(adq:hasErrorCount): ErrorCount 객체" ] ;
  sh:property [ sh:path adq:hasErrorRecord ; sh:name "오류 내역" ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node adq:ErrorRecordShape ; sh:message "오류 내역(adq:hasErrorRecord): ErrorRecord 객체" ] ;
  sh:property [ sh:path adq:hasClassDistribution ; sh:name "분포 분석" ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node adq:ClassDistributionShape ; sh:message "분포 분석(adq:hasClassDistribution): ClassDistribution 객체" ] ;
  sh:property [ sh:path sh:conforms ; sh:name "형상 적합" ; sh:maxCount 1 ; sh:datatype xsd:boolean ; sh:message "형상 적합(sh:conforms): 최대 1개 · 불리언" ] ;
  sh:property [ sh:path adq:errorFileCount ; sh:lessThanOrEquals adq:fileCount ; sh:message "오류 파일 수는 제공된 파일 수를 넘을 수 없음" ] .

adq:LabelDataShape a sh:NodeShape ; ;
  sh:targetClass adq:LabelData ;
  sh:targetSubjectsOf adq:hasAnnotation ;
  sh:property [ sh:path adq:hasAnnotation ; sh:name "어노테이션" ; sh:minCount 1 ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node adq:AnnotationShape ; sh:message "어노테이션(adq:hasAnnotation): 필수 · Annotation 객체" ] .

adq:AnnotationShape a sh:NodeShape ; ;
  sh:targetClass oa:Annotation ;
  sh:targetObjectsOf adq:hasAnnotation ;
  sh:property [ sh:path adq:attributes ; sh:name "속성" ; sh:minCount 1 ; sh:datatype xsd:string ; sh:in ( "버스" "택시" "트럭" "자가용" ) ; sh:message "속성(adq:attributes): 필수 · 문자열 · 4.5 허용값 중 하나 · 예시 사전규격" ] ;
  sh:property [ sh:path dct:identifier ; sh:name "어노테이션ID" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "어노테이션ID(dct:identifier): 필수 · 최대 1개 · 문자열" ] ;
  sh:property [ sh:path adq:label ; sh:name "객체 대분류" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "자동차" ) ; sh:message "객체 대분류(adq:label): 필수 · 최대 1개 · 문자열 · 4.5 허용값 중 하나 · 예시 사전규격" ] ;
  sh:property [ sh:path adq:annotationType ; sh:name "어노테이션 타입" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "Bbox" "Seg" ) ; sh:message "어노테이션 타입(adq:annotationType): 필수 · 최대 1개 · 문자열 · 4.5 허용값 중 하나 · 예시 사전규격" ] ;
  sh:property [ sh:path adq:sizeHeight ; sh:name "이미지 높이" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 200 ; sh:maxInclusive 400 ; sh:message "이미지 높이(adq:sizeHeight): 필수 · 최대 1개 · 정수 · 200~400 · 예시 사전규격" ] ;
  sh:property [ sh:path adq:sizeWidth ; sh:name "이미지 너비" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 300 ; sh:maxInclusive 600 ; sh:message "이미지 너비(adq:sizeWidth): 필수 · 최대 1개 · 정수 · 300~600 · 예시 사전규격" ] .

adq:QualityMeasurementShape a sh:NodeShape ; ;
  sh:targetClass dqv:QualityMeasurement ;
  sh:property [ sh:path dqv:isMeasurementOf ; sh:name "측정 지표" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:in ( adq:SyntacticAccuracy adq:ErrorRate adq:SemanticAccuracy adq:StatisticalSufficiency adq:StatisticalUniformity ) ; sh:message "측정 지표(dqv:isMeasurementOf): 필수 · 최대 1개 · IRI · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dqv:value ; sh:name "측정값" ; sh:minCount 1 ; sh:maxCount 1 ; sh:or ( [ sh:datatype xsd:decimal ] [ sh:datatype xsd:integer ] [ sh:datatype xsd:double ] ) ; sh:message "측정값(dqv:value): 필수 · 최대 1개 · 수" ] ;
  sh:property [ sh:path dqv:computedOn ; sh:name "측정 대상" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "측정 대상(dqv:computedOn): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:description ; sh:name "측정 설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "측정 설명(dct:description): 최대 1개" ] ;
  sh:or ( [ sh:not [ sh:property [ sh:path dqv:isMeasurementOf ; sh:hasValue adq:SyntacticAccuracy ] ] ] [ sh:property [ sh:path dqv:value ; sh:minInclusive 0 ; sh:maxInclusive 1 ] ] ) ;
  sh:or ( [ sh:not [ sh:property [ sh:path dqv:isMeasurementOf ; sh:hasValue adq:ErrorRate ] ] ] [ sh:property [ sh:path dqv:value ; sh:minInclusive 0 ; sh:maxInclusive 100 ] ] ) .

adq:MetricShape a sh:NodeShape ; ;
  sh:targetClass dqv:Metric ;
  sh:property [ sh:path dqv:inDimension ; sh:name "품질 차원" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:in ( adq:AccuracyDimension adq:DiversityDimension ) ; sh:message "품질 차원(dqv:inDimension): 필수 · 최대 1개 · IRI · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path adq:verificationStep ; sh:name "검증 단계" ; sh:datatype xsd:string ; sh:in ( "JSON 구조 분석" "Data type 분석" "Value 유효범위 검사" "Key, Value 분석" "Value 분류 및 통계" "통계 및 오류 정리" ) ; sh:message "검증 단계(adq:verificationStep): 문자열 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path adq:qualityTarget ; sh:name "품질목표" ; sh:maxCount 1 ; sh:or ( [ sh:datatype xsd:decimal ] [ sh:datatype xsd:integer ] [ sh:datatype xsd:double ] ) ; sh:minInclusive 0 ; sh:maxInclusive 1 ; sh:message "품질목표(adq:qualityTarget): 최대 1개 · 수 · 0~1" ] .

adq:ErrorCountShape a sh:NodeShape ; ;
  sh:targetClass adq:ErrorCount ;
  sh:targetObjectsOf adq:hasErrorCount ;
  sh:property [ sh:path adq:errorCategory ; sh:name "오류 구분" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "파일 오류" "데이터 구조 오류" "데이터 입력값 오류" "데이터 형식 오류" "기타 오류" ) ; sh:message "오류 구분(adq:errorCategory): 필수 · 최대 1개 · 문자열 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path adq:verificationCriterion ; sh:name "검증기준" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "파일 오류" "필수 Key 오류" "Value 유효값 오류" "Value 유효 범위 오류" "Value 타입 오류" "기타 오류" ) ; sh:message "검증기준(adq:verificationCriterion): 필수 · 최대 1개 · 문자열 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path adq:errorCount ; sh:name "오류 수" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "오류 수(adq:errorCount): 필수 · 최대 1개 · 정수 · 0 이상" ] ;
  sh:property [ sh:path adq:errorRatio ; sh:name "오류 세부항목 비율" ; sh:minCount 1 ; sh:maxCount 1 ; sh:or ( [ sh:datatype xsd:decimal ] [ sh:datatype xsd:integer ] [ sh:datatype xsd:double ] ) ; sh:minInclusive 0 ; sh:maxInclusive 100 ; sh:message "오류 세부항목 비율(adq:errorRatio): 필수 · 최대 1개 · 수 · 0~100" ] ;
  sh:or ( [ sh:property [ sh:path adq:verificationCriterion ; sh:hasValue "파일 오류" ] ; sh:property [ sh:path adq:errorCategory ; sh:hasValue "파일 오류" ] ] [ sh:property [ sh:path adq:verificationCriterion ; sh:hasValue "필수 Key 오류" ] ; sh:property [ sh:path adq:errorCategory ; sh:hasValue "데이터 구조 오류" ] ] [ sh:property [ sh:path adq:verificationCriterion ; sh:hasValue "Value 유효값 오류" ] ; sh:property [ sh:path adq:errorCategory ; sh:hasValue "데이터 입력값 오류" ] ] [ sh:property [ sh:path adq:verificationCriterion ; sh:hasValue "Value 유효 범위 오류" ] ; sh:property [ sh:path adq:errorCategory ; sh:hasValue "데이터 입력값 오류" ] ] [ sh:property [ sh:path adq:verificationCriterion ; sh:hasValue "Value 타입 오류" ] ; sh:property [ sh:path adq:errorCategory ; sh:hasValue "데이터 형식 오류" ] ] [ sh:property [ sh:path adq:verificationCriterion ; sh:hasValue "기타 오류" ] ; sh:property [ sh:path adq:errorCategory ; sh:hasValue "기타 오류" ] ] ) .

adq:ClassDistributionShape a sh:NodeShape ; ;
  sh:targetClass adq:ClassDistribution ;
  sh:targetObjectsOf adq:hasClassDistribution ;
  sh:property [ sh:path adq:classKey ; sh:name "클래스 Key" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "클래스 Key(adq:classKey): 필수 · 최대 1개 · 문자열" ] ;
  sh:property [ sh:path adq:category ; sh:name "분류체계" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "분류체계(adq:category): 필수 · 최대 1개 · 문자열" ] ;
  sh:property [ sh:path adq:dataCount ; sh:name "데이터 수" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "데이터 수(adq:dataCount): 필수 · 최대 1개 · 정수 · 0 이상" ] ;
  sh:property [ sh:path adq:ratio ; sh:name "비율" ; sh:minCount 1 ; sh:maxCount 1 ; sh:or ( [ sh:datatype xsd:decimal ] [ sh:datatype xsd:integer ] [ sh:datatype xsd:double ] ) ; sh:minInclusive 0 ; sh:maxInclusive 100 ; sh:message "비율(adq:ratio): 필수 · 최대 1개 · 수 · 0~100" ] .

adq:ErrorRecordShape a sh:NodeShape ; ;
  sh:targetClass adq:ErrorRecord ;
  sh:targetObjectsOf adq:hasErrorRecord ;
  sh:property [ sh:path adq:verificationCriterion ; sh:name "검증기준" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "파일 오류" "필수 Key 오류" "Value 유효값 오류" "Value 유효 범위 오류" "Value 타입 오류" "기타 오류" ) ; sh:message "검증기준(adq:verificationCriterion): 필수 · 최대 1개 · 문자열 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path adq:fileName ; sh:name "파일명" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "파일명(adq:fileName): 필수 · 최대 1개 · 문자열" ] ;
  sh:property [ sh:path adq:errorField ; sh:name "오류 필드" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "오류 필드(adq:errorField): 필수 · 최대 1개 · 문자열" ] .

# 구문적 정확성 품질목표(0.99, 원 표준 6.3.1 <표 6-3>) — 미달은 데이터 오류가 아니라 품질 판정이므로 경고로 보고한다.
adq:SyntacticAccuracyTargetShape a sh:NodeShape ;
  sh:targetClass dqv:QualityMeasurement ;
  sh:severity sh:Warning ;
  sh:message "구문적 정확성이 품질목표 0.99(99%)에 미달 — 수집·정제·가공 단계 재수행 필요(원 표준 부록 Ⅱ)" ;
  sh:or ( [ sh:not [ sh:property [ sh:path dqv:isMeasurementOf ; sh:hasValue adq:SyntacticAccuracy ] ] ] [ sh:property [ sh:path dqv:value ; sh:minInclusive 0.99 ] ] ) .
```

### B.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서B_TTAK.KO-11.0310_shapes.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:d51be834126d53cb7777d3fd295249eed118e10f5716378999b3d5b739a470e0` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부속서 C DQV 품질 측도

**(본 부속서는 표준 내용의 일부임)**

### C.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ⑥ 품질 측도의 증빙이다.

### C.2 설계

두 부분으로 이루어진다. **C.1 품질 차원·지표 정의(규범)**는 4.5의 품질 차원 2개와 품질 지표 5개를 `dqv:Dimension`·`dqv:Metric`으로 형식화한 것으로, 각 지표의 차원·검증 단계·품질목표를 기계가 읽게 한다. ISO/IEC 5259-2 정렬은 `skos:closeMatch`로 가리키기만 하고 정의문을 옮겨 적지 아니한다. **C.2 분석 예시**는 원 표준 부록 Ⅰ.2·Ⅰ.3의 분석 결과를 4절 요소로 옮긴 **예시 인스턴스**이며, 표준이 특정 수치를 규정하는 것이 아니다.

| 구분 | 예시 값 (원 표준 부록 Ⅰ) | 대응 요소 |
|---|---|---|
| 데이터세트 | 자율자동차 안전 위험 시설물 데이터 · 제공 파일 10,000개 · 오류 파일 500개 · 총 분류체계 7종 | `title` · `fileCount` · `errorFileCount` · `classCount` |
| 구문적 정확성 | 0.95 (품질목표 0.99 미달 → 부속서 B가 경고로 보고) | `QualityMeasurement` (`adq:SyntacticAccuracy`) |
| 오류율 | 5.00% | `QualityMeasurement` (`adq:ErrorRate`) |
| 오류 집계 | 파일 0 · 필수 Key 0 · Value 유효값 10(2.0%) · Value 유효 범위 350(70.0%) · Value 타입 140(28.0%) · 기타 0 | `ErrorCount` 6행 |
| 주요 오류 내역 | annotation.bbox(Value 유효범위 오류) · images.collect_time(Value 타입 오류) | `ErrorRecord` 2행 |
| 분포 분석 | info.is_scripted 실증영상 6,500(65.0%) · 연출영상 3,500(35.0%) / description.violation_type 7종 10.0~17.5% | `ClassDistribution` 9행 |

### C.3 수록본 (병행형 · 정본)

파일 `부속서/부속서C_TTAK.KO-11.0310_quality.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-11.0310 부속서 C — DQV 품질 측도  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# C.1 품질 차원·지표 정의(규범) — 원 표준 5.3 · <표 6-1> · <표 6-2> · 6.3의 지표를 dqv:Dimension·dqv:Metric으로 형식화.
# C.2 분석 예시(예시 인스턴스) — 원 표준 부록 Ⅰ.2·Ⅰ.3의 '자율자동차 안전 위험 시설물 데이터' 분석 결과. 표준이 특정 수치를 규정하지 않는다.
# ISO/IEC 5259-2 정렬은 skos:closeMatch로 가리키기만 한다(차원 식별자는 이 표준의 네임스페이스에서 자체 부여).

@prefix adq: <https://std.tta.or.kr/ns/adq#> .
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dct: <http://purl.org/dc/terms/> .
@prefix dqv: <http://www.w3.org/ns/dqv#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix iso5259: <https://std.tta.or.kr/ns/iso5259-2#> .
@prefix ex: <https://example.org/adq/> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dct:license <https://creativecommons.org/licenses/by/4.0/> .

# ---- C.1 품질 차원
adq:AccuracyDimension a dqv:Dimension ;
  skos:prefLabel "데이터 정확성"@ko ;
  skos:definition "데이터가 학습에 쓰기에 정확한지를 보는 품질 차원. 의미적 정확성과 구문적 정확성으로 나뉜다."@ko .
adq:DiversityDimension a dqv:Dimension ;
  skos:prefLabel "데이터 다양성"@ko ;
  skos:definition "데이터가 편향 없이 다양한지를 보는 품질 차원. 통계적 충분성·균일성을 뜻한다."@ko .

# ---- C.1 품질 지표
adq:SyntacticAccuracy a dqv:Metric ;
  skos:prefLabel "구문적 정확성"@ko ;
  skos:definition "라벨 데이터의 구조·속성·값이 사전에 정의한 구문 규칙(스키마의 데이터 형식·입력 범위·값)에 따라 누락 없이 정확하게 입력되어 있는 정도. 1 − 오류율/100으로 산출하며 품질목표는 99% 이상이다."@ko ;
  dqv:inDimension adq:AccuracyDimension ;
  adq:verificationStep "JSON 구조 분석", "Data type 분석", "Value 유효범위 검사" ;
  adq:qualityTarget "0.99"^^xsd:decimal ;
  skos:closeMatch iso5259:syntacticAccuracyRate .
adq:ErrorRate a dqv:Metric ;
  skos:prefLabel "오류율"@ko ;
  skos:definition "구문적 정확성 검증에서 오류가 발생한 데이터의 비율. 오류율(%) = 오류 건수(데이터 수) ÷ 검사 총 건수(데이터 수) × 100."@ko ;
  dqv:inDimension adq:AccuracyDimension ;
  adq:verificationStep "JSON 구조 분석", "Data type 분석", "Value 유효범위 검사" .
adq:SemanticAccuracy a dqv:Metric ;
  skos:prefLabel "의미적 정확성"@ko ;
  skos:definition "수집·정제된 데이터에 라벨링이 잘 수행되었는지 정확도·정밀도·재현율 등으로 확인하는 지표. 데이터 구축 단계에서 확인하며 이 표준에서는 검증하지 않는다."@ko ;
  dqv:inDimension adq:AccuracyDimension .
adq:StatisticalSufficiency a dqv:Metric ;
  skos:prefLabel "통계적 충분성"@ko ;
  skos:definition "라벨에 명시되는 클래스와 인스턴스 등 특성 정보를 지도학습에 활용하기에 유의미한 수량으로 확보한 정도. 적정 기준은 자율주행 전문가 자문으로 데이터별로 정한다."@ko ;
  dqv:inDimension adq:DiversityDimension ;
  adq:verificationStep "Key, Value 분석", "Value 분류 및 통계", "통계 및 오류 정리" ;
  skos:closeMatch iso5259:classCoverage .
adq:StatisticalUniformity a dqv:Metric ;
  skos:prefLabel "통계적 균일성"@ko ;
  skos:definition "클래스 분포도·인스턴스 분포도를 측정하여 클래스별 인스턴스 수량의 적정 비율을 확보한 정도. 데이터의 편향성을 방지하기 위한 지표이며, 적정 기준은 자율주행 전문가 자문으로 데이터별로 정한다."@ko ;
  dqv:inDimension adq:DiversityDimension ;
  adq:verificationStep "Key, Value 분석", "Value 분류 및 통계", "통계 및 오류 정리" ;
  skos:closeMatch iso5259:classBalanceIndex .

# ---- C.2 분석 예시 — 자율자동차 안전 위험 시설물 데이터 (원 표준 부록 Ⅰ.2·Ⅰ.3)
ex:autonomous-dataset a dcat:Dataset ;
  dct:identifier ex:autonomous-dataset ;
  dct:title "자율자동차 안전 위험 시설물 데이터" ;
  dct:conformsTo <https://std.tta.or.kr/standard/TTAK.KO-11.0310> ;
  adq:fileCount 10000 ;
  adq:errorFileCount 500 ;
  adq:classCount 7 ;
  dqv:hasQualityMeasurement ex:m-accuracy, ex:m-error-rate ;
  adq:hasErrorCount ex:err-1, ex:err-2, ex:err-3, ex:err-4, ex:err-5, ex:err-6 ;
  adq:hasErrorRecord ex:rec-1, ex:rec-2 ;
  adq:hasClassDistribution ex:dist-1, ex:dist-2, ex:dist-3, ex:dist-4, ex:dist-5, ex:dist-6, ex:dist-7, ex:dist-8, ex:dist-9 .

ex:m-accuracy a dqv:QualityMeasurement ;
  dqv:isMeasurementOf adq:SyntacticAccuracy ;
  dqv:computedOn ex:autonomous-dataset ;
  dqv:value "0.95"^^xsd:decimal ;
  dct:description "제공 10,000건 중 오류 500건 → 1 − 5.00/100 = 0.95 (품질목표 0.99 미달, 재수행 필요)" .
ex:m-error-rate a dqv:QualityMeasurement ;
  dqv:isMeasurementOf adq:ErrorRate ;
  dqv:computedOn ex:autonomous-dataset ;
  dqv:value "5.00"^^xsd:decimal ;
  dct:description "오류 파일 비율 = 500 ÷ 10,000 × 100 = 5.00%" .

ex:err-1 a adq:ErrorCount ; adq:errorCategory "파일 오류" ; adq:verificationCriterion "파일 오류" ; adq:errorCount 0 ; adq:errorRatio "0.0"^^xsd:decimal .
ex:err-2 a adq:ErrorCount ; adq:errorCategory "데이터 구조 오류" ; adq:verificationCriterion "필수 Key 오류" ; adq:errorCount 0 ; adq:errorRatio "0.0"^^xsd:decimal .
ex:err-3 a adq:ErrorCount ; adq:errorCategory "데이터 입력값 오류" ; adq:verificationCriterion "Value 유효값 오류" ; adq:errorCount 10 ; adq:errorRatio "2.0"^^xsd:decimal .
ex:err-4 a adq:ErrorCount ; adq:errorCategory "데이터 입력값 오류" ; adq:verificationCriterion "Value 유효 범위 오류" ; adq:errorCount 350 ; adq:errorRatio "70.0"^^xsd:decimal .
ex:err-5 a adq:ErrorCount ; adq:errorCategory "데이터 형식 오류" ; adq:verificationCriterion "Value 타입 오류" ; adq:errorCount 140 ; adq:errorRatio "28.0"^^xsd:decimal .
ex:err-6 a adq:ErrorCount ; adq:errorCategory "기타 오류" ; adq:verificationCriterion "기타 오류" ; adq:errorCount 0 ; adq:errorRatio "0.0"^^xsd:decimal .
ex:rec-1 a adq:ErrorRecord ; adq:fileName "20211222_151357_맑음_오후_1774.json" ; adq:errorField "annotation.bbox" ; adq:verificationCriterion "Value 유효 범위 오류" .
ex:rec-2 a adq:ErrorRecord ; adq:fileName "20220111_144320225_맑음_오후_506.json" ; adq:errorField "images.collect_time" ; adq:verificationCriterion "Value 타입 오류" .
ex:dist-1 a adq:ClassDistribution ; adq:classKey "info.is_scripted" ; adq:category "실증영상" ; adq:dataCount 6500 ; adq:ratio "65.0"^^xsd:decimal .
ex:dist-2 a adq:ClassDistribution ; adq:classKey "info.is_scripted" ; adq:category "연출영상" ; adq:dataCount 3500 ; adq:ratio "35.0"^^xsd:decimal .
ex:dist-3 a adq:ClassDistribution ; adq:classKey "description.violation_type" ; adq:category "보행자도로 통행위반" ; adq:dataCount 1500 ; adq:ratio "15.0"^^xsd:decimal .
ex:dist-4 a adq:ClassDistribution ; adq:classKey "description.violation_type" ; adq:category "동승자 탑승 위반" ; adq:dataCount 1750 ; adq:ratio "17.5"^^xsd:decimal .
ex:dist-5 a adq:ClassDistribution ; adq:classKey "description.violation_type" ; adq:category "안전모 미착용 위반" ; adq:dataCount 1000 ; adq:ratio "10.0"^^xsd:decimal .
ex:dist-6 a adq:ClassDistribution ; adq:classKey "description.violation_type" ; adq:category "무단횡단 위반" ; adq:dataCount 1650 ; adq:ratio "16.5"^^xsd:decimal .
ex:dist-7 a adq:ClassDistribution ; adq:classKey "description.violation_type" ; adq:category "횡단보도 주행 위반" ; adq:dataCount 1250 ; adq:ratio "12.5"^^xsd:decimal .
ex:dist-8 a adq:ClassDistribution ; adq:classKey "description.violation_type" ; adq:category "신호 위반" ; adq:dataCount 1350 ; adq:ratio "13.5"^^xsd:decimal .
ex:dist-9 a adq:ClassDistribution ; adq:classKey "description.violation_type" ; adq:category "정지선 위반" ; adq:dataCount 1500 ; adq:ratio "15.0"^^xsd:decimal .
```

### C.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서C_TTAK.KO-11.0310_quality.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:bff4041cd8294e520c2adb4c00d6a55731fc35ef2bea79baee7aa117a9c79fb0` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부록 (자유 작성) 참조구현 안내

이 표준은 참조구현을 공개하지 아니한다. 향후 공개하는 경우 이 부록에 위치·언어·라이선스를 적고, 참조구현은 표준의 일부가 아니며 협회는 그 내용에 대하여 보증하지 아니한다는 문구를 함께 둔다(운영요령 제19조의3제8항).

## 부록 (자유 작성) 원 표준 대비 교정 사항

원 표준의 현행 진단에서 확인된 정합성 결함(1건 — DQV 용어 오용 1건(dqv:Measurement를 값 타입으로 사용))을 이 개정에서 본문·부속서로 교정했다. 교정 결과는 자가점검표 2부에 적었다.

요소 정의표와 부속서를 원 표준과 대조하여 다음을 바로잡았다.

| 구분 | 종전 초안 | 교정 |
|---|---|---|
| 인용 표준 | 원 표준의 인용 표준 TTAK.KO-10.1339 · TTAK.KO-11.0262/R1을 2절에서 누락 | 2절에 계승 |
| 소관 위원회 | PG604 (지능형 모빌리티) | 원 표준대로 PG604 (소프트웨어 품질평가) |
| 요소 범위 | "21개 전체"로 기재했으나 원 표준의 `id`, 오류율 산식, 오류 구분 5종·검증기준 6종, 검증 단계 6종, 의미적 정확성, 분석 결과 항목(제공 파일 수·오류 파일 수·분류체계 분포 등)이 빠짐 | 원 표준 내용을 빠짐없이 객체 9개·요소 38개와 4.5 목록(품질 지표 5·차원 2·코드)으로 규정 |
| `size` | height·width를 문자열 요소 하나로 합침 | 원 표준 Key대로 `size(height)`(정수 200~400)·`size(width)`(정수 300~600) 두 요소 |
| `annotations` · `attributes` | 문자열, 선택 | 원 표준대로 객체 배열 · 객체(클래스 Key → 소분류 값), 필수, Null 불가 |
| `label` · `type` | 유효값 목록 미기재 · 형상에 `adq:id` 등 @context에 없는 경로 사용 | <표 Ⅰ.1-1>의 유효값(자동차 · Bbox·Seg)을 예시 사전규격으로 수록하고 @context·형상의 경로를 일치시킴 |
| 통계적 충분성·균일성 | 값 영역 "0~1 (비율)", 필수 요소로 규정 | 원 표준은 수치 기준을 두지 않고 전문가 자문으로 데이터별 선정 — 수치 범위를 삭제하고 분포 분석(`ClassDistribution`)으로 보고 |
| 품질 지표·차원 | `syntaxAccuracy` 등을 속성으로, `accuracy`·`diversity`를 문자열 요소로 둠. 구문 정확성 형상이 실재하지 않는 노드(`adq:syntaxAccuracy`)를 대상으로 해 부속서 C와 맞물리지 않음 | `dqv:Metric`·`dqv:Dimension` 개체(4.5·부속서 C)로 두고 측정은 `isMeasurementOf`로 가리킴. 품질목표 형상은 모든 구문적 정확성 측정에 적용 |
| `hasDimension` | 품질 측정의 요소로 규정 | `dqv:inDimension`의 정의역대로 품질 지표(`Metric`)의 요소로 이동 |
| 부속서 C 예시 | 근거 없는 수치(균형 지수 0.86 · 다양성 점수 0.82) 포함 | 원 표준 부록 Ⅰ.2·Ⅰ.3의 수치(오류 0·0·10·350·140·0, 분포 6,500/3,500 및 7종)만 수록 |
| @context 프로파일 표시 | ③ AI 데이터세트(품질 블록) | ④ 품질 지표 (선언서와 일치) |
