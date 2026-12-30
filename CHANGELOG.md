## V2.0.0-beta.3 (2026-12-30) — experimental pre-release

- Consolidate beta.2 targeted negation repair and the verified editorial-engine upgrade.
- Reduce core skill instructions from 2,656 to 1,367 words; retain four editing modes, automatic routing, source-language defaults, clean output, technical safeguards and complete alignment.
- Prioritise editorial diagnosis and reader benefit; permit scoped sentence restructuring in flexible modes, retain unchanged text when it already works, and review meaning in both directions.
- Preserve the post-negation checker, original CLI, licence, icon, agent configuration, references and benchmark labels.
- Regression: 26/26 methods passed. Gate A: 85/90 acceptable edits unflagged; 10/10 adversarial flagged. Gate A remains unmet. Gate B and independent author-voice evaluation remain pending.
- Two exploratory constructed-passage comparisons show potential improvements in readability; they are not proof of superiority or detector performance.
- Package for experimental pre-release evaluation only; stable V2 remains blocked. Use the existing explicit beta skill name; importing may replace an older beta but must not replace stable V1.0.

## Beta.2 targeted negation repair (development patch)

- Recognise equivalent simple negative active/passive inclusion while requiring exact subject/object bindings; do not equate arbitrary "not" and "no".
- Preserve all prior tests and add three regression methods with positive and negative cases.
- 26/26 regression methods pass; benchmark 85/90 acceptable and 10/10 adversarial, original labels unchanged. Gate A and Gate B remain open.

## V2.0.0-beta.2 repair candidate (2026-12-30)

- Extended beta.1 checker rather than replacing it; preserved positional CLI, protected terms, alignment validation and exit codes.
- Added currency literal checks, scoped heading function-word handling, narrow passive/past-tense/modal and temporal relationship checks, explicit qualifier flags and cannot/contraction normalization.
- Clarified the four existing modes; improved paragraph-level editorial guidance without weakening meaning safeguards.
- Preserved original references and examples, adding guidance rather than replacing them. Refreshed benchmark observations and README.
- All 14 existing regression methods plus 9 new methods pass. Gate A remains 84/90 and 10/10; Gate B remains pending. Experimental repair source only, not a stable release.

## Beta packaging correction

Separate beta skill name; explicit invocation preferred. Checker-backed tests replace superficial assertions. Semantic fixtures are not model validation.

## V2.0.0-beta.1 (2026-12-30)

Status: **Beta release candidate** (V1.0 remains the stable baseline; independent blind evaluation and controlled comparative generation are pending).

### Additive Refinements
- Preserved first-person subjects and complete sentences in personal and narrative writing unless fragmentation is explicitly requested (addresses Gate B Batch 09 findings).
- Added explicit safeguards for research claim strength, uncertainty, and modality (`may` vs. `can`, `suggests` vs. `proves`).
- Reinforced boundaries between proposed vs. implemented features and objectives vs. achieved results (addresses Gate B Batch 06–07 findings).
- Reinforced preservation of responsible entities, actions, conditions, and technical relationships (addresses Gate B Batch 07–08 findings).
- Added explicit rule against unsupported additions (`you`, `on screen`, unstated sequences) and allowed already natural/accurate sentences to remain unchanged.
- Preserved original MIT `LICENSE`, `assets/icon.svg`, references, `scripts/check_invariants.py`, and existing V1.0 installation.

### Targeted Regression Tests Added
- `tests/test_regression_v2_beta.py`: Adds 6 targeted checks covering first-person subject preservation, epistemic modality (`may` vs. `can`), proposed-design qualification, objective vs. achieved phrasing, missing-attachment condition inversion, and responsible-entity preservation.

### Known Remaining Limitations
- Gate B exploratory batches (01–10; 300/300 outputs) were generated and scored in single sessions without isolated API contexts or an external blind judge.
- Gate A acceptable-revision rate remains `84/90` (below target); false-positive reduction without weakening safeguards remains ongoing work.
- Independent blind evaluation and controlled comparative generation have not yet been performed; V2.0.0-beta.1 is not declared superior to V1.0 or ready for stable release.

---

# Development candidate

Add mode routing and grouped alignment guidance, preserve source language, add conservative plain-equation scan and regression tests. Original CLI and exact alignment coverage retained. Not release-ready.
