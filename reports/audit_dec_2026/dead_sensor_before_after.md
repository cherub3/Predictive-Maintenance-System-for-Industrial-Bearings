# Dead-sensor exclusion: before and after

Measured 2026-12-20 with the pinned environment (XGBoost 3.2.0) for both columns. Phase 2 excluded two Set 2 recordings; see `reports/excluded_recordings.csv` for the files, their RMS and the reason. Phases 5, 6 and 7 were then rerun.

Sources: `evaluation_report_before.md`, `evaluation_report_after.md`, `set2_bearing1_last_predictions.csv` (this folder), `reports/recommendations.parquet`.

## Data and decisions

| Item | Before | After |
|---|---:|---:|
| Labelled training rows | 15931 | 15929 |
| Set 2 bearing 1 life (min) | 9830.0 | 9810.0 |
| Set 2 bearing 1 life (days) | 6.83 | 6.81 |
| Maintenance recommendations | 11619 | 11617 |
| ... MEDIUM risk | 6323 | 6323 |
| ... LOW risk | 5296 | 5294 |
| Selected model | mean | mean |

## Last predictions on Set 2 bearing 1

| Model | Recording | Predicted days left, before | Predicted days left, after |
|---|---|---:|---:|
| random_forest | 2004-02-19 05:42:39 | 0.06 | 0.06 |
| random_forest | 2004-02-19 05:52:39 | 0.06 | 0.06 |
| random_forest | 2004-02-19 06:02:39 | 0.07 | 0.07 |
| random_forest | 2004-02-19 06:12:39 | 37.09 | excluded (dead) |
| random_forest | 2004-02-19 06:22:39 | 37.08 | excluded (dead) |
| xgboost | 2004-02-19 05:42:39 | 0.57 | 0.57 |
| xgboost | 2004-02-19 05:52:39 | 0.53 | 0.53 |
| xgboost | 2004-02-19 06:02:39 | 0.49 | 0.49 |
| xgboost | 2004-02-19 06:12:39 | 48.27 | excluded (dead) |
| xgboost | 2004-02-19 06:22:39 | 46.67 | excluded (dead) |

## Model results

| Model | Measure | before | after |
|---|---|---:|---:|
| mean | Mean MAE (min) | 16538.85 | 16541.73 |
| mean | Stability ratio | 1.46 | 1.46 |
| mean | Mean signed error (min) | +4262.31 | +4266.52 |
| mean | Late-prediction rate | 67.6% | 67.6% |
| mean | Near-failure MAE, 4-fold mean (min) | 22430.43 | 22432.15 |
| median | Mean MAE (min) | 16149.83 | 16151.92 |
| median | Stability ratio | 1.69 | 1.69 |
| median | Mean signed error (min) | +1445.97 | +1451.22 |
| median | Late-prediction rate | 60.6% | 60.6% |
| median | Near-failure MAE, 4-fold mean (min) | 19614.10 | 19616.85 |
| linear | Mean MAE (min) | 18125.03 | 18197.64 |
| linear | Stability ratio | 2.02 | 2.01 |
| linear | Mean signed error (min) | +1152.11 | +1106.78 |
| linear | Late-prediction rate | 58.0% | 57.4% |
| linear | Near-failure MAE, 4-fold mean (min) | 34438.83 | 34159.60 |
| random_forest | Mean MAE (min) | 13218.45 | 12932.37 |
| random_forest | Stability ratio | 1.77 | 1.52 |
| random_forest | Mean signed error (min) | -3524.89 | -2206.96 |
| random_forest | Late-prediction rate | 41.5% | 43.8% |
| random_forest | Near-failure MAE, 4-fold mean (min) | 885.81 | 708.31 |
| xgboost | Mean MAE (min) | 12589.37 | 12516.94 |
| xgboost | Stability ratio | 2.05 | 2.02 |
| xgboost | Mean signed error (min) | -2295.71 | -2352.00 |
| xgboost | Late-prediction rate | 45.6% | 45.4% |
| xgboost | Near-failure MAE, 4-fold mean (min) | 2074.83 | 1785.85 |

Per fold:

| Model | Fold (test bearing) | MAE before | MAE after | Near-failure MAE before | Near-failure MAE after |
|---|---|---:|---:|---:|---:|
| mean | fold_1 (set1::bearing_3) | 13528.71 | 13529.84 | 24451.13 | 24453.75 |
| mean | fold_2 (set1::bearing_4) | 13528.71 | 13529.84 | 24451.13 | 24453.75 |
| mean | fold_3 (set2::bearing_1) | 19729.11 | 19739.11 | 23924.11 | 23924.11 |
| mean | fold_4 (set3::bearing_3) | 19368.86 | 19368.12 | 16895.36 | 16896.98 |
| median | fold_1 (set1::bearing_3) | 12717.44 | 12718.09 | 21918.13 | 21921.13 |
| median | fold_2 (set1::bearing_4) | 12717.44 | 12718.09 | 21918.13 | 21921.13 |
| median | fold_3 (set2::bearing_1) | 17648.97 | 17658.97 | 21843.97 | 21843.97 |
| median | fold_4 (set3::bearing_3) | 21515.46 | 21512.53 | 12776.17 | 12781.17 |
| linear | fold_1 (set1::bearing_3) | 12113.96 | 12234.47 | 111226.51 | 111181.15 |
| linear | fold_2 (set1::bearing_4) | 15397.30 | 15581.62 | 4886.59 | 4727.71 |
| linear | fold_3 (set2::bearing_1) | 20527.74 | 20353.97 | 13159.36 | 11803.53 |
| linear | fold_4 (set3::bearing_3) | 24461.11 | 24620.49 | 8482.87 | 8926.00 |
| random_forest | fold_1 (set1::bearing_3) | 13717.23 | 14166.64 | 1246.94 | 1222.25 |
| random_forest | fold_2 (set1::bearing_4) | 9806.78 | 10199.33 | 501.95 | 525.88 |
| random_forest | fold_3 (set2::bearing_1) | 11978.75 | 11906.15 | 1581.01 | 875.07 |
| random_forest | fold_4 (set3::bearing_3) | 17371.03 | 15457.35 | 213.35 | 210.03 |
| xgboost | fold_1 (set1::bearing_3) | 14958.93 | 15270.43 | 2487.28 | 2504.92 |
| xgboost | fold_2 (set1::bearing_4) | 7681.20 | 7589.57 | 1913.01 | 1904.12 |
| xgboost | fold_3 (set2::bearing_1) | 12004.20 | 11903.00 | 2353.10 | 1421.75 |
| xgboost | fold_4 (set3::bearing_3) | 15713.16 | 15304.74 | 1545.94 | 1312.60 |
