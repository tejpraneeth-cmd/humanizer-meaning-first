# humanizer-meaning-first-beta 

**v2.0 development candidate — not a validated release**

A meaning-preserving editorial skill for AI assistants. Improve awkward, repetitive or overly formulaic English without introducing unsupported information, losing detail or changing the author's intent.

Designed for academic writing, technical reports, research papers, project documentation, presentations, emails and everyday writing.

## Features

* **Sentence locking:** preserve sentence count and order in Strict mode; other modes use contiguous groups.
* **Meaning preservation:** retain facts, numbers, units, citations, technical terminology, conditions, uncertainty and logical relationships.
* **Natural editing:** improve grammar, sentence construction, flow and word choice without forcing casual language or unnecessary synonym substitutions.
* **Author voice:** retain the original viewpoint, register, meaningful imagery and distinctive details.
* **Source language:** follow source spelling and language by default; respect the user's requested variety and established house style.
* **Two-way review:** check the revision against the original for both added and missing information.
* **Automated invariant checks:** optionally run a local Python checker to flag changes in selected anchors, numerical values, written-out numbers, ordinals, directional terms and logical markers.
* **Conservative fallback:** retain an original sentence if a faithful improvement cannot be established.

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
3. Select or invoke the `humanizer` skill and provide the text or document to edit.

Example request:

> Use the Humanizer skill to improve the following passage in British English. Preserve every sentence, fact, technical term, number, citation and qualification.

You can also request grammar-only proofreading, natural editing, simplification or an editorial review. Structural changes, including splitting or merging sentences, require explicit permission.

## Editing workflow

The skill reads the complete source, aligns its sentences and other text units, identifies protected information, edits the prose and reviews the result against the original. It checks claim strength, attribution, logical dependencies, actor–action relationships, technical terminology and formatting before delivering the revision.

The goal is faithful editing rather than maximising the amount of rewritten text.

## Optional automated verification

The checker uses Python 3 and its standard library. From the repository root, run:

```bash
python3 scripts/check\_invariants.py SOURCE.txt REVISION.txt \\
  --scope blocks \\
  --aligned-pairs PAIRS.json \\
  --review-logic \\
  --protect-file TERMS.json
```

* `SOURCE.txt` and `REVISION.txt`: the exact original and edited UTF-8 text.
* `PAIRS.json`: a JSON array containing ordered, complete source/revision pairs. Each object has exactly two string fields, `source` and `revision`. Include one pair per sentence or other discrete text unit, covering both files in their original order.
* `TERMS.json`: a JSON array of exact terms, names or phrases selected from the source for protection. Use `\[]` if there are no additional terms.

For example, an illustrative alignment file for a one-sentence document is:

```json
\[
  {
    "source": "The right glove is responsible for controlling the car.",
    "revision": "The right glove controls the car."
  }
]
```

A corresponding protected-term file could contain:

```json
\["right glove"]
```

Exit codes:

|Code|Meaning|
|-|-|
|0|No differences detected in the scanned anchors|
|1|One or more differences require review|
|2|Invalid input, protected anchors or alignment|

Always review the results in context. A clean report is not proof of semantic equivalence, factual correctness or citation validity.

## Repository structure

```text
.
├── README.md
├── LICENSE
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   └── icon.svg
├── references/
│   ├── editing-examples.md
│   └── style-decisions.md
└── scripts/
    └── check\_invariants.py
```

* [SKILL.md](SKILL.md) — main editorial instructions and verification workflow.
* [Editing examples](references/editing-examples.md) — examples of faithful edits and meaning-drift risks.
* [Style decisions](references/style-decisions.md) — context-sensitive guidance for style and genre.
* [Invariant checker](scripts/check_invariants.py) — optional literal and logic-marker verification.

## Validation and limitations

During development, 33 targeted automated test cases were evaluated, including expected error detection and a known limitation involving semantic relationships. An independent academic rewriting exercise was also reviewed. These focused development checks are not a comprehensive benchmark, and a separate automated test suite is not included in this release.

AI-assisted editing can still change meaning. The checker cannot establish who did what in every sentence, infer every protected term, reliably determine all sentence boundaries or confirm factual truth. Review important academic, technical and professional documents against their source before submission.

The skill does not guarantee authorship, zero hallucinations, perfect semantic equivalence or any AI-detector result. Follow the relevant institution's or publisher's policies on AI assistance.

## Attribution and licence

This is an independently modified, meaning-preserving edition based on [blader/humanizer](https://github.com/blader/humanizer), originally authored by Siqi Chen. It is not an official upstream release.

Distributed under the MIT licence. The original copyright and permission notice are retained in [LICENSE](LICENSE).

Original copyright: Copyright (c) 2025 Siqi Chen.

## v2.0 development

See `references/editing-modes.md` and `benchmarks/results.md`. Original CLI remains supported.

