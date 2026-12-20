# Archived reports

**These files are historical. Do not quote numbers from them.** They are kept unedited as a record of earlier stages. For current results, see the [project README](../../README.md) and the [project report](../../reports/RUL_project_report.pdf).

## Bearing_RUL_Project_Final_Report.docx (removed)

- **Report date:** 30 July 2026 (file last modified 1 August 2026)
- **Archived:** 20 December 2026, from `reports/`
- **Removed:** 20 December 2026
- **Why:** superseded by [reports/RUL_project_report.pdf](../../reports/RUL_project_report.pdf). The July Word draft described the work inaccurately—it mixed two stages of the project and contradicted itself (for example on the number of failed bearings and the selected model)—and has been removed from the working tree.

### What changed since

| Topic | In the archived report | Now | Source |
|---|---|---|---|
| Failed bearings | 4 in some places, 2 in others | 4, from 3 independent runs | `reports/split_summary.md` |
| Selected model | Median or mean, as a baseline | No model promoted under ED-007 or ED-008; `mean` kept as a fallback | `reports/model_selection_report_ED-008.md` |
| Promotion rules | Older promotion rules | Three pre-registered gates | `docs/preregistration/ED-007.md` |
| Dead-sensor recordings | Not excluded | 2 excluded from Set 2 | `reports/excluded_recordings.csv` |
| Labelled training rows | 8,624 | 15,929 | `reports/random_split_comparison.md` |
| Recommendations | 4,312, all MEDIUM | 11,617: 6,323 MEDIUM and 5,294 LOW | `reports/decision_report.md` |
| XGBoost average error | 12,589.37 min | 12,506.95 min | `reports/evaluation_report.md` |
| Random Forest average error | 13,218.45 min | 12,932.37 min | `reports/evaluation_report.md` |
| Automated tests | 229+ or 244+ | 316 | `pytest tests/` |
