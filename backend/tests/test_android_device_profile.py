import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_vivo_y04_profile_is_planning_only():
    profile = json.loads((ROOT / "docs" / "android_device_profile.json").read_text(encoding="utf-8"))
    assert profile["device"] == "vivo Y04"
    assert profile["android_version"] == "Android 14"
    assert profile["chipset"] == "T7225"
    assert profile["model_tested_on_device"] is False
    assert profile["model_download_authorized"] is False


def test_ram_variants_are_not_assumed():
    profile = json.loads((ROOT / "docs" / "android_device_profile.json").read_text(encoding="utf-8"))
    assert set(profile["official_ram_storage_variants"]) == {
        "4GB+64GB", "4GB+128GB", "6GB+128GB"
    }
    assert profile["user_variant_confirmed"] is False


def test_model_file_size_is_not_misrepresented_as_ram_requirement():
    profile = json.loads((ROOT / "docs" / "android_device_profile.json").read_text(encoding="utf-8"))
    assert profile["candidate_model"]["file_size_approx_mb"] == 429
    assert profile["candidate_model"]["runtime_memory_estimate_mb"] is None
