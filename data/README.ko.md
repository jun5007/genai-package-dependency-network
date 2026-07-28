[English](./README.md) | **한국어**

# 공개 데이터 사전

스냅샷 기준일: **2026-06-16**

이 디렉터리에는 PyPI 메타데이터와 일부 패키지 배포 파일의 구조 레코드에서
파생한 검토된 고정 결과물이 있습니다. 원본 PyPI 응답, 내려받은 패키지
아카이브, 소스코드 본문, 전체 로컬 코드 구조표, 실시간 데이터는 포함하지
않습니다.

## 공개 파일

| 파일 | 행 수 | 용도 |
|---|---:|---|
| `final_data_01_package_profile.csv` | 50 | 패키지 범주, PyPI URL, 메타데이터, 최신 버전 맥락 |
| `final_data_02_snapshot_versions.csv` | 250 | 50개 패키지의 고정 스냅샷 5개 |
| `final_data_03_dependency_edges.csv` | 4,509 | runtime 및 optional-extra 의존성 레코드 |
| `final_data_04_code_structure_sample.csv` | 500 | `openai` 패키지 import 전용 샘플 |
| `final_data_05_model_analysis_results.csv` | 1,190 | 공개된 노드 지표와 구조적 후보 쌍 |
| `project_summary_metrics.csv` | 11 | 프로젝트 단위 요약값 |
| `project_metrics.json` | — | 요약 메타데이터와 일부 상위 노드 기록 |

## 주요 스키마 설명

### 패키지 프로필

주요 필드는 `category`, `package`, `package_norm`, `pypi_url`, `summary`,
`license`, `latest_version`, `requires_python`, `collected_at`입니다.
`license` 필드는 비어 있거나 불완전할 수 있으며 최종 재배포 허가를 의미하지
않습니다.

### 스냅샷 버전

`snapshot_label`은 `2022_end`, `2023_end`, `2024_end`, `2025_end`,
`2026_current` 중 하나입니다. `current`는 2026-06-16 기준의 고정된 과거
라벨이며 실시간 데이터를 의미하지 않습니다.

### 의존성 엣지

`source`는 관계를 선언하거나 보유한 패키지이고 `target`은 참조된 의존
패키지입니다. `dependency_layer`는 runtime과 optional-extra 관계를
구분합니다. `weight`는 정제 테이블에 저장된 관계 가중치이며 다운로드 수,
실사용 빈도, 품질 점수가 아닙니다.

### 코드 구조 샘플

공개 샘플은 `openai` 패키지의 import 레코드 500행입니다. `file_path`는
레코드 맥락을 위한 상대경로입니다. 상위 패키지의 소스코드 본문은 포함하지
않습니다.

### 모델 분석 결과

`record_type`은 `node_metric`과 `alternative_pair`를 구분합니다.
`pagerank`, degree, community는 설명적 네트워크 결과입니다. `alt_score`는
선택한 구조적 유사도 요소를 결합한 값이며 예측 성능, 패키지 추천, 두 패키지의
완전한 교체 가능성을 뜻하지 않습니다.

## Notebook 입력 연결

[`notebooks/01_public_results_analysis.ipynb`](../notebooks/01_public_results_analysis.ipynb)은
이 공개 CSV를 직접 읽습니다. ZIP, SQLite, 비공개 테이블, 네트워크 연결이
필요하지 않습니다.

Notebook은 고정 행 수를 검증하고 패키지·스냅샷 범위를 요약하며 공개 의존성
엣지에서 runtime graph를 구성하고 공개된 노드·후보 쌍 결과를 확인합니다.

## 제외한 자료

- 원본 PyPI API 응답
- 내려받은 wheel 및 소스 배포 파일
- `team_share_bundle.zip`
- 72,922행 전체 코드 구조표
- SQLite 데이터베이스
- 생성된 그림과 중간 CSV
- 비공개 팀 발표 덱·PDF, 제안서, 피드백 파일

`docs/`에 이미 공개된 일반 텍스트 발표 스크립트는 유지하며, 비공개 덱이나
PDF에 포함되지 않습니다.

각 상위 패키지의 라이선스는 해당 패키지에 귀속됩니다. 이 저장소는 상위 패키지
내용에 새로운 라이선스를 부여하지 않습니다. 재사용 전에 상위 이용조건과
저작자 표시 요건을 별도로 검토해야 합니다.

---

[한국어 프로젝트 README로 돌아가기](../README.ko.md)
