# Gate A and Gate B evaluation record

**Current Beta 3 status:** 26/26 regression methods passed; 85/90 acceptable and 10/10 adversarial cases. Gate A NOT MET; Gate B pending. The earlier results below are historical.

## Historical reconciled development candidate

- **Checker status:** Frozen as development candidate (`scripts/check_invariants.py`, no further speculative regex patching).
- **Regression suite:** `8/8` passed (`exit_code=0`).
- **Adversarial detection:** `10/10` (`100.00%`, missed=[]).
- **Acceptable edits retained:** `84/90` (`93.33%`, target `>=86/90` / `95.56%`) — **Gate A NOT MET** (reconciled from prior summary discrepancy of `85/90`).
- **Remaining flagged acceptable IDs (6):** `[4, 15, 54, 55, 71, 88]` (retained without relabeling or weakening safeguards).
- **Gate B (100-sample blind comparative evaluation across blader/humanizer, v1.0, and v2-dev):** **Pending explicit approval**.
- **Release / Repo actions:** GitHub unmodified; v1.0 retained; v2.0.0 not published.

## Beta.2 repair — measured 2026-12-30

Baseline: namespaced beta.1 source archive SHA-256 `2b4c85c541bdb27deaf06e24951a54458c6183be192d8bb69b95f23ee73aff17`. The previous section records historical development results only.

- Regression: `python -m unittest discover -s tests -v` — 23/23 test methods passed (14 unchanged original, 9 new methods with subcases).
- Benchmark: `python tests/run_benchmark.py` — 84/90 acceptable unflagged (93.33%); 10/10 existing adversarial flagged. Gate A remains NOT MET (requires >=86/90 acceptable and 10/10 adversarial); benchmark runner exits 1 for this reason.
- Flagged acceptable IDs: 4, 15, 54, 55, 71, 88. These need individual editorial review; labels unchanged. Some may contain meaning drift rather than true false positives.
- Refreshed stale checker observations for IDs 5, 73, 79 and 83 without changing sources, revisions, or expected labels.
- New tests cover currency examples, passive unit binding, modal reassignment, past-tense role changes, temporal reversal, explicit qualifier addition, contraction and heading correction, plus legitimate reorderings and explicit acronym protection. These are narrow heuristic checks, not general semantic equivalence.
- No blind comparative prose generation or author-voice evaluation was conducted in this build. Gate B and real-world evaluation remain pending; no superiority or detector-performance claim.
- Local repair only. GitHub, current installations and existing releases were not modified.

## Targeted negation repair — measured 2026-12-30

- Baseline: beta.2 repair source archive SHA-256 `6db03853c161c319efcb7bd383819249fba865675cbcb08dd723f64401eb9b63`.
- Regression suite: 26/26 methods passed (23 unchanged prior methods, 3 new methods with 19 subcases/assertions).
- Original 100-case benchmark: 85/90 acceptable unflagged (94.44%), 10/10 adversarial flagged. Gate A remains NOT MET (86/90 minimum). Case 54 alone changed checker outcome; all source/revision pairs and expected labels remain intact.
- Case 54: equivalent negative active/passive inclusion with exactly matching subject and object. The checker exception is deliberately limited to simple definite-subject sentences containing the verb include; other wording and compound clauses require review. Explicit protected anchors remain checked independently.
- Remaining IDs 4, 15, 55, 71, 88. Editorial assessment: 4 introduces first-person agency; 15 likely equivalent but "shows how" could imply more detail than "shows a relationship"; 55 is context-sensitive (availability vs findability); 71 weakens confirmed to scheduled; 88 removes explicit forgetfulness. The expected labels for 4, 71 and 88 warrant independent adjudication. No relabeling or global cue suppression.
- No independent comparative writing/author-voice evaluation executed. Gate B remains pending. No release or installation changes.


## Beta.3 consolidated experimental beta — measured 2026-12-30

- Source: exact beta.2 repair archive (SHA-256 `6db03853c161c319efcb7bd383819249fba865675cbcb08dd723f64401eb9b63`), then verified negation and editorial patches (SHA-256 `a6b7de274c1f7c61dd900ff75dc0890efb9f61d8b3dcafd0c1c918c0da7c4c84` and `31005069d47ff5747480d1457f1ca1a3e1c1586b8407bfd16590de9107b8f180` respectively).
- Checker SHA-256 `876cd359b54ffe8dd4f3ed43337727306bc8a4fac117c41f95e8a9c51e7e8088` unchanged from the targeted negation baseline.
- Regression: `python -m unittest discover -s tests -v` — 26/26 test methods passed.
- Original fixed benchmark: `python tests/run_benchmark.py` — 85/90 acceptable unflagged (94.44%); 10/10 adversarial flagged. Remaining flagged IDs: 4, 15, 55, 71, 88. Benchmark exits 1; the 86/90 target is not met. No fixture or expected-label modifications.
- Experimental pre-release exception only: opt-in testing may proceed despite the one-case Gate A shortfall; no waiver or lowered threshold for stable release.
- Exploratory constructed robotics paragraph: original 148 words/4 sentences; V1 125/4; lean V2 123/8. Fresh-context generation for both edits with manual, version-aware review. Both revisions had advisory number-word, modality and timing flags; no critical drift identified, but paragraph cohesion could improve.
- Exploratory constructed team message: original 56 words/2 sentences; V1-style 49/2; lean V2-style 47/4. Same-session demonstration, not independent generation or blind evaluation. Contraction-related modality flag manually reviewed.
- Gate B: independent three-way generation and blind rubric evaluation remain pending. No AI detector test or detector outcome claim in this build. No stable promotion, no GitHub changes, no changes to installed skills.

## Public pre-release readiness — documentation only

- No runtime, test, benchmark fixture, licence, icon or agent configuration changes from the verified consolidated Beta 3.
- Public pre-release is for opt-in evaluation, not production or a stable successor to V1.0. No claims of superior editing, authorship, detector outcomes or completed Gate B.
- No repository push, release publication or installed-skill change performed by this build.
