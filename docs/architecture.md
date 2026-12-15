

## 12. Specialized skill architecture

The eleven capability domains are implemented as specialized skills with explicit scope boundaries. The root `SKILL.md` acts as the orchestrator.

| Specialized skill | Role in the system |
|---|---|
| Cognitive Science & Reading Psychology | Analyze cognitive demands and comprehension conditions. |
| Reader & Context Analysis | Model the reader, context and reader task. |
| Knowledge Engineering & Epistemology | Organize concepts, sources, evidence and uncertainty. |
| Argumentation & Reasoning | Examine claims, premises, inference and counterarguments. |
| Information Architecture | Design hierarchy, sequence, dependencies and findability. |
| Attention Engineering | Analyze relevance, curiosity, narrative progression and influence. |
| Technical Communication & Genre Theory | Identify genre conventions, document constraints and domain requirements. |
| Composition & Linguistics Diagnostics | Diagnose meaning, ambiguity, cohesion, terminology and register without rewriting. |
| Verification & Validation | Check requirements and distinguish artifact verification from reader/context validation. |
| Ethics & Information Responsibility | Examine autonomy, manipulation, privacy, accessibility and information risks. |
| Human-AI Collaboration & Authorship | Preserve contribution provenance, decision history and human agency. |

### Operational vs. cross-cutting capabilities

Most skills are invoked when a specific analytical problem appears. Ethics & Information Responsibility and Human-AI Collaboration & Authorship are cross-cutting: their concerns may arise throughout the lifecycle and should not be confined to a final review.

Cognitive Science & Reading Psychology is a research-informed diagnostic capability, not a universal theory of every reader. Technical Communication & Genre Theory establishes conventions and constraints, but does not certify legal or regulatory compliance.

### Orchestration principle

The orchestrator selects the lead specialist, supplies a bounded handoff, collects findings and decides whether a further specialist is necessary. Specialists do not independently launch unbounded chains.

Handoffs are conditional, traceable and loop-aware. See `docs/handoff-protocol.md` and `schemas/handoff.schema.json`.

### Repository implementation boundary

The skills are currently declarative instruction files and schemas. Their existence does not mean that the runtime can automatically discover, invoke, isolate or enforce them. Those mechanisms must be implemented and tested in the execution environment.
