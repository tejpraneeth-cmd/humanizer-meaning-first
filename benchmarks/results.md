# Gate A Evaluation Results (Reconciled — Frozen Development Candidate)

- **Checker status:** Frozen as development candidate (`scripts/check_invariants.py`, no further speculative regex patching).
- **Regression suite:** `8/8` passed (`exit_code=0`).
- **Adversarial detection:** `10/10` (`100.00%`, missed=[]).
- **Acceptable edits retained:** `84/90` (`93.33%`, target `>=86/90` / `95.56%`) — **Gate A NOT MET** (reconciled from prior summary discrepancy of `85/90`).
- **Remaining flagged acceptable IDs (6):** `[4, 15, 54, 55, 71, 88]` (retained without relabeling or weakening safeguards).
- **Gate B (100-sample blind comparative evaluation across blader/humanizer, v1.0, and v2-dev):** **Pending explicit approval**.
- **Release / Repo actions:** GitHub unmodified; v1.0 retained; v2.0.0 not published.
