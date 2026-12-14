# txn-parser

A tiny Python package that parses a CSV of fictitious transactions.

```python
from txn_parser import parse_transactions

for t in parse_transactions("data/sample_transactions.csv"):
    print(t.date, t.description, t.amount)
```

The CSV must have the columns `id,date,description,amount`. Dates use the `YYYY-MM-DD` format, and amounts are parsed as `Decimal`.

## Development

```bash
uv sync
uv run python -m pytest
uv run ruff check .
uv run ruff format --check .
```
