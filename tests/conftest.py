"""Shared test configuration."""

import pytest

from src.config import load_config
from src.constants import DEFAULT_CONFIG_PATH, PROJECT_ROOT


def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "needs_ingested_data: needs the Phase 1 output, which is generated from the raw "
        "NASA IMS files and is not committed",
    )


def pytest_collection_modifyitems(items):
    """Skip data-dependent tests, with the reason, where the pipeline has not been run."""
    processed_dir = PROJECT_ROOT / load_config(DEFAULT_CONFIG_PATH)["paths"]["processed_data_dir"]
    if (processed_dir / "metadata.parquet").exists():
        return
    skip = pytest.mark.skip(
        reason="needs data/processed/metadata.parquet, generated from the raw NASA IMS data "
        "(run: python -m src.run_all --to-stage 1)"
    )
    for item in items:
        if "needs_ingested_data" in item.keywords:
            item.add_marker(skip)
