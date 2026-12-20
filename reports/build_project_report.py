"""Build reports/RUL_project_report.pdf from reports/RUL_project_report.md.

Run from the project root, after the pipeline:  python reports/build_project_report.py

1. Checks the report's main numbers against the saved reports, and stops on a mismatch.
2. Redraws the figures. The two that need the raw NASA files are kept as they are
   when those files are absent.
3. Prints the page to PDF with Chrome or Edge.
"""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

REPORTS = Path(__file__).resolve().parent
ROOT = REPORTS.parent
FIGURES = REPORTS / "figures" / "project_report"
SOURCE = REPORTS / "RUL_project_report.md"
sys.path.insert(0, str(ROOT))

from src.feature_engineering.envelope_features import compute_envelope_spectrum  # noqa: E402

BLUE, LIGHT, ORANGE, GREY = "#1f5fa8", "#7ba3d0", "#c2410c", "#6b7280"
MODELS = ["mean", "linear", "random_forest", "xgboost", "gbr_q", "xgboost_q"]
BROWSERS = [
    "chrome", "google-chrome", "chromium", "msedge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]
CSS = """
@page { size: A4; margin: 13mm 15mm 14mm; }
body { font: 9.6pt/1.38 "Segoe UI", Arial, sans-serif; color: #1f2937; margin: 0; }
h1 { color: #1f5fa8; font-size: 19pt; margin: 0 0 4px; }
h2 { color: #1f5fa8; font-size: 13pt; margin: 13px 0 5px; border-bottom: 1px solid #c9d9ec; padding-bottom: 2px; }
p { margin: 5px 0; } ul, ol { margin: 4px 0 6px; padding-left: 20px; } li { margin: 2px 0; }
.lead { font-size: 10.6pt; color: #4b5563; } .meta, .cap { font-size: 8.3pt; color: #5b6472; }
.cap { margin: 2px 0 8px; } .cap b { color: #1f2937; }
table { border-collapse: collapse; width: 100%; margin: 5px 0; font-size: 8.8pt; }
th { background: #dbe6f6; text-align: left; } th, td { padding: 3px 6px; border-bottom: 1px solid #ccd3dc; vertical-align: top; }
code { font: 0.9em Consolas, monospace; background: #f1f4f8; padding: 0 2px; overflow-wrap: anywhere; }
img { display: block; margin: 6px auto 2px; max-width: 100%; }
.say { background: #dbe6f6; border-radius: 4px; padding: 3px 11px; margin: 8px 0; }
.two, .cards { display: grid; gap: 8px; margin: 8px 0; } .two { grid-template-columns: 1fr 1fr; } .cards { grid-template-columns: 1fr 1fr 1fr; }
.box { border: 1px solid #ccd3dc; border-radius: 4px; padding: 2px 10px; background: #fafafa; }
.cards > div { border-left: 3px solid #1f5fa8; background: #f4f7fc; padding: 4px 8px; font-size: 8.6pt; }
table, img, .say, .box, .cards { break-inside: avoid; } h2 { break-after: avoid; }
.page-break { break-after: page; }
"""


def read(name: str) -> str:
    return (REPORTS / name).read_text(encoding="utf-8")


def selection_scores(name: str) -> dict:
    """{(model, run): (near-failure MAE, late rate)} as printed in a selection report."""
    rows = re.findall(r"^\| (\w+) \| (?:\*\*)?(\w+)(?:\*\*)? \| ([\d,.]+) \| ([\d.]+%) \|", read(name), re.M)
    return {(model, run): (near, late) for model, run, near, late in rows}


def check_numbers(text: str) -> None:
    """Stop if a main number in the Markdown is not the one in its source file."""
    ed7, ed8 = selection_scores("model_selection_report_ED-007.md"), selection_scores("model_selection_report_ED-008.md")
    total = re.search(r"Total recommendations:\*\* (\d+)", read("decision_report.md")).group(1)
    files = re.search(r"Files Inspected:\*\* (\d+)", read("quality_report.md")).group(1)
    predictions = pd.read_parquet(REPORTS / "fold_predictions_ED-008.parquet")
    split = re.findall(r"\| ([\d,.]+) \| ([\d.]+) \|$", read("random_split_comparison.md"), re.M)
    last = predictions[(predictions.unit_id == "set1::bearing_3") & (predictions.actual_rul_minutes == 0)]
    set2 = predictions[predictions.unit_id == "set2::bearing_1"]
    error = (set2.predicted_rul_minutes - set2.actual_rul_minutes).groupby(set2.model).mean()

    expected = [f"{int(total):,}", f"{int(files):,}", f"{(predictions.model == 'mean').sum():,} labelled rows",
                split[0][0], split[2][0], f"{split[0][1]} times better",
                ed7["random_forest", "average"][0], ed7["mean", "average"][0]]
    expected += [f"{set2.actual_rul_minutes.max():,.0f} minutes"]
    expected += [f"{error[m]:,.2f}" for m in ("gbr_q", "xgboost_q", "xgboost")]
    expected += [f"{v:,.2f}" for v in last[last.model.isin(["mean", "xgboost"])].predicted_rul_minutes]
    for model in MODELS:
        runs = [ed8[model, run] for run in ("set1", "set2", "set3")]
        expected += [" / ".join(near for near, _ in runs), " / ".join(late for _, late in runs)]
    for name in ("ED-007", "ED-008"):
        if "**Model promoted:** none" not in read(f"model_selection_report_{name}.md"):
            raise SystemExit(f"{name} no longer reports 'none' promoted; update the Markdown")

    plain = text.replace("**", "")
    missing = [e for e in expected if e not in plain]
    if missing:
        raise SystemExit(f"Not in {SOURCE.name}, or out of date: {missing}")
    print(f"{len(expected)} numbers match their source files")


def save(fig, name: str) -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURES / f"{name}.png", dpi=170, bbox_inches="tight")
    plt.close(fig)


def draw_figures() -> None:
    plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
    features = pd.read_parquet(ROOT / "data/processed/feature_store.parquet")
    labels = pd.read_parquet(ROOT / "data/processed/training_dataset.parquet")

    # Timeline of the three runs
    fig, ax = plt.subplots(figsize=(6.6, 1.6))
    failed = {"set1": "bearings 3 + 4 fail", "set2": "bearing 1 fails", "set3": "bearing 3 fails"}
    for y, (run, note) in enumerate(failed.items()):
        days = labels[labels.dataset_id == run].rul_minutes.max() / 1440
        files = features[features.dataset_id == run].timestamp.nunique()
        ax.barh(y, days, color=LIGHT, height=0.55)
        ax.plot(days, y, "X", color=ORANGE, ms=8)
        ax.text(days + 1, y, f"{days:.2f} days, {files:,} recordings, {note}", va="center")
    ax.set(yticks=range(3), yticklabels=["Set 1", "Set 2", "Set 3"], xlim=(0, 72), xlabel="days since the run started")
    ax.invert_yaxis()
    save(fig, "timeline")

    # Pipeline
    stages = ["1 Ingestion\ncatalogue", "2 Validation\ndead-file check", "3 Signal analysis\nFFT, envelope", "4 Features\n14 per channel",
              "5 RUL labels\n9 leakage checks", "6 Models\nLOBO + gates", "7 Decisions\nrisk, action", "8 Dashboard\n5 personas"]
    fig, ax = plt.subplots(figsize=(6.8, 1.5))
    for i, stage in enumerate(stages):
        x, y = i % 4, -(i // 4)
        ax.text(x, y, stage, ha="center", va="center", bbox=dict(boxstyle="round,pad=0.5", fc="#dbe6f6", ec=BLUE))
        if x < 3:
            ax.annotate("", (x + 0.62, y), (x + 0.38, y), arrowprops=dict(arrowstyle="->"))
    ax.annotate("", (0, -0.68), (3, -0.32), arrowprops=dict(arrowstyle="->", color=GREY))
    ax.set(xlim=(-0.5, 3.5), ylim=(-1.4, 0.4))
    ax.axis("off")
    save(fig, "pipeline")

    # Feature trend
    trend = features[(features.dataset_id == "set3") & (features.bearing_id == "bearing_3")].sort_values("timestamp")
    before = (trend.timestamp.max() - trend.timestamp).dt.total_seconds() / 86400
    fig, ax = plt.subplots(figsize=(6.4, 1.7))
    ax.plot(before, trend.td_rms, color=BLUE, lw=1)
    ax.set_xlabel("days before failure")
    ax.set_ylabel("RMS (g)", color=BLUE)
    ax.invert_xaxis()
    right = ax.twinx()
    right.plot(before, trend.td_kurtosis, color=ORANGE, lw=0.8)
    right.set_ylabel("kurtosis", color=ORANGE)
    save(fig, "trend")

    # LOBO folds
    units = list(labels.unit_id.drop_duplicates())
    rows = labels.unit_id.value_counts()
    fig, ax = plt.subplots(figsize=(6, 1.6))
    for i, test in enumerate(units):
        for j, unit in enumerate(units):
            ax.add_patch(plt.Rectangle((j, i), 0.95, 0.9, color=ORANGE if unit == test else LIGHT))
            ax.text(j + 0.475, i + 0.45, "TEST" if unit == test else "train", color="white", ha="center", va="center", weight="bold")
        ax.text(4.1, i + 0.45, f"train {len(labels) - rows[test]:,}, test {rows[test]:,} rows", va="center")
    ax.set(xlim=(0, 6), ylim=(4, 0), yticks=[i + 0.45 for i in range(4)], yticklabels=[f"fold {i + 1}" for i in range(4)],
           xticks=[j + 0.475 for j in range(4)], xticklabels=[u.replace("::bearing_", "\nbearing ").replace("set", "Set ") for u in units])
    ax.tick_params(length=0)
    for side in ax.spines.values():
        side.set_visible(False)
    save(fig, "lobo")

    # Near-failure error and late rate by run
    scores = selection_scores("model_selection_report_ED-008.md")
    names = {"mean": "mean (fallback)", "random_forest": "Random Forest", "xgboost": "XGBoost", "gbr_q": "gbr_q", "xgboost_q": "xgboost_q"}
    colours = [GREY, LIGHT, BLUE, "#e0a458", ORANGE]
    fig, axes = plt.subplots(1, 2, figsize=(7, 1.55))
    for k, (model, name) in enumerate(names.items()):
        runs = [scores[model, run] for run in ("set1", "set2", "set3")]
        x = np.arange(3) + (k - 2) * 0.16
        axes[0].bar(x, [float(near.replace(",", "")) for near, _ in runs], 0.15, color=colours[k], label=name)
        axes[1].bar(x, [float(late.rstrip("%")) for _, late in runs], 0.15, color=colours[k])
    axes[0].set(yscale="log", title="Near-failure error (minutes, log scale)")
    axes[1].axhline(50, color="black", ls="--", lw=1)
    axes[1].set(title="Late-prediction rate (%)")
    for ax in axes:
        ax.set(xticks=range(3), xticklabels=["Set 1", "Set 2", "Set 3"])
    fig.legend(loc="lower center", ncol=5, frameon=False, bbox_to_anchor=(0.5, -0.17))
    save(fig, "results")

    raw = ROOT / "data/raw/set3"
    first, last = raw / "2004.03.04.09.27.46", raw / "2004.04.18.02.32.55"
    if not (first.exists() and last.exists()):
        print("Raw NASA files absent: signal.png and fft_fix.png kept as they are")
        return
    healthy, failing = (np.loadtxt(path)[:, 2] for path in (first, last))
    rate = 20000

    fig, axes = plt.subplots(1, 2, figsize=(6.8, 1.8))
    for wave, colour, name in ((failing, ORANGE, "last (failing)"), (healthy, BLUE, "first (healthy)")):
        axes[0].plot(np.arange(len(wave)) / rate, wave, color=colour, lw=0.4, label=name)
        axes[1].semilogy(np.fft.rfftfreq(len(wave), 1 / rate)[1:] / 1000, np.abs(np.fft.rfft(wave))[1:] * 2 / len(wave), color=colour, lw=0.4)
    axes[0].set(title="Raw signal", xlabel="time (s)", ylabel="acceleration (g)")
    axes[0].set_ylim(-5.5, 9)
    axes[0].legend(frameon=False, fontsize=7, loc="upper right", ncol=2)
    axes[1].set(title="Spectrum", xlabel="frequency (kHz)", ylabel="amplitude (g)")
    fig.tight_layout()
    save(fig, "signal")

    fig, ax = plt.subplots(figsize=(6, 1.7))
    for wave, colour, marker, name in ((failing[:2048], GREY, "o", "old: 2,048 samples"), (failing, BLUE, None, "now: 20,480 samples")):
        frequency, amplitude = compute_envelope_spectrum(wave, rate)
        near = (frequency > 150) & (frequency < 330)
        ax.plot(frequency[near], amplitude[near], color=colour, marker=marker, ms=3, lw=1, label=name)
        print(f"{name}: envelope peak at {frequency[near][np.argmax(amplitude[near])]:.2f} Hz")
    ax.axvspan(236.4 - 5, 236.4 + 5, color=ORANGE, alpha=0.2)
    ax.set(xlabel="frequency (Hz)", ylabel="envelope (g)")
    ax.legend(frameon=False, fontsize=7)
    save(fig, "fft_fix")


def print_pdf(text: str) -> None:
    browser = next((found for found in map(shutil.which, BROWSERS) if found), None)
    if browser is None:
        raise SystemExit("Chrome or Edge is needed to print the PDF")
    body = markdown.markdown(text, extensions=["tables", "md_in_html", "sane_lists"])
    base = REPORTS.as_uri() + "/"
    page = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><base href="{base}">'
            f"<title>Predictive Maintenance System for Industrial Bearings</title><style>{CSS}</style></head><body>{body}</body></html>")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        html, pdf = Path(folder) / "report.html", Path(folder) / "report.pdf"
        html.write_text(page, encoding="utf-8")
        subprocess.run([browser, "--headless", "--disable-gpu", f"--user-data-dir={folder}/profile", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf}", html.as_uri()], check=True, capture_output=True, timeout=120)
        shutil.copyfile(pdf, REPORTS / "RUL_project_report.pdf")


if __name__ == "__main__":
    source = SOURCE.read_text(encoding="utf-8")
    check_numbers(source)
    draw_figures()
    print_pdf(source)
    print("Wrote reports/RUL_project_report.pdf")
