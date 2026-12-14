[English](./README.md) | **한국어**

# 생성형 AI 패키지 의존성 네트워크 분석

## 프로젝트 개요

- 기간: **2026.03–2026.06**
- 유형: **팀 프로젝트**
- 주제: 생성형 AI Python 패키지 의존성 네트워크 분석

생성형 AI 생태계에서 사용되는 Python 패키지들이 서로 어떻게 의존하는지 분석한 프로젝트입니다. PyPI 메타데이터, 버전 스냅샷, 의존성 엣지, 대표적인 소스 코드 구조 레코드를 결합해 중심 패키지, 의존성 커뮤니티, 구조적으로 유사한 대안을 살펴봤습니다.

## 30초 요약

| 질문 | 이 저장소에서 확인할 수 있는 근거 |
|---|---|
| 무엇을 분석했나? | 패키지 50개와 고정된 스냅샷 5개, 의존성 엣지 4,509건 |
| 무엇을 실행할 수 있나? | 공개 CSV 6개를 입력으로 사용하는 [결과 분석 Notebook](./notebooks/01_public_results_analysis.ipynb) |
| 어디까지 검증했나? | 공개 결과물을 이용한 Notebook의 깨끗한 전체 실행 |
| 무엇을 재현하지 못하나? | 원본 수집·정제, 전체 코드 구조 파싱, 과거 팀 발표 파이프라인 |
| 개인 기여 | 공개 기록에 아직 구체적으로 확인되지 않아 팀 프로젝트 결과로만 표기 |

[데이터 사전](./data/README.ko.md)에 공개 테이블의 의미를 정리했습니다. 행 수는 이 스냅샷의 범위이며 패키지 사용량이나 다운로드 수를 뜻하지 않습니다.

## 문제 정의

다음 네 가지 질문을 살펴봤습니다.

- 널리 알려진 생성형 AI 패키지가 의존성 네트워크에서도 구조적으로 중심에 있는가?
- 2022년부터 2026년까지 중요도가 높아진 기반 의존성은 무엇인가?
- 시간에 따라 상대적 중심성이 낮아진 패키지는 무엇인가?
- 같은 생태계에서 구조적으로 유사한 대안 패키지를 찾을 수 있는가?

## 데이터 출처

- 출처: [PyPI (Python Package Index)](https://pypi.org/)
- 수집 항목: 프로젝트 메타데이터, 릴리스 이력, 의존성 선언
- 구조 데이터: PyPI에서 제공되는 일부 패키지 배포 파일의 파일·import·symbol 구조
- 공개 스냅샷 기준일: **2026-06-16**

프로젝트 문서에는 공식 PyPI 메타데이터 API를 사용한 수집 과정이 설명되어 있으며, 공개 테이블에는 PyPI 프로젝트 URL과 메타데이터 필드가 포함되어 있습니다. 다만 원본 수집·정제 코드는 공개되어 있지 않아 정확한 엔드포인트 호출 순서와 전체 수집 파이프라인을 이 폴더만으로 재현할 수는 없습니다. 공개 결과 분석 Notebook은 네트워크 요청을 하지 않습니다. 다운로드 수나 실제 패키지 사용량 통계는 포함하지 않습니다.

## 데이터 범위

- 생성형 AI 관련 Python 패키지 50개
- 5개 범주: LLM API, Framework/Agent, Model Runtime, App/Service, RAG/Vector DB
- 2022년 말부터 2026년 6월 16일까지 5개 시점 스냅샷 (`2026_current`는 실시간 값이 아닌 고정 데이터셋 라벨)
- 의존성 엣지 4,509건
- 로컬 전체 분석 데이터의 10개 선정 패키지 코드 구조 레코드 72,922건
- 공개된 `openai` 패키지 코드 구조 샘플 500행
- 네트워크 분석 결과 1,190행

## 분석 방법

- PyPI 메타데이터 수집
- 의존성 엣지 파싱
- 스냅샷 기반 버전 비교
- Degree 및 PageRank 중심성 분석
- 커뮤니티 탐지와 공유 의존성 유사도 분석
- 대표적인 import 및 symbol 구조 추출

## 주요 결과물

- 패키지 프로필 50행
- 패키지별·스냅샷별 버전 250행
- 출발·도착 패키지 의존성 엣지 4,509행
- 공개 `openai` 코드 구조 샘플 500행
- 중심성, 커뮤니티, 대안 패키지 분석 결과 1,190행

## 저장소 공개 상태

| 항목 | 현재 공개 상태 |
|---|---|
| 위치 | 독립 `genai-package-dependency-network` 저장소 |
| 독립 저장소 | 공개됨 |
| 정제 CSV 및 지표 파일 | `data/`에 공개 |
| 문서 | `docs/`와 이 README에 공개 |
| 수집·정제 소스 코드 | 없음 |
| 공개 결과 분석 코드 | [`notebooks/01_public_results_analysis.ipynb`](./notebooks/01_public_results_analysis.ipynb) |
| Notebook 상태 | `PORTFOLIO_REFACTORED_VERSION` |
| 프로젝트 유형 | 팀 프로젝트 |

사용자는 2026-07-29에 검토된 프로젝트 코드 공개를 승인했습니다. 공개
Notebook은 검토한 팀 분석 흐름을 바탕으로 이미 공개된 데이터만 사용하도록 새로
정리한 버전입니다. 당시 제출·발표·최종 팀 Notebook과 동일한 파일이 아닙니다.
원본 데이터, 수집 작업 공간, 패키지 아카이브, 대용량 로컬 테이블, 비공개 발표
덱·PDF, 제안서, 피드백 문서는 계속 제외합니다. 기존에 공개된 일반 텍스트 발표
스크립트는 `docs/`에 유지합니다.

## 재현성

`PORTFOLIO_REFACTORED_VERSION` · `PUBLIC_OUTPUTS_CLEAN_RUN_VERIFIED` · `FULL_COLLECTION_PIPELINE_NOT_PUBLIC`

공개 Notebook은 `data/`에 이미 포함된 CSV 6개로 깨끗한 전체 실행을
완료했으며, 스키마 검사, 범위 요약, 의존성 그래프 구성, 공개된 중심성·구조적
유사도 결과의 일부 시각화를 재현합니다. 원본 수집·정제, 전체 코드 구조 파싱,
당시 발표 파이프라인은 포함하지 않으므로 프로젝트 전체를 처음부터 끝까지
재생성할 수는 없습니다.

## 공개 파일

```text
data/
  README.md
  README.ko.md
  project_summary_metrics.csv
  project_metrics.json
  final_data_01_package_profile.csv
  final_data_02_snapshot_versions.csv
  final_data_03_dependency_edges.csv
  final_data_04_code_structure_sample.csv  # openai 패키지 500행
  final_data_05_model_analysis_results.csv

docs/
  master_data_usage_guide.md
  presentation_script.md

notebooks/
  01_public_results_analysis.ipynb

requirements.txt
```

## 로컬 대용량 자료

전체 분석 작업 공간에는 72,922행의 코드 구조 테이블, SQLite 데이터베이스, 내려받은 배포 파일, 비공개 발표 덱·PDF도 있습니다. 이 자료들은 공개 폴더에서 의도적으로 제외했습니다. 기존에 공개된 일반 텍스트 발표 스크립트는 `docs/`에 유지합니다. 공개 CSV 5개와 JSON/CSV 지표 파일만으로도 [데이터 사용 가이드](./docs/master_data_usage_guide.md)의 예시는 확인할 수 있으며, 로컬 데이터베이스나 절대 경로는 필요하지 않습니다.

## 개선 방향

- 소유권·출처 이용조건·공개 권한을 별도로 확인한 뒤에만 수집·정제 코드 공개 검토
- 향후 데이터 갱신 시 수집 시점, parser 버전, edge layer 정의를 함께 기록
- 네트워크 범례에 색상 칩을 표시하고 그래프·범례·발표 자료의 노드 및 엣지 색상 규칙 통일
- 노드 색상이 패키지 범주를, 엣지가 의존 관계를 의미한다는 설명을 차트에 추가

## 데이터 및 라이선스 참고

공개 전 로컬 절대 경로를 제거했습니다. 코드 구조 샘플의 상대 경로는 원래 수집 작업 공간 내부 파일을 가리키며 레코드 맥락을 위해서만 남겨 두었습니다.

패키지 메타데이터와 구조 레코드는 PyPI에서 제공되는 배포 파일을 바탕으로 합니다. 각 상위 패키지의 라이선스는 해당 패키지에 그대로 귀속되며, 이 저장소가 상위 소스 코드에 새로운 라이선스를 부여하지 않습니다. 공개 500행 샘플에는 소스 코드 본문이 아니라 상대 경로와 import 관련 메타데이터만 포함됩니다.

이 폴더에는 프로젝트 단위 `LICENSE`나 `DATA_LICENSE.md`가 없습니다. 일부 패키지는 메타데이터의 라이선스 필드가 불완전하므로 해당 필드를 최종 재배포 허가로 해석해서는 안 됩니다. 재사용 전 관련 상위 라이선스와 저작자 표시 조건을 별도로 확인해야 합니다.

## 링크

- [공개 데이터 파일](./data/)
- [공개 데이터 사전](./data/README.ko.md)
- [공개 결과 분석 Notebook](./notebooks/01_public_results_analysis.ipynb)
- [공개 데이터 사용 가이드](./docs/master_data_usage_guide.md)
- [발표 스크립트](./docs/presentation_script.md)
- [한국어 프로필로 돌아가기](https://github.com/jun5007/jun5007/blob/main/README.ko.md)
- [한국어 포트폴리오 보기](https://jun5007.github.io/ko/)
