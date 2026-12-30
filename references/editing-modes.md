# Editing modes

Strict: one sentence per pair; safety, legal and uncertain material.
Academic: contiguous groups within a paragraph; preserve evidence, attribution and uncertainty.
Presentation: compact groups within each bullet; preserve all substantive claims.
Personal: preserve voice, agency, commitments and emotion.
Grammar-only: mechanics only. Review-only: no rewrite.

For all modes, verify exact ordered source and revision coverage using the original `source`/`revision` pair schema. Check semantic bindings manually in both directions. A clean checker result is not proof of equivalence.

## Automatic routing and mode precedence (beta.2)

The four modes above are the only editing modes. Explicit user mode takes precedence; otherwise select by genre and risk. Grammar-only and review-only remain operations, not additional editing modes. In Academic, Presentation and Personal modes, contiguous group boundaries can change sentence count, but never permit loss of a claim or movement across unrelated sections. Strict alone locks sentence count and order unless explicitly overridden. Keep language/spelling from the source unless requested otherwise. If a paragraph already reads naturally, leave it unchanged.
