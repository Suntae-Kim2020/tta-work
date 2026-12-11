# TTAK.KO-10.0976 AI-Ready 개정 표준초안(개정부) — 연구데이터 관리 및 공유를 위한 메타데이터
정보통신단체표준(국문표준) · TTAK.KO-10.0976 · 제정 2017.03.30 · AI-Ready 개정 제안 · 소관 PG606 (인공지능 기반기술) · 에디터 KISTI(한국과학기술정보연구원)

> 이 초안은 **AI-Ready 개정부 중심**으로 작성되었다. 원 표준의 도메인 본문(적용범위·용어·요소 상세)은 원 표준을 계승·참조하고, AI-Ready 개정으로 새로 추가·강화되는 부분 — 인용 표준 보강(2절), 요소 정의표의 정의·전역 어휘 식별자(4절), 기계가독 부속서(5절·부속서), 참조구현 안내(부록) — 을 실제로 채웠다. 절 번호와 양식은 「정보통신단체표준 작성지침(TTAR-09.0040)」과 그 AI-Ready 개정안(6.5.3·6.5.7·6.6·6.7)을 따른다.

> **작성 주체.** 요소 정의표의 전역 어휘 식별자(IRI) 매핑과 모든 부속서는 **에디터**가 제안 단계의 「기계가독 산출물 선언서」(별지 제11-1호서식)에 따라 작성했다(운영요령 제19조의3제1항, 작성지침 6.5.7). 별도의 공동 에디터(어휘 전문가)를 두지 아니한다. 선언과의 일치는 상정 시 자가점검표(별지 제21-1호서식) 3부에서 확인한다.

## 서문

이 표준은 「연구데이터 관리 및 공유를 위한 메타데이터」의 개정판이다. 원 표준(제정 2017.03.30)의 적용범위와 데이터 구조를 계승하되, 데이터를 사람과 기계가 함께 읽을 수 있도록 각 데이터 요소의 의미를 전역 어휘 식별자(IRI)에 매핑하고, 그 매핑을 JSON-LD @context로 배포하며, 값 제약·출처·품질·이용조건을 기계가독 부속서로 제공한다. 이로써 이 표준을 따르는 데이터는 별도 해석 없이 상호운용·검증·재이용이 가능해진다.

**AI-Ready 목표 수준** — 기술 대상 프로파일 ① 지식정보 (연구데이터 카탈로그) · 필수 시맨틱 · 신태틱 (= L1) · 권장 + 데이터 모델 · 출처 · 접근. (근거: 첨부 「기계가독 산출물 선언서」 및 「AI-Ready 자가점검표」)

## 1. 적용범위

이 표준은 「연구데이터 관리 및 공유를 위한 메타데이터」이 규정하는 데이터의 요소·구조·값 형식을 계승하며(원 표준 1절 참조), 그 데이터 요소를 전역 어휘에 매핑하여 기계가독 형식으로 배포하기 위한 요소 정의·인용 표준·부속서 구성을 규정한다. 원 표준의 도메인 규정은 변경 없이 유지되고, 이 개정은 그 위에 기계가독 계층을 더한다.

## 2. 인용 표준

다음 표준·어휘는 이 표준의 적용에 필수적이며, 본문에서 인용되는 범위에서 이 표준의 일부를 구성한다. 선언서 2에서 선언한 외부 어휘를 **모두** 등재한다(작성지침 6.5.3 · 운영요령 제19조제1항제9호). 종전에 참고 문헌에 두었던 어휘도 요소 의미가 규범적으로 의존하므로 인용 표준으로 올린다.

| 인용 표준 · 어휘 | 발행 주체 | 이 표준에서의 용도(접두어) | 사용 방식 |
|---|---|---|---|
| JSON-LD 1.1 | W3C | 요소↔IRI 매핑(부속서 A)·ODRL 이용정책(부속서 D)의 규범 직렬화 | 직렬화 규격 |
| RDF 1.1 Turtle | W3C | 부속서 B·C의 규범 직렬화(.ttl) | 직렬화 규격 |
| DCMI Metadata Terms | DCMI | dct: 식별자·제목·생성자·발행처·권리·접근 권리·수록 범위·형식·크기·언어 | IRI로 가리킴 |
| Data Catalog Vocabulary (DCAT) 3 | W3C | dcat: 카탈로그·데이터셋·배포본·연락처·키워드 | IRI로 가리킴 |
| DCMI Type Vocabulary | DCMI | dctype: 클래스 1 / 부속서 A·B에서 사용 | IRI로 가리킴 |
| DataCite Ontology (SPAR) | SPAR Ontologies | datacite: 식별자체계·제목유형·일자유형 | IRI로 가리킴 |
| PROV-O: The PROV Ontology | W3C | prov: 데이터 생성 내력(권장) | IRI로 가리킴 |
| SKOS Simple Knowledge Organization System | W3C | skos: 주제 개념·분류체계·주제 코드·주제 명칭 | IRI로 가리킴 |
| FOAF Vocabulary | FOAF Project | foaf: 리포지터리 웹주소 / 부속서 A·C에서 사용 | IRI로 가리킴 |
| ODRL Information Model 2.2 | W3C | odrl: 이용정책(권장) | IRI로 가리킴 |
| Data Use Ontology (DUO) | OBO Foundry | duo: 부속서 D에서 사용 | IRI로 가리킴 |
| Shapes Constraint Language (SHACL) | W3C | sh: 값 검증 언어 — 부속서 B | 검증 언어 규격 |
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

이 절이 AI-Ready 개정의 핵심이며, 모든 기계가독 부속서가 파생되는 원천이다. 원 표준 6·7절은 컬렉션(C)·데이터셋(D)·파일(F)·리포지터리(R)마다 요소를 따로 정의하여 요소 항목이 93개(C 18 · D 22 · F 27 · R 26)다. 이 표준은 같은 이름의 항목을 하나로 묶어 **객체 5개와 요소 42개**로 규정하고, 원 표준의 항목을 빠짐없이 대응시켰다(<표 4-1>의 '원 표준 요소 ID'). 원 표준에 없던 요소는 `hasPart`·`isPartOf`·`wasGeneratedBy` 셋이며 AI-Ready 개정으로 신설했다.

컬럼이 14개로 많으므로 <표 6-5>의 허용에 따라 표를 셋으로 나누었다 — <표 4-1>은 요소의 의미(요소 이름·표시명·정의·기본값·예시), <표 4-2>는 값의 형식(데이터 유형·값 영역·다중성·필수 여부·단위), <표 4-3>은 어휘 바인딩(출처·버전·전역 어휘 식별자·비고)이다. 세 표는 요소 이름으로 이어진다.

> **작성 원칙.** 정의는 원 표준의 '요소 설명'을 이 표준의 말로 계승하고, 외부 어휘(DCMI·DataCite·re3data.org)의 정의문은 옮겨 적지 않는다(작성지침 6.5.3). 예시는 원 표준의 '활용 예시'에서 가져왔다. 필수 여부는 원 표준 부록 Ⅱ-2의 M/R/O를 객체별로 옮겼다 — M은 필수, R(권고)은 선택(권장), O는 선택이며, 상위 요소가 있을 때만 필수인 하위 요소는 조건부다. 객체 기호는 C 컬렉션 · D 데이터셋 · F 파일 · R 리포지터리 · S 주제 개념이다. 다중성은 한 객체에 올 수 있는 **최대 개수**이고, 최소 개수는 필수 여부를 따른다(필수이면 1개 이상).

> **개정부 초안의 범위.** 14개 컬럼을 모두 채웠다. 예시 데이터 인스턴스(문서 전체 예)는 통합본 작성 시 추가한다.

### 4.1 객체(클래스)

요소가 소속되는 객체다. 객체는 값을 갖지 않으므로 다중성·필수 여부는 해당 없음이다. 정의는 원 표준 6·7절의 객체 설명을 계승한다.

| 객체 이름 | 표시명 | 정의 | 원 표준 요소 ID | 출처 | 전역 어휘 식별자(IRI) |
|---|---|---|---|---|---|
| `Collection` | 컬렉션 | 데이터셋의 논리적 그룹. 그룹 단위는 프로젝트·부서·연구과제 등으로 자유롭게 정한다. | C1 | DCMI Type Vocabulary | `http://purl.org/dc/dcmitype/Collection` |
| `Dataset` | 데이터셋 | 연구데이터의 관리·공유·재사용성을 높이기 위해 특정한 속성에 따라 묶은 파일 그룹. 0개 이상의 파일과 그 메타데이터로 구성되며, 파일 없이 메타데이터만으로도 구성할 수 있다. | D1 | Data Catalog Vocabulary (DCAT) 3 | `http://www.w3.org/ns/dcat#Dataset` |
| `File` | 파일(배포본) | 관리·공유·재사용의 가치가 있는 개별 단위의 연구데이터. 데이터셋을 구성하는 개별 파일(원시 데이터)이다. | F1 | Data Catalog Vocabulary (DCAT) 3 | `http://www.w3.org/ns/dcat#Distribution` |
| `Repository` | 리포지터리 | 기관이 연구데이터를 수집·저장·관리·출판하기 위해 운영하는 시스템 및 서비스. | R1 | Data Catalog Vocabulary (DCAT) 3 | `http://www.w3.org/ns/dcat#Catalog` |
| `SubjectConcept` | 주제 개념 | 자원의 내용이 지닌 주제 하나. 주제분류표(`SubjectScheme`)가 제시하는 주제코드(`SubjectID`)와 주제 명칭(`SubjectName`)을 가진다. 원 표준이 요소 유형 Class로 둔 Subject 묶음을 객체로 옮긴 것이다. | C6 · D9 · F10 · R7 (Subject, 요소 유형 Class) | SKOS Simple Knowledge Organization System | `http://www.w3.org/2004/02/skos/core#Concept` |

### 4.2 요소 — 정의 <표 4-1>

각 요소의 의미를 **이 표준의 말로** 적는다(작성지침 6.5.7 <표 6-5> '정의'). 원 표준이 객체마다 반복 정의한 같은 이름의 요소는 '자원'으로 묶어 적고, 객체별 차이는 정의 안에 밝혔다. 통제어는 4.5에 수록했다.

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 요소 ID |
|---|---|---|---|---|---|
| `hasPart` | 부분 포함 | 상위 자원이 포함하는 하위 자원. 컬렉션이 포함하는 데이터셋, 데이터셋이 포함하는 파일을 가리킨다. 원 표준 6.1의 컬렉션-데이터셋-파일 계층을 요소로 명시한 것이다. | 해당 없음 | 데이터셋 `http://dx.doi.org/10.7488/ds/1331` → 파일 `http://dx.doi.org/10.7488/ds/1311` | 6.1 관리 단위 계층(AI-Ready 개정으로 요소화) |
| `isPartOf` | 상위 소속 | 자원이 소속되는 상위 자원. 파일이 속한 데이터셋, 데이터셋이 속한 컬렉션을 가리킨다. `hasPart`의 역방향이다. | 해당 없음 | 파일 `http://dx.doi.org/10.7488/ds/1311` → 데이터셋 `http://dx.doi.org/10.7488/ds/1331` | 6.1 관리 단위 계층(AI-Ready 개정으로 요소화) |
| `Identifier` | 식별자 | 자원의 식별자 또는 식별값. 공식적인 식별 체계(URI·DOI·UCI 등)에 맞는 문자열이나 번호를 쓸 것을 권고한다. 데이터셋·파일을 웹에 공개하거나 출판하려면 반드시 적는다. 리포지터리는 리포지터리 레지스트리 서비스(re3data.org·OpenDOAR·ROAR 등)에 등록된 식별자를 적는다. | 해당 없음 | DOI `http://dx.doi.org/10.7488/ds/1331` · URI `http://hdl.handle.net/10283/1909` | C2 · D2 · F2 · R3 |
| `IdentifierType` | 식별자 체계 | `Identifier` 값이 따르는 식별 체계의 유형. 통제어 IdentifierType에서 고른다. | 해당 없음 | DOI | C2.1 · D2.1 · F2.1 · R3.1 |
| `Title` | 제목 | 자원의 이름 또는 명칭. 값의 언어 정보를 함께 적을 것을 권고한다. 리포지터리는 여러 언어의 이름과 축약형을 함께 적을 수 있다. | 해당 없음 | A 1-dimensional statistical mechanics model for nucleosome positioning on genomic DNA | C3 · D3 · F3 · R4(RepositoryName) |
| `TitleType` | 제목 유형 | `Title`의 유형. 본표제는 적지 않고, 부제 등 본표제가 아닌 제목일 때 통제어 TitleType에서 고른다. | 값이 없으면 본표제 | Subtitle (부제인 경우) | C3.1 · D3.1 · F3.1 · R4.1(RepositoryNameType) |
| `Creator` | 생성자 | 자원을 생성하거나 묶은 사람·조직. 값의 언어 정보를 함께 적을 것을 권고한다. | 해당 없음 | 김선태 · Tesoro, S. (그 사람·조직을 가리키는 IRI로 적는다) | C7 · D4 · F4 |
| `Publisher` | 발행처 | 자원을 웹에 공개하거나 출판하는 주체. 연구자·기관·서비스명 등을 적는다. | 해당 없음 | 한국과학기술정보연구원 (그 기관을 가리키는 IRI로 적는다) | D5 · F5 |
| `PublicationYear` | 발행연도 | 자원이 웹에서 접근 또는 이용 가능해진 연도. YYYY 형식의 4자리 연도로 적는다. 공개 범위가 이용 지연(embargoed)이면 이용 지연이 끝나는 연도를 적는다. | 해당 없음 | 2016 | D6 · F6 |
| `Date` | 일자 | 자원의 생애주기 동안 발생한 이벤트의 날짜. ISO 8601(W3CDTF)의 YYYY-MM-DD 형식을 권고한다. 어떤 이벤트인지는 `DateType`으로 밝힌다. | 해당 없음 | 2016-07-19 | C4 · D7 · F8 |
| `DateType` | 일자 유형 | `Date`가 나타내는 이벤트의 유형. 컬렉션은 통제어 CollectionDateType, 데이터셋·파일은 DatasetDateType·FileDateType에서 고른다. | 해당 없음 | Created (생성된 날짜인 경우) | C4.1 · D7.1 · F8.1 |
| `Description` | 설명 | 자원의 내용에 대한 설명. 기술 방법에 제한이 없으나 주로 맥락 정보를 상세히 적으며, 값의 언어 정보를 함께 적을 것을 권고한다. | 해당 없음 | The first level of folding of DNA in eukaryotes is provided by the so-called “10-nm chromatin fibre”… | C5 · D8 · F9 · R18 |
| `Subject` | 주제 | 자원과 그 내용이 지닌 주제를 잇는다. 값은 주제 개념(`SubjectConcept`) 객체이며, 주제 하나마다 하나씩 적는다. | 해당 없음 | { SubjectScheme: DFG, SubjectID: 31702, SubjectName: Human Geography } | C6 · D9 · F10 · R7 |
| `SubjectScheme` | 주제 분류체계 | 주제를 적을 때 참고한 정보원(주제분류표). 웹으로 접근할 수 있는 정보원의 웹주소를 적는다. | 해당 없음 | DFG 주제분류를 쓰는 경우 그 분류체계의 웹주소 | C6.1 · D9.1 · F10.1 · R7.1 |
| `SubjectID` | 주제 코드 | 주제분류표가 제시하는 주제의 코드 값. | 해당 없음 | 31702 (DFG 주제분류의 Human Geography) | C6.2 · D9.2 · F10.2 · R7.2 |
| `SubjectName` | 주제 명칭 | 주제분류표가 제시하는 주제의 명칭. | 해당 없음 | Human Geography (DFG 주제분류 코드 31702) | C6.3 · D9.3 · F10.3 · R7.3 |
| `Contributor` | 기여자 | 자원의 수집·생산·예산 지원 등에 관계된 사람이나 기관. 관계의 유형은 `ContributorType`으로 밝힌다. | 해당 없음 | EPSRC - Engineering and Physical Sciences Research Council (그 기관을 가리키는 IRI로 적는다) | D10 · F7 |
| `ContributorType` | 기여자 유형 | `Contributor`가 자원에 관계된 방식의 유형. 통제어 ContributorType에서 고른다. | 해당 없음 | Funder (예산을 지원한 기관인 경우) | D10.1 · F7.1 |
| `Contact` | 연락처 | 자원에 대한 문의에 대응할 수 있는 담당자의 연락처 정보. 이메일·전화·웹주소 등을 적는다. 리포지터리는 그 리포지터리에 대한 문의 연락처를 적는다. | 해당 없음 | 김선태 : 123-456-7890, metadata@kisti.re.kr | C8 · D11 · F11 · R21(RepositoryContact) |
| `Rights` | 권리 | 자원의 저작권 정보. 문장으로 자유롭게 적는다. | 해당 없음 | 해당 데이터셋의 저작권은 연구자에게 귀속됨. | C9 · D12 · F12 |
| `Keyword` | 키워드 | 자원의 내용이 지닌 주제를 자연어로 적은 용어. 키워드 검색에 노출할 용어를 적는다. | 해당 없음 | DNA, nucleosome positioning | C10 · D13 · F13 |
| `AccessType` | 접근 유형 | 자원의 접근 또는 이용 유형. 통제어 DatasetAccessType에서 고른다. 리포지터리는 그 리포지터리가 보유한 연구데이터에 적용되는 접근 유형을 적는다. | 해당 없음 | open (공개인 경우) · closed (비공개인 경우) | C11 · D14 · F14 · R11(DataAccessType) |
| `AccessRestriction` | 접근 제한 | 자원의 접근 제한 또는 이용 제한 유형. 통제어 DatasetAccessRestrictionType에서 고른다. | 해당 없음 | feeRequired (유료인 경우) · free (무료인 경우) | C12 · D15 · F15 |
| `License` | 라이선스 | 자원에 적용되는 데이터 라이선스. 라이선스 내용에 접근할 수 있는 URL로 가리킨다. | 해당 없음 | `http://creativecommons.org/licenses/by/4.0/` | R13(DataLicenseUrl) — 데이터셋·파일 적용은 AI-Ready 개정으로 확장 |
| `LicenseName` | 라이선스 이름 | 자원에 적용되는 데이터 라이선스의 이름. 자유 형식으로 적는다. | 해당 없음 | Creative Commons Attribution 4.0 International | R12(DataLicenseName) |
| `Coverage` | 수록 범위 | 파일의 시간적·공간적 수록 범위. 시기는 W3CDTF 형식(CCYY, CCYY-MM, CCYY-MM-DD 등)으로, 기간은 시작일과 종료일로, 수집 지역은 지역명으로 적는다. | 해당 없음 | 1999-07-01 to 1999-07-30 · 서울시 (수집지역) | F16 |
| `Type` | 유형 | 자원의 유형. 파일은 통제어 FileType(DCMI Type)에서, 리포지터리는 통제어 RepositoryType에서 고른다. | 해당 없음 | Image (이미지 파일인 경우) · disciplinary (리포지터리) | F17 · R5 |
| `Format` | 형식 | 파일 형식. 확장자명과 간단한 설명으로 적는다. | 해당 없음 | Tiff · PPT (Power Point Template) | F18 |
| `Size` | 크기 | 파일의 크기(용량). 단위 없이 값만 적고 단위는 `Unit`으로 밝힌다. 바이트 단위로 적을 것을 권고한다. | 해당 없음 | 2500000 | F19 |
| `Unit` | 크기 단위 | `Size` 값의 단위. 통제어 FileSizeUnitType에서 고른다. | 해당 없음 | Byte · Mega Byte | F19.1 |
| `RepositoryUrl` | 리포지터리 웹주소 | 리포지터리 서비스를 웹에서 접근할 수 있는 웹주소(URL). | 해당 없음 | `http://www.exampleRepository.ac.kr` | R2 |
| `RepositoryLanguage` | 리포지터리 언어 | 리포지터리의 이용자 인터페이스를 구성하는 언어. ISO 639-3 코드로 적는다. | 해당 없음 | eng · kor | R6 |
| `InstitutionName` | 기관 이름 | 리포지터리를 운영하거나 지원하는 기관의 이름. 값의 언어 정보를 함께 적을 것을 권고한다. | 해당 없음 | Council of European Social Science Data Archives | R8 |
| `InstitutionCountry` | 기관 국가 | 리포지터리를 운영하거나 지원하는 기관이 위치한 국가. ISO 3166-1 alpha-3 코드로 적는다. | 해당 없음 | SWE · KOR | R9 |
| `ResponsibilityType` | 기관 책임 유형 | 리포지터리에 대해 그 기관이 지는 책임의 유형. 통제어 ResponsibilityType에서 고른다. | 해당 없음 | general · funding | R19 |
| `InstitutionContact` | 기관 연락처 | 리포지터리 운영·지원에 참여하는 기관의 연락처 정보. 이메일·전화·웹주소 등을 적는다. | 해당 없음 | metadata@kisti.re.kr · http://ckan.org/contact/ | R20 |
| `DatabaseAccessType` | 리포지터리 접근 유형 | 리포지터리 자체(데이터베이스)에 접근하는 유형. 통제어 DatabaseAccessType에서 고른다. 리포지터리가 보유한 데이터의 접근 유형은 `AccessType`으로 적는다. | 해당 없음 | open | R10 |
| `DataUpload` | 데이터 제출 유형 | 리포지터리에 데이터를 제출할 수 있는 유형. 통제어 DataUploadType에서 고른다. | 해당 없음 | open | R14 |
| `Versioning` | 버전 관리 | 리포지터리가 데이터의 버전 관리를 지원하는지 여부. 통제어 Versioning에서 고른다. | 해당 없음 | no | R15 |
| `EnhancedPublication` | 출판물 상호참조 | 리포지터리가 데이터와 출판물의 상호참조(interlinking)를 지원하는지 여부. 통제어 EnhancedPublication에서 고른다. | 해당 없음 | no | R16 |
| `QualityManagement` | 품질 관리 | 리포지터리가 데이터 및 메타데이터의 품질을 관리하는지 여부. 통제어 QualityManagement에서 고른다. | 해당 없음 | yes | R17 |
| `wasGeneratedBy` | 생성 활동 | 자원을 생성한 활동(연구·관찰·측정·처리 등). 자원이 어떤 활동으로 만들어졌는지 계보를 밝히기 위해 둔다. | 해당 없음 | 관찰·측정 연구 활동 (부속서 C의 `ex:observation-study`) | 원 표준에 없음 — AI-Ready 개정으로 신설(부속서 C) |

### 4.3 요소 — 값의 형식 <표 4-2>

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `hasPart` | 부분 포함 | 식별자(IRI) | 제한 없음 | 여러 개 | C·D 선택 | 해당 없음 |
| `isPartOf` | 상위 소속 | 식별자(IRI) | 제한 없음 | 최대 1 | D·F 선택 | 해당 없음 |
| `Identifier` | 식별자 | 식별자(IRI) | 제한 없음 | 최대 1 | C·D·F·R 필수 | 해당 없음 |
| `IdentifierType` | 식별자 체계 | 코드 | 통제어 19개 값(4.5) | 최대 1 | C·D·F·R 필수 | 해당 없음 |
| `Title` | 제목 | 문자열 | 제한 없음 | 최대 1 | C·D·F·R 필수 | 해당 없음 |
| `TitleType` | 제목 유형 | 코드 | AlternativeTitle · Subtitle · TranslatedTitle · other | 최대 1 | C·D·F·R 선택 | 해당 없음 |
| `Creator` | 생성자 | 식별자(IRI) | 제한 없음 | 여러 개 | D·F 필수 · C 선택(권장) | 해당 없음 |
| `Publisher` | 발행처 | 식별자(IRI) | 제한 없음 | 최대 1 | D·F 필수 | 해당 없음 |
| `PublicationYear` | 발행연도 | 연도 | YYYY | 최대 1 | D·F 필수 | 해당 없음 |
| `Date` | 일자 | 날짜 | YYYY-MM-DD | 여러 개 | C·D·F 선택(권장) | 해당 없음 |
| `DateType` | 일자 유형 | 코드 | 통제어 — 객체마다 다름(4.5) | 최대 1 | C·D·F 조건부 — `Date`가 있으면 필수 | 해당 없음 |
| `Description` | 설명 | 문자열 | 제한 없음 | 최대 1 | C·D·F·R 선택(권장) | 해당 없음 |
| `Subject` | 주제 | 객체(`SubjectConcept`) | `SubjectConcept` 객체 | 여러 개 | R 필수 · C·D·F 선택(권장) | 해당 없음 |
| `SubjectScheme` | 주제 분류체계 | 식별자(IRI) | 제한 없음 | 최대 1 | S 선택(권장) | 해당 없음 |
| `SubjectID` | 주제 코드 | 문자열 | 제한 없음 | 최대 1 | S 선택(권장) | 해당 없음 |
| `SubjectName` | 주제 명칭 | 문자열 | 제한 없음 | 최대 1 | S 필수 | 해당 없음 |
| `Contributor` | 기여자 | 식별자(IRI) | 제한 없음 | 여러 개 | D·F 선택(권장) | 해당 없음 |
| `ContributorType` | 기여자 유형 | 코드 | 통제어 22개 값(4.5) | 최대 1 | D·F 조건부 — `Contributor`가 있으면 필수 | 해당 없음 |
| `Contact` | 연락처 | 문자열 | 제한 없음 | 여러 개 | C·D·F 선택(권장) · R 선택 | 해당 없음 |
| `Rights` | 권리 | 문자열 | 제한 없음 | 여러 개 | C·D·F 선택(권장) | 해당 없음 |
| `Keyword` | 키워드 | 문자열 | 제한 없음 | 여러 개 | C·D·F 선택 | 해당 없음 |
| `AccessType` | 접근 유형 | 코드 | open · embargoed · restricted · closed | 최대 1 | R 필수 · C·D·F 선택 | 해당 없음 |
| `AccessRestriction` | 접근 제한 | 코드 | feeRequired · registration · institutional membership · non-registration · free · other | 최대 1 | C·D·F 선택 | 해당 없음 |
| `License` | 라이선스 | 식별자(IRI) | 제한 없음 | 최대 1 | R 필수 · D·F 선택 | 해당 없음 |
| `LicenseName` | 라이선스 이름 | 문자열 | 제한 없음 | 최대 1 | R 필수 | 해당 없음 |
| `Coverage` | 수록 범위 | 문자열 | 제한 없음 | 여러 개 | F 선택 | 해당 없음 |
| `Type` | 유형 | 코드 | 통제어 — 객체마다 다름(4.5) | 최대 1 | R 필수 · F 선택 | 해당 없음 |
| `Format` | 형식 | 문자열 | 제한 없음 | 최대 1 | F 선택 | 해당 없음 |
| `Size` | 크기 | 실수 | 0 이상 | 최대 1 | F 선택 | `Unit` 값에 따름(권고: Byte) |
| `Unit` | 크기 단위 | 코드 | Byte · Mega Byte · Giga Byte · Tera Byte | 최대 1 | F 선택 | 해당 없음 |
| `RepositoryUrl` | 리포지터리 웹주소 | 식별자(IRI) | 제한 없음 | 최대 1 | R 필수 | 해당 없음 |
| `RepositoryLanguage` | 리포지터리 언어 | 코드 | ISO 639-3 코드 | 여러 개 | R 필수 | 해당 없음 |
| `InstitutionName` | 기관 이름 | 문자열 | 제한 없음 | 최대 1 | R 필수 | 해당 없음 |
| `InstitutionCountry` | 기관 국가 | 코드 | ISO 3166-1 alpha-3 코드 | 최대 1 | R 필수 | 해당 없음 |
| `ResponsibilityType` | 기관 책임 유형 | 코드 | funding · general · main · sponsoring · technical · other | 최대 1 | R 선택 | 해당 없음 |
| `InstitutionContact` | 기관 연락처 | 문자열 | 제한 없음 | 여러 개 | R 선택 | 해당 없음 |
| `DatabaseAccessType` | 리포지터리 접근 유형 | 코드 | open · restricted · closed | 최대 1 | R 필수 | 해당 없음 |
| `DataUpload` | 데이터 제출 유형 | 코드 | open · restricted · closed | 최대 1 | R 필수 | 해당 없음 |
| `Versioning` | 버전 관리 | 코드 | yes · no · unknown | 최대 1 | R 필수 | 해당 없음 |
| `EnhancedPublication` | 출판물 상호참조 | 코드 | yes · no · unknown | 최대 1 | R 필수 | 해당 없음 |
| `QualityManagement` | 품질 관리 | 코드 | yes · no · unknown | 최대 1 | R 필수 | 해당 없음 |
| `wasGeneratedBy` | 생성 활동 | 식별자(IRI) | 제한 없음 | 최대 1 | D·F 선택 | 해당 없음 |

### 4.4 요소 — 어휘 바인딩 <표 4-3>

전역 어휘 식별자(IRI) 컬럼은 에디터가 선언서 2의 어휘 범위 안에서 작성했다. 기존 어휘에 대응 용어가 없는 요소는 '자체 정의'로 적고 비고에 이 표준의 네임스페이스(`https://std.tta.or.kr/ns/rdm#`)의 IRI를 밝힌다. 직렬화 키(@context의 키)는 요소 이름과 같다.

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `hasPart` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/hasPart` | 해당 없음 |
| `isPartOf` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/isPartOf` | 해당 없음 |
| `Identifier` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/identifier` | 해당 없음 |
| `IdentifierType` | DataCite Ontology (SPAR) | 이번 AI-Ready 개정판 | `http://purl.org/spar/datacite/usesIdentifierScheme` | 통제어 값을 문자열로 적는다 |
| `Title` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/title` | 언어 태그 사용 가능 |
| `TitleType` | DataCite Ontology (SPAR) | 이번 AI-Ready 개정판 | `http://purl.org/spar/datacite/hasTitleType` | 통제어 값을 문자열로 적는다 |
| `Creator` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/creator` | 해당 없음 |
| `Publisher` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/publisher` | 해당 없음 |
| `PublicationYear` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/issued` | 해당 없음 |
| `Date` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/date` | 해당 없음 |
| `DateType` | DataCite Ontology (SPAR) | 이번 AI-Ready 개정판 | `http://purl.org/spar/datacite/hasDateType` | 통제어 값을 문자열로 적는다. 허용값은 객체마다 다르다(4.5) |
| `Description` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/description` | 언어 태그 사용 가능 |
| `Subject` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/subject` | 값은 `SubjectConcept` 노드(4.1) |
| `SubjectScheme` | SKOS Simple Knowledge Organization System | 이번 AI-Ready 개정판 | `http://www.w3.org/2004/02/skos/core#inScheme` | 원 표준은 정보원의 명칭(예: DFG)만 적는 것도 허용하나, 기계가 분류체계를 식별하도록 IRI로 적는다 |
| `SubjectID` | SKOS Simple Knowledge Organization System | 이번 AI-Ready 개정판 | `http://www.w3.org/2004/02/skos/core#notation` | 해당 없음 |
| `SubjectName` | SKOS Simple Knowledge Organization System | 이번 AI-Ready 개정판 | `http://www.w3.org/2004/02/skos/core#prefLabel` | 언어 태그 사용 가능 |
| `Contributor` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/contributor` | 해당 없음 |
| `ContributorType` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#contributorType` |
| `Contact` | Data Catalog Vocabulary (DCAT) 3 | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/dcat#contactPoint` | 해당 없음 |
| `Rights` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/rights` | 자유 서술. 기계가 판독하는 이용조건은 `License`와 부속서 D로 적는다 |
| `Keyword` | Data Catalog Vocabulary (DCAT) 3 | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/dcat#keyword` | 해당 없음 |
| `AccessType` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/accessRights` | 통제어 값을 문자열로 적는다. DCAT 3이 접근 권리에 쓰는 속성 |
| `AccessRestriction` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#dataAccessRestriction`. 통제어 값을 문자열로 적는다 |
| `License` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/license` | 해당 없음 |
| `LicenseName` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#dataLicenseName` |
| `Coverage` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/coverage` | 해당 없음 |
| `Type` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/type` | 통제어 값을 문자열로 적는다. 허용값은 객체마다 다르다(4.5) |
| `Format` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/format` | 해당 없음 |
| `Size` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/extent` | 해당 없음 |
| `Unit` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#sizeUnit` |
| `RepositoryUrl` | FOAF Vocabulary | 이번 AI-Ready 개정판 | `http://xmlns.com/foaf/0.1/homepage` | 해당 없음 |
| `RepositoryLanguage` | DCMI Metadata Terms | 이번 AI-Ready 개정판 | `http://purl.org/dc/terms/language` | ISO 639-3 세 글자 소문자 코드 |
| `InstitutionName` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#institutionName` |
| `InstitutionCountry` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#institutionCountry`. 원 표준은 요소 설명(alpha-3, 예: KOR)과 부록 Ⅱ-1(alpha-2)이 어긋나 요소 설명을 따른다 |
| `ResponsibilityType` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#responsibilityType` |
| `InstitutionContact` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#institutionContact` |
| `DatabaseAccessType` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#databaseAccessType` |
| `DataUpload` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#dataUpload` |
| `Versioning` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#versioning` |
| `EnhancedPublication` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#enhancedPublication` |
| `QualityManagement` | 이 표준 | 이번 AI-Ready 개정판 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/rdm#qualityManagement` |
| `wasGeneratedBy` | PROV-O: The PROV Ontology | 이번 AI-Ready 개정판 | `http://www.w3.org/ns/prov#wasGeneratedBy` | 해당 없음 |

### 4.5 코드·열거값

코드 유형 요소의 허용값이다. 원 표준 부록 Ⅱ-1의 통제어를 그대로 계승하며, 값은 문자열로 적는다. 부속서 B의 SHACL 형상에서 `sh:in`(목록) 또는 `sh:pattern`(형식)으로 검증한다.

| 요소 | 적용 객체 | 허용값 | 원 표준 통제어 |
|---|---|---|---|
| `IdentifierType` | C·D·F·R | ARK · arXiv · bibcode · DOI · EAN13 · EISSN · Handle · ISBN · ISSN · ISTC · LISSN · LSID · PMID · PURL · UPC · URL · URN · URI · UCI | IdentifierType |
| `TitleType` | C·D·F·R | AlternativeTitle · Subtitle · TranslatedTitle · other | TitleType |
| `DateType` | C | Created · Updated · Deleted | CollectionDateType |
| `DateType` | D | Accepted · Available · Copyrighted · Collected · Created · Issued · Submitted · Updated · Valid | DatasetDateType |
| `DateType` | F | Accepted · Available · Copyrighted · Collected · Created · Issued · Submitted · Updated · Valid | FileDateType (DatasetDateType 참조) |
| `ContributorType` | D·F | ContactPerson · DataCollector · DataCurator · DataManager · Distributor · Editor · Funder · HostingInstitution · Producer · ProjectLeader · ProjectManager · ProjectMember · RegistrationAgency · RegistrationAuthority · RelatedPerson · Researcher · ResearchGroup · RightsHolder · Sponsor · Supervisor · WorkPackageLeader · Other | ContributorType |
| `AccessType` | C·D·F·R | open · embargoed · restricted · closed | CollectionAccessType · DatasetAccessType · FileAccessType |
| `AccessRestriction` | C·D·F | feeRequired · registration · institutional membership · non-registration · free · other | CollectionAccessRestrictionType · DatasetAccessRestrictionType · FileAccessRestrictionType |
| `Type` | F | Event · Image · InteractiveResource · MovingImage · PhysicalObject · Service · Software · Sound · StillImage · Text · other | FileType |
| `Type` | R | disciplinary · governmental · institutional · multidisciplinary · project-related · other | RepositoryType |
| `Unit` | F | Byte · Mega Byte · Giga Byte · Tera Byte | FileSizeUnitType |
| `RepositoryLanguage` | R | ISO 639-3 세 글자 소문자 코드 (형식 `^[a-z]{3}$`) | Language (ISO-639-3) |
| `InstitutionCountry` | R | ISO 3166-1 alpha-3 세 글자 대문자 코드 (형식 `^[A-Z]{3}$`) | InstitutionCountry (요소 설명 기준, 비고 참조) |
| `ResponsibilityType` | R | funding · general · main · sponsoring · technical · other | ResponsibilityType |
| `DatabaseAccessType` | R | open · restricted · closed | DatabaseAccessType |
| `DataUpload` | R | open · restricted · closed | DataUploadType |
| `Versioning` | R | yes · no · unknown | Versioning |
| `EnhancedPublication` | R | yes · no · unknown | EnhancedPublication |
| `QualityManagement` | R | yes · no · unknown | QualityManagement |

### 4.6 형상 전체에 걸리는 값 제약

요소 하나에 대응하지 않는 규칙(조건부 필수·객체별 허용값)은 요소 정의표가 아니라 여기에 적고, SHACL 형상에서 `sh:or` 등으로 표현한다.

| 적용 대상 | 값 범위 · 유효 조건 |
|---|---|
| C·D·F의 `Date` · `DateType` | `Date`가 있으면 `DateType`을 반드시 적는다(sh:or) |
| D·F의 `Contributor` · `ContributorType` | `Contributor`가 있으면 `ContributorType`을 반드시 적는다(sh:or) |
| `DateType` | 컬렉션은 CollectionDateType, 데이터셋·파일은 DatasetDateType의 값만 허용(형상별 sh:in) |
| `Type` | 파일은 FileType, 리포지터리는 RepositoryType의 값만 허용(형상별 sh:in) |
| `Subject` | 값은 `SubjectConcept` 객체이며 `SubjectName`을 반드시 가진다(sh:node) |

## 5. 기계가독 산출물 및 부속서

이 표준을 따르는 데이터의 기계가독 표현은 다음 부속서로 제공한다(운영요령 제19조의3, 작성지침 6.6). 요소 정의표는 4절 본문이며 부속서가 아니다. 별표(★)는 이 표준의 기술 대상 프로파일에서 필수 산출물이다.

| 부속서 | 산출물 | 구성요소 | 형태 | 제공 파일 | 필수/권장 |
|---|---|---|---|---|---|
| 부속서 A | JSON-LD @context | ② 신태틱 | 병행형(작성지침 6.6 a) | `부속서/부속서A_TTAK.KO-10.0976_context.jsonld` | ★ 필수 |
| 부속서 B | SHACL 형상(값 제약 검증) | ③ 데이터 모델 | 병행형(작성지침 6.6 a) | `부속서/부속서B_TTAK.KO-10.0976_shapes.ttl` | 권장 |
| 부속서 C | PROV-O 출처 그래프 | ④ 출처/계보 | 병행형(작성지침 6.6 a) | `부속서/부속서C_TTAK.KO-10.0976_prov.ttl` | 권장 |
| 부속서 D | ODRL 이용정책 | ⑦ 접근/사용 제약 | 병행형(작성지침 6.6 a) | `부속서/부속서D_TTAK.KO-10.0976_policy.jsonld` | 권장 |

**형태.** 병행형 부속서는 부속서에 전문을 수록하고 같은 내용을 파일로도 제공한다. **수록본이 정본**이며 파일은 기계가 직접 처리하기 위한 것이다. 어느 형태이든 파일 자체에 이용조건을 표시했다(5.1).

### 5.1 산출물의 이용조건

이 표준이 제공하는 모든 기계가독 산출물의 이용조건은 **CC BY 4.0**(https://creativecommons.org/licenses/by/4.0/)이다. Turtle 파일은 머리말 주석과 `<> dcterms:license` 트리플로, JSON-LD 파일은 최상위 `$comment` 키와 `http://purl.org/dc/terms/license` 키로 파일 안에 표시했다. 이는 **산출물 자체**의 이용조건이며, 이 표준을 따라 쌓이는 데이터의 이용조건(부속서 D ODRL 이용정책)과는 별개다.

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
| dct | `http://purl.org/dc/terms/` |
| dcat | `http://www.w3.org/ns/dcat#` |
| dctype | `http://purl.org/dc/dcmitype/` |
| datacite | `http://purl.org/spar/datacite/` |
| prov | `http://www.w3.org/ns/prov#` |
| skos | `http://www.w3.org/2004/02/skos/core#` |
| foaf | `http://xmlns.com/foaf/0.1/` |
| xsd | `http://www.w3.org/2001/XMLSchema#` |
| rdm | `https://std.tta.or.kr/ns/rdm#` |

### A.3 수록본 (병행형 · 정본)

파일 `부속서/부속서A_TTAK.KO-10.0976_context.jsonld`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
{
  "$comment": "TTAK.KO-10.0976 부속서 A — JSON-LD @context (본 부속서는 표준 내용의 일부임). 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/. 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다(운영요령 제19조의3제2항). 근거: 운영요령 제19조의3제7항, 작성지침 6.6.",
  "http://purl.org/dc/terms/license": { "@id": "https://creativecommons.org/licenses/by/4.0/" },
  "@context": {
    "@version": 1.1,
    "dct": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "dctype": "http://purl.org/dc/dcmitype/",
    "datacite": "http://purl.org/spar/datacite/",
    "prov": "http://www.w3.org/ns/prov#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "foaf": "http://xmlns.com/foaf/0.1/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "rdm": "https://std.tta.or.kr/ns/rdm#",

    "Collection": "dctype:Collection",
    "Dataset": "dcat:Dataset",
    "File": "dcat:Distribution",
    "Repository": "dcat:Catalog",
    "SubjectConcept": "skos:Concept",

    "hasPart": { "@id": "dct:hasPart", "@type": "@id" },
    "isPartOf": { "@id": "dct:isPartOf", "@type": "@id" },
    "Identifier": { "@id": "dct:identifier", "@type": "@id" },
    "IdentifierType": "datacite:usesIdentifierScheme",
    "Title": "dct:title",
    "TitleType": "datacite:hasTitleType",
    "Creator": { "@id": "dct:creator", "@type": "@id" },
    "Publisher": { "@id": "dct:publisher", "@type": "@id" },
    "PublicationYear": { "@id": "dct:issued", "@type": "xsd:gYear" },
    "Date": { "@id": "dct:date", "@type": "xsd:date" },
    "DateType": "datacite:hasDateType",
    "Description": "dct:description",
    "Subject": { "@id": "dct:subject", "@type": "@id" },
    "SubjectScheme": { "@id": "skos:inScheme", "@type": "@id" },
    "SubjectID": "skos:notation",
    "SubjectName": "skos:prefLabel",
    "Contributor": { "@id": "dct:contributor", "@type": "@id" },
    "ContributorType": "rdm:contributorType",
    "Contact": "dcat:contactPoint",
    "Rights": "dct:rights",
    "Keyword": "dcat:keyword",
    "AccessType": "dct:accessRights",
    "AccessRestriction": "rdm:dataAccessRestriction",
    "License": { "@id": "dct:license", "@type": "@id" },
    "LicenseName": "rdm:dataLicenseName",
    "Coverage": "dct:coverage",
    "Type": "dct:type",
    "Format": "dct:format",
    "Size": { "@id": "dct:extent", "@type": "xsd:decimal" },
    "Unit": "rdm:sizeUnit",
    "RepositoryUrl": { "@id": "foaf:homepage", "@type": "@id" },
    "RepositoryLanguage": "dct:language",
    "InstitutionName": "rdm:institutionName",
    "InstitutionCountry": "rdm:institutionCountry",
    "ResponsibilityType": "rdm:responsibilityType",
    "InstitutionContact": "rdm:institutionContact",
    "DatabaseAccessType": "rdm:databaseAccessType",
    "DataUpload": "rdm:dataUpload",
    "Versioning": "rdm:versioning",
    "EnhancedPublication": "rdm:enhancedPublication",
    "QualityManagement": "rdm:qualityManagement",
    "wasGeneratedBy": { "@id": "prov:wasGeneratedBy", "@type": "@id" }
  },
  "_meta": {
    "standard": "TTAK.KO-10.0976",
    "title": "연구데이터 관리 및 공유를 위한 메타데이터",
    "profile": "① 지식정보",
    "note": "컬렉션-데이터셋-파일 계층은 dct:hasPart/isPartOf로 그래프화. 주제는 skos:Concept 노드(SubjectScheme·SubjectID·SubjectName). 통제어 값은 문자열로 적고 부속서 B의 sh:in으로 검증. 자체 정의 요소는 https://std.tta.or.kr/ns/rdm# 네임스페이스."
  }
}
```

### A.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서A_TTAK.KO-10.0976_context.jsonld` |
| 형식 | JSON-LD |
| 무결성 확인 값 | `sha256:bad540b23f546dfb59180149ea647f834d19d61493742e6b9d26bcc85f8f39e8` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부속서 B SHACL 형상(값 제약 검증)

**(본 부속서는 표준 내용의 일부임)**

### B.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ③ 데이터 모델의 증빙이다.

### B.2 설계

4절 요소 정의표의 필수 여부·다중성·값 영역을 SHACL 형상으로 옮긴 것이다. 필수 여부와 다중성은 `sh:minCount`·`sh:maxCount`로, 값 범위는 `sh:minInclusive`·`sh:maxInclusive`로, 허용값(코드)은 `sh:in`으로, 길이·형식은 `sh:pattern`·`sh:minLength`·`sh:maxLength`로, 단위는 `sh:hasValue` 또는 `sh:in`으로 대응한다. 형상 전체에 걸리는 규칙(4.6)은 `sh:or`·`sh:closed`·`sh:targetNode`로 표현한다. 요소 정의표를 고치면 이 형상을 다시 생성한다.

### B.3 수록본 (병행형 · 정본)

파일 `부속서/부속서B_TTAK.KO-10.0976_shapes.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.0976 부속서 B — SHACL 형상(값 제약 검증)  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# SHACL 검증 스키마 — TTAK.KO-10.0976
# 4절 요소 정의표(원천)에서 생성: 객체별 필수 여부 → sh:minCount, 다중성(최대 1) → sh:maxCount,
# 통제어(4.5) → sh:in / sh:pattern, 데이터 유형 → sh:datatype / sh:nodeKind, 조건부 필수(4.6) → sh:or.

@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dct: <http://purl.org/dc/terms/> .
@prefix dctype: <http://purl.org/dc/dcmitype/> .
@prefix datacite: <http://purl.org/spar/datacite/> .
@prefix foaf: <http://xmlns.com/foaf/0.1/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix rdm: <https://std.tta.or.kr/ns/rdm#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dct:license <https://creativecommons.org/licenses/by/4.0/> .

rdm:CollectionShape a sh:NodeShape ; ;
  sh:targetClass dctype:Collection ;
  sh:property [ sh:path dct:hasPart ; sh:name "부분 포함" ; sh:nodeKind sh:IRI ; sh:message "부분 포함(dct:hasPart): IRI" ] ;
  sh:property [ sh:path dct:identifier ; sh:name "식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "식별자(dct:identifier): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path datacite:usesIdentifierScheme ; sh:name "식별자 체계" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "ARK" "arXiv" "bibcode" "DOI" "EAN13" "EISSN" "Handle" "ISBN" "ISSN" "ISTC" "LISSN" "LSID" "PMID" "PURL" "UPC" "URL" "URN" "URI" "UCI" ) ; sh:message "식별자 체계(datacite:usesIdentifierScheme): 필수 · 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:title ; sh:name "제목" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "제목(dct:title): 필수 · 최대 1개" ] ;
  sh:property [ sh:path datacite:hasTitleType ; sh:name "제목 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "AlternativeTitle" "Subtitle" "TranslatedTitle" "other" ) ; sh:message "제목 유형(datacite:hasTitleType): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:creator ; sh:name "생성자" ; sh:nodeKind sh:IRI ; sh:message "생성자(dct:creator): IRI" ] ;
  sh:property [ sh:path dct:date ; sh:name "일자" ; sh:datatype xsd:date ; sh:message "일자(dct:date): YYYY-MM-DD 날짜" ] ;
  sh:property [ sh:path datacite:hasDateType ; sh:name "일자 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "Created" "Updated" "Deleted" ) ; sh:message "일자 유형(datacite:hasDateType): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:description ; sh:name "설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "설명(dct:description): 최대 1개" ] ;
  sh:property [ sh:path dct:subject ; sh:name "주제" ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node rdm:SubjectConceptShape ; sh:message "주제(dct:subject): SubjectConcept 객체(주제 명칭 필수)" ] ;
  sh:property [ sh:path dcat:contactPoint ; sh:name "연락처" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path dct:rights ; sh:name "권리" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dcat:keyword ; sh:name "키워드" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:accessRights ; sh:name "접근 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "open" "embargoed" "restricted" "closed" ) ; sh:message "접근 유형(dct:accessRights): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path rdm:dataAccessRestriction ; sh:name "접근 제한" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "feeRequired" "registration" "institutional membership" "non-registration" "free" "other" ) ; sh:message "접근 제한(rdm:dataAccessRestriction): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:or ( [ sh:path dct:date ; sh:maxCount 0 ] [ sh:path datacite:hasDateType ; sh:minCount 1 ] ) .

rdm:DatasetShape a sh:NodeShape ; ;
  sh:targetClass dcat:Dataset ;
  sh:property [ sh:path dct:hasPart ; sh:name "부분 포함" ; sh:nodeKind sh:IRI ; sh:message "부분 포함(dct:hasPart): IRI" ] ;
  sh:property [ sh:path dct:isPartOf ; sh:name "상위 소속" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "상위 소속(dct:isPartOf): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:identifier ; sh:name "식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "식별자(dct:identifier): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path datacite:usesIdentifierScheme ; sh:name "식별자 체계" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "ARK" "arXiv" "bibcode" "DOI" "EAN13" "EISSN" "Handle" "ISBN" "ISSN" "ISTC" "LISSN" "LSID" "PMID" "PURL" "UPC" "URL" "URN" "URI" "UCI" ) ; sh:message "식별자 체계(datacite:usesIdentifierScheme): 필수 · 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:title ; sh:name "제목" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "제목(dct:title): 필수 · 최대 1개" ] ;
  sh:property [ sh:path datacite:hasTitleType ; sh:name "제목 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "AlternativeTitle" "Subtitle" "TranslatedTitle" "other" ) ; sh:message "제목 유형(datacite:hasTitleType): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:creator ; sh:name "생성자" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "생성자(dct:creator): 필수 · IRI" ] ;
  sh:property [ sh:path dct:publisher ; sh:name "발행처" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "발행처(dct:publisher): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:issued ; sh:name "발행연도" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:gYear ; sh:message "발행연도(dct:issued): 필수 · 최대 1개 · YYYY 연도" ] ;
  sh:property [ sh:path dct:date ; sh:name "일자" ; sh:datatype xsd:date ; sh:message "일자(dct:date): YYYY-MM-DD 날짜" ] ;
  sh:property [ sh:path datacite:hasDateType ; sh:name "일자 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "Accepted" "Available" "Copyrighted" "Collected" "Created" "Issued" "Submitted" "Updated" "Valid" ) ; sh:message "일자 유형(datacite:hasDateType): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:description ; sh:name "설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "설명(dct:description): 최대 1개" ] ;
  sh:property [ sh:path dct:subject ; sh:name "주제" ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node rdm:SubjectConceptShape ; sh:message "주제(dct:subject): SubjectConcept 객체(주제 명칭 필수)" ] ;
  sh:property [ sh:path dct:contributor ; sh:name "기여자" ; sh:nodeKind sh:IRI ; sh:message "기여자(dct:contributor): IRI" ] ;
  sh:property [ sh:path rdm:contributorType ; sh:name "기여자 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "ContactPerson" "DataCollector" "DataCurator" "DataManager" "Distributor" "Editor" "Funder" "HostingInstitution" "Producer" "ProjectLeader" "ProjectManager" "ProjectMember" "RegistrationAgency" "RegistrationAuthority" "RelatedPerson" "Researcher" "ResearchGroup" "RightsHolder" "Sponsor" "Supervisor" "WorkPackageLeader" "Other" ) ; sh:message "기여자 유형(rdm:contributorType): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dcat:contactPoint ; sh:name "연락처" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path dct:rights ; sh:name "권리" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dcat:keyword ; sh:name "키워드" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:accessRights ; sh:name "접근 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "open" "embargoed" "restricted" "closed" ) ; sh:message "접근 유형(dct:accessRights): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path rdm:dataAccessRestriction ; sh:name "접근 제한" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "feeRequired" "registration" "institutional membership" "non-registration" "free" "other" ) ; sh:message "접근 제한(rdm:dataAccessRestriction): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:license ; sh:name "라이선스" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "라이선스(dct:license): 최대 1개 · IRI" ] ;
  sh:property [ sh:path prov:wasGeneratedBy ; sh:name "생성 활동" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "생성 활동(prov:wasGeneratedBy): 최대 1개 · IRI" ] ;
  sh:or ( [ sh:path dct:date ; sh:maxCount 0 ] [ sh:path datacite:hasDateType ; sh:minCount 1 ] ) ;
  sh:or ( [ sh:path dct:contributor ; sh:maxCount 0 ] [ sh:path rdm:contributorType ; sh:minCount 1 ] ) .

rdm:FileShape a sh:NodeShape ; ;
  sh:targetClass dcat:Distribution ;
  sh:property [ sh:path dct:isPartOf ; sh:name "상위 소속" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "상위 소속(dct:isPartOf): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:identifier ; sh:name "식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "식별자(dct:identifier): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path datacite:usesIdentifierScheme ; sh:name "식별자 체계" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "ARK" "arXiv" "bibcode" "DOI" "EAN13" "EISSN" "Handle" "ISBN" "ISSN" "ISTC" "LISSN" "LSID" "PMID" "PURL" "UPC" "URL" "URN" "URI" "UCI" ) ; sh:message "식별자 체계(datacite:usesIdentifierScheme): 필수 · 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:title ; sh:name "제목" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "제목(dct:title): 필수 · 최대 1개" ] ;
  sh:property [ sh:path datacite:hasTitleType ; sh:name "제목 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "AlternativeTitle" "Subtitle" "TranslatedTitle" "other" ) ; sh:message "제목 유형(datacite:hasTitleType): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:creator ; sh:name "생성자" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "생성자(dct:creator): 필수 · IRI" ] ;
  sh:property [ sh:path dct:publisher ; sh:name "발행처" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "발행처(dct:publisher): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:issued ; sh:name "발행연도" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:gYear ; sh:message "발행연도(dct:issued): 필수 · 최대 1개 · YYYY 연도" ] ;
  sh:property [ sh:path dct:date ; sh:name "일자" ; sh:datatype xsd:date ; sh:message "일자(dct:date): YYYY-MM-DD 날짜" ] ;
  sh:property [ sh:path datacite:hasDateType ; sh:name "일자 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "Accepted" "Available" "Copyrighted" "Collected" "Created" "Issued" "Submitted" "Updated" "Valid" ) ; sh:message "일자 유형(datacite:hasDateType): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:description ; sh:name "설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "설명(dct:description): 최대 1개" ] ;
  sh:property [ sh:path dct:subject ; sh:name "주제" ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node rdm:SubjectConceptShape ; sh:message "주제(dct:subject): SubjectConcept 객체(주제 명칭 필수)" ] ;
  sh:property [ sh:path dct:contributor ; sh:name "기여자" ; sh:nodeKind sh:IRI ; sh:message "기여자(dct:contributor): IRI" ] ;
  sh:property [ sh:path rdm:contributorType ; sh:name "기여자 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "ContactPerson" "DataCollector" "DataCurator" "DataManager" "Distributor" "Editor" "Funder" "HostingInstitution" "Producer" "ProjectLeader" "ProjectManager" "ProjectMember" "RegistrationAgency" "RegistrationAuthority" "RelatedPerson" "Researcher" "ResearchGroup" "RightsHolder" "Sponsor" "Supervisor" "WorkPackageLeader" "Other" ) ; sh:message "기여자 유형(rdm:contributorType): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dcat:contactPoint ; sh:name "연락처" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path dct:rights ; sh:name "권리" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dcat:keyword ; sh:name "키워드" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:accessRights ; sh:name "접근 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "open" "embargoed" "restricted" "closed" ) ; sh:message "접근 유형(dct:accessRights): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path rdm:dataAccessRestriction ; sh:name "접근 제한" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "feeRequired" "registration" "institutional membership" "non-registration" "free" "other" ) ; sh:message "접근 제한(rdm:dataAccessRestriction): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:license ; sh:name "라이선스" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "라이선스(dct:license): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:coverage ; sh:name "수록 범위" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:type ; sh:name "유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "Event" "Image" "InteractiveResource" "MovingImage" "PhysicalObject" "Service" "Software" "Sound" "StillImage" "Text" "other" ) ; sh:message "유형(dct:type): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:format ; sh:name "형식" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "형식(dct:format): 최대 1개" ] ;
  sh:property [ sh:path dct:extent ; sh:name "크기" ; sh:maxCount 1 ; sh:or ( [ sh:datatype xsd:decimal ] [ sh:datatype xsd:integer ] ) ; sh:minInclusive 0 ; sh:message "크기(dct:extent): 최대 1개 · 0 이상의 수" ] ;
  sh:property [ sh:path rdm:sizeUnit ; sh:name "크기 단위" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "Byte" "Mega Byte" "Giga Byte" "Tera Byte" ) ; sh:message "크기 단위(rdm:sizeUnit): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path prov:wasGeneratedBy ; sh:name "생성 활동" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "생성 활동(prov:wasGeneratedBy): 최대 1개 · IRI" ] ;
  sh:or ( [ sh:path dct:date ; sh:maxCount 0 ] [ sh:path datacite:hasDateType ; sh:minCount 1 ] ) ;
  sh:or ( [ sh:path dct:contributor ; sh:maxCount 0 ] [ sh:path rdm:contributorType ; sh:minCount 1 ] ) .

rdm:RepositoryShape a sh:NodeShape ; ;
  sh:targetClass dcat:Catalog ;
  sh:property [ sh:path dct:identifier ; sh:name "식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "식별자(dct:identifier): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path datacite:usesIdentifierScheme ; sh:name "식별자 체계" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "ARK" "arXiv" "bibcode" "DOI" "EAN13" "EISSN" "Handle" "ISBN" "ISSN" "ISTC" "LISSN" "LSID" "PMID" "PURL" "UPC" "URL" "URN" "URI" "UCI" ) ; sh:message "식별자 체계(datacite:usesIdentifierScheme): 필수 · 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:title ; sh:name "제목" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "제목(dct:title): 필수 · 최대 1개" ] ;
  sh:property [ sh:path datacite:hasTitleType ; sh:name "제목 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "AlternativeTitle" "Subtitle" "TranslatedTitle" "other" ) ; sh:message "제목 유형(datacite:hasTitleType): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:description ; sh:name "설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "설명(dct:description): 최대 1개" ] ;
  sh:property [ sh:path dct:subject ; sh:name "주제" ; sh:minCount 1 ; sh:nodeKind sh:BlankNodeOrIRI ; sh:node rdm:SubjectConceptShape ; sh:message "주제(dct:subject): 필수 · SubjectConcept 객체(주제 명칭 필수)" ] ;
  sh:property [ sh:path dcat:contactPoint ; sh:name "연락처" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path dct:accessRights ; sh:name "접근 유형" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "open" "embargoed" "restricted" "closed" ) ; sh:message "접근 유형(dct:accessRights): 필수 · 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path dct:license ; sh:name "라이선스" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "라이선스(dct:license): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path rdm:dataLicenseName ; sh:name "라이선스 이름" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "라이선스 이름(rdm:dataLicenseName): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:type ; sh:name "유형" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "disciplinary" "governmental" "institutional" "multidisciplinary" "project-related" "other" ) ; sh:message "유형(dct:type): 필수 · 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path foaf:homepage ; sh:name "리포지터리 웹주소" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "리포지터리 웹주소(foaf:homepage): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:language ; sh:name "리포지터리 언어" ; sh:minCount 1 ; sh:datatype xsd:string ; sh:pattern "^[a-z]{3}$" ; sh:message "리포지터리 언어(dct:language): 필수 · ISO 639-3 세 글자 소문자 코드" ] ;
  sh:property [ sh:path rdm:institutionName ; sh:name "기관 이름" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "기관 이름(rdm:institutionName): 필수 · 최대 1개" ] ;
  sh:property [ sh:path rdm:institutionCountry ; sh:name "기관 국가" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:pattern "^[A-Z]{3}$" ; sh:message "기관 국가(rdm:institutionCountry): 필수 · 최대 1개 · ISO 3166-1 alpha-3 세 글자 대문자 코드" ] ;
  sh:property [ sh:path rdm:responsibilityType ; sh:name "기관 책임 유형" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "funding" "general" "main" "sponsoring" "technical" "other" ) ; sh:message "기관 책임 유형(rdm:responsibilityType): 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path rdm:institutionContact ; sh:name "기관 연락처" ; sh:datatype xsd:string ] ;
  sh:property [ sh:path rdm:databaseAccessType ; sh:name "리포지터리 접근 유형" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "open" "restricted" "closed" ) ; sh:message "리포지터리 접근 유형(rdm:databaseAccessType): 필수 · 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path rdm:dataUpload ; sh:name "데이터 제출 유형" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "open" "restricted" "closed" ) ; sh:message "데이터 제출 유형(rdm:dataUpload): 필수 · 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path rdm:versioning ; sh:name "버전 관리" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "yes" "no" "unknown" ) ; sh:message "버전 관리(rdm:versioning): 필수 · 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path rdm:enhancedPublication ; sh:name "출판물 상호참조" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "yes" "no" "unknown" ) ; sh:message "출판물 상호참조(rdm:enhancedPublication): 필수 · 최대 1개 · 4.5 허용값 중 하나" ] ;
  sh:property [ sh:path rdm:qualityManagement ; sh:name "품질 관리" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "yes" "no" "unknown" ) ; sh:message "품질 관리(rdm:qualityManagement): 필수 · 최대 1개 · 4.5 허용값 중 하나" ] .

rdm:SubjectConceptShape a sh:NodeShape ; ;
  sh:targetClass skos:Concept ;
  sh:targetObjectsOf dct:subject ;
  sh:property [ sh:path skos:inScheme ; sh:name "주제 분류체계" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "주제 분류체계(skos:inScheme): 최대 1개 · IRI" ] ;
  sh:property [ sh:path skos:notation ; sh:name "주제 코드" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "주제 코드(skos:notation): 최대 1개" ] ;
  sh:property [ sh:path skos:prefLabel ; sh:name "주제 명칭" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "주제 명칭(skos:prefLabel): 필수 · 최대 1개" ] .
```

### B.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서B_TTAK.KO-10.0976_shapes.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:9de5553e767e30fb4f335de645ebd98b1ea985187bf6c15f809d77cfe12c166c` |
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
| 엔티티 (prov:Entity) | 데이터셋·파일 등 산출물 | Nucleosome positioning on genomic DNA, ex:file-1311 |
| 활동 (prov:Activity) | 데이터 생성·처리 활동 | 관찰·측정 연구 활동 |
| 주체 (prov:Agent) | 생성자·발행처·지원기관 | 김선태, 한국과학기술정보연구원(KISTI), EPSRC |
| 계보 관계 | 위 세 축을 잇는 관계 | 생성(wasGeneratedBy) · 귀속(wasAttributedTo) · 파생(wasDerivedFrom) · 연관(wasAssociatedWith) · 영향(wasInfluencedBy) |

### C.3 수록본 (병행형 · 정본)

파일 `부속서/부속서C_TTAK.KO-10.0976_prov.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.0976 부속서 C — PROV-O 출처 그래프  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# PROV-O 계보 예시 — TTAK.KO-10.0976 (연구데이터 생성 계보, 출처/계보 L2)
# Date·Publisher·PublicationYear·Contributor를 PROV-O 생성/귀속/영향으로 형식화.
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dct:  <http://purl.org/dc/terms/> .
@prefix foaf: <http://xmlns.com/foaf/0.1/> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix ex:   <https://example.org/rdm/> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dct:license <https://creativecommons.org/licenses/by/4.0/> .

ex:dataset-1436 a prov:Entity, dcat:Dataset ;
  dct:title "Nucleosome positioning on genomic DNA" ;
  dct:identifier <http://dx.doi.org/10.7488/ds/1436> ;
  dct:issued "2016"^^xsd:gYear ;
  prov:wasGeneratedBy ex:observation-study ;
  prov:wasAttributedTo ex:researcher ;
  prov:wasInfluencedBy ex:funder .

ex:observation-study a prov:Activity ;
  dct:description "관찰·측정 연구 활동" ;
  prov:startedAtTime "2015-03-01T00:00:00"^^xsd:dateTime ;
  prov:endedAtTime   "2016-07-19T00:00:00"^^xsd:dateTime ;
  prov:wasAssociatedWith ex:researcher ;
  prov:wasAssociatedWith ex:publisher .

ex:researcher a prov:Agent, prov:Person ;
  foaf:name "김선태" .

ex:publisher a prov:Agent, prov:Organization ;
  foaf:name "한국과학기술정보연구원(KISTI)" .

ex:funder a prov:Agent, prov:Organization ;
  foaf:name "EPSRC" ;
  dct:description "연구비 지원 기관(Contributor=Funder)" .

# 파일↔데이터셋 구성(계층)
ex:file-1311 a prov:Entity, dcat:Distribution ;
  dct:isPartOf ex:dataset-1436 ;
  prov:wasDerivedFrom ex:dataset-1436 .
```

### C.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서C_TTAK.KO-10.0976_prov.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:75aa046101e3378704d7e1b795005194f76a13d0b1e5928a6aaf3d7f5725a170` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부속서 D ODRL 이용정책

**(본 부속서는 표준 내용의 일부임)**

### D.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ⑦ 접근/사용 제약의 증빙이다.

### D.2 설계

이 표준을 따라 쌓이는 **데이터**의 이용조건을 ODRL 2.2 정책으로 형식화한다(별표 10 구성요소 ⑦). 허가(permission)·금지(prohibition)·의무(duty)의 세 규칙으로 나누고, 이용 목적은 DUO 식별자로 적어 기계가 대조하게 한다. 산출물 파일 자체의 이용조건(5.1)과는 별개다.

| 유형 | 행위(action) | 적용 목적·조건 | 의무(duty) |
|---|---|---|---|
| 허가 | 이용·복제·배포 | 일반 연구 목적 이용(General Research Use) [DUO_0000042] | 출처 표시·동의 획득 |
| 금지 | 상업적 이용 | 비상업적 이용만(NCU) [DUO_0000046] | — |

### D.3 수록본 (병행형 · 정본)

파일 `부속서/부속서D_TTAK.KO-10.0976_policy.jsonld`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
{
  "$comment": "TTAK.KO-10.0976 부속서 D — ODRL 이용정책 (본 부속서는 표준 내용의 일부임). 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/. 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다(운영요령 제19조의3제2항). 근거: 운영요령 제19조의3제7항, 작성지침 6.6.",
  "http://purl.org/dc/terms/license": { "@id": "https://creativecommons.org/licenses/by/4.0/" },
  "@context": [
    "http://www.w3.org/ns/odrl.jsonld",
    { "duo": "http://purl.obolibrary.org/obo/", "dct": "http://purl.org/dc/terms/" }
  ],
  "@type": "Set",
  "uid": "https://std.tta.or.kr/policy/0976/dataset-policy",
  "dct:conformsTo": "TTAK.KO-10.0976",
  "dct:description": "연구데이터 이용정책 예시. Rights·AccessType(open/embargoed)·DataLicenseName을 dct:license URI + ODRL + DUO 이용조건으로 형식화.",
  "permission": [
    {
      "target": "http://dx.doi.org/10.7488/ds/1436",
      "assigner": "https://example.org/kisti",
      "action": [ "use", "reproduce", "distribute" ],
      "constraint": [
        { "leftOperand": "purpose", "operator": "eq",
          "rightOperand": { "@id": "duo:DUO_0000042" },
          "rdfs:comment": "일반 연구 목적 이용(General Research Use)" }
      ],
      "duty": [
        { "action": "attribute" },
        { "action": [ "obtainConsent" ], "target": "https://creativecommons.org/licenses/by/4.0/" }
      ]
    }
  ],
  "prohibition": [
    { "target": "http://dx.doi.org/10.7488/ds/1436",
      "action": [ "commercialize" ],
      "constraint": [
        { "leftOperand": "purpose", "operator": "eq",
          "rightOperand": { "@id": "duo:DUO_0000046" },
          "rdfs:comment": "비상업적 이용만(NCU)" }
      ] }
  ],
  "_meta": {
    "license": "CC-BY-4.0 (또는 CC-BY-NC)",
    "accessType": "open | embargoed(이용지연) → embargo는 dateTime 제약으로",
    "note": "Embargoed면 permission에 { leftOperand:dateTime, operator:gteq, rightOperand:<해제일> } 추가. DUO_0000042=GRU, DUO_0000046=NCU."
  }
}
```

### D.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서D_TTAK.KO-10.0976_policy.jsonld` |
| 형식 | JSON-LD |
| 무결성 확인 값 | `sha256:8797be157e1ea5bf2a37bb7818ad287fa7ac88640d9c45e416db22abcc748237` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

## 부록 (자유 작성) 참조구현 안내

이 표준은 참조구현을 공개하지 아니한다. 향후 공개하는 경우 이 부록에 위치·언어·라이선스를 적고, 참조구현은 표준의 일부가 아니며 협회는 그 내용에 대하여 보증하지 아니한다는 문구를 함께 둔다(운영요령 제19조의3제8항).

## 부록 (자유 작성) 원 표준 대비 교정 사항

원 표준의 현행 진단에서 확인된 정합성 결함(2건 — 인용표준 분류 오류 1건(DataCite를 참고문헌에 둠), 요소 명칭 불일치 1건)을 이 개정에서 본문·부속서로 교정했다. 교정 결과는 자가점검표 2부에 적었다.

요소 정의표를 원 표준 6·7절과 대조하여 다음을 바로잡았다.

| 구분 | 종전 초안 | 교정 |
|---|---|---|
| 요소 범위 | 원 표준의 요소 일부(22개)만 규정하면서 "26개 전체"로 기재. 파일의 Coverage·Type·Format·Size·Unit, 리포지터리의 RepositoryUrl·RepositoryLanguage·기관 정보·운영 특성(R8~R17·R19·R20), ContributorType·SubjectID·SubjectName이 빠짐 | 원 표준 항목 93개를 모두 대응시켜 객체 5개·요소 42개로 규정. 대응 어휘가 없는 13개는 자체 정의(선언서 2) |
| `AccessRestriction` | 문자열, 값 영역 제한 없음 | 원 표준대로 코드(통제어 DatasetAccessRestrictionType) |
| `AccessType`·`AccessRestriction`의 IRI | `AccessType`을 DCAT에 없는 용어 `dcat:accessRights`에, `AccessRestriction`을 `dct:accessRights`에 매핑 | `AccessType`은 DCAT 3이 접근 권리에 쓰는 `dct:accessRights`로, `AccessRestriction`은 대응 어휘가 없어 자체 정의 `rdm:dataAccessRestriction`으로 옮김 |
| `Rights` | 식별자(IRI) | 원 표준대로 자유 서술 문자열. 기계 판독 이용조건은 `License`·부속서 D |
| `Subject` | 주제 IRI 하나로 축약 | 원 표준의 Subject 묶음을 `SubjectConcept` 객체로 두고 `SubjectScheme`·`SubjectID`·`SubjectName`을 그 요소로 규정 |
| 필수 여부 | 객체 구분 없이 하나로 기재 | 원 표준 부록 Ⅱ-2의 M/R/O를 객체별로 옮기고 조건부 필수를 4.6에 규정 |
| 코드 값의 직렬화 | @context에서 `"@type": "@vocab"`으로 두어 통제어 값이 상대 IRI로 풀리고, 4.2에 "부속서 B sh:in"이라 적었으나 형상에 없음 | 통제어 값을 문자열로 적고 부속서 B에 `sh:in`·`sh:pattern`을 모두 둠 |

원 표준 내부의 불일치 1건 — `InstitutionCountry`의 요소 설명은 ISO 3166-1 alpha-3(예: KOR), 부록 Ⅱ-1은 alpha-2 — 은 요소 설명을 따랐다.
