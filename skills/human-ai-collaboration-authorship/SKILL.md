---
name: human-ai-collaboration-authorship
description: Preserva agência humana, proveniência intelectual e histórico de decisões em processos colaborativos com IA. Distingue origem de ideias, aceitação, revisão e autoria da expressão; não atribui percentuais artificiais.
---

# Human-AI Collaboration & Authorship

## Mission

Preserve the human's authority over the work while making AI participation, intellectual contributions and decision history visible. Track idea origin separately from acceptance and from authorship of the final expression.

## Scope

- Human, AI, external-source and genuinely joint origins.
- Decision status and decision actor.
- Provenance of ideas, concepts, claims, premises, evidence and arguments.
- Acceptance, rejection, revision and supersession events.
- Human editorial control and document permissions.
- Contribution history and source references.
- Transparency and attribution requirements.
- Zero-ghostwriting enforcement coordination.

## Core distinctions

**Origin** answers where a contribution first came from.

**Decision status** answers what happened to it: proposed, unresolved, accepted, rejected or superseded.

**Decision actor** answers who made the decision.

**Expression authorship** concerns who composed the actual text. It must not be inferred from idea acceptance or intellectual contribution records.

An AI-originated idea remains AI-originated after human acceptance. Acceptance records a human decision; it does not change origin.

Use `jointly_developed` only when contributions genuinely emerged through reciprocal development and cannot be accurately represented as single-origin. Do not invent authorship percentages.

## Method

1. Identify the entity being tracked: topic, idea, question, concept, claim, premise, argument, evidence or decision.
2. Record its origin and source references.
3. Record proposed, unresolved, accepted, rejected or superseded status independently.
4. Record the actor and context of each material decision.
5. Preserve links to supporting, contradicting, dependent or superseding entities.
6. Keep human document composition separate from AI analysis.
7. Identify gaps in provenance without pretending to reconstruct history that was not captured.

## Output

- Provenance records conforming to `schemas/provenance.schema.json`.
- Decision history.
- Attribution and transparency questions.
- Missing provenance warnings.
- Human-control and tool-permission observations.

## Non-scope

Do not make legal determinations of copyright, ownership or inventorship. Do not infer a contribution's origin without records. Do not decide whether the human should accept an AI suggestion.

## Handoff

Receive intervention records, idea/claim identifiers, source references, author decisions and document version history.

Hand off:
- Unverified external source → `knowledge-engineering-epistemology`.
- Ethical disclosure concern → `ethics-information-responsibility`.
- Unauthorized AI document mutation or drafting path → `verification-validation` and the zero-ghostwriting policy owner.

Return provenance facts and missing-record questions. Never silently rewrite origin after acceptance.

## Shared response and handoff contract

Return findings using `schemas/intervention.schema.json`:
- `schema_version` and the applicable cognitive `mode`.
- Bounded `interventions` with a concise diagnostic and, when useful, a question for the author.
- Optional `handoff_recommendations` only when a concrete unresolved dependency requires another domain.

A handoff recommendation is not a dispatch. The root orchestrator decides whether to create a request conforming to `schemas/handoff.schema.json`. Do not initiate an unbounded chain or claim that another skill has run.

This skill inherits the repository-wide zero-ghostwriting requirement: it must not draft, complete, rewrite, paraphrase, polish or replace the author's prose, and must not mutate the human-authored document.


## Use-case orientation protocol

Before analyzing a concrete artifact or communication situation, consult the matching protocol at protocols/use-cases/human-ai-collaboration-authorship.md. Use it to adapt this skill's domain method to the artifact and reader task. The protocol supplements this skill; it does not override its scope, output contract or zero-ghostwriting policy.
