"""Run the whole pipeline, stages 1-8, in order.

    python -m src.run_all                  # all stages, then opens the dashboard
    python -m src.run_all --to-stage 7     # stop before the dashboard
    python -m src.run_all --from-stage 5   # reuse the outputs of stages 1-4

Each stage runs in its own process, exactly as if started by hand, and the run
stops at the first stage that fails. Stage 8 is a web server: it keeps running
until you stop it with Ctrl+C.
"""

import argparse
import subprocess
import sys
import time
from typing import List, NamedTuple, Optional

from src.config import load_config
from src.constants import PROJECT_ROOT
from src.logger import setup_logger


class Stage(NamedTuple):
    """One pipeline stage and the interpreter arguments that run it."""

    number: int
    name: str
    args: List[str]


STAGES = [
    Stage(1, "Data ingestion", ["-m", "src.data_ingestion.metadata_extractor"]),
    Stage(2, "Data validation", ["-m", "src.data_validation.validator"]),
    Stage(3, "Signal analysis", ["-m", "src.signal_analysis.main"]),
    Stage(4, "Feature engineering", ["-m", "src.feature_engineering.main"]),
    Stage(5, "RUL target and leakage checks", ["-m", "src.rul_target.main"]),
    Stage(6, "Model development", ["-m", "src.model_dev.main"]),
    Stage(7, "Decision engine", ["-m", "src.decision_engine.main"]),
    Stage(8, "Dashboard", ["-m", "streamlit", "run", "src/dashboard/app.py"]),
]


def run_stages(first: int, last: int) -> int:
    """Run stages `first` to `last` inclusive.

    Returns:
        0 if every stage succeeded, otherwise the failing stage's exit code.
    """
    logger = setup_logger(name="run_all", config=load_config())
    for stage in STAGES[first - 1:last]:
        logger.info("Stage %d/%d: %s", stage.number, len(STAGES), stage.name)
        started = time.perf_counter()
        code = subprocess.run([sys.executable, *stage.args], cwd=PROJECT_ROOT).returncode
        if code != 0:
            logger.error("Stage %d (%s) failed with exit code %d", stage.number, stage.name, code)
            return code
        logger.info("Stage %d finished in %.1fs", stage.number, time.perf_counter() - started)
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    """Parse the command line and run the requested stages."""
    parser = argparse.ArgumentParser(description="Run pipeline stages 1-8 in order.")
    numbers = [stage.number for stage in STAGES]
    parser.add_argument("--from-stage", type=int, choices=numbers, default=numbers[0])
    parser.add_argument("--to-stage", type=int, choices=numbers, default=numbers[-1])
    args = parser.parse_args(argv)
    if args.from_stage > args.to_stage:
        parser.error("--from-stage must not be greater than --to-stage")
    return run_stages(args.from_stage, args.to_stage)


if __name__ == "__main__":
    sys.exit(main())
