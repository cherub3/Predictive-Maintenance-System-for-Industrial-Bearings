# Phase 6 — Implementation Report

**Status:** COMPLETE ✓
**Elapsed time:** 171.5s
**Experiment ID:** exp_b0d44590fb28_seed42
**Selected model:** mean

---

## Modules Implemented

| Module | Responsibility |
|--------|----------------|
| contract_loader | Load + validate Phase 5 contract; fail-closed on mismatch |
| data_loader | Load training dataset + fold assignments; re-assert unit-disjointness |
| preprocessing | In-fold imputation + scaling (fit on train fold only) |
| baseline_models | Mean, median, linear regression baselines |
| model_trainer | Random Forest, XGBoost and quantile (ED-008) candidate training |
| hyperparameter_search | Optional within-train-unit-slice grid search (disabled by default) |
| cross_validation | LOBO orchestration across all enabled models |
| metrics | MAE, RMSE, R², near-failure MAE, signed error, late-prediction rate |
| evaluation | Per-fold + summary metrics, error analysis, evaluation_report.md |
| feature_importance | Permutation + native importance |
| shap_analysis | SHAP global + local (tree models only, interpretation-only) |
| model_selection | Promotion criteria + best-model hierarchy + refit-for-handoff |
| model_registry | Model persistence + fingerprinting |
| prediction_generator | Grain-aligned held-out predictions |
| experiment_tracker | Config fingerprint, experiment ID, experiment_log.json |
| model_manifest | Provenance + environment capture |
| contract_generator | Phase 6 → Phase 7 machine-readable contract |
| validation | Final artifact validation gate |

---

## Training Workflow

1. Load and validate the Phase 5 contract (fail-closed entry gate).
2. Load `training_dataset.parquet` and `fold_assignments.parquet`; re-assert unit-disjointness.
3. For each LOBO fold: fit preprocessing on the training fold only, train every enabled baseline and candidate model, collect train-fold and test-fold predictions.
4. Compute the full metric bundle (MAE, RMSE, R², near-failure MAE, signed error, overfitting ratio) per model per fold.

## Evaluation Workflow

1. Aggregate per-fold summaries (mean MAE, spread, stability ratio) per model, one fold per RTF unit.
2. Apply the three ED-007 promotion gates to every candidate, scored by rig run.
3. Select the lowest near-failure MAE among candidates that pass, or keep the mean baseline.
4. Refit the selected model type on all RTF data for the deployment artifact.
5. Compute permutation + native + SHAP feature importance for the evaluated models.

---

## Experiment Summary

- **mean**: mean MAE=16541.73 min, spread=6209.27 min, stability_ratio=1.46
- **median**: mean MAE=16151.92 min, spread=8794.43 min, stability_ratio=1.69
- **linear**: mean MAE=17879.03 min, spread=12337.58 min, stability_ratio=2.01
- **random_forest**: mean MAE=12932.37 min, spread=5258.02 min, stability_ratio=1.52
- **xgboost**: mean MAE=12506.95 min, spread=7722.28 min, stability_ratio=2.02
- **gbr_q**: mean MAE=9578.09 min, spread=11836.56 min, stability_ratio=4.75
- **xgboost_q**: mean MAE=9878.65 min, spread=11859.62 min, stability_ratio=4.21

**Selected model:** `mean` (resolved at priority 0: demotion_fallback)

---

## Artifacts Generated

- [✓] `model_predictions.parquet` — D:\Projects\Honeywell DS Project\Bearing Remaining-Useful-Life Prediction & Maintenance Decision System\reports\model_predictions.parquet (151,032 bytes)
- [✓] `fold_predictions_ED-008.parquet` — D:\Projects\Honeywell DS Project\Bearing Remaining-Useful-Life Prediction & Maintenance Decision System\reports\fold_predictions_ED-008.parquet (1,113,332 bytes)
- [✓] `phase6_model_contract.yaml` — D:\Projects\Honeywell DS Project\Bearing Remaining-Useful-Life Prediction & Maintenance Decision System\reports\phase6_model_contract.yaml (3,649 bytes)
- [✓] `evaluation_report.md` — D:\Projects\Honeywell DS Project\Bearing Remaining-Useful-Life Prediction & Maintenance Decision System\reports\evaluation_report.md (41,886 bytes)
- [✓] `model_selection_report.md` — D:\Projects\Honeywell DS Project\Bearing Remaining-Useful-Life Prediction & Maintenance Decision System\reports\model_selection_report.md (3,926 bytes)
- [✓] `feature_importance_report.md` — D:\Projects\Honeywell DS Project\Bearing Remaining-Useful-Life Prediction & Maintenance Decision System\reports\feature_importance_report.md (8,287 bytes)
- [✓] `experiment_log.json` — D:\Projects\Honeywell DS Project\Bearing Remaining-Useful-Life Prediction & Maintenance Decision System\reports\experiment_log.json (22,759 bytes)
- [✓] `model_manifest.json` — D:\Projects\Honeywell DS Project\Bearing Remaining-Useful-Life Prediction & Maintenance Decision System\reports\model_manifest.json (2,305 bytes)
- [✓] `model_validation_report.md` — D:\Projects\Honeywell DS Project\Bearing Remaining-Useful-Life Prediction & Maintenance Decision System\reports\model_validation_report.md (1,339 bytes)

---

## Validation Summary

**FATAL checks failed:** 0
**Warnings:** 1

- [FATAL] ✓ phase5_contract_entry_gate: Phase 5 contract validated on entry ✓
- [FATAL] ✓ unit_disjointness_and_preprocessing_scope: No bearing appears in both train and test roles for any model/fold ✓
- [FATAL] ✓ prediction_validity: All predictions are non-NaN and non-negative ✓
- [FATAL] ✓ selected_model_passed_promotion_gates: No candidate passed the ED-007 gates; fallback 'mean' kept ✓
- [FATAL] ✓ contract_schema_matches_artifact: Contract prediction_schema matches registered feature columns ✓
- [FATAL] ✓ experiment_governance_fields: Experiment record has seed + config fingerprint ✓
- [WARNING] ✓ rmse_mae_gap_check: No large RMSE/MAE gap detected ✓
- [WARNING] ✓ fold_stability_check: Stability ratio 1.46 within threshold ✓
- [WARNING] ✗ overfitting_check: Overfitting flagged (train/test ratio < 0.85) on folds: ['fold_3', 'fold_4']
- [INFO] ✓ nan_provenance_linear_fold_1: Preprocessing imputed NaNs per Phase 5 trend_* provenance (see feature_dictionary.json)

---

## Known Limitations

- Only 2 RTF units exist. LOBO CV produces exactly 2 evaluation data points; no classical confidence interval applies to any metric in this report.
- Hyperparameter search is disabled by default (architecture §9); the reported model uses fixed, config-declared hyperparameters.

## Implementation Notes

- **Known Phase 5 contract/dataset gap:** `phase5_dataset_contract.yaml` declares `columns.metadata: [is_censored]`, but the physical `training_dataset.parquet` (RTF-only by construction) does not carry this column — it is always False for RTF rows and was dropped in Phase 5's `dataset_builder.py`. Phase 5 is frozen and cannot be corrected here; `contract_loader.validate_phase5_contract` treats this specific, documented gap as a WARNING rather than a FATAL, since it does not affect model training (Phase 6 never reads `is_censored`).
- **Module naming:** the architecture document names the Phase 6→7 contract module `phase7_contract`; this implementation names the file `contract_generator.py` to match the sibling naming convention already established in `src/rul_target/contract_generator.py`. Same responsibility, no behavior change.
- **Artifact list:** artifacts strictly follow the frozen architecture §5 table (`model.pkl`, `refit_model.pkl`, `model_predictions.parquet`, `phase6_model_contract.yaml`, `evaluation_report.md`, `model_selection_report.md`, `feature_importance_report.md`, `experiment_log.json`, `model_manifest.json`, `model_validation_report.md`). Illustrative artifact names mentioned in the implementation instruction but not present in the frozen architecture's authoritative artifact table (e.g. `baseline_results.json`, `cross_validation_results.parquet`, `feature_importance.parquet`, `shap_values.parquet`, `model_card.md`, `experiment_manifest.json`) were not introduced as separate files — their underlying data is folded into the artifacts above, per 'DO NOT add new deliverables'.
- `near_failure_threshold_minutes` (1440, i.e. last 24h of life) and the promotion/stability/overfitting numeric thresholds are Phase 6 implementation defaults operationalizing the architecture's qualitative design (§7b, §8.3, §10.5), which specified the mechanism but not exact numeric values. Documented here per 'if any ambiguity exists, document it'.

---
_Generated by Phase 6 pipeline. Do not edit manually._
_Phase 7 may begin only after a formal Phase 6 code review._