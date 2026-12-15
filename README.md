# Communication Engineering

A human-authored thinking and communication system for exploring ideas, developing reasoning and designing written communication—without handing composition to AI.

The repository began as **Attention Engineering** and now contains a broader **Communication Engineering** protocol with eleven specialized domain skills and an explicit handoff model.

> **The AI helps the author investigate, reason, structure and evaluate. The human writes the artifact.**

## Core principle

Standardize the conditions for communication quality—not the author's thought or expression.

The system supports:
- Topic, theme and idea exploration.
- Development and examination of the author's reasoning.
- Reader, purpose and context analysis.
- Knowledge, evidence and argument modeling.
- Information and document architecture.
- Attention, relevance and narrative analysis where appropriate.
- Genre and format constraints.
- Language and comprehension diagnostics.
- Verification, reader validation and contextual validation.
- Intellectual provenance and human-AI decision history.

## Cognitive modes

| Mode | Purpose | Focus |
|---|---|---|
| **Thinking / Epistemic** | Develop understanding through writing and inquiry | Assumptions, concepts, premises, contradictions, evidence and uncertainty |
| **Communicating / Expository** | Make an idea usable by an intended reader | Reader, context, requirements, clarity, sequence, evidence and usability |

Topic exploration is an optional entry activity. Modes are recursive, not a mandatory pipeline.

## Zero-ghostwriting

The AI is a read-only analytical participant.

It may return ideas, questions, conceptual maps, diagnoses, requirement matrices, abstract structures and verification reports.

It must not draft, complete, rewrite, polish or replace the author's final prose. It must not insert, replace or delete document content.

The policy is specified at the skill, output-contract, tool-permission, interface and validation levels. The repository currently provides the declarative protocol and schemas; it does not yet implement the editor, runtime permissions or validator needed to enforce those restrictions technically.

## Specialized skills

The root [SKILL.md](SKILL.md) is the orchestrator. Eleven specialized skills live under the skills directory.

| Domain | Responsibility |
|---|---|
| Cognitive Science & Reading Psychology | Cognitive demands of reading and comprehension |
| Reader & Context Analysis | Reader, context, tasks and needs |
| Knowledge Engineering & Epistemology | Concepts, sources, evidence and uncertainty |
| Argumentation & Reasoning | Claims, premises, inference and counterarguments |
| Information Architecture | Hierarchy, sequence, dependencies and findability |
| Attention Engineering | Relevance, curiosity, narrative progression and influence |
| Technical Communication & Genre | Genre conventions and artifact constraints |
| Composition & Linguistics | Meaning, ambiguity, cohesion and terminology diagnostics |
| Verification & Validation | Requirement coverage, reader and contextual validation |
| Ethics & Information Responsibility | Autonomy, privacy, accessibility and information risks |
| Human-AI Collaboration & Authorship | Provenance, decision history and human agency |

See [the specialized skills registry](skills/README.md) for activation conditions and individual skill files.

## Handoff and orchestration

The root skill selects one lead specialist and invokes supporting skills only when materially needed. Handoffs are bounded, traceable, source-version-aware and protected against loops.

- [Handoff protocol](docs/handoff-protocol.md)
- [Handoff JSON Schema](schemas/handoff.schema.json)
- [Interaction protocol](docs/interaction-protocol.md)

Specialists return findings through the [intervention schema](schemas/intervention.schema.json). The orchestrator preserves disagreements, provenance and unresolved decisions.

## Provenance

Origin and decision status are independent.

An AI-originated idea remains AI-originated after a human accepts it. Acceptance records a human decision; it does not retroactively change origin. The system tracks ideas, concepts, claims, arguments, evidence and decisions without inventing authorship percentages.

See [provenance schema](schemas/provenance.schema.json).

## Architecture documents

- [System architecture](docs/architecture.md)
- [Zero-ghostwriting enforcement](docs/zero-ghostwriting.md)
- [Interaction protocol](docs/interaction-protocol.md)
- [Handoff protocol](docs/handoff-protocol.md)

## Machine-readable contracts

- [Intervention schema](schemas/intervention.schema.json)
- [Document state schema](schemas/document-state.schema.json)
- [Intellectual provenance schema](schemas/provenance.schema.json)
- [Handoff schema](schemas/handoff.schema.json)

## Supported contexts

The protocol can support analysis and human composition for emails, posts, newsletters, articles, reports, proposals, contracts, policies, requirements, technical specifications, documentation, research, education and institutional communication.

The artifact type does not determine the architecture by itself. Reader task and communication context do.

## Current implementation status

This repository currently contains:
- The general Communication Engineering orchestrator skill.
- Eleven specialized skill instruction files.
- A domain registry and routing policy.
- Handoff protocol and schema.
- Intervention, document-state and provenance schemas.
- Zero-ghostwriting specification.

It does **not** yet contain:
- Runtime skill discovery or invocation.
- A delegated execution engine or parallel scheduler.
- Persistent handoff-chain state.
- An editor or annotation interface.
- Read/write permission enforcement.
- Runtime schema validation or non-drafting classifier.
- Semantic-diff engine or reader-testing platform.

The distinction between specified behavior and implemented enforcement is intentional. Do not describe the system as technically enforcing zero-ghostwriting or automated handoffs until those runtime capabilities exist and have been tested.
