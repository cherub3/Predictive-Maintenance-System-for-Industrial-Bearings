# Bearing RUL Prediction (NASA IMS)

Predicts the Remaining Useful Life of rolling-element bearings from raw vibration signals and converts those predictions into auditable, risk-tiered maintenance recommendations.

---

## Results

Measured on the **NASA IMS Bearing Dataset, Sets 1–3 combined** (9,463 raw files, 46,476 channel signals, 951,828,480 samples inspected; 0 missing, 0 corrupted).

**Validation method:** Leave-One-Bearing-Out (LOBO) cross-validation, 4 folds. Those 4 run-to-failure units come from only **3 independent rig experiments** (Set 1 contributes two bearings from the same run), so no classical confidence interval is placed on any number below — these are methodology-validation results, not fleet-calibrated accuracy.

| Area | Result | Source |
|---|---|---|
| Raw recordings checked | 9,463 (set1: 2,156 · set2: 984 · set3: 6,323), 0 missing, 0 corrupted | `reports/quality_report.md` |
| Signals / samples inspected | 46,476 signals / 951,828,480 samples | `reports/quality_report.md` |
| Dead-sensor recordings excluded | 2, both from the end of Set 2 | `reports/excluded_recordings.csv` |
| Features admitted | 14 of 17 candidates (3 excluded as redundant) | `reports/feature_manifest.json` |
| Cross-validation | Leave-One-Bearing-Out, 4 folds / 3 independent experiments | `reports/split_summary.md` |
| Leakage checks | 9/9 passed | `reports/leakage_report.md` |
| Models evaluated | mean, median, linear, Random Forest, XGBoost | `reports/evaluation_report.md` |
| Mean MAE | XGBoost 12,517 min, Random Forest 12,932 min, `mean` baseline 16,542 min | `reports/evaluation_report.md` |
| Near-failure MAE (RUL ≤ 1,440 min), averaged over the 4 folds | Random Forest 708 min (0.5 days), XGBoost 1,786 min (1.2 days), `mean` baseline 22,432 min (15.6 days) | `reports/audit_dec_2026/dead_sensor_before_after.md` |
| Late predictions (RUL over-estimated) | `mean` baseline 67.6%, XGBoost 45.4%, Random Forest 43.8% | `reports/evaluation_report.md` |
| Model frozen for production | `mean` baseline: no flexible model clears the promotion gate (see Key findings) | `reports/model_selection_report.md` |
| Maintenance recommendations generated | 11,617, from the frozen baseline model | `reports/decision_report.md` |
| Automated tests | 296 | `pytest tests/` |
| Dashboard | 5 persona views (Executive, Maintenance Manager, Reliability Engineer, ML Engineer, Auditor) | `src/dashboard/state.py` |

---

## Pipeline

1. **Data Ingestion** (`src/data_ingestion`) — scans the raw NASA IMS files and extracts metadata into `data/processed/metadata.parquet`.
2. **Data Validation** (`src/data_validation`) — audits file integrity, duplicates, NaNs, and chronology; writes `reports/quality_report.md`.
3. **Signal Analysis** (`src/signal_analysis`) — computes health indicators (RMS, kurtosis, FFT/envelope spectra) and feature gates.
4. **Feature Engineering** (`src/feature_engineering`) — builds the 14-feature store (`data/processed/feature_store.parquet`) from the admitted candidates.
5. **RUL Target & Leakage** (`src/rul_target`) — labels RUL, builds the LOBO fold assignments, runs the 9 leakage checks.
6. **Model Development** (`src/model_dev`) — trains and evaluates the baselines, Random Forest and XGBoost under LOBO CV, and applies the promotion gate.
7. **Decision Engine** (`src/decision_engine`) — converts the frozen model's predictions into risk-tiered maintenance recommendations.
8. **Dashboard** (`src/dashboard`) — Streamlit app exposing 5 persona views over the frozen artifacts.

---

## Key findings

**FFT truncation bug, found and fixed.** The original `compute_fft_spectrum` truncated every 20,480-sample acquisition to its first 2,048 samples before the FFT — using only 10% of each signal and inflating the frequency-bin width tenfold (9.77 Hz instead of 0.977 Hz). Fixed to compute the FFT over the full waveform. (`ENGINEERING_DECISIONS.md`, ED-002; `config/config.yaml:451`)

**NASA's own archive documentation understates Set 3 by ~2 weeks.** The bundled NASA IMS README states Set 3 runs 2004-03-04 to 2004-04-04, but the downloaded files run continuously to 2004-04-18. Bearing_3's actual degradation-to-failure signature only appears in that undocumented two-week window — at the README's stated cutoff the signal is still indistinguishable from baseline. (`ENGINEERING_DECISIONS.md`, ED-005)

**Dead sensors were setting a failure time.** The last two Set 2 recordings were made after the sensors went silent (loudest channel RMS 0.004 and 0.002), yet the final one was labelled as the moment of failure. XGBoost predicted 48 and 47 days left on them, after predicting half a day on the recording just before. Validation now detects and excludes such recordings. (`ENGINEERING_DECISIONS.md`, ED-008; `reports/audit_dec_2026/dead_sensor_before_after.md`)

**The flexible models outperform the baseline, but aren't promoted, and don't make the recommendations.** XGBoost's mean MAE (12,517 min) is ~24% lower than the `mean` baseline's (16,542 min). Near failure, Random Forest is the most accurate model (708 min) and XGBoost second (1,786 min), against the baseline's 22,432 min. Neither beats both naive baselines on *every* fold, though: both lose on fold 1. The overfitting check also flags both, even though each fold trains on three bearings. The promotion gate therefore keeps the `mean` baseline frozen for production. **All 11,617 maintenance recommendations come from that baseline, not from XGBoost or Random Forest.** It predicts one constant per bearing, so it gives no warning as a bearing approaches failure. (`reports/evaluation_report.md`; `reports/model_selection_report.md`; `reports/decision_report.md`)

---

## Limitations

- Only 3 independent rig experiments back the 4 LOBO folds — results are methodology demonstrations, not statistically validated fleet accuracy.
- No flexible model (Random Forest, XGBoost) currently clears promotion, regardless of average MAE advantage, under the "beat every fold" and overfitting rules. Each fold trains on only three bearings.
- Risk-tier thresholds in `config/config.yaml` are engineering placeholders pending validation by a qualified reliability engineer before any operational use.
- A known, non-blocking Phase 5 contract gap: the `is_censored` column is declared in the Phase 5 contract but dropped from the physical training dataset (documented in `reports/PHASE_6_IMPLEMENTATION_REPORT.md`).

---

## Reproduce

Requires **Python ≥ 3.12** (the pinned packages do not install on 3.10 or 3.11). Use the pinned versions: XGBoost 3.4.1, for example, gives different XGBoost results from the pinned 3.2.0 (`reports/audit_dec_2026/xgboost_version_check.md`).

```bash
pip install -r requirements.txt
```

Place the raw NASA IMS files per [data/README.md](data/README.md), then run the test suite:

```bash
pytest tests/
```

Tests that need files generated from the raw NASA data are skipped, with the reason, if you have not run the pipeline.

Run all 8 stages in order with one command. The last stage opens the dashboard and runs until you stop it with Ctrl+C:

```bash
python -m src.run_all
```

Use `--to-stage 7` to stop before the dashboard, or `--from-stage 5` to reuse the outputs of stages 1-4. Each stage can also be run by itself:

```bash
python -m src.data_ingestion.metadata_extractor
python -m src.data_validation.validator
python -m src.signal_analysis.main
python -m src.feature_engineering.main
python -m src.rul_target.main
python -m src.model_dev.main
python -m src.decision_engine.main
```

Launch the dashboard:

```bash
streamlit run src/dashboard/app.py
```

## Repository structure

```text
.
├── config/
│   └── config.yaml                # Single source of truth for all parameters
├── src/
│   ├── run_all.py                 # Runs stages 1-8 in order
│   ├── data_ingestion/            # Phase 1: metadata extraction
│   ├── data_validation/           # Phase 2: integrity + quality audit
│   ├── signal_analysis/           # Phase 3: health indicators, spectral gating
│   ├── feature_engineering/       # Phase 4: time/frequency/envelope/trend features
│   ├── rul_target/                # Phase 5: RUL labels, LOBO splits, leakage checks
│   ├── model_dev/                 # Phase 6: baselines, candidates, selection
│   ├── decision_engine/           # Phase 7: risk -> action -> priority
│   └── dashboard/                 # Phase 8: Streamlit multi-persona UI
├── data/
│   ├── raw/                       # Not committed — see data/README.md
│   ├── processed/                 # Pipeline output (parquet/csv/duckdb caches)
│   └── external/
├── models/                        # Serialized model artifacts per experiment (not committed)
├── reports/                       # Phase contracts, manifests, implementation reports
├── tests/                         # Automated tests
└── docs/                          # Setup, coding standards, contribution guide
```

## Full report

[reports/RUL_project_report.pdf](reports/RUL_project_report.pdf) — a 5-page summary of the problem, architecture, key findings and limitations. It dates from November 2026, before the dead-sensor fix, so where its numbers differ from this README, the README is current.

## Author

Priyanshi Bhadauria
