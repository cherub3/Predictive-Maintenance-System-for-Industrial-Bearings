"""Tests for Phase 2 Data Validation and Quality Audit module.

Verifies that the validator logic captures completeness, signal integrity,
and generates the appropriate risk frameworks.
"""

import copy
import logging
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from src.config import load_config
from src.constants import DEFAULT_CONFIG_PATH
from src.data_validation.exclusions import drop_excluded_recordings, load_excluded_recordings
from src.data_validation.validator import DataValidator


@pytest.fixture(scope="module")
def config():
    """Module-level fixture to load config parameters."""
    return load_config(DEFAULT_CONFIG_PATH)


@pytest.mark.needs_ingested_data
def test_validator_initialization_and_chronology(config):
    """Test that the validator initializes and runs basic chronology logic."""
    processed_dir = Path(config["paths"]["processed_data_dir"])
    parquet_path = processed_dir / "metadata.parquet"

    # We use a dummy logger
    class DummyLogger:
        def info(self, msg): pass
        def warning(self, msg): pass
        def error(self, msg): pass
        def debug(self, msg): pass

    logger = DummyLogger()

    assert parquet_path.exists(), "Metadata parquet is required for validation tests"

    df = pd.read_parquet(parquet_path)
    validator = DataValidator(df, config, logger)

    # Run chron checks
    validator.check_completeness_and_chronology()

    # NASA IMS Set 1 has documented chronology anomalies (the acquisition cadence
    # shifts from 5 to 10 minutes and there are large gaps), so the chronology check
    # MUST surface findings. Assert real content, not merely that a list exists.
    assert len(validator.findings) > 0, "chronology check should flag known IMS Set 1 gaps"
    # This method is the only one run, and every finding it adds also increments the
    # Chronology Violations counter, so the two must agree exactly.
    assert validator.stats["Chronology Violations"] == len(validator.findings)
    for finding in validator.findings:
        assert {"Observation", "Severity", "Evidence"}.issubset(finding.keys())


def test_validator_risk_register(config):
    """Test that ML risks are successfully injected into the register."""
    # We use a dummy logger
    class DummyLogger:
        def info(self, msg): pass
        def warning(self, msg): pass
        def error(self, msg): pass
        def debug(self, msg): pass

    df = pd.DataFrame(columns=["dataset_id", "timestamp", "parser_status", "num_columns", "signal_length"])
    validator = DataValidator(df, config, DummyLogger())

    validator.define_ml_risks()
    assert len(validator.findings) >= 2, "Expected at least 2 default ML risks logged."

    observations = [r["Observation"] for r in validator.findings]
    assert any("Temporal Target Leakage Potential" in obs for obs in observations)
    assert any("Bearing Independence Leakage Potential" in obs for obs in observations)


def _write_recording(path, channel_rms, n_samples=2000):
    """Write a tab-separated recording with one alternating-sign column per channel."""
    sign = np.where(np.arange(n_samples) % 2 == 0, 1.0, -1.0)
    pd.DataFrame({i: sign * rms for i, rms in enumerate(channel_rms)}).to_csv(
        path, sep="\t", header=False, index=False
    )


def _validate_recordings(tmp_path, config, recordings):
    """Run the signal checks over {filename: channel RMS list} as Set 2 recordings."""
    rows = []
    for filename, channel_rms in recordings.items():
        _write_recording(tmp_path / filename, channel_rms)
        rows.append({
            "dataset_id": "set2",
            "filename": filename,
            "absolute_path": str(tmp_path / filename),
            "timestamp": pd.to_datetime(filename, format="%Y.%m.%d.%H.%M.%S").isoformat(),
            "num_columns": len(channel_rms),
            "signal_length": 2000,
            "parser_status": "Success",
        })
    validator = DataValidator(pd.DataFrame(rows), config, logging.getLogger("test_validation"))
    validator.check_file_integrity_and_signals()
    return validator


def test_dead_recording_is_excluded_with_reason(tmp_path, config, caplog):
    """A recording with every channel near zero is excluded, logged and explained."""
    with caplog.at_level(logging.WARNING):
        validator = _validate_recordings(tmp_path, config, {
            "2004.02.19.06.02.39": [0.48, 0.19, 0.19, 0.13],
            "2004.02.19.06.12.39": [0.002, 0.004, 0.004, 0.002],
        })

    assert [r["filename"] for r in validator.excluded_recordings] == ["2004.02.19.06.12.39"]
    assert validator.excluded_recordings[0]["max_channel_rms"] == pytest.approx(0.004)
    assert "dead sensor" in validator.excluded_recordings[0]["reason"]
    assert validator.stats["Dead-Sensor Recordings Excluded"] == 1
    assert "2004.02.19.06.12.39" in caplog.text


def test_recording_with_one_live_channel_is_kept(tmp_path, config):
    """One quiet channel is not a dead recording; the rest still carry signal."""
    validator = _validate_recordings(
        tmp_path, config, {"2004.02.19.06.02.39": [0.002, 0.19, 0.19, 0.13]}
    )
    assert validator.excluded_recordings == []


def test_dead_sensor_threshold_comes_from_config(tmp_path, config):
    """Raising the configured threshold changes which recordings are excluded."""
    strict = copy.deepcopy(config)
    strict["data_validation"]["dead_sensor_rms_threshold"] = 0.2
    validator = _validate_recordings(
        tmp_path, strict, {"2004.02.19.06.02.39": [0.1, 0.1, 0.1, 0.1]}
    )
    assert len(validator.excluded_recordings) == 1


def test_drop_excluded_recordings_matches_dataset_and_timestamp():
    """Only the named dataset's recording is dropped, on every channel."""
    dead, live = pd.Timestamp("2004-02-19 06:12:39"), pd.Timestamp("2004-02-19 06:02:39")
    store = pd.DataFrame({
        "dataset_id": ["set2", "set2", "set2", "set3"],
        "timestamp": [live, dead, dead, dead],
        "channel": [1, 1, 2, 1],
    })
    excluded = pd.DataFrame({
        "dataset_id": ["set2"], "timestamp": [dead], "filename": ["f"], "reason": ["dead sensor"],
    })
    kept = drop_excluded_recordings(store, excluded, logging.getLogger("test_validation"))
    assert kept[["dataset_id", "timestamp"]].values.tolist() == [["set2", live], ["set3", dead]]


def test_missing_exclusion_list_fails_closed(config):
    """Without the Phase 2 list, later phases must stop rather than use dead data."""
    broken = copy.deepcopy(config)
    broken["data_validation"]["excluded_recordings_output"] = "reports/does_not_exist.csv"
    with pytest.raises(FileNotFoundError, match="Phase 2"):
        load_excluded_recordings(broken)
