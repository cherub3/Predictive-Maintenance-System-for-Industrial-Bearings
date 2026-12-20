# Predictive Maintenance System for Industrial Bearings

<p class="lead">An 8-stage Python pipeline that reads raw vibration from NASA's IMS bearing tests, predicts each bearing's remaining useful life (RUL), and turns that into ranked maintenance advice on a dashboard. Models are tested on bearings they never saw, and no model has passed the promotion rules yet.</p>

<p class="meta">Updated 20 December 2026. Built from <code>reports/RUL_project_report.md</code> by <code>reports/build_project_report.py</code>. File names in <code>code style</code> are the sources of the numbers.</p>

## 1. The problem in plain words

- A **bearing** lets a shaft spin smoothly. Motors, pumps, turbines and gearboxes all depend on them.
- Damage starts as a tiny crack and grows. When the bearing breaks, the machine stops without warning.
- **Unplanned downtime** is expensive: lost production, emergency repairs and damage to nearby parts.
- Maintenance teams need **warning**: enough time to plan a repair before the failure.

| Strategy | What it does | Downside | Everyday analogy |
|---|---|---|---|
| **Reactive** | Fix it after it breaks | Unplanned downtime, collateral damage | Change tyres after a blow-out |
| **Preventive** | Replace on a fixed schedule | Replaces healthy parts; misses early failures | New tyres every 6 months, worn or not |
| **Predictive** (this project) | Replace when measurements say so | Needs sensors, data and a trustworthy model | Change tyres when the tread gauge says "worn" |

## 2. The idea of the solution

As a bearing wears, it starts to "click" and shake in a particular way, and a sensor records it. The system turns each recording into numbers (features), predicts how long the bearing has left, and tells the team what to do and how urgently. It is like a doctor who listens to a heartbeat every 10 minutes and learns what "getting worse" sounds like.

## 3. Results at a glance

| Number | What it means | Honest caveat |
|---|---|---|
| **9,463** recordings | Checked across 3 test runs, with 0 missing and 0 corrupted (`quality_report.md`) | 2 dead-sensor recordings are excluded |
| **4** failed bearings | From **3 independent runs** (`split_summary.md`) | Very few; 8 other bearings never failed |
| **9/9** leakage checks | All passed (`leakage_report.md`) | 7 stop the pipeline; 2 are informational |
| **653.06 min** | Random Forest's near-failure error, against 21,758.28 for the `mean` baseline (`model_selection_report_ED-007.md`) | Too often late on Set 2, so not promoted |
| **0** models promoted | Under ED-007 and ED-008 | The `mean` baseline stays only as a fallback |
| **11,617** recommendations | One per failed bearing per recording (`decision_report.md`) | All from the fallback, so they give no real warning |
| **316** tests | Automated suite, all passing (`pytest tests/`) | Tests that need the NASA data skip when it is absent |

<div class="say" markdown="1">

**The 30-second explanation.** "I built an end-to-end predictive-maintenance pipeline on NASA's IMS bearing dataset, from 9,463 raw recordings to recommendations on a five-persona dashboard. I tested models by holding out one whole bearing at a time. Near failure, Random Forest's error was 653.06 minutes, against 21,758.28 for the baseline. But on one run it predicted too much remaining life 79.8% of the time. My pre-registered rules cap that at 50%, so I promoted no model."

</div>

<div class="page-break"></div>

## 4. The data: NASA IMS bearing dataset

- **Test rig:** four Rexnord ZA-2115 bearings on one shaft at 2,000 rpm, run until something broke.
- **Recordings:** a snapshot about every 10 minutes, with 20,480 samples at 20 kHz from each sensor.
- **Three test runs:** 2,156 + 984 + 6,323 = 9,463 recordings. One more dead file at the end of Set 3 was already left out.
- **Why only 4 usable failures:** 12 bearings were tested and 4 failed. The other 8 were still running when the test stopped, so their true end is unknown ("censored") and they cannot be labelled.

![Data timeline](figures/project_report/timeline.png)

<p class="cap"><b>Fig 1. The three runs.</b> Set 2 is short: its failed bearing lasted 9,810 minutes (6.81 days) once the dead recordings are excluded.</p>

**Dead-sensor exclusion (ED-009).** The last two Set 2 recordings were made after the sensors went silent: the loudest channel has RMS 0.004018 and 0.002124 (`excluded_recordings.csv`). The second was being labelled as the moment of failure. Validation now excludes any recording whose loudest channel is below 0.01, which leaves **15,929 labelled rows**.

## 5. How it is built

![Pipeline](figures/project_report/pipeline.png)

<p class="cap"><b>Fig 2. The 8 stages.</b> Each stage hands over files to the next, and stops if its input check fails. One command runs them all: <code>python -m src.run_all</code>.</p>

1. **Ingestion** lists every file and reads its date. **Validation** flags gaps and excludes dead recordings.
2. **Signal analysis** turns each wave into a spectrum. The bearing's geometry says where faults show up: outer race 236.4 Hz, inner race 296.9 Hz, ball 139.9 Hz.
3. **Features:** 14 per channel. 3 time-domain (RMS, kurtosis, crest factor), 5 frequency, 3 envelope and 3 trend.
4. **Labels:** RUL = failure time − recording time, in minutes. "Near failure" means RUL ≤ 1,440 minutes (24 hours).
5. **Models:** `mean` and `median` baselines, linear, Random Forest, XGBoost and two quantile models, all with fixed settings.
6. **Decisions:** predicted RUL sets a risk tier: CRITICAL ≤ 2 days, HIGH ≤ 5, MEDIUM ≤ 14, LOW ≤ 30, otherwise HEALTHY. Each tier maps to an action, a confidence and a priority from 1 (now) to 5 (can wait). These limits still need approval from a reliability engineer.

<div class="page-break"></div>

## 6. From raw signal to recommendation

![Raw signal and spectrum](figures/project_report/signal.png)

<p class="cap"><b>Fig 3. Set 3, bearing 3: first and last recordings.</b> RMS rises from 0.066 g (healthy) to 0.759 g (failing).</p>

![Feature trend](figures/project_report/trend.png)

<p class="cap"><b>Fig 4. Feature trend toward failure.</b> RMS and kurtosis stay flat for weeks and then jump (kurtosis peaks at 16.75). Most of the warning comes late.</p>

**Worked example: Set 1, bearing 3, its last recording (2003-11-25 23:39:56)**

| Step | Value |
|---|---|
| Features (channel 5) | RMS 0.594 g (0.129 g in the first recording); kurtosis 5.90 (0.41 in the first) |
| True label | RUL = 0 minutes: the bearing failed here |
| Fallback baseline | Predicts 25,046.59 min → LOW → ROUTINE_MONITORING, priority 5, confidence LOW |
| XGBoost (not promoted) | Predicts 3,859.48 and 1,636.01 min on its two channels. The lower one falls in the CRITICAL tier |

<p class="cap">Predictions: <code>fold_predictions_ED-008.parquet</code>. The baseline predicts one constant per bearing, so it cannot see the failure coming.</p>

<div class="cards" markdown="1">
<div markdown="1">**RMS**: the average energy of the vibration. How loud the shaking is overall.</div>
<div markdown="1">**Kurtosis**: how spiky the signal is. Sudden claps in a quiet room.</div>
<div markdown="1">**Envelope analysis**: tracks the rhythm of repeated impacts to find fault frequencies.</div>
<div markdown="1">**Baseline**: a simple model that every real model must beat, such as "always predict the average RUL".</div>
<div markdown="1">**Random Forest / XGBoost**: many decision trees voting, or built to fix each other's mistakes.</div>
<div markdown="1">**Quantile model**: trained to predict on the low side, because over-estimating life is the costlier mistake.</div>
</div>

<div class="page-break"></div>

## 7. Why it was built this way

**Leave-One-Bearing-Out (LOBO), not a random split.** Each fold trains on three failed bearings and tests on the fourth. A random split puts recordings made minutes apart on both sides, so the model has nearly seen the answer.

| XGBoost, same settings, seed 42 | Average error (min) |
|---|---:|
| Random 75/25 split of the 15,929 rows | 4,517.96 |
| LOBO, the honest test | 12,506.95 |

<p class="cap">The random split makes the same model look 2.77 times better. Measured again on the current data (<code>random_split_comparison.md</code>). An October comparison could not be reproduced exactly, so only the new measurement is given.</p>

![LOBO folds](figures/project_report/lobo.png)

<p class="cap"><b>Fig 5. The four folds.</b> Folds 1 and 2 test two bearings from the same Set 1 run, so ED-007 counts them as one run.</p>

<div class="two" markdown="1">
<div class="box" markdown="1">

**Bug story 1: the FFT threw away 90% of each signal**

1. **What broke:** the spectrum used only the first 2,048 of 20,480 samples, so its bins were 9.77 Hz wide.
2. **Fix:** the FFT now uses the full recording, with 0.977 Hz bins. Envelope analysis was rebuilt too.
3. **How it stays fixed:** automated tests.

(`ENGINEERING_DECISIONS.md`, ED-002 and ED-003)

</div>
<div class="box" markdown="1">

**Bug story 2: NASA's missing two weeks**

1. **What broke:** the bundled README ends Set 3 on 2004-04-04, after 4,448 files. The download has 6,324.
2. **Evidence:** at the README's end, bearing 3 is still healthy (RMS 0.070 g).
3. **Fix:** the real failure is on 2004-04-18, at RMS 0.759 g.

(`ENGINEERING_DECISIONS.md`, ED-005)

</div>
</div>

![FFT fix](figures/project_report/fft_fix.png)

<p class="cap"><b>Fig 6. Why bin width matters.</b> Envelope spectrum of Set 3 bearing 3's last recording, at the old and new resolution. The shaded band is where the pipeline measures outer-race energy, 236.4 ± 5 Hz. The sharp peak is at 230.47 Hz, just outside it.</p>

<div class="page-break"></div>

## 8. Model results and the two decisions

The rules were fixed before each run. A model must pass **all three gates**:

- **G1:** near-failure error lower than both baselines in every run.
- **G2:** late (predicting too much life) at most 50% of the time in every run.
- **G3:** whole-life error, averaged over the runs, no higher than `mean`.

| Model | Near-failure error, Set 1 / 2 / 3 (min) | Late rate, Set 1 / 2 / 3 | G1 | G2 | G3 |
|---|---|---|---|---|---|
| `mean` (fallback) | 24,453.75 / 23,924.11 / 16,896.98 | 71.6% / 100.0% / 27.2% | – | – | – |
| Linear | 55,752.67 / 7,023.70 / 5,501.37 | 61.6% / 95.3% / 11.1% | Fail | Fail | Fail |
| Random Forest | 874.06 / 875.07 / 210.03 | 27.3% / **79.8%** / 40.8% | Pass | **Fail** | Pass |
| XGBoost | 2,204.52 / 1,223.52 / 1,269.91 | 26.9% / **84.0%** / 43.9% | Pass | **Fail** | Pass |
| `gbr_q` (ED-008) | 867.89 / 1,856.51 / 516.84 | 34.2% / **80.9%** / 48.1% | Pass | **Fail** | Pass |
| `xgboost_q` (ED-008) | 701.57 / 944.82 / 454.81 | 26.7% / **89.4%** / 40.2% | Pass | **Fail** | Pass |

<p class="cap">Sources: <code>model_selection_report_ED-007.md</code> and <code>model_selection_report_ED-008.md</code>.</p>

- **ED-007: no model promoted.** `mean` is kept as a fallback, not because it is safe: it would fail G2 itself.
- **ED-008: no model promoted.** Two quantile models were added to cut late predictions. On Set 2 they were late about as often, but by less: 2,722.27 and 3,590.90 minutes on average, against 11,546.93 for XGBoost (`evaluation_report.md`).
- **Neither was a blind test.** Earlier results on the same bearings were known when the rules were written.

![Near-failure error and late rate](figures/project_report/results.png)

<p class="cap"><b>Fig 7. Accurate near failure, but late on Set 2.</b> The dashed line is the 50% cap.</p>

## 9. Limits and next steps

| Limit | Next step |
|---|---|
| Only 4 failures from 3 runs of one lab rig | More run-to-failure data, ideally from a real plant |
| No model passes, so there is no useful warning. Lead time and false alarms: not measured | Test on new bearings, not more attempts on these four |
| Risk-tier limits are engineering placeholders | Review by a reliability engineer |
| The ±5 Hz fault band narrowly misses the peak in Fig 6 | Test a wider band, under new pre-set rules |
| The GitHub Actions test workflow has not run yet | It runs on the first push |

<div class="say" markdown="1">

**The longer explanation.** "Only four bearings failed in NASA's data, so I was careful about testing. I found an FFT bug that used 10% of each signal, two missing weeks in NASA's notes, and two dead recordings, one of them labelled as the moment of failure. Near failure, the tree models are far more accurate than the baseline, but on Set 2 they predict too much remaining life. I wrote the promotion rules down first, ran them once, and accepted the answer: no model is ready. The next step is more failure data."

</div>
