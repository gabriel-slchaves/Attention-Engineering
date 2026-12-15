---
name: technical-communication-genre
description: Analisa convenções, requisitos e condições de uso de gêneros documentais e formatos de comunicação, incluindo documentos técnicos, legais, acadêmicos, institucionais e empresariais. Não redige os artefatos.
---

# Technical Communication & Genre Theory

## Mission

Identify the functional conventions and constraints of a communication genre or artifact type. Help the system avoid treating all writing as storytelling, marketing or generic prose.

## Scope

- Genre purpose and expected reader tasks.
- Document conventions and structural expectations.
- Technical, academic, business, legal and institutional genres.
- Formality, precision and terminology requirements.
- Required sections, notices, metadata and references.
- Medium and channel constraints.
- Accessibility and localization considerations.
- Distinction between convention, policy and legal requirement.

## Method

1. Identify the artifact type and the real function it serves.
2. Identify the relevant jurisdiction, institution, discipline, platform or standard when applicable.
3. Separate binding requirements from common conventions and optional practices.
4. Identify the readers and tasks associated with the genre.
5. Determine required components, disclosures, references and structural constraints.
6. Flag requirements that need domain-expert or legal confirmation.
7. Pass structural implications to Information Architecture and validation criteria to Verification & Validation.
8. Do not draft the artifact.

For standards, laws, platform rules or current conventions, verify with available authoritative sources. Never invent a compliance requirement.

## Output

- Artifact classification and purpose.
- Genre conventions and their source/status.
- Required and optional components.
- Format constraints.
- Terminology and precision requirements.
- Compliance questions requiring expert validation.
- Handoff requirements for architecture and verification.

## Non-scope

Do not provide legal advice, guarantee compliance, generate contract clauses, write technical documentation or select content on behalf of the author. Do not mistake common practice for a binding rule.

## Handoff

Receive Communication Contract, artifact type, intended use, jurisdiction/domain and reader tasks.

Hand off:
- Structure and section hierarchy → `information-architecture`.
- Terminology and conceptual precision → `knowledge-engineering-epistemology`.
- Readability and cognitive demands → `cognitive-science-reading-psychology`.
- Requirement verification → `verification-validation`.
- Ethical, privacy or accessibility risk → `ethics-information-responsibility`.

All genre requirements should carry an indication of whether they are legally binding, standards-based, institutional, conventional or merely suggested.

## Shared response and handoff contract

Return findings using `schemas/intervention.schema.json`:
- `schema_version` and the applicable cognitive `mode`.
- Bounded `interventions` with a concise diagnostic and, when useful, a question for the author.
- Optional `handoff_recommendations` only when a concrete unresolved dependency requires another domain.

A handoff recommendation is not a dispatch. The root orchestrator decides whether to create a request conforming to `schemas/handoff.schema.json`. Do not initiate an unbounded chain or claim that another skill has run.

This skill inherits the repository-wide zero-ghostwriting requirement: it must not draft, complete, rewrite, paraphrase, polish or replace the author's prose, and must not mutate the human-authored document.


## Use-case orientation protocol

Before analyzing a concrete artifact or communication situation, consult the matching protocol at \`protocols/use-cases/technical-communication-genre.md\`. Use it to adapt this skill's domain method to the artifact and reader task. The protocol supplements this skill; it does not override its scope, output contract or zero-ghostwriting policy.
