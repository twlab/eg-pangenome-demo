"""Regression checks for the MICB export and its local score table. No network required."""
from contextlib import redirect_stdout
import csv
from io import StringIO
from pathlib import Path
import unittest

from check_boundaries import lesson_scores, verify


def example(scored=True):
    name = "micb-scored.tsv" if scored else "micb-boundaries.tsv"
    with Path(__file__).with_name(name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def check_rows(rows, lesson=False):
    out = StringIO()
    with redirect_stdout(out):
        verify(rows, lesson)
    return out.getvalue()


class TestBoundaries(unittest.TestCase):
    def test_measured_zero(self):
        self.assertEqual(list(lesson_scores().values()).count(0), 5)
        result = check_rows(example(), lesson=True)
        self.assertIn("Graph mean 5mC 6.97%", result)
        self.assertIn("Selected mean 5mC 4.78%", result)

    def test_no_scores(self):
        self.assertIn("Means withheld", check_rows(example(False)))
        with self.assertRaises(ValueError):
            check_rows(example(False), lesson=True)

    def test_missing_one_score(self):
        rows = example()
        rows[0].update(status="missing", ONT_5mC_percent="")
        with self.assertRaisesRegex(ValueError, "Expected blank"):
            check_rows(rows)
        for row in rows:
            row.update(graph_mean_percent="", selected_mean_percent="")
        self.assertIn("16 of 17", check_rows(rows))

    def test_at_minus_seven_both_bases_must_fit(self):
        rows = example()
        for row in rows:
            row.update(shift_bp="-7", selected_start_1based="31450340",
                       selected_end_inclusive="31450517", selected_mean_percent="5.117857098579407")
        rows[0]["in_selected_interval"] = "false"
        self.assertIn("selected 14", check_rows(rows, lesson=True))
        terminal = next(r for r in rows if r["native_C_1based"] == "31450517")
        terminal["in_selected_interval"] = "true"
        with self.assertRaisesRegex(ValueError, "membership"):
            check_rows(rows)

    def test_value_swap_is_detected_even_if_means_match(self):
        rows = example()
        a, b = rows[2], rows[3]
        field = "ONT_5mC_percent"
        a[field], b[field] = b[field], a[field]
        check_rows(rows)
        with self.assertRaisesRegex(ValueError, "differ from the scored lesson"):
            check_rows(rows, lesson=True)

    def test_invalid_comparison(self):
        for key, value in [("shift_bp", "10"), ("selected_mean_percent", "0"),
                           ("graph_sha256", "other"), ("status", "unavailable")]:
            with self.subTest(key=key):
                rows = example()
                rows[0][key] = value
                with self.assertRaises(ValueError):
                    check_rows(rows)


if __name__ == "__main__":
    unittest.main()
