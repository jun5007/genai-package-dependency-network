**English** | [한국어](./README.ko.md)

# Generative AI Package Dependency Network Analysis

[Portfolio / 포트폴리오](https://jun5007.github.io/ko/) · [GitHub profile](https://github.com/jun5007)

**Quick links / 빠른 탐색:** [Overview](#project-overview) · [Methods](#methods) · [My contribution](#my-contribution-and-team-boundary) · [Reproduction](#reproducibility)

## Project Overview

- Period: **2026.03–2026.06**
- Type: **Team Project**
- Topic: Generative AI Python package dependency network analysis

This project examines how Python packages in the generative AI ecosystem depend on one another. It combines PyPI metadata, version snapshots, dependency edges, and representative source-code structure records to describe central packages, dependency communities, and structurally similar alternatives.

## At a Glance

| Question | Evidence in this repository |
|---|---|
| What was analyzed? | 50 packages across five fixed snapshots, including 4,509 dependency-edge records |
| What can a reviewer run? | The [public results-analysis Notebook](./notebooks/01_public_results_analysis.ipynb) against the six published CSV files |
| What was verified? | A full run of the Notebook, and PageRank and degrees recomputed from the public edges, matching in all 5 snapshots |
| What is not reproduced? | The original collection, cleaning, full code-structure parsing, and historical team presentation pipeline |
| Individual contribution | Data collection, analysis-method ideas, code integration, and visualization code and figures; the team presentation was delivered by Yonghyeon Eom |

The [data dictionary](./data/README.md) defines the public tables. Published row counts describe this snapshot, not package adoption or download activity.

## Problem

The project explored four questions:

- Are widely recognized generative AI packages also structurally central in dependency networks?
- Which foundational dependencies became more important from 2022 to 2026?
- Which packages became relatively less central over time?
- Can structurally similar alternatives be identified within the same ecosystem?

## Data Source

- Source platform: [PyPI (Python Package Index)](https://pypi.org/)
- Records: project metadata, release histories, and dependency declarations
- Structural data: selected package distributions available through PyPI, parsed for file, import, and symbol structure
- Public snapshot date: **2026-06-16**

Project documents describe collection through the official PyPI metadata API. The public tables contain PyPI project URLs and metadata fields. The original collection and cleaning code is not public, so the exact endpoint sequence and complete acquisition pipeline cannot be reproduced from this folder alone. The public results-analysis Notebook does not make network requests. The files do not contain download counts or package-usage statistics.

## Data Scope

- 50 generative AI-related Python packages
- 5 categories: LLM API, Framework/Agent, Model Runtime, App/Service, RAG/Vector DB
- 5 time snapshots from the end of 2022 through June 16, 2026 (`2026_current` is a fixed dataset label, not live data)
- 4,509 dependency-edge records
- 72,922 code-structure records for 10 selected packages in the full local analysis dataset
- 500 public `openai` package code-structure sample rows
- 1,190 network-analysis result rows

## Methods

```mermaid
flowchart LR
  subgraph S1["Original team work · code not public"]
    A["PyPI metadata"] --> B["Dependencies and versions"]
    B --> C["Centrality, community, similarity"]
  end
  subgraph S2["Runnable in this repository"]
    D["6 public CSV files"] --> E["Rebuild dependency graphs"]
    D --> F["Plot published metrics"]
  end
  C --> D
```

- PyPI metadata collection
- Dependency-edge parsing
- Snapshot-based version comparison
- Degree and PageRank centrality analysis
- Community detection and shared-dependency similarity
- Representative import and symbol structure extraction

## My Contribution and Team Boundary

- I collected project data and proposed ideas for the dependency-network analysis.
- I combined useful parts of teammates' implementations with my own work into an integrated analysis codebase.
- I produced visualization code and figures for the project.
- Yonghyeon Eom delivered the team presentation. Collection, analysis, and results remain team work; I do not claim to have written every source component alone.

The original integrated collection and analysis code is not in this public repository. The public Notebook is a later, output-focused portfolio refactor, not proof that the historical team pipeline can be rerun end to end.

## Findings

Share of usable seed packages that directly depend on each package. Shares are used because the number of usable packages differs by snapshot.

| Foundation package | End of 2022 (23) | End of 2024 (49) | June 2026 (50) |
|---|---:|---:|---:|
| `pydantic` | 17% | 49% | 54% |
| `typing-extensions` | 17% | 37% | 44% |
| `httpx` | 9% | 27% | 42% |
| `numpy` | 39% | 39% | 34% |
| `requests` | 35% | 27% | 18% |

- Shared foundations such as data validation and HTTP clients are more central than well-known generative AI packages. In June 2026, `pydantic` ranks 1st by PageRank, `openai` 17th, and `transformers` 30th of 265. No other seed package directly depends on `langchain`.
- The share for `httpx` rose while `requests` fell.
- PageRank alone can mislead: `autogen-core` ranks around 10th with a single dependent, `autogen-agentchat`, because a package with few dependencies passes its whole score to them.

Only dependencies leaving the 50 seed packages were collected, so this is not centrality across all of PyPI.

## Key Outputs

- 50 package-profile rows
- 250 package-by-snapshot version rows
- 4,509 source-target dependency-edge rows
- 500 public `openai` code-structure sample rows
- 1,190 centrality, community, and alternative-pair analysis rows

## Repository Status

| Item | Public status |
|---|---|
| Location | Standalone `genai-package-dependency-network` repository |
| Standalone repository | Available |
| Cleaned CSV and metrics files | Public in `data/` |
| Documentation | Public in `docs/` and this README |
| Collection and cleaning source code | Not present |
| Public results-analysis code | [`notebooks/01_public_results_analysis.ipynb`](./notebooks/01_public_results_analysis.ipynb) |
| Notebook status | `PORTFOLIO_REFACTORED_VERSION` |
| Project type | Team Project |

The user approved publication of the reviewed project code on 2026-07-29. The
public Notebook is a newly organized, public-data-only derivative of the
reviewed team analysis flow. It is not the historical submission, presentation,
or final team Notebook. Raw data, collection workspaces, package archives,
large local tables, private presentation decks or PDFs, proposals, and feedback
documents remain excluded. The already-public plain-text presentation script
remains available under `docs/`.

## Reproducibility

`PORTFOLIO_REFACTORED_VERSION` · `PUBLIC_OUTPUTS_CLEAN_RUN_VERIFIED` · `FULL_COLLECTION_PIPELINE_NOT_PUBLIC`

The public Notebook clean-runs against the six CSV files already tracked in
`data/` and reproduces selected schema checks, coverage summaries, dependency
graph construction, and visual inspection of published centrality and
structural-similarity results. The original collection, cleaning, full
code-structure parsing, and historical presentation pipelines are not included,
so the complete project cannot be regenerated end to end.

`python -m unittest discover -s tests` recomputes the published PageRank
(unweighted) and degrees from the public edges and compares them.

## Public Files

```text
data/
  README.md
  README.ko.md
  project_summary_metrics.csv
  project_metrics.json
  final_data_01_package_profile.csv
  final_data_02_snapshot_versions.csv
  final_data_03_dependency_edges.csv
  final_data_04_code_structure_sample.csv  # 500 openai-package rows
  final_data_05_model_analysis_results.csv

docs/
  master_data_usage_guide.md
  presentation_script.md

notebooks/
  01_public_results_analysis.ipynb

requirements.txt
```

## Large Local Artifacts

The full analysis workspace also contains a 72,922-row code-structure table, a SQLite database, downloaded distributions, and private presentation decks or PDFs. They are intentionally excluded from this public folder. The already-public plain-text presentation script remains under `docs/`. The five public CSV files and JSON/CSV metrics support the examples in the [data usage guide](./docs/master_data_usage_guide.md); no local database or absolute path is required.

## Improvement Direction

- Consider publishing collection and cleaning code only after ownership, source terms, and sharing permission are separately confirmed.
- Preserve collection timestamps, parser versions, and edge-layer definitions in any future data refresh.
- Add visible color chips to the network legend and keep node and edge color rules consistent across graphs and presentation materials.
- Add chart captions explaining package-category node colors and dependency edges.

## Data and Licensing Notes

Local absolute paths were removed before public release. Relative paths in the code-structure sample identify files inside the original collection workspace and are retained only as record context.

Package metadata and structural records originate from distributions available through PyPI. Each upstream package retains its own license; this repository does not relicense upstream source code. The public 500-row sample contains relative paths and import-related metadata rather than source-code bodies.

This folder does not contain a project-level `LICENSE` or `DATA_LICENSE.md`. The package metadata license field is incomplete for some upstream packages and must not be treated as definitive redistribution permission. Reuse requires a separate review of upstream terms and attribution requirements.

## Links

- [Public data files](./data/)
- [Public data dictionary](./data/README.md)
- [Public results-analysis Notebook](./notebooks/01_public_results_analysis.ipynb)
- [Public data usage guide](./docs/master_data_usage_guide.md)
- [Presentation script](./docs/presentation_script.md)
- [Back to English Profile](https://github.com/jun5007)
- [View English Portfolio](https://jun5007.github.io/)
