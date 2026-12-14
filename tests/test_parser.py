from datetime import date
from decimal import Decimal

import pytest

from txn_parser import Transaction, parse_transactions


def write_csv(tmp_path, text):
    path = tmp_path / "txns.csv"
    path.write_text(text, encoding="utf-8")
    return path


def test_parses_valid_rows(tmp_path):
    path = write_csv(
        tmp_path,
        "id,date,description,amount\n"
        "T001,2026-01-05,Coffee,-4.50\n"
        "T002,2026-01-06,Salary,2500.00\n",
    )
    assert parse_transactions(path) == [
        Transaction("T001", date(2026, 1, 5), "Coffee", Decimal("-4.50")),
        Transaction("T002", date(2026, 1, 6), "Salary", Decimal("2500.00")),
    ]


def test_missing_column_raises(tmp_path):
    path = write_csv(tmp_path, "id,date,description\nT001,2026-01-05,Coffee\n")
    with pytest.raises(ValueError, match="missing columns: amount"):
        parse_transactions(path)


def test_bad_amount_raises_with_line_number(tmp_path):
    path = write_csv(
        tmp_path,
        "id,date,description,amount\nT001,2026-01-05,Coffee,not-a-number\n",
    )
    with pytest.raises(ValueError, match="line 2"):
        parse_transactions(path)
