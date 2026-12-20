# XGBoost version check

Measured 2026-12-20 on the data as it stood **before** the dead-sensor exclusion, so the library version is the only thing that varies. Both runs: Python 3.14.5, numpy 2.4.6, pandas 2.3.3, scikit-learn 1.9.0, scipy 1.17.1.

- **XGBoost 3.2.0 (pinned), clean virtual environment:** the regenerated evaluation report is identical to the committed one, character for character. `model_predictions.parquet` is also identical.
- **XGBoost 3.4.1 (what was installed):** only the XGBoost rows change. The mean, median, linear and Random Forest rows are identical.

Sources: `evaluation_report_repro_xgboost_3.2.0.md`, `evaluation_report_repro_xgboost_3.4.1.md` (this folder).

| Model | Measure | 3.2.0 | 3.4.1 |
|---|---|---:|---:|
| mean | Mean MAE (min) | 16538.85 | 16538.85 |
| mean | Stability ratio | 1.46 | 1.46 |
| mean | Mean signed error (min) | +4262.31 | +4262.31 |
| mean | Late-prediction rate | 67.6% | 67.6% |
| mean | Near-failure MAE, 4-fold mean (min) | 22430.43 | 22430.43 |
| median | Mean MAE (min) | 16149.83 | 16149.83 |
| median | Stability ratio | 1.69 | 1.69 |
| median | Mean signed error (min) | +1445.97 | +1445.97 |
| median | Late-prediction rate | 60.6% | 60.6% |
| median | Near-failure MAE, 4-fold mean (min) | 19614.10 | 19614.10 |
| linear | Mean MAE (min) | 18125.03 | 18125.03 |
| linear | Stability ratio | 2.02 | 2.02 |
| linear | Mean signed error (min) | +1152.11 | +1152.11 |
| linear | Late-prediction rate | 58.0% | 58.0% |
| linear | Near-failure MAE, 4-fold mean (min) | 34438.83 | 34438.83 |
| random_forest | Mean MAE (min) | 13218.45 | 13218.45 |
| random_forest | Stability ratio | 1.77 | 1.77 |
| random_forest | Mean signed error (min) | -3524.89 | -3524.89 |
| random_forest | Late-prediction rate | 41.5% | 41.5% |
| random_forest | Near-failure MAE, 4-fold mean (min) | 885.81 | 885.81 |
| xgboost | Mean MAE (min) | 12589.37 | 11987.80 |
| xgboost | Stability ratio | 2.05 | 2.09 |
| xgboost | Mean signed error (min) | -2295.71 | -2505.18 |
| xgboost | Late-prediction rate | 45.6% | 45.3% |
| xgboost | Near-failure MAE, 4-fold mean (min) | 2074.83 | 1979.29 |

Per fold:

| Model | Fold (test bearing) | MAE 3.2.0 | MAE 3.4.1 | Near-failure MAE 3.2.0 | Near-failure MAE 3.4.1 |
|---|---|---:|---:|---:|---:|
| mean | fold_1 (set1::bearing_3) | 13528.71 | 13528.71 | 24451.13 | 24451.13 |
| mean | fold_2 (set1::bearing_4) | 13528.71 | 13528.71 | 24451.13 | 24451.13 |
| mean | fold_3 (set2::bearing_1) | 19729.11 | 19729.11 | 23924.11 | 23924.11 |
| mean | fold_4 (set3::bearing_3) | 19368.86 | 19368.86 | 16895.36 | 16895.36 |
| median | fold_1 (set1::bearing_3) | 12717.44 | 12717.44 | 21918.13 | 21918.13 |
| median | fold_2 (set1::bearing_4) | 12717.44 | 12717.44 | 21918.13 | 21918.13 |
| median | fold_3 (set2::bearing_1) | 17648.97 | 17648.97 | 21843.97 | 21843.97 |
| median | fold_4 (set3::bearing_3) | 21515.46 | 21515.46 | 12776.17 | 12776.17 |
| linear | fold_1 (set1::bearing_3) | 12113.96 | 12113.96 | 111226.51 | 111226.51 |
| linear | fold_2 (set1::bearing_4) | 15397.30 | 15397.30 | 4886.59 | 4886.59 |
| linear | fold_3 (set2::bearing_1) | 20527.74 | 20527.74 | 13159.36 | 13159.36 |
| linear | fold_4 (set3::bearing_3) | 24461.11 | 24461.11 | 8482.87 | 8482.87 |
| random_forest | fold_1 (set1::bearing_3) | 13717.23 | 13717.23 | 1246.94 | 1246.94 |
| random_forest | fold_2 (set1::bearing_4) | 9806.78 | 9806.78 | 501.95 | 501.95 |
| random_forest | fold_3 (set2::bearing_1) | 11978.75 | 11978.75 | 1581.01 | 1581.01 |
| random_forest | fold_4 (set3::bearing_3) | 17371.03 | 17371.03 | 213.35 | 213.35 |
| xgboost | fold_1 (set1::bearing_3) | 14958.93 | 15061.49 | 2487.28 | 2638.98 |
| xgboost | fold_2 (set1::bearing_4) | 7681.20 | 7480.13 | 1913.01 | 1717.82 |
| xgboost | fold_3 (set2::bearing_1) | 12004.20 | 9763.99 | 2353.10 | 2287.00 |
| xgboost | fold_4 (set3::bearing_3) | 15713.16 | 15645.59 | 1545.94 | 1273.37 |
