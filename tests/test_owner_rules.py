"""Owner checks (Muhammad). Run: python -m unittest -v

Part 1 checks the weight/payment-reference validation (FR-05, FR-04).
Part 2 checks the hand-calculated scoring examples in
docs/scoring-worked-examples.md against an independent reference formula.
It does NOT test Jawad's scoring.py - see tasks.md T-17 (Not Run).
EXAMPLES below can be imported to compare scoring.py output with the same values.
"""
import unittest
from fractions import Fraction

from portal.owner_rules import parse_weight, validate_payment_reference, validate_weights

IDS = [1, 2]


def good_form():
    form = {}
    for rid in IDS:
        form.update({f"education_weight_{rid}": "40", f"experience_weight_{rid}": "30",
                     f"language_weight_{rid}": "30"})
    return form


class WeightValidation(unittest.TestCase):
    def test_valid_form_accepted(self):
        clean, errors = validate_weights(IDS, good_form())
        self.assertEqual(errors, {})
        self.assertEqual(clean[1], {"education": 40, "experience": 30, "language": 30})

    def test_blank_rejected(self):
        f = good_form(); f["education_weight_1"] = "  "
        self.assertIn("education_weight_1", validate_weights(IDS, f)[1])

    def test_negative_rejected(self):
        f = good_form(); f["language_weight_2"] = "-5"
        self.assertEqual(validate_weights(IDS, f)[1]["language_weight_2"], "Cannot be negative.")

    def test_out_of_range_rejected(self):
        f = good_form(); f["experience_weight_1"] = "101"
        self.assertIn("experience_weight_1", validate_weights(IDS, f)[1])

    def test_decimal_and_text_rejected(self):
        for bad in ("30.5", "abc", "1e2", "٣٠"):
            self.assertIsNotNone(parse_weight(bad)[1], bad)

    def test_boundaries_accepted(self):
        self.assertEqual(parse_weight("0"), (0, None))
        self.assertEqual(parse_weight("100"), (100, None))

    def test_total_must_be_100(self):
        for e, x, l in ((40, 30, 29), (40, 30, 31)):
            f = good_form()
            f["education_weight_1"], f["experience_weight_1"], f["language_weight_1"] = map(str, (e, x, l))
            self.assertIn("row_1", validate_weights(IDS, f)[1])

    def test_unknown_destination_id_rejected(self):
        f = good_form(); f["education_weight_99"] = "40"
        self.assertIn("form", validate_weights(IDS, f)[1])

    def test_missing_row_rejected(self):
        f = {k: v for k, v in good_form().items() if not k.endswith("_2")}
        self.assertIn("education_weight_2", validate_weights(IDS, f)[1])


class PaymentReference(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate_payment_reference(" DEMO-002 "), ("DEMO-002", None))

    def test_invalid(self):
        for bad in (None, "", "   ", "DEMO 002", "x" * 41, "<script>"):
            self.assertIsNotNone(validate_payment_reference(bad)[1], repr(bad))


# ---- Part 2: hand-calculated examples (ratings: education, experience, language) ----
WEIGHTS = {"Canada": (40, 30, 30), "Australia": (30, 40, 30),
           "Germany": (40, 40, 20), "New Zealand": (30, 30, 40)}

EXAMPLES = {
    "EX-1 given worked example": ((4, 3, 5),
        [("New Zealand", 82.0), ("Canada", 80.0), ("Australia", 78.0), ("Germany", 76.0)]),
    "EX-2 partial tie": ((2, 2, 5),
        [("New Zealand", 64.0), ("Australia", 58.0), ("Canada", 58.0), ("Germany", 52.0)]),
    "EX-3 four-way tie": ((3, 3, 3),
        [("Australia", 60.0), ("Canada", 60.0), ("Germany", 60.0), ("New Zealand", 60.0)]),
    "EX-4 minimum boundary": ((0, 0, 0),
        [("Australia", 0.0), ("Canada", 0.0), ("Germany", 0.0), ("New Zealand", 0.0)]),
    "EX-5 maximum boundary": ((5, 5, 5),
        [("Australia", 100.0), ("Canada", 100.0), ("Germany", 100.0), ("New Zealand", 100.0)]),
}


def reference_ranking(ratings, weights):
    """Independent implementation: exact fractions, round to 1 decimal, ties by name."""
    e, x, l = ratings
    scored = []
    for name, (we, wx, wl) in weights.items():
        exact = Fraction(e * we + x * wx + l * wl, 5)
        scored.append((name, round(float(exact), 1)))
    return sorted(scored, key=lambda s: (-s[1], s[0]))


class WorkedExamples(unittest.TestCase):
    def test_hand_calculated_examples_match_reference_formula(self):
        for label, (ratings, expected) in EXAMPLES.items():
            with self.subTest(label):
                self.assertEqual(reference_ranking(ratings, WEIGHTS), expected)


if __name__ == "__main__":
    unittest.main()
