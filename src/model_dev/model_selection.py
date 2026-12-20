"""Model promotion and selection under ED-007
(docs/preregistration/ED-007.md), plus refit-for-handoff (architecture §8.4).

This module NEVER imports `shap_analysis` and takes only an `EvaluationResult`
(metrics) as input — SHAP outputs cannot reach model selection because there
is no parameter through which they could be passed (architecture §11a
governance, enforced structurally, not by convention).
"""

import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

from src.model_dev.baseline_models import fit_linear_baseline, fit_mean_baseline, fit_median_baseline
from src.model_dev.cross_validation import CVResults, CANDIDATE_ORDER
from src.model_dev.evaluation import EvaluationResult, ModelEvaluation
from src.model_dev.model_trainer import train_candidate
from src.model_dev.preprocessing import FittedPreprocessor, fit_train_preprocessor, transform_features

NON_BASELINE_CANDIDATES = ["linear"] + CANDIDATE_ORDER


# ED-007 section 5: an unpromoted pipeline falls back to this model.
FALLBACK_MODEL = "mean"


@dataclass
class RunScores:
    """One model's scores on one independent rig run (ED-007 section 4)."""

    near_failure_mae: float
    late_prediction_rate: float
    mae: float


@dataclass
class PromotionDecision:
    """ED-007 outcome for one candidate: promotable only if every gate holds."""

    model_name: str
    promoted: bool
    reasons: List[str] = field(default_factory=list)


@dataclass
class PromotionLedger:
    """ED-007 decisions for every candidate."""

    decisions: Dict[str, PromotionDecision] = field(default_factory=dict)


@dataclass
class SelectionResult:
    """The selected model and how it was reached."""

    selected_model: str
    hard_gate_survivors: List[str]
    rationale: List[str]
    resolved_at_priority: int
    resolved_by: str


def score_by_run(model_eval: ModelEvaluation) -> Dict[str, RunScores]:
    """Average folds that test bearings from the same rig run, so each run counts once.

    The run is the dataset part of the held-out unit id ("set1::bearing_3" -> "set1").
    """
    folds_by_run: Dict[str, list] = {}
    for fm in model_eval.fold_metrics.values():
        folds_by_run.setdefault(fm.test_bearing.split("::")[0], []).append(fm.metrics)
    return {
        run: RunScores(
            near_failure_mae=float(np.mean([m.near_failure_mae for m in folds])),
            late_prediction_rate=float(np.mean([m.late_prediction_rate for m in folds])),
            mae=float(np.mean([m.mae for m in folds])),
        )
        for run, folds in sorted(folds_by_run.items())
    }


def _average(scores: Dict[str, RunScores], metric: str) -> float:
    return float(np.mean([getattr(s, metric) for s in scores.values()]))


def apply_promotion_criteria(
    evaluation_result: EvaluationResult, config: Dict[str, Any], logger: logging.Logger
) -> PromotionLedger:
    """Apply the three ED-007 gates to every candidate. All must hold.

      G1. Near-failure MAE is lower than both `mean` and `median` in every run.
      G2. Late-prediction rate is at most the cap in every run.
      G3. Whole-life MAE, averaged over runs, is no higher than that of `mean`.

    A missing (NaN) score fails its gate.

    Args:
        evaluation_result: Output of `evaluation.evaluate_cv_results`.
        config: Full project configuration dictionary.
        logger: Pipeline logger.

    Returns:
        PromotionLedger with one PromotionDecision per candidate.
    """
    cap = config["model_dev"]["promotion"]["max_late_prediction_rate"]
    evaluations = evaluation_result.model_evaluations
    baselines = {name: score_by_run(evaluations[name]) for name in ("mean", "median")}
    fallback_mae = _average(baselines[FALLBACK_MODEL], "mae")

    ledger = PromotionLedger()
    for name in NON_BASELINE_CANDIDATES:
        if name not in evaluations:
            continue
        scores = score_by_run(evaluations[name])

        g1_failed = [
            f"{run} vs {baseline}" for run, s in scores.items() for baseline, b in baselines.items()
            if not s.near_failure_mae < b[run].near_failure_mae
        ]
        g2_failed = [
            f"{run} ({s.late_prediction_rate:.1%})" for run, s in scores.items()
            if not s.late_prediction_rate <= cap
        ]
        mae = _average(scores, "mae")
        g3_passed = mae <= fallback_mae

        reasons = [
            "G1 FAIL: near-failure MAE not lower than the baseline: " + ", ".join(g1_failed) if g1_failed
            else "G1 PASS: near-failure MAE lower than mean and median in every run",
            f"G2 FAIL: late-prediction rate above {cap:.0%}: " + ", ".join(g2_failed) if g2_failed
            else f"G2 PASS: late-prediction rate at most {cap:.0%} in every run",
            f"G3 {'PASS' if g3_passed else 'FAIL'}: whole-life MAE {mae:,.2f} min vs "
            f"{fallback_mae:,.2f} min for {FALLBACK_MODEL}",
        ]
        promoted = not g1_failed and not g2_failed and g3_passed
        ledger.decisions[name] = PromotionDecision(name, promoted, reasons)
        logger.info("ED-007 gates [%s]: %s", name, "PASS" if promoted else "FAIL")

    return ledger


def select_best_model(
    evaluation_result: EvaluationResult,
    promotion_ledger: PromotionLedger,
    config: Dict[str, Any],
    logger: logging.Logger,
) -> SelectionResult:
    """Choose between the candidates that passed every ED-007 gate.

    The lowest near-failure MAE averaged over runs wins, unless simpler passing
    candidates are within the equivalence margin of it; then the simplest wins.
    If none passed, no model is promoted and the fallback is returned.

    Args:
        evaluation_result: Output of `evaluation.evaluate_cv_results`.
        promotion_ledger: Output of `apply_promotion_criteria`.
        config: Full project configuration dictionary.
        logger: Pipeline logger.

    Returns:
        SelectionResult naming the selected model and how it was reached.
    """
    margin = config["model_dev"]["promotion"]["equivalence_margin_minutes"]
    cap = config["model_dev"]["promotion"]["max_late_prediction_rate"]
    evaluations = evaluation_result.model_evaluations
    survivors = [n for n in NON_BASELINE_CANDIDATES if n in promotion_ledger.decisions and promotion_ledger.decisions[n].promoted]

    if not survivors:
        rationale = [f"No candidate passed all three gates, so no model is promoted. `{FALLBACK_MODEL}` stays as the fallback."]
        over_cap = [
            f"{run} ({s.late_prediction_rate:.1%})" for run, s in score_by_run(evaluations[FALLBACK_MODEL]).items()
            if not s.late_prediction_rate <= cap
        ]
        if over_cap:
            rationale.append(f"`{FALLBACK_MODEL}` itself fails the G2 late-prediction cap of {cap:.0%}: {', '.join(over_cap)}.")
        return SelectionResult(FALLBACK_MODEL, [], rationale, resolved_at_priority=0, resolved_by="demotion_fallback")

    near_failure = {n: _average(score_by_run(evaluations[n]), "near_failure_mae") for n in survivors}
    best = min(survivors, key=near_failure.get)
    tied = [n for n in survivors if near_failure[n] - near_failure[best] <= margin]
    selected = tied[0]  # survivors are ordered simplest first
    rationale = [
        "Passed all gates, with near-failure MAE averaged over runs: "
        + ", ".join(f"{n} {near_failure[n]:,.2f} min" for n in survivors),
        f"Within {margin:g} min of the best ({best}): {', '.join(tied)}. Simplest of these: {selected}.",
    ]
    if len(tied) == 1:
        return SelectionResult(selected, survivors, rationale, resolved_at_priority=1, resolved_by="lowest_near_failure_mae")
    return SelectionResult(selected, survivors, rationale, resolved_at_priority=2, resolved_by="simplest_within_margin")


def refit_best_model(
    selected_model_name: str,
    training_dataset: pd.DataFrame,
    feature_columns: List[str],
    cv_results: CVResults,
    config: Dict[str, Any],
    logger: logging.Logger,
) -> Tuple[Any, Optional[FittedPreprocessor]]:
    """Refit the selected model type + configuration on ALL RTF data (architecture §8.4).

    The LOBO evaluation gives the honest performance estimate; this artifact
    is the one actually handed to Phase 7, trained on every available failure
    trajectory. Its expected performance is the LOBO estimate quoted in the
    contract — never re-validated here.

    Args:
        selected_model_name: Model name chosen by `select_best_model`.
        training_dataset: Full RTF-only training dataset (all bearings).
        feature_columns: Feature column names.
        cv_results: CVResults, used only to recover the hyperparameters that
            were actually used during CV (for candidate models).
        config: Full project configuration dictionary.
        logger: Pipeline logger.

    Returns:
        Tuple of (refit_model, refit_preprocessor). preprocessor is None for
        the constant mean/median baselines (no feature dependency).
    """
    seed = config.get("model_dev", {}).get("random_seed", 42)
    y_all = training_dataset["rul_minutes"].to_numpy(dtype=float)

    if selected_model_name == "mean":
        return fit_mean_baseline(y_all), None
    if selected_model_name == "median":
        return fit_median_baseline(y_all), None

    preprocessor = fit_train_preprocessor(training_dataset, feature_columns, config)
    X_all = transform_features(training_dataset, preprocessor)

    if selected_model_name == "linear":
        return fit_linear_baseline(X_all, y_all), preprocessor

    if selected_model_name in CANDIDATE_ORDER:
        # Recover the hyperparameters actually used in CV (identical across folds by default).
        any_fold_result = next(iter(cv_results.results[selected_model_name].values()))
        params = any_fold_result.hp_record.selected_params if any_fold_result.hp_record else {}
        refit_model = train_candidate(selected_model_name, X_all, y_all, params, seed)
        logger.info("Refit-for-handoff: %s trained on all %d RTF rows", selected_model_name, len(training_dataset))
        return refit_model, preprocessor

    raise ValueError(f"Unrecognized model for refit: {selected_model_name}")


def generate_model_selection_report(
    evaluation_result: EvaluationResult,
    promotion_ledger: PromotionLedger,
    selection_result: SelectionResult,
    config: Dict[str, Any],
    logger: logging.Logger,
) -> str:
    """Render `model_selection_report.md`: scores, ED-007 gates, outcome, diagnostics."""
    model_dev = config["model_dev"]
    evaluations = evaluation_result.model_evaluations
    lines = [
        "# Phase 6 — Model Selection Report (ED-008)",
        "",
        "Candidates: `docs/preregistration/ED-008.md`. Gates: `docs/preregistration/ED-007.md`, unchanged. "
        "Both were fixed and approved before this run, but with earlier results on the same bearings known, "
        "so this is not a blind test.",
        "",
        "## Scores by rig run",
        "",
        "Folds that test bearings from the same run are averaged into one value.",
        "",
        "| Model | Run | Near-failure MAE (min) | Late-prediction rate | Whole-life MAE (min) |",
        "|---|---|---:|---:|---:|",
    ]
    for name in evaluation_result.model_order:
        scores = score_by_run(evaluations[name])
        for run, s in scores.items():
            lines.append(f"| {name} | {run} | {s.near_failure_mae:,.2f} | {s.late_prediction_rate:.1%} | {s.mae:,.2f} |")
        lines.append(
            f"| {name} | **average** | {_average(scores, 'near_failure_mae'):,.2f} "
            f"| {_average(scores, 'late_prediction_rate'):.1%} | {_average(scores, 'mae'):,.2f} |"
        )

    lines += ["", "## Gates", ""]
    for name, decision in promotion_ledger.decisions.items():
        lines += [f"### {name}: {'PASS' if decision.promoted else 'FAIL'}", ""]
        lines += [f"- {reason}" for reason in decision.reasons]
        lines.append("")

    lines += ["## Outcome", ""]
    lines += [f"- {step}" for step in selection_result.rationale]
    lines += [
        "",
        f"**Model promoted:** {'none' if not selection_result.hard_gate_survivors else f'`{selection_result.selected_model}`'}",
        f"**Selected model:** `{selection_result.selected_model}` ({selection_result.resolved_by})",
        "",
        "## Diagnostics (reported, not gates)",
        "",
        f"- Train/test ratio below {model_dev['overfitting_policy']['train_test_ratio_threshold']} suggests overfitting.",
        f"- Stability ratio (worst fold MAE / best fold MAE) above {model_dev['selection']['instability_ratio_threshold']} suggests instability.",
        "",
        "| Model | Lowest train/test ratio | Stability ratio | Folds with lower whole-life MAE than both baselines |",
        "|---|---:|---:|---:|",
    ]
    for name in promotion_ledger.decisions:
        ev = evaluations[name]
        won = sum(
            all(fm.metrics.mae < evaluations[b].fold_metrics[fold_id].metrics.mae for b in ("mean", "median"))
            for fold_id, fm in ev.fold_metrics.items()
        )
        ratio = min(fm.metrics.overfitting_ratio for fm in ev.fold_metrics.values())
        lines.append(f"| {name} | {ratio:.3f} | {ev.stability_ratio:.2f} | {won} of {len(ev.fold_metrics)} |")
    lines += ["", "---", "", "_Generated by Phase 6 pipeline. Do not edit manually._"]

    report_md = "\n".join(lines)
    logger.info("Model selection report generated — selected: %s", selection_result.selected_model)
    return report_md


def save_model_selection_report(report_md: str, output_path: Path, logger: logging.Logger) -> None:
    """Atomically write `model_selection_report.md`."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_suffix(".md.tmp")
    try:
        tmp_path.write_text(report_md, encoding="utf-8")
        tmp_path.replace(output_path)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink()
        raise
    logger.info("Model selection report saved: %s", output_path)
