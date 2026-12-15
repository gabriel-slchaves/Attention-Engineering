---
name: information-architecture
description: Projeta a organização, hierarquia, sequência, navegação e dependências de informação em documentos e outros artefatos escritos. Produz estruturas abstratas, nunca texto final ou parágrafos redigidos.
---

# Information Architecture

## Mission

Design the organization of information so that the intended reader can orient, locate, relate and use what is needed. Structure content around the communication contract and reader tasks, not around a universal template.

## Scope

- Content inventory and classification.
- Hierarchy and grouping.
- Section and block roles.
- Reading sequence and dependencies.
- Navigation, labels and information scent.
- Progressive disclosure and cross-references.
- Findability and retrieval.
- Redundancy, gaps and misplaced information.
- Alternative document architectures.

## Method

1. Receive the communication purpose, reader tasks, content inventory and constraints.
2. Identify the information objects and their relationships.
3. Distinguish prerequisite information from supporting, optional and reference material.
4. Propose one or more abstract structures.
5. Explain the trade-offs of each structure against the reader task.
6. Identify missing blocks, unnecessary duplication and dependency violations.
7. Check whether a reader can locate high-priority information.
8. Return labels, hierarchy and structural relationships only—not drafted section content.

Use different structures where appropriate: reference-first, task-oriented, decision-oriented, chronological, conceptual, procedural or argument-led. Do not assume that every document should be linear.

## Output

- Content inventory.
- Hierarchy and section map.
- Block purpose labels.
- Dependency graph.
- Navigation and findability risks.
- Alternative structures and trade-offs.
- Missing or duplicated information.
- Open decisions.

## Non-scope

Do not formulate the author's argument, invent missing facts, decide the reader's task, or write headings and paragraphs as finished copy. Short neutral structural labels are permitted. Route reader needs to Reader & Context Analysis; knowledge dependencies to Knowledge Engineering; rhetorical progression to Attention Engineering when relevant.

## Handoff

Receive Communication Contract, reader task, content objects, claim/knowledge dependencies and format constraints.

Hand off:
- Reader-task uncertainty → `reader-context-analysis`.
- Missing concepts or evidence → `knowledge-engineering-epistemology`.
- Argument dependencies → `argumentation-reasoning`.
- Genre conventions and format constraints → `technical-communication-genre`.
- Attention and narrative progression → `attention-engineering`.
- Coverage and usability checks → `verification-validation`.

Return a structure that another human can use to compose, not a prewritten document.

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

Before analyzing a concrete artifact or communication situation, consult the matching protocol at \`protocols/use-cases/information-architecture.md\`. Use it to adapt this skill's domain method to the artifact and reader task. The protocol supplements this skill; it does not override its scope, output contract or zero-ghostwriting policy.
