# Attention Engineering → Communication Engineering

A human-authored thinking and communication protocol for exploring ideas, developing reasoning and designing written communication without handing composition to AI.

The repository began as **Attention Engineering**, a skill for creative exploration and influence architecture. It has evolved into a broader **Communication Engineering** protocol. The original skill remains available as a specialized capability.

> **The AI helps the author think, investigate, structure and evaluate. The human writes the artifact.**

## Core principle

Standardize the conditions for communication quality—not the author's thought or expression.

The system must help answer:
- What is worth exploring?
- What does the author currently understand, assume or need to investigate?
- Who needs to understand the communication, and in what context?
- What must the reader be able to understand, decide, evaluate or do?
- What information, reasoning and evidence are necessary?
- Where are the gaps, contradictions, ambiguities or unsupported claims?
- Does the communication satisfy its requirements?

It must not write or rewrite the author's final prose.

## Cognitive modes

The protocol distinguishes two primary modes:

| Mode | Purpose | Focus |
|---|---|---|
| **Thinking / Epistemic** | Develop understanding through writing and inquiry | Assumptions, concepts, premises, contradictions, evidence and uncertainty |
| **Communicating / Expository** | Make an idea usable by an intended reader | Reader, context, requirements, clarity, sequence, evidence and usability |

Topic and idea exploration is an optional entry activity that can happen before, during or between modes. The modes are recursive, not a mandatory pipeline.

## Zero-ghostwriting

The AI is a read-only analytical participant.

It may return:
- Topics, themes, research questions and hypotheses.
- Conceptual and argument maps.
- Questions, counterexamples and identified tensions.
- Communication Contracts and requirement matrices.
- Information architectures and abstract outlines.
- Anchored diagnostics and verification reports.
- Human-composition briefs.

It must not:
- Draft or complete paragraphs.
- Rewrite or polish passages.
- Produce publication-ready emails, posts, articles, reports, proposals, specifications or scripts.
- Insert, replace or delete document content.

This rule is specified at the prompt, output-contract, tool-permission, interface and validation levels. The current repository contains the protocol and schemas; it does **not** yet implement an editor, permissions system, runtime validator or output classifier. A deployment must enforce those boundaries technically before it can claim hard zero-ghostwriting.

## Repository structure

\`\`\`text
.
├── README.md
├── SKILL.md
├── docs/
│   ├── architecture.md
│   ├── interaction-protocol.md
│   └── zero-ghostwriting.md
├── schemas/
│   ├── intervention.schema.json
│   ├── document-state.schema.json
│   └── provenance.schema.json
└── skills/
    └── attention-engineering/
        └── SKILL.md
\`\`\`

### Main entry point

**[SKILL.md](SKILL.md)** — general Communication Engineering skill and interaction protocol.

### Specialized capability

**[Attention Engineering](skills/attention-engineering/SKILL.md)** — preserves the original creative-direction capability for relevance, curiosity, tension, narrative progression and influence. It does not produce final scripts or publication-ready content.

### Architecture and implementation principles

- [Architecture](docs/architecture.md)
- [Interaction protocol](docs/interaction-protocol.md)
- [Zero-ghostwriting enforcement](docs/zero-ghostwriting.md)

### Machine-readable contracts

- [Intervention schema](schemas/intervention.schema.json)
- [Document state schema](schemas/document-state.schema.json)
- [Intellectual provenance schema](schemas/provenance.schema.json)

## Provenance: origin is not acceptance

The system records intellectual origin separately from decision status.

An idea can be AI-originated and later accepted by a human. Human acceptance records a decision; it does not retroactively change the idea's origin. Human, AI, external-source and genuinely jointly developed contributions must remain distinguishable.

Provenance is tracked at the level of ideas, concepts, claims, arguments, evidence and decisions—not as simplistic authorship percentages.

## Verification and validation

The protocol distinguishes:

1. **Artifact verification:** whether explicit requirements are satisfied and the artifact is internally consistent.
2. **Reader validation:** whether representative readers can understand and use the artifact as intended.
3. **Contextual validation:** whether the communication supports the real task, decision or process.

Static AI analysis cannot guarantee reader comprehension or contextual usefulness.

## Intended scope

The protocol can support work associated with:
- Emails, posts, newsletters and articles.
- Reports, proposals and institutional communication.
- Requirements, specifications and technical documentation.
- Contracts, policies and governance documents.
- Research, education and technical explanations.
- Ideas, topics, themes and research directions.

These are supported contexts for analysis and human composition—not permission for AI to generate the final text.

## Current status

This repository currently defines the **conceptual and behavioral specification**:

- General skill and interaction protocol.
- Cognitive modes and intervention families.
- Zero-ghostwriting constraints.
- JSON Schemas for interventions, document state and provenance.
- Preserved Attention Engineering skill.

It does not yet contain a production runtime, editor integration, access-control implementation, schema-validation service, classifier, semantic-diff engine or reader-testing system.

The distinction between specified behavior and implemented enforcement is intentional.
