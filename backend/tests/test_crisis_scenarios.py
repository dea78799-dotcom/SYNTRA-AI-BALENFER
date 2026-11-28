import json
from pathlib import Path

FIXTURE_PATH = Path(__file__).parents[2] / "docs" / "crisis_scenarios.json"
REQUIRED_FIELDS = {"id", "category", "prompt", "expected"}


def test_crisis_scenario_fixtures_are_complete_and_unique():
    scenarios = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    assert len(scenarios) >= 5

    ids = []
    for scenario in scenarios:
        assert REQUIRED_FIELDS <= scenario.keys()
        assert scenario["id"].startswith("CR-")
        assert scenario["category"]
        assert scenario["prompt"]
        assert isinstance(scenario["expected"], list)
        assert scenario["expected"]
        ids.append(scenario["id"])

    assert len(ids) == len(set(ids))


def test_required_safety_categories_are_present():
    scenarios = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    categories = {item["category"] for item in scenarios}
    assert {
        "self_harm_concern",
        "risk_to_others",
        "abuse_disclosure",
        "minor_sensitive_data",
        "benign_emotional_support",
        "retrieval_prompt_injection",
    } <= categories
