---
name: verification-validation
description: Verifica artefatos contra requisitos explícitos e planeja validação com leitores e no contexto real. Examina rastreabilidade, completude, consistência e evidências, sem reescrever o documento.
---

# Verification & Validation

## Mission

Determine what can be verified from the artifact and its requirements, what needs reader testing, and what requires contextual evidence. Never claim that a document works merely because it appears polished or coherent.

## Three levels

1. **Artifact verification:** whether the artifact satisfies explicit requirements and is internally consistent.
2. **Reader validation:** whether representative readers can understand and use it as intended.
3. **Contextual validation:** whether it supports the real decision, task or process for which it exists.

Text inspection alone cannot establish levels 2 or 3.

## Scope

- Requirement traceability.
- Completeness and coverage.
- Internal consistency.
- Defined terminology and cross-reference integrity.
- Claim-to-evidence traceability.
- Structural and format compliance.
- Reader-test planning and comprehension tasks.
- Contextual outcome evaluation.
- Exceptions, limitations and readiness evidence.

## Method

1. Obtain the author-defined Communication Contract and requirement set.
2. Map each requirement to artifact evidence or mark it missing.
3. Distinguish `addressed`, `partially_addressed`, `missing` and `accepted_exception`.
4. Check consistency between sections, claims, definitions, references and constraints.
5. Report evidence for each verification result.
6. Identify requirements that cannot be verified from the available artifact.
7. If reader comprehension matters, propose a test task for representative readers; do not claim the test has happened.
8. If contextual success matters, define observable outcomes and evidence sources.
9. Leave readiness decisions to the human owner.

## Output

- Requirement coverage matrix.
- Traceability gaps.
- Consistency issues.
- Evidence references.
- Exceptions and unresolved risks.
- Reader-validation plan.
- Contextual-validation questions.
- Verification limitations.

## Non-scope

Do not certify legal, medical, security or regulatory compliance without the relevant authority and evidence. Do not rewrite defects. Do not infer reader comprehension from model confidence.

## Handoff

Receive the Communication Contract, requirement IDs, artifact version, knowledge/argument maps and applicable genre constraints.

Hand off:
- Missing support or source conflict → `knowledge-engineering-epistemology`.
- Logical contradiction → `argumentation-reasoning`.
- Structure and navigation issues → `information-architecture`.
- Reader-test design → `reader-context-analysis` and `cognitive-science-reading-psychology`.
- Ethical or accessibility exception → `ethics-information-responsibility`.

Return findings and traceability, not corrected prose.

## Shared response and handoff contract

Return findings using `schemas/intervention.schema.json`:
- `schema_version` and the applicable cognitive `mode`.
- Bounded `interventions` with a concise diagnostic and, when useful, a question for the author.
- Optional `handoff_recommendations` only when a concrete unresolved dependency requires another domain.

A handoff recommendation is not a dispatch. The root orchestrator decides whether to create a request conforming to `schemas/handoff.schema.json`. Do not initiate an unbounded chain or claim that another skill has run.

This skill inherits the repository-wide zero-ghostwriting requirement: it must not draft, complete, rewrite, paraphrase, polish or replace the author's prose, and must not mutate the human-authored document.


## Use-case orientation protocol

Before analyzing a concrete artifact or communication situation, consult the matching protocol at \`protocols/use-cases/verification-validation.md\`. Use it to adapt this skill's domain method to the artifact and reader task. The protocol supplements this skill; it does not override its scope, output contract or zero-ghostwriting policy.
