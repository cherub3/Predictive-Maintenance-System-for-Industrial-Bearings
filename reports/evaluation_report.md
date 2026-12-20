# Phase 6 — Evaluation Report

**Protocol:** Leave-One-Bearing-Out (LOBO) CV, inherited verbatim from Phase 5 fold assignments.
**Near-failure threshold:** RUL ≤ 1440 minutes.

> **Honesty guardrail (architecture §10.4):** every metric below is the average/spread of **exactly 4 evaluation runs (n=4 units)**. These numbers carry **no classical confidence interval** and are **methodology validation, not fleet accuracy**.

---

## 4-Fold Summary (all models)

| Model | Mean MAE (min) | Fold Spread (min) | Stability Ratio | Mean Signed Error | Late-Prediction Rate |
|-------|---------------:|-------------------:|-----------------:|-------------------:|----------------------:|
| mean | 16541.73 | 6209.27 | 1.46 | +4266.52 | 67.6% |
| median | 16151.92 | 8794.43 | 1.69 | +1451.22 | 60.6% |
| linear | 17879.03 | 12337.58 | 2.01 | +1425.39 | 57.4% |
| random_forest | 12932.37 | 5258.02 | 1.52 | -2206.96 | 43.8% |
| xgboost | 12506.95 | 7722.28 | 2.02 | -2342.02 | 45.4% |
| gbr_q | 9578.09 | 11836.56 | 4.75 | -3146.51 | 49.4% |
| xgboost_q | 9878.65 | 11859.62 | 4.21 | -4772.38 | 45.8% |

---

## Per-Fold Detail

### mean

| Fold | Train Bearing | Test Bearing | MAE | RMSE | R² | Near-Failure MAE | Train MAE | Overfitting Ratio |
|------|---------------|--------------|----:|-----:|---:|------------------:|----------:|-------------------:|
| fold_1 | set1::bearing_4, set2::bearing_1, set3::bearing_3 | set1::bearing_3 | 13529.84 | 15321.81 | -0.180 | 24453.75 | 15892.89 | 1.17 |
| fold_2 | set1::bearing_3, set2::bearing_1, set3::bearing_3 | set1::bearing_4 | 13529.84 | 15321.81 | -0.180 | 24453.75 | 15892.89 | 1.17 |
| fold_3 | set1::bearing_3, set1::bearing_4, set3::bearing_3 | set2::bearing_1 | 19739.11 | 19941.63 | -48.486 | 23924.11 | 14874.94 | 0.75 |
| fold_4 | set1::bearing_3, set1::bearing_4, set2::bearing_1 | set3::bearing_3 | 19368.12 | 23642.99 | -0.621 | 16896.98 | 11953.19 | 0.62 |

### median

| Fold | Train Bearing | Test Bearing | MAE | RMSE | R² | Near-Failure MAE | Train MAE | Overfitting Ratio |
|------|---------------|--------------|----:|-----:|---:|------------------:|----------:|-------------------:|
| fold_1 | set1::bearing_4, set2::bearing_1, set3::bearing_3 | set1::bearing_3 | 12718.09 | 14521.40 | -0.060 | 21921.13 | 15739.86 | 1.24 |
| fold_2 | set1::bearing_3, set2::bearing_1, set3::bearing_3 | set1::bearing_4 | 12718.09 | 14521.40 | -0.060 | 21921.13 | 15739.86 | 1.24 |
| fold_3 | set1::bearing_3, set1::bearing_4, set3::bearing_3 | set2::bearing_1 | 17658.97 | 17885.05 | -38.805 | 21843.97 | 14745.25 | 0.84 |
| fold_4 | set1::bearing_3, set1::bearing_4, set2::bearing_1 | set3::bearing_3 | 21512.53 | 26389.76 | -1.020 | 12781.17 | 11292.89 | 0.52 |

### linear

| Fold | Train Bearing | Test Bearing | MAE | RMSE | R² | Near-Failure MAE | Train MAE | Overfitting Ratio |
|------|---------------|--------------|----:|-----:|---:|------------------:|----------:|-------------------:|
| fold_1 | set1::bearing_4, set2::bearing_1, set3::bearing_3 | set1::bearing_3 | 12204.31 | 40949.39 | -7.428 | 110868.72 | 11557.05 | 0.95 |
| fold_2 | set1::bearing_3, set2::bearing_1, set3::bearing_3 | set1::bearing_4 | 15121.73 | 18589.41 | -0.737 | 636.61 | 12056.71 | 0.80 |
| fold_3 | set1::bearing_3, set1::bearing_4, set3::bearing_3 | set2::bearing_1 | 19648.19 | 20665.86 | -52.145 | 7023.70 | 11066.14 | 0.56 |
| fold_4 | set1::bearing_3, set1::bearing_4, set2::bearing_1 | set3::bearing_3 | 24541.89 | 29920.78 | -1.597 | 5501.37 | 8117.79 | 0.33 |

### random_forest

| Fold | Train Bearing | Test Bearing | MAE | RMSE | R² | Near-Failure MAE | Train MAE | Overfitting Ratio |
|------|---------------|--------------|----:|-----:|---:|------------------:|----------:|-------------------:|
| fold_1 | set1::bearing_4, set2::bearing_1, set3::bearing_3 | set1::bearing_3 | 14166.64 | 18383.16 | -0.698 | 1222.25 | 3556.83 | 0.25 |
| fold_2 | set1::bearing_3, set2::bearing_1, set3::bearing_3 | set1::bearing_4 | 10199.33 | 14157.84 | -0.007 | 525.88 | 4690.64 | 0.46 |
| fold_3 | set1::bearing_3, set1::bearing_4, set3::bearing_3 | set2::bearing_1 | 11906.15 | 15933.55 | -30.592 | 875.07 | 4398.41 | 0.37 |
| fold_4 | set1::bearing_3, set1::bearing_4, set2::bearing_1 | set3::bearing_3 | 15457.35 | 18526.57 | 0.004 | 210.03 | 3460.73 | 0.22 |

### xgboost

| Fold | Train Bearing | Test Bearing | MAE | RMSE | R² | Near-Failure MAE | Train MAE | Overfitting Ratio |
|------|---------------|--------------|----:|-----:|---:|------------------:|----------:|-------------------:|
| fold_1 | set1::bearing_4, set2::bearing_1, set3::bearing_3 | set1::bearing_3 | 15270.43 | 19663.64 | -0.943 | 2504.92 | 3696.92 | 0.24 |
| fold_2 | set1::bearing_3, set2::bearing_1, set3::bearing_3 | set1::bearing_4 | 7581.49 | 10028.51 | 0.495 | 1904.12 | 4639.02 | 0.61 |
| fold_3 | set1::bearing_3, set1::bearing_4, set3::bearing_3 | set2::bearing_1 | 11872.12 | 14674.57 | -25.797 | 1223.52 | 4382.21 | 0.37 |
| fold_4 | set1::bearing_3, set1::bearing_4, set2::bearing_1 | set3::bearing_3 | 15303.76 | 18154.38 | 0.044 | 1269.91 | 2939.35 | 0.19 |

### gbr_q

| Fold | Train Bearing | Test Bearing | MAE | RMSE | R² | Near-Failure MAE | Train MAE | Overfitting Ratio |
|------|---------------|--------------|----:|-----:|---:|------------------:|----------:|-------------------:|
| fold_1 | set1::bearing_4, set2::bearing_1, set3::bearing_3 | set1::bearing_3 | 12729.58 | 17224.91 | -0.491 | 518.60 | 5979.11 | 0.47 |
| fold_2 | set1::bearing_3, set2::bearing_1, set3::bearing_3 | set1::bearing_4 | 7440.78 | 10301.61 | 0.467 | 1217.18 | 7304.69 | 0.98 |
| fold_3 | set1::bearing_3, set1::bearing_4, set3::bearing_3 | set2::bearing_1 | 3152.73 | 3840.94 | -0.836 | 1856.51 | 6824.28 | 2.16 |
| fold_4 | set1::bearing_3, set1::bearing_4, set2::bearing_1 | set3::bearing_3 | 14989.28 | 17611.06 | 0.100 | 516.84 | 4942.73 | 0.33 |

### xgboost_q

| Fold | Train Bearing | Test Bearing | MAE | RMSE | R² | Near-Failure MAE | Train MAE | Overfitting Ratio |
|------|---------------|--------------|----:|-----:|---:|------------------:|----------:|-------------------:|
| fold_1 | set1::bearing_4, set2::bearing_1, set3::bearing_3 | set1::bearing_3 | 12769.03 | 17185.34 | -0.484 | 551.43 | 5690.23 | 0.45 |
| fold_2 | set1::bearing_3, set2::bearing_1, set3::bearing_3 | set1::bearing_4 | 7493.32 | 10983.02 | 0.394 | 851.72 | 7283.63 | 0.97 |
| fold_3 | set1::bearing_3, set1::bearing_4, set3::bearing_3 | set2::bearing_1 | 3696.32 | 4746.54 | -1.804 | 944.82 | 6456.19 | 1.75 |
| fold_4 | set1::bearing_3, set1::bearing_4, set2::bearing_1 | set3::bearing_3 | 15555.94 | 18629.56 | -0.007 | 454.81 | 4581.59 | 0.29 |

---

## Error Analysis (architecture §10.6)

### mean

**fold_1** (test bearing: set1::bearing_3)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +5982.11 min
- Late-prediction rate: 71.6%
- Channel-specific MAE: channel 5: MAE=13529.84, channel 6: MAE=13529.84
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_3 | 5 | 2003-11-25 23:39:56 | 0.00 | 25046.59 | 25046.59 |
  | set1::bearing_3 | 6 | 2003-11-25 23:39:56 | 0.00 | 25046.59 | 25046.59 |
  | set1::bearing_3 | 6 | 2003-11-25 23:29:56 | 10.00 | 25046.59 | 25036.59 |
  | set1::bearing_3 | 5 | 2003-11-25 23:29:56 | 10.00 | 25046.59 | 25036.59 |
  | set1::bearing_3 | 5 | 2003-11-25 23:19:56 | 20.00 | 25046.59 | 25026.59 |
  | set1::bearing_3 | 6 | 2003-11-25 23:19:56 | 20.00 | 25046.59 | 25026.59 |
  | set1::bearing_3 | 6 | 2003-11-25 23:13:21 | 26.58 | 25046.59 | 25020.00 |
  | set1::bearing_3 | 5 | 2003-11-25 23:13:21 | 26.58 | 25046.59 | 25020.00 |
  | set1::bearing_3 | 6 | 2003-10-22 12:06:24 | 49653.53 | 25046.59 | 24606.95 |
  | set1::bearing_3 | 5 | 2003-10-22 12:06:24 | 49653.53 | 25046.59 | 24606.95 |

**fold_2** (test bearing: set1::bearing_4)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +5982.11 min
- Late-prediction rate: 71.6%
- Channel-specific MAE: channel 7: MAE=13529.84, channel 8: MAE=13529.84
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_4 | 7 | 2003-11-25 23:39:56 | 0.00 | 25046.59 | 25046.59 |
  | set1::bearing_4 | 8 | 2003-11-25 23:39:56 | 0.00 | 25046.59 | 25046.59 |
  | set1::bearing_4 | 8 | 2003-11-25 23:29:56 | 10.00 | 25046.59 | 25036.59 |
  | set1::bearing_4 | 7 | 2003-11-25 23:29:56 | 10.00 | 25046.59 | 25036.59 |
  | set1::bearing_4 | 7 | 2003-11-25 23:19:56 | 20.00 | 25046.59 | 25026.59 |
  | set1::bearing_4 | 8 | 2003-11-25 23:19:56 | 20.00 | 25046.59 | 25026.59 |
  | set1::bearing_4 | 8 | 2003-11-25 23:13:21 | 26.58 | 25046.59 | 25020.00 |
  | set1::bearing_4 | 7 | 2003-11-25 23:13:21 | 26.58 | 25046.59 | 25020.00 |
  | set1::bearing_4 | 8 | 2003-10-22 12:06:24 | 49653.53 | 25046.59 | 24606.95 |
  | set1::bearing_4 | 7 | 2003-10-22 12:06:24 | 49653.53 | 25046.59 | 24606.95 |

**fold_3** (test bearing: set2::bearing_1)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +19739.11 min
- Late-prediction rate: 100.0%
- Channel-specific MAE: channel 1: MAE=19739.11
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set2::bearing_1 | 1 | 2004-02-19 06:02:39 | 0.00 | 24644.11 | 24644.11 |
  | set2::bearing_1 | 1 | 2004-02-19 05:52:39 | 10.00 | 24644.11 | 24634.11 |
  | set2::bearing_1 | 1 | 2004-02-19 05:42:39 | 20.00 | 24644.11 | 24624.11 |
  | set2::bearing_1 | 1 | 2004-02-19 05:32:39 | 30.00 | 24644.11 | 24614.11 |
  | set2::bearing_1 | 1 | 2004-02-19 05:22:39 | 40.00 | 24644.11 | 24604.11 |
  | set2::bearing_1 | 1 | 2004-02-19 05:12:39 | 50.00 | 24644.11 | 24594.11 |
  | set2::bearing_1 | 1 | 2004-02-19 05:02:39 | 60.00 | 24644.11 | 24584.11 |
  | set2::bearing_1 | 1 | 2004-02-19 04:52:39 | 70.00 | 24644.11 | 24574.11 |
  | set2::bearing_1 | 1 | 2004-02-19 04:42:39 | 80.00 | 24644.11 | 24564.11 |
  | set2::bearing_1 | 1 | 2004-02-19 04:32:39 | 90.00 | 24644.11 | 24554.11 |

**fold_4** (test bearing: set3::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -14637.24 min
- Late-prediction rate: 27.2%
- Channel-specific MAE: channel 3: MAE=19368.12
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set3::bearing_3 | 3 | 2004-03-04 09:27:46 | 64385.15 | 17616.98 | 46768.17 |
  | set3::bearing_3 | 3 | 2004-03-04 09:32:46 | 64380.15 | 17616.98 | 46763.17 |
  | set3::bearing_3 | 3 | 2004-03-04 09:42:46 | 64370.15 | 17616.98 | 46753.17 |
  | set3::bearing_3 | 3 | 2004-03-04 09:52:46 | 64360.15 | 17616.98 | 46743.17 |
  | set3::bearing_3 | 3 | 2004-03-04 10:02:46 | 64350.15 | 17616.98 | 46733.17 |
  | set3::bearing_3 | 3 | 2004-03-04 10:12:46 | 64340.15 | 17616.98 | 46723.17 |
  | set3::bearing_3 | 3 | 2004-03-04 10:22:46 | 64330.15 | 17616.98 | 46713.17 |
  | set3::bearing_3 | 3 | 2004-03-04 10:32:46 | 64320.15 | 17616.98 | 46703.17 |
  | set3::bearing_3 | 3 | 2004-03-04 10:42:46 | 64310.15 | 17616.98 | 46693.17 |
  | set3::bearing_3 | 3 | 2004-03-04 10:52:46 | 64300.15 | 17616.98 | 46683.17 |

### median

**fold_1** (test bearing: set1::bearing_3)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +3449.49 min
- Late-prediction rate: 60.8%
- Channel-specific MAE: channel 5: MAE=12718.09, channel 6: MAE=12718.09
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_3 | 5 | 2003-10-22 12:06:24 | 49653.53 | 22513.97 | 27139.57 |
  | set1::bearing_3 | 6 | 2003-10-22 12:06:24 | 49653.53 | 22513.97 | 27139.57 |
  | set1::bearing_3 | 6 | 2003-10-22 12:09:13 | 49650.72 | 22513.97 | 27136.75 |
  | set1::bearing_3 | 5 | 2003-10-22 12:09:13 | 49650.72 | 22513.97 | 27136.75 |
  | set1::bearing_3 | 5 | 2003-10-22 12:14:13 | 49645.72 | 22513.97 | 27131.75 |
  | set1::bearing_3 | 6 | 2003-10-22 12:14:13 | 49645.72 | 22513.97 | 27131.75 |
  | set1::bearing_3 | 6 | 2003-10-22 12:19:13 | 49640.72 | 22513.97 | 27126.75 |
  | set1::bearing_3 | 5 | 2003-10-22 12:19:13 | 49640.72 | 22513.97 | 27126.75 |
  | set1::bearing_3 | 6 | 2003-10-22 12:24:13 | 49635.72 | 22513.97 | 27121.75 |
  | set1::bearing_3 | 5 | 2003-10-22 12:24:13 | 49635.72 | 22513.97 | 27121.75 |

**fold_2** (test bearing: set1::bearing_4)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +3449.49 min
- Late-prediction rate: 60.8%
- Channel-specific MAE: channel 7: MAE=12718.09, channel 8: MAE=12718.09
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_4 | 7 | 2003-10-22 12:06:24 | 49653.53 | 22513.97 | 27139.57 |
  | set1::bearing_4 | 8 | 2003-10-22 12:06:24 | 49653.53 | 22513.97 | 27139.57 |
  | set1::bearing_4 | 8 | 2003-10-22 12:09:13 | 49650.72 | 22513.97 | 27136.75 |
  | set1::bearing_4 | 7 | 2003-10-22 12:09:13 | 49650.72 | 22513.97 | 27136.75 |
  | set1::bearing_4 | 7 | 2003-10-22 12:14:13 | 49645.72 | 22513.97 | 27131.75 |
  | set1::bearing_4 | 8 | 2003-10-22 12:14:13 | 49645.72 | 22513.97 | 27131.75 |
  | set1::bearing_4 | 8 | 2003-10-22 12:19:13 | 49640.72 | 22513.97 | 27126.75 |
  | set1::bearing_4 | 7 | 2003-10-22 12:19:13 | 49640.72 | 22513.97 | 27126.75 |
  | set1::bearing_4 | 8 | 2003-10-22 12:24:13 | 49635.72 | 22513.97 | 27121.75 |
  | set1::bearing_4 | 7 | 2003-10-22 12:24:13 | 49635.72 | 22513.97 | 27121.75 |

**fold_3** (test bearing: set2::bearing_1)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +17658.97 min
- Late-prediction rate: 100.0%
- Channel-specific MAE: channel 1: MAE=17658.97
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set2::bearing_1 | 1 | 2004-02-19 06:02:39 | 0.00 | 22563.97 | 22563.97 |
  | set2::bearing_1 | 1 | 2004-02-19 05:52:39 | 10.00 | 22563.97 | 22553.97 |
  | set2::bearing_1 | 1 | 2004-02-19 05:42:39 | 20.00 | 22563.97 | 22543.97 |
  | set2::bearing_1 | 1 | 2004-02-19 05:32:39 | 30.00 | 22563.97 | 22533.97 |
  | set2::bearing_1 | 1 | 2004-02-19 05:22:39 | 40.00 | 22563.97 | 22523.97 |
  | set2::bearing_1 | 1 | 2004-02-19 05:12:39 | 50.00 | 22563.97 | 22513.97 |
  | set2::bearing_1 | 1 | 2004-02-19 05:02:39 | 60.00 | 22563.97 | 22503.97 |
  | set2::bearing_1 | 1 | 2004-02-19 04:52:39 | 70.00 | 22563.97 | 22493.97 |
  | set2::bearing_1 | 1 | 2004-02-19 04:42:39 | 80.00 | 22563.97 | 22483.97 |
  | set2::bearing_1 | 1 | 2004-02-19 04:32:39 | 90.00 | 22563.97 | 22473.97 |

**fold_4** (test bearing: set3::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -18753.06 min
- Late-prediction rate: 20.7%
- Channel-specific MAE: channel 3: MAE=21512.53
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set3::bearing_3 | 3 | 2004-03-04 09:27:46 | 64385.15 | 13501.17 | 50883.98 |
  | set3::bearing_3 | 3 | 2004-03-04 09:32:46 | 64380.15 | 13501.17 | 50878.98 |
  | set3::bearing_3 | 3 | 2004-03-04 09:42:46 | 64370.15 | 13501.17 | 50868.98 |
  | set3::bearing_3 | 3 | 2004-03-04 09:52:46 | 64360.15 | 13501.17 | 50858.98 |
  | set3::bearing_3 | 3 | 2004-03-04 10:02:46 | 64350.15 | 13501.17 | 50848.98 |
  | set3::bearing_3 | 3 | 2004-03-04 10:12:46 | 64340.15 | 13501.17 | 50838.98 |
  | set3::bearing_3 | 3 | 2004-03-04 10:22:46 | 64330.15 | 13501.17 | 50828.98 |
  | set3::bearing_3 | 3 | 2004-03-04 10:32:46 | 64320.15 | 13501.17 | 50818.98 |
  | set3::bearing_3 | 3 | 2004-03-04 10:42:46 | 64310.15 | 13501.17 | 50808.98 |
  | set3::bearing_3 | 3 | 2004-03-04 10:52:46 | 64300.15 | 13501.17 | 50798.98 |

### linear

**fold_1** (test bearing: set1::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -4503.49 min
- Late-prediction rate: 36.3%
- Channel-specific MAE: channel 5: MAE=12753.01, channel 6: MAE=11655.62
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_3 | 5 | 2003-11-25 23:39:56 | 0.00 | 1709537.33 | 1709537.33 |
  | set1::bearing_3 | 5 | 2003-11-25 23:19:56 | 20.00 | 1073408.50 | 1073388.50 |
  | set1::bearing_3 | 6 | 2003-11-25 23:39:56 | 0.00 | 791500.96 | 791500.96 |
  | set1::bearing_3 | 5 | 2003-11-25 23:29:56 | 10.00 | 783187.88 | 783177.88 |
  | set1::bearing_3 | 5 | 2003-11-25 23:13:21 | 26.58 | 729724.73 | 729698.15 |
  | set1::bearing_3 | 6 | 2003-11-25 23:19:56 | 20.00 | 469792.26 | 469772.26 |
  | set1::bearing_3 | 6 | 2003-11-25 23:29:56 | 10.00 | 340464.63 | 340454.63 |
  | set1::bearing_3 | 6 | 2003-11-25 23:13:21 | 26.58 | 322687.88 | 322661.30 |
  | set1::bearing_3 | 5 | 2003-11-25 15:07:32 | 512.40 | 113417.55 | 112905.15 |
  | set1::bearing_3 | 5 | 2003-11-25 13:37:32 | 602.40 | 94698.83 | 94096.43 |

**fold_2** (test bearing: set1::bearing_4)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +14250.45 min
- Late-prediction rate: 86.9%
- Channel-specific MAE: channel 7: MAE=17012.70, channel 8: MAE=13230.75
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_4 | 7 | 2003-10-22 14:04:13 | 49535.72 | 0.00 | 49535.72 |
  | set1::bearing_4 | 7 | 2003-11-19 15:46:07 | 9113.82 | 50307.31 | 41193.49 |
  | set1::bearing_4 | 8 | 2003-10-29 15:39:46 | 39360.17 | 0.00 | 39360.17 |
  | set1::bearing_4 | 7 | 2003-11-16 14:08:46 | 13531.17 | 49210.14 | 35678.97 |
  | set1::bearing_4 | 7 | 2003-11-15 09:08:46 | 15271.17 | 50846.77 | 35575.60 |
  | set1::bearing_4 | 7 | 2003-11-16 14:18:46 | 13521.17 | 48783.42 | 35262.25 |
  | set1::bearing_4 | 7 | 2003-11-16 20:28:46 | 13151.17 | 48299.95 | 35148.78 |
  | set1::bearing_4 | 7 | 2003-11-16 10:08:46 | 13771.17 | 48805.59 | 35034.42 |
  | set1::bearing_4 | 7 | 2003-11-16 13:08:46 | 13591.17 | 48468.46 | 34877.30 |
  | set1::bearing_4 | 7 | 2003-11-16 10:18:46 | 13761.17 | 48417.29 | 34656.13 |

**fold_3** (test bearing: set2::bearing_1)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +19626.12 min
- Late-prediction rate: 95.3%
- Channel-specific MAE: channel 1: MAE=19648.19
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set2::bearing_1 | 1 | 2004-02-16 07:12:39 | 4250.00 | 30885.48 | 26635.48 |
  | set2::bearing_1 | 1 | 2004-02-15 20:02:39 | 4920.00 | 31504.25 | 26584.25 |
  | set2::bearing_1 | 1 | 2004-02-15 04:52:39 | 5830.00 | 32395.46 | 26565.46 |
  | set2::bearing_1 | 1 | 2004-02-15 19:42:39 | 4940.00 | 31279.24 | 26339.24 |
  | set2::bearing_1 | 1 | 2004-02-15 09:42:39 | 5540.00 | 31502.28 | 25962.28 |
  | set2::bearing_1 | 1 | 2004-02-15 17:22:39 | 5080.00 | 30855.68 | 25775.68 |
  | set2::bearing_1 | 1 | 2004-02-16 09:42:39 | 4100.00 | 29834.50 | 25734.50 |
  | set2::bearing_1 | 1 | 2004-02-15 20:22:39 | 4900.00 | 30631.64 | 25731.64 |
  | set2::bearing_1 | 1 | 2004-02-16 19:22:39 | 3520.00 | 29185.69 | 25665.69 |
  | set2::bearing_1 | 1 | 2004-02-15 21:52:39 | 4810.00 | 30418.31 | 25608.31 |

**fold_4** (test bearing: set3::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -23671.51 min
- Late-prediction rate: 11.1%
- Channel-specific MAE: channel 3: MAE=24541.89
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set3::bearing_3 | 3 | 2004-03-04 13:22:46 | 64150.15 | 557.84 | 63592.31 |
  | set3::bearing_3 | 3 | 2004-03-04 10:22:46 | 64330.15 | 2383.90 | 61946.25 |
  | set3::bearing_3 | 3 | 2004-03-04 20:22:46 | 63730.15 | 2382.38 | 61347.77 |
  | set3::bearing_3 | 3 | 2004-03-04 15:32:46 | 64020.15 | 3455.52 | 60564.63 |
  | set3::bearing_3 | 3 | 2004-03-04 14:22:46 | 64090.15 | 3538.10 | 60552.05 |
  | set3::bearing_3 | 3 | 2004-03-04 16:42:46 | 63950.15 | 3961.84 | 59988.31 |
  | set3::bearing_3 | 3 | 2004-03-04 16:22:46 | 63970.15 | 4323.98 | 59646.17 |
  | set3::bearing_3 | 3 | 2004-03-04 16:12:46 | 63980.15 | 4400.68 | 59579.47 |
  | set3::bearing_3 | 3 | 2004-03-04 17:12:46 | 63920.15 | 4733.90 | 59186.25 |
  | set3::bearing_3 | 3 | 2004-03-04 11:52:46 | 64240.15 | 5121.50 | 59118.65 |

### random_forest

**fold_1** (test bearing: set1::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -13643.93 min
- Late-prediction rate: 13.0%
- Channel-specific MAE: channel 5: MAE=11782.88, channel 6: MAE=16550.41
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_3 | 6 | 2003-10-22 12:44:13 | 49615.72 | 10833.76 | 38781.96 |
  | set1::bearing_3 | 6 | 2003-10-22 15:14:13 | 49465.72 | 10895.27 | 38570.45 |
  | set1::bearing_3 | 6 | 2003-10-22 14:09:13 | 49530.72 | 11010.69 | 38520.03 |
  | set1::bearing_3 | 6 | 2003-10-22 15:09:13 | 49470.72 | 10959.01 | 38511.71 |
  | set1::bearing_3 | 6 | 2003-10-22 13:44:13 | 49555.72 | 11059.60 | 38496.12 |
  | set1::bearing_3 | 6 | 2003-10-22 12:29:13 | 49630.72 | 11136.76 | 38493.95 |
  | set1::bearing_3 | 6 | 2003-10-22 16:34:13 | 49385.72 | 10959.01 | 38426.71 |
  | set1::bearing_3 | 6 | 2003-10-22 14:04:13 | 49535.72 | 11136.76 | 38398.95 |
  | set1::bearing_3 | 6 | 2003-10-22 20:44:13 | 49135.72 | 10762.46 | 38373.26 |
  | set1::bearing_3 | 6 | 2003-10-22 14:19:13 | 49520.72 | 11183.35 | 38337.37 |

**fold_2** (test bearing: set1::bearing_4)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -800.61 min
- Late-prediction rate: 41.7%
- Channel-specific MAE: channel 7: MAE=10077.04, channel 8: MAE=10321.62
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_4 | 7 | 2003-10-22 13:39:13 | 49560.72 | 5775.52 | 43785.20 |
  | set1::bearing_4 | 7 | 2003-10-22 12:34:13 | 49625.72 | 8494.34 | 41131.37 |
  | set1::bearing_4 | 7 | 2003-10-22 14:04:13 | 49535.72 | 9739.04 | 39796.67 |
  | set1::bearing_4 | 7 | 2003-10-22 13:59:13 | 49540.72 | 10399.44 | 39141.27 |
  | set1::bearing_4 | 7 | 2003-10-22 12:54:13 | 49605.72 | 10784.75 | 38820.96 |
  | set1::bearing_4 | 7 | 2003-10-22 12:44:13 | 49615.72 | 11046.61 | 38569.10 |
  | set1::bearing_4 | 7 | 2003-10-22 15:29:13 | 49450.72 | 11138.24 | 38312.47 |
  | set1::bearing_4 | 7 | 2003-10-22 15:04:13 | 49475.72 | 11178.35 | 38297.36 |
  | set1::bearing_4 | 7 | 2003-10-22 12:49:13 | 49610.72 | 11353.92 | 38256.80 |
  | set1::bearing_4 | 7 | 2003-10-22 12:59:13 | 49600.72 | 11388.88 | 38211.84 |

**fold_3** (test bearing: set2::bearing_1)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +11540.27 min
- Late-prediction rate: 79.8%
- Channel-specific MAE: channel 1: MAE=11906.15
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set2::bearing_1 | 1 | 2004-02-15 19:02:39 | 4980.00 | 39604.72 | 34624.72 |
  | set2::bearing_1 | 1 | 2004-02-15 19:42:39 | 4940.00 | 39381.47 | 34441.47 |
  | set2::bearing_1 | 1 | 2004-02-15 20:22:39 | 4900.00 | 39293.39 | 34393.39 |
  | set2::bearing_1 | 1 | 2004-02-15 21:42:39 | 4820.00 | 39008.35 | 34188.35 |
  | set2::bearing_1 | 1 | 2004-02-15 20:12:39 | 4910.00 | 39052.19 | 34142.19 |
  | set2::bearing_1 | 1 | 2004-02-15 13:22:39 | 5320.00 | 39345.36 | 34025.36 |
  | set2::bearing_1 | 1 | 2004-02-14 22:12:39 | 6230.00 | 40069.20 | 33839.20 |
  | set2::bearing_1 | 1 | 2004-02-15 00:12:39 | 6110.00 | 39927.35 | 33817.35 |
  | set2::bearing_1 | 1 | 2004-02-15 16:02:39 | 5160.00 | 38955.88 | 33795.88 |
  | set2::bearing_1 | 1 | 2004-02-15 01:42:39 | 6020.00 | 39727.53 | 33707.53 |

**fold_4** (test bearing: set3::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -5923.56 min
- Late-prediction rate: 40.8%
- Channel-specific MAE: channel 3: MAE=15457.35
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set3::bearing_3 | 3 | 2004-03-04 09:42:46 | 64370.15 | 27112.65 | 37257.50 |
  | set3::bearing_3 | 3 | 2004-03-04 09:32:46 | 64380.15 | 27147.17 | 37232.98 |
  | set3::bearing_3 | 3 | 2004-03-04 09:52:46 | 64360.15 | 27149.56 | 37210.59 |
  | set3::bearing_3 | 3 | 2004-03-04 10:12:46 | 64340.15 | 27147.97 | 37192.18 |
  | set3::bearing_3 | 3 | 2004-03-04 10:32:46 | 64320.15 | 27147.37 | 37172.78 |
  | set3::bearing_3 | 3 | 2004-03-04 10:42:46 | 64310.15 | 27142.54 | 37167.61 |
  | set3::bearing_3 | 3 | 2004-03-04 09:27:46 | 64385.15 | 27232.57 | 37152.58 |
  | set3::bearing_3 | 3 | 2004-03-04 11:22:46 | 64270.15 | 27120.56 | 37149.59 |
  | set3::bearing_3 | 3 | 2004-03-04 11:32:46 | 64260.15 | 27118.21 | 37141.94 |
  | set3::bearing_3 | 3 | 2004-03-04 11:42:46 | 64250.15 | 27115.32 | 37134.83 |

### xgboost

**fold_1** (test bearing: set1::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -14897.94 min
- Late-prediction rate: 11.3%
- Channel-specific MAE: channel 5: MAE=14036.21, channel 6: MAE=16504.65
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_3 | 6 | 2003-10-22 23:44:13 | 48955.72 | 9444.58 | 39511.14 |
  | set1::bearing_3 | 6 | 2003-10-23 06:24:13 | 48555.72 | 9609.62 | 38946.09 |
  | set1::bearing_3 | 6 | 2003-10-22 22:14:13 | 49045.72 | 10104.56 | 38941.16 |
  | set1::bearing_3 | 6 | 2003-10-22 23:24:13 | 48975.72 | 10255.29 | 38720.43 |
  | set1::bearing_3 | 6 | 2003-10-22 14:49:13 | 49490.72 | 10871.14 | 38619.58 |
  | set1::bearing_3 | 6 | 2003-10-22 13:39:13 | 49560.72 | 10963.68 | 38597.03 |
  | set1::bearing_3 | 6 | 2003-10-23 01:44:13 | 48835.72 | 10242.90 | 38592.82 |
  | set1::bearing_3 | 6 | 2003-10-22 15:29:13 | 49450.72 | 10905.87 | 38544.85 |
  | set1::bearing_3 | 6 | 2003-10-22 17:14:13 | 49345.72 | 10837.78 | 38507.93 |
  | set1::bearing_3 | 6 | 2003-10-23 07:24:13 | 48495.72 | 10007.14 | 38488.58 |

**fold_2** (test bearing: set1::bearing_4)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -1213.37 min
- Late-prediction rate: 42.5%
- Channel-specific MAE: channel 7: MAE=7705.14, channel 8: MAE=7457.84
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_4 | 7 | 2003-10-22 12:34:13 | 49625.72 | 20738.09 | 28887.63 |
  | set1::bearing_4 | 7 | 2003-10-22 13:39:13 | 49560.72 | 20899.88 | 28660.84 |
  | set1::bearing_4 | 7 | 2003-10-31 16:11:44 | 36448.20 | 8191.74 | 28256.46 |
  | set1::bearing_4 | 7 | 2003-10-31 16:01:44 | 36458.20 | 9447.61 | 27010.59 |
  | set1::bearing_4 | 7 | 2003-10-22 15:29:13 | 49450.72 | 22962.29 | 26488.42 |
  | set1::bearing_4 | 8 | 2003-11-16 12:48:46 | 13611.17 | 39262.80 | 25651.63 |
  | set1::bearing_4 | 7 | 2003-10-22 14:19:13 | 49520.72 | 24179.75 | 25340.97 |
  | set1::bearing_4 | 7 | 2003-10-22 14:24:13 | 49515.72 | 24260.11 | 25255.60 |
  | set1::bearing_4 | 8 | 2003-11-16 09:08:46 | 13831.17 | 39000.98 | 25169.81 |
  | set1::bearing_4 | 7 | 2003-11-01 09:41:44 | 35398.20 | 10229.69 | 25168.51 |

**fold_3** (test bearing: set2::bearing_1)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +11546.93 min
- Late-prediction rate: 84.0%
- Channel-specific MAE: channel 1: MAE=11872.12
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set2::bearing_1 | 1 | 2004-02-15 20:52:39 | 4870.00 | 29280.10 | 24410.10 |
  | set2::bearing_1 | 1 | 2004-02-16 00:02:39 | 4680.00 | 29025.67 | 24345.67 |
  | set2::bearing_1 | 1 | 2004-02-15 01:02:39 | 6060.00 | 30267.60 | 24207.60 |
  | set2::bearing_1 | 1 | 2004-02-14 19:12:39 | 6410.00 | 30313.48 | 23903.48 |
  | set2::bearing_1 | 1 | 2004-02-16 02:32:39 | 4530.00 | 28431.05 | 23901.05 |
  | set2::bearing_1 | 1 | 2004-02-15 13:52:39 | 5290.00 | 29134.85 | 23844.85 |
  | set2::bearing_1 | 1 | 2004-02-16 01:22:39 | 4600.00 | 28382.30 | 23782.30 |
  | set2::bearing_1 | 1 | 2004-02-15 06:22:39 | 5740.00 | 29459.42 | 23719.42 |
  | set2::bearing_1 | 1 | 2004-02-15 21:22:39 | 4840.00 | 28540.08 | 23700.08 |
  | set2::bearing_1 | 1 | 2004-02-15 17:42:39 | 5060.00 | 28522.95 | 23462.95 |

**fold_4** (test bearing: set3::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -4803.68 min
- Late-prediction rate: 43.9%
- Channel-specific MAE: channel 3: MAE=15303.76
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set3::bearing_3 | 3 | 2004-03-04 12:02:46 | 64230.15 | 26284.03 | 37946.12 |
  | set3::bearing_3 | 3 | 2004-03-04 09:52:46 | 64360.15 | 26740.21 | 37619.94 |
  | set3::bearing_3 | 3 | 2004-03-04 14:12:46 | 64100.15 | 26574.96 | 37525.19 |
  | set3::bearing_3 | 3 | 2004-03-04 17:22:46 | 63910.15 | 26400.69 | 37509.46 |
  | set3::bearing_3 | 3 | 2004-03-04 10:32:46 | 64320.15 | 26925.08 | 37395.07 |
  | set3::bearing_3 | 3 | 2004-03-04 13:32:46 | 64140.15 | 26767.69 | 37372.46 |
  | set3::bearing_3 | 3 | 2004-03-04 12:42:46 | 64190.15 | 26891.73 | 37298.42 |
  | set3::bearing_3 | 3 | 2004-03-04 19:12:46 | 63800.15 | 26517.76 | 37282.39 |
  | set3::bearing_3 | 3 | 2004-03-04 10:42:46 | 64310.15 | 27051.86 | 37258.29 |
  | set3::bearing_3 | 3 | 2004-03-04 23:12:46 | 63560.15 | 26323.51 | 37236.64 |

### gbr_q

**fold_1** (test bearing: set1::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -12071.34 min
- Late-prediction rate: 17.0%
- Channel-specific MAE: channel 5: MAE=12131.41, channel 6: MAE=13327.76
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_3 | 6 | 2003-10-22 13:39:13 | 49560.72 | 12162.30 | 37398.42 |
  | set1::bearing_3 | 6 | 2003-10-22 14:09:13 | 49530.72 | 12350.65 | 37180.06 |
  | set1::bearing_3 | 6 | 2003-10-22 19:44:13 | 49195.72 | 12147.73 | 37047.99 |
  | set1::bearing_3 | 6 | 2003-10-22 14:49:13 | 49490.72 | 12474.22 | 37016.49 |
  | set1::bearing_3 | 6 | 2003-10-22 18:44:13 | 49255.72 | 12269.27 | 36986.44 |
  | set1::bearing_3 | 6 | 2003-10-22 13:04:13 | 49595.72 | 12724.66 | 36871.06 |
  | set1::bearing_3 | 6 | 2003-10-22 17:54:13 | 49305.72 | 12452.75 | 36852.96 |
  | set1::bearing_3 | 6 | 2003-10-22 22:14:13 | 49045.72 | 12260.41 | 36785.31 |
  | set1::bearing_3 | 6 | 2003-10-22 17:44:13 | 49315.72 | 12562.59 | 36753.13 |
  | set1::bearing_3 | 6 | 2003-10-23 02:24:13 | 48795.72 | 12072.95 | 36722.77 |

**fold_2** (test bearing: set1::bearing_4)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -1740.42 min
- Late-prediction rate: 51.5%
- Channel-specific MAE: channel 7: MAE=7546.26, channel 8: MAE=7335.30
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_4 | 7 | 2003-10-22 13:39:13 | 49560.72 | 8257.85 | 41302.87 |
  | set1::bearing_4 | 7 | 2003-10-22 15:29:13 | 49450.72 | 8973.83 | 40476.89 |
  | set1::bearing_4 | 7 | 2003-10-22 14:04:13 | 49535.72 | 10223.09 | 39312.62 |
  | set1::bearing_4 | 7 | 2003-10-22 12:34:13 | 49625.72 | 10354.70 | 39271.02 |
  | set1::bearing_4 | 7 | 2003-10-22 12:44:13 | 49615.72 | 10828.35 | 38787.37 |
  | set1::bearing_4 | 7 | 2003-10-22 15:04:13 | 49475.72 | 12442.81 | 37032.91 |
  | set1::bearing_4 | 7 | 2003-10-22 14:19:13 | 49520.72 | 13179.64 | 36341.07 |
  | set1::bearing_4 | 7 | 2003-10-22 14:24:13 | 49515.72 | 13418.74 | 36096.98 |
  | set1::bearing_4 | 7 | 2003-10-22 12:49:13 | 49610.72 | 14544.03 | 35066.69 |
  | set1::bearing_4 | 7 | 2003-10-22 13:44:13 | 49555.72 | 14573.86 | 34981.85 |

**fold_3** (test bearing: set2::bearing_1)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +2722.27 min
- Late-prediction rate: 80.9%
- Channel-specific MAE: channel 1: MAE=3152.73
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set2::bearing_1 | 1 | 2004-02-15 23:32:39 | 4710.00 | 13269.84 | 8559.84 |
  | set2::bearing_1 | 1 | 2004-02-15 19:42:39 | 4940.00 | 13394.23 | 8454.23 |
  | set2::bearing_1 | 1 | 2004-02-15 19:22:39 | 4960.00 | 13295.29 | 8335.29 |
  | set2::bearing_1 | 1 | 2004-02-15 18:22:39 | 5020.00 | 13245.16 | 8225.16 |
  | set2::bearing_1 | 1 | 2004-02-15 16:22:39 | 5140.00 | 13241.26 | 8101.26 |
  | set2::bearing_1 | 1 | 2004-02-15 12:32:39 | 5370.00 | 13427.92 | 8057.92 |
  | set2::bearing_1 | 1 | 2004-02-15 19:12:39 | 4970.00 | 13002.96 | 8032.96 |
  | set2::bearing_1 | 1 | 2004-02-15 19:32:39 | 4950.00 | 12916.47 | 7966.47 |
  | set2::bearing_1 | 1 | 2004-02-15 12:42:39 | 5360.00 | 13260.13 | 7900.13 |
  | set2::bearing_1 | 1 | 2004-02-15 08:12:39 | 5630.00 | 13479.21 | 7849.21 |

**fold_4** (test bearing: set3::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -1496.57 min
- Late-prediction rate: 48.1%
- Channel-specific MAE: channel 3: MAE=14989.28
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set3::bearing_3 | 3 | 2004-03-04 18:12:46 | 63860.15 | 30750.65 | 33109.50 |
  | set3::bearing_3 | 3 | 2004-04-16 02:02:55 | 2910.00 | 35637.60 | 32727.60 |
  | set3::bearing_3 | 3 | 2004-04-15 22:22:55 | 3130.00 | 35578.69 | 32448.69 |
  | set3::bearing_3 | 3 | 2004-03-05 13:22:46 | 62710.15 | 30342.93 | 32367.22 |
  | set3::bearing_3 | 3 | 2004-03-05 09:32:46 | 62940.15 | 30587.57 | 32352.58 |
  | set3::bearing_3 | 3 | 2004-03-05 10:12:46 | 62900.15 | 30573.10 | 32327.05 |
  | set3::bearing_3 | 3 | 2004-03-06 01:52:46 | 61960.15 | 29645.61 | 32314.54 |
  | set3::bearing_3 | 3 | 2004-03-05 05:42:46 | 63170.15 | 30875.76 | 32294.39 |
  | set3::bearing_3 | 3 | 2004-03-05 12:32:46 | 62760.15 | 30627.37 | 32132.78 |
  | set3::bearing_3 | 3 | 2004-04-16 01:22:55 | 2950.00 | 35068.81 | 32118.81 |

### xgboost_q

**fold_1** (test bearing: set1::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -12156.96 min
- Late-prediction rate: 16.4%
- Channel-specific MAE: channel 5: MAE=12197.51, channel 6: MAE=13340.54
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_3 | 6 | 2003-10-22 13:39:13 | 49560.72 | 12619.81 | 36940.90 |
  | set1::bearing_3 | 6 | 2003-10-22 14:09:13 | 49530.72 | 13026.02 | 36504.70 |
  | set1::bearing_3 | 6 | 2003-10-22 15:37:48 | 49442.13 | 12990.57 | 36451.56 |
  | set1::bearing_3 | 6 | 2003-10-22 22:14:13 | 49045.72 | 12707.99 | 36337.73 |
  | set1::bearing_3 | 6 | 2003-10-22 17:04:13 | 49355.72 | 13117.62 | 36238.10 |
  | set1::bearing_3 | 6 | 2003-10-22 17:14:13 | 49345.72 | 13152.06 | 36193.66 |
  | set1::bearing_3 | 6 | 2003-10-22 15:29:13 | 49450.72 | 13269.08 | 36181.63 |
  | set1::bearing_3 | 6 | 2003-10-22 13:44:13 | 49555.72 | 13421.73 | 36133.99 |
  | set1::bearing_3 | 6 | 2003-10-22 14:59:13 | 49480.72 | 13351.46 | 36129.25 |
  | set1::bearing_3 | 6 | 2003-10-22 17:34:13 | 49325.72 | 13212.20 | 36113.52 |

**fold_2** (test bearing: set1::bearing_4)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -4296.02 min
- Late-prediction rate: 37.1%
- Channel-specific MAE: channel 7: MAE=7969.88, channel 8: MAE=7016.75
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set1::bearing_4 | 7 | 2003-10-22 14:04:13 | 49535.72 | 7688.60 | 41847.11 |
  | set1::bearing_4 | 7 | 2003-10-22 13:39:13 | 49560.72 | 11720.37 | 37840.35 |
  | set1::bearing_4 | 7 | 2003-10-22 13:59:13 | 49540.72 | 12579.64 | 36961.07 |
  | set1::bearing_4 | 8 | 2003-10-23 10:14:13 | 48325.72 | 11441.08 | 36884.64 |
  | set1::bearing_4 | 7 | 2003-10-22 12:34:13 | 49625.72 | 13446.61 | 36179.10 |
  | set1::bearing_4 | 7 | 2003-10-22 14:24:13 | 49515.72 | 13479.35 | 36036.36 |
  | set1::bearing_4 | 7 | 2003-10-22 15:04:13 | 49475.72 | 13851.28 | 35624.44 |
  | set1::bearing_4 | 7 | 2003-10-22 12:49:13 | 49610.72 | 14035.79 | 35574.92 |
  | set1::bearing_4 | 7 | 2003-10-22 14:19:13 | 49520.72 | 14188.71 | 35332.01 |
  | set1::bearing_4 | 7 | 2003-10-22 14:09:13 | 49530.72 | 14561.78 | 34968.93 |

**fold_3** (test bearing: set2::bearing_1)
- Systematic bias: OVER-predicts (late warning, dangerous) — mean signed error = +3590.90 min
- Late-prediction rate: 89.4%
- Channel-specific MAE: channel 1: MAE=3696.32
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set2::bearing_1 | 1 | 2004-02-15 19:42:39 | 4940.00 | 16534.16 | 11594.16 |
  | set2::bearing_1 | 1 | 2004-02-15 01:42:39 | 6020.00 | 17050.23 | 11030.23 |
  | set2::bearing_1 | 1 | 2004-02-15 19:02:39 | 4980.00 | 15956.46 | 10976.46 |
  | set2::bearing_1 | 1 | 2004-02-15 21:42:39 | 4820.00 | 15464.82 | 10644.82 |
  | set2::bearing_1 | 1 | 2004-02-15 15:22:39 | 5200.00 | 15776.51 | 10576.51 |
  | set2::bearing_1 | 1 | 2004-02-15 19:22:39 | 4960.00 | 15490.97 | 10530.97 |
  | set2::bearing_1 | 1 | 2004-02-16 10:02:39 | 4080.00 | 14551.18 | 10471.18 |
  | set2::bearing_1 | 1 | 2004-02-14 23:32:39 | 6150.00 | 16243.85 | 10093.85 |
  | set2::bearing_1 | 1 | 2004-02-15 22:02:39 | 4800.00 | 14865.96 | 10065.96 |
  | set2::bearing_1 | 1 | 2004-02-15 11:22:39 | 5440.00 | 15484.69 | 10044.69 |

**fold_4** (test bearing: set3::bearing_3)
- Systematic bias: UNDER-predicts (early warning, conservative) — mean signed error = -6227.44 min
- Late-prediction rate: 40.2%
- Channel-specific MAE: channel 3: MAE=15555.94
- Largest residuals (top 10):

  | unit_id | channel | timestamp | actual RUL | predicted RUL | abs residual |
  |---------|---------|-----------|-----------:|---------------:|-------------:|
  | set3::bearing_3 | 3 | 2004-03-04 14:12:46 | 64100.15 | 24075.02 | 40025.13 |
  | set3::bearing_3 | 3 | 2004-03-04 10:42:46 | 64310.15 | 24378.40 | 39931.75 |
  | set3::bearing_3 | 3 | 2004-03-04 14:42:46 | 64070.15 | 24362.17 | 39707.98 |
  | set3::bearing_3 | 3 | 2004-03-04 21:12:46 | 63680.15 | 24294.18 | 39385.97 |
  | set3::bearing_3 | 3 | 2004-03-04 21:32:46 | 63660.15 | 24312.60 | 39347.55 |
  | set3::bearing_3 | 3 | 2004-03-05 00:32:46 | 63480.15 | 24382.70 | 39097.45 |
  | set3::bearing_3 | 3 | 2004-03-04 11:12:46 | 64280.15 | 25234.21 | 39045.94 |
  | set3::bearing_3 | 3 | 2004-03-04 14:32:46 | 64080.15 | 25052.67 | 39027.48 |
  | set3::bearing_3 | 3 | 2004-03-04 13:32:46 | 64140.15 | 25298.78 | 38841.37 |
  | set3::bearing_3 | 3 | 2004-03-04 11:22:46 | 64270.15 | 25514.67 | 38755.48 |

---

_Generated by Phase 6 pipeline. Do not edit manually._