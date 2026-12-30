"""Reproduce checker benchmark without modifying fixtures or expected labels."""
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_invariants import compare

def evaluate():
    rows = json.loads((ROOT / "tests" / "benchmark_cases.json").read_text(encoding="utf-8"))
    report = []
    for row in rows:
        issues = compare(row["source"], row["revision"], review_logic=True)
        report.append(dict(id=row["id"], expect_pass=row["expect_pass"], checker_pass=not issues,
                           flags=[kind for kind, _, _ in issues]))
    return report

if __name__ == "__main__":
    report = evaluate()
    acceptable = [r for r in report if r["expect_pass"]]
    adverse = [r for r in report if not r["expect_pass"]]
    print(f"Acceptable unflagged: {sum(r['checker_pass'] for r in acceptable)}/{len(acceptable)}")
    print(f"Adversarial flagged: {sum(not r['checker_pass'] for r in adverse)}/{len(adverse)}")
    print("Mismatches:", [r for r in report if r["expect_pass"] != r["checker_pass"]])
    # Nonzero when the published Gate A thresholds are not met.
    sys.exit(0 if sum(r["checker_pass"] for r in acceptable) >= 86 and all(not r["checker_pass"] for r in adverse) else 1)
