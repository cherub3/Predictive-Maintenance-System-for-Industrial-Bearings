"""Tests for the single pipeline entry point (src/run_all.py)."""

import importlib.util
from types import SimpleNamespace

import pytest

from src import run_all
from src.constants import PROJECT_ROOT


@pytest.fixture
def launched(monkeypatch):
    """Replace process launching with a recorder; `fail_on` makes one module exit 7."""
    state = SimpleNamespace(calls=[], fail_on=None)

    def fake_run(command, cwd):
        assert cwd == PROJECT_ROOT
        state.calls.append(command[2])
        return SimpleNamespace(returncode=7 if command[2] == state.fail_on else 0)

    monkeypatch.setattr(run_all.subprocess, "run", fake_run)
    return state


def test_runs_all_eight_stages_in_order(launched):
    assert run_all.main([]) == 0
    assert launched.calls == [
        "src.data_ingestion.metadata_extractor",
        "src.data_validation.validator",
        "src.signal_analysis.main",
        "src.feature_engineering.main",
        "src.rul_target.main",
        "src.model_dev.main",
        "src.decision_engine.main",
        "streamlit",
    ]


def test_stops_at_the_first_failing_stage(launched):
    launched.fail_on = "src.feature_engineering.main"
    assert run_all.main([]) == 7
    assert launched.calls[-1] == "src.feature_engineering.main"


def test_stage_range_is_respected(launched):
    assert run_all.main(["--from-stage", "5", "--to-stage", "7"]) == 0
    assert launched.calls == [
        "src.rul_target.main", "src.model_dev.main", "src.decision_engine.main",
    ]


def test_every_stage_points_at_something_that_exists():
    for stage in run_all.STAGES[:-1]:
        assert importlib.util.find_spec(stage.args[1]) is not None
    assert (PROJECT_ROOT / run_all.STAGES[-1].args[-1]).exists()
