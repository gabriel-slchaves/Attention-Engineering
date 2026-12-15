# Specialized Skills

The root `SKILL.md` is the Communication Engineering orchestrator. Each directory below contains one domain-specialized skill.

## Domain registry

| Skill | Primary responsibility | Typical trigger |
|---|---|---|
| [Cognitive Science & Reading Psychology](cognitive-science-reading-psychology/SKILL.md) | Cognitive demands of reading and comprehension | Cognitive load, prior knowledge, comprehension |
| [Reader & Context Analysis](reader-context-analysis/SKILL.md) | Reader, context, tasks and information needs | Audience and purpose are unclear |
| [Knowledge Engineering & Epistemology](knowledge-engineering-epistemology/SKILL.md) | Concepts, evidence, sources and uncertainty | Claims need grounding or research |
| [Argumentation & Reasoning](argumentation-reasoning/SKILL.md) | Claims, premises, inference and counterexamples | Thesis or reasoning needs examination |
| [Information Architecture](information-architecture/SKILL.md) | Hierarchy, sequence, dependencies and findability | Content needs organization |
| [Attention Engineering](attention-engineering/SKILL.md) | Relevance, curiosity, narrative and influence | Attention or narrative progression matters |
| [Technical Communication & Genre](technical-communication-genre/SKILL.md) | Artifact conventions and format constraints | Document genre or domain convention matters |
| [Composition & Linguistics](composition-linguistics/SKILL.md) | Meaning, ambiguity, cohesion and terminology diagnostics | Human text has language-level risks |
| [Verification & Validation](verification-validation/SKILL.md) | Requirement coverage and reader/context validation | Completeness, consistency or readiness |
| [Ethics & Information Responsibility](ethics-information-responsibility/SKILL.md) | Autonomy, privacy, accessibility and harm | Sensitive, persuasive or high-stakes communication |
| [Human-AI Collaboration & Authorship](human-ai-collaboration-authorship/SKILL.md) | Provenance, decisions and human agency | AI contributions or authorship history matter |

## Invocation rules

- Use one lead skill for the unresolved problem.
- Add supporting skills only when their work is materially needed.
- Invoke independent read-only analyses in parallel only against the same source version.
- Use sequential handoffs for dependent analysis.
- Ethics and provenance are cross-cutting; invoke when triggered.
- Do not invoke Attention Engineering by default.
- Do not invoke language diagnostics for exploratory text merely because it is rough.
- All skills inherit the repository's zero-ghostwriting policy.
- Handoffs must follow `../docs/handoff-protocol.md` and `../schemas/handoff.schema.json`.

## Scope boundary

Skills are instruction specifications. They do not, by themselves, implement tool isolation, runtime discovery, delegation, parallel execution, persistence or interface enforcement.


## Use-case protocols

Each skill has a companion protocol under protocols/use-cases/. Load both the SKILL.md and its companion protocol when the use case is known.

The complete index is [protocols/use-cases/README.md](../protocols/use-cases/README.md).

## Execution

- The root skill routes and coordinates.
- Specialists analyze only their bounded domain.
- Specialists return the shared structured intervention response.
- Optional handoff recommendations are reviewed by the orchestrator.
- The human document is never modified by a specialist.
- See [execution workflow](../docs/execution-workflow.md), [runtime architecture](../docs/runtime-architecture.md) and [handoff protocol](../docs/handoff-protocol.md).
