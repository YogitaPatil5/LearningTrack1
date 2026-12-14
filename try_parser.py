"""Try the parser from the terminal.

Usage:
    uv run python try_parser.py                     # uses the sample file
    uv run python try_parser.py path/to/other.csv   # uses your own file
"""

import sys
from pathlib import Path

from txn_parser import parse_transactions

# Find the sample file next to this script, so it works from any folder.
SAMPLE = Path(__file__).resolve().parent / "data" / "sample_transactions.csv"

path = Path(sys.argv[1]) if len(sys.argv) > 1 else SAMPLE

if not path.exists():
    sys.exit(f"File not found: {path}")

txns = parse_transactions(path)

print(f"Read {len(txns)} transactions from {path}\n")
for t in txns:
    print(t.date, t.description, t.amount)

print("\nTotal:", sum(t.amount for t in txns))
