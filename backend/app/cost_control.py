"""Durable SQLite budget ledger for future paid-provider calls."""
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
import sqlite3
import uuid

class BudgetLimitError(ValueError):
    pass

class ReservationNotFoundError(ValueError):
    pass

def _micros(value: str | Decimal) -> int:
    try:
        amount = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("Amount must be a valid decimal number.") from exc
    if not amount.is_finite() or amount < 0:
        raise ValueError("Amount must be finite and non-negative.")
    return int(amount * 1_000_000)

class BudgetGuard:
    """Atomic daily budget reservations using SQLite transactions."""
    def __init__(self, db_path: str, daily_budget_usd: str = "1.00",
                 max_request_usd: str = "0.10"):
        self.db_path = db_path
        self.daily_budget = _micros(daily_budget_usd)
        self.max_request = _micros(max_request_usd)
        if self.daily_budget <= 0 or self.max_request <= 0:
            raise ValueError("Budget limits must be greater than zero.")
        if self.max_request > self.daily_budget:
            raise ValueError("Per-request limit cannot exceed the daily budget.")
        if db_path != ":memory:":
            Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self):
        db = sqlite3.connect(self.db_path, timeout=10, isolation_level=None)
        db.row_factory = sqlite3.Row
        return db

    def _initialize(self):
        with self._connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS daily_usage (
                usage_day TEXT PRIMARY KEY,
                spent_micros INTEGER NOT NULL DEFAULT 0,
                reserved_micros INTEGER NOT NULL DEFAULT 0
            )""")
            db.execute("""CREATE TABLE IF NOT EXISTS reservations (
                reservation_id TEXT PRIMARY KEY,
                usage_day TEXT NOT NULL,
                amount_micros INTEGER NOT NULL,
                status TEXT NOT NULL CHECK(status IN ('reserved', 'settled', 'cancelled'))
            )""")

    @staticmethod
    def _today() -> str:
        return datetime.now(timezone.utc).date().isoformat()

    def reserve(self, estimated_cost_usd: str) -> str:
        amount = _micros(estimated_cost_usd)
        if amount <= 0:
            raise ValueError("Reservation amount must be greater than zero.")
        if amount > self.max_request:
            raise BudgetLimitError("Estimated request cost exceeds the per-request limit.")
        day, reservation_id = self._today(), uuid.uuid4().hex
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            db.execute("INSERT OR IGNORE INTO daily_usage(usage_day) VALUES (?)", (day,))
            usage = db.execute(
                "SELECT spent_micros, reserved_micros FROM daily_usage WHERE usage_day = ?",
                (day,),
            ).fetchone()
            if usage["spent_micros"] + usage["reserved_micros"] + amount > self.daily_budget:
                db.rollback()
                raise BudgetLimitError("Daily AI budget would be exceeded.")
            db.execute(
                "UPDATE daily_usage SET reserved_micros = reserved_micros + ? WHERE usage_day = ?",
                (amount, day),
            )
            db.execute("INSERT INTO reservations VALUES (?, ?, ?, 'reserved')",
                       (reservation_id, day, amount))
            db.commit()
        return reservation_id

    def settle(self, reservation_id: str, actual_cost_usd: str):
        actual = _micros(actual_cost_usd)
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            item = db.execute(
                "SELECT usage_day, amount_micros, status FROM reservations WHERE reservation_id = ?",
                (reservation_id,),
            ).fetchone()
            if item is None or item["status"] != "reserved":
                db.rollback()
                raise ReservationNotFoundError("Active reservation was not found.")
            db.execute(
                "UPDATE daily_usage SET reserved_micros = reserved_micros - ?, "
                "spent_micros = spent_micros + ? WHERE usage_day = ?",
                (item["amount_micros"], actual, item["usage_day"]),
            )
            db.execute("UPDATE reservations SET status = 'settled' WHERE reservation_id = ?",
                       (reservation_id,))
            db.commit()

    def cancel(self, reservation_id: str):
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            item = db.execute(
                "SELECT usage_day, amount_micros, status FROM reservations WHERE reservation_id = ?",
                (reservation_id,),
            ).fetchone()
            if item is None or item["status"] != "reserved":
                db.rollback()
                raise ReservationNotFoundError("Active reservation was not found.")
            db.execute(
                "UPDATE daily_usage SET reserved_micros = reserved_micros - ? WHERE usage_day = ?",
                (item["amount_micros"], item["usage_day"]),
            )
            db.execute("UPDATE reservations SET status = 'cancelled' WHERE reservation_id = ?",
                       (reservation_id,))
            db.commit()

    def snapshot(self) -> dict:
        day = self._today()
        with self._connect() as db:
            row = db.execute(
                "SELECT spent_micros, reserved_micros FROM daily_usage WHERE usage_day = ?",
                (day,),
            ).fetchone()
        spent, reserved = (row["spent_micros"], row["reserved_micros"]) if row else (0, 0)
        return {
            "usage_day_utc": day,
            "daily_budget_usd": f"{Decimal(self.daily_budget) / 1_000_000:.6f}",
            "spent_usd": f"{Decimal(spent) / 1_000_000:.6f}",
            "reserved_usd": f"{Decimal(reserved) / 1_000_000:.6f}",
            "remaining_usd": f"{Decimal(max(0, self.daily_budget-spent-reserved)) / 1_000_000:.6f}",
        }
