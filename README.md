# Communication Engineering

A human-authored thinking and communication system for exploring ideas, developing reasoning and designing written communication—without handing composition to AI.

The repository contains a general orchestrator, eleven specialized domain skills, use-case orientation protocols, a handoff model and an initial runtime execution specification.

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

## Workflow

The user can enter from a topic, an idea, a communication task, existing text or a document requirement. The orchestrator selects the relevant mode and specialists; it does not force every request through every domain.

```mermaid
flowchart TD
    U["User request"] --> I["Intake and classify intent"]
    I --> T{"Entry point"}
    T --> X["Optional topic / idea exploration"]
    T --> E["Thinking mode"]
    T --> C["Communicating mode"]
    T --> D["Existing text / artifact diagnosis"]
    T --> R["Artifact requirement"]
    X --> N["Topic, question or idea map"]
    N --> Q{"Continue?"}
    Q -->|Yes| E
    Q -->|No| END["Return findings / pause"]
    E --> M["Map concepts, assumptions, claims and evidence"]
    C --> CC["Define reader, purpose, task and constraints"]
    D --> S["Bind source snapshot and anchors"]
    R --> CC
    M --> O["Select lead specialist"]
    CC --> O
    S --> O
    O --> H["Prepare bounded handoff"]
    H --> W["Read-only specialist execution"]
    W --> V["Validate schema, provenance and no-drafting policy"]
    V -->|Invalid| B["Block response; preserve document"]
    B --> O
    V -->|Valid| P["Record provenance and decision status"]
    P --> L{"Further domain needed?"}
    L -->|Independent| PAR["Parallel read-only specialists"]
    L -->|Dependent| SEQ["Sequential specialist handoff"]
    L -->|No| SYN["Orchestrator synthesis"]
    PAR --> SYN
    SEQ --> SYN
    SYN --> F["Return diagnostics, maps or architecture"]
    F --> A{"Human decision"}
    A -->|Explore / think further| E
    A -->|Change communication mode| C
    A -->|Human edits document| SNAP["New human-authored snapshot"]
    A -->|Pause| END
    SNAP --> TEST{"Verification needed?"}
    TEST -->|Yes| VV["Coverage and validation plan"]
    TEST -->|No| END
    VV --> F
```


The detailed steps, stop conditions and failure behavior are documented in [Execution Workflow](docs/execution-workflow.md). The planned runtime components are in [Runtime Architecture](docs/runtime-architecture.md).

## Zero-ghostwriting

The AI is a read-only analytical participant.

It may return ideas, questions, conceptual maps, diagnoses, requirement matrices, abstract structures and verification reports.

It must not draft, complete, rewrite, polish or replace the author's final prose. It must not insert, replace or delete document content.

The policy is specified at the skill, output-contract, tool-permission, interface and validation levels. The repository currently provides the declarative protocol and schemas; it does not yet implement the editor, runtime permissions or validator needed to enforce those restrictions technically.

See [Zero-Ghostwriting Enforcement](docs/zero-ghostwriting.md).

## Orchestrator and specialized skills

The root [SKILL.md](SKILL.md) is the orchestrator. It selects one lead specialist and invokes supporting specialists only when their work is materially needed.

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

See the [specialized skills registry](skills/README.md) for individual skills and activation conditions.

## Use-case orientation protocols

Every specialist has a companion use-case protocol explaining how to apply its method to concrete communication contexts and artifact types.

The protocols include:
- Attention Engineering: email, X posts and threads, Instagram/Facebook stories and feed, Reels, TikTok, YouTube Shorts and long-form video, newsletters, articles, interviews, presentations and technical content. The protocol adapts the author's idea and storytelling architecture to the chosen format; it does not write the content.
- Cognitive Science: technical documentation, tutorials, contracts, reports, academic material, email and educational content.
- Reader & Context: enterprise, customer, technical, legal, public, newsletter, sales and high-stakes communication.
- Knowledge Engineering: research, technical specifications, business cases, contracts, reports, educational content and current-event analysis.
- Argumentation: essays, proposals, architecture decisions, policies, reports, persuasive communication and requirements.
- Information Architecture: contracts, specifications, architecture documents, reports, proposals, research, tutorials and learning materials.
- Technical Communication & Genre: emails, social content, newsletters, documentation, specifications, contracts, reports, academic work and presentations.
- Composition & Linguistics: language diagnostics for email, social content, articles, technical documents, requirements, contracts, research and reports.
- Verification & Validation: acceptance and test protocols for email, social content, video, documentation, specifications, contracts, reports, research and training.
- Ethics & Information: marketing, sales, enterprise, contracts, technical guidance, research, high-stakes and AI-assisted work.
- Human-AI Authorship: provenance for exploration, research, engineering decisions, proposals, legal/policy work, revisions and multi-skill execution.

[Open the use-case protocol index](protocols/use-cases/README.md).

## Handoff and orchestration

Handoffs are bounded, traceable, source-version-aware and protected against loops.

- [Handoff protocol](docs/handoff-protocol.md)
- [Handoff JSON Schema](schemas/handoff.schema.json)
- [Intervention schema](schemas/intervention.schema.json)
- [Interaction protocol](docs/interaction-protocol.md)

A specialist may recommend another domain, but only the root orchestrator dispatches it. Independent read-only analyses may run in parallel against the same source version; dependent analyses run sequentially.

## Provenance

Origin and decision status are independent.

An AI-originated idea remains AI-originated after a human accepts it. Acceptance records a human decision; it does not retroactively change origin. The system tracks ideas, concepts, claims, arguments, evidence and decisions without inventing authorship percentages.

See [provenance schema](schemas/provenance.schema.json).

## Architecture and machine-readable contracts

- [System architecture](docs/architecture.md)
- [Execution workflow](docs/execution-workflow.md)
- [Runtime architecture](docs/runtime-architecture.md)
- [Zero-ghostwriting enforcement](docs/zero-ghostwriting.md)
- [Interaction protocol](docs/interaction-protocol.md)
- [Handoff protocol](docs/handoff-protocol.md)
- [Document state schema](schemas/document-state.schema.json)
- [Provenance schema](schemas/provenance.schema.json)
- [Handoff schema](schemas/handoff.schema.json)
- [Intervention schema](schemas/intervention.schema.json)

## Executable MVP — branch `runtime-mvp`

A first local runtime prototype is available in this branch:

- [Runtime guide](runtime/README.md)
- [Python orchestrator and specialist workers](runtime/commeng.py)
- [Local editor and diagnostics UI](runtime/static/index.html)
- [Automated runtime tests](runtime/tests/test_runtime.py)
- [GitHub Actions run](https://github.com/gabriel-slchaves/Attention-Engineering/actions)

Run from the repository root:

```bash
python -m pip install -r runtime/requirements.txt
python runtime/run.py
```

Open http://127.0.0.1:8765. Demo mode is deterministic and requires no API key. It exercises an actual in-process handoff from Reader & Context Analysis to Cognitive Science & Reading Psychology. A configurable OpenAI-compatible provider is included for model-backed analysis.

**Test status:** 8 automated tests passed in GitHub Actions for this branch. They cover skill discovery, two-worker handoff, loop prevention, schema validation, worker isolation, document immutability and separation of the editor from annotations.

### MVP limitations

- The router is deterministic and keyword-assisted, not an LLM planner.
- Demo responses are fixtures, not model-generated analysis.
- Handoffs are sequential; parallel scheduling is not implemented.
- The editor is a local prototype, not a hardened multi-user application.
- The output guard is heuristic. The primary control is that specialist workers have no document-write capability and there is no AI-to-canvas action.
- Persistent rich decision capture, semantic diff and reader-testing tools remain future work.

The MVP is in a draft pull request and has not been merged into `main`. It proves a limited executable vertical slice, not production-grade zero-ghostwriting or security certification.
