import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_model_catalog_keeps_demo_as_only_active_provider():
    catalog = json.loads((ROOT / "docs" / "model_catalog.json").read_text(encoding="utf-8"))
    assert catalog["default_provider"] == "demo"
    assert catalog["real_provider_enabled"] is False


def test_model_candidates_are_not_misrepresented_as_production_ready():
    catalog = json.loads((ROOT / "docs" / "model_catalog.json").read_text(encoding="utf-8"))
    assert catalog["candidates"]
    for candidate in catalog["candidates"]:
        assert candidate["status"] == "evaluation_only"
        assert candidate["runtime_integrated"] is False
        assert candidate["production_approved"] is False
        assert candidate["official_model_card"].startswith("https://")
        assert candidate["license"]


def test_primary_candidate_is_qwen3_06b_apache():
    catalog = json.loads((ROOT / "docs" / "model_catalog.json").read_text(encoding="utf-8"))
    primary = next(c for c in catalog["candidates"] if c["role"] == "primary_local_prototype_candidate")
    assert primary["id"] == "qwen3-0.6b"
    assert primary["license"] == "Apache-2.0"
    assert primary["parameters"] == "0.6B"
