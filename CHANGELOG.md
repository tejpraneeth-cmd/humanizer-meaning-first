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
