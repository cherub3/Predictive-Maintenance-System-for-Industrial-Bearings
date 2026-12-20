"""Phase 8 dashboard tests.

Each test is self-contained: no shared module state, and the Streamlit cache on
validate_and_load_manifest is cleared before use so test order cannot matter.
"""

import hashlib

import pytest
import yaml
from streamlit.testing.v1 import AppTest
from unittest.mock import patch

from src.constants import PROJECT_ROOT
from src.dashboard.data_loader import (
    ARTIFACT_PATHS,
    verify_manifest,
    validate_and_load_manifest,
)
from src.dashboard.state import PERSONAS, get_visible_pages


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def _write(path, text="payload"):
    path.write_text(text, encoding="utf-8")
    return path


def test_verify_manifest_success(tmp_path):
    """A manifest whose recorded hashes match the files on disk verifies cleanly."""
    a = _write(tmp_path / "a.md", "alpha")
    b = _write(tmp_path / "b.parquet", "beta")
    manifest = {
        "artifacts": [
            {"path": "a.md", "sha256": _sha256(a), "missing": False},
            {"path": "b.parquet", "sha256": _sha256(b), "missing": False},
        ]
    }
    assert verify_manifest(manifest, base_dir=str(tmp_path)) == []


def test_verify_manifest_detects_tampering(tmp_path):
    """A changed artifact (hash mismatch) is reported — the fail-closed trigger."""
    a = _write(tmp_path / "a.md", "alpha")
    manifest = {"artifacts": [{"path": "a.md", "sha256": _sha256(a), "missing": False}]}
    a.write_text("TAMPERED", encoding="utf-8")  # mutate after hashing
    problems = verify_manifest(manifest, base_dir=str(tmp_path))
    assert len(problems) == 1 and "Hash mismatch" in problems[0]


def test_verify_manifest_detects_missing_file(tmp_path):
    """A recorded artifact absent from disk is reported."""
    manifest = {"artifacts": [{"path": "gone.md", "sha256": "deadbeef", "missing": False}]}
    problems = verify_manifest(manifest, base_dir=str(tmp_path))
    assert len(problems) == 1 and "missing on disk" in problems[0]


def test_verify_manifest_rejects_manifest_without_hashes():
    """A manifest lacking an artifacts list cannot be verified → fail closed."""
    assert verify_manifest({"experiment_id": "x"}) != []


def test_validate_and_load_manifest_fails_closed_when_artifacts_missing():
    """Missing required artifact paths raise FileNotFoundError (Degraded Mode)."""
    validate_and_load_manifest.clear()
    with patch("src.dashboard.data_loader.os.path.exists", return_value=False):
        with pytest.raises(FileNotFoundError):
            validate_and_load_manifest()
    validate_and_load_manifest.clear()


def test_persona_visibility_executive():
    """Executive sees the landing page but not ML diagnostics."""
    class DummyState:
        current_persona = "Executive"

    with patch("src.dashboard.state.st.session_state", DummyState()):
        pages = get_visible_pages()
    assert "Landing Dashboard" in pages
    assert "Model Diagnostics" not in pages


def test_persona_visibility_ml_engineer():
    """The ML engineer sees model diagnostics but not the executive landing page."""
    class DummyState:
        current_persona = "Machine Learning Engineer"

    with patch("src.dashboard.state.st.session_state", DummyState()):
        pages = get_visible_pages()
    assert "Model Diagnostics" in pages
    assert "Landing Dashboard" not in pages


def test_governance_page_renders_manifest_artifact_list():
    """The page renders the list-of-entries manifest written by Phase 7 without crashing."""
    def page():
        from src.dashboard.views import governance
        governance.render()

    manifest = {"artifacts": [{"path": "reports/a.md", "sha256": "abc123", "missing": False}]}
    with patch("src.dashboard.views.governance.get_manifest", return_value=manifest):
        at = AppTest.from_function(page, default_timeout=60).run()

    assert not at.exception
    table = at.dataframe[0].value
    assert table.to_dict("records") == [{"Artifact": "reports/a.md", "SHA256 Hash": "abc123"}]


def _pages_for(persona):
    """Pages the dashboard offers one persona, read from the app's own rules."""
    class DummyState:
        current_persona = persona

    with patch("src.dashboard.state.st.session_state", DummyState()):
        return get_visible_pages()


PERSONA_VIEWS = [(persona, page) for persona in PERSONAS for page in _pages_for(persona)]

# The feature store is git-ignored (it is derived from the raw NASA data), and the
# app refuses to start without it.
MISSING_ARTIFACTS = [p for p in ARTIFACT_PATHS.values() if not (PROJECT_ROOT / p).exists()]


def test_every_persona_view_is_covered():
    """The smoke test below covers all 11 persona/page views."""
    assert len(PERSONA_VIEWS) == 11


@pytest.mark.skipif(
    bool(MISSING_ARTIFACTS),
    reason=f"needs artifacts generated from the raw NASA IMS data: {MISSING_ARTIFACTS}",
)
@pytest.mark.parametrize("persona,page", PERSONA_VIEWS)
def test_dashboard_view_opens(persona, page, monkeypatch):
    """Every page opens for every persona that can see it, without an exception."""
    monkeypatch.chdir(PROJECT_ROOT)
    at = AppTest.from_file(str(PROJECT_ROOT / "src/dashboard/app.py"), default_timeout=90)
    at.session_state["current_persona"] = persona
    at.session_state["active_page"] = page
    at.run()

    assert not at.exception, [e.message for e in at.exception]
    assert "Page not found." not in [e.value for e in at.error]
    assert at.title, "page rendered no title"


def test_model_diagnostics_shows_the_saved_contract_numbers(monkeypatch):
    """The headline metrics come from the Phase 6 contract, so a rerun updates them."""
    def page():
        import streamlit as st
        from src.dashboard.views import model_diagnostics
        st.session_state.selected_bearing_id = None
        model_diagnostics.render()

    monkeypatch.chdir(PROJECT_ROOT)
    contract = yaml.safe_load(
        (PROJECT_ROOT / ARTIFACT_PATHS["model_contract"]).read_text(encoding="utf-8")
    )
    at = AppTest.from_function(page, default_timeout=60).run()

    assert not at.exception
    metrics = {m.label: m.value for m in at.metric}
    assert metrics["Model Type"] == contract["model"]["type"]
    assert metrics["Phase 6 MAE"] == f"{contract['performance']['mean_mae_minutes']:.0f} mins"
