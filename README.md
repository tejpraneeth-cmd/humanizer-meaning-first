# Humanizer — Meaning First

**V2.0.0-beta.3 — experimental pre-release; not production-ready**

V1.0 remains the stable baseline. Beta 3 is available for opt-in evaluation only. Do not use it as a substitute for technical, academic or professional review.

A meaning-preserving editorial skill for AI assistants. Improve awkward, repetitive or overly formulaic writing without introducing unsupported information, losing detail or changing the author's intent.

Designed for academic writing, technical reports, research papers, project documentation, presentations, emails and everyday writing.

## Features

- **Sentence locking:** preserve sentence count and order in Strict mode; other modes use contiguous groups.
- **Meaning preservation:** retain facts, numbers, units, citations, technical terminology, conditions, uncertainty and logical relationships.
- **Natural editing:** improve grammar, sentence construction, flow and word choice without forcing casual language or unnecessary synonym substitutions.
- **Author voice:** retain the original viewpoint, register, meaningful imagery and distinctive details.
- **Source language:** follow source spelling and language by default; respect the user's requested variety and established house style.
- **Two-way review:** check the revision against the original for both added and missing information.
- **Automated invariant checks:** optionally run a local Python checker to flag changes in selected anchors, numerical values, written-out numbers, ordinals, directional terms and logical markers.
- **Conservative fallback:** retain an original sentence if a faithful improvement cannot be established.

## Example

**Original**

> In order to conduct an assessment of the proposed car, twelve volunteers were asked to perform the second trial in an indoor setting. The right glove is responsible for controlling the navigation of the car, while the left glove is responsible for controlling the gripper.

**Edited**

> To assess the proposed car, twelve volunteers were asked to perform the second trial indoors. The right glove controls the car's navigation, while the left glove controls the gripper.

Both sentences preserve the participant count, trial order, setting and control assignments. This is an illustrative example, not a reported experimental result.

## How to use

This repository contains an Agent Skill, not a standalone application or an AI-detection service.

1. Obtain the repository files and keep the skill's folder structure intact.
2. Import the skill folder (or a supported archive of it) into an AI assistant that supports custom Agent Skills. The exact installation procedure depends on the host.
3. Select or explicitly invoke the `humanizer-meaning-first-beta` skill (keep stable `humanizer` installed separately) and provide the text or document to edit. Beta 3 uses the existing beta skill name, so importing it may replace an installed earlier beta. Back up that beta before importing; do not overwrite the stable skill.

The install ZIP contains the runtime skill, licence, configuration, icon, references and checker. The source ZIP additionally contains this README, changelog, tests and benchmark history.

Example request:

> Use the Humanizer beta in Academic mode to improve the following passage. Follow the source language and preserve every fact, technical term, number, citation and qualification. Split or merge sentences within paragraphs only where this improves clarity.

You can also request grammar-only proofreading, natural editing, simplification or an editorial review. Strict mode requires explicit permission to change sentence boundaries. Academic, Presentation and Personal modes permit contiguous sentence groups within a paragraph or bullet. Source language and spelling are the default; explicit user preference overrides this.

## Editing workflow

1. Diagnose the reader's actual comprehension problem before rewriting.
2. Edit within the selected mode; grouped modes permit sentence splitting and merging within paragraphs or bullets where helpful.
3. Compare the revision against the exact source in both directions. Preserve quantities, units, attribution, roles, uncertainty and implementation status. Use the optional checker for literal and logical anchors.
4. Compare the original with the candidate for clarity, cohesion and fidelity. Keep the original when no meaningful improvement is possible; regard checker flags as review prompts, not automatic rejections.

Optional same-genre author samples can guide style but never supply facts. Default output is clean copy-ready text; ask for an edit summary or review if desired. The original checker and prior regression tests are unchanged. The skill is not intended to bypass AI detectors.

## Optional automated verification

The checker uses Python 3 and its standard library. From the repository root, run:

```bash
python3 scripts/check_invariants.py SOURCE.txt REVISION.txt \
  --scope blocks \
  --aligned-pairs PAIRS.json \
  --review-logic \
  --protect-file TERMS.json
```

- `SOURCE.txt` and `REVISION.txt`: the exact original and edited UTF-8 text.
- `PAIRS.json`: a JSON array containing ordered, complete source/revision pairs. Each object has exactly two string fields, `source` and `revision`. In Strict mode include one pair per sentence or other discrete text unit. In other modes use contiguous sentence groups where appropriate. In all modes cover both files in their original order.
- `TERMS.json`: a JSON array of exact terms, names or phrases selected from the source for protection. Use `[]` if there are no additional terms.

For example, an illustrative alignment file for a one-sentence document is:

```json
[
  {
    "source": "The right glove is responsible for controlling the car.",
    "revision": "The right glove controls the car."
  }
]
```

A corresponding protected-term file could contain:

```json
["right glove"]
```

Exit codes:

| Code | Meaning |
| --- | --- |
| 0 | No differences detected in the scanned anchors |
| 1 | One or more differences require review |
| 2 | Invalid input, protected anchors or alignment |

Always review the results in context. A clean report is not proof of semantic equivalence, factual correctness or citation validity.

## Repository structure

```text
.
├── README.md
├── CHANGELOG.md
├── LICENSE
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   └── icon.svg
├── references/
│   ├── editing-examples.md
│   ├── editing-modes.md
│   └── style-decisions.md
├── scripts/
│   └── check_invariants.py
├── tests/
└── benchmarks/
```

- [SKILL.md](SKILL.md) — main editorial instructions and verification workflow.
- [Editing examples](references/editing-examples.md) — examples of faithful edits and meaning-drift risks.
- [Style decisions](references/style-decisions.md) — context-sensitive guidance for style and genre.
- [Invariant checker](scripts/check_invariants.py) — optional literal and logic-marker verification.

## Validation and limitations

Run the regression suite from the repository root:

```bash
python -m unittest discover -s tests -v
python tests/run_benchmark.py
```

Beta 3 consolidates the beta.2 repair and targeted negation patch with the lean editorial workflow. The checker and test fixtures are identical to the verified post-negation baseline. Regression results: 26/26 methods passed; 85/90 acceptable edits unflagged and 10/10 adversarial cases flagged. Gate A remains below its 86/90 threshold; the benchmark runner returns 1. Gate B remains open. Experimental pre-release distribution is permitted for evaluation only; stable promotion remains blocked. See [measured results](benchmarks/results.md) for the current benchmark and remaining release gates. The prewritten benchmark tests checker behaviour, not the quality of generated prose. Independent comparative writing evaluation remains pending.

AI-assisted editing can still change meaning. The checker cannot establish who did what in every sentence, infer every protected term, reliably determine all sentence boundaries or confirm factual truth. Review important academic, technical and professional documents against their source before submission.

The skill does not guarantee authorship, zero hallucinations, perfect semantic equivalence or any AI-detector result. Follow the relevant institution's or publisher's policies on AI assistance.

## Attribution and licence

This is an independently modified, meaning-preserving edition based on [blader/humanizer](https://github.com/blader/humanizer), originally authored by Siqi Chen. It is not an official upstream release.

Distributed under the MIT licence. The original copyright and permission notice are retained in [LICENSE](LICENSE).

Original copyright: Copyright (c) 2025 Siqi Chen.

## V2.0 development and release policy

See `references/editing-modes.md` and `benchmarks/results.md`. Original CLI remains supported. Publish this candidate only as a GitHub pre-release from a separate beta branch; do not merge it into the stable branch or mark it as the latest stable release. Stable V2 requires the existing Gate A threshold (at least 86/90 acceptable revisions unflagged and all 10 adversarial cases flagged) and a completed independent comparative prose evaluation (Gate B). No performance claim regarding AI detectors is made.
