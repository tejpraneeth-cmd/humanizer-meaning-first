"""New beta.2 checks. Original beta.1 and legacy suites remain unmodified."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_invariants import compare, relation_changes

class Beta2Regression(unittest.TestCase):
    def test_currency_swaps_and_removals(self):
        for source, revision in [
            ("Budget of ₹500", "Budget of $500"),
            ("Budget of ₹2,50,000, including fees.", "Budget of $2,50,000, including fees."),
            ("Cost USD 1,250,000.", "Cost EUR 1,250,000."),
            ("Cost £500.", "Cost 500."),
        ]:
            with self.subTest(source=source):
                self.assertIn("currency amounts", [k for k, _, _ in compare(source, revision)])

    def test_currency_reordering_and_spacing(self):
        self.assertFalse(compare("Cost ₹500; fee ₹100.", "Fee ₹100; cost ₹ 500."))

    def test_passive_compound_bindings(self):
        self.assertTrue(relation_changes(
            "Motor was supplied with 5 V and sensor was supplied with 3 V.",
            "Motor was supplied with 3 V and sensor was supplied with 5 V."))
        self.assertFalse(relation_changes(
            "Motor was supplied with 5 V and sensor was supplied with 3 V.",
            "Sensor was supplied with 3 V and motor was supplied with 5 V."))

    def test_modal_binding(self):
        self.assertTrue(relation_changes(
            "The motor may start, but the sensor must stop.",
            "The motor must start, but the sensor may stop."))
        self.assertFalse(relation_changes(
            "The motor may start, but the sensor must stop.",
            "The sensor must stop; the motor may start."))

    def test_past_tense_binding(self):
        for rev in ["The motor read the bus; the sensor drove the shaft.",
                    "The motor read the shaft; the sensor drove the bus."]:
            with self.subTest(rev=rev):
                self.assertTrue(relation_changes("The motor drove the shaft; the sensor read the bus.", rev))

    def test_temporal_canonical_direction(self):
        self.assertTrue(relation_changes("The relay opens before the motor starts.", "The motor starts before the relay opens."))
        self.assertFalse(relation_changes("The relay opens before the motor starts.", "The motor starts after the relay opens."))

    def test_added_qualifier(self):
        self.assertTrue(compare("The valve opens.", "The valve opens automatically.", review_logic=True))
        self.assertFalse(compare("The valve opens automatically.", "Automatically, the valve opens.", review_logic=True))

    def test_contraction(self):
        for rev in ["The motor can't start.", "The motor can’t start.", "The motor can not start."]:
            with self.subTest(rev=rev):
                self.assertFalse(compare("The motor cannot start.", rev, review_logic=True))
        self.assertTrue(compare("The motor cannot start.", "The motor can start.", review_logic=True))

    def test_heading_and_explicit_anchor(self):
        self.assertFalse(compare("WHAT PIXXEL BUILDING", "WHAT PIXXEL IS BUILDING"))
        self.assertTrue(compare("WHAT PIXXEL IS BUILDING", "WHAT PIXXEL BUILDING", protected=["IS"]))
        self.assertTrue(compare("The IS module is active.", "The module is active."))
        self.assertTrue(compare("WHAT PIXXEL BUILDING", "WHAT XYZ IS BUILDING"))

if __name__ == "__main__":
    unittest.main()
