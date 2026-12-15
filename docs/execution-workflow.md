# Execution Workflow

## 1. Purpose

This workflow defines how a user request moves through Communication Engineering, how specialist skills are selected, how handoffs are executed and how findings return to the human author.

It is an interaction and orchestration specification. The current repository does not yet include the runtime that executes these steps.

## 2. End-to-end workflow

The workflow starts from the user's need, not from a mandatory document template.

```mermaid
flowchart TD
    U["User need or request"] --> I["Intake and classify intent"]
    I --> T{"Entry type?"}

    T -->|Topic or theme| X["Optional exploration"]
    T -->|Idea, claim or hypothesis| E["Epistemic mode"]
    T -->|Communication task| C["Expository mode"]
    T -->|Existing text or artifact| D["Snapshot and diagnose"]
    T -->|Requirement or format| R["Build or refine Communication Contract"]

    X --> A["Return topic / question / idea map"]
    A --> H{"Continue into development?"}
    H -->|No| END["Return findings; pause"]
    H -->|Yes| E

    E --> EM["Map concepts, assumptions, claims, evidence and open questions"]
    C --> CC["Define reader, purpose, task, constraints and outcome"]
    D --> V["Bind source version and available anchors"]
    R --> CC

    EM --> S["Select lead specialist"]
    CC --> S
    V --> S

    S --> P["Prepare bounded handoff"]
    P --> G["Dispatch specialist read-only"]
    G --> Q["Validate response schema and policy"]
    Q -->|Invalid| B["Block response; preserve source"]
    B --> S
    Q -->|Valid| PV["Record provenance and decision status"]
    PV --> N{"Another domain dependency?"}
    N -->|Yes, independent| PAR["Parallel read-only handoffs"]
    N -->|Yes, dependent| SEQ["Sequential handoff"]
    PAR --> SY["Orchestrator synthesis"]
    SEQ --> SY
    N -->|No| SY

    SY --> A2["Return diagnostics, maps or architecture"]
    A2 --> HUMAN{"Human decision or composition?"}
    HUMAN -->|Explore further| E
    HUMAN -->|Change mode| C
    HUMAN -->|Author edits document| SNAP["New human-authored snapshot"]
    HUMAN -->|Pause / close| END

    SNAP --> CHECK{"Need verification?"}
    CHECK -->|Yes| VAL["Verification and applicable validation plan"]
    CHECK -->|No| END
    VAL --> A3["Return coverage, gaps and test evidence"]
    A3 --> HUMAN
```


## 3. Intake protocol

The orchestrator identifies the user's current intent. Supported entry paths:

| Entry path | Initial action |
|---|---|
| Topic/theme | Explore topic candidates, questions and tensions; do not force a full Communication Contract yet. |
| Idea/claim/hypothesis | Enter thinking mode and inspect the intellectual structure. |
| Communication task | Enter communicating mode and build only the relevant Communication Contract fields. |
| Existing text | Establish source snapshot, cognitive mode and diagnostic scope. |
| Artifact requirement | Identify genre, reader task and acceptance conditions. |
| Review request | Determine whether the request concerns reasoning, reader comprehension, quality, ethics or provenance. |

If the user asks for final prose, the orchestrator applies zero-ghostwriting. It must not draft or rewrite; it may offer permitted diagnostics, maps or structures.

## 4. Request planning

Before dispatching specialists, the orchestrator creates an internal work plan:

- User objective.
- Entry path and cognitive mode.
- Document/source version, if any.
- Known Communication Contract fields.
- Questions that remain unresolved.
- One lead specialist.
- Supporting specialists and reason for each.
- Cross-cutting checks triggered.
- Expected output class.
- Stop condition.

Invoke only specialists whose domain is materially required.

## 5. Handoff execution

### Sequential

Use sequential handoffs when one specialist's result is required by another.

Example:
1. Reader & Context Analysis identifies reader tasks.
2. Knowledge Engineering identifies necessary concepts and evidence.
3. Information Architecture organizes the information dependencies.
4. Verification & Validation checks requirement coverage.

Each receiving skill must receive the relevant prior findings and source version.

### Parallel

Use parallel handoffs only when analyses are independent and can inspect the same source version.

Example:
- Ethics review and argument review can independently inspect the same proposal.
- Reader-context analysis and genre analysis can independently inspect the same artifact brief.

Do not parallelize dependent work or allow two specialists to mutate shared state. Specialists are read-only.

### Return and loop

A specialist returns structured interventions and optional handoff recommendations. Recommendations are not dispatches. The orchestrator validates, checks visited skills, decides whether another handoff is justified, and bounds the chain.

## 6. Response validation

Every specialist response must:
1. Parse as the expected structured response.
2. Conform to the current intervention JSON Schema.
3. Use registered intervention types.
4. Respect length and item limits.
5. Preserve cognitive mode and provenance.
6. Use anchors tied to the exact source version.
7. Contain no prohibited draft or replacement text.
8. Include optional, bounded handoff recommendations only when justified.

Invalid responses are blocked or quarantined. Never silently fall back to unrestricted prose.

## 7. Human interaction

The user-facing output is an analytical surface, not a generated document.

Permitted outcomes include:
- Topic and question maps.
- Concept and argument maps.
- Reader/context models.
- Communication Contracts.
- Information architectures.
- Diagnostic annotations.
- Requirement coverage matrices.
- Validation plans.
- Provenance and decision history.

The human decides which findings to accept, reject, defer or investigate. The human edits the source document through the editor.

## 8. Re-analysis after human edits

When a new human-authored snapshot appears:
- Create a new immutable source version.
- Rebind anchors against the new version.
- Compare textual and semantic changes where available.
- Mark stale diagnostics rather than attaching them to guessed spans.
- Re-run only analyses affected by changed blocks, requirements or decisions.
- Preserve the previous snapshot and provenance history.

## 9. Stop conditions

Close or pause the workflow when:
- The user's immediate objective is answered.
- The relevant requirements have been inspected and remaining gaps are explicit.
- The next action is a human decision or composition step.
- Required evidence or a specialist runtime is unavailable.
- The user asks to stop or change direction.

Do not force every request into verification or a full multi-skill workflow.

## 10. Implementation status

This workflow defines intended behavior. Runtime orchestration, skill loading, delegated execution, parallel scheduling, versioned snapshots, schema validation, output filtering and audit persistence remain implementation tasks.
