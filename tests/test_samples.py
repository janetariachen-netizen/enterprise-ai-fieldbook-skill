import csv
import unittest
from pathlib import Path

from examples.check_inventory import result


EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class FieldbookTests(unittest.TestCase):
    def test_scorecard_totals(self):
        fields = ["frequency", "rules", "data", "risk_control", "measurement", "owner"]
        with (EXAMPLES / "pilot-scorecard.csv").open(newline="", encoding="utf-8") as source:
            for row in csv.DictReader(source):
                scores = [int(row[name]) for name in fields]
                self.assertTrue(all(1 <= score <= 5 for score in scores))
                self.assertEqual(sum(scores), int(row["total"]))

    def test_missing_fields_and_zero_are_distinct(self):
        with (EXAMPLES / "inventory.csv").open(newline="", encoding="utf-8") as source:
            rows = list(csv.DictReader(source))
        self.assertEqual([result(row) for row in rows],
                         ["70 each available", "hold: missing unit", "hold: missing allocated"])
        self.assertEqual(result(dict(rows[2], allocated="0")), "18 each available")
        self.assertEqual(result(dict(rows[2], allocated="19")), "hold: reconcile quantities")


if __name__ == "__main__":
    unittest.main()
