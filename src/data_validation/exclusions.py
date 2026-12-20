"""Recordings that Phase 2 validation excluded, and how later phases drop them.

Phase 2 decides which recordings are dead and writes the list; Phase 5 reads it
before building labels, so a dead recording can never define a failure time.
"""

import logging
from pathlib import Path
from typing import Any, Dict

import pandas as pd

from src.constants import PROJECT_ROOT

EXCLUSION_COLUMNS = [
    "dataset_id", "filename", "timestamp", "max_channel_rms", "rms_threshold", "reason",
]


def get_exclusion_list_path(config: Dict[str, Any]) -> Path:
    """Return the absolute path of the excluded-recordings list."""
    return PROJECT_ROOT / config["data_validation"]["excluded_recordings_output"]


def load_excluded_recordings(config: Dict[str, Any]) -> pd.DataFrame:
    """Load the list written by Phase 2.

    Raises:
        FileNotFoundError: If Phase 2 has not produced the list. An empty list is
            valid; a missing one means the dead-sensor check never ran.
    """
    path = get_exclusion_list_path(config)
    if not path.exists():
        raise FileNotFoundError(
            f"Excluded-recordings list not found: {path}. Run Phase 2 (data validation) first."
        )
    excluded = pd.read_csv(path)
    excluded["timestamp"] = pd.to_datetime(excluded["timestamp"])
    return excluded


def drop_excluded_recordings(
    feature_store: pd.DataFrame, excluded: pd.DataFrame, logger: logging.Logger
) -> pd.DataFrame:
    """Remove every row that belongs to an excluded recording, logging each one.

    Args:
        feature_store: Rows with `dataset_id` and a datetime `timestamp`.
        excluded: Output of `load_excluded_recordings`.
        logger: Pipeline logger.

    Returns:
        The feature store without the excluded recordings.
    """
    keys = set(zip(excluded["dataset_id"], excluded["timestamp"]))
    is_excluded = pd.Series(
        [key in keys for key in zip(feature_store["dataset_id"], feature_store["timestamp"])],
        index=feature_store.index,
        dtype=bool,
    )
    for row in excluded.itertuples():
        logger.warning("  Excluding %s %s: %s", row.dataset_id, row.filename, row.reason)
    logger.info(
        "  Excluded %d recording(s), %d feature rows", len(excluded), int(is_excluded.sum())
    )
    return feature_store[~is_excluded].reset_index(drop=True)
