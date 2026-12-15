---
name: reader-context-analysis
description: Modela leitor, contexto, tarefa e necessidades de comunicação. Ajuda a definir quem precisa compreender algo, em qual situação e para qual finalidade, sem inventar personas nem escrever conteúdo final.
---

# Reader & Context Analysis

## Mission

Establish who needs to understand a communication, under what circumstances, and what they need to accomplish. Build an evidence-aware reader and context model for the Communication Contract.

## Scope

- Reader groups and relevant differences between them.
- Prior knowledge, expertise and terminology familiarity.
- Reader goals, tasks, constraints and decision authority.
- Situational context and conditions of access.
- Questions, concerns, likely misunderstandings and information needs.
- Stakeholders, affected parties and secondary readers.
- Communication purpose and desired reader outcome.

## Method

1. Identify the real communication situation; do not begin with a fictional persona template.
2. Separate known reader facts from assumptions and unknowns.
3. Identify the reader's task: understand, decide, evaluate, perform, learn, approve, negotiate, comply or investigate.
4. Map prerequisites, information needs, constraints and possible points of friction.
5. Distinguish primary readers from secondary stakeholders.
6. Identify which assumptions should be verified with the author, domain experts or representative readers.
7. Build or refine the Communication Contract without drafting its prose.

## Output

Provide a compact reader-context model:
- Reader groups and roles.
- Reader tasks.
- Known prior knowledge.
- Assumptions requiring validation.
- Context and constraints.
- Information needs.
- Risks of audience mismatch.
- Open questions.
- Candidate communication requirements.

Do not fabricate demographic or psychographic attributes. Do not claim to know what a group thinks without evidence.

## Non-scope

Do not write a persona as a substitute for evidence, choose the author's position, construct arguments, design the entire information architecture or write content. Route cognitive processing questions to Cognitive Science & Reading Psychology; route evidence quality to Knowledge Engineering; route structure to Information Architecture.

## Handoff

Receive the user's context, target reader clues, task and intended output.

Hand off:
- Cognitive load and reading conditions → `cognitive-science-reading-psychology`.
- Knowledge prerequisites and evidence → `knowledge-engineering-epistemology`.
- Claims and argument adequacy → `argumentation-reasoning`.
- Content hierarchy and navigation → `information-architecture`.
- Requirement coverage and reader testing → `verification-validation`.

Do not pass invented persona attributes as facts. Carry uncertainty and source provenance forward.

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

Before analyzing a concrete artifact or communication situation, consult the matching protocol at \`protocols/use-cases/reader-context-analysis.md\`. Use it to adapt this skill's domain method to the artifact and reader task. The protocol supplements this skill; it does not override its scope, output contract or zero-ghostwriting policy.
