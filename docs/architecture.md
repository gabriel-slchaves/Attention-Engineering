# Communication Engineering Architecture

## 1. Purpose

Communication Engineering is a human-authored environment for developing ideas and designing communication across written-work contexts.

It supports exploration, reasoning, communication design, diagnosis and validation. It does not generate the final prose. The author retains control of the document, its meaning and its expression.

The repository started with Attention Engineering. That capability remains available as a specialized component, while the repository now defines a broader protocol.

## 2. Three activities that must remain distinct

### Intellectual development

Discovering what is worth thinking about:
- Topics, themes and questions.
- Research directions and hypotheses.
- Concepts and definitions.
- Claims, arguments and relationships.
- Evidence, uncertainty and alternative interpretations.

This may happen before writing or through writing.

### Communication engineering

Determining what a communication must accomplish and how a reader can understand and use it:
- Reader and context analysis.
- Communication requirements.
- Knowledge dependencies.
- Argument and information architecture.
- Genre and format constraints.
- Attention and relevance.
- Verification and validation.

### Human composition

Writing and revising the actual textual artifact. Under the current zero-ghostwriting policy, this activity remains human-controlled. The AI may diagnose or annotate; it may not draft, complete, rewrite or replace the author's prose.

These activities are connected but not interchangeable. Do not assume all users need all three.

## 3. Cognitive modes

The system has two primary cognitive modes. They are not stages in a mandatory sequence.

### Epistemic mode — writing to think

The author is developing or testing understanding.

Primary concerns:
- Assumptions and hidden premises.
- Concept definitions and boundaries.
- Logical, causal and conceptual relationships.
- Contradictions and counterexamples.
- Evidence and uncertainty.
- The status of hypotheses and conclusions.

Do not treat exploratory language as a style defect. Do not activate polish-oriented checks merely because a draft is rough.

### Expository mode — writing to communicate

The author has something to communicate and needs to examine its relationship to a reader and a context.

Primary concerns:
- Reader knowledge and task.
- Purpose and communication requirements.
- Missing context or definitions.
- Expository sequence and dependencies.
- Referential ambiguity.
- Evidence, claims and limitations.
- Relevance, findability and usability.

A defined audience does not mean the author's thinking is settled. A settled claim is not automatically true.

### Exploration

Topic and idea exploration is an optional entry activity, not a third cognitive mode. It can occur before, during or between the two modes.

The AI may propose topic candidates, questions, hypotheses and conceptual relations. Those contributions must retain AI provenance until the author makes a decision.

## 4. Communication Contract

A Communication Contract represents what a communication must accomplish. It is not a universal document template.

Relevant dimensions include:

| Dimension | Question |
|---|---|
| Context | Why does this communication exist? |
| Reader | Who needs to receive and understand it? |
| Purpose | What must the communication accomplish? |
| Reader task | What does the reader need to understand, decide, evaluate, perform, learn, approve, negotiate or comply with? |
| Knowledge | What concepts, facts and dependencies must be established? |
| Relevance | Why does each important part matter here? |
| Evidence | What supports the claims and interpretations? |
| Constraints | What technical, legal, ethical, channel, length or accessibility constraints apply? |
| Outcome | What should the reader be able to understand or do? |

The format does not determine the purpose. An email may support a decision; a report may enable approval; a technical specification may enable implementation. Derive the architecture from reader task and context.

## 5. Capability domains

The architecture draws on several knowledge domains. These are capability areas, not necessarily independent agents or skills.

1. **Cognitive science and reading psychology:** attention, memory, cognitive load, comprehension and mental models.
2. **Reader and context analysis:** audience knowledge, needs, task analysis and decision environment.
3. **Knowledge engineering and epistemology:** sources, evidence, uncertainty, definitions and knowledge representation.
4. **Argumentation and reasoning:** claims, premises, inference, counterarguments and causal reasoning.
5. **Information architecture:** hierarchy, classification, sequence, navigation and information findability.
6. **Attention Engineering:** relevance, surprise, curiosity, tension, identification and retention where appropriate.
7. **Technical communication and genre theory:** conventions and requirements of different document types.
8. **Composition and linguistics:** language, syntax, semantics, pragmatics, cohesion and style. These are diagnostic domains; final composition remains human.
9. **Verification and validation:** requirements traceability, consistency, comprehension testing and contextual usefulness.
10. **Ethics and information responsibility:** transparency, accessibility, non-manipulation and intellectual responsibility.
11. **Human-AI collaboration and authorship:** human agency, provenance, decision history and editorial control.

## 6. Invariants and variables

The system should standardize quality conditions, not thought or expression.

### Invariants

- Claims must not exceed their supporting evidence.
- The communication must serve its stated purpose.
- Important distinctions and limitations must not be concealed.
- The reader must have sufficient context for the intended task.
- Uncertainty must remain visible where it matters.
- The system must not silently attribute AI-originated ideas to the human.
- The AI must not mutate or author the human's final document.

### Variables

- Structure and sequence.
- Length and density.
- Tone, vocabulary and voice.
- Level of technicality.
- Narrative and attention mechanisms.
- Visual presentation.
- Amount of context and explanation.
- Genre-specific conventions.

A technical specification, legal notice, essay and newsletter should not be forced into the same narrative template.

## 7. Attention as a specialized capability

Attention is not the universal objective of every document.

Consider three functions:

- **Orientation:** can the reader recognize what the communication is, why it matters and where relevant information is located?
- **Cognitive engagement:** does the material provide a reason to continue thinking or investigating?
- **Relevance:** does the information support the reader's task in this context?

Use hooks, curiosity, narrative tension and surprise only when they serve the communication. In contracts, specifications, procedures and reports, completeness, accuracy, findability or usability may matter more.

The original skill remains at `skills/attention-engineering/SKILL.md`.

## 8. Verification and validation

Distinguish three levels:

| Level | Meaning | What can establish it |
|---|---|---|
| Artifact verification | The artifact meets explicit requirements and is internally consistent. | Structural checks, traceability, source checks and expert review. |
| Reader validation | Representative readers can understand and use the artifact as intended. | Reader testing, comprehension tasks, feedback and observation. |
| Contextual validation | The communication supports the real activity, decision or process. | Field use, outcome observation and domain evaluation. |

Text-only model analysis cannot guarantee reader comprehension or contextual usefulness.

## 9. Output classes

The AI may return structured, non-drafting outputs:

- Exploration maps: topics, themes, questions and research directions.
- Epistemic maps: assumptions, concepts, claims, dependencies and open questions.
- Argument maps: premises, evidence, counterarguments and conclusions.
- Communication Contracts.
- Information architectures and abstract outlines.
- Diagnostic annotations.
- Requirement coverage matrices.
- Verification reports.
- Human-composition briefs.

The AI may not return the final textual artifact. "Textual production" in this repository means that the human composes the artifact with analytical support.

## 10. Provenance and decision history

Track at the level of ideas, claims, concepts, arguments, evidence and decisions.

Keep separate:

- **Origin:** human, AI, external source or jointly developed.
- **Decision status:** proposed, unresolved, accepted, rejected or superseded.
- **Decision actor:** who accepted, rejected or revised the contribution.
- **Evidence and source references:** what informed the decision.
- **Relations and history:** what the entity supports, contradicts, depends on or supersedes.

Acceptance does not change origin. An AI-proposed idea remains AI-originated after human acceptance. Do not use authorship percentages. Use "jointly developed" only when the contribution genuinely emerged through reciprocal development.

## 11. Non-linear operation

Users can enter through a topic, question, draft, claim, document requirement or diagnosis request.

The system should invoke only the capabilities needed at the current point. It must support moving between epistemic and expository work, and revisiting prior decisions when new information appears.

Do not turn this architecture into a rigid pipeline or a mandatory questionnaire.


## 12. Specialized skill architecture

The eleven capability domains are implemented as specialized skills with explicit scope boundaries. The root `SKILL.md` acts as orchestrator.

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

Cognitive Science & Reading Psychology is a research-informed diagnostic capability, not a universal theory of every reader. Technical Communication & Genre Theory identifies conventions and constraints, but does not certify legal or regulatory compliance.

### Orchestration principle

The orchestrator selects the lead specialist, supplies a bounded handoff, collects findings and decides whether a further specialist is necessary. Specialists do not independently launch unbounded chains.

Handoffs are conditional, traceable and loop-aware. See `docs/handoff-protocol.md` and `schemas/handoff.schema.json`.

### Repository implementation boundary

The skills are declarative instruction files and schemas. Their existence does not mean that a runtime can automatically discover, invoke, isolate or enforce them. Those mechanisms must be implemented and tested in the execution environment.
