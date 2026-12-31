"""Tests for immutable target revision selection in cross-catalog validation."""
import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_cross_catalog_refs.py"
SPEC = importlib.util.spec_from_file_location("check_cross_catalog_refs", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_contents_api_path_pins_exact_ref():
    assert MODULE.contents_api_path(
        "technehub-labs/dea-catalog-skills", "CATALOG.yaml",
        "e94b18245d6b2f5958a72e6ff087f0ec1c537dd9",
    ) == (
        "repos/technehub-labs/dea-catalog-skills/contents/CATALOG.yaml"
        "?ref=e94b18245d6b2f5958a72e6ff087f0ec1c537dd9"
    )


def test_collect_ids_reads_catalog_at_declared_commit(monkeypatch):
    observed = []
    monkeypatch.setattr(MODULE, "gh_api", lambda path: (
        observed.append(path) or {
            "content": "Y2F0YWxvZzoKICBlbnRpdGllczoKICAtIGlkOiBza2lsbHM6c2tpbGwtb25lCg=="
        }
    ))
    ids = MODULE.collect_ids(
        "technehub-labs/dea-catalog-skills",
        "e94b18245d6b2f5958a72e6ff087f0ec1c537dd9",
    )
    assert ids == {"skills:skill-one"}
    assert observed == [
        "repos/technehub-labs/dea-catalog-skills/contents/CATALOG.yaml"
        "?ref=e94b18245d6b2f5958a72e6ff087f0ec1c537dd9"
    ]
