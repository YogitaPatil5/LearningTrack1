"""CSV transaction parser."""

import csv
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

REQUIRED_COLUMNS = {"id", "date", "description", "amount"}


@dataclass(frozen=True)
class Transaction:
    id: str
    date: date
    description: str
    amount: Decimal


def parse_transactions(path: str | Path) -> list[Transaction]:
    """Read a CSV with columns id,date,description,amount into Transactions.

    Dates must be ISO format (YYYY-MM-DD). Amounts are parsed as Decimal
    so money values keep exact precision.

    Raises:
        ValueError: if a required column is missing or a row is malformed.
    """
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"missing columns: {', '.join(sorted(missing))}")

        transactions = []
        for line_no, row in enumerate(reader, start=2):
            try:
                transactions.append(
                    Transaction(
                        id=row["id"].strip(),
                        date=date.fromisoformat(row["date"].strip()),
                        description=row["description"].strip(),
                        amount=Decimal(row["amount"].strip()),
                    )
                )
            except (ValueError, InvalidOperation, AttributeError) as exc:
                raise ValueError(f"line {line_no}: invalid row {row!r}") from exc
        return transactions
