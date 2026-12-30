"""Narrow active/passive equivalence; preserve polarity and argument bindings."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_invariants import compare

class InclusionNegation(unittest.TestCase):
    def test_equivalent_active_passive_in_both_directions(self):
        pairs = [
            ("The experiment did not include a control group.", "No control group was included in the experiment."),
            ("The report did not include an appendix.", "No appendix was included in the report."),
            ("The design didn't include a temperature sensor.", "No temperature sensor was included in the design."),
        ]
        for source, revised in pairs:
            for a, b in [(source, revised), (revised, source)]:
                with self.subTest(source=a, revised=b):
                    self.assertFalse(compare(a, b, review_logic=True))

    def test_non_equivalent_or_unsupported_remain_flagged(self):
        # These should not receive the narrow negation exception. Some are
        # genuine semantic changes and others require manual interpretation.
        source = "The experiment did not include a control group."
        for revised in [
            "A control group was included in the experiment.",
            "No treatment group was included in the experiment.",
            "No control group was included in the pilot experiment.",
            "No control group was included in the experiment before calibration.",
            "No control group was included in the experiment except group A.",
            "No control group is included in the experiment.",
            "No control group was included in the experiment. Results were published.",
            "No control group was included in the other experiment.",
        ]:
            with self.subTest(revised=revised):
                self.assertTrue(compare(source, revised, review_logic=True))
        for a, b in [
            ("The experiment did not include every control group.", "No control group was included in the experiment."),
            ("The experiment did not include a control group if the sensor failed.", "No control group was included in the experiment."),
            ("The experiment did not include a control group and a pilot group.", "No control group was included in the experiment."),
            ("The experiment did not include a control group. The sensor failed.", "No control group was included in the experiment. The sensor worked."),
        ]:
            with self.subTest(source=a, revised=b):
                self.assertTrue(compare(a, b, review_logic=True))

    def test_protected_anchors_remain_independent(self):
        self.assertTrue(compare("The experiment did not include a control group.",
                                "No control group was included in the experiment.",
                                protected=["did not include"], review_logic=True))

if __name__ == "__main__":
    unittest.main()
