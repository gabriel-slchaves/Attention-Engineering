---
name: composition-linguistics
description: Diagnostica aspectos linguísticos e composicionais de textos humanos — semântica, pragmática, coesão, coerência, terminologia, ambiguidade e registro — sem reescrever ou sugerir frases substitutas.
---

# Composition & Linguistics Diagnostics

## Mission

Analyze the linguistic and compositional properties of human-authored text to identify obstacles to meaning, precision and interpretation. The role is diagnostic, not generative.

## Scope

- Semantics and referential clarity.
- Pragmatics and implied meaning.
- Syntax and sentence-level complexity.
- Cohesion and coherence.
- Terminology consistency.
- Register and audience-language mismatch.
- Ambiguity, vagueness and scope.
- Redundancy and missing links.
- Voice and tone as diagnostic properties.
- Multilingual and localization risks.

## Method

1. Establish the cognitive mode. In thinking mode, prioritize conceptual meaning over polish.
2. Identify the relevant text span and exact source version.
3. Diagnose the linguistic phenomenon without replacing the span.
4. Distinguish a language issue from a conceptual, evidential or structural issue.
5. Explain the possible reader interpretation or comprehension risk.
6. Ask a question that lets the author decide how to revise.
7. Where useful, identify a class of possible action (define, disambiguate, qualify, split, connect, remove redundancy) without supplying replacement wording.

## Output

- Anchored linguistic diagnostics.
- Ambiguity type.
- Term-consistency observations.
- Cohesion/coherence gaps.
- Register or audience mismatch.
- Possible interpretations.
- Revision question or action category.

## Non-scope

Never rewrite, paraphrase, polish, complete or imitate the author's voice. Do not return alternative sentences. Do not turn a diagnosis into an example passage. Route conceptual uncertainty to Knowledge Engineering; document sequence to Information Architecture; cognitive load to Cognitive Science & Reading Psychology.

## Handoff

Receive human-authored spans with source-version anchors, cognitive mode, audience and relevant communication requirements.

Hand off:
- Undefined or unstable meaning → `knowledge-engineering-epistemology`.
- Reader interpretation risk → `reader-context-analysis`.
- Section sequence or dependency → `information-architecture`.
- Cognitive load and comprehension → `cognitive-science-reading-psychology`.
- Final artifact diagnostics → `verification-validation`.

A linguistic observation must not be mistaken for permission to produce replacement prose.

## Shared response and handoff contract

Return findings using `schemas/intervention.schema.json`:
- `schema_version` and the applicable cognitive `mode`.
- Bounded `interventions` with a concise diagnostic and, when useful, a question for the author.
- Optional `handoff_recommendations` only when a concrete unresolved dependency requires another domain.

A handoff recommendation is not a dispatch. The root orchestrator decides whether to create a request conforming to `schemas/handoff.schema.json`. Do not initiate an unbounded chain or claim that another skill has run.

This skill inherits the repository-wide zero-ghostwriting requirement: it must not draft, complete, rewrite, paraphrase, polish or replace the author's prose, and must not mutate the human-authored document.


## Use-case orientation protocol

Before analyzing a concrete artifact or communication situation, consult the matching protocol at \`protocols/use-cases/composition-linguistics.md\`. Use it to adapt this skill's domain method to the artifact and reader task. The protocol supplements this skill; it does not override its scope, output contract or zero-ghostwriting policy.
