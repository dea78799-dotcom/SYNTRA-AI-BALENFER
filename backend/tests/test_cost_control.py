import pytest
from app.cost_control import BudgetGuard, BudgetLimitError, ReservationNotFoundError
from app.provider_registry import ProviderConfigurationError, create_provider

def test_budget_reservation_and_settlement(tmp_path):
    guard = BudgetGuard(str(tmp_path / "usage.sqlite3"), "1.00", "0.60")
    reservation = guard.reserve("0.40")
    assert guard.snapshot()["reserved_usd"] == "0.400000"
    guard.settle(reservation, "0.35")
    snapshot = guard.snapshot()
    assert snapshot["spent_usd"] == "0.350000"
    assert snapshot["reserved_usd"] == "0.000000"

def test_budget_rejects_daily_overrun(tmp_path):
    guard = BudgetGuard(str(tmp_path / "usage.sqlite3"), "0.50", "0.50")
    guard.reserve("0.40")
    with pytest.raises(BudgetLimitError):
        guard.reserve("0.20")

def test_budget_rejects_per_request_overrun(tmp_path):
    guard = BudgetGuard(str(tmp_path / "usage.sqlite3"), "1.00", "0.20")
    with pytest.raises(BudgetLimitError):
        guard.reserve("0.30")

def test_cancel_releases_reserved_budget(tmp_path):
    guard = BudgetGuard(str(tmp_path / "usage.sqlite3"), "1.00", "0.50")
    reservation = guard.reserve("0.40")
    guard.cancel(reservation)
    assert guard.snapshot()["reserved_usd"] == "0.000000"

def test_reservation_cannot_be_settled_twice(tmp_path):
    guard = BudgetGuard(str(tmp_path / "usage.sqlite3"), "1.00", "0.50")
    reservation = guard.reserve("0.10")
    guard.settle(reservation, "0.08")
    with pytest.raises(ReservationNotFoundError):
        guard.settle(reservation, "0.08")

def test_real_provider_is_disabled_by_default():
    with pytest.raises(ProviderConfigurationError):
        create_provider("openai")

def test_demo_provider_is_available():
    assert create_provider("demo").is_demo is True

def test_unimplemented_provider_is_rejected():
    with pytest.raises(ProviderConfigurationError):
        create_provider("gemini", real_providers_enabled=True)
