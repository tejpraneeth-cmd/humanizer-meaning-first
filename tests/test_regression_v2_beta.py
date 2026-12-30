import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_invariants import compare, relation_changes


class TestV2BetaCheckerAndFixtures(unittest.TestCase):
    """Checker-backed regression tests and separate semantic fixture validation."""

    def test_checker_flags_modality_shift_may_to_can(self):
        issues = compare("The valve may open.", "The valve can open.", review_logic=True)
        self.assertTrue(any(k == "logic cue: modality" for k, _, _ in issues))

    def test_checker_flags_negation_drop_in_device_command(self):
        issues = compare("The device must not start.", "The device must start.", review_logic=True)
        self.assertTrue(any(k == "logic cue: negation/exception" for k, _, _ in issues))

    def test_checker_flags_clause_relation_swap(self):
        src = "Controller A handles steering; controller B handles grasping."
        rev = "Controller B handles steering; controller A handles grasping."
        self.assertTrue(compare(src, rev, review_logic=True))

    def test_checker_cli_aligned_pairs_and_protected_terms(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            src_file = d / "src.txt"
            rev_file = d / "rev.txt"
            pairs_file = d / "pairs.json"
            terms_file = d / "terms.json"
            src_file.write_text("The ESP32 samples at 100 Hz.", encoding="utf-8")
            rev_file.write_text("At 100 Hz, the ESP32 samples.", encoding="utf-8")
            pairs_file.write_text(
                json.dumps([{"source": src_file.read_text(), "revision": rev_file.read_text()}]),
                encoding="utf-8",
            )
            terms_file.write_text(json.dumps(["ESP32"]), encoding="utf-8")
            proc = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts" / "check_invariants.py"),
                    str(src_file),
                    str(rev_file),
                    "--scope",
                    "blocks",
                    "--aligned-pairs",
                    str(pairs_file),
                    "--review-logic",
                    "--protect-file",
                    str(terms_file),
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)

    def test_semantic_fixtures_schema_and_source_alignment(self):
        fixture_path = ROOT / "tests" / "semantic_eval_fixtures.json"
        self.assertTrue(fixture_path.is_file())
        data = json.loads(fixture_path.read_text(encoding="utf-8"))
        self.assertEqual(len(data), 6)
        for item in data:
            self.assertIn("source", item)
            self.assertIn("policy", item)
            self.assertIn("expected_anchor", item)
            self.assertIn(item["expected_anchor"].lower(), item["source"].lower())

    def test_relation_changes_abstains_on_non_parallel_clauses(self):
        self.assertEqual(
            relation_changes(
                "Please let me know if the attachment is missing.",
                "Let me know if anything's missing from the attachment.",
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
