# Phase 6 — Feature Importance Report

> **SHAP governance (architecture §11a):** SHAP is used ONLY for model interpretation. It is computed after model selection and is never used to choose between candidate models. Observations below are for human review only.

---

## xgboost

### Permutation Importance (primary, out-of-sample)

| Feature | Importance (mean MAE increase) |
|---------|-------------------------------:|
| fd_band_energy_1000_5000 | 1994.2665 |
| trend_rms_variance | 126.9445 |
| fd_spectral_entropy | 96.7238 |
| fd_spectral_centroid | 63.9565 |
| td_kurtosis | 50.4407 |
| td_rms | 32.4900 |
| env_bsf_energy | 27.5969 |
| trend_rms_slope | 26.7704 |
| fd_band_energy_0_1000 | 20.5657 |
| env_bpfi_energy | -7.8261 |

### Native Model Importance (cross-check)

| Feature | Native Importance |
|---------|-------------------:|
| fd_band_energy_1000_5000 | 0.4282 |
| td_rms | 0.1584 |
| fd_band_energy_0_1000 | 0.0984 |
| fd_spectral_entropy | 0.0807 |
| td_kurtosis | 0.0683 |
| fd_band_energy_5000_10000 | 0.0352 |
| fd_spectral_centroid | 0.0311 |
| trend_rms_variance | 0.0252 |
| env_bsf_energy | 0.0186 |
| td_crest_factor | 0.0163 |

### SHAP Global Ranking (mean |SHAP|)

| Feature | Mean |SHAP| |
|---------|------------:|
| fd_band_energy_1000_5000 | 16042.9043 |
| fd_spectral_entropy | 3860.1748 |
| td_kurtosis | 2655.3286 |
| td_rms | 2553.5122 |
| fd_band_energy_0_1000 | 1672.2108 |
| fd_band_energy_5000_10000 | 1491.9873 |
| fd_spectral_centroid | 873.1130 |
| env_bsf_energy | 578.2410 |
| trend_rms_slope | 435.5618 |
| trend_rms_variance | 399.1017 |

### SHAP Local Examples (near-failure region)

- **set1::bearing_3** (fold fold_1, channel 5, actual RUL=1432.4 min): fd_band_energy_1000_5000=-22301.25, td_kurtosis=+7741.31, td_rms=-6168.57, fd_spectral_entropy=-3029.77, fd_band_energy_5000_10000=+2001.60
- **set1::bearing_3** (fold fold_1, channel 5, actual RUL=1422.4 min): fd_band_energy_1000_5000=-21250.97, td_rms=-5824.64, td_kurtosis=+4860.67, fd_spectral_entropy=-2213.12, fd_band_energy_5000_10000=+1650.97
- **set1::bearing_3** (fold fold_1, channel 5, actual RUL=772.4 min): fd_band_energy_1000_5000=-22725.03, td_kurtosis=+7844.05, td_rms=-6218.36, fd_spectral_entropy=-2993.72, fd_band_energy_5000_10000=+2047.70
- **set1::bearing_3** (fold fold_1, channel 5, actual RUL=762.4 min): fd_band_energy_1000_5000=-22575.54, td_kurtosis=+8097.84, td_rms=-6201.50, fd_spectral_entropy=-2926.06, fd_band_energy_5000_10000=+2102.85
- **set1::bearing_3** (fold fold_1, channel 5, actual RUL=752.4 min): fd_band_energy_1000_5000=-22703.12, td_kurtosis=+7822.85, td_rms=-6256.52, fd_spectral_entropy=-2949.52, fd_band_energy_5000_10000=+2084.44

## gbr_q

### Permutation Importance (primary, out-of-sample)

| Feature | Importance (mean MAE increase) |
|---------|-------------------------------:|
| fd_band_energy_1000_5000 | 2122.9887 |
| td_rms | 248.6875 |
| td_kurtosis | 209.8430 |
| fd_spectral_entropy | 128.1703 |
| fd_band_energy_0_1000 | 44.7801 |
| trend_rms_variance | 37.2970 |
| fd_band_energy_5000_10000 | 30.9203 |
| trend_rms_slope | 10.7849 |
| env_bsf_energy | 7.3014 |
| env_bpfi_energy | 3.6827 |

### Native Model Importance (cross-check)

| Feature | Native Importance |
|---------|-------------------:|
| fd_band_energy_1000_5000 | 0.4704 |
| td_rms | 0.1151 |
| fd_spectral_centroid | 0.1052 |
| fd_band_energy_5000_10000 | 0.0747 |
| fd_spectral_entropy | 0.0729 |
| td_kurtosis | 0.0660 |
| fd_band_energy_0_1000 | 0.0273 |
| trend_rms_variance | 0.0150 |
| td_crest_factor | 0.0140 |
| env_bpfo_energy | 0.0130 |

## random_forest

### Permutation Importance (primary, out-of-sample)

| Feature | Importance (mean MAE increase) |
|---------|-------------------------------:|
| fd_band_energy_1000_5000 | 2995.9315 |
| td_rms | 118.7586 |
| fd_band_energy_0_1000 | 49.8011 |
| env_bsf_energy | 14.8438 |
| fd_spectral_entropy | 0.6610 |
| env_bpfi_energy | -0.7080 |
| td_crest_factor | -3.0085 |
| fd_spectral_centroid | -5.4084 |
| trend_rms_slope | -6.5489 |
| env_bpfo_energy | -39.3228 |

### Native Model Importance (cross-check)

| Feature | Native Importance |
|---------|-------------------:|
| fd_band_energy_1000_5000 | 0.7750 |
| td_kurtosis | 0.0948 |
| fd_band_energy_0_1000 | 0.0472 |
| fd_spectral_entropy | 0.0212 |
| fd_band_energy_5000_10000 | 0.0167 |
| td_rms | 0.0143 |
| fd_spectral_centroid | 0.0130 |
| trend_kurtosis_slope | 0.0052 |
| trend_rms_variance | 0.0046 |
| td_crest_factor | 0.0022 |

### SHAP Global Ranking (mean |SHAP|)

| Feature | Mean |SHAP| |
|---------|------------:|
| fd_band_energy_1000_5000 | 18464.7768 |
| td_kurtosis | 2911.0529 |
| fd_spectral_entropy | 2671.4471 |
| fd_band_energy_0_1000 | 1326.3653 |
| fd_spectral_centroid | 1323.9567 |
| fd_band_energy_5000_10000 | 1276.5063 |
| td_rms | 832.2995 |
| trend_kurtosis_slope | 187.3779 |
| trend_rms_variance | 138.4418 |
| env_bsf_energy | 105.6585 |

### SHAP Local Examples (near-failure region)

- **set1::bearing_3** (fold fold_1, channel 5, actual RUL=1432.4 min): fd_band_energy_1000_5000=-23623.73, td_kurtosis=+4560.69, td_rms=-1129.92, td_crest_factor=-548.04, fd_band_energy_5000_10000=+507.62
- **set1::bearing_3** (fold fold_1, channel 5, actual RUL=1422.4 min): fd_band_energy_1000_5000=-26454.55, td_kurtosis=+3785.75, fd_band_energy_5000_10000=+734.49, fd_spectral_centroid=-608.80, td_rms=-399.23
- **set1::bearing_3** (fold fold_1, channel 5, actual RUL=772.4 min): fd_band_energy_1000_5000=-23655.85, td_kurtosis=+4587.33, td_rms=-1128.91, td_crest_factor=-643.61, fd_band_energy_5000_10000=+519.81
- **set1::bearing_3** (fold fold_1, channel 5, actual RUL=762.4 min): fd_band_energy_1000_5000=-23394.79, td_kurtosis=+5142.10, td_rms=-1205.93, td_crest_factor=-635.30, fd_band_energy_5000_10000=+537.37
- **set1::bearing_3** (fold fold_1, channel 5, actual RUL=752.4 min): fd_band_energy_1000_5000=-23575.05, td_kurtosis=+4777.93, td_rms=-1139.17, td_crest_factor=-644.10, fd_band_energy_5000_10000=+521.91

## xgboost_q

### Permutation Importance (primary, out-of-sample)

| Feature | Importance (mean MAE increase) |
|---------|-------------------------------:|
| fd_band_energy_1000_5000 | 1956.9271 |
| td_rms | 257.6554 |
| td_kurtosis | 198.9424 |
| fd_spectral_entropy | 129.9864 |
| trend_rms_variance | 118.7484 |
| fd_band_energy_0_1000 | 28.4221 |
| env_bsf_energy | 11.7914 |
| trend_kurtosis_slope | 10.3682 |
| trend_rms_slope | 7.3729 |
| fd_spectral_centroid | 6.7017 |

### Native Model Importance (cross-check)

| Feature | Native Importance |
|---------|-------------------:|
| fd_band_energy_1000_5000 | 0.2684 |
| td_rms | 0.1438 |
| fd_spectral_entropy | 0.1095 |
| fd_spectral_centroid | 0.1070 |
| fd_band_energy_5000_10000 | 0.0819 |
| td_kurtosis | 0.0572 |
| fd_band_energy_0_1000 | 0.0468 |
| trend_rms_variance | 0.0410 |
| env_bpfo_energy | 0.0330 |
| td_crest_factor | 0.0317 |

## linear

### Permutation Importance (primary, out-of-sample)

| Feature | Importance (mean MAE increase) |
|---------|-------------------------------:|
| td_rms | 7047.8488 |
| fd_band_energy_1000_5000 | 2470.4435 |
| fd_spectral_entropy | 1348.0596 |
| fd_band_energy_5000_10000 | 1226.6245 |
| fd_spectral_centroid | 319.0546 |
| td_crest_factor | 214.9761 |
| td_kurtosis | 69.1322 |
| trend_rms_slope | 66.6311 |
| fd_band_energy_0_1000 | 39.6918 |
| trend_kurtosis_slope | 5.2632 |

### Native Model Importance (cross-check)

| Feature | Native Importance |
|---------|-------------------:|
| td_rms | 29651.8690 |
| fd_spectral_entropy | 20696.7312 |
| fd_band_energy_1000_5000 | 11248.0358 |
| fd_band_energy_5000_10000 | 9484.6493 |
| fd_spectral_centroid | 5274.5112 |
| fd_band_energy_0_1000 | 4444.4075 |
| env_bpfo_energy | 3882.6964 |
| td_crest_factor | 2198.7441 |
| env_bpfi_energy | 2007.1185 |
| td_kurtosis | 1733.5116 |

---

**n=4 caveat:** importance rankings are derived from 4 fold(s) and are indicative of mechanism, not statistically stable rankings (architecture §11).

_Generated by Phase 6 pipeline. Do not edit manually._