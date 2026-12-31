"""Regression coverage for the Case 55 availability/modality false positive."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_invariants import compare


class Case55AvailabilityTests(unittest.TestCase):
    def assert_accepted(self, source, revision):
        self.assertFalse(compare(source, revision, review_logic=True))

    def assert_flagged(self, source, revision):
        self.assertTrue(compare(source, revision, review_logic=True))

    def test_case_55_exact(self):
        self.assert_accepted(
            "The code is available at https://example.org/code.",
            "The code can be found at https://example.org/code.",
        )

    def test_reverse_equivalence(self):
        self.assert_accepted(
            "The code can be found at https://example.org/code.",
            "The code is available at https://example.org/code.",
        )

    def test_other_bound_availability(self):
        for subject, location in (
            ("documentation", "online"),
            ("source code", "at the specified URL"),
            ("dataset", "at https://example.org/data"),
        ):
            with self.subTest(subject=subject, location=location):
                self.assert_accepted(
                    f"The {subject} is available {location}.",
                    f"The {subject} can be found {location}.",
                )

    def test_query_string_requires_review(self):
        # Existing Beta 4 exception deliberately abstains on URL punctuation.
        self.assert_flagged(
            "The dataset is available at https://example.org/data?version=2.",
            "The dataset can be found at https://example.org/data?version=2.",
        )

    def test_changed_url(self):
        self.assert_flagged(
            "The code is available at https://example.org/code.",
            "The code can be found at https://example.org/other.",
        )

    def test_changed_subject(self):
        self.assert_flagged(
            "The code is available online.",
            "The dataset can be found online.",
        )

    def test_changed_location(self):
        self.assert_flagged(
            "The code is available online.",
            "The code can be found at the specified URL.",
        )

    def test_changed_access_scope(self):
        self.assert_flagged(
            "The repository is available to authorised users.",
            "Anyone can access the repository.",
        )

    def test_new_capability(self):
        self.assert_flagged(
            "The motor operates at 5 V.",
            "The motor can operate at 5 V.",
        )

    def test_must_to_can(self):
        self.assert_flagged("Users must authenticate.", "Users can authenticate.")

    def test_uncertainty_removed(self):
        self.assert_flagged(
            "The dataset may become available.",
            "The dataset is available.",
        )

    def test_negation_changed(self):
        self.assert_flagged(
            "The code is not available online.",
            "The code can be found online.",
        )

    def test_extra_claim(self):
        self.assert_flagged(
            "The code is available online.",
            "The code can be found online and can be redistributed.",
        )

    def test_no_exception_for_surrounding_prose(self):
        self.assert_flagged(
            "The code is available online. Users must authenticate.",
            "The code can be found online. Users can authenticate.",
        )

    def test_protected_terms_still_checked(self):
        issues = compare(
            "The code is available online.",
            "The code can be found online.",
            protected=("is available",),
            review_logic=True,
        )
        self.assertTrue(any(kind.startswith("protected term") for kind, _, _ in issues))


if __name__ == "__main__":
    unittest.main()
