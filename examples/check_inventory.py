"""Show which sample balances have enough information for a draft availability check."""
import csv
from pathlib import Path


def result(row):
    for field in ("sku", "site", "unit", "on_hand", "allocated"):
        if not row[field].strip():
            return f"hold: missing {field}"
    try:
        on_hand, allocated = int(row["on_hand"]), int(row["allocated"])
    except ValueError:
        return "hold: expected whole units"
    if not 0 <= allocated <= on_hand:
        return "hold: reconcile quantities"
    return f"{on_hand - allocated} {row['unit']} available"


if __name__ == "__main__":
    with Path(__file__).with_name("inventory.csv").open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            print(f"{row['sku']} | {result(row)}")
