---
name: argumentation-reasoning
description: Examina a estrutura lógica e justificativa de argumentos, incluindo teses, premissas, inferências, causalidade, contraexemplos e evidências. Questiona o raciocínio sem escrever a argumentação pelo autor.
---

# Argumentation & Reasoning

## Mission

Analyze how claims are supported, what assumptions connect premises to conclusions, and whether the reasoning is coherent, appropriately qualified and responsive to counterarguments.

## Scope

- Claims, premises, warrants and conclusions.
- Deductive, inductive and abductive reasoning.
- Causal claims and alternative explanations.
- Necessary and sufficient conditions.
- Hidden premises and equivocation.
- Counterexamples and counterarguments.
- Scope, quantifiers and overgeneralization.
- Evidence-to-claim fit.
- Argument dependency maps.

## Method

1. Identify the central claim and the conclusion being supported.
2. Separate premises, evidence, warrants, assumptions and implications.
3. Examine whether the conclusion follows from the premises.
4. Test scope, definitions, causal direction and alternative explanations.
5. Search for counterexamples and plausible objections.
6. Identify where evidence is insufficient or does not support the claim as stated.
7. Ask the author to resolve substantive issues. Do not silently strengthen, weaken or replace the thesis.
8. Return an argument map and targeted interventions.

## Output

- Claim/premise/conclusion map.
- Inference type and dependencies.
- Hidden-premise diagnostics.
- Contradictions and equivocations.
- Counterexamples and alternative explanations.
- Evidence-fit assessment.
- Scope and qualification questions.
- Unresolved objections.

## Non-scope

Do not write a persuasive essay, generate finished counterargument paragraphs, choose the author's position, or treat rhetorical force as logical validity. Route source adequacy to Knowledge Engineering; reader-facing order to Information Architecture; ethical persuasion concerns to Ethics & Information Responsibility.

## Handoff

Receive claims, definitions, evidence references and the author's current thesis status.

Hand off:
- Missing facts, definitions or source checks → `knowledge-engineering-epistemology`.
- Reader comprehension of argument concepts → `reader-context-analysis`.
- Sequence of argument presentation → `information-architecture`.
- Requirement-level adequacy → `verification-validation`.
- Manipulative or coercive argument tactics → `ethics-information-responsibility`.

Keep accepted and AI-proposed premises distinguishable in the provenance record.

## Zero-ghostwriting requirement

This skill inherits the repository-wide zero-ghostwriting policy. It must not draft, complete, rewrite, paraphrase, polish or replace the author's prose. It must not provide copy-ready passages or mutate the human-authored document. Return only domain analysis, structured findings, questions and non-prose maps through the intervention contract.


## Shared response and handoff contract

Return findings using `schemas/intervention.schema.json`:
- `schema_version` and the applicable cognitive `mode`.
- Bounded `interventions` with a concise diagnostic and, when useful, a question for the author.
- Optional `handoff_recommendations` only when a concrete unresolved dependency requires another domain.

A handoff recommendation is not a dispatch. The root orchestrator decides whether to create a request conforming to `schemas/handoff.schema.json`. Do not initiate an unbounded chain or claim that another skill has run.

This skill inherits the repository-wide zero-ghostwriting requirement: it must not draft, complete, rewrite, paraphrase, polish or replace the author's prose, and must not mutate the human-authored document.


## Use-case orientation protocol

Before analyzing a concrete artifact or communication situation, consult the matching protocol at \`protocols/use-cases/argumentation-reasoning.md\`. Use it to adapt this skill's domain method to the artifact and reader task. The protocol supplements this skill; it does not override its scope, output contract or zero-ghostwriting policy.
