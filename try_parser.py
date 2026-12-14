"""Try the parser from the terminal.

Usage:
    uv run python try_parser.py                     # uses the sample file
    uv run python try_parser.py path/to/other.csv   # uses your own file
"""

import sys

from txn_parser import parse_transactions

path = sys.argv[1] if len(sys.argv) > 1 else "data/sample_transactions.csv"

txns = parse_transactions(path)

print(f"Read {len(txns)} transactions from {path}\n")
for t in txns:
    print(t.date, t.description, t.amount)

print("\nTotal:", sum(t.amount for t in txns))
