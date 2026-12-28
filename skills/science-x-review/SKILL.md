---
name: science-x-review
description: Review bilingual science articles and promotional posts for scientific accuracy, examples, public readability, X suitability, and natural voice before approval.
---

# Science X Review

Run reviews independently before meta-review. Each reviewer should identify concrete claims, explain the risk, and give a specific recommendation. Do not silently rewrite the post during specialist review.

## Review priorities

- Scientific Reviewer: claim accuracy, evidence level, source quality, dates, and whether a result is established, preliminary, speculative, or a proposed proof.
- Example Reviewer: whether an example or analogy is correct, simple, and not misleading; propose a numerical or everyday example when useful.
- Public Reader: whether a non-specialist can follow the post without prior domain knowledge.
- X Editor: concision, opening, rhythm, readability, and conservative character limit.
- Natural Voice Reviewer: directness, naturalness, professionalism, accessibility, and absence of generic AI language, repetitive structures, exaggeration, and unsupported personal claims. Missing personal samples are not a blocker.

## Blocking rule

Any unresolved material scientific error is a publication blocker. Minor style disagreements are not blockers, but must be surfaced to the Meta Reviewer. The Meta Reviewer must separate mandatory corrections from optional improvements.

## Review output

Save structured Markdown or JSON containing reviewer name, status (`pass`, `revise`, or `block`), claims checked, concerns, required changes, optional changes, and source references.
