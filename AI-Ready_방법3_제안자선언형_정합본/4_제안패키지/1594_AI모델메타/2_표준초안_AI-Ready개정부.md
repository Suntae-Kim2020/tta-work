# TTAK.KO-10.1594 AI-Ready 개정 표준초안(개정부) — AI 모델의 학습 데이터세트 관리와 상호운용성 지원을 위한 메타데이터

<!-- hwpx:paper a4 -->
<!-- hwpx:notitle -->
<!-- hwpx:pageimage 원표준_쪽그림/원표준_1쪽.png -->
<!-- hwpx:skip -->
**[원 표준 표지]** 정보통신단체표준(국문표준) · TTAK.KO-10.1594 · 제정일 2025.12.05.

AI 모델의 학습 데이터세트 관리와 상호운용성 지원을 위한 메타데이터

Metadata for Supporting the Management and Interoperability of Training Datasets for AI Models
<!-- hwpx:/skip -->

<!-- hwpx:pagebreak -->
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

<!-- hwpx:pagebreak -->
<!-- hwpx:pagenum roman -->
## 서문

### 1 표준의 목적

이 표준의 목적은 인공지능(AI) 모델과 관련 데이터세트 간의 상호 관계를 구조화하고, 메타데이터를 통해 상호운용성과 재사용성을 높이는 것이다. 따라서 AI 모델의 아키텍처, 학습 및 평가 과정, 활용된 데이터세트에 관한 정보를 기계가 해독 가능한(machine-readable) 온톨로지 형태로 기술함으로써, RDF 기반의 의미적 연결을 구현하고 AI 생태계의 투명성, 신뢰성, 지속가능성 확보에 기여한다.

### 2 주요 내용 요약

이 표준은 다양한 인공지능(AI) 모델과 관련 자산(데이터셋, 문서, 소스코드 등)의 수명 주기 전반에 걸친 메타데이터를 구조적으로 기술하기 위한 표준 온톨로지 스키마를 정의하였다. AI 모델이 점차 복잡해지고 파생 모델이 빠르게 증가함에 따라, 각 모델의 출처(provenance), 재현성(reproducibility), 신뢰성을 확보하는 것이 산업 생태계의 지속가능성을 위해 반드시 필요하다. 특히 모델의 아키텍처, 학습 및 평가 과정, 활용된 데이터세트와 같은 핵심 정보가 플랫폼별로 파편화되어 있거나 비정형 텍스트로만 존재할 경우, 모델 간의 객관적인 성능 비교나 특정 조건의 모델을 검색하는 것이 불가능에 가깝다. 이러한 문제를 해결하기 위해, 이 표준은 AI 모델의 기술적 사양뿐만 아니라 학습, 검증, 평가 등 전체 프로세스와 윤리적 고려사항까지 포괄하는 통합 메타데이터 구조를 제안한다. AIModel, Dataset, TrainingProcess, ModelCard 등의 핵심 클래스와 표준 어휘(DCAT, SKOS, Schema.org) 기반의 속성들을 통해, 다양한 출처의 모델 정보를 기계가 해독 가능한(machine-readable) RDF 지식 그래프 형태로 상호 연결한다. 따라서 이 표준은 AI 모델 정보의 파편화를 극복하고 상호운용성을 증대시키며, 궁극적으로 AI 생태계의 투명성, 신뢰성, 재사용성을 높여 기술 발전에 기여하는 것을 목적으로 한다.

### 3 인용 표준과의 비교

해당없음.

**[개정 추가] AI-Ready 개정의 목적**

이 표준은 「AI 모델의 학습 데이터세트 관리와 상호운용성 지원을 위한 메타데이터」의 개정판이다. 원 표준(제정 2025.12.05)의 적용범위와 데이터 구조를 계승하되, 데이터를 사람과 기계가 함께 읽을 수 있도록 각 데이터 요소의 의미를 전역 어휘 식별자(IRI)에 매핑하고, 그 매핑을 JSON-LD @context로 배포하며, 값 제약·출처·품질·이용조건을 기계가독 부속서로 제공한다. 이로써 이 표준을 따르는 데이터는 별도 해석 없이 상호운용·검증·재이용이 가능해진다.

**AI-Ready 목표 수준** — 기술 대상 프로파일 ③ AI 데이터세트 (모델·학습 데이터 통합 기술) · 필수 시맨틱 · 신태틱 · 데이터 모델 · 출처 (= L2) · 권장 + 운영 · 품질 · 접근 (= L3). (근거: 첨부 「기계가독 산출물 선언서」 및 「AI-Ready 자가점검표」)

<!-- hwpx:pagebreak -->
## Preface

### 1 Purpose

The purpose of this standard is to structure the interrelationships between Artificial Intelligence (AI) models and their associated datasets, and to enhance interoperability and reusability through metadata. By describing information regarding the AI model's architecture, training and evaluation processes, and utilized datasets in a machine-readable ontology, this standard enables RDF-based semantic linkage and contributes to securing the transparency, reliability, and sustainability of the AI ecosystem.

### 2 Summary

This standard defines a standard ontology schema for the structural description of metadata across the entire lifecycle of various artificial intelligence (AI) models and their related assets, including datasets, documents, and source code. As AI models become increasingly complex and derivative models proliferate, ensuring the provenance, reproducibility, and reliability of each model is essential for the sustainability of the industrial ecosystem. In particular, if core information such as a model's architecture, training and evaluation processes, and utilized datasets is fragmented across different platforms or exists only as unstructured text, objective performance comparisons or searches for models meeting specific criteria become nearly impossible. To address these challenges, this standard proposes a unified metadata structure that encompasses not only the technical specifications of AI models but also the entire process of training, validation, and evaluation, as well as ethical considerations. Through core classes such as AIModel, Dataset, TrainingProcess, and ModelCard, and properties based on standard vocabularies (DCAT, SKOS, Schema.org), information from diverse model sources is interconnected in the form of a machine-readable RDF knowledge graph. Therefore, this standard aims to overcome the fragmentation of AI model information and enhance interoperability, ultimately contributing to the transparency, reliability, and reusability of the AI ecosystem.

### 3 Relationship to Reference Standards

None.

<!-- hwpx:pagebreak -->
## 목   차

| 절 | 쪽 |
|---|---|
| 1 적용 범위 | 1 |
| 2 인용 표준 | 1 |
| 3 용어 정의 | 3 |
| 4 약어 | 6 |
| 5 AI 모델 및 데이터세트의 상호운용을 위한 메타데이터 요소 | 6 |
| 　5.1 메타데이터 어휘 개요 | 6 |
| 　5.2 메타데이터 표기 원칙 | 8 |
| 6 AI 모델의 학습 데이터세트 및 프로세스에 대한 메타데이터 스키마 | 9 |
| 　6.1 목적 | 9 |
| 　6.2 클래스와 속성에 대한 메타데이터 표현 | 10 |
| 　6.3 코드·열거값 | 78 |
| 　6.4 단위 | 78 |
| 　6.5 형상 전체에 걸리는 값 제약 | 79 |
| 7 기계가독 산출물 및 부속서 | 80 |
| 　7.1 산출물의 이용조건 | 81 |
| 　7.2 부속서 번호 | 81 |
| 부속서 A JSON-LD @context | 82 |
| 부속서 B SHACL 형상(값 제약 검증) | 90 |
| 부속서 C QUDT/UCUM 단위 정의 | 107 |
| 부속서 D PROV-O 출처 그래프 | 112 |
| 부속서 E Croissant ML 계층(학습·검증·시험 분할) | 116 |
| 부속서 F DQV 품질 측도 | 122 |
| 부속서 G ODRL 이용정책 | 125 |
| 부록 Ⅰ 메타데이터 어휘에 대한 RDF 표현 | 128 |
| 부록 Ⅱ 참조구현 안내 | 132 |
| 부록 Ⅲ 원 표준 대비 교정 사항 | 133 |
| 부록 Ⅳ-1 지식재산권 확약서 정보 | 136 |
| 부록 Ⅳ-2 시험인증 관련 사항 | 137 |
| 부록 Ⅳ-3 본 표준의 연계(family) 표준 | 138 |
| 부록 Ⅳ-4 참고 문헌 | 139 |
| 부록 Ⅳ-5 영문표준 해설서 | 140 |
| 부록 Ⅳ-6 표준의 이력 | 141 |

> 이 초안은 원 표준(제1판, 2025.12.05)의 본문을 **절 번호 그대로** 옮기고, 그 위에 AI-Ready 개정 내용을 더한 개정판 초안이다. 원 표준 본문은 글자 그대로 옮겼으며(원문의 표기 포함), AI-Ready 개정으로 새로 넣는 부분에는 **[개정 추가]**, 원 표준의 내용을 바꾸는 부분에는 **[개정 대체]** 표시를 붙였다. 원 표준의 <표 6-1>~<표 6-19>는 같은 번호의 요소 정의표로 대체하고(6.2.1~6.2.19), 코드·단위·형상 제약은 6.3~6.5에, 기계가독 산출물은 7절과 부속서 A~G에 둔다. 원 표준의 그림 5-1~5-3은 원 표준에서 오려 낸 그림으로 싣는다. 표지와 그다음 쪽(위원회·발행 정보)은 원 표준 제1판의 쪽을 그대로 실었다. 절 번호와 양식은 「정보통신단체표준 작성지침(TTAR-09.0040)」과 그 AI-Ready 개정안(6.5.3·6.5.7·6.6·6.7)을 따른다.

> **작성 주체.** 요소 정의표의 전역 어휘 식별자(IRI) 매핑과 모든 부속서는 **에디터**가 제안 단계의 「기계가독 산출물 선언서」(별지 제11-1호서식)에 따라 작성했다(운영요령 제19조의3제1항, 작성지침 6.5.7). 별도의 공동 에디터(어휘 전문가)를 두지 아니한다. 선언과의 일치는 상정 시 자가점검표(별지 제21-1호서식) 3부에서 확인한다.

<!-- hwpx:pagebreak -->
<!-- hwpx:pagenum digit -->
<!-- hwpx:center -->
!! AI 모델의 학습 데이터세트 관리와 상호운용성 지원을 위한 메타데이터
! (Metadata for supporting the Management and Interoperability of Training Datasets for AI Models)
<!-- hwpx:/center -->

## 1 적용 범위

이 표준은 인공지능(AI, Artificial Intelligence) 모델의 사전학습에 사용되는 학습용 데이터세트의 상호운용성과 체계적인 관리를 지원하기 위한 메타데이터 요소를 정의한다. AI 모델의 학습 정확도 향상, 신뢰성 확보, 그리고 데이터의 재현 가능성을 높이기 위해서 AI 모델과 학습, 검증, 평가에 사용되는 데이터세트 간의 연계 정보를 구조적으로 표현한다. 즉, AI 모델 및 관련 데이터세트의 상호운용성, 체계적인 관리, 활용 편의성 향상을 위해, AI 모델 메타데이터, 데이터세트의 특성, 학습 프로세스, 수행 태스크, 평가 지표, 윤리적 고려사항 등 주요 구성 요소를 명확하게 기술한다.

> **[개정 추가]** 이 표준은 「AI 모델의 학습 데이터세트 관리와 상호운용성 지원을 위한 메타데이터」이 규정하는 데이터의 요소·구조·값 형식을 계승하며(이 절 앞의 원 표준 본문), 그 데이터 요소를 전역 어휘에 매핑하여 기계가독 형식으로 배포하기 위한 요소 정의·인용 표준·부속서 구성을 규정한다. 원 표준의 도메인 규정은 변경 없이 유지되고, 이 개정은 그 위에 기계가독 계층을 더한다.

## 2 인용 표준

**[개정 대체]** 원 표준의 "해당 없음"을 다음으로 대체한다.

다음 표준·어휘는 이 표준의 적용에 필수적이며, 본문에서 인용되는 범위에서 이 표준의 일부를 구성한다. 선언서 2에서 선언한 외부 어휘를 **모두** 등재한다(작성지침 6.5.3 · 운영요령 제19조제1항제9호). 종전에 참고 문헌에 두었던 어휘도 요소 의미가 규범적으로 의존하므로 인용 표준으로 올린다.

| 인용 표준 · 어휘 | 발행 주체 | 이 표준에서의 용도(접두어) | 사용 방식 |
|---|---|---|---|
| JSON-LD 1.1 | W3C | 요소↔IRI 매핑(부속서 A)·Croissant(부속서 E)·ODRL 이용정책(부속서 G)의 규범 직렬화 | 직렬화 규격 |
| RDF 1.1 Turtle | W3C | 부속서 B·C·D·F의 규범 직렬화(.ttl) | 직렬화 규격 |
| DCMI Metadata Terms | DCMI | dct: 식별자·제목·설명·요약·형식·언어·생성일·수정일·발행일·기여자·라이선스·인용·소속·접근 권리 | IRI로 가리킴 |
| Data Catalog Vocabulary (DCAT) 3 | W3C | dcat: 데이터세트·배포본·키워드·주제·대표 웹페이지·이전 버전·버전·다운로드 URL·접근 서비스 | IRI로 가리킴 |
| SKOS Simple Knowledge Organization System | W3C | skos: 태스크 분류 개념(`taskCategory`의 값) / 부속서 C에서 사용 | IRI로 가리킴 |
| schema.org | Schema.org | schema: 모델 버전·작동 예시·추가 기술 사양·문서 URL | IRI로 가리킴 |
| PROV-O: The PROV Ontology | W3C | prov: 모델 파생 기원·프로세스 시작·종료 시각 | IRI로 가리킴 |
| QUDT Schema | QUDT.org | qudt: 평가지표 단위 | IRI로 가리킴 |
| QUDT Units Vocabulary | QUDT.org | unit: 파라미터·지표 단위의 값(6.4) / 부속서 B·C에서 사용 | IRI로 가리킴 |
| Data Quality Vocabulary (DQV) | W3C | dqv: 부속서 F에서 사용 | IRI로 가리킴 |
| ODRL Information Model 2.2 | W3C | odrl: 부속서 G에서 사용 | IRI로 가리킴 |
| Data Use Ontology (DUO) | OBO Foundry | duo: 부속서 G에서 사용 | IRI로 가리킴 |
| Shapes Constraint Language (SHACL) | W3C | sh: 값 검증 언어 — 부속서 B | 검증 언어 규격 |
| Croissant ML Metadata 1.0 | MLCommons | cr: 부속서 E에서 사용 | IRI로 가리킴 |
| XML Schema Part 2: Datatypes | W3C | xsd: 데이터 유형(리터럴) | IRI로 가리킴 |
| ISO/IEC 5259-2 (데이터 품질 — 데이터 품질 측도) | ISO/IEC | 품질 차원 정렬(부속서 F) | 차원 이름·번호를 가리킴(정의문 전재 없음) |

> JSON-LD 1.1과 RDF 1.1 Turtle은 기계가독 부속서를 기록하는 직렬화 규격이고, SHACL은 부속서 B의 형상을 해석하는 검증 언어 규격이다. 부속서가 그 규칙대로 읽혀야 성립하므로 규범적으로 의존하며(작성지침 6.5.3 셋째 문단), 규격의 본문은 옮겨 적지 아니한다.
>
> 모든 외부 어휘는 그 표준이 정의한 용어·클래스·속성·데이터 타입을 **IRI로 가리키기만** 하고 정의문을 옮겨 적지 아니한다. 따라서 작성지침 6.5.3 단서에 따라 직접 인용에 해당하지 아니하며, ISO/IEC 표준도 같은 방식으로 등재한다. 각 요소의 정의는 6.2절에서 **이 표준의 말로** 쓴다.

## 3 용어 정의

**3.1 AI 모델 (Artificial Intelligence Model)**

데이터세트를 학습하여 특정 패턴을 탐지하는 인공지능(AI) 프로그램

**3.2 파라미터 (Parameter)**

AI 모델이 학습 과정에서 데이터로부터 스스로 학습하여 최적화하는 내부 변수로, 모델의 예측 성능을 결정하는 핵심 요소로, 신경망의 가중치(weights)와 편향(biases) 등이 이에 해당함

**3.3 초매개변수 (Hyperparameter)**

AI 모델의 학습 프로세스를 제어하는 값으로, 모델 훈련 전에 설정되며, 학습률, 배치 크기, 에폭 수 등이 이에 해당함

[출처: TTA 정보통신용어사전]

**3.4 평가지표 (Metric)**

AI 모델의 성능을 정량적으로 평가하기 위한 기준 값 또는 계산 공식으로 정확도, 정밀도, F1 점수 등이 이에 해당함

**3.5 문서 (Document)**

AI 모델 또는 데이터세트와 관련된 설명 문서로 AI 분야에서는 모델 카드, 데이터시트 및 데이터세트 등과 같이 모델 및 데이터의 특성, 성능, 한계, 윤리적 고려사항 등을 체계적으로 기술한 형태

[출처: Mitchell, Margaret 등, Model cards for model reporting, Association for Computing Machinery (ACM), 2019]

**3.6 윤리 고려사항 (Ethical Consideration)**

AI 모델의 개발 및 배포 과정에서 고려해야 할 윤리적 이슈로, 편향, 차별, 안전성, 데이터 프라이버시 등을 포함함

[출처: Smekhova, Anna, Implementing the OECD AI Principles: Challenges and Best Practices, OECD Publishing, 2022]

**3.7 활용 정보 (Usage)**

AI 모델의 권장 사용 사례, 제한 사항, 사용 조건 등을 명시한 정보로, 재사용성 및 신뢰성 확보에 기여함

**3.8 파생 모델 관계 (Derivative Relation)**

특정 AI 모델이 어떤 상위 모델(Parent Model)로부터 파생되었는지를 나타내는 계보(Lineage) 또는 출처(Provenance) 관계로, 모델 재사용이 보편화된 현대 AI 생태계에서 모델의 신뢰성과 재현성을 보장하는 핵심 속성

**3.9 학습 프로세스 (Training Process)**

AI 모델을 생성하기 위해 데이터를 기반으로 알고리즘을 최적화하는 일련의 절차. 학습 데이터, 검증 데이터, 초매개변수 설정, 반복(epoch) 수, 최적화 방법 등으로 구성되며 모델 성능 향상과 일반화 능력 확보를 위한 핵심 단계

[출처: Pedregosa, F. 등, Scikit-learn: machine learning in python, Journal of Machine Learning Research (JMLR), 2011]

**[개정 추가]** AI-Ready 개정으로 다음 용어를 추가한다(3.10~3.14).

**3.10 전역 어휘 식별자(IRI)**

요소의 의미를 전 세계적으로 유일하게 가리키는 식별자. 이 표준은 각 요소를 하나의 IRI에 매핑한다.

**3.11 @context**

JSON 키를 IRI에 연결하는 JSON-LD 규범 매핑 파일. 부속서 A로 배포한다.

**3.12 프로파일**

데이터의 성격에 따른 AI-Ready 적용 유형(① 지식정보 / ② 자기기술형 레코드 / ③ AI 데이터세트 / ④ 품질 지표).

**3.13 기계가독 산출물**

데이터의 구조·의미를 정의하여 기계가 직접 처리할 수 있는 형식으로 제공하는 표준의 규범 내용(운영요령 제2조제1항제8호). 이 표준에서는 부속서로 제공한다.

**3.14 병행형 · 참조형**

기계가독 산출물을 부속서에 전문 수록하고 파일로도 제공하는 형태(병행형)와, 부속서에 규범적 참조 명세를 두고 실물을 외부 저장소에 두는 형태(참조형). 작성지침 6.6.

## 4 약어

DCAT　Data Catalog Vocabulary<br>RDF　Resource Description Framework<br>SKOS　Simple Knowledge Organization System<br>KOAI　KOrea Artificial Intelligence<br>URI　Uniform Resource Identifier

## 5 AI 모델 및 데이터세트의 상호운용을 위한 메타데이터 요소

### 5.1 메타데이터 어휘 개요

AI 모델의 성능 향상과 재현 가능성 확보를 위해서는 단순히 모델 자체의 구조를 정의하는 것을 넘어, 모델이 학습에 사용한 데이터세트, 적용된 학습 과정, 설정된 초매개변수, 평가 방식, 문서 정보 등 다양한 메타데이터 요소들을 체계적으로 관리할 필요가 있다. 특히 최근에는 동일한 사전학습 모델(pretrained model)이라 하더라도 파인튜닝(fine-tuning) 대상 태스크, 초매개변수 설정, 학습에 사용된 데이터세트의 성격에 따라 모델의 성능과 특성이 달라지는 사례가 많아지고 있다. 이에 본 표준에서는 AI 모델의 구조와 학습 맥락을 명시적으로 표현하기 위한 메타데이터 클래스를 정의하고, 각 클래스에 대해 식별 가능한 속성(Property)을 제시하였다. 핵심 클래스에는 koai:AIModel, koai:Dataset, koai:Task, koai:ModelProcess, koai:Parameter, koai:HyperParameter, koai:Metric, koai:Document, koai:Usage, koai:EthicalConsideration, koai:ModelDerivation 등이 포함되며, 이들은 RDF 기반으로 구성 가능하도록 고유 URI와 관계속성을 통해 구조화될 수 있다.

<!-- hwpx:figure 원표준_쪽그림/그림5-1.png 200 -->
<!-- hwpx:skip -->
![(그림 5-1) 허깅페이스에서 제안하고 있는 파이프라인 기반의 AI 모델의 재현성 방안](원표준_쪽그림/그림5-1.png)
<!-- hwpx:/skip -->

(그림 5-1) 허깅페이스에서 제안하고 있는 파이프라인 기반의 AI 모델의 재현성 방안

그림 5-1과 같이 허깅페이스(Hugging Face)에서 제안된 파이프라인 흐름(사전학습 → 다운스트림 태스크 → 파인튜닝 모델)과 매핑된다[참고문헌 1]. 특히 그림에서는 모델, 데이터세트, 학습 프로세스가 서로 연계되며, 동일한 베이스 모델을 기반으로 다양한 실험과 파인튜닝이 이루어지는 것을 보여준다. 그림 5-2는 AI 모델 재현성을 보장하기 위한 주요 메타데이터 항목을 시각화한 것으로, 모델 운용을 위한 기본 메타데이터, 초매개변수, 데이터세트 메타데이터를 구분하고 이를 조합해 재현 가능한 AI 파이프라인을 구성할 수 있음을 보인다. 따라서 AI 모델의 학습 데이터세트의 관리, 처리 방법 및 환경에 대한 명세를 위해 그림 5-2에서 보이는 항목들을 명세하기 위한 메타데이터 항목을 정의한다.

<!-- hwpx:figure 원표준_쪽그림/그림5-2.png 200 -->
<!-- hwpx:skip -->
![그림 5-2 (원 표준에 표제 없음)](원표준_쪽그림/그림5-2.png)
<!-- hwpx:/skip -->

그림 5-3은 AI 모델, 데이터세트 및 처리 프로세스를 명세하기 위한 클래스와 클래스의 관계를 보인다. 본 표준에서 정의하는 메타데이터 항목과 구조는 사전학습 AI 모델의 재사용, 전이학습, 평가 및 설명가능성 확보를 위한 기초 체계를 제공한다.

<!-- hwpx:figure 원표준_쪽그림/그림5-3.png 200 -->
<!-- hwpx:skip -->
![(그림 5-3) AI 모델, 데이터세트 및 프로세스를 위한 클래스들 간 관계도](원표준_쪽그림/그림5-3.png)
<!-- hwpx:/skip -->

(그림 5-3) AI 모델, 데이터세트 및 프로세스를 위한 클래스들 간 관계도

### 5.2 메타데이터 표기 원칙

본 표준에서 사용되는 클래스와 속성에 대한 어휘를 기술하기 위해서 사용하는 항목의 설명은 다음의 <표 5-1>과 같다.

**<표 5-1> 메타데이터 표기 속성**

| 항목명 | 설명 |
|---|---|
| 번호 | 각 속성 항목의 고유 번호를 나타내며, 본 표준 내에서 참조하거나 식별할 때 사용된다. |
| 속성명 | 메타데이터에서 정의된 속성의 이름으로 일반적으로 RDF 속성의 로컬 이름을 구성하는데 사용된다. |
| 접두어(prefix) | 속성이 소속된 네임스페이스의 접두어를 표기하는데 사용된다.<br>예시: koai, dct, dcat, skos, schema 등 |
| 범위(Range) | 해당 속성(Property)이 가질 수 있는 값의 데이터 타입 또는 클래스 유형을 정의하는 제약 조건이다. 예시로 rdfs:Literal(일반 텍스트)이나 xsd:dateTime(날짜/시간)과 같은 단순 데이터 형식일 수도 있고, 다른 클래스의 인스턴스가 되어 클래스 간의 관계를 표현할 수도 있다. |
| 설명 | 해당 용어가 법률에 있으면 우선적으로 적용하고, 정의를 수정하지 않는다. |
| 필수여부 | 각 속성에 필수 여부를 명시하고 ‘필수(Mandatory, M)’, ‘권장(Recommended, R)’, ‘선택(Optional, O)’ 으로 구분하여 표기된다. |

> **[개정 추가]** 6.2.1~6.2.19의 요소 정의표는 <표 5-1>의 항목을 작성지침 <표 6-5>의 컬럼으로 나누어 적는다. 번호는 (가)의 '원 표준 근거'(`<표 6-n> #k`)로, 속성명은 요소 이름으로, 접두어는 (다)의 출처·전역 어휘 식별자(IRI)로, 범위는 (나)의 데이터 유형·값 영역으로, 설명은 (가)의 정의로, 필수여부는 (나)의 필수 여부로 옮긴다. M은 필수, R은 선택(권장), O는 선택이다(6.2).

## 6 AI 모델의 학습 데이터세트 및 프로세스에 대한 메타데이터 스키마

### 6.1 목적

AI 모델의 학습 및 운용과 관련된 메타데이터를 구조적으로 정의하는 것은 모델의 신뢰성, 재현성, 투명성, 그리고 재사용성을 보장하는 데 필수적입니다. 본 표준은 총 18개의 주요 클래스와 그 관계 속성을 중심으로, AI 모델이 개발되고 배포되는 전 과정을 체계적으로 기술할 수 있는 온톨로지 기반의 스키마를 정의한다. 이 스키마는 AI 모델(AIModel), 데이터세트(Dataset), 프로세스(ModelProcess), 초매개변수(HyperParameter), 실행 환경(ExecutionEnvironment)등 핵심 클래스를 포함한다. 특히, 프로세스의 상속 관계(예: ModelProcess-TrainingProcess), 데이터의 구성 관계(예: Dataset-TrainingSet), 그리고 각 프로세스와 연관된 메트릭(Metric) 및 실행 환경등의 관계를 명확히 정의함으로써, 메타데이터의 추적성과 상호 연결성을 높일 수 있다.

이렇게 구조화된 관계들은 특정 모델이 어떤 조건에서 어떤 데이터를 기반으로 학습되었는지에 대한 계보(Lineage)를 명확히 추적할 수 있게 합니다.이는 AI 모델 및 데이터세트의 재사용성을 높이고, 동일한 학습 조건을 정밀하게 재현하거나 개선된 조건을 설계하는 데 필수적인 기반이 될 수 있다. 나아가 본 표준은 모델의 사용 목적, 윤리적 고려사항, 문서화 수준 등 생애주기 전반의 정보를 포괄한다. 각 클래스별 속성은 이름, 범위(데이터 타입), 설명, 필수 여부로 상세히 기술되어 사용자의 직관적인 이해를 도울 수 있이다. 또한, 이러한 속성 정보는 RDF 기반 표현으로의 변환 및 시맨틱 질의(SPARQL) 수행을 통해 실제 시스템에 유연하게 적용할 수 있도록 설계되었다.

### 6.2 클래스와 속성에 대한 메타데이터 표현

**[개정 추가] 요소 정의표**

이 절이 AI-Ready 개정의 핵심이며, 모든 기계가독 부속서가 파생되는 원천이다. 원 표준 6.2절은 클래스 19개의 속성 표(<표 6-1>~<표 6-19>)에 속성 162행을 정의한다. 이 표준은 같은 속성(같은 접두어·이름)을 하나로 묶고 원 표준의 행을 빠짐없이 대응시켜 **객체 24개와 요소 139개**로 규정한다(6.2.1~6.2.19 각 표 (가)의 '원 표준 근거'). 원 표준이 본문에서만 서술한 연결 속성 3개(`hasFile`·`hasConfiguration`·`accessService`)도 요소로 두었고, AI-Ready 개정으로 신설한 요소는 `wasDerivedFrom`·`accessRights`와 단위 코드 2개(`unitCode`·`metricUnitCode`)다.

컬럼이 14개로 많으므로 작성지침 <표 6-5>의 허용에 따라 각 표를 셋으로 나누었다 — (가)는 요소의 의미(요소 이름·표시명·정의·기본값·예시), (나)는 값의 형식(데이터 유형·값 영역·다중성·필수 여부·단위), (다)는 어휘 바인딩(출처·버전·전역 어휘 식별자·비고)이다. 세 표는 요소 이름으로 이어진다. (다)의 버전 컬럼은 이 개정이 채택될 때 부여되는 판(R1)을 적는다. 이 개정에서 모든 요소에 전역 어휘 식별자·값 형식 컬럼이 새로 붙으므로, 원 표준에 있던 요소도 마지막으로 바뀐 판은 R1이다.

> **작성 원칙.** 정의는 원 표준의 속성 '설명'과 클래스 설명(6.2절)·용어 정의(3절)를 이 표준의 말로 계승하고, 외부 어휘의 정의문은 옮겨 적지 않는다(작성지침 6.5.3). 예시는 원 표준의 설명에 든 예와 부록 Ⅰ의 RDF 예에서 가져왔으며, 원 표준에 예가 없으면 그렇게 적었다. 요소 이름(직렬화 키)은 원 표준의 속성명을 그대로 쓴다. 원 표준이 실재하지 않는 외부 어휘 용어(예: `dct:documentTitle`, `dct:trainingStartDate`)로 표기한 속성은 같은 뜻의 실재 용어에 매핑하고 비고에 원 표기를 남겼다. 필수 여부는 원 표준의 M/R/O를 객체별로 옮겼다 — M은 필수, R(권장)은 선택(권장), O는 선택이다. 하위 객체(`TrainingSet`·`ValidationSet`·`TestSet` ← `Dataset`, `HyperParameter` ← `Parameter`)는 상위 객체의 요소와 필수 여부를 상속한다. 다중성은 원 표준에 규정이 없어 이 개정에서 한 객체에 올 수 있는 **최대 개수**로 정했으며, 최소 개수는 필수 여부를 따른다(필수이면 1개 이상).

> **개정부 초안의 범위.** 14개 컬럼을 모두 채웠다. 예시 데이터 인스턴스(문서 전체 예)는 통합본 작성 시 추가한다.

각 요소의 의미를 **이 표준의 말로** 적는다(작성지침 6.5.7 <표 6-5> '정의'). 원 표준이 여러 클래스에 같은 속성을 정의한 경우 하나로 묶고, 객체별 차이는 정의 안에 밝혔다. '원 표준 근거'의 `<표 6-n> #k`는 원 표준 속성 표의 번호다.

전역 어휘 식별자(IRI) 컬럼은 에디터가 선언서 2의 어휘 범위 안에서 작성했다. 기존 어휘에 대응 용어가 없는 요소는 '자체 정의'로 적고 이 표준의 네임스페이스(`https://std.tta.or.kr/ns/koai#`)에 둔다. 직렬화 키(@context의 키)는 요소 이름과 같다. 서로 다른 요소가 같은 IRI를 쓰는 경우(예: `title`·`documentTitle` → `dct:title`)는 소속 객체가 달라 충돌하지 않는다.

**[개정 추가] 객체(클래스)**

요소가 소속되는 객체다. 객체는 값을 갖지 않으므로 다중성·필수 여부는 해당 없음이다. 정의는 원 표준 6.2절의 클래스 설명과 3절의 용어 정의를 계승한다.

| 객체 이름 | 표시명 | 정의 | 원 표준 근거 | 출처 | 전역 어휘 식별자(IRI) |
|---|---|---|---|---|---|
| `AIModel` | AI 모델 | 데이터세트를 학습하여 특정 패턴을 탐지하는 인공지능 프로그램. 이 객체는 AI 모델의 구조적 특성과 식별 정보를 기술하는 중심 객체다. | 6.2.1 · 3.1 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#AIModel`) |
| `ModelDerivation` | 모델 파생 | 특정 AI 모델이 어떤 상위 모델로부터 파생되었는지를 나타내는 계보(출처) 관계. 원본 모델과 파생 모델 사이의 파생 방식·시점·맥락을 기록한다. | 6.2.2 · 3.8 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#ModelDerivation`) |
| `Dataset` | 데이터세트 | AI 모델의 학습·검증·평가 과정에서 사용되는 데이터세트. 데이터의 생성·사용·관리·재사용에 필요한 정보를 가지며, 학습용·검증용·테스트용 데이터세트의 상위 객체다. | 6.2.3 (원 표준 표기 koai:Dataset) | Data Catalog Vocabulary (DCAT) 3 | `http://www.w3.org/ns/dcat#Dataset` |
| `TrainingSet` | 학습용 데이터세트 | 모델 학습에 쓰는 데이터세트. `Dataset`의 하위 객체로 `Dataset`의 모든 요소를 상속한다. | <표 6-3> #20 · 6.2.3 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#TrainingSet`) |
| `ValidationSet` | 검증용 데이터세트 | 모델 검증에 쓰는 데이터세트. `Dataset`의 하위 객체로 `Dataset`의 모든 요소를 상속한다. | <표 6-3> #21 · 6.2.3 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#ValidationSet`) |
| `TestSet` | 테스트용 데이터세트 | 모델 시험(테스트)에 쓰는 데이터세트. `Dataset`의 하위 객체로 `Dataset`의 모든 요소를 상속한다. | <표 6-3> #22 · 6.2.3 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#TestSet`) |
| `Task` | 태스크 | 인공지능 모델이 수행하는 기능적 작업 또는 문제 유형. AI 모델과 데이터세트를 연결하는 중심 개념이다. | 6.2.4 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#Task`) |
| `Parameter` | 파라미터 | AI 모델 또는 학습 프로세스에서 사용되는 파라미터(변수)의 정의와 값. `HyperParameter`의 상위 객체다. | 6.2.5 · 3.2 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#Parameter`) |
| `HyperParameter` | 초매개변수 | AI 모델의 학습 프로세스를 제어하는 값으로, 모델 훈련 전에 설정된다(학습률·배치 크기·에폭 수 등). `Parameter`의 하위 객체로 `Parameter`의 요소를 상속한다. | 6.2.6 · 3.3 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#HyperParameter`) |
| `Metric` | 평가지표 | AI 모델의 성능을 정량적으로 평가하기 위한 기준 값 또는 계산 공식(정확도·정밀도·F1 점수 등). | 6.2.7 · 3.4 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#Metric`) |
| `Document` | 문서 | AI 모델 또는 데이터세트와 관련된 설명 문서(모델 카드·데이터시트 등). 모델·데이터의 특성·성능·한계·윤리적 고려사항을 체계적으로 기술한다. | 6.2.8 · 3.5 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#Document`) |
| `EthicalConsideration` | 윤리 고려사항 | AI 모델의 개발·배포 과정에서 고려해야 할 윤리적 이슈(편향·차별·안전성·데이터 프라이버시 등). | 6.2.9 · 3.6 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#EthicalConsideration`) |
| `Usage` | 활용 정보 | AI 모델의 권장 사용 사례·제한 사항·사용 조건 등 실제 적용 사례와 활용 맥락을 명시한 정보. | 6.2.10 · 3.7 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#Usage`) |
| `ModelProcess` | 모델 프로세스 | 인공지능 모델이 학습되는 전 과정을 설명하는 객체. 사용된 데이터·초매개변수·컴퓨팅 환경·프레임워크를 포함하며, 학습·검증·평가 프로세스의 상위 객체다. | 6.2.11 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#ModelProcess`) |
| `TrainingProcess` | 학습 프로세스 | AI 모델을 생성하기 위해 데이터를 기반으로 알고리즘을 최적화하는 일련의 절차. `ModelProcess`의 하위 객체다. | 6.2.12 · 3.9 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#TrainingProcess`) |
| `ValidationProcess` | 검증 프로세스 | 모델 학습 도중 또는 완료 후 성능을 중간 평가하고 초매개변수를 조정하는 검증 과정. `ModelProcess`의 하위 객체다. | 6.2.13 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#ValidationProcess`) |
| `EvaluationProcess` | 평가 프로세스 | 완성된 AI 모델의 최종 성능을 평가하는 과정. `ModelProcess`의 하위 객체다. | 6.2.14 (6.2.11의 TestProcess) | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#EvaluationProcess`) |
| `ExecutionEnvironment` | 실행 환경 | AI 모델이 학습·검증·테스트·추론 등의 과정에서 실행된 환경적 조건(GPU 종류·프레임워크 버전 등). | 6.2.15 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#ExecutionEnvironment`) |
| `AccessService` | 접근 서비스 | AI 모델의 접근성과 관련된 정책·조건(전체 공개·접근 요청 필요(gated)·비공개(private) 등)을 기술하는 객체. | 6.2.16 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#AccessService`) |
| `ModelFile` | 모델 파일 | AI 모델 저장소를 구성하는 개별 파일(가중치·설정·토크나이저 등). 배포본(`dcat:Distribution`)의 하위 객체다. | 6.2.17 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#ModelFile`) |
| `ModelCard` | 모델 카드 | AI 모델의 목적·용도·한계·평가 방식 등을 종합적으로 기술하는 모델 설명서. | 6.2.18 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#ModelCard`) |
| `Configuration` | 모델 구성 | AI 모델의 내재적인 구조와 아키텍처를 결정하는 고유한 설정값(모델 유형·레이어 수·히든 크기 등). 실행 환경(`ExecutionEnvironment`)과 구분된다. | 6.2.19 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#Configuration`) |
| `Platform` | 플랫폼 | 데이터세트가 제공되는 플랫폼. 원 표준은 범위로만 쓰고 요소를 정의하지 않는다. | <표 6-3> #11 범위 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#Platform`) |
| `ComputeResource` | 컴퓨팅 자원 | 학습에 사용된 컴퓨팅 자원. 원 표준은 범위로만 쓰고 요소를 정의하지 않는다. | <표 6-11> #5 범위 | 이 표준 | 자체 정의 (`https://std.tta.or.kr/ns/koai#ComputeResource`) |

#### 6.2.1 AIModel 클래스

AIModel클래스는 AI 모델의 구조적 특성과 식별 정보를 기술하는 중심 클래스이다. 이 클래스는 모델의 재현성, 버전 추적, 기술 스택 파악을 위해 AIModel 의 identifier(고유 식별자), modelName(모델 이름), modelArchitecture(아키텍처), version(버전), license(라이선스) 등의 핵심 속성을 포함한다. 또한, 모델 등록 및 관리에 필요한 기본 요건을 보장하고자 identifier(모델 식별자), modelName(모델명), releaseDate(배포일), license(라이센스) 등은 필수(M) 속성으로 지정되었다. 반면, library(연관 라이브러리)나 modelDescription(모델 설명) 등은 선택적(R) 속성으로 두어 유연성을 확보하였다.

또한, 허깅페이스(Hugging Face)나 AI 허브(AI Hub)와 같은 다양한 모델 허브 간의 상호운용성을 높이기 위해, dct나 koai와 같은 공통 접두어(namespace)와 표준 RDF 범위(range)를 일관되게 적용하여 설계되었다.

**[개정 대체]** 원 표준의 <표 6-1>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2). 표 끝의 `hasFile`·`hasConfiguration`·`accessService`·`wasDerivedFrom`는 원 표준의 표에 없는 요소다((가)의 '원 표준 근거').

**<표 6-1> AIModel 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `identifier` | 식별자 | 모델 또는 데이터세트의 고유 식별자. | 해당 없음 | gpt-3.5-turbo (부록 Ⅰ 예) | <표 6-1> #1 · <표 6-3> #1 |
| `modelName` | 모델명 | 모델 이름. | 해당 없음 | ChatGPT (부록 Ⅰ 예) | <표 6-1> #2 |
| `description` | 설명 | 모델·태스크·파라미터에 대한 설명. 태스크는 그 목적이나 기능을, 파라미터는 그 의미나 역할을 서술한다. | 해당 없음 | GPT-3.5-turbo는 OpenAI가 개발한 대규모 언어 모델입니다. (부록 Ⅰ 예) | <표 6-1> #3 · <표 6-4> #3 · <표 6-5> #4 |
| `modelArchitecture` | 모델 아키텍처 | 모델의 아키텍처 명칭. | 해당 없음 | Decoder-only Transformer (부록 Ⅰ 예) | <표 6-1> #4 |
| `framework` | 프레임워크 | 모델 개발에 사용된 프레임워크. | 해당 없음 | PyTorch (부록 Ⅰ 예) | <표 6-1> #5 |
| `softwareVersion` | 모델 버전 | 모델 버전 정보. | 해당 없음 | 3.5 (부록 Ⅰ 예) | <표 6-1> #6 |
| `releaseDate` | 공개일 | 모델 공개일. | 해당 없음 | 2024-11-01T00:00:00Z (부록 Ⅰ 예) | <표 6-1> #7 |
| `license` | 라이선스 | 모델·데이터세트·문서에 적용되는 라이선스. 모델은 라이선스를 가리키는 URI로, 데이터세트·문서는 라이선스 유형·정보를 적는다. | 해당 없음 | https://spdx.org/licenses/Apache-2.0 (모델) | <표 6-1> #8 · <표 6-3> #7 · <표 6-8> #13 |
| `library` | 연관 라이브러리 | 모델과 연관된 라이브러리. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #9 |
| `language` | 언어 | 모델이 사용하는 언어, 또는 데이터세트에 사용된 언어나 언어 유형. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #10 · <표 6-3> #4 |
| `organization` | 개발 기관 | 모델을 개발한 기관. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #11 |
| `modelSize` | 모델 크기 | 모델 파라미터 수 또는 용량. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #12 |
| `hasTask` | 수행 태스크 | 모델이 수행할 수 있는 태스크(`Task`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #13 |
| `hasDocument` | 문서 | 모델과 관련된 문서 또는 모델 카드(`Document`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #14 |
| `sourceCode` | 소스코드 | 모델의 소스코드 링크. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #15 |
| `providedQuants` | 양자화 버전 | 모델이 제공하는 양자화 버전. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #16 |
| `adapters` | 어댑터 | 모델의 어댑터 정보. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #17 |
| `finetunes` | 파인튜닝 모델 | 이 모델을 파인튜닝한 모델 목록(`AIModel`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #18 |
| `hasDerivativeRelation` | 파생 관계 | 모델의 파생 관계를 구조화한 객체(`ModelDerivation`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #19 |
| `intendedUse` | 사용 목적 | 모델 또는 데이터세트의 의도된 사용 목적. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #20 · <표 6-8> #10 |
| `hasTrainingProcess` | 학습 프로세스 | 모델이 학습된 프로세스(`TrainingProcess`)를 연결한다. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #21 |
| `hasExecutionEnvironment` | 운영 환경 | 모델의 운영 환경(`ExecutionEnvironment`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #22 |
| `hasRepository` | 저장소 | 모델의 저장소 링크. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #23 |
| `workExample` | 사용 사례 | 모델의 실제 사용 사례(`Usage`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #24 |
| `downloadCount` | 월간 다운로드 수 | 모델의 월간 다운로드 수. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #25 |
| `likeCount` | 좋아요 수 | 모델의 '좋아요' 수. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #26 |
| `downloadsAllTime` | 전체 다운로드 수 | 모델의 전체 기간 다운로드 수. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #27 |
| `workExampleUrl` | 작동 예시 URL | 모델의 작동 예시(데모) URL. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #28 |
| `hasSpaceDemo` | 데모 애플리케이션 | 모델을 활용한 구체적인 애플리케이션. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #29 |
| `additionalProperty` | 추가 기술 사양 | safetensors 유무 등 기타 기술 사양(`schema:PropertyValue`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #30 |
| `modelType` | 모델 유형 | 모델의 근본적인 아키텍처 유형. | 해당 없음 | bert · gpt2 | <표 6-1> #31 · <표 6-19> #1 |
| `landingPage` | 대표 웹페이지 | 모델의 정보를 볼 수 있는 대표 웹페이지. | 해당 없음 | https://openai.com/chatgpt (부록 Ⅰ 예) | <표 6-1> #32 |
| `hasSafetensors` | safetensors 제공 | 모델 가중치가 safetensors 포맷으로 제공되는지 여부. | 해당 없음 | true | <표 6-1> #33 |
| `hasFile` | 모델 파일 | 모델을 구성하는 파일(`ModelFile`). 하나의 모델이 여러 파일을 가진다(1:N). | 해당 없음 | config.json · pytorch_model.bin (부록 Ⅰ 예) | 6.2.17 본문(표에 없음) |
| `hasConfiguration` | 모델 구성 | 모델의 고유한 구조적 설정(`Configuration`). | 해당 없음 | 원 표준에 예시 없음 | 6.2.19 본문(표에 없음) |
| `accessService` | 접근 서비스 | 모델의 접근 정책(`AccessService`). | 해당 없음 | 원 표준에 예시 없음 | 6.2.16 본문(표에 없음) |
| `wasDerivedFrom` | 파생 기원 | 모델이 파생된 원본 모델. 부속서 D의 출처 그래프와 같은 관계를 모델에 직접 적는다. | 해당 없음 | 원 표준에 예시 없음 | 원 표준에 없음 — AI-Ready 개정으로 신설(부속서 D) |

**<표 6-1> AIModel 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `identifier` | 식별자 | 문자열 | 제한 없음 | 최대 1 | AIModel, Dataset 필수 | 해당 없음 |
| `modelName` | 모델명 | 문자열 | 제한 없음 | 최대 1 | AIModel 필수 | 해당 없음 |
| `description` | 설명 | 문자열 | 제한 없음 | 최대 1 | AIModel, Task 선택(권장) · Parameter 선택 | 해당 없음 |
| `modelArchitecture` | 모델 아키텍처 | 문자열 | 제한 없음 | 최대 1 | AIModel 필수 | 해당 없음 |
| `framework` | 프레임워크 | 문자열 | 제한 없음 | 최대 1 | AIModel 필수 | 해당 없음 |
| `softwareVersion` | 모델 버전 | 문자열 | 제한 없음 | 최대 1 | AIModel 필수 | 해당 없음 |
| `releaseDate` | 공개일 | 날짜시간 | xsd:dateTime | 최대 1 | AIModel 필수 | 해당 없음 |
| `license` | 라이선스 | 객체마다 다름 | AIModel: 라이선스 IRI · Dataset, Document: 제한 없음 | 최대 1 | AIModel, Document 필수 · Dataset 선택(권장) | 해당 없음 |
| `library` | 연관 라이브러리 | 문자열 | 제한 없음 | 여러 개 | AIModel 선택(권장) | 해당 없음 |
| `language` | 언어 | 문자열 | 제한 없음 | 여러 개 | AIModel, Dataset 선택(권장) | 해당 없음 |
| `organization` | 개발 기관 | 문자열 | 제한 없음 | 최대 1 | AIModel 필수 | 해당 없음 |
| `modelSize` | 모델 크기 | 문자열 | 제한 없음 | 최대 1 | AIModel 선택(권장) | 해당 없음 |
| `hasTask` | 수행 태스크 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택(권장) | 해당 없음 |
| `hasDocument` | 문서 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택(권장) | 해당 없음 |
| `sourceCode` | 소스코드 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택 | 해당 없음 |
| `providedQuants` | 양자화 버전 | 문자열 | 제한 없음 | 여러 개 | AIModel 선택 | 해당 없음 |
| `adapters` | 어댑터 | 문자열 | 제한 없음 | 여러 개 | AIModel 선택 | 해당 없음 |
| `finetunes` | 파인튜닝 모델 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택 | 해당 없음 |
| `hasDerivativeRelation` | 파생 관계 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택(권장) | 해당 없음 |
| `intendedUse` | 사용 목적 | 문자열 | 제한 없음 | 여러 개 | AIModel, Document 선택(권장) | 해당 없음 |
| `hasTrainingProcess` | 학습 프로세스 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 필수 | 해당 없음 |
| `hasExecutionEnvironment` | 운영 환경 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택(권장) | 해당 없음 |
| `hasRepository` | 저장소 | 식별자(IRI) | 제한 없음 | 최대 1 | AIModel 선택(권장) | 해당 없음 |
| `workExample` | 사용 사례 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택(권장) | 해당 없음 |
| `downloadCount` | 월간 다운로드 수 | 정수 | 0 이상의 정수 | 최대 1 | AIModel 선택(권장) | 회(개수) |
| `likeCount` | 좋아요 수 | 정수 | 0 이상의 정수 | 최대 1 | AIModel 선택(권장) | 회(개수) |
| `downloadsAllTime` | 전체 다운로드 수 | 정수 | 0 이상의 정수 | 최대 1 | AIModel 선택 | 회(개수) |
| `workExampleUrl` | 작동 예시 URL | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택 | 해당 없음 |
| `hasSpaceDemo` | 데모 애플리케이션 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택 | 해당 없음 |
| `additionalProperty` | 추가 기술 사양 | 객체(IRI 또는 빈 노드) | 제한 없음 | 여러 개 | AIModel 선택 | 해당 없음 |
| `modelType` | 모델 유형 | 문자열 | 제한 없음 | 최대 1 | Configuration 필수 · AIModel 선택(권장) | 해당 없음 |
| `landingPage` | 대표 웹페이지 | 식별자(IRI) | 제한 없음 | 최대 1 | AIModel 선택(권장) | 해당 없음 |
| `hasSafetensors` | safetensors 제공 | 불리언 | true · false | 최대 1 | AIModel 선택 | 해당 없음 |
| `hasFile` | 모델 파일 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택 | 해당 없음 |
| `hasConfiguration` | 모델 구성 | 식별자(IRI) | 제한 없음 | 최대 1 | AIModel 선택 | 해당 없음 |
| `accessService` | 접근 서비스 | 식별자(IRI) | 제한 없음 | 최대 1 | AIModel 선택 | 해당 없음 |
| `wasDerivedFrom` | 파생 기원 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택 | 해당 없음 |

**<표 6-1> AIModel 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `identifier` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/identifier` | 해당 없음 |
| `modelName` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#modelName` |
| `description` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/description` | 해당 없음 |
| `modelArchitecture` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#modelArchitecture` |
| `framework` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#framework` |
| `softwareVersion` | schema.org | R1 | `https://schema.org/softwareVersion` | 해당 없음 |
| `releaseDate` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/issued` | 원 표준 표기 dct:releaseDate — DCMI의 dct:issued로 매핑(부록 Ⅰ 예와 같음) |
| `license` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/license` | 범위가 객체마다 다르다(모델 xsd:anyURI, 데이터세트·문서 rdfs:Literal) — 형상별로 검증 |
| `library` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#library` |
| `language` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/language` | 해당 없음 |
| `organization` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#organization` |
| `modelSize` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#modelSize`. 원 표준은 단위를 정하지 않는다(파라미터 수 또는 용량) |
| `hasTask` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasTask` |
| `hasDocument` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasDocument` |
| `sourceCode` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#sourceCode` |
| `providedQuants` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#providedQuants` |
| `adapters` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#adapters` |
| `finetunes` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#finetunes` |
| `hasDerivativeRelation` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasDerivativeRelation` |
| `intendedUse` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#intendedUse` |
| `hasTrainingProcess` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasTrainingProcess` |
| `hasExecutionEnvironment` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasExecutionEnvironment` |
| `hasRepository` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasRepository`. 원 표준 범위 표기 koai:repositoryURL(정의되지 않은 클래스) — 저장소 URL을 IRI로 적는다 |
| `workExample` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#workExample` |
| `downloadCount` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#downloadCount` |
| `likeCount` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#likeCount` |
| `downloadsAllTime` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#downloadsAllTime` |
| `workExampleUrl` | schema.org | R1 | `https://schema.org/workExample` | 원 표준 속성명 workExample(schema) — <표 6-1> #24 koai:workExample과 이름이 겹쳐 직렬화 키만 workExampleUrl로 구분 |
| `hasSpaceDemo` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasSpaceDemo` |
| `additionalProperty` | schema.org | R1 | `https://schema.org/additionalProperty` | 해당 없음 |
| `modelType` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#modelType` |
| `landingPage` | Data Catalog Vocabulary (DCAT) 3 | R1 | `http://www.w3.org/ns/dcat#landingPage` | 해당 없음 |
| `hasSafetensors` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasSafetensors` |
| `hasFile` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasFile`. 원 표준은 본문에서만 서술하고 필수 여부를 정하지 않아 선택으로 둔다 |
| `hasConfiguration` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasConfiguration`. 원 표준은 본문에서만 서술하고 필수 여부를 정하지 않아 선택으로 둔다 |
| `accessService` | Data Catalog Vocabulary (DCAT) 3 | R1 | `http://www.w3.org/ns/dcat#accessService` | 원 표준은 본문에서만 서술하고 필수 여부를 정하지 않아 선택으로 둔다 |
| `wasDerivedFrom` | PROV-O: The PROV Ontology | R1 | `http://www.w3.org/ns/prov#wasDerivedFrom` | 해당 없음 |

#### 6.2.2 ModelDerivation 클래스

ModelDerivation클래스는 AI 모델 간 파생 관계를 명시적으로 표현하기 위한 메타데이터 구조이다. 이 클래스는 원본(Base) 모델과 파생(Derived) 모델 간의 계보(Lineage)를 기술하며, 핵심 속성인 derivativeModel로 파생된 AI 모델을 직접 지정한다. 그러므로 derivativeMethod 속성은 해당 모델이 파인튜닝(Finetune), 지식 증류(Distill), 병합(Merge)등 중에서 어떤 방식으로 생성되었는지를 명시하고, derivativeDate와 derivativeNote를 통해 파생 시점과 세부적인 맥락 정보(병합 구성, 추가 학습 정보 등)를 기록할 수 있다. 또한, 이 클래스는 전이 학습(Transfer Learning)이나 모델 계열 확장 등 복잡한 모델 간의 관계를 명확히 구조화하도록 설계되었다. 이를 통해 파생 모델의 추적 가능성(Traceability)과 활용 이력 관리가 가능해지므로, 모델 생태계의 신뢰성을 높이는 핵심 요소로 활용할 수 있다.

**[개정 대체]** 원 표준의 <표 6-2>를 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-2> ModelDerivation 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `derivativeModel` | 파생 모델 | 파생된 AI 모델의 URI 또는 객체(`AIModel`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-2> #1 |
| `derivativeMethod` | 파생 방식 | 파생 모델을 생성한 방식(파인튜닝·지식 증류·병합). | 해당 없음 | Finetune | <표 6-2> #2 |
| `derivativeDate` | 파생일 | 파생 모델의 생성일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-2> #3 |
| `derivativeNote` | 파생 비고 | 파생과 관련된 비고 또는 추가 설명(병합 구성·추가 학습 정보 등). | 해당 없음 | 원 표준에 예시 없음 | <표 6-2> #4 |

**<표 6-2> ModelDerivation 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `derivativeModel` | 파생 모델 | 식별자(IRI) | 제한 없음 | 최대 1 | ModelDerivation 필수 | 해당 없음 |
| `derivativeMethod` | 파생 방식 | 코드 | Finetune · Distill · Merge | 최대 1 | ModelDerivation 필수 | 해당 없음 |
| `derivativeDate` | 파생일 | 날짜시간 | xsd:dateTime | 최대 1 | ModelDerivation 선택(권장) | 해당 없음 |
| `derivativeNote` | 파생 비고 | 문자열 | 제한 없음 | 최대 1 | ModelDerivation 선택 | 해당 없음 |

**<표 6-2> ModelDerivation 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `derivativeModel` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#derivativeModel` |
| `derivativeMethod` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#derivativeMethod`. 원 표준 부록 Ⅰ 예의 'Fine-tuning'은 Finetune에 해당 |
| `derivativeDate` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#derivativeDate` |
| `derivativeNote` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#derivativeNote` |

#### 6.2.3 Dataset 클래스

Dataset 클래스는 AI 모델의 학습, 검증, 평가 과정에서 사용되는 데이터세트에 대한 메타데이터를 정의하는 핵심 구조로, 데이터의 생성, 사용, 관리, 재사용 가능성을 높이기 위한 정보를 포함한다. 이 클래스는 identifier(고유 식별자), title(데이터세트 제목), creator(제작자)를 포함하여 데이터세트를 유일하게 식별하고 출처를 명시할 수 있도록 설계되었으며, language, created, modified, license 등의 속성은 데이터세트의 생성 및 변경 이력, 사용 조건 등을 기술한다. 특히, dcat(Data Catalog Vocabulary)을 기반으로 한 dcat:distribution, dcat:keyword, dcat:theme 등의 속성은 데이터세트의 유통 경로, 주제 분류, 태그 기반 검색 등을 구조적으로 표현할 수 있게 하며, skos:Concept 및 skos:broader, skos:narrower 등과의 연계를 통해 주제어 체계와의 의미 기반 연결을 가능하게 한다[참고문헌 2, 3]. 또한, 이 클래스는 TrainingSet, ValidationSet, TestSet과 같은 구체적인 데이터세트 유형의 부모 클래스(Superclass) 역할을 하며, 이들은 Dataset의 모든 속성을 상속받아 사용 용도에 따라 특수화될 수 있다. 이를 통해 Dataset 클래스는 AIModel 클래스 및 Task 클래스와의 관계를 효과적으로 표현할 수 있다.

**[개정 대체]** 원 표준의 <표 6-3>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2). 표 끝의 `accessRights`는 원 표준의 표에 없는 요소다((가)의 '원 표준 근거').

**<표 6-3> Dataset 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `identifier` | 식별자 | 모델 또는 데이터세트의 고유 식별자. | 해당 없음 | gpt-3.5-turbo (부록 Ⅰ 예) | <표 6-1> #1 · <표 6-3> #1 |
| `title` | 제목 | 데이터세트 제목. | 해당 없음 | WebText Dataset Series (부록 Ⅰ 예) | <표 6-3> #2 |
| `creator` | 생성자 | 데이터세트를 생성한 개인 또는 기관. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #3 |
| `language` | 언어 | 모델이 사용하는 언어, 또는 데이터세트에 사용된 언어나 언어 유형. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #10 · <표 6-3> #4 |
| `created` | 생성일 | 데이터세트 최초 생성일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #5 |
| `modified` | 수정일 | 데이터세트 마지막 수정일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #6 |
| `license` | 라이선스 | 모델·데이터세트·문서에 적용되는 라이선스. 모델은 라이선스를 가리키는 URI로, 데이터세트·문서는 라이선스 유형·정보를 적는다. | 해당 없음 | https://spdx.org/licenses/Apache-2.0 (모델) | <표 6-1> #8 · <표 6-3> #7 · <표 6-8> #13 |
| `keyword` | 키워드 | 검색을 위한 키워드 또는 태그. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #8 · <표 6-8> #14 |
| `theme` | 주제 | 데이터세트의 주제 또는 카테고리. 주제어 체계(SKOS 개념)와 연결할 수 있다. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #9 |
| `distribution` | 배포본 | 실제 다운로드 가능한 파일 정보(`dcat:Distribution`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #10 |
| `providedByPlatform` | 제공 플랫폼 | 데이터세트가 제공되는 플랫폼 객체(`Platform`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #11 |
| `private` | 비공개 여부 | 데이터세트의 비공개 여부. | 해당 없음 | true · false | <표 6-3> #12 |
| `dataType` | 데이터 형태 | 데이터의 기본 형태. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #13 |
| `supportsTask` | 지원 태스크 | 데이터세트가 지원하는 태스크(`Task`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #14 |
| `relatedAImodel` | 관련 AI 모델 | 이 데이터세트를 사용하는 AI 모델(`AIModel`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #15 |
| `datasetVersion` | 데이터세트 버전 | 데이터세트의 버전 번호(문자열). | 해당 없음 | 1.1 (부록 Ⅰ 예) | <표 6-3> #16 · #27 |
| `rowCount` | 행 수 | 데이터세트의 총 행 수. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #17 |
| `columnCount` | 컬럼 수 | 데이터세트의 필드 또는 컬럼 수. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #18 |
| `datasetSize` | 데이터세트 크기 | 데이터세트의 용량 또는 저장 크기. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #19 |
| `isPartOf` | 소속 시리즈 | 이 데이터세트가 속한 데이터세트 시리즈(`dcat:DatasetSeries`). | 해당 없음 | WebText Dataset Series (부록 Ⅰ 예) | <표 6-3> #23 |
| `prevVersion` | 이전 버전 | 이 데이터세트의 바로 이전 버전 데이터세트. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #24 |
| `nextVersion` | 다음 버전 | 이 데이터세트의 바로 다음 버전 데이터세트. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #25 |
| `isSplitOf` | 상위 데이터세트 | 이 데이터세트가 서브셋으로 속한 다른 데이터세트. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #26 |
| `accessRights` | 접근 권리 | 데이터세트의 접근 권리. 부속서 G 이용정책의 접근 수준과 대응한다. | 해당 없음 | 원 표준에 예시 없음 | 원 표준에 없음 — AI-Ready 개정으로 신설(부속서 G) |

**<표 6-3> Dataset 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `identifier` | 식별자 | 문자열 | 제한 없음 | 최대 1 | AIModel, Dataset 필수 | 해당 없음 |
| `title` | 제목 | 문자열 | 제한 없음 | 최대 1 | Dataset 필수 | 해당 없음 |
| `creator` | 생성자 | 문자열 | 제한 없음 | 여러 개 | Dataset 선택(권장) | 해당 없음 |
| `language` | 언어 | 문자열 | 제한 없음 | 여러 개 | AIModel, Dataset 선택(권장) | 해당 없음 |
| `created` | 생성일 | 날짜시간 | xsd:dateTime | 최대 1 | Dataset 선택(권장) | 해당 없음 |
| `modified` | 수정일 | 날짜시간 | xsd:dateTime | 최대 1 | Dataset 선택 | 해당 없음 |
| `license` | 라이선스 | 객체마다 다름 | AIModel: 라이선스 IRI · Dataset, Document: 제한 없음 | 최대 1 | AIModel, Document 필수 · Dataset 선택(권장) | 해당 없음 |
| `keyword` | 키워드 | 문자열 | 제한 없음 | 여러 개 | Document 선택(권장) · Dataset 선택 | 해당 없음 |
| `theme` | 주제 | 식별자(IRI) 또는 문자열 | 제한 없음 | 여러 개 | Dataset 선택 | 해당 없음 |
| `distribution` | 배포본 | 식별자(IRI) | 제한 없음 | 여러 개 | Dataset 선택(권장) | 해당 없음 |
| `providedByPlatform` | 제공 플랫폼 | 식별자(IRI) | 제한 없음 | 여러 개 | Dataset 선택 | 해당 없음 |
| `private` | 비공개 여부 | 불리언 | true · false | 최대 1 | Dataset 선택 | 해당 없음 |
| `dataType` | 데이터 형태 | 문자열 | 제한 없음 | 최대 1 | Dataset 선택(권장) | 해당 없음 |
| `supportsTask` | 지원 태스크 | 식별자(IRI) | 제한 없음 | 여러 개 | Dataset 선택(권장) | 해당 없음 |
| `relatedAImodel` | 관련 AI 모델 | 식별자(IRI) | 제한 없음 | 여러 개 | Dataset 선택(권장) | 해당 없음 |
| `datasetVersion` | 데이터세트 버전 | 문자열 | 제한 없음 | 최대 1 | Dataset 필수 | 해당 없음 |
| `rowCount` | 행 수 | 정수 | 0 이상의 정수 | 최대 1 | Dataset 선택 | 행(개수) |
| `columnCount` | 컬럼 수 | 정수 | 0 이상의 정수 | 최대 1 | Dataset 선택 | 컬럼(개수) |
| `datasetSize` | 데이터세트 크기 | 문자열 | 제한 없음 | 최대 1 | Dataset 선택 | 해당 없음 |
| `isPartOf` | 소속 시리즈 | 식별자(IRI) | `dcat:DatasetSeries` 객체 | 최대 1 | Dataset 선택(권장) | 해당 없음 |
| `prevVersion` | 이전 버전 | 식별자(IRI) | 제한 없음 | 최대 1 | Dataset 선택 | 해당 없음 |
| `nextVersion` | 다음 버전 | 식별자(IRI) | 제한 없음 | 최대 1 | Dataset 선택 | 해당 없음 |
| `isSplitOf` | 상위 데이터세트 | 식별자(IRI) | 제한 없음 | 최대 1 | Dataset 선택 | 해당 없음 |
| `accessRights` | 접근 권리 | 문자열 | 제한 없음 | 최대 1 | Dataset 선택 | 해당 없음 |

**<표 6-3> Dataset 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `identifier` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/identifier` | 해당 없음 |
| `title` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/title` | 해당 없음 |
| `creator` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/creator` | 해당 없음 |
| `language` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/language` | 해당 없음 |
| `created` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/created` | 해당 없음 |
| `modified` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/modified` | 해당 없음 |
| `license` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/license` | 범위가 객체마다 다르다(모델 xsd:anyURI, 데이터세트·문서 rdfs:Literal) — 형상별로 검증 |
| `keyword` | Data Catalog Vocabulary (DCAT) 3 | R1 | `http://www.w3.org/ns/dcat#keyword` | 해당 없음 |
| `theme` | Data Catalog Vocabulary (DCAT) 3 | R1 | `http://www.w3.org/ns/dcat#theme` | 원 표준 범위 rdfs:Literal, 본문 6.2.3은 SKOS 개념 연계를 서술 — 문자열과 개념 IRI를 모두 허용 |
| `distribution` | Data Catalog Vocabulary (DCAT) 3 | R1 | `http://www.w3.org/ns/dcat#distribution` | 해당 없음 |
| `providedByPlatform` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#providedByPlatform` |
| `private` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#private`. 원 표준 범위 rdfs:Literal, 값 true·false — 불리언으로 적는다 |
| `dataType` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#dataType` |
| `supportsTask` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#supportsTask` |
| `relatedAImodel` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#relatedAImodel` |
| `datasetVersion` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#datasetVersion`. 원 표준이 같은 속성을 두 번 정의(#16 선택 '버전 번호', #27 필수 '버전 문자열') — 하나로 묶고 #27의 필수를 따름 |
| `rowCount` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#rowCount` |
| `columnCount` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#columnCount` |
| `datasetSize` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#datasetSize`. 원 표준은 단위를 정하지 않는다 |
| `isPartOf` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/isPartOf` | 해당 없음 |
| `prevVersion` | Data Catalog Vocabulary (DCAT) 3 | R1 | `http://www.w3.org/ns/dcat#previousVersion` | 원 표준 표기 dcat:prevVersion — DCAT 3에 없는 용어여서 같은 뜻의 dcat:previousVersion으로 매핑 |
| `nextVersion` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#nextVersion`. 원 표준 표기 dcat:nextVersion은 DCAT 3에 없는 용어 |
| `isSplitOf` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#isSplitOf` |
| `accessRights` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/accessRights` | 해당 없음 |

#### 6.2.4 Task 클래스

Task 클래스는 인공지능 모델이 수행하는 기능적 작업 또는 문제 유형을 정의하는 메타데이터 구조로, AI 모델과 데이터세트를 연결하는 중심 개념 역할을 한다. 이 클래스는 taskIdentifier, taskName과 같은 필수 속성을 통해 태스크를 명확히 식별하고 이름을 부여하며, description 속성을 통해 해당 태스크의 목적이나 기능에 대한 설명을 기술할 수 있다. 또한 taskCategory는 태스크의 상위 분류(예: NLP, Vision, Audio 등)를 지정함으로써 분류 체계 기반 검색을 지원하며, inputFormat과 outputFormat은 각 태스크가 요구하는 입력과 생성하는 출력의 데이터 형식을 정의한다. 특히 hasEvaluationMetric 속성은 모델 성능을 평가하는 지표를 명시적으로 연결할 수 있게 해주며, 해당 지표는 Metric 클래스와 연동되어 F1, BLEU, Accuracy 등 평가 체계를 명확히 지정할 수 있다. Task 클래스는 AI 모델이 지원하거나 Dataset이 목적하는 문제 해결의 핵심 단위를 구조화함으로써, 모델의 재사용성과 데이터세트의 적합성 판단, 평가 지표 설정의 기준을 제공하는 역할을 수행할 수 있다. 또한 향후 확장 가능성을 고려하여 SKOS 기반의 태스크 계층 분류 구조(skos:broader, skos:narrower)와 연계가 가능하다.

**[개정 대체]** 원 표준의 <표 6-4>를 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-4> Task 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `taskIdentifier` | 태스크 식별자 | 태스크의 고유 식별자. | 해당 없음 | 원 표준에 예시 없음 | <표 6-4> #1 |
| `taskName` | 태스크 이름 | 태스크 이름. | 해당 없음 | Text Generation (부록 Ⅰ 예) | <표 6-4> #2 |
| `description` | 설명 | 모델·태스크·파라미터에 대한 설명. 태스크는 그 목적이나 기능을, 파라미터는 그 의미나 역할을 서술한다. | 해당 없음 | GPT-3.5-turbo는 OpenAI가 개발한 대규모 언어 모델입니다. (부록 Ⅰ 예) | <표 6-1> #3 · <표 6-4> #3 · <표 6-5> #4 |
| `taskCategory` | 태스크 분류 | 태스크의 종류를 분류 체계의 개념(`skos:Concept`)과 연결한다(예: NLP·Vision·Audio). | 해당 없음 | koai:TextGeneration (부록 Ⅰ 예) | <표 6-4> #4 |
| `inputFormat` | 입력 형식 | 태스크가 요구하는 입력 데이터의 형식 또는 구조. | 해당 없음 | 원 표준에 예시 없음 | <표 6-4> #5 |
| `outputFormat` | 출력 형식 | 태스크가 생성하는 출력 데이터의 형식 또는 구조. | 해당 없음 | 원 표준에 예시 없음 | <표 6-4> #6 |
| `hasEvaluationMetric` | 평가지표 | 평가 기준이 되는 평가지표 객체(`Metric`)를 연결한다. | 해당 없음 | F1 · BLEU · Accuracy | <표 6-4> #7 · <표 6-11> #9 · <표 6-14> #2 · <표 6-15> #2 |

**<표 6-4> Task 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `taskIdentifier` | 태스크 식별자 | 문자열 | 제한 없음 | 최대 1 | Task 필수 | 해당 없음 |
| `taskName` | 태스크 이름 | 문자열 | 제한 없음 | 최대 1 | Task 필수 | 해당 없음 |
| `description` | 설명 | 문자열 | 제한 없음 | 최대 1 | AIModel, Task 선택(권장) · Parameter 선택 | 해당 없음 |
| `taskCategory` | 태스크 분류 | 식별자(IRI) | 제한 없음 | 최대 1 | Task 선택(권장) | 해당 없음 |
| `inputFormat` | 입력 형식 | 문자열 | 제한 없음 | 최대 1 | Task 선택(권장) | 해당 없음 |
| `outputFormat` | 출력 형식 | 문자열 | 제한 없음 | 최대 1 | Task 선택(권장) | 해당 없음 |
| `hasEvaluationMetric` | 평가지표 | 식별자(IRI) | 제한 없음 | 여러 개 | EvaluationProcess 필수 · ModelProcess 선택(권장) · Task 선택 | 해당 없음 |

**<표 6-4> Task 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `taskIdentifier` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#taskIdentifier` |
| `taskName` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#taskName` |
| `description` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/description` | 해당 없음 |
| `taskCategory` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#taskCategory` |
| `inputFormat` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#inputFormat` |
| `outputFormat` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#outputFormat` |
| `hasEvaluationMetric` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasEvaluationMetric` |

#### 6.2.5 Parameter 클래스

Parameter 클래스는 AI 모델 또는 학습 프로세스에서 사용되는 파라미터(변수)의 정의와 값을 메타데이터로 표현하기 위한 구조이다. 이 클래스는 parameterName, parameterValue, parameterType의 세 가지 필수 속성을 통해 각 파라미터의 이름, 실제 값, 그리고 모델의 초매개변수나 설정 값 등을 구조적으로 기록하고 재현성을 보장하기 위해서 값의 데이터 유형(예: integer, float, string 등)을 필수 항목으로 정의하였다. 또한 선택 속성으로 description은 파라미터의 의미나 역할을 서술적으로 설명할 수 있으며, unit은 파라미터 값의 단위를 명시하여 수치의 해석을 명확하게 한다(예: %, sec, tokens 등). 이러한 메타데이터 구조는 동일한 이름의 파라미터라도 모델이나 태스크에 따라 다른 의미를 가질 수 있으므로, 파라미터 간 혼동을 줄이고 명확한 문맥 기반 해석을 가능하게 해준다. Parameter 클래스는 HyperParameter 클래스의 상위 개념으로서, 모델 최적화, 실험 조건 비교, 파라미터 튜닝 이력 관리 등 다양한 활용에서 기반 정보를 제공하는 역할을 한다.

**[개정 대체]** 원 표준의 <표 6-5>를 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-5> Parameter 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `parameterName` | 파라미터 이름 | 파라미터 이름. | 해당 없음 | 원 표준에 예시 없음 | <표 6-5> #1 |
| `parameterValue` | 파라미터 값 | 파라미터의 실제 값. | 해당 없음 | 원 표준에 예시 없음 | <표 6-5> #2 |
| `parameterType` | 파라미터 값 타입 | 파라미터 값의 데이터 유형. | 해당 없음 | integer · float · string | <표 6-5> #3 |
| `description` | 설명 | 모델·태스크·파라미터에 대한 설명. 태스크는 그 목적이나 기능을, 파라미터는 그 의미나 역할을 서술한다. | 해당 없음 | GPT-3.5-turbo는 OpenAI가 개발한 대규모 언어 모델입니다. (부록 Ⅰ 예) | <표 6-1> #3 · <표 6-4> #3 · <표 6-5> #4 |
| `unit` | 파라미터 단위 | 파라미터 값의 단위. QUDT 단위 IRI로 적는다(6.4). | 해당 없음 | unit:PERCENT (%) · unit:SEC (sec) · unit:NUM (tokens) | <표 6-5> #5 |
| `unitCode` | 파라미터 단위 코드 | 파라미터 단위의 UCUM 코드. @context를 해석하지 않는 소비자를 위한 표기다. | 해당 없음 | % · s · {tokens} | <표 6-5> #5 (AI-Ready 개정으로 분리) |

**<표 6-5> Parameter 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `parameterName` | 파라미터 이름 | 문자열 | 제한 없음 | 최대 1 | Parameter 필수 | 해당 없음 |
| `parameterValue` | 파라미터 값 | 문자열 | 제한 없음 | 최대 1 | Parameter 필수 | 해당 없음 |
| `parameterType` | 파라미터 값 타입 | 문자열 | 제한 없음 | 최대 1 | Parameter 필수 | 해당 없음 |
| `description` | 설명 | 문자열 | 제한 없음 | 최대 1 | AIModel, Task 선택(권장) · Parameter 선택 | 해당 없음 |
| `unit` | 파라미터 단위 | 식별자(QUDT 단위 IRI) | QUDT 단위 IRI(6.4) | 최대 1 | Parameter 선택 | 해당 없음 |
| `unitCode` | 파라미터 단위 코드 | UCUM 코드 | UCUM 코드(6.4) | 최대 1 | Parameter 선택 | 해당 없음 |

**<표 6-5> Parameter 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `parameterName` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#parameterName` |
| `parameterValue` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#parameterValue` |
| `parameterType` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#parameterType` |
| `description` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/description` | 해당 없음 |
| `unit` | QUDT Schema | R1 | `http://qudt.org/schema/qudt/unit` | 원 표준 koai:unit(자유 텍스트 '%, sec, tokens')을 QUDT 단위 IRI로 승격. 원 표기는 unitCode(UCUM)로 함께 적는다 |
| `unitCode` | QUDT Schema | R1 | `http://qudt.org/schema/qudt/ucumCode` | 리터럴 유형 qudt:UCUMcs. 'sec'의 UCUM 정규 코드는 's' |

#### 6.2.6 HyperParameter 클래스

HyperParameter 클래스는 koai:Parameter의 하위 개념으로, 일반적인 설정값 중에서도 특히 모델의 성능에 영향을 줄 수 있는 핵심 설정값을 상세히 관리할 수 있도록 정의되었다. 이를 통해 모델 재현성, 초매개변수 튜닝 자동화(예: AutoML), 실험 조건 비교 등에 해당 값을 활용 할 수 있다. 또한 HyperParameter는 ModelProcess 클래스와 직접 연결되어 특정 학습 또는 평가 단계에서 어떤 초매개변수가 적용되었는지를 명확히 기록함으로써 모델의 신뢰성과 관리 가능성을 지원한다.

**[개정 대체]** 원 표준의 <표 6-6>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-6> HyperParameter 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `usedForPhase` | 사용 단계 | 해당 초매개변수가 사용된 목적(학습·검증 등). | 해당 없음 | 학습 · 검증 | <표 6-6> #1 |
| `tunable` | 조정 가능 여부 | 사용자가 조정할 수 있는 초매개변수인지 여부. | 해당 없음 | true | <표 6-6> #2 |
| `defaultValue` | 프레임워크 기본값 | 초매개변수의 프레임워크 기본값. | 해당 없음 | 원 표준에 예시 없음 | <표 6-6> #3 |
| `recommendedRange` | 권장 범위 | 초매개변수의 권장 범위. | 해당 없음 | 원 표준에 예시 없음 | <표 6-6> #4 |

**<표 6-6> HyperParameter 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `usedForPhase` | 사용 단계 | 문자열 | 제한 없음 | 최대 1 | HyperParameter 필수 | 해당 없음 |
| `tunable` | 조정 가능 여부 | 불리언 | true · false | 최대 1 | HyperParameter 필수 | 해당 없음 |
| `defaultValue` | 프레임워크 기본값 | 문자열 | 제한 없음 | 최대 1 | HyperParameter 선택(권장) | 해당 없음 |
| `recommendedRange` | 권장 범위 | 문자열 | 제한 없음 | 최대 1 | HyperParameter 선택 | 해당 없음 |

**<표 6-6> HyperParameter 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `usedForPhase` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#usedForPhase` |
| `tunable` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#tunable` |
| `defaultValue` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#defaultValue` |
| `recommendedRange` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#recommendedRange` |

#### 6.2.7 Metric 클래스

Metric 클래스는 AI 모델의 성능 평가를 위한 정량적 지표를 기술하는 메타데이터 구조로, 다양한 태스크 유형(classification, generation 등)에 따라 활용되는 지표의 명세와 해석 기준을 명확히 표현하는 데 목적이 있다. 이 클래스는 koai:Task와 연결되어 태스크별 평가 지표를 구조적으로 표현할 수 있도록 하며, 동일 지표에 대해 다양한 해석이나 계산식이 존재할 수 있다는 현실을 반영하여 hasFormula와 referenceURL 속성을 포함한다.

**[개정 대체]** 원 표준의 <표 6-7>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-7> Metric 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `metricName` | 지표 이름 | 평가 지표의 이름. | 해당 없음 | F1 · BLEU · Accuracy | <표 6-7> #1 |
| `metricDescription` | 지표 설명 | 지표에 대한 설명. | 해당 없음 | 원 표준에 예시 없음 | <표 6-7> #2 |
| `metricType` | 지표 유형 | 지표 유형(태스크 유형에 따른 구분). | 해당 없음 | classification · generation | <표 6-7> #3 |
| `preferredDirection` | 선호 방향 | 지표의 이상적인 방향(값이 클수록 좋은지, 작을수록 좋은지). | 해당 없음 | maximize · minimize | <표 6-7> #4 |
| `hasFormula` | 산식 | 지표의 수학적 정의 또는 계산식. | 해당 없음 | 원 표준에 예시 없음 | <표 6-7> #5 |
| `usedInTask` | 사용 태스크 | 이 지표가 사용되는 태스크(`Task`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-7> #6 |
| `referenceURL` | 참조 링크 | 지표의 공식 문서 또는 정의에 대한 참조 링크. | 해당 없음 | 원 표준에 예시 없음 | <표 6-7> #7 |
| `metricUnit` | 지표 단위 | 지표의 단위(비율·%·점수 등). QUDT 단위 IRI로 적는다(6.4). | 해당 없음 | unit:PERCENT (%) · unit:NUM (점수) · unit:UNITLESS (0~1 비율) | <표 6-7> #8 |
| `metricUnitCode` | 지표 단위 코드 | 지표 단위의 UCUM 코드. | 해당 없음 | % · {score} | <표 6-7> #8 (AI-Ready 개정으로 분리) |

**<표 6-7> Metric 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `metricName` | 지표 이름 | 문자열 | 제한 없음 | 최대 1 | Metric 필수 | 해당 없음 |
| `metricDescription` | 지표 설명 | 문자열 | 제한 없음 | 최대 1 | Metric 선택(권장) | 해당 없음 |
| `metricType` | 지표 유형 | 문자열 | 제한 없음 | 최대 1 | Metric 필수 | 해당 없음 |
| `preferredDirection` | 선호 방향 | 코드 | maximize · minimize | 최대 1 | Metric 필수 | 해당 없음 |
| `hasFormula` | 산식 | 문자열 | 제한 없음 | 최대 1 | Metric 선택(권장) | 해당 없음 |
| `usedInTask` | 사용 태스크 | 식별자(IRI) | 제한 없음 | 여러 개 | Metric 선택(권장) | 해당 없음 |
| `referenceURL` | 참조 링크 | 식별자(IRI) | 제한 없음 | 최대 1 | Metric 선택 | 해당 없음 |
| `metricUnit` | 지표 단위 | 식별자(QUDT 단위 IRI) | QUDT 단위 IRI(6.4) | 최대 1 | Metric 선택 | 해당 없음 |
| `metricUnitCode` | 지표 단위 코드 | UCUM 코드 | UCUM 코드(6.4) | 최대 1 | Metric 선택 | 해당 없음 |

**<표 6-7> Metric 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `metricName` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#metricName` |
| `metricDescription` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/description` | 원 표준 표기 dct:metricDescription — DCMI의 dct:description으로 매핑 |
| `metricType` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#metricType` |
| `preferredDirection` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#preferredDirection` |
| `hasFormula` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasFormula` |
| `usedInTask` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#usedInTask` |
| `referenceURL` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#referenceURL` |
| `metricUnit` | QUDT Schema | R1 | `http://qudt.org/schema/qudt/unit` | 원 표준 koai:metricUnit(자유 텍스트 '비율, %, 점수')을 QUDT 단위 IRI로 승격 |
| `metricUnitCode` | QUDT Schema | R1 | `http://qudt.org/schema/qudt/ucumCode` | 리터럴 유형 qudt:UCUMcs |

#### 6.2.8 Document 클래스

Document 클래스는 AI 모델 혹은 학습 데이터세트와 관련된 공식 문서, 설명서, 모델 카드(model card) 등을 체계적으로 연계하기 위한 클래스이다. 앞서 정의한 AIModel 클래스가 AI 모델에 대한 다양한 기술적 속성과 사용 정보를 포함하고 있지만, 실제 배포나 활용 시점에서는 추가적인 서술 정보와 설명 자료가 요구된다. 따라서 이때 문서 형태로 제공되는 다양한 내용을 별도 객체로 관리함으로써, 사용자에게 보다 명확한 AI 모델의 맥락 정보 제공, 문서 기반 검증 가능성 확보, 지속적인 문서 이력 관리를 할 수 있다. AI 모델을 제공하는 허브에서 모델 설명서나 데이터 카드 등을 별도로 제공하고 있으며, 이러한 문서들은 단순한 설명을 넘어 윤리적 고려사항, 사용 제한, 인용 정보까지 포함하고 있다. 따라서 Document 클래스는 AI 모델의 기술적 정의와 실제 활용 간의 정보 격차를 줄이기 위한 항목들을 포함한다.

**[개정 대체]** 원 표준의 <표 6-8>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-8> Document 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `documentTitle` | 문서 제목 | 문서 제목. | 해당 없음 | 원 표준에 예시 없음 | <표 6-8> #1 |
| `documentAbstract` | 문서 요약 | 문서 요약 또는 개요. | 해당 없음 | 원 표준에 예시 없음 | <표 6-8> #2 |
| `documentFormat` | 문서 형식 | 문서 형식. | 해당 없음 | pdf · markdown | <표 6-8> #3 |
| `documentLanguage` | 문서 언어 | 문서의 작성 언어. | 해당 없음 | 원 표준에 예시 없음 | <표 6-8> #4 |
| `documentVersion` | 문서 버전 | 문서 버전. | 해당 없음 | 원 표준에 예시 없음 | <표 6-8> #5 |
| `documentCreated` | 문서 생성일 | 문서 최초 생성일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-8> #6 |
| `documentModified` | 문서 수정일 | 문서 수정일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-8> #7 |
| `documentContributor` | 문서 작성자 | 문서 작성자 또는 기여자. | 해당 없음 | 원 표준에 예시 없음 | <표 6-8> #8 |
| `documentURL` | 문서 URL | 문서 원본 URL 또는 파일 위치. | 해당 없음 | 원 표준에 예시 없음 | <표 6-8> #9 |
| `intendedUse` | 사용 목적 | 모델 또는 데이터세트의 의도된 사용 목적. | 해당 없음 | 원 표준에 예시 없음 | <표 6-1> #20 · <표 6-8> #10 |
| `ethicalNote` | 윤리 고려 비고 | 모델·데이터세트의 사용에 대한 윤리적 고려사항. | 해당 없음 | 원 표준에 예시 없음 | <표 6-8> #11 |
| `bibliographicCitation` | 인용 형식 | 문서에 대한 학술적 인용 형식. | 해당 없음 | 원 표준에 예시 없음 | <표 6-8> #12 |
| `license` | 라이선스 | 모델·데이터세트·문서에 적용되는 라이선스. 모델은 라이선스를 가리키는 URI로, 데이터세트·문서는 라이선스 유형·정보를 적는다. | 해당 없음 | https://spdx.org/licenses/Apache-2.0 (모델) | <표 6-1> #8 · <표 6-3> #7 · <표 6-8> #13 |
| `keyword` | 키워드 | 검색을 위한 키워드 또는 태그. | 해당 없음 | 원 표준에 예시 없음 | <표 6-3> #8 · <표 6-8> #14 |

**<표 6-8> Document 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `documentTitle` | 문서 제목 | 문자열 | 제한 없음 | 최대 1 | Document 필수 | 해당 없음 |
| `documentAbstract` | 문서 요약 | 문자열 | 제한 없음 | 최대 1 | Document 선택(권장) | 해당 없음 |
| `documentFormat` | 문서 형식 | 문자열 | 제한 없음 | 최대 1 | Document 필수 | 해당 없음 |
| `documentLanguage` | 문서 언어 | 문자열 | 제한 없음 | 여러 개 | Document 필수 | 해당 없음 |
| `documentVersion` | 문서 버전 | 문자열 | 제한 없음 | 최대 1 | Document 선택 | 해당 없음 |
| `documentCreated` | 문서 생성일 | 날짜시간 | xsd:dateTime | 최대 1 | Document 선택(권장) | 해당 없음 |
| `documentModified` | 문서 수정일 | 날짜시간 | xsd:dateTime | 최대 1 | Document 선택(권장) | 해당 없음 |
| `documentContributor` | 문서 작성자 | 문자열 | 제한 없음 | 여러 개 | Document 선택(권장) | 해당 없음 |
| `documentURL` | 문서 URL | 식별자(IRI) | 제한 없음 | 최대 1 | Document 필수 | 해당 없음 |
| `intendedUse` | 사용 목적 | 문자열 | 제한 없음 | 여러 개 | AIModel, Document 선택(권장) | 해당 없음 |
| `ethicalNote` | 윤리 고려 비고 | 문자열 | 제한 없음 | 최대 1 | Document 선택(권장) | 해당 없음 |
| `bibliographicCitation` | 인용 형식 | 문자열 | 제한 없음 | 최대 1 | Document 선택 | 해당 없음 |
| `license` | 라이선스 | 객체마다 다름 | AIModel: 라이선스 IRI · Dataset, Document: 제한 없음 | 최대 1 | AIModel, Document 필수 · Dataset 선택(권장) | 해당 없음 |
| `keyword` | 키워드 | 문자열 | 제한 없음 | 여러 개 | Document 선택(권장) · Dataset 선택 | 해당 없음 |

**<표 6-8> Document 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `documentTitle` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/title` | 원 표준 표기 dct:documentTitle — DCMI의 dct:title로 매핑 |
| `documentAbstract` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/abstract` | 원 표준 표기 dct:documentAbstract — dct:abstract로 매핑 |
| `documentFormat` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/format` | 원 표준 표기 dct:documentFormat — dct:format으로 매핑 |
| `documentLanguage` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/language` | 원 표준 표기 dct:documentLanguage — dct:language로 매핑 |
| `documentVersion` | Data Catalog Vocabulary (DCAT) 3 | R1 | `http://www.w3.org/ns/dcat#version` | 원 표준 표기 dct:documentVersion — DCMI에 버전 속성이 없어 DCAT 3의 dcat:version으로 매핑 |
| `documentCreated` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/created` | 원 표준 표기 dct:documentCreated — dct:created로 매핑 |
| `documentModified` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/modified` | 원 표준 표기 dct:documentModified — dct:modified로 매핑 |
| `documentContributor` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/contributor` | 원 표준 표기 dct:documentContributor — dct:contributor로 매핑 |
| `documentURL` | schema.org | R1 | `https://schema.org/url` | 원 표준 표기 foaf:documentURL — FOAF에 없는 용어이고 FOAF는 선언 어휘가 아니어서 schema:url로 매핑 |
| `intendedUse` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#intendedUse` |
| `ethicalNote` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#ethicalNote` |
| `bibliographicCitation` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/bibliographicCitation` | 해당 없음 |
| `license` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/license` | 범위가 객체마다 다르다(모델 xsd:anyURI, 데이터세트·문서 rdfs:Literal) — 형상별로 검증 |
| `keyword` | Data Catalog Vocabulary (DCAT) 3 | R1 | `http://www.w3.org/ns/dcat#keyword` | 해당 없음 |

#### 6.2.9 EthicalConsideration 클래스

인공지능 기술이 사회에 미치는 영향이 커짐에 따라, 단순한 기술적 성능 외에도 책임 있는 활용을 위한 고려 요소를 함께 명세하는 것이 요구되고 있다. 따라서, EthicalConsideration 클래스는 AI 모델이나 데이터세트의 사용에 따른 윤리적 책임과 사회적 영향 요소를 명시하기 위해 정의된 클래스이다.

**[개정 대체]** 원 표준의 <표 6-9>를 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-9> EthicalConsideration 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `riskOfMisuse` | 오용 위험 | 잘못된 사용의 위험. | 해당 없음 | 원 표준에 예시 없음 | <표 6-9> #1 |
| `biasAndFairness` | 편향/공정성 | 편향 또는 공정성과 관련된 이슈. | 해당 없음 | 원 표준에 예시 없음 | <표 6-9> #2 |
| `intendedUseLimitation` | 사용 제한 목적 | 의도하지 않은 사용을 제한하는 목적. | 해당 없음 | 원 표준에 예시 없음 | <표 6-9> #3 |
| `humanInLoopRequired` | 사람 개입 필요 여부 | 사람의 판단 개입이 필요한지 여부. | 해당 없음 | true | <표 6-9> #4 |

**<표 6-9> EthicalConsideration 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `riskOfMisuse` | 오용 위험 | 문자열 | 제한 없음 | 최대 1 | EthicalConsideration 필수 | 해당 없음 |
| `biasAndFairness` | 편향/공정성 | 문자열 | 제한 없음 | 최대 1 | EthicalConsideration 선택(권장) | 해당 없음 |
| `intendedUseLimitation` | 사용 제한 목적 | 문자열 | 제한 없음 | 최대 1 | EthicalConsideration 선택(권장) | 해당 없음 |
| `humanInLoopRequired` | 사람 개입 필요 여부 | 불리언 | true · false | 최대 1 | EthicalConsideration 필수 | 해당 없음 |

**<표 6-9> EthicalConsideration 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `riskOfMisuse` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#riskOfMisuse` |
| `biasAndFairness` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#biasAndFairness` |
| `intendedUseLimitation` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#intendedUseLimitation` |
| `humanInLoopRequired` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#humanInLoopRequired` |

#### 6.2.10 Usage 클래스

Usage 클래스는 AI 모델이나 태스크(Task) 클래스만으로는 충분히 표현되지 않는 실제 적용 사례 및 활용 맥락을 명시적으로 나타내기 위해 정의된 보조적으로 사용하는 클래스이다. 이 클래스는 AI 모델이 어떤 도메인에서, 어떤 예시 입력/출력, 어떤 API, 그리고 어떤 튜토리얼에 기반하여 AI 모델이 사용될 수 있는지를 구체적으로 명세하기 위한 속성을 포함한다.

**[개정 대체]** 원 표준의 <표 6-10>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-10> Usage 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `usageExample` | 사용 예제 | 사용 예제 또는 코드 스니펫. | 해당 없음 | 원 표준에 예시 없음 | <표 6-10> #1 |
| `applicationDomain` | 적용 도메인 | AI 모델이 적용되는 도메인. | 해당 없음 | 원 표준에 예시 없음 | <표 6-10> #2 |
| `apiEndpoint` | API 주소 | API 또는 데모 URL. | 해당 없음 | 원 표준에 예시 없음 | <표 6-10> #3 |
| `tutorialLink` | 튜토리얼 링크 | 튜토리얼 또는 설명 링크. | 해당 없음 | 원 표준에 예시 없음 | <표 6-10> #4 |

**<표 6-10> Usage 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `usageExample` | 사용 예제 | 문자열 | 제한 없음 | 최대 1 | Usage 필수 | 해당 없음 |
| `applicationDomain` | 적용 도메인 | 문자열 | 제한 없음 | 최대 1 | Usage 필수 | 해당 없음 |
| `apiEndpoint` | API 주소 | 식별자(IRI) | 제한 없음 | 최대 1 | Usage 선택(권장) | 해당 없음 |
| `tutorialLink` | 튜토리얼 링크 | 식별자(IRI) | 제한 없음 | 최대 1 | Usage 선택(권장) | 해당 없음 |

**<표 6-10> Usage 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `usageExample` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#usageExample` |
| `applicationDomain` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#applicationDomain` |
| `apiEndpoint` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#apiEndpoint` |
| `tutorialLink` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#tutorialLink` |

#### 6.2.11 ModelProcess 클래스

ModelProcess 클래스는 인공지능 모델이 학습되는 전 과정을 설명하기 위한 주요 클래스이다. 모델 학습의 재현성 보장과 평가 신뢰도 확보를 위해, 사용된 데이터, 초매개변수, 컴퓨팅 환경, 프레임워크 등 다양한 구성 요소를 포함한다. 이 클래스는 AI 모델의 기술적 구조뿐만 아니라 실험 환경 상황(context)도 명확히 서술할 수 있게 하며, 후속 파인튜닝, 벤치마크 비교, 결과 검증을 위한 기반을 제공할 수 있다. ModelProcess는 실제 운영 단계에 따라 세 가지 세부 클래스를 포함한다. 이를 통해 사용 목적을 명확히 구분하고 이때 관련된 데이터세트, 초매개변수, 평가 지표가 연결하여 관리할 수 있다. TrainingProcess 클래스는 모델이 학습되는 과정. 대부분의 리소스와 반복 설정이 집중되는 단계를 기술하는데 사용되며, ValidationProcess 클래스는 초매개변수 튜닝 또는 오버피팅 방지를 위한 중간 검증 과정에서, TestProcess는 모델의 최종 성능을 외부 테스트셋으로 평가하는 과정에서 사용될 수 있다. 이러한 상속 관계를 통해 학습-검증-평가의 분리된 이력을 체계적으로 기록할 수 있으며, 모델 운용 및 공개 시 프로세스 수준의 신뢰성과 투명성을 제공할 수 있다.

**[개정 대체]** 원 표준의 <표 6-11>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-11> ModelProcess 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `trainingData` | 학습 데이터 | 학습에 사용된 데이터세트(`Dataset`). | 해당 없음 | WebText v1.1 (부록 Ⅰ 예) | <표 6-11> #1 · <표 6-12> #1 |
| `validationData` | 검증 데이터 | 검증에 사용된 데이터세트(`Dataset`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #2 · <표 6-13> #1 |
| `evaluationData` | 평가 데이터 | 테스트(평가)에 사용된 데이터세트(`Dataset`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #3 · <표 6-14> #1 · <표 6-15> #1 |
| `hasHyperParameter` | 초매개변수 | 해당 프로세스에 사용된 초매개변수 집합(`HyperParameter`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #4 · <표 6-12> #2 · <표 6-13> #2 |
| `trainedWithComputeResource` | 컴퓨팅 자원 | 학습에 사용된 컴퓨팅 자원(`ComputeResource`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #5 · <표 6-12> #3 |
| `usedFramework` | 사용 프레임워크 | 프로세스에 사용된 ML 프레임워크. | 해당 없음 | PyTorch · TensorFlow | <표 6-11> #6 · <표 6-12> #4 |
| `trainingStartDate` | 학습 시작일 | 학습 시작일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #7 · <표 6-12> #5 |
| `trainingEndDate` | 학습 종료일 | 학습 종료일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #8 · <표 6-12> #6 |
| `hasEvaluationMetric` | 평가지표 | 평가 기준이 되는 평가지표 객체(`Metric`)를 연결한다. | 해당 없음 | F1 · BLEU · Accuracy | <표 6-4> #7 · <표 6-11> #9 · <표 6-14> #2 · <표 6-15> #2 |
| `trainingDescription` | 학습 설명 | 학습(프로세스) 전체에 대한 요약 설명. | 해당 없음 | Pre-training process for GPT-3.5 (부록 Ⅰ 예) | <표 6-11> #10 · <표 6-12> #7 |

**<표 6-11> ModelProcess 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `trainingData` | 학습 데이터 | 식별자(IRI) | 제한 없음 | 여러 개 | ModelProcess, TrainingProcess 필수 | 해당 없음 |
| `validationData` | 검증 데이터 | 식별자(IRI) | 제한 없음 | 여러 개 | ValidationProcess 필수 · ModelProcess 선택(권장) | 해당 없음 |
| `evaluationData` | 평가 데이터 | 식별자(IRI) | 제한 없음 | 여러 개 | EvaluationProcess 필수 · ModelProcess 선택(권장) | 해당 없음 |
| `hasHyperParameter` | 초매개변수 | 식별자(IRI) | 제한 없음 | 여러 개 | ModelProcess 필수 · TrainingProcess 선택(권장) · ValidationProcess 선택 | 해당 없음 |
| `trainedWithComputeResource` | 컴퓨팅 자원 | 식별자(IRI) | 제한 없음 | 여러 개 | ModelProcess 필수 · TrainingProcess 선택(권장) | 해당 없음 |
| `usedFramework` | 사용 프레임워크 | 문자열 | 제한 없음 | 최대 1 | ModelProcess 필수 · TrainingProcess 선택(권장) | 해당 없음 |
| `trainingStartDate` | 학습 시작일 | 날짜시간 | xsd:dateTime | 최대 1 | TrainingProcess 필수 · ModelProcess 선택(권장) | 해당 없음 |
| `trainingEndDate` | 학습 종료일 | 날짜시간 | xsd:dateTime | 최대 1 | TrainingProcess 필수 · ModelProcess 선택(권장) | 해당 없음 |
| `hasEvaluationMetric` | 평가지표 | 식별자(IRI) | 제한 없음 | 여러 개 | EvaluationProcess 필수 · ModelProcess 선택(권장) · Task 선택 | 해당 없음 |
| `trainingDescription` | 학습 설명 | 문자열 | 제한 없음 | 최대 1 | ModelProcess 선택(권장) · TrainingProcess 선택 | 해당 없음 |

**<표 6-11> ModelProcess 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `trainingData` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#trainingData` |
| `validationData` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#validationData` |
| `evaluationData` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#evaluationData` |
| `hasHyperParameter` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasHyperParameter` |
| `trainedWithComputeResource` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#trainedWithComputeResource` |
| `usedFramework` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#usedFramework` |
| `trainingStartDate` | PROV-O: The PROV Ontology | R1 | `http://www.w3.org/ns/prov#startedAtTime` | 원 표준 표기 dct:trainingStartDate — DCMI에 없는 용어여서 PROV-O의 prov:startedAtTime으로 매핑 |
| `trainingEndDate` | PROV-O: The PROV Ontology | R1 | `http://www.w3.org/ns/prov#endedAtTime` | 원 표준 표기 dct:trainingEndDate — prov:endedAtTime으로 매핑 |
| `hasEvaluationMetric` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasEvaluationMetric` |
| `trainingDescription` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/description` | 원 표준 표기 dct:trainingDescription — dct:description으로 매핑 |

#### 6.2.12 TrainingProcess 클래스

TrainingProcess 클래스는 AI 모델의 학습 과정을 기술하기 위한 메타데이터 클래스이다. 이 클래스는 모델이 어떤 데이터(koai:trainingData)와 하이퍼파라미터(koai:hasHyperParameter)를 사용하여 학습되었는지 명시적으로 기록하여, 모델의 재현성을 보장하고 학습 결과를 분석하기 위해 필요하다. 이 클래스는 ModelProcess의 하위 클래스로서, 특정 학습 단계(예: 사전학습, 미세조정)가 어떤 학습 데이터, 컴퓨팅 자원(koai:trainedWithComputeResource), 프레임워크를 사용했고, 언제 시작(koai:trainingStartDate)되고 종료되었는지(koai:trainingEndDate)를 구조적으로 표현한다. 글로벌 플랫폼에서도 모델의 학습 과정을 재현하고 이해하기 위해 사용된 데이터셋과 하이퍼파라미터 정보를 상세히 제공하고 있다. 따라서, TrainingProcess클래스는 AI 모델의 성능과 특성을 결정하는 가장 중요한 단계인 학습 과정을 독립적인 인스턴스로 관리하여, 모델의 출처와 학습 배경에 대한 투명성을 확보할 수 있도록 설계되었다.

**[개정 대체]** 원 표준의 <표 6-12>를 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-12> TrainingProcess 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `trainingData` | 학습 데이터 | 학습에 사용된 데이터세트(`Dataset`). | 해당 없음 | WebText v1.1 (부록 Ⅰ 예) | <표 6-11> #1 · <표 6-12> #1 |
| `hasHyperParameter` | 초매개변수 | 해당 프로세스에 사용된 초매개변수 집합(`HyperParameter`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #4 · <표 6-12> #2 · <표 6-13> #2 |
| `trainedWithComputeResource` | 컴퓨팅 자원 | 학습에 사용된 컴퓨팅 자원(`ComputeResource`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #5 · <표 6-12> #3 |
| `usedFramework` | 사용 프레임워크 | 프로세스에 사용된 ML 프레임워크. | 해당 없음 | PyTorch · TensorFlow | <표 6-11> #6 · <표 6-12> #4 |
| `trainingStartDate` | 학습 시작일 | 학습 시작일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #7 · <표 6-12> #5 |
| `trainingEndDate` | 학습 종료일 | 학습 종료일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #8 · <표 6-12> #6 |
| `trainingDescription` | 학습 설명 | 학습(프로세스) 전체에 대한 요약 설명. | 해당 없음 | Pre-training process for GPT-3.5 (부록 Ⅰ 예) | <표 6-11> #10 · <표 6-12> #7 |

**<표 6-12> TrainingProcess 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `trainingData` | 학습 데이터 | 식별자(IRI) | 제한 없음 | 여러 개 | ModelProcess, TrainingProcess 필수 | 해당 없음 |
| `hasHyperParameter` | 초매개변수 | 식별자(IRI) | 제한 없음 | 여러 개 | ModelProcess 필수 · TrainingProcess 선택(권장) · ValidationProcess 선택 | 해당 없음 |
| `trainedWithComputeResource` | 컴퓨팅 자원 | 식별자(IRI) | 제한 없음 | 여러 개 | ModelProcess 필수 · TrainingProcess 선택(권장) | 해당 없음 |
| `usedFramework` | 사용 프레임워크 | 문자열 | 제한 없음 | 최대 1 | ModelProcess 필수 · TrainingProcess 선택(권장) | 해당 없음 |
| `trainingStartDate` | 학습 시작일 | 날짜시간 | xsd:dateTime | 최대 1 | TrainingProcess 필수 · ModelProcess 선택(권장) | 해당 없음 |
| `trainingEndDate` | 학습 종료일 | 날짜시간 | xsd:dateTime | 최대 1 | TrainingProcess 필수 · ModelProcess 선택(권장) | 해당 없음 |
| `trainingDescription` | 학습 설명 | 문자열 | 제한 없음 | 최대 1 | ModelProcess 선택(권장) · TrainingProcess 선택 | 해당 없음 |

**<표 6-12> TrainingProcess 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `trainingData` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#trainingData` |
| `hasHyperParameter` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasHyperParameter` |
| `trainedWithComputeResource` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#trainedWithComputeResource` |
| `usedFramework` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#usedFramework` |
| `trainingStartDate` | PROV-O: The PROV Ontology | R1 | `http://www.w3.org/ns/prov#startedAtTime` | 원 표준 표기 dct:trainingStartDate — DCMI에 없는 용어여서 PROV-O의 prov:startedAtTime으로 매핑 |
| `trainingEndDate` | PROV-O: The PROV Ontology | R1 | `http://www.w3.org/ns/prov#endedAtTime` | 원 표준 표기 dct:trainingEndDate — prov:endedAtTime으로 매핑 |
| `trainingDescription` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/description` | 원 표준 표기 dct:trainingDescription — dct:description으로 매핑 |

#### 6.2.13 ValidationProcess 클래스

ValidationProcess 클래스는 AI 모델의 검증 과정을 기술하기 위한 메타데이터 클래스이다. 이 클래스는 모델 학습 도중 또는 완료 후, 모델의 성능을 중간 평가하고 하이퍼파라미터를 조정하기 위해 어떤 검증 데이터(koai:validationData)가 사용되었는지를 명확히 하여, 모델의 일반화 성능을 추적하고 과적합(overfitting) 여부를 판단하는 데 필요하다. TrainingProcess와 마찬가지로 ModelProcess의 하위 클래스이며, 특정 검증 단계의 시작 및 종료 시점, 사용된 검증 데이터셋 등을 구조적으로 표현한다. 이는 AI 모델 개발에서 학습이 얼마나 안정적으로 진행되고 있는지를 객관적으로 평가하는 핵심적인 절차이다. 따라서, ValidationProcess클래스는 모델 개발의 중간 성능 검증 단계를 독립적인 인스턴스로 관리하여, 최종 모델이 선택되기까지의 신뢰성 있는 이력을 제공하도록 설계되었다.

**[개정 대체]** 원 표준의 <표 6-13>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-13> ValidationProcess 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `validationData` | 검증 데이터 | 검증에 사용된 데이터세트(`Dataset`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #2 · <표 6-13> #1 |
| `hasHyperParameter` | 초매개변수 | 해당 프로세스에 사용된 초매개변수 집합(`HyperParameter`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #4 · <표 6-12> #2 · <표 6-13> #2 |
| `validationStartDate` | 검증 시작일 | 검증 시작일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-13> #3 |
| `validationEndDate` | 검증 종료일 | 검증 종료일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-13> #4 |
| `validationDescription` | 검증 설명 | 검증 프로세스 요약 설명. | 해당 없음 | 원 표준에 예시 없음 | <표 6-13> #5 |

**<표 6-13> ValidationProcess 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `validationData` | 검증 데이터 | 식별자(IRI) | 제한 없음 | 여러 개 | ValidationProcess 필수 · ModelProcess 선택(권장) | 해당 없음 |
| `hasHyperParameter` | 초매개변수 | 식별자(IRI) | 제한 없음 | 여러 개 | ModelProcess 필수 · TrainingProcess 선택(권장) · ValidationProcess 선택 | 해당 없음 |
| `validationStartDate` | 검증 시작일 | 날짜시간 | xsd:dateTime | 최대 1 | ValidationProcess 선택(권장) | 해당 없음 |
| `validationEndDate` | 검증 종료일 | 날짜시간 | xsd:dateTime | 최대 1 | ValidationProcess 선택(권장) | 해당 없음 |
| `validationDescription` | 검증 설명 | 문자열 | 제한 없음 | 최대 1 | ValidationProcess 선택 | 해당 없음 |

**<표 6-13> ValidationProcess 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `validationData` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#validationData` |
| `hasHyperParameter` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasHyperParameter` |
| `validationStartDate` | PROV-O: The PROV Ontology | R1 | `http://www.w3.org/ns/prov#startedAtTime` | 원 표준 표기 dct:validationStartDate — prov:startedAtTime으로 매핑 |
| `validationEndDate` | PROV-O: The PROV Ontology | R1 | `http://www.w3.org/ns/prov#endedAtTime` | 원 표준 표기 dct:validationEndDate — prov:endedAtTime으로 매핑 |
| `validationDescription` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/description` | 원 표준 표기 dct:validationDescription — dct:description으로 매핑 |

#### 6.2.14 EvaluationProcess 클래스

EvaluationProcess 클래스는 최종적으로 완성된 AI 모델의 성능을 평가하는 과정을 기술하기 위한 메타데이터 클래스이다. 이 클래스는 모델이 특정 태스크에 대해 어떤 평가 데이터(koai:evaluationData)와 평가지표(koai:hasEvaluationMetric)를 사용하여 최종 성능이 측정되었는지를 기록하여, 모델의 객관적인 성능을 비교하고 신뢰성을 검증하는 데 필요하다. 이 클래스는 ModelProcess의 하위 클래스로서, 특정 평가 이벤트에 대한 상세 정보, 즉 어떤 데이터로, 어떤 지표를 통해, 언제 평가가 수행되었는지를 구조적으로 표현한다. 글로벌 플랫폼에서도 리더보드 등을 통해 모델의 성능을 비교할 때, 공인된 평가 데이터셋과 표준화된 평가지표를 명시하는 것을 매우 중요하게 여기므로 EvaluationProcess 클래스는 AI 모델의 최종 성능을 독립적인 인스턴스로 관리하여 다양한 모델 간의 공정한 성능 비교를 가능하게 하고 모델의 실용적 가치를 증명할 수 있도록 설계되었다.

**[개정 대체]** 원 표준의 <표 6-14>를 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-14> EvaluationProcess 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `evaluationData` | 평가 데이터 | 테스트(평가)에 사용된 데이터세트(`Dataset`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #3 · <표 6-14> #1 · <표 6-15> #1 |
| `hasEvaluationMetric` | 평가지표 | 평가 기준이 되는 평가지표 객체(`Metric`)를 연결한다. | 해당 없음 | F1 · BLEU · Accuracy | <표 6-4> #7 · <표 6-11> #9 · <표 6-14> #2 · <표 6-15> #2 |
| `evaluationStartDate` | 평가 시작일 | 평가 시작일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-14> #3 · <표 6-15> #3 |
| `evaluationEndDate` | 평가 종료일 | 평가 종료일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-14> #4 · <표 6-15> #4 |
| `evaluationDescription` | 평가 설명 | 평가 프로세스 요약 설명. | 해당 없음 | 원 표준에 예시 없음 | <표 6-14> #5 · <표 6-15> #5 |

**<표 6-14> EvaluationProcess 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `evaluationData` | 평가 데이터 | 식별자(IRI) | 제한 없음 | 여러 개 | EvaluationProcess 필수 · ModelProcess 선택(권장) | 해당 없음 |
| `hasEvaluationMetric` | 평가지표 | 식별자(IRI) | 제한 없음 | 여러 개 | EvaluationProcess 필수 · ModelProcess 선택(권장) · Task 선택 | 해당 없음 |
| `evaluationStartDate` | 평가 시작일 | 날짜시간 | xsd:dateTime | 최대 1 | EvaluationProcess 선택(권장) | 해당 없음 |
| `evaluationEndDate` | 평가 종료일 | 날짜시간 | xsd:dateTime | 최대 1 | EvaluationProcess 선택(권장) | 해당 없음 |
| `evaluationDescription` | 평가 설명 | 문자열 | 제한 없음 | 최대 1 | EvaluationProcess 선택 | 해당 없음 |

**<표 6-14> EvaluationProcess 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `evaluationData` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#evaluationData` |
| `hasEvaluationMetric` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasEvaluationMetric` |
| `evaluationStartDate` | PROV-O: The PROV Ontology | R1 | `http://www.w3.org/ns/prov#startedAtTime` | 원 표준 표기 dct:evaluationStartDate — prov:startedAtTime으로 매핑 |
| `evaluationEndDate` | PROV-O: The PROV Ontology | R1 | `http://www.w3.org/ns/prov#endedAtTime` | 원 표준 표기 dct:evaluationEndDate — prov:endedAtTime으로 매핑 |
| `evaluationDescription` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/description` | 원 표준 표기 dct:evaluationDescription — dct:description으로 매핑 |

#### 6.2.15 ExecutionEnvironment 클래스

ExecutionEnvironment 클래스는 AI 모델이 학습, 검증, 테스트, 추론 등의 과정에서 실행되었던 환경적 조건을 기술하기 위한 메타데이터 클래스이다. 이 클래스는 해당 모델의 재현성 보장, 성능 비교, 신뢰성 검증을 위해 반드시 필요하며, 특히 사전학습(pretraining) 환경을 명확히 기술할 수 있는 구조를 포함한다. 이 클래스는 ModelProcess와 연계되어 각각의 프로세스(예: 학습, 검증, 테스트)가 어떤 컴퓨팅 자원, 프레임워크, 설정 조건에서 실행되었는지를 구조적으로 표현한다. 또한, 향후 AI 개발 전주기에 걸쳐 일관된 환경 정보 관리가 가능하도록 하기 위해, 각 환경에 대해 명확한 식별자, 실행 시점, 사용된 데이터 및 평가 지표를 함께 명세할 수 있다. 또한, AI 모델에 대한 사전학습 시 동일한 데이터세트와 초매개변수를 사용하더라도 GPU 종류, 프레임워크 버전 등에 따라 성능과 성능이 일정 지표까지 수렴하는데 속도 차이가 발생할 수 있으며, 이를 명시적으로 관리하지 않으면 모델 성능의 일관성 및 재현성을 확보하기 어렵다. 글로벌 플랫폼에서도 사전학습 모델의 재현성을 위해 환경 정보 명세(training_args, device_config, framework_version 등)를 제공한다. 따라서, ExecutionEnvironment 클래스를 통해서 학습뿐 아니라 사전학습(pretraining), 미세조정(finetuning), 추론(inference) 등 전체 AI 개발 수명주기에 걸친 실행 환경을 독립적 인스턴스로 관리할 수 있게 하며, 각 환경에 따라 데이터세트, 메트릭 등과도 연계될 수 있도록 설계되었다. ExecutionEnvironment 클래스는 이러한 요구를 반영하여, 학습뿐 아니라 사전학습(pretraining), 미세조정(finetuning), 추론(inference) 등 전체 AI 개발 수명주기에 걸친 실행 환경을 독립적 인스턴스로 관리할 수 있게 하며, 각 환경에 따라 데이터세트, 메트릭 등과도 연계될 수 있도록 설계되었다.

**[개정 대체]** 원 표준의 <표 6-15>를 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2). 원 표준 <표 6-15>는 <표 6-14>의 행을 그대로 반복하므로 같은 요소를 적으며, 실행 환경 형상에는 적용하지 않는다(6.5).

**<표 6-15> ExecutionEnvironment 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `evaluationData` | 평가 데이터 | 테스트(평가)에 사용된 데이터세트(`Dataset`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-11> #3 · <표 6-14> #1 · <표 6-15> #1 |
| `hasEvaluationMetric` | 평가지표 | 평가 기준이 되는 평가지표 객체(`Metric`)를 연결한다. | 해당 없음 | F1 · BLEU · Accuracy | <표 6-4> #7 · <표 6-11> #9 · <표 6-14> #2 · <표 6-15> #2 |
| `evaluationStartDate` | 평가 시작일 | 평가 시작일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-14> #3 · <표 6-15> #3 |
| `evaluationEndDate` | 평가 종료일 | 평가 종료일. | 해당 없음 | 원 표준에 예시 없음 | <표 6-14> #4 · <표 6-15> #4 |
| `evaluationDescription` | 평가 설명 | 평가 프로세스 요약 설명. | 해당 없음 | 원 표준에 예시 없음 | <표 6-14> #5 · <표 6-15> #5 |

**<표 6-15> ExecutionEnvironment 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `evaluationData` | 평가 데이터 | 식별자(IRI) | 제한 없음 | 여러 개 | EvaluationProcess 필수 · ModelProcess 선택(권장) | 해당 없음 |
| `hasEvaluationMetric` | 평가지표 | 식별자(IRI) | 제한 없음 | 여러 개 | EvaluationProcess 필수 · ModelProcess 선택(권장) · Task 선택 | 해당 없음 |
| `evaluationStartDate` | 평가 시작일 | 날짜시간 | xsd:dateTime | 최대 1 | EvaluationProcess 선택(권장) | 해당 없음 |
| `evaluationEndDate` | 평가 종료일 | 날짜시간 | xsd:dateTime | 최대 1 | EvaluationProcess 선택(권장) | 해당 없음 |
| `evaluationDescription` | 평가 설명 | 문자열 | 제한 없음 | 최대 1 | EvaluationProcess 선택 | 해당 없음 |

**<표 6-15> ExecutionEnvironment 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `evaluationData` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#evaluationData` |
| `hasEvaluationMetric` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasEvaluationMetric` |
| `evaluationStartDate` | PROV-O: The PROV Ontology | R1 | `http://www.w3.org/ns/prov#startedAtTime` | 원 표준 표기 dct:evaluationStartDate — prov:startedAtTime으로 매핑 |
| `evaluationEndDate` | PROV-O: The PROV Ontology | R1 | `http://www.w3.org/ns/prov#endedAtTime` | 원 표준 표기 dct:evaluationEndDate — prov:endedAtTime으로 매핑 |
| `evaluationDescription` | DCMI Metadata Terms | R1 | `http://purl.org/dc/terms/description` | 원 표준 표기 dct:evaluationDescription — dct:description으로 매핑 |

#### 6.2.16 AccessService 클래스

AccessService 클래스는 AI 모델의 접근성(accessibility)과 관련된 정책 및 조건을 기술하기 위한 메타데이터 클래스이다. 이 클래스는 해당 모델이 전체 공개인지, 접근 요청이 필요한지(gated), 또는 특정 사용자에게만 허용된 비공개(private) 상태인지를 명확히 하여, 사용자의 모델 접근 가능성과 라이선스 준수 여부를 확인하기 위해서 필요하다.

AccessService 클래스는 AIModel과 dcat:accessService속성을 통해 연계되어, 각 모델의 접근 정책을 구조적으로 표현한다. 이는 HuggingFace 등의 플랫폼에서 사용하는 'Gated model'과 'Private model' 개념을 온톨로지 상에서 명시적으로 구분하고, koai:isPrivate, koai:isGated, koai:isDisabled와 같은 개별 boolean 속성으로 각 상태를 정확히 관리할 수 있게 한다. 따라서, AccessService클래스는 모델의 공유 및 배포 정책과 관련된 다양한 조건들을 독립적인 인스턴스로 관리하여, 지식 그래프 사용자에게 모델의 사용 가능 여부를 명확하게 전달할 수 있도록 설계되었다.

**[개정 대체]** 원 표준의 <표 6-16>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-16> AccessService 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `isPrivate` | 비공개 여부 | 모델의 비공개 여부. | 해당 없음 | false | <표 6-16> #1 |
| `isGated` | 접근 제한 여부 | 모델의 접근 제한(gated) 여부. | 해당 없음 | true (부록 Ⅰ 예) | <표 6-16> #2 |
| `isDisabled` | 비활성화 여부 | 모델의 비활성화 여부. | 해당 없음 | false | <표 6-16> #3 |

**<표 6-16> AccessService 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `isPrivate` | 비공개 여부 | 불리언 | true · false | 최대 1 | AccessService 선택(권장) | 해당 없음 |
| `isGated` | 접근 제한 여부 | 불리언 | true · false | 최대 1 | AccessService 선택(권장) | 해당 없음 |
| `isDisabled` | 비활성화 여부 | 불리언 | true · false | 최대 1 | AccessService 선택 | 해당 없음 |

**<표 6-16> AccessService 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `isPrivate` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#isPrivate` |
| `isGated` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#isGated` |
| `isDisabled` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#isDisabled` |

#### 6.2.17 ModelFile 클래스

ModelFile클래스는 AI 모델 저장소(repository)를 구성하는 개별 파일들에 대한 메타데이터를 기술하기 위한 클래스이다. 이 클래스는 모델이 단일 파일이 아닌, 가중치(weights), 설정(config), 토크나이저(tokenizer) 등 여러 파일의 집합으로 이루어져 있음을 명확히 하고, 각 구성 파일의 버전(blobId), 크기(fileSize), 다운로드 URL 등을 개별적으로 추적하기 위해 반드시 필요하다. ModelFile클래스는 AIModel과 koai:hasFile속성을 통해 1:N 관계를 형성하여, 하나의 모델이 여러 개의 파일을 포함하는 구조를 표현한다. 또한, dcat:Distribution의 하위 클래스로서 데이터 카탈로그 표준을 준수하며, 각 파일에 대한 고유 식별자, 파일명, 바이트 크기, 직접 접근 가능한 URL 등을 구조적으로 명세할 수 있다. 이는 Git 기반으로 운영되는 Hugging Face Hub의 'siblings' 정보와 같이, 모델을 구성하는 모든 자산을 명시적으로 관리하는 글로벌 플랫폼의 방식을 반영한 것이다. 따라서, ModelFile클래스는 AI 모델의 물리적 실체를 구성하는 각 파일들을 독립적인 인스턴스로 관리하여 모델의 구성 요소를 명확히 하고, 각 파일에 대한 상세 정보와 접근성을 보장할 수 있도록 설계되었다.

**[개정 대체]** 원 표준의 <표 6-17>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-17> ModelFile 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `fileName` | 파일 이름 | 파일의 이름. | 해당 없음 | config.json (부록 Ⅰ 예) | <표 6-17> #1 |
| `fileSize` | 파일 크기 | 파일의 크기. | 해당 없음 | 원 표준에 예시 없음 | <표 6-17> #2 |
| `blobId` | 블롭 ID | 파일 내용물의 고유 해시 ID. | 해당 없음 | 원 표준에 예시 없음 | <표 6-17> #3 |
| `downloadURL` | 다운로드 URL | 파일을 다운로드할 수 있는 URL. | 해당 없음 | 원 표준에 예시 없음 | <표 6-17> #4 |

**<표 6-17> ModelFile 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `fileName` | 파일 이름 | 문자열 | 제한 없음 | 최대 1 | ModelFile 필수 | 해당 없음 |
| `fileSize` | 파일 크기 | 정수 | 0 이상의 정수 | 최대 1 | ModelFile 선택 | byte (원 표준 명시) |
| `blobId` | 블롭 ID | 문자열 | 제한 없음 | 최대 1 | ModelFile 선택 | 해당 없음 |
| `downloadURL` | 다운로드 URL | 식별자(IRI) | 제한 없음 | 최대 1 | ModelFile 선택(권장) | 해당 없음 |

**<표 6-17> ModelFile 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `fileName` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#fileName` |
| `fileSize` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#fileSize` |
| `blobId` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#blobId` |
| `downloadURL` | Data Catalog Vocabulary (DCAT) 3 | R1 | `http://www.w3.org/ns/dcat#downloadURL` | 해당 없음 |

#### 6.2.18 ModelCard 클래스

ModelCard 클래스는 AI 모델의 목적, 용도, 한계, 평가 방식 등의 정보를 종합적으로 기술하기 위한 메타데이터 클래스이다. 이 클래스는 모델의 기술적 사양을 넘어, 개발 과정의 투명성을 확보하고 사용자가 모델을 책임감 있게 사용할 수 있도록 돕는 '모델 설명서' 역할을 수행하기 위해 필요하다. ModelCard 클래스는 AIModel과 koai:hasModelCard속성을 통해 연결되며, evaluationResults, trainingDataDetails, ethicalConsiderations와 같은 세부 속성을 통해 모델의 벤치마크 결과, 학습 데이터 상세 내역, 윤리적 고려사항 등 다양한 정보를 구조적으로 담아낸다. 이러한 모델 카드는 HuggingFace와 같은 특정 플랫폼에서는 표준화된 README.md파일의 형태로 제공될 수 있지만, 본 스키마에서는 schema:CreativeWork와 같은 표준 어휘를 상속하여 그 개념을 일반화한다. 이를 통해, 서로 다른 플랫폼이나 허브에서 각기 다른 방식으로 모델 설명 정보를 제공하더라도, ‘모델의 윤리적 고려사항’이나 ‘학습 데이터 정보’와 같은 공통된 의미(semantic)를 기준으로 데이터를 상호 운용하고 통합적으로 분석하는 것이 가능하다. 따라서, ModelCard클래스는 특정 플랫폼에 종속되지 않고 AI 모델의 사회적, 기술적 맥락을 명확히 하여 모델의 신뢰성과 재현성을 보장할 수 있도록 설계되었다.

**[개정 대체]** 원 표준의 <표 6-18>을 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-18> ModelCard 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `hasModelCard` | 모델 카드 | AI 모델과 모델 카드 문서(`ModelCard`)를 연결한다. | 해당 없음 | 원 표준에 예시 없음 | <표 6-18> #1 |
| `modelSummary` | 모델 요약 | 모델의 아키텍처·입출력 등에 대한 요약 설명. | 해당 없음 | 원 표준에 예시 없음 | <표 6-18> #2 |
| `trainingDataDetails` | 학습 데이터 상세 | 모델 학습에 사용된 데이터세트에 대한 상세 정보(`Dataset` 또는 문장). | 해당 없음 | 원 표준에 예시 없음 | <표 6-18> #3 |
| `evaluationResults` | 평가 결과 | 모델의 성능 평가 벤치마크 및 결과(`EvaluationProcess`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-18> #4 |
| `ethicalConsiderations` | 윤리적 고려사항 | 모델의 편향·위험성·한계 등 윤리적 고려사항(`EthicalConsideration`). | 해당 없음 | 원 표준에 예시 없음 | <표 6-18> #5 |
| `howToUse` | 사용법 | 모델의 구체적인 사용법 및 코드 예시(`schema:HowTo` 또는 문장). | 해당 없음 | 원 표준에 예시 없음 | <표 6-18> #6 |

**<표 6-18> ModelCard 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `hasModelCard` | 모델 카드 | 식별자(IRI) | 제한 없음 | 여러 개 | AIModel 선택(권장) | 해당 없음 |
| `modelSummary` | 모델 요약 | 문자열 | 제한 없음 | 최대 1 | ModelCard 선택(권장) | 해당 없음 |
| `trainingDataDetails` | 학습 데이터 상세 | 식별자(IRI) 또는 문자열 | 제한 없음 | 여러 개 | ModelCard 선택(권장) | 해당 없음 |
| `evaluationResults` | 평가 결과 | 식별자(IRI) | 제한 없음 | 여러 개 | ModelCard 선택(권장) | 해당 없음 |
| `ethicalConsiderations` | 윤리적 고려사항 | 식별자(IRI) | 제한 없음 | 여러 개 | ModelCard 필수 | 해당 없음 |
| `howToUse` | 사용법 | 식별자(IRI) 또는 문자열 | 제한 없음 | 최대 1 | ModelCard 선택(권장) | 해당 없음 |

**<표 6-18> ModelCard 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `hasModelCard` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hasModelCard` |
| `modelSummary` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#modelSummary` |
| `trainingDataDetails` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#trainingDataDetails` |
| `evaluationResults` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#evaluationResults` |
| `ethicalConsiderations` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#ethicalConsiderations` |
| `howToUse` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#howToUse`. 원 표준 표기 schema:howToUse는 schema.org에 없는 용어 |

#### 6.2.19 Configuration 클래스

Model Configuration클래스는 AI 모델의 내재적인 구조와 아키텍처를 결정하는 고유한 설정값들을 기술하기 위한 메타데이터 클래스이다. 이 클래스는 모델이 어떤 기본 구조(model_type)를 가지며, 몇 개의 레이어(num_hidden_layers)와 파라미터(hidden_size)로 구성되어 있는지 등 모델의 '설계도'에 해당하는 정보를 명시적으로 표현하기 위해 필요하다. Configuration클래스는 AIModel과 koai:hasConfiguration속성을 통해 연결되어, 각 모델의 고유한 구조적 특징을 독립적인 인스턴스로 관리한다. 이 클래스는 모델을 실행하는 외부 환경을 기술하는 ExecutionEnvironment클래스와 명확히 구분된다. Configuration이 자동차의 '엔진 설계도'(배기량, 실린더 수)와 같다면, ExecutionEnvironment는 그 자동차가 주행하는 '환경 조건'(GPU 종류, 프레임워크 버전)과 같다. 즉, Configuration은 모델이 어떻게 '만들어졌는지'에 대한 내부적(intrinsic) 특성을 다루고, ExecutionEnvironment 클래스는 모델이 어떻게 '사용되었는지'에 대한 외부적(extrinsic) 맥락을 다룬다. 따라서, Configuration클래스는 모델의 근본적인 아키텍처 정보를 실행 환경과 분리하여 명확하게 기술함으로써, 모델의 구조적 유사성을 비교하고 재현성을 검증할 수 있도록 설계되었다.

**[개정 대체]** 원 표준의 <표 6-19>를 다음 요소 정의표로 대체한다. 표는 (가) 정의 · (나) 값의 형식 · (다) 어휘 바인딩의 셋으로 나누며, 세 표는 요소 이름으로 이어진다(6.2).

**<표 6-19> Configuration 클래스의 속성 메타데이터 — (가) 정의**

| 요소 이름 | 표시명 | 정의 | 기본값 | 예시 | 원 표준 근거 |
|---|---|---|---|---|---|
| `modelType` | 모델 유형 | 모델의 근본적인 아키텍처 유형. | 해당 없음 | bert · gpt2 | <표 6-1> #31 · <표 6-19> #1 |
| `architectures` | 아키텍처 클래스 | 모델이 인스턴스화될 수 있는 구체적인 클래스 이름. | 해당 없음 | 원 표준에 예시 없음 | <표 6-19> #2 |
| `vocabSize` | 어휘 크기 | 토크나이저의 어휘 크기. | 해당 없음 | 원 표준에 예시 없음 | <표 6-19> #3 |
| `hiddenSize` | 히든 크기 | 인코더 레이어의 히든 차원 크기. | 해당 없음 | 원 표준에 예시 없음 | <표 6-19> #4 |
| `numHiddenLayers` | 레이어 수 | Transformer 인코더의 레이어(층) 수. | 해당 없음 | 원 표준에 예시 없음 | <표 6-19> #5 |
| `numAttentionHeads` | 어텐션 헤드 수 | 각 어텐션 레이어의 헤드 수. | 해당 없음 | 원 표준에 예시 없음 | <표 6-19> #6 |
| `tokenizerConfig` | 토크나이저 설정 | 토크나이저의 특수 토큰 등 상세 설정(JSON 문자열). | 해당 없음 | 원 표준에 예시 없음 | <표 6-19> #7 |

**<표 6-19> Configuration 클래스의 속성 메타데이터 — (나) 값의 형식**

| 요소 이름 | 표시명 | 데이터 유형 | 값 영역 | 다중성 | 필수 여부 (객체별) | 단위 |
|---|---|---|---|---|---|---|
| `modelType` | 모델 유형 | 문자열 | 제한 없음 | 최대 1 | Configuration 필수 · AIModel 선택(권장) | 해당 없음 |
| `architectures` | 아키텍처 클래스 | 문자열 | 제한 없음 | 여러 개 | Configuration 선택(권장) | 해당 없음 |
| `vocabSize` | 어휘 크기 | 정수 | 0 이상의 정수 | 최대 1 | Configuration 선택 | 토큰(개수) |
| `hiddenSize` | 히든 크기 | 정수 | 0 이상의 정수 | 최대 1 | Configuration 선택 | 차원(개수) |
| `numHiddenLayers` | 레이어 수 | 정수 | 0 이상의 정수 | 최대 1 | Configuration 선택 | 층(개수) |
| `numAttentionHeads` | 어텐션 헤드 수 | 정수 | 0 이상의 정수 | 최대 1 | Configuration 선택 | 개수 |
| `tokenizerConfig` | 토크나이저 설정 | 문자열 | 제한 없음 | 최대 1 | Configuration 선택 | 해당 없음 |

**<표 6-19> Configuration 클래스의 속성 메타데이터 — (다) 어휘 바인딩**

| 요소 이름 | 출처 | 버전 | 전역 어휘 식별자(IRI) | 비고 |
|---|---|---|---|---|
| `modelType` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#modelType` |
| `architectures` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#architectures` |
| `vocabSize` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#vocabSize` |
| `hiddenSize` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#hiddenSize` |
| `numHiddenLayers` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#numHiddenLayers` |
| `numAttentionHeads` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#numAttentionHeads` |
| `tokenizerConfig` | 이 표준 | R1 | 자체 정의 | 네임스페이스 `https://std.tta.or.kr/ns/koai#tokenizerConfig` |

### 6.3 코드·열거값 [개정 추가]

코드 유형 요소의 허용값이다. 부속서 B의 SHACL 형상에서 `sh:in`으로 검증한다. 원 표준이 '등'으로 열어 둔 값(예: `metricType`의 classification·generation, `usedForPhase`의 학습·검증, `parameterType`의 integer·float·string)은 예시로 보아 문자열로 두고 목록으로 닫지 않는다.

| 요소 | 적용 객체 | 허용값 | 원 표준 근거 |
|---|---|---|---|
| `derivativeMethod` | ModelDerivation | Finetune · Distill · Merge | <표 6-2> #2 · 6.2.2 (파인튜닝·지식 증류·병합) |
| `preferredDirection` | Metric | maximize · minimize | <표 6-7> #4 |

### 6.4 단위 [개정 추가]

원 표준이 자유 텍스트로 둔 단위 두 곳(`unit` '%, sec, tokens', `metricUnit` '비율, %, 점수')을 QUDT 단위 IRI(규범)와 UCUM 코드(비-RDF 소비자용)에 함께 결합한다. 원 표준이 '등'으로 연 목록이므로 아래에 없는 단위도 QUDT 단위 IRI이면 허용한다(SHACL `sh:pattern`). 표의 `unit:` 접두어는 `http://qudt.org/vocab/unit/`를 줄여 쓴 것이며, JSON 데이터에서는 요소 키 `unit`과 겹치므로 전체 IRI로 적는다(부속서 A). 부속서 C에 같은 내용을 기계가독 형식으로 둔다. 정수형 개수 요소(다운로드 수·행 수 등)의 단위는 6.2절 각 표 (나)의 단위 컬럼에 적었다.

| 원문 표기 | QUDT 단위 IRI | UCUM 코드 | 적용 요소 | 비고 |
|---|---|---|---|---|
| % | `unit:PERCENT` | `%` | `unit` · `metricUnit` | QUDT 공식 UCUM 값 |
| sec | `unit:SEC` | `s` | `unit` | UCUM 정규 코드는 's' |
| 개수 | `unit:NUM` | `{#}` | `unit` · `metricUnit` | 차원 없는 개수 |
| tokens | `unit:NUM` | `{tokens}` | `unit` | UCUM 주석 문법으로 조성. 세는 대상은 `parameterName`이 지시 |
| 점수 | `unit:NUM` | `{score}` | `metricUnit` | UCUM 주석 문법으로 조성. 척도는 `metricName`·`hasFormula`가 지시 |
| 비율 | `unit:UNITLESS` 또는 `unit:PERCENT` | — | `metricUnit` | 원 표준이 0~1 비율인지 백분율인지 정하지 않음(부속서 C 미해결 주석) |

### 6.5 형상 전체에 걸리는 값 제약 [개정 추가]

요소 하나에 대응하지 않는 규칙은 요소 정의표가 아니라 여기에 적고, SHACL 형상으로 표현한다.

| 적용 대상 | 값 범위 · 유효 조건 |
|---|---|
| `TrainingSet` · `ValidationSet` · `TestSet` | `Dataset`의 요소와 필수 여부를 상속한다(형상마다 같은 제약) |
| `HyperParameter` | `Parameter`의 요소와 필수 여부를 상속한다(`parameterName`·`parameterValue`·`parameterType` 필수) |
| `ModelProcess`의 하위 프로세스 | `TrainingProcess`·`ValidationProcess`·`EvaluationProcess`는 원 표준이 각자 정한 필수 여부를 따르며 `ModelProcess`의 필수 여부를 상속하지 않는다 |
| `unit` · `metricUnit` | 값은 QUDT 단위 IRI(`http://qudt.org/vocab/unit/`로 시작)여야 한다(sh:pattern) |
| `ExecutionEnvironment` | 원 표준 <표 6-15>는 <표 6-14>(EvaluationProcess)의 행을 그대로 반복하고 있어 실행 환경 고유의 속성이 정의되지 않았다. 이 개정은 <표 6-15>의 행을 평가 프로세스 요소에 대응시키되 실행 환경 형상에는 적용하지 않는다 |

## 7 기계가독 산출물 및 부속서 [개정 추가]

이 표준을 따르는 데이터의 기계가독 표현은 다음 부속서로 제공한다(운영요령 제19조의3, 작성지침 6.6). 요소 정의표는 6.2절 본문이며 부속서가 아니다. 별표(★)는 이 표준의 기술 대상 프로파일에서 필수 산출물이다.

| 부속서 | 산출물 | 구성요소 | 형태 | 제공 파일 | 필수/권장 |
|---|---|---|---|---|---|
| 부속서 A | JSON-LD @context | ② 신태틱 | 병행형(작성지침 6.6 a) | `부속서/부속서A_TTAK.KO-10.1594_context.jsonld` | ★ 필수 |
| 부속서 B | SHACL 형상(값 제약 검증) | ③ 데이터 모델 | 병행형(작성지침 6.6 a) | `부속서/부속서B_TTAK.KO-10.1594_shapes.ttl` | ★ 필수 |
| 부속서 C | QUDT/UCUM 단위 정의 | ③ 데이터 모델 | 병행형(작성지침 6.6 a) | `부속서/부속서C_TTAK.KO-10.1594_units.ttl` | 권장 |
| 부속서 D | PROV-O 출처 그래프 | ④ 출처/계보 | 병행형(작성지침 6.6 a) | `부속서/부속서D_TTAK.KO-10.1594_prov.ttl` | ★ 필수 |
| 부속서 E | Croissant ML 계층(학습·검증·시험 분할) | ⑤ 운영 시맨틱 | 참조형(작성지침 6.6 b) | `부속서/부속서E_TTAK.KO-10.1594_croissant.json` | 권장 |
| 부속서 F | DQV 품질 측도 | ⑥ 품질 측도 | 병행형(작성지침 6.6 a) | `부속서/부속서F_TTAK.KO-10.1594_quality.ttl` | 권장 |
| 부속서 G | ODRL 이용정책 | ⑦ 접근/사용 제약 | 병행형(작성지침 6.6 a) | `부속서/부속서G_TTAK.KO-10.1594_policy.jsonld` | 권장 |

**형태.** 병행형 부속서는 부속서에 전문을 수록하고 같은 내용을 파일로도 제공한다. **수록본이 정본**이며 파일은 기계가 직접 처리하기 위한 것이다. 참조형 부속서는 규범적 참조 명세를 두고 실물은 외부 저장소에 두되, **협회 보관본이 정본**이다. 어느 형태이든 파일 자체에 이용조건을 표시했다(7.1).

### 7.1 산출물의 이용조건

이 표준이 제공하는 모든 기계가독 산출물의 이용조건은 **CC BY 4.0**(https://creativecommons.org/licenses/by/4.0/)이다. Turtle 파일은 머리말 주석과 `<> dcterms:license` 트리플로, JSON-LD 파일은 최상위 `$comment` 키와 `http://purl.org/dc/terms/license` 키로 파일 안에 표시했다. 이는 **산출물 자체**의 이용조건이며, 이 표준을 따라 쌓이는 데이터의 이용조건(부속서 G ODRL 이용정책)과는 별개다.

### 7.2 부속서 번호

부속서 번호는 작성지침 6.6의 A, B, C 순 부여 원칙에 따른다. 원 표준에 부속서가 있으면 그다음 알파벳부터 부여하며, 이 개정부 초안은 작성 편의상 A부터 적었다. 기계가독 산출물이라 하여 특정 알파벳을 고정하지 아니한다.

<!-- hwpx:pagebreak -->
## 부속서 A JSON-LD @context

**(본 부속서는 표준 내용의 일부임)**

### A.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ② 신태틱의 증빙이다.

### A.2 설계

6.2절 요소 정의표의 요소 이름을 키로, 전역 어휘 식별자(IRI)를 값으로 하는 JSON-LD 1.1 @context다. 6.2.1~6.2.19 각 표의 (다)와 1:1로 대응하며, 자체 정의 요소는 이 표준의 네임스페이스로 전개된다. 네임스페이스 접두어는 다음과 같다.

| 접두어 | 네임스페이스 IRI |
|---|---|
| koai | `https://std.tta.or.kr/ns/koai#` |
| dct | `http://purl.org/dc/terms/` |
| dcat | `http://www.w3.org/ns/dcat#` |
| schema | `https://schema.org/` |
| prov | `http://www.w3.org/ns/prov#` |
| qudt | `http://qudt.org/schema/qudt/` |
| xsd | `http://www.w3.org/2001/XMLSchema#` |

### A.3 수록본 (병행형 · 정본)

파일 `부속서/부속서A_TTAK.KO-10.1594_context.jsonld`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
{
  "$comment": "TTAK.KO-10.1594 부속서 A — JSON-LD @context (본 부속서는 표준 내용의 일부임). 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/. 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다(운영요령 제19조의3제2항). 근거: 운영요령 제19조의3제7항, 작성지침 6.6.",
  "http://purl.org/dc/terms/license": { "@id": "https://creativecommons.org/licenses/by/4.0/" },
  "@context": {
    "@version": 1.1,
    "koai": "https://std.tta.or.kr/ns/koai#",
    "dct": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "schema": "https://schema.org/",
    "prov": "http://www.w3.org/ns/prov#",
    "qudt": "http://qudt.org/schema/qudt/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",

    "AIModel": "koai:AIModel",
    "ModelDerivation": "koai:ModelDerivation",
    "Dataset": "dcat:Dataset",
    "TrainingSet": "koai:TrainingSet",
    "ValidationSet": "koai:ValidationSet",
    "TestSet": "koai:TestSet",
    "Task": "koai:Task",
    "Parameter": "koai:Parameter",
    "HyperParameter": "koai:HyperParameter",
    "Metric": "koai:Metric",
    "Document": "koai:Document",
    "EthicalConsideration": "koai:EthicalConsideration",
    "Usage": "koai:Usage",
    "ModelProcess": "koai:ModelProcess",
    "TrainingProcess": "koai:TrainingProcess",
    "ValidationProcess": "koai:ValidationProcess",
    "EvaluationProcess": "koai:EvaluationProcess",
    "ExecutionEnvironment": "koai:ExecutionEnvironment",
    "AccessService": "koai:AccessService",
    "ModelFile": "koai:ModelFile",
    "ModelCard": "koai:ModelCard",
    "Configuration": "koai:Configuration",
    "Platform": "koai:Platform",
    "ComputeResource": "koai:ComputeResource",

    "identifier": "dct:identifier",
    "modelName": "koai:modelName",
    "description": "dct:description",
    "modelArchitecture": "koai:modelArchitecture",
    "framework": "koai:framework",
    "softwareVersion": "schema:softwareVersion",
    "releaseDate": { "@id": "dct:issued", "@type": "xsd:dateTime" },
    "license": "dct:license",
    "library": "koai:library",
    "language": "dct:language",
    "organization": "koai:organization",
    "modelSize": "koai:modelSize",
    "hasTask": { "@id": "koai:hasTask", "@type": "@id" },
    "hasDocument": { "@id": "koai:hasDocument", "@type": "@id" },
    "sourceCode": { "@id": "koai:sourceCode", "@type": "@id" },
    "providedQuants": "koai:providedQuants",
    "adapters": "koai:adapters",
    "finetunes": { "@id": "koai:finetunes", "@type": "@id" },
    "hasDerivativeRelation": { "@id": "koai:hasDerivativeRelation", "@type": "@id" },
    "intendedUse": "koai:intendedUse",
    "hasTrainingProcess": { "@id": "koai:hasTrainingProcess", "@type": "@id" },
    "hasExecutionEnvironment": { "@id": "koai:hasExecutionEnvironment", "@type": "@id" },
    "hasRepository": { "@id": "koai:hasRepository", "@type": "@id" },
    "workExample": { "@id": "koai:workExample", "@type": "@id" },
    "downloadCount": { "@id": "koai:downloadCount", "@type": "xsd:integer" },
    "likeCount": { "@id": "koai:likeCount", "@type": "xsd:integer" },
    "downloadsAllTime": { "@id": "koai:downloadsAllTime", "@type": "xsd:integer" },
    "workExampleUrl": { "@id": "schema:workExample", "@type": "@id" },
    "hasSpaceDemo": { "@id": "koai:hasSpaceDemo", "@type": "@id" },
    "additionalProperty": { "@id": "schema:additionalProperty", "@type": "@id" },
    "modelType": "koai:modelType",
    "landingPage": { "@id": "dcat:landingPage", "@type": "@id" },
    "hasSafetensors": { "@id": "koai:hasSafetensors", "@type": "xsd:boolean" },
    "hasModelCard": { "@id": "koai:hasModelCard", "@type": "@id" },
    "hasFile": { "@id": "koai:hasFile", "@type": "@id" },
    "hasConfiguration": { "@id": "koai:hasConfiguration", "@type": "@id" },
    "accessService": { "@id": "dcat:accessService", "@type": "@id" },
    "wasDerivedFrom": { "@id": "prov:wasDerivedFrom", "@type": "@id" },
    "derivativeModel": { "@id": "koai:derivativeModel", "@type": "@id" },
    "derivativeMethod": "koai:derivativeMethod",
    "derivativeDate": { "@id": "koai:derivativeDate", "@type": "xsd:dateTime" },
    "derivativeNote": "koai:derivativeNote",
    "title": "dct:title",
    "creator": "dct:creator",
    "created": { "@id": "dct:created", "@type": "xsd:dateTime" },
    "modified": { "@id": "dct:modified", "@type": "xsd:dateTime" },
    "keyword": "dcat:keyword",
    "theme": "dcat:theme",
    "distribution": { "@id": "dcat:distribution", "@type": "@id" },
    "providedByPlatform": { "@id": "koai:providedByPlatform", "@type": "@id" },
    "private": { "@id": "koai:private", "@type": "xsd:boolean" },
    "dataType": "koai:dataType",
    "supportsTask": { "@id": "koai:supportsTask", "@type": "@id" },
    "relatedAImodel": { "@id": "koai:relatedAImodel", "@type": "@id" },
    "datasetVersion": "koai:datasetVersion",
    "rowCount": { "@id": "koai:rowCount", "@type": "xsd:integer" },
    "columnCount": { "@id": "koai:columnCount", "@type": "xsd:integer" },
    "datasetSize": "koai:datasetSize",
    "isPartOf": { "@id": "dct:isPartOf", "@type": "@id" },
    "prevVersion": { "@id": "dcat:previousVersion", "@type": "@id" },
    "nextVersion": { "@id": "koai:nextVersion", "@type": "@id" },
    "isSplitOf": { "@id": "koai:isSplitOf", "@type": "@id" },
    "accessRights": "dct:accessRights",
    "taskIdentifier": "koai:taskIdentifier",
    "taskName": "koai:taskName",
    "taskCategory": { "@id": "koai:taskCategory", "@type": "@id" },
    "inputFormat": "koai:inputFormat",
    "outputFormat": "koai:outputFormat",
    "hasEvaluationMetric": { "@id": "koai:hasEvaluationMetric", "@type": "@id" },
    "parameterName": "koai:parameterName",
    "parameterValue": "koai:parameterValue",
    "parameterType": "koai:parameterType",
    "unit": { "@id": "qudt:unit", "@type": "@id" },
    "unitCode": { "@id": "qudt:ucumCode", "@type": "qudt:UCUMcs" },
    "usedForPhase": "koai:usedForPhase",
    "tunable": { "@id": "koai:tunable", "@type": "xsd:boolean" },
    "defaultValue": "koai:defaultValue",
    "recommendedRange": "koai:recommendedRange",
    "metricName": "koai:metricName",
    "metricDescription": "dct:description",
    "metricType": "koai:metricType",
    "preferredDirection": "koai:preferredDirection",
    "hasFormula": "koai:hasFormula",
    "usedInTask": { "@id": "koai:usedInTask", "@type": "@id" },
    "referenceURL": { "@id": "koai:referenceURL", "@type": "@id" },
    "metricUnit": { "@id": "qudt:unit", "@type": "@id" },
    "metricUnitCode": { "@id": "qudt:ucumCode", "@type": "qudt:UCUMcs" },
    "documentTitle": "dct:title",
    "documentAbstract": "dct:abstract",
    "documentFormat": "dct:format",
    "documentLanguage": "dct:language",
    "documentVersion": "dcat:version",
    "documentCreated": { "@id": "dct:created", "@type": "xsd:dateTime" },
    "documentModified": { "@id": "dct:modified", "@type": "xsd:dateTime" },
    "documentContributor": "dct:contributor",
    "documentURL": { "@id": "schema:url", "@type": "@id" },
    "ethicalNote": "koai:ethicalNote",
    "bibliographicCitation": "dct:bibliographicCitation",
    "riskOfMisuse": "koai:riskOfMisuse",
    "biasAndFairness": "koai:biasAndFairness",
    "intendedUseLimitation": "koai:intendedUseLimitation",
    "humanInLoopRequired": { "@id": "koai:humanInLoopRequired", "@type": "xsd:boolean" },
    "usageExample": "koai:usageExample",
    "applicationDomain": "koai:applicationDomain",
    "apiEndpoint": { "@id": "koai:apiEndpoint", "@type": "@id" },
    "tutorialLink": { "@id": "koai:tutorialLink", "@type": "@id" },
    "trainingData": { "@id": "koai:trainingData", "@type": "@id" },
    "validationData": { "@id": "koai:validationData", "@type": "@id" },
    "evaluationData": { "@id": "koai:evaluationData", "@type": "@id" },
    "hasHyperParameter": { "@id": "koai:hasHyperParameter", "@type": "@id" },
    "trainedWithComputeResource": { "@id": "koai:trainedWithComputeResource", "@type": "@id" },
    "usedFramework": "koai:usedFramework",
    "trainingStartDate": { "@id": "prov:startedAtTime", "@type": "xsd:dateTime" },
    "trainingEndDate": { "@id": "prov:endedAtTime", "@type": "xsd:dateTime" },
    "trainingDescription": "dct:description",
    "validationStartDate": { "@id": "prov:startedAtTime", "@type": "xsd:dateTime" },
    "validationEndDate": { "@id": "prov:endedAtTime", "@type": "xsd:dateTime" },
    "validationDescription": "dct:description",
    "evaluationStartDate": { "@id": "prov:startedAtTime", "@type": "xsd:dateTime" },
    "evaluationEndDate": { "@id": "prov:endedAtTime", "@type": "xsd:dateTime" },
    "evaluationDescription": "dct:description",
    "isPrivate": { "@id": "koai:isPrivate", "@type": "xsd:boolean" },
    "isGated": { "@id": "koai:isGated", "@type": "xsd:boolean" },
    "isDisabled": { "@id": "koai:isDisabled", "@type": "xsd:boolean" },
    "fileName": "koai:fileName",
    "fileSize": { "@id": "koai:fileSize", "@type": "xsd:integer" },
    "blobId": "koai:blobId",
    "downloadURL": { "@id": "dcat:downloadURL", "@type": "@id" },
    "modelSummary": "koai:modelSummary",
    "trainingDataDetails": "koai:trainingDataDetails",
    "evaluationResults": { "@id": "koai:evaluationResults", "@type": "@id" },
    "ethicalConsiderations": { "@id": "koai:ethicalConsiderations", "@type": "@id" },
    "howToUse": "koai:howToUse",
    "architectures": "koai:architectures",
    "vocabSize": { "@id": "koai:vocabSize", "@type": "xsd:integer" },
    "hiddenSize": { "@id": "koai:hiddenSize", "@type": "xsd:integer" },
    "numHiddenLayers": { "@id": "koai:numHiddenLayers", "@type": "xsd:integer" },
    "numAttentionHeads": { "@id": "koai:numAttentionHeads", "@type": "xsd:integer" },
    "tokenizerConfig": "koai:tokenizerConfig"
  },
  "_meta": {
    "standard": "TTAK.KO-10.1594",
    "title": "AI 모델의 학습 데이터세트 관리와 상호운용성 지원을 위한 메타데이터",
    "profile": "③ AI 데이터세트",
    "note": "키는 원 표준의 클래스·속성명. koai 접두어는 이 표준의 네임스페이스(원 표준 부록 Ⅰ의 https://knowledgemap.kr/koai/model# 대신 TTA 네임스페이스). 원 표준이 실재하지 않는 외부 용어로 표기한 속성은 같은 뜻의 실재 용어로 매핑(6.2절 각 표 (다)의 비고). license는 객체마다 범위가 달라(모델 IRI, 데이터세트·문서 문자열) 형 변환을 두지 않으므로 모델의 라이선스는 {\"@id\": ...}로 적는다.",
    "unitNote": "원 표준이 자유 텍스트로 둔 단위(<표 6-5> unit '%, sec, tokens' / <표 6-7> metricUnit '비율, %, 점수')를 qudt:unit(QUDT 단위 IRI, 규범)으로 승격하고 unitCode·metricUnitCode(qudt:ucumCode)를 함께 둔다. 단위별 대응은 6.4와 부속서 C. 요소 키 unit과 겹치므로 QUDT 단위 네임스페이스 접두어(unit:)는 두지 않는다 — JSON 데이터에서는 단위를 전체 IRI(예: http://qudt.org/vocab/unit/PERCENT)로 적는다."
  }
}
```

### A.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서A_TTAK.KO-10.1594_context.jsonld` |
| 형식 | JSON-LD |
| 무결성 확인 값 | `sha256:45cbd59148ec5777d3de0b6a2f0c6a288431e27f85e469350d60fb213294353e` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

<!-- hwpx:pagebreak -->
## 부속서 B SHACL 형상(값 제약 검증)

**(본 부속서는 표준 내용의 일부임)**

### B.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ③ 데이터 모델의 증빙이다.

### B.2 설계

6.2절 요소 정의표의 필수 여부·다중성·값 영역을 SHACL 형상으로 옮긴 것이다. 필수 여부와 다중성은 `sh:minCount`·`sh:maxCount`로, 값 범위는 `sh:minInclusive`·`sh:maxInclusive`로, 허용값(코드)은 `sh:in`으로, 길이·형식은 `sh:pattern`·`sh:minLength`·`sh:maxLength`로, 단위는 `sh:hasValue` 또는 `sh:in`으로 대응한다. 형상 전체에 걸리는 규칙(6.5)는 `sh:or`·`sh:closed`·`sh:targetNode`로 표현한다. 요소 정의표를 고치면 이 형상을 다시 생성한다.

### B.3 수록본 (병행형 · 정본)

파일 `부속서/부속서B_TTAK.KO-10.1594_shapes.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.1594 부속서 B — SHACL 형상(값 제약 검증)  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# SHACL 검증 스키마 — TTAK.KO-10.1594
# 6.2절 요소 정의표(원천)에서 생성: 객체별 필수 여부 → sh:minCount, 다중성(최대 1) → sh:maxCount,
# 코드(6.3) → sh:in, 단위(6.4) → sh:pattern, 데이터 유형 → sh:datatype / sh:nodeKind.
# 하위 객체(TrainingSet·ValidationSet·TestSet, HyperParameter)는 상위 객체의 제약을 상속해 형상에 함께 둔다(6.5).

@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dct: <http://purl.org/dc/terms/> .
@prefix koai: <https://std.tta.or.kr/ns/koai#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix schema: <https://schema.org/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dct:license <https://creativecommons.org/licenses/by/4.0/> .

koai:AIModelShape a sh:NodeShape ; ;
  sh:targetClass koai:AIModel ;
  sh:property [ sh:path dct:identifier ; sh:name "식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "식별자(dct:identifier): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:modelName ; sh:name "모델명" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "모델명(koai:modelName): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:description ; sh:name "설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "설명(dct:description): 최대 1개" ] ;
  sh:property [ sh:path koai:modelArchitecture ; sh:name "모델 아키텍처" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "모델 아키텍처(koai:modelArchitecture): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:framework ; sh:name "프레임워크" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "프레임워크(koai:framework): 필수 · 최대 1개" ] ;
  sh:property [ sh:path schema:softwareVersion ; sh:name "모델 버전" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "모델 버전(schema:softwareVersion): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:issued ; sh:name "공개일" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "공개일(dct:issued): 필수 · 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dct:license ; sh:name "라이선스" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "라이선스(dct:license): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:library ; sh:name "연관 라이브러리" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:language ; sh:name "언어" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path koai:organization ; sh:name "개발 기관" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "개발 기관(koai:organization): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:modelSize ; sh:name "모델 크기" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "모델 크기(koai:modelSize): 최대 1개" ] ;
  sh:property [ sh:path koai:hasTask ; sh:name "수행 태스크" ; sh:nodeKind sh:IRI ; sh:message "수행 태스크(koai:hasTask): IRI" ] ;
  sh:property [ sh:path koai:hasDocument ; sh:name "문서" ; sh:nodeKind sh:IRI ; sh:message "문서(koai:hasDocument): IRI" ] ;
  sh:property [ sh:path koai:sourceCode ; sh:name "소스코드" ; sh:nodeKind sh:IRI ; sh:message "소스코드(koai:sourceCode): IRI" ] ;
  sh:property [ sh:path koai:providedQuants ; sh:name "양자화 버전" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path koai:adapters ; sh:name "어댑터" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path koai:finetunes ; sh:name "파인튜닝 모델" ; sh:nodeKind sh:IRI ; sh:message "파인튜닝 모델(koai:finetunes): IRI" ] ;
  sh:property [ sh:path koai:hasDerivativeRelation ; sh:name "파생 관계" ; sh:nodeKind sh:IRI ; sh:message "파생 관계(koai:hasDerivativeRelation): IRI" ] ;
  sh:property [ sh:path koai:intendedUse ; sh:name "사용 목적" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path koai:hasTrainingProcess ; sh:name "학습 프로세스" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "학습 프로세스(koai:hasTrainingProcess): 필수 · IRI" ] ;
  sh:property [ sh:path koai:hasExecutionEnvironment ; sh:name "운영 환경" ; sh:nodeKind sh:IRI ; sh:message "운영 환경(koai:hasExecutionEnvironment): IRI" ] ;
  sh:property [ sh:path koai:hasRepository ; sh:name "저장소" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "저장소(koai:hasRepository): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:workExample ; sh:name "사용 사례" ; sh:nodeKind sh:IRI ; sh:message "사용 사례(koai:workExample): IRI" ] ;
  sh:property [ sh:path koai:downloadCount ; sh:name "월간 다운로드 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "월간 다운로드 수(koai:downloadCount): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:likeCount ; sh:name "좋아요 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "좋아요 수(koai:likeCount): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:downloadsAllTime ; sh:name "전체 다운로드 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "전체 다운로드 수(koai:downloadsAllTime): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path schema:workExample ; sh:name "작동 예시 URL" ; sh:nodeKind sh:IRI ; sh:message "작동 예시 URL(schema:workExample): IRI" ] ;
  sh:property [ sh:path koai:hasSpaceDemo ; sh:name "데모 애플리케이션" ; sh:nodeKind sh:IRI ; sh:message "데모 애플리케이션(koai:hasSpaceDemo): IRI" ] ;
  sh:property [ sh:path schema:additionalProperty ; sh:name "추가 기술 사양" ; sh:nodeKind sh:BlankNodeOrIRI ; sh:message "추가 기술 사양(schema:additionalProperty): IRI 또는 빈 노드" ] ;
  sh:property [ sh:path koai:modelType ; sh:name "모델 유형" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "모델 유형(koai:modelType): 최대 1개" ] ;
  sh:property [ sh:path dcat:landingPage ; sh:name "대표 웹페이지" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "대표 웹페이지(dcat:landingPage): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:hasSafetensors ; sh:name "safetensors 제공" ; sh:maxCount 1 ; sh:datatype xsd:boolean ; sh:message "safetensors 제공(koai:hasSafetensors): 최대 1개 · true·false" ] ;
  sh:property [ sh:path koai:hasModelCard ; sh:name "모델 카드" ; sh:nodeKind sh:IRI ; sh:message "모델 카드(koai:hasModelCard): IRI" ] ;
  sh:property [ sh:path koai:hasFile ; sh:name "모델 파일" ; sh:nodeKind sh:IRI ; sh:message "모델 파일(koai:hasFile): IRI" ] ;
  sh:property [ sh:path koai:hasConfiguration ; sh:name "모델 구성" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "모델 구성(koai:hasConfiguration): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dcat:accessService ; sh:name "접근 서비스" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "접근 서비스(dcat:accessService): 최대 1개 · IRI" ] ;
  sh:property [ sh:path prov:wasDerivedFrom ; sh:name "파생 기원" ; sh:nodeKind sh:IRI ; sh:message "파생 기원(prov:wasDerivedFrom): IRI" ] .

koai:ModelDerivationShape a sh:NodeShape ; ;
  sh:targetClass koai:ModelDerivation ;
  sh:property [ sh:path koai:derivativeModel ; sh:name "파생 모델" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "파생 모델(koai:derivativeModel): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:derivativeMethod ; sh:name "파생 방식" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "Finetune" "Distill" "Merge" ) ; sh:message "파생 방식(koai:derivativeMethod): 필수 · 최대 1개 · 6.3 허용값 중 하나" ] ;
  sh:property [ sh:path koai:derivativeDate ; sh:name "파생일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "파생일(koai:derivativeDate): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path koai:derivativeNote ; sh:name "파생 비고" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "파생 비고(koai:derivativeNote): 최대 1개" ] .

koai:DatasetShape a sh:NodeShape ; ;
  sh:targetClass dcat:Dataset ;
  sh:property [ sh:path dct:identifier ; sh:name "식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "식별자(dct:identifier): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:license ; sh:name "라이선스" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "라이선스(dct:license): 최대 1개" ] ;
  sh:property [ sh:path dct:language ; sh:name "언어" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:title ; sh:name "제목" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "제목(dct:title): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:creator ; sh:name "생성자" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:created ; sh:name "생성일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "생성일(dct:created): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dct:modified ; sh:name "수정일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "수정일(dct:modified): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dcat:keyword ; sh:name "키워드" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dcat:theme ; sh:name "주제" ; sh:nodeKind sh:IRIOrLiteral ] ;
  sh:property [ sh:path dcat:distribution ; sh:name "배포본" ; sh:nodeKind sh:IRI ; sh:message "배포본(dcat:distribution): IRI" ] ;
  sh:property [ sh:path koai:providedByPlatform ; sh:name "제공 플랫폼" ; sh:nodeKind sh:IRI ; sh:message "제공 플랫폼(koai:providedByPlatform): IRI" ] ;
  sh:property [ sh:path koai:private ; sh:name "비공개 여부" ; sh:maxCount 1 ; sh:datatype xsd:boolean ; sh:message "비공개 여부(koai:private): 최대 1개 · true·false" ] ;
  sh:property [ sh:path koai:dataType ; sh:name "데이터 형태" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터 형태(koai:dataType): 최대 1개" ] ;
  sh:property [ sh:path koai:supportsTask ; sh:name "지원 태스크" ; sh:nodeKind sh:IRI ; sh:message "지원 태스크(koai:supportsTask): IRI" ] ;
  sh:property [ sh:path koai:relatedAImodel ; sh:name "관련 AI 모델" ; sh:nodeKind sh:IRI ; sh:message "관련 AI 모델(koai:relatedAImodel): IRI" ] ;
  sh:property [ sh:path koai:datasetVersion ; sh:name "데이터세트 버전" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터세트 버전(koai:datasetVersion): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:rowCount ; sh:name "행 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "행 수(koai:rowCount): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:columnCount ; sh:name "컬럼 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "컬럼 수(koai:columnCount): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:datasetSize ; sh:name "데이터세트 크기" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터세트 크기(koai:datasetSize): 최대 1개" ] ;
  sh:property [ sh:path dct:isPartOf ; sh:name "소속 시리즈" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "소속 시리즈(dct:isPartOf): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dcat:previousVersion ; sh:name "이전 버전" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "이전 버전(dcat:previousVersion): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:nextVersion ; sh:name "다음 버전" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "다음 버전(koai:nextVersion): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:isSplitOf ; sh:name "상위 데이터세트" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "상위 데이터세트(koai:isSplitOf): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:accessRights ; sh:name "접근 권리" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "접근 권리(dct:accessRights): 최대 1개" ] .

koai:TrainingSetShape a sh:NodeShape ; ;
  sh:targetClass koai:TrainingSet ;
  sh:property [ sh:path dct:identifier ; sh:name "식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "식별자(dct:identifier): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:license ; sh:name "라이선스" ; sh:maxCount 1 ; sh:message "라이선스(dct:license): 최대 1개" ] ;
  sh:property [ sh:path dct:language ; sh:name "언어" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:title ; sh:name "제목" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "제목(dct:title): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:creator ; sh:name "생성자" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:created ; sh:name "생성일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "생성일(dct:created): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dct:modified ; sh:name "수정일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "수정일(dct:modified): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dcat:keyword ; sh:name "키워드" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dcat:theme ; sh:name "주제" ; sh:nodeKind sh:IRIOrLiteral ] ;
  sh:property [ sh:path dcat:distribution ; sh:name "배포본" ; sh:nodeKind sh:IRI ; sh:message "배포본(dcat:distribution): IRI" ] ;
  sh:property [ sh:path koai:providedByPlatform ; sh:name "제공 플랫폼" ; sh:nodeKind sh:IRI ; sh:message "제공 플랫폼(koai:providedByPlatform): IRI" ] ;
  sh:property [ sh:path koai:private ; sh:name "비공개 여부" ; sh:maxCount 1 ; sh:datatype xsd:boolean ; sh:message "비공개 여부(koai:private): 최대 1개 · true·false" ] ;
  sh:property [ sh:path koai:dataType ; sh:name "데이터 형태" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터 형태(koai:dataType): 최대 1개" ] ;
  sh:property [ sh:path koai:supportsTask ; sh:name "지원 태스크" ; sh:nodeKind sh:IRI ; sh:message "지원 태스크(koai:supportsTask): IRI" ] ;
  sh:property [ sh:path koai:relatedAImodel ; sh:name "관련 AI 모델" ; sh:nodeKind sh:IRI ; sh:message "관련 AI 모델(koai:relatedAImodel): IRI" ] ;
  sh:property [ sh:path koai:datasetVersion ; sh:name "데이터세트 버전" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터세트 버전(koai:datasetVersion): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:rowCount ; sh:name "행 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "행 수(koai:rowCount): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:columnCount ; sh:name "컬럼 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "컬럼 수(koai:columnCount): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:datasetSize ; sh:name "데이터세트 크기" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터세트 크기(koai:datasetSize): 최대 1개" ] ;
  sh:property [ sh:path dct:isPartOf ; sh:name "소속 시리즈" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "소속 시리즈(dct:isPartOf): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dcat:previousVersion ; sh:name "이전 버전" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "이전 버전(dcat:previousVersion): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:nextVersion ; sh:name "다음 버전" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "다음 버전(koai:nextVersion): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:isSplitOf ; sh:name "상위 데이터세트" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "상위 데이터세트(koai:isSplitOf): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:accessRights ; sh:name "접근 권리" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "접근 권리(dct:accessRights): 최대 1개" ] .

koai:ValidationSetShape a sh:NodeShape ; ;
  sh:targetClass koai:ValidationSet ;
  sh:property [ sh:path dct:identifier ; sh:name "식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "식별자(dct:identifier): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:license ; sh:name "라이선스" ; sh:maxCount 1 ; sh:message "라이선스(dct:license): 최대 1개" ] ;
  sh:property [ sh:path dct:language ; sh:name "언어" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:title ; sh:name "제목" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "제목(dct:title): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:creator ; sh:name "생성자" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:created ; sh:name "생성일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "생성일(dct:created): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dct:modified ; sh:name "수정일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "수정일(dct:modified): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dcat:keyword ; sh:name "키워드" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dcat:theme ; sh:name "주제" ; sh:nodeKind sh:IRIOrLiteral ] ;
  sh:property [ sh:path dcat:distribution ; sh:name "배포본" ; sh:nodeKind sh:IRI ; sh:message "배포본(dcat:distribution): IRI" ] ;
  sh:property [ sh:path koai:providedByPlatform ; sh:name "제공 플랫폼" ; sh:nodeKind sh:IRI ; sh:message "제공 플랫폼(koai:providedByPlatform): IRI" ] ;
  sh:property [ sh:path koai:private ; sh:name "비공개 여부" ; sh:maxCount 1 ; sh:datatype xsd:boolean ; sh:message "비공개 여부(koai:private): 최대 1개 · true·false" ] ;
  sh:property [ sh:path koai:dataType ; sh:name "데이터 형태" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터 형태(koai:dataType): 최대 1개" ] ;
  sh:property [ sh:path koai:supportsTask ; sh:name "지원 태스크" ; sh:nodeKind sh:IRI ; sh:message "지원 태스크(koai:supportsTask): IRI" ] ;
  sh:property [ sh:path koai:relatedAImodel ; sh:name "관련 AI 모델" ; sh:nodeKind sh:IRI ; sh:message "관련 AI 모델(koai:relatedAImodel): IRI" ] ;
  sh:property [ sh:path koai:datasetVersion ; sh:name "데이터세트 버전" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터세트 버전(koai:datasetVersion): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:rowCount ; sh:name "행 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "행 수(koai:rowCount): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:columnCount ; sh:name "컬럼 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "컬럼 수(koai:columnCount): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:datasetSize ; sh:name "데이터세트 크기" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터세트 크기(koai:datasetSize): 최대 1개" ] ;
  sh:property [ sh:path dct:isPartOf ; sh:name "소속 시리즈" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "소속 시리즈(dct:isPartOf): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dcat:previousVersion ; sh:name "이전 버전" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "이전 버전(dcat:previousVersion): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:nextVersion ; sh:name "다음 버전" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "다음 버전(koai:nextVersion): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:isSplitOf ; sh:name "상위 데이터세트" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "상위 데이터세트(koai:isSplitOf): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:accessRights ; sh:name "접근 권리" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "접근 권리(dct:accessRights): 최대 1개" ] .

koai:TestSetShape a sh:NodeShape ; ;
  sh:targetClass koai:TestSet ;
  sh:property [ sh:path dct:identifier ; sh:name "식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "식별자(dct:identifier): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:license ; sh:name "라이선스" ; sh:maxCount 1 ; sh:message "라이선스(dct:license): 최대 1개" ] ;
  sh:property [ sh:path dct:language ; sh:name "언어" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:title ; sh:name "제목" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "제목(dct:title): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:creator ; sh:name "생성자" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:created ; sh:name "생성일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "생성일(dct:created): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dct:modified ; sh:name "수정일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "수정일(dct:modified): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dcat:keyword ; sh:name "키워드" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dcat:theme ; sh:name "주제" ; sh:nodeKind sh:IRIOrLiteral ] ;
  sh:property [ sh:path dcat:distribution ; sh:name "배포본" ; sh:nodeKind sh:IRI ; sh:message "배포본(dcat:distribution): IRI" ] ;
  sh:property [ sh:path koai:providedByPlatform ; sh:name "제공 플랫폼" ; sh:nodeKind sh:IRI ; sh:message "제공 플랫폼(koai:providedByPlatform): IRI" ] ;
  sh:property [ sh:path koai:private ; sh:name "비공개 여부" ; sh:maxCount 1 ; sh:datatype xsd:boolean ; sh:message "비공개 여부(koai:private): 최대 1개 · true·false" ] ;
  sh:property [ sh:path koai:dataType ; sh:name "데이터 형태" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터 형태(koai:dataType): 최대 1개" ] ;
  sh:property [ sh:path koai:supportsTask ; sh:name "지원 태스크" ; sh:nodeKind sh:IRI ; sh:message "지원 태스크(koai:supportsTask): IRI" ] ;
  sh:property [ sh:path koai:relatedAImodel ; sh:name "관련 AI 모델" ; sh:nodeKind sh:IRI ; sh:message "관련 AI 모델(koai:relatedAImodel): IRI" ] ;
  sh:property [ sh:path koai:datasetVersion ; sh:name "데이터세트 버전" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터세트 버전(koai:datasetVersion): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:rowCount ; sh:name "행 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "행 수(koai:rowCount): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:columnCount ; sh:name "컬럼 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "컬럼 수(koai:columnCount): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:datasetSize ; sh:name "데이터세트 크기" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "데이터세트 크기(koai:datasetSize): 최대 1개" ] ;
  sh:property [ sh:path dct:isPartOf ; sh:name "소속 시리즈" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "소속 시리즈(dct:isPartOf): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dcat:previousVersion ; sh:name "이전 버전" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "이전 버전(dcat:previousVersion): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:nextVersion ; sh:name "다음 버전" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "다음 버전(koai:nextVersion): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:isSplitOf ; sh:name "상위 데이터세트" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "상위 데이터세트(koai:isSplitOf): 최대 1개 · IRI" ] ;
  sh:property [ sh:path dct:accessRights ; sh:name "접근 권리" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "접근 권리(dct:accessRights): 최대 1개" ] .

koai:TaskShape a sh:NodeShape ; ;
  sh:targetClass koai:Task ;
  sh:property [ sh:path dct:description ; sh:name "설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "설명(dct:description): 최대 1개" ] ;
  sh:property [ sh:path koai:taskIdentifier ; sh:name "태스크 식별자" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "태스크 식별자(koai:taskIdentifier): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:taskName ; sh:name "태스크 이름" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "태스크 이름(koai:taskName): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:taskCategory ; sh:name "태스크 분류" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "태스크 분류(koai:taskCategory): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:inputFormat ; sh:name "입력 형식" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "입력 형식(koai:inputFormat): 최대 1개" ] ;
  sh:property [ sh:path koai:outputFormat ; sh:name "출력 형식" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "출력 형식(koai:outputFormat): 최대 1개" ] ;
  sh:property [ sh:path koai:hasEvaluationMetric ; sh:name "평가지표" ; sh:nodeKind sh:IRI ; sh:message "평가지표(koai:hasEvaluationMetric): IRI" ] .

koai:ParameterShape a sh:NodeShape ; ;
  sh:targetClass koai:Parameter ;
  sh:property [ sh:path dct:description ; sh:name "설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "설명(dct:description): 최대 1개" ] ;
  sh:property [ sh:path koai:parameterName ; sh:name "파라미터 이름" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "파라미터 이름(koai:parameterName): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:parameterValue ; sh:name "파라미터 값" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "파라미터 값(koai:parameterValue): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:parameterType ; sh:name "파라미터 값 타입" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "파라미터 값 타입(koai:parameterType): 필수 · 최대 1개" ] ;
  sh:property [ sh:path qudt:unit ; sh:name "파라미터 단위" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:pattern "^http://qudt\\.org/vocab/unit/" ; sh:message "파라미터 단위(qudt:unit): 최대 1개 · QUDT 단위 IRI" ] ;
  sh:property [ sh:path qudt:ucumCode ; sh:name "파라미터 단위 코드" ; sh:maxCount 1 ; sh:datatype qudt:UCUMcs ; sh:message "파라미터 단위 코드(qudt:ucumCode): 최대 1개 · UCUM 코드(qudt:UCUMcs)" ] .

koai:HyperParameterShape a sh:NodeShape ; ;
  sh:targetClass koai:HyperParameter ;
  sh:property [ sh:path dct:description ; sh:name "설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "설명(dct:description): 최대 1개" ] ;
  sh:property [ sh:path koai:parameterName ; sh:name "파라미터 이름" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "파라미터 이름(koai:parameterName): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:parameterValue ; sh:name "파라미터 값" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "파라미터 값(koai:parameterValue): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:parameterType ; sh:name "파라미터 값 타입" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "파라미터 값 타입(koai:parameterType): 필수 · 최대 1개" ] ;
  sh:property [ sh:path qudt:unit ; sh:name "파라미터 단위" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:pattern "^http://qudt\\.org/vocab/unit/" ; sh:message "파라미터 단위(qudt:unit): 최대 1개 · QUDT 단위 IRI" ] ;
  sh:property [ sh:path qudt:ucumCode ; sh:name "파라미터 단위 코드" ; sh:maxCount 1 ; sh:datatype qudt:UCUMcs ; sh:message "파라미터 단위 코드(qudt:ucumCode): 최대 1개 · UCUM 코드(qudt:UCUMcs)" ] ;
  sh:property [ sh:path koai:usedForPhase ; sh:name "사용 단계" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "사용 단계(koai:usedForPhase): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:tunable ; sh:name "조정 가능 여부" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:boolean ; sh:message "조정 가능 여부(koai:tunable): 필수 · 최대 1개 · true·false" ] ;
  sh:property [ sh:path koai:defaultValue ; sh:name "프레임워크 기본값" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "프레임워크 기본값(koai:defaultValue): 최대 1개" ] ;
  sh:property [ sh:path koai:recommendedRange ; sh:name "권장 범위" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "권장 범위(koai:recommendedRange): 최대 1개" ] .

koai:MetricShape a sh:NodeShape ; ;
  sh:targetClass koai:Metric ;
  sh:property [ sh:path koai:metricName ; sh:name "지표 이름" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "지표 이름(koai:metricName): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:description ; sh:name "지표 설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "지표 설명(dct:description): 최대 1개" ] ;
  sh:property [ sh:path koai:metricType ; sh:name "지표 유형" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "지표 유형(koai:metricType): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:preferredDirection ; sh:name "선호 방향" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:in ( "maximize" "minimize" ) ; sh:message "선호 방향(koai:preferredDirection): 필수 · 최대 1개 · 6.3 허용값 중 하나" ] ;
  sh:property [ sh:path koai:hasFormula ; sh:name "산식" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "산식(koai:hasFormula): 최대 1개" ] ;
  sh:property [ sh:path koai:usedInTask ; sh:name "사용 태스크" ; sh:nodeKind sh:IRI ; sh:message "사용 태스크(koai:usedInTask): IRI" ] ;
  sh:property [ sh:path koai:referenceURL ; sh:name "참조 링크" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "참조 링크(koai:referenceURL): 최대 1개 · IRI" ] ;
  sh:property [ sh:path qudt:unit ; sh:name "지표 단위" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:pattern "^http://qudt\\.org/vocab/unit/" ; sh:message "지표 단위(qudt:unit): 최대 1개 · QUDT 단위 IRI" ] ;
  sh:property [ sh:path qudt:ucumCode ; sh:name "지표 단위 코드" ; sh:maxCount 1 ; sh:datatype qudt:UCUMcs ; sh:message "지표 단위 코드(qudt:ucumCode): 최대 1개 · UCUM 코드(qudt:UCUMcs)" ] .

koai:DocumentShape a sh:NodeShape ; ;
  sh:targetClass koai:Document ;
  sh:property [ sh:path dct:license ; sh:name "라이선스" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "라이선스(dct:license): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:intendedUse ; sh:name "사용 목적" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dcat:keyword ; sh:name "키워드" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path dct:title ; sh:name "문서 제목" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "문서 제목(dct:title): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:abstract ; sh:name "문서 요약" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "문서 요약(dct:abstract): 최대 1개" ] ;
  sh:property [ sh:path dct:format ; sh:name "문서 형식" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "문서 형식(dct:format): 필수 · 최대 1개" ] ;
  sh:property [ sh:path dct:language ; sh:name "문서 언어" ; sh:minCount 1 ; sh:nodeKind sh:Literal ; sh:message "문서 언어(dct:language): 필수" ] ;
  sh:property [ sh:path dcat:version ; sh:name "문서 버전" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "문서 버전(dcat:version): 최대 1개" ] ;
  sh:property [ sh:path dct:created ; sh:name "문서 생성일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "문서 생성일(dct:created): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dct:modified ; sh:name "문서 수정일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "문서 수정일(dct:modified): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dct:contributor ; sh:name "문서 작성자" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path schema:url ; sh:name "문서 URL" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "문서 URL(schema:url): 필수 · 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:ethicalNote ; sh:name "윤리 고려 비고" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "윤리 고려 비고(koai:ethicalNote): 최대 1개" ] ;
  sh:property [ sh:path dct:bibliographicCitation ; sh:name "인용 형식" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "인용 형식(dct:bibliographicCitation): 최대 1개" ] .

koai:EthicalConsiderationShape a sh:NodeShape ; ;
  sh:targetClass koai:EthicalConsideration ;
  sh:property [ sh:path koai:riskOfMisuse ; sh:name "오용 위험" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "오용 위험(koai:riskOfMisuse): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:biasAndFairness ; sh:name "편향/공정성" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "편향/공정성(koai:biasAndFairness): 최대 1개" ] ;
  sh:property [ sh:path koai:intendedUseLimitation ; sh:name "사용 제한 목적" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "사용 제한 목적(koai:intendedUseLimitation): 최대 1개" ] ;
  sh:property [ sh:path koai:humanInLoopRequired ; sh:name "사람 개입 필요 여부" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:boolean ; sh:message "사람 개입 필요 여부(koai:humanInLoopRequired): 필수 · 최대 1개 · true·false" ] .

koai:UsageShape a sh:NodeShape ; ;
  sh:targetClass koai:Usage ;
  sh:property [ sh:path koai:usageExample ; sh:name "사용 예제" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "사용 예제(koai:usageExample): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:applicationDomain ; sh:name "적용 도메인" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "적용 도메인(koai:applicationDomain): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:apiEndpoint ; sh:name "API 주소" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "API 주소(koai:apiEndpoint): 최대 1개 · IRI" ] ;
  sh:property [ sh:path koai:tutorialLink ; sh:name "튜토리얼 링크" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "튜토리얼 링크(koai:tutorialLink): 최대 1개 · IRI" ] .

koai:ModelProcessShape a sh:NodeShape ; ;
  sh:targetClass koai:ModelProcess ;
  sh:property [ sh:path koai:hasEvaluationMetric ; sh:name "평가지표" ; sh:nodeKind sh:IRI ; sh:message "평가지표(koai:hasEvaluationMetric): IRI" ] ;
  sh:property [ sh:path koai:trainingData ; sh:name "학습 데이터" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "학습 데이터(koai:trainingData): 필수 · IRI" ] ;
  sh:property [ sh:path koai:validationData ; sh:name "검증 데이터" ; sh:nodeKind sh:IRI ; sh:message "검증 데이터(koai:validationData): IRI" ] ;
  sh:property [ sh:path koai:evaluationData ; sh:name "평가 데이터" ; sh:nodeKind sh:IRI ; sh:message "평가 데이터(koai:evaluationData): IRI" ] ;
  sh:property [ sh:path koai:hasHyperParameter ; sh:name "초매개변수" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "초매개변수(koai:hasHyperParameter): 필수 · IRI" ] ;
  sh:property [ sh:path koai:trainedWithComputeResource ; sh:name "컴퓨팅 자원" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "컴퓨팅 자원(koai:trainedWithComputeResource): 필수 · IRI" ] ;
  sh:property [ sh:path koai:usedFramework ; sh:name "사용 프레임워크" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "사용 프레임워크(koai:usedFramework): 필수 · 최대 1개" ] ;
  sh:property [ sh:path prov:startedAtTime ; sh:name "학습 시작일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "학습 시작일(prov:startedAtTime): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path prov:endedAtTime ; sh:name "학습 종료일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "학습 종료일(prov:endedAtTime): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dct:description ; sh:name "학습 설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "학습 설명(dct:description): 최대 1개" ] .

koai:TrainingProcessShape a sh:NodeShape ; ;
  sh:targetClass koai:TrainingProcess ;
  sh:property [ sh:path koai:trainingData ; sh:name "학습 데이터" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "학습 데이터(koai:trainingData): 필수 · IRI" ] ;
  sh:property [ sh:path koai:hasHyperParameter ; sh:name "초매개변수" ; sh:nodeKind sh:IRI ; sh:message "초매개변수(koai:hasHyperParameter): IRI" ] ;
  sh:property [ sh:path koai:trainedWithComputeResource ; sh:name "컴퓨팅 자원" ; sh:nodeKind sh:IRI ; sh:message "컴퓨팅 자원(koai:trainedWithComputeResource): IRI" ] ;
  sh:property [ sh:path koai:usedFramework ; sh:name "사용 프레임워크" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "사용 프레임워크(koai:usedFramework): 최대 1개" ] ;
  sh:property [ sh:path prov:startedAtTime ; sh:name "학습 시작일" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "학습 시작일(prov:startedAtTime): 필수 · 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path prov:endedAtTime ; sh:name "학습 종료일" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "학습 종료일(prov:endedAtTime): 필수 · 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dct:description ; sh:name "학습 설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "학습 설명(dct:description): 최대 1개" ] .

koai:ValidationProcessShape a sh:NodeShape ; ;
  sh:targetClass koai:ValidationProcess ;
  sh:property [ sh:path koai:validationData ; sh:name "검증 데이터" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "검증 데이터(koai:validationData): 필수 · IRI" ] ;
  sh:property [ sh:path koai:hasHyperParameter ; sh:name "초매개변수" ; sh:nodeKind sh:IRI ; sh:message "초매개변수(koai:hasHyperParameter): IRI" ] ;
  sh:property [ sh:path prov:startedAtTime ; sh:name "검증 시작일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "검증 시작일(prov:startedAtTime): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path prov:endedAtTime ; sh:name "검증 종료일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "검증 종료일(prov:endedAtTime): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dct:description ; sh:name "검증 설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "검증 설명(dct:description): 최대 1개" ] .

koai:EvaluationProcessShape a sh:NodeShape ; ;
  sh:targetClass koai:EvaluationProcess ;
  sh:property [ sh:path koai:hasEvaluationMetric ; sh:name "평가지표" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "평가지표(koai:hasEvaluationMetric): 필수 · IRI" ] ;
  sh:property [ sh:path koai:evaluationData ; sh:name "평가 데이터" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "평가 데이터(koai:evaluationData): 필수 · IRI" ] ;
  sh:property [ sh:path prov:startedAtTime ; sh:name "평가 시작일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "평가 시작일(prov:startedAtTime): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path prov:endedAtTime ; sh:name "평가 종료일" ; sh:maxCount 1 ; sh:datatype xsd:dateTime ; sh:message "평가 종료일(prov:endedAtTime): 최대 1개 · xsd:dateTime" ] ;
  sh:property [ sh:path dct:description ; sh:name "평가 설명" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "평가 설명(dct:description): 최대 1개" ] .

koai:AccessServiceShape a sh:NodeShape ; ;
  sh:targetClass koai:AccessService ;
  sh:property [ sh:path koai:isPrivate ; sh:name "비공개 여부" ; sh:maxCount 1 ; sh:datatype xsd:boolean ; sh:message "비공개 여부(koai:isPrivate): 최대 1개 · true·false" ] ;
  sh:property [ sh:path koai:isGated ; sh:name "접근 제한 여부" ; sh:maxCount 1 ; sh:datatype xsd:boolean ; sh:message "접근 제한 여부(koai:isGated): 최대 1개 · true·false" ] ;
  sh:property [ sh:path koai:isDisabled ; sh:name "비활성화 여부" ; sh:maxCount 1 ; sh:datatype xsd:boolean ; sh:message "비활성화 여부(koai:isDisabled): 최대 1개 · true·false" ] .

koai:ModelFileShape a sh:NodeShape ; ;
  sh:targetClass koai:ModelFile ;
  sh:property [ sh:path koai:fileName ; sh:name "파일 이름" ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "파일 이름(koai:fileName): 필수 · 최대 1개 · 문자열" ] ;
  sh:property [ sh:path koai:fileSize ; sh:name "파일 크기" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "파일 크기(koai:fileSize): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:blobId ; sh:name "블롭 ID" ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:message "블롭 ID(koai:blobId): 최대 1개 · 문자열" ] ;
  sh:property [ sh:path dcat:downloadURL ; sh:name "다운로드 URL" ; sh:maxCount 1 ; sh:nodeKind sh:IRI ; sh:message "다운로드 URL(dcat:downloadURL): 최대 1개 · IRI" ] .

koai:ModelCardShape a sh:NodeShape ; ;
  sh:targetClass koai:ModelCard ;
  sh:property [ sh:path koai:modelSummary ; sh:name "모델 요약" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "모델 요약(koai:modelSummary): 최대 1개" ] ;
  sh:property [ sh:path koai:trainingDataDetails ; sh:name "학습 데이터 상세" ; sh:nodeKind sh:IRIOrLiteral ] ;
  sh:property [ sh:path koai:evaluationResults ; sh:name "평가 결과" ; sh:nodeKind sh:IRI ; sh:message "평가 결과(koai:evaluationResults): IRI" ] ;
  sh:property [ sh:path koai:ethicalConsiderations ; sh:name "윤리적 고려사항" ; sh:minCount 1 ; sh:nodeKind sh:IRI ; sh:message "윤리적 고려사항(koai:ethicalConsiderations): 필수 · IRI" ] ;
  sh:property [ sh:path koai:howToUse ; sh:name "사용법" ; sh:maxCount 1 ; sh:nodeKind sh:IRIOrLiteral ; sh:message "사용법(koai:howToUse): 최대 1개" ] .

koai:ConfigurationShape a sh:NodeShape ; ;
  sh:targetClass koai:Configuration ;
  sh:property [ sh:path koai:modelType ; sh:name "모델 유형" ; sh:minCount 1 ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "모델 유형(koai:modelType): 필수 · 최대 1개" ] ;
  sh:property [ sh:path koai:architectures ; sh:name "아키텍처 클래스" ; sh:nodeKind sh:Literal ] ;
  sh:property [ sh:path koai:vocabSize ; sh:name "어휘 크기" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "어휘 크기(koai:vocabSize): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:hiddenSize ; sh:name "히든 크기" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "히든 크기(koai:hiddenSize): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:numHiddenLayers ; sh:name "레이어 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "레이어 수(koai:numHiddenLayers): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:numAttentionHeads ; sh:name "어텐션 헤드 수" ; sh:maxCount 1 ; sh:datatype xsd:integer ; sh:minInclusive 0 ; sh:message "어텐션 헤드 수(koai:numAttentionHeads): 최대 1개 · 0 이상의 정수" ] ;
  sh:property [ sh:path koai:tokenizerConfig ; sh:name "토크나이저 설정" ; sh:maxCount 1 ; sh:nodeKind sh:Literal ; sh:message "토크나이저 설정(koai:tokenizerConfig): 최대 1개" ] .
```

### B.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서B_TTAK.KO-10.1594_shapes.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:10f46f577b31b6717fdd16e0bbc95cea27dab6368cf9b47df313ad4cc02883dd` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

<!-- hwpx:pagebreak -->
## 부속서 C QUDT/UCUM 단위 정의

**(본 부속서는 표준 내용의 일부임)**

### C.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ③ 데이터 모델의 증빙이다.

### C.2 설계

6.4의 단위 결합을 기계가독 형식으로 둔 것이다. 각 단위를 `qudt:unit`(QUDT 단위 IRI, 규범)과 `qudt:ucumCode`(UCUM 코드, 비-RDF 소비자용)로 함께 기술하며, UCUM 코드는 QUDT 공식 어휘의 값을 그대로 옮겼다. 원 표준이 단위를 복수 허용하는 요소는 허용 단위를 모두 등재하고, (단위, 범위) 짝의 검증은 SHACL 형상이 `sh:or`로 수행한다.

### C.3 수록본 (병행형 · 정본)

파일 `부속서/부속서C_TTAK.KO-10.1594_units.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.1594 부속서 C — QUDT/UCUM 단위 정의  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# 단위 매핑 부속서 — TTAK.KO-10.1594 (AI 모델의 학습 데이터세트 관리와 상호운용성 지원을 위한 메타데이터)
# 프로파일 ③ AI 데이터세트 · AI-Ready 구성요소: 데이터 모델(L2) / 시맨틱(L1)
#
# [해결하는 문제]
#   원 표준은 단위를 두 곳에서 자유 텍스트로 둔다.
#     · <표 6-5> Parameter.unit      (koai, rdfs:Literal, O) — 본문 예시 '%, sec, tokens'
#     · <표 6-7> Metric.metricUnit   (koai, rdfs:Literal, O) — 본문 예시 '비율, %, 점수'
#   (분석카드 A축 '단위 표기 모호성'은 Parameter.unit만 지적했으나 metricUnit도 같은 결함이다.)
#   비표준 문자열이라 기계 환산·정규화가 불가능하다. 같은 '%'라도 문자열 비교밖에 못 한다.
#
# [해결 방식 — 1530과 동일한 두 경로]
#   1) RDF/그래프 경로 : qudt:unit 으로 QUDT 단위 IRI를 가리킨다 (규범).
#   2) 비-RDF 경로     : qudt:ucumCode 로 UCUM 코드 문자열을 싣는다.
#
# [값의 출처 — 두 종류를 구분해 표기한다]
#   (a) QUDT 전기 : qudt:ucumCode 를 QUDT 공식 vocab에서 그대로 옮긴 값 (2026-07 확인).
#   (b) 로컬 조성 : UCUM 명세의 주석(annotation) 문법으로 이 표준이 조성한 값.
#       UCUM은 중괄호 { } 안에 임의 문자열을 주석으로 허용하며, 선행 심볼이 없으면 단위 1(unity)을
#       뜻한다. 화학·생명과학의 관행('RBC', 'CFU', 'mL(total)')을 수용하기 위한 장치다.
#       주의: UCUM 명세상 주석은 의미론적으로 무의미하며(unity와 동등), 적합 파서는 주석을 폐기한다.
#       즉 '{tokens}'는 "차원 없는 개수"까지만 기계에 전달하고 'tokens'라는 말 자체는 라벨로 남는다.
#
# [모델링 한계 — 개정 시 검토 필요]
#   'tokens'·'점수'는 엄밀히 말해 단위가 아니라 '무엇을 세는가'(quantity kind)에 가깝다.
#   단위는 unit:NUM(차원 없는 개수)으로 두고, 세는 대상은 parameterName·metricName이 지시하도록 한다.
#   QUDT는 이런 도메인 개수 개념에 IRI를 주지 않는다 — UCUM 주석이 현재 유일한 표준 표기다.
#   이것이 이 표준에서 QUDT 단독으로 가지 않고 UCUM을 함께 두는 결정적 근거다.

@prefix koai: <https://std.tta.or.kr/ns/koai#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix dcterms: <http://purl.org/dc/terms/> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dcterms:license <https://creativecommons.org/licenses/by/4.0/> .

koai:UnitScheme a skos:ConceptScheme ;
  skos:prefLabel "TTAK.KO-10.1594 파라미터·지표 단위"@ko ;
  rdfs:comment "표 6-5 Parameter.unit 및 표 6-7 Metric.metricUnit이 예시한 자유 텍스트 단위를 QUDT 단위 IRI 및 UCUM 코드에 결합한 목록."@ko .

# ── (a) QUDT 전기 — 공식 ucumCode를 그대로 옮김 ──────────────────────────────

# 백분율 — Parameter.unit '%' · Metric.metricUnit '%'
koai:unit-percent a skos:Concept ; skos:inScheme koai:UnitScheme ;
  skos:prefLabel "%"@ko ;
  skos:altLabel "비율"@ko ;
  rdfs:comment "원문 표기: '%'(표 6-5·표 6-7). ucumCode는 QUDT 공식값."@ko ;
  qudt:unit unit:PERCENT ; qudt:ucumCode "%"^^qudt:UCUMcs .

# 초 — Parameter.unit 'sec'
koai:unit-second a skos:Concept ; skos:inScheme koai:UnitScheme ;
  skos:prefLabel "sec"@ko ;
  rdfs:comment "원문 표기: 'sec'(표 6-5). UCUM 정규 코드는 's'이므로 'sec'을 그대로 쓰면 안 된다. ucumCode는 QUDT 공식값."@ko ;
  qudt:unit unit:SEC ; qudt:ucumCode "s"^^qudt:UCUMcs .

# 개수(일반) — 세는 대상이 지정되지 않은 경우
koai:unit-count a skos:Concept ; skos:inScheme koai:UnitScheme ;
  skos:prefLabel "개수"@ko ;
  rdfs:comment "차원 없는 개수. QUDT qudt:CountingUnit. ucumCode '{#}'는 QUDT 공식값."@ko ;
  qudt:unit unit:NUM ; qudt:ucumCode "{#}"^^qudt:UCUMcs .

# ── (b) 로컬 조성 — UCUM 주석 문법으로 이 표준이 조성 ─────────────────────────

# 토큰 수 — Parameter.unit 'tokens'
koai:unit-token a skos:Concept ; skos:inScheme koai:UnitScheme ;
  skos:prefLabel "tokens"@ko ;
  skos:broader koai:unit-count ;
  rdfs:comment "원문 표기: 'tokens'(표 6-5 예시). 단위가 아니라 차원 없는 개수이며 세는 대상은 parameterName이 지시한다. ucumCode '{tokens}'는 QUDT 전기가 아니라 UCUM 주석 문법으로 조성한 값이며, UCUM 명세상 주석은 unity와 동등하다."@ko ;
  qudt:unit unit:NUM ; qudt:ucumCode "{tokens}"^^qudt:UCUMcs .

# 점수 — Metric.metricUnit '점수'
koai:unit-score a skos:Concept ; skos:inScheme koai:UnitScheme ;
  skos:prefLabel "점수"@ko ;
  skos:broader koai:unit-count ;
  rdfs:comment "원문 표기: '점수'(표 6-7 예시). 차원 없는 값이며 척도는 metricName·hasFormula가 지시한다. ucumCode '{score}'는 UCUM 주석 문법으로 조성한 값이다."@ko ;
  qudt:unit unit:NUM ; qudt:ucumCode "{score}"^^qudt:UCUMcs .

# ── 미해결 ───────────────────────────────────────────────────────────────────
# Metric.metricUnit '비율'은 0~1 비율과 백분율 중 무엇인지 원문이 확정하지 않는다.
# 위 koai:unit-percent 에 altLabel '비율'로 잠정 결합했으나, 개정 시 표 6-7에서
# 척도를 명시해 unit:PERCENT(백분율)와 unit:UNITLESS(0~1 비율)를 분리해야 한다.
# 참고: QUDT는 unit:UNITLESS 에 ucumCode를 공표하지 않는다(UCUM의 unity는 '1').
```

### C.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서C_TTAK.KO-10.1594_units.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:1d1b88767dcf34dea7d5f026a23b80dc1de446f998915a3505c2ecdf006007bb` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

<!-- hwpx:pagebreak -->
## 부속서 D PROV-O 출처 그래프

**(본 부속서는 표준 내용의 일부임)**

### D.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ④ 출처/계보의 증빙이다.

### D.2 설계

데이터가 누구에 의해 어떤 활동으로 생성·파생됐는지를 PROV-O의 세 축 — 엔티티(데이터·산출물)·활동(생성·처리)·주체(사람·기관) — 과 계보 관계로 형식화한다. 이 부속서는 그 설계를 따른 **예시 인스턴스**이며, 표의 예시 값(기관·데이터세트 이름)은 표준이 특정 대상을 규정하는 것이 아니다. 요소를 참조할 때는 6.2절 각 표 (다)의 IRI를 쓴다.

| PROV-O 구조 | 이 표준에서의 대응 | 예시 (부속서 D) |
|---|---|---|
| 엔티티 (prov:Entity) | 데이터셋·파일 등 산출물 | KoBERT-base, 감성분석 학습 데이터세트 v1, KoBERT-sentiment |
| 활동 (prov:Activity) | 데이터 생성·처리 활동 | 파인튜닝 학습 |
| 주체 (prov:Agent) | 생성자·발행처·지원기관 | 국립군산대학교 AI연구실 |
| 계보 관계 | 위 세 축을 잇는 관계 | 생성(wasGeneratedBy) · 귀속(wasAttributedTo) · 파생(wasDerivedFrom) · 연관(wasAssociatedWith) · 사용(used) |

### D.3 수록본 (병행형 · 정본)

파일 `부속서/부속서D_TTAK.KO-10.1594_prov.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.1594 부속서 D — PROV-O 출처 그래프  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# PROV-O 계보 예시 — TTAK.KO-10.1594 (AI 모델 파생 계보, 출처/계보 L2)
# koai:ModelDerivation(원본→파생)을 PROV-O로 형식화: 학습 활동이 원본 모델·데이터세트를 사용해 파생 모델을 생성.
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix koai: <https://std.tta.or.kr/ns/koai#> .
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dct:  <http://purl.org/dc/terms/> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix ex:   <https://example.org/ai/> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dct:license <https://creativecommons.org/licenses/by/4.0/> .

ex:base-model a prov:Entity, koai:AIModel ;
  dct:title "KoBERT-base" ;
  dct:license <https://spdx.org/licenses/Apache-2.0> .

ex:train-dataset a prov:Entity, dcat:Dataset, koai:TrainingSet ;
  dct:title "감성분석 학습 데이터세트 v1" ;
  dct:issued "2025-10-01"^^xsd:date .

ex:finetuned-model a prov:Entity, koai:AIModel ;
  dct:title "KoBERT-sentiment" ;
  koai:derivativeMethod "Finetune" ;
  prov:wasDerivedFrom ex:base-model ;
  prov:wasGeneratedBy ex:training-activity ;
  prov:wasAttributedTo ex:lab ;
  dct:created "2025-11-15T09:00:00"^^xsd:dateTime .

ex:training-activity a prov:Activity, koai:TrainingProcess ;
  dct:description "파인튜닝 학습" ;
  prov:startedAtTime "2025-11-10T00:00:00"^^xsd:dateTime ;
  prov:endedAtTime   "2025-11-15T09:00:00"^^xsd:dateTime ;
  prov:used ex:base-model, ex:train-dataset ;
  prov:wasAssociatedWith ex:lab .

ex:lab a prov:Agent, prov:Organization ;
  dct:title "국립군산대학교 AI연구실" .
```

### D.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서D_TTAK.KO-10.1594_prov.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:4cc6782b4a4ecc9d8ccb1930b8c701b025e4fd1674745b1c8ec5911682ef0b7e` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

<!-- hwpx:pagebreak -->
## 부속서 E Croissant ML 계층(학습·검증·시험 분할)

**(본 부속서는 표준 내용의 일부임)**

### E.1 규범성

이 부속서가 지정하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ⑤ 운영 시맨틱의 증빙이다.

### E.2 설계

학습·검증·시험 분할과 레코드 구조를 Croissant 1.0의 RecordSet·Field로 형식화한다(별표 10 구성요소 ⑤ 운영 시맨틱). 데이터세트 수준에서 split과 feature/label 역할을 한 번 선언하여 ML 도구가 바로 읽게 한다.

| RecordSet (부속서 E) | 필드 |
|---|---|
| splits | name · url |
| examples | split · feature · label |

### E.3 산출물 명세 (참조형)

Croissant 규격은 MLCommons가 표준 문서와 다른 주기로 개정하고, 이 산출물은 데이터세트 배포 파일을 인용하여 단일 파일로 완결되지 아니하므로 참조형으로 둔다(운영요령 제19조의3제3항, 작성지침 6.6 b).

| 항목 | 기재 |
|---|---|
| 산출물 이름 | Croissant ML 계층(학습·검증·시험 분할) |
| 형식 | JSON-LD (Croissant 1.0) |
| 판·버전 | 1.0.0 |
| 무결성 확인 값 | `sha256:f5cb6951aa7dfdaff8662602958ebbfa552a37fd443f8e60724d620a9b60ceac` |
| 이용조건 | CC BY 4.0 — 파일 최상위 `$comment` 키와 `http://purl.org/dc/terms/license` 키에 표시 |

### E.4 소재

| 구분 | 위치 |
|---|---|
| **협회 보관본 (정본)** | 협회 표준 보관소 · 상정 시 제출본 `부속서/부속서E_TTAK.KO-10.1594_croissant.json`을 보관본으로 등록 |
| 외부 공개본 | `https://github.com/<제안기관-저장소>/TTAK.KO-10.1594-ai-ready/blob/v1.0.0/부속서E_TTAK.KO-10.1594_croissant.json` (예시 URL — 실제 공개 시 확정) |

> 보관본과 외부 공개본의 내용이 다른 경우에는 **보관본에 따른다**(운영요령 제19조의3제6항).

### E.5 구성 파일

| No. | 파일명 | 역할 | 무결성 확인 값 |
|---|---|---|---|
| 1 | `부속서E_TTAK.KO-10.1594_croissant.json` | **진입점** (단일 파일) | `sha256:f5cb6951aa7dfdaff8662602958ebbfa552a37fd443f8e60724d620a9b60ceac` |

단일 파일이므로 일괄 내려받기 경로는 두지 아니한다. 파일이 인용하는 데이터세트 배포 파일(`contentUrl`)은 데이터세트 측 자원이며 이 산출물의 구성 파일이 아니다.

### E.6 인용 어휘

| 어휘명 | 네임스페이스 IRI | 이용조건 | 사용 방식 |
|---|---|---|---|
| Croissant ML Metadata 1.0 | `http://mlcommons.org/croissant/` | Apache 2.0 | IRI로 가리킴 |
| schema.org | `https://schema.org/` | CC BY-SA 3.0 | IRI로 가리킴 |
| DCMI Metadata Terms | `http://purl.org/dc/terms/` | CC BY 4.0 | IRI로 가리킴 |

본문 2절의 인용 표준과 일치한다. 보관본 사본의 전문은 참고로 아래에 둔다(규범은 보관본이다).

```
{
  "$comment": "TTAK.KO-10.1594 부속서 E — Croissant ML 계층(학습·검증·시험 분할) (본 부속서는 표준 내용의 일부임). 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/. 협회 보관본(정본)과 외부 공개본이 다를 경우 보관본에 따른다(운영요령 제19조의3제6항). 근거: 운영요령 제19조의3제7항, 작성지침 6.6.",
  "http://purl.org/dc/terms/license": { "@id": "https://creativecommons.org/licenses/by/4.0/" },
  "@context": {
    "@language": "ko",
    "@vocab": "https://schema.org/",
    "cr": "http://mlcommons.org/croissant/",
    "dct": "http://purl.org/dc/terms/",
    "sc": "https://schema.org/",
    "conformsTo": "dct:conformsTo",
    "data": { "@id": "cr:data", "@type": "@json" },
    "dataType": { "@id": "cr:dataType", "@type": "@vocab" },
    "field": "cr:field",
    "fileObject": "cr:fileObject",
    "fileSet": "cr:fileSet",
    "format": "cr:format",
    "includes": "cr:includes",
    "jsonPath": "cr:jsonPath",
    "key": "cr:key",
    "recordSet": "cr:recordSet",
    "references": "cr:references",
    "source": "cr:source",
    "column": "cr:column"
  },
  "@type": "sc:Dataset",
  "conformsTo": "http://mlcommons.org/croissant/1.0",
  "dct:conformsTo": "TTAK.KO-10.1594",
  "name": "example_ai_training_dataset",
  "description": "TTAK.KO-10.1594의 학습 데이터세트(TrainingSet/ValidationSet/TestSet)를 Croissant로 표현한 운영 시맨틱(L3) 예시. 데이터세트 수준에서 split과 feature/label 역할을 1회 선언한다.",
  "license": "https://spdx.org/licenses/CC-BY-4.0",
  "url": "https://example.org/ai-model/dataset",
  "version": "1.0.0",
  "citeAs": "TTAK.KO-10.1594, AI 모델의 학습 데이터세트 관리와 상호운용성 지원을 위한 메타데이터",
  "distribution": [
    {
      "@type": "cr:FileObject",
      "@id": "data.parquet",
      "name": "data.parquet",
      "contentUrl": "https://example.org/ai-model/data.parquet",
      "encodingFormat": "application/x-parquet",
      "sha256": "0000000000000000000000000000000000000000000000000000000000000000"
    }
  ],
  "recordSet": [
    {
      "@type": "cr:RecordSet",
      "@id": "splits",
      "name": "splits",
      "description": "koai:TrainingSet/ValidationSet/TestSet ↔ Croissant split",
      "dataType": "cr:Split",
      "key": { "@id": "splits/name" },
      "field": [
        { "@type": "cr:Field", "@id": "splits/name", "name": "name", "dataType": "sc:Text" },
        { "@type": "cr:Field", "@id": "splits/url",  "name": "url",  "dataType": "sc:URL" }
      ],
      "data": [
        { "splits/name": "train",      "splits/url": "cr:TrainingSplit" },
        { "splits/name": "validation", "splits/url": "cr:ValidationSplit" },
        { "splits/name": "test",       "splits/url": "cr:TestSplit" }
      ]
    },
    {
      "@type": "cr:RecordSet",
      "@id": "examples",
      "name": "examples",
      "description": "각 레코드의 feature/label 역할과 소속 split을 선언.",
      "field": [
        {
          "@type": "cr:Field", "@id": "examples/split", "name": "split",
          "description": "이 레코드가 속한 split(train/validation/test)",
          "dataType": "sc:Text",
          "references": { "field": { "@id": "splits/name" } },
          "source": { "fileObject": { "@id": "data.parquet" }, "extract": { "column": "split" } }
        },
        {
          "@type": "cr:Field", "@id": "examples/feature", "name": "feature",
          "description": "입력 특성(feature) — AI 모델 입력",
          "dataType": "sc:Text",
          "source": { "fileObject": { "@id": "data.parquet" }, "extract": { "column": "text" } }
        },
        {
          "@type": "cr:Field", "@id": "examples/label", "name": "label",
          "description": "레이블(label) — 지도학습 정답",
          "dataType": "sc:Integer",
          "source": { "fileObject": { "@id": "data.parquet" }, "extract": { "column": "label" } }
        }
      ]
    }
  ]
}
```

<!-- hwpx:pagebreak -->
## 부속서 F DQV 품질 측도

**(본 부속서는 표준 내용의 일부임)**

### F.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ⑥ 품질 측도의 증빙이다.

### F.2 설계

품질을 `dqv:QualityMeasurement`로 형식화하고, 각 측정을 품질 차원(ISO/IEC 5259-2 정렬)에 연결한다. 차원은 이름과 번호로 가리키기만 하고 정의문을 옮겨 적지 아니한다. 예시 측정값은 부속서의 예시 데이터세트 측정치이며 표준이 특정 수치를 규정하지 않는다.

| 품질 차원 (isMeasurementOf) | 예시 측정값 (부속서 F) | 설명 |
|---|---|---|
| syntacticAccuracyRate | 0.992 | 레이블 정확도(참값 대비) |
| completenessRate | 0.998 | 필수 특성·레이블 결측 비율의 역수 |
| diversityScore | 0.8 | 대상 도메인 분포 대비 대표성 |

### F.3 수록본 (병행형 · 정본)

파일 `부속서/부속서F_TTAK.KO-10.1594_quality.ttl`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
# ============================================================================
# TTAK.KO-10.1594 부속서 F — DQV 품질 측도  (본 부속서는 표준 내용의 일부임)
# 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
# 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다. 둘이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).
# 이용조건 표시 근거: 운영요령 제19조의3제7항 · 작성지침 6.6
# ============================================================================
# DQV 품질 프로파일 — TTAK.KO-10.1594 (AI 모델 학습 데이터세트, 품질 L3)
# 현재 품질=1(Metric은 '모델 성능지표'이고 데이터세트 자체 품질 부재). 데이터세트 품질을 ISO/IEC 5259-2로 신설.
@prefix dqv:     <http://www.w3.org/ns/dqv#> .
@prefix dcat:    <http://www.w3.org/ns/dcat#> .
@prefix dct:     <http://purl.org/dc/terms/> .
@prefix xsd:     <http://www.w3.org/2001/XMLSchema#> .
@prefix iso5259: <https://std.tta.or.kr/ns/iso5259-2#> .
@prefix ex:      <https://example.org/ai/> .

# 이 파일(문서) 자체의 이용조건 — 기계가 읽을 수 있도록 트리플로도 둔다.
<> dct:license <https://creativecommons.org/licenses/by/4.0/> .

ex:train-dataset a dcat:Dataset ;
  dct:title "감성분석 학습 데이터세트 v1" ;
  dct:conformsTo "TTAK.KO-10.1594" ;
  dqv:hasQualityMeasurement ex:q-accuracy, ex:q-completeness, ex:q-representativeness .

ex:q-accuracy a dqv:QualityMeasurement ;
  dqv:isMeasurementOf iso5259:syntacticAccuracyRate ;
  dqv:computedOn ex:train-dataset ; dqv:value "0.992"^^xsd:double ;
  dct:description "레이블 정확도(참값 대비)" .

ex:q-completeness a dqv:QualityMeasurement ;
  dqv:isMeasurementOf iso5259:completenessRate ;
  dqv:computedOn ex:train-dataset ; dqv:value "0.998"^^xsd:double ;
  dct:description "필수 특성·레이블 결측 비율의 역수" .

ex:q-representativeness a dqv:QualityMeasurement ;
  dqv:isMeasurementOf iso5259:diversityScore ;
  dqv:inDimension iso5259:representativeness ;
  dqv:computedOn ex:train-dataset ; dqv:value "0.80"^^xsd:double ;
  dct:description "대상 도메인 분포 대비 대표성" .
```

### F.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서F_TTAK.KO-10.1594_quality.ttl` |
| 형식 | Turtle |
| 무결성 확인 값 | `sha256:71d35f22610bae6b371ac3fcc136f41c3e80705e237f2f8d8f7b0abf69cd54e8` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

<!-- hwpx:pagebreak -->
## 부속서 G ODRL 이용정책

**(본 부속서는 표준 내용의 일부임)**

### G.1 규범성

이 부속서가 수록하는 기계가독 산출물은 본 표준의 규범 내용이다. 이 산출물에 적합하지 아니한 데이터·구현은 본 표준에 적합하다고 할 수 없다. 이 산출물은 별표 10 구성요소 ⑦ 접근/사용 제약의 증빙이다.

### G.2 설계

이 표준을 따라 쌓이는 **데이터**의 이용조건을 ODRL 2.2 정책으로 형식화한다(별표 10 구성요소 ⑦). 허가(permission)·금지(prohibition)·의무(duty)의 세 규칙으로 나누고, 이용 목적은 DUO 식별자로 적어 기계가 대조하게 한다. 산출물 파일 자체의 이용조건(7.1)과는 별개다.

| 유형 | 행위(action) | 적용 목적·조건 | 의무(duty) |
|---|---|---|---|
| 허가 | 이용·복제·배포·수정 | 조건 없음(전체 적용) | 출처 표시 |
| 금지 | 집계 | 비상업적 이용만(NCU) — gated 배포 시 적용 [DUO_0000046] | — |

### G.3 수록본 (병행형 · 정본)

파일 `부속서/부속서G_TTAK.KO-10.1594_policy.jsonld`과 같은 내용이다. 수록본과 제공 파일이 다를 경우 수록본에 따른다(운영요령 제19조의3제2항).

```
{
  "$comment": "TTAK.KO-10.1594 부속서 G — ODRL 이용정책 (본 부속서는 표준 내용의 일부임). 이용조건(라이선스): CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/. 정본은 표준 부속서 수록본이며 이 파일은 기계 처리용 제공본이다(운영요령 제19조의3제2항). 근거: 운영요령 제19조의3제7항, 작성지침 6.6.",
  "http://purl.org/dc/terms/license": { "@id": "https://creativecommons.org/licenses/by/4.0/" },
  "@context": [
    "http://www.w3.org/ns/odrl.jsonld",
    { "duo": "http://purl.obolibrary.org/obo/", "dct": "http://purl.org/dc/terms/" }
  ],
  "@type": "Offer",
  "uid": "https://std.tta.or.kr/policy/1594/model-offer",
  "dct:conformsTo": "TTAK.KO-10.1594",
  "dct:description": "AI 모델 이용정책 예시(접근/제약 L3). dct:license(SPDX)에 더해 접근수준(public/gated/private)과 이용조건을 ODRL로 형식화.",
  "profile": "https://std.tta.or.kr/profile/ai-dataset",
  "permission": [
    {
      "target": "https://example.org/ai/model/kobert-sentiment",
      "assigner": "https://example.org/lab",
      "action": [ "use", "reproduce", "distribute", "modify" ],
      "duty": [
        { "action": "attribute",
          "constraint": [ { "leftOperand": "source", "operator": "eq",
                            "rightOperand": "https://spdx.org/licenses/Apache-2.0" } ] }
      ]
    }
  ],
  "prohibition": [
    {
      "target": "https://example.org/ai/model/kobert-sentiment",
      "action": [ "aggregate" ],
      "constraint": [
        { "leftOperand": "purpose", "operator": "eq",
          "rightOperand": { "@id": "duo:DUO_0000046" },
          "rdfs:comment": "비상업적 이용만(NCU) — gated 배포 시 적용" }
      ]
    }
  ],
  "_meta": {
    "license": "Apache-2.0 (permissive)",
    "accessLevel": "koai:AccessService = public | gated | private",
    "note": "허용형 라이선스라 permission 중심. gated/private는 recipient·purpose 제약으로 표현. DUO_0000046=non-commercial use only."
  }
}
```

### G.4 제공 파일

| 항목 | 기재 |
|---|---|
| 파일 | `부속서/부속서G_TTAK.KO-10.1594_policy.jsonld` |
| 형식 | JSON-LD |
| 무결성 확인 값 | `sha256:8b62ab8e6636ce62a8e6bde3637d89dcc559aa5d453dccc85f2222acb893dca7` |
| 이용조건 | CC BY 4.0 — 파일 머리말에 표시 |
| 정본 | 이 부속서의 수록본 |

<!-- hwpx:pagebreak -->
## 부록 Ⅰ 메타데이터 어휘에 대한 RDF 표현

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

### Ⅰ.1 AI모델, 데이터세트, 프로세스에 대한 RDF 표현 예

RDF Turtle 예시는 koai:AIModel클래스의 인스턴스인 koai:1e9ea456...에 대한 메타데이터를 구조적으로 표현한 것이다. 해당 인스턴스는 "gpt-3.5-turbo"라는 모델 식별자와 "ChatGPT"라는 이름을 가지며, Transformer 아키텍처와 PyTorch 프레임워크를 기반으로 개발되었음을 명시한다. 주요 속성으로는 모델 구조(modelArchitecture), 구현 프레임워크(framework), 버전(version), 공개일(dct:issued) 등을 포함한다. 또한, koai:AIModel인스턴스는 다양한 관련 클래스와 연결되어 있으며, 수행 가능한 작업(koai:hasTask), 모델 카드(koai:hasModelCard), 학습 과정(koai:hasTrainingProcess), 실행 환경(koai:hasExecutionEnvironment), 구성 파일(koai:hasFile) 및 파생 관계(koai:hasDerivativeRelation)등과 연계될 수 있음을 보인다. 예시를 통해 본 표준에서 정의한 어휘 기반의 스키마가 AI 모델의 기술적 특성을 명확히 기술할 뿐 아니라, 연관된 데이터, 프로세스 정보 및 데이터시리즈 등도 함께 기술할 수 있도록 설계되어 있음을 확인할 수 있다.

**<표 I.1-20> 메타데이터에 대한 RDF 표현 일부 예**

```
@prefix rdf:<http://www.w3.org/1999/02/22-rdf-syntax-ns#>.
@prefix rdfs:<http://www.w3.org/2000/01/rdf-schema#>.
@prefix xsd:<http://www.w3.org/2001/XMLSchema#>.
@prefix dct:<http://purl.org/dc/terms/>.
@prefix dcat:<http://www.w3.org/ns/dcat#>.
@prefix skos:<http://www.w3.org/2004/02/skos/core#>.
@prefix schema:<https://schema.org/>.
@prefix koai:<https://knowledgemap.kr/koai/model#>.

# --- SKOS Concept Scheme & Concepts ---
koai:TaskConceptScheme a skos:ConceptScheme; dct:title "AI Model Task Categories"@en.
koai:TextGeneration a skos:Concept skos:inScheme koai:TaskConceptScheme
skos:prefLabel "Text Generation"@en.

# --- Instances ---
### AI Model ###
koai:1e9ea456-c9e3-4903-915d-5d21b3d8d57b a koai:AIModel;
rdfs:label "AIModel instance for gpt-3.5-turbo";
koai:identifer "gpt-3.5-turbo"; koai:modelName "ChatGPT";
dct:description "GPT-3.5-turbo는 OpenAI가 개발한 대규모 언어 모델입니다.";
koai:modelArchitecture "Decoder-only Transformer"; koai:framework "PyTorch";
schema:softwareVersion "3.5"; dct:issued "2024-11-01T00:00:00Z"^^xsd:dateTime;
dcat:landingPage <https://openai.com/chatgpt>;
koai:hasTask koai:5a3c2b8e-8e31-4a7b-9f0e-7c1d3f4a2b1c ;
koai:hasModelCard koai:9f0e7c1d-3f4a-4b2b-8e31-5a3c2b8e8e31;
dcat:accessService koai:7c1d3f4a-2b1c-4b2b-9f0e-8e315a3c2b8e ;
koai:hasExecutionEnvironment koai:a1b2c3d4-e5f6-7890-1234-567890abcdef ;
koai:hasFile koai:File_config, koai:File_weights;
koai:hasTrainingProcess koai:3f4a2b1c-8e31-4a7b-9f0e-7c1d5a3c2b8e ;
koai:hasDerivativeRelation koai:2b1c8e31-4a7b-4b2b-9f0e-7c1d3f5a3c2b .

### Task ###
koai:5a3c2b8e-8e31-4a7b-9f0e-7c1d3f4a2b1c a koai:Task;
rdfs:label "Task instance for Text Generation";
koai:taskName "Text Generation";
koai:taskCategory koai:TextGeneration

### Access Service ###
koai:7c1d3f4a-2b1c-4b2b-9f0e-8e315a3c2b8e a koai:AccessService;
koai:isGated "true"^^xsd:boolean.

### Execution Environment ###
koai:a1b2c3d4-e5f6-7890-1234-567890abcdef a koai:ExecutionEnvironment;
schema:softwareRequirements "transformers".

### Files ###
koai:File_config a koai:ModelFile;
koai:fileName "config.json".
koai:File_weights a koai:ModelFile;
koai:fileName "pytorch_model.bin".

### Training & Datasets ###
koai:3f4a2b1c-8e31-4a7b-9f0e-7c1d5a3c2b8e a koai:TrainingProcess;
rdfs:label "Pre-training process for GPT-3.5";
koai:trainingData koai:8e315a3c-2b1c-4b2b-9f0e-7c1d3f4a2b1c .
koai:DatasetSeries_abc a dcat:DatasetSeries;
dct:title "WebText Dataset Series".
koai:8e315a3c-2b1c-4b2b-9f0e-7c1d3f4a2b1c a koai:Dataset;
rdfs:label "WebText v1.1";
koai:datasetVersion "1.1";
dct:isPartOf koai:DatasetSeries_abc.

### Model Derivation ###
koai:2b1c8e31-4a7b-4b2b-9f0e-7c1d3f5a3c2b a koai:ModelDerivation;
koai:derivativeMethod "Fine-tuning";
koai:derivativeModel koai:b5c8d9ef-1234-5678-90ab-cdef12345678
koai:b5c8d9ef-1234-5678-90ab-cdef12345678 a koai:AIModel;
rdfs:label "Finetuned model for toxicity detection";
koai:modelName "ChatGPT-Toxicity-Filter".
```

<!-- hwpx:pagebreak -->
## 부록 Ⅱ 참조구현 안내 [개정 추가]

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

이 표준의 부속서 B의 SHACL 형상으로 데이터 인스턴스를 검증하는 스크립트를 다음 위치에 공개한다.

| 항목 | 기재 |
|---|---|
| 위치 | `https://github.com/<제안기관-저장소>/TTAK.KO-10.1594-ai-ready/tree/main/tools` (예시 URL — 실제 공개 시 확정) |
| 언어·런타임 | Python 3.11 · pySHACL |
| 라이선스 | MIT |

**참조구현은 표준의 일부가 아니며, 협회는 그 내용에 대하여 보증하지 아니한다**(운영요령 제19조의3제8항). 참조구현의 동작이 부속서와 다를 경우 부속서에 따른다.

<!-- hwpx:pagebreak -->
## 부록 Ⅲ 원 표준 대비 교정 사항 [개정 추가]

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

원 표준의 현행 진단에서 확인된 정합성 결함(4건 — 규범 @context 부재(신태틱 1등급 원인), 지표 단위 미결합, 하이퍼파라미터 열거값 불일치, 표 표제 오기 등 4건)을 이 개정에서 본문·부속서로 교정했다. 교정 결과는 자가점검표 2부에 적었다.

요소 정의표를 원 표준 3절·6.2절(<표 6-1>~<표 6-19>)과 대조하여 다음을 바로잡았다.

| 구분 | 종전 초안 | 교정 |
|---|---|---|
| 요소 범위 | 원 표준 속성 162행 가운데 일부(요소 45개·객체 8개)만 규정하면서 "50개 전체"로 기재. Document·EthicalConsideration·Usage·ModelProcess 계열·ExecutionEnvironment·AccessService·ModelFile·ModelCard·Configuration의 속성과 AIModel·Dataset의 속성 다수가 빠짐 | 162행을 모두 대응시켜 객체 24개·요소 139개로 규정(6.2.1~6.2.19 각 표 (가)의 '원 표준 근거'). 본문에서만 서술한 `hasFile`·`hasConfiguration`·`accessService`도 요소로 둠 |
| 필수 여부 | `framework`·`softwareVersion`·`releaseDate`·`organization`·`hasTrainingProcess`·`preferredDirection`(원 표준 M)을 선택으로, `defaultValue`(R)를 선택으로 기재. `metricType`(M) 누락 | 원 표준의 M/R/O를 객체별로 옮김 |
| `TrainingSet`·`ValidationSet`·`TestSet` | AIModel의 필수 속성(IRI)으로 기재 | 원 표준 6.2.3 본문대로 `Dataset`의 하위 객체로 둠(부속서 D의 `koai:TrainingSet` 쓰임과 일치). 데이터세트와 분할의 관계는 `isSplitOf`, 프로세스와의 관계는 `trainingData` 등으로 적음 |
| 실재하지 않는 외부 용어 | 원 표준 표기를 따르거나 종전 초안이 `dcat:accessRights`(DCAT에 없음)를 씀 | 원 표준 표기 23건(`dct:releaseDate`·`dct:metricDescription`·`dct:document*` 8건·`foaf:documentURL`·`dct:training/validation/evaluation*` 9건·`dcat:prevVersion`·`dcat:nextVersion`·`schema:howToUse`)을 같은 뜻의 실재 용어(`dct:issued`·`dct:title`·`dct:abstract`·`prov:startedAtTime`·`dcat:previousVersion`·`schema:url` 등)로 매핑하고, 대응 용어가 없는 `nextVersion`·`howToUse`는 자체 정의. `accessRights`는 `dct:accessRights`로. 원 표기는 6.2절 각 표 (다)의 비고에 남김 |
| @context 결함 | 접두어 `unit`(QUDT 단위)과 요소 키 `unit`이 같은 JSON 키여서 접두어가 덮여 `unit:PERCENT` 등이 IRI로 풀리지 않음. `taskCategory`·단위를 `"@type": "@vocab"`으로 두어 값이 상대 IRI로 풀림 | 단위 접두어를 두지 않고 데이터에는 전체 IRI를 적도록 함. IRI 값은 `"@type": "@id"`로 |
| 단위 | `modelSize`에 원 표준에 없는 단위 MB를 기재. 4.5 단위 표의 행이 잘려 있음 | `modelSize`·`datasetSize`는 원 표준대로 단위 미지정. 단위 표를 6.4로 다시 씀. `fileSize`는 원 표준대로 byte |
| 단위 목록 | `unit`·`metricUnit`을 QUDT IRI 3~4개로 닫음 | 원 표준이 '등'으로 연 목록이므로 QUDT 단위 IRI이면 허용(sh:pattern) |

원 표준 내부의 불일치 — 이 개정에서 다음과 같이 처리했다.

| 원 표준 | 처리 |
|---|---|
| <표 6-3>이 `datasetVersion`을 두 번 정의(#16 O '버전 번호', #27 M '버전 문자열') | 하나로 묶고 #27의 필수를 따름 |
| <표 6-15> ExecutionEnvironment가 <표 6-14> EvaluationProcess의 행을 그대로 반복 | 행을 평가 프로세스 요소에 대응시키되 실행 환경 형상에는 적용하지 않음(6.5). 실행 환경 고유 속성은 정의되지 않은 채로 남음 |
| <표 6-1>에 `workExample`이 두 번(#24 koai, #28 schema) | 서로 다른 속성이므로 둘 다 두고 #28의 직렬화 키를 `workExampleUrl`로 구분 |
| 부록 Ⅰ 예의 파생 방식 'Fine-tuning' | 6.3 허용값의 Finetune에 해당 |
| 원 표준의 koai 네임스페이스 `https://knowledgemap.kr/koai/model#`(부록 Ⅰ) | 이 개정은 TTA 네임스페이스 `https://std.tta.or.kr/ns/koai#`를 씀 |

> **[개정 대체]** 원 표준의 부록 Ⅱ-1~Ⅱ-6은 AI-Ready 개정으로 자유 작성 부록 Ⅱ·Ⅲ이 그 자리에 들어서므로 부록 Ⅳ-1~Ⅳ-6으로 번호를 바꾼다(내용은 원 표준과 같다).

<!-- hwpx:pagebreak -->
## 부록 Ⅳ-1 지식재산권 확약서 정보

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

아래에 기재된 지식재산권 확약서 이외에도 본 표준이 발간된 후 접수된 확약서가 있을 수 있으니, TTA 웹사이트에서 확인하시기 바랍니다. 단, 준용 표준인 경우 해당 표준화 기구 및 단체의 웹사이트에서 이를 확인해야 합니다.

해당 사항 없음.

<!-- hwpx:pagebreak -->
## 부록 Ⅳ-2 시험인증 관련 사항

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

해당 사항 없음.

<!-- hwpx:pagebreak -->
## 부록 Ⅳ-3 본 표준의 연계(family) 표준

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

해당 사항 없음.

<!-- hwpx:pagebreak -->
## 부록 Ⅳ-4 참고 문헌

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

아래 기재된 참고 문헌의 발간일이 기재된 경우, 해당 표준(문서)의 해당 버전에 대해서만 유효하며, 연도를 표시하지 않은 경우에는 해당 표준(권고)의 최신 버전을 따른다.

[1] Huggingface, https://huggingface.co/

[2] DCAT(Data Catalog Vocabulary (DCAT) - Version 3), W3Chttps://www.w3.org/TR/vocab-dcat-3/

[3] SKOS(Simple Knowledge Organization System), https://www.w3.org/2004/02/skos/

[4] Mitchell, Margaret, Simone Wu, Andrew Zaldivar, Parker Barnes, Lucy Vasserman, Ben Hutchinson, Elena Spitzer, Inioluwa Deborah Raji, and Timnit Gebru. "Model cards for model reporting." In Proceedings of the conference on fairness, accountability, and transparency, pp. 220-229. 2019.

[5] Anna, S. M. E. K. H. O. V. "Implementing the OECD AI Principles:-Challenges and Best Practices." (2022).

[6] Pedregosa, F., G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, O. Grisel, M. Blondel, P. Prettenhofer, R. Weiss, and V. Dubourg. "Scikit-learn: machine learning in python, journal of machine learning research. vol 12 (Oct)." (2011): 2825-2830.

> **[개정 대체]** [2] DCAT와 [3] SKOS는 요소 의미가 규범적으로 의존하므로 2절 인용 표준(Data Catalog Vocabulary (DCAT) 3 · SKOS Simple Knowledge Organization System)으로 올린다.

<!-- hwpx:pagebreak -->
## 부록 Ⅳ-5 영문표준 해설서

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

해당 사항 없음.

<!-- hwpx:pagebreak -->
## 부록 Ⅳ-6 표준의 이력

(본 부록은 표준을 보충하기 위한 내용으로 표준의 일부는 아님)

| 판수 | 채택일 | 표준번호 | 내용 | 담당 위원회 |
|---|---|---|---|---|
| 제1판 | 2025.12.05 | 제정<br>TTAK.KO-10.1594 | - | 메타데이터<br>프로젝트그룹<br>(PG606) |
