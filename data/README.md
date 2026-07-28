**English** | [한국어](./README.ko.md)

# Public Data Dictionary

Snapshot cutoff: **2026-06-16**

This directory contains reviewed, fixed project outputs derived from PyPI
metadata and selected package-distribution structure records. It does not
contain raw PyPI responses, downloaded package archives, source-code bodies,
the full local code-structure table, or a live data feed.

## Public files

| File | Rows | Purpose |
|---|---:|---|
| `final_data_01_package_profile.csv` | 50 | Package category, PyPI URL, metadata, latest-version context |
| `final_data_02_snapshot_versions.csv` | 250 | 50 packages across 5 fixed snapshots |
| `final_data_03_dependency_edges.csv` | 4,509 | Runtime and optional-extra dependency records |
| `final_data_04_code_structure_sample.csv` | 500 | Import-only sample rows for the `openai` package |
| `final_data_05_model_analysis_results.csv` | 1,190 | Published node metrics and structural candidate pairs |
| `project_summary_metrics.csv` | 11 | Project-level summary values |
| `project_metrics.json` | — | Summary metadata and selected top-node records |

## Key schema notes

### Package profile

Important fields include `category`, `package`, `package_norm`, `pypi_url`,
`summary`, `license`, `latest_version`, `requires_python`, and `collected_at`.
The `license` field can be missing or incomplete and is not definitive
redistribution permission.

### Snapshot versions

`snapshot_label` is one of `2022_end`, `2023_end`, `2024_end`, `2025_end`, or
`2026_current`. The word `current` is a fixed historical label for the
2026-06-16 snapshot, not live data.

### Dependency edges

`source` is the package declaring or carrying the relationship and `target` is
the referenced dependency. `dependency_layer` distinguishes runtime and
optional-extra relationships. `weight` is the stored relationship weight in
the processed table; it is not a download count, usage frequency, or quality
score.

### Code-structure sample

The public sample contains 500 import records for the `openai` package.
`file_path` is a relative record-context path. The sample contains
import-related structural metadata, not upstream source-code bodies.

### Model analysis results

`record_type` separates `node_metric` rows from `alternative_pair` rows.
`pagerank`, degree, and community fields are descriptive network outputs.
`alt_score` combines selected structural-similarity components. It is not
predictive performance, a package recommendation, or proof that two packages
are interchangeable.

## Notebook mapping

[`notebooks/01_public_results_analysis.ipynb`](../notebooks/01_public_results_analysis.ipynb)
reads these public CSV files directly. It does not require a ZIP, SQLite
database, private table, or network connection.

The Notebook validates the fixed row counts, summarizes package and snapshot
coverage, reconstructs runtime graphs from the public edge table, and inspects
the published node and alternative-pair results.

## Excluded material

- raw PyPI API responses,
- downloaded wheel and source distributions,
- `team_share_bundle.zip`,
- the full 72,922-row code-structure table,
- SQLite databases,
- generated figures and intermediate CSVs, and
- private team presentation decks or PDFs, proposal, and feedback files.

The already-public plain-text presentation script under `docs/` remains
available; it is not a private deck or PDF.

Each upstream package retains its own license. This repository does not
relicense upstream package content. Review upstream terms and attribution
requirements before reuse.

---

[Back to English Project README](../README.md)
