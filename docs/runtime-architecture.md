# Runtime Execution Architecture

## 1. Design objective

Implement Communication Engineering as a controlled, multi-skill analytical runtime that supports human thinking and communication while protecting human authorship.

The runtime must enforce:
- Read-only access for specialist AI workers.
- Structured, bounded analytical outputs.
- Explicit mode and source-version context.
- Controlled handoffs and cycle prevention.
- Provenance and decision history.
- Separation between human document editing and AI annotations.

A collection of skill files alone does not provide these guarantees.

## 2. Logical components

### User interface
- Human document canvas.
- Diagnostic/annotation panel.
- Mode and task controls.
- Communication Contract view.
- Handoff and decision history.
- Provenance inspector.

Only human input events may modify the document canvas.

### Session and document manager
- Maintains document identity and immutable source snapshots.
- Tracks active version and text-block identifiers.
- Maintains cognitive mode separately from epistemic and composition states.
- Stores Communication Contract and requirements.
- Rejects stale anchors.

### Skill registry
- Resolves skill identifier to a versioned SKILL.md and its use-case protocol.
- Exposes skill metadata, activation conditions and allowed intervention types.
- Prevents unknown or unregistered skills from being dispatched.
- Records version/hash of the skill used for each invocation.

### Orchestrator
- Classifies user intent and entry path.
- Selects the cognitive mode.
- Builds a bounded work plan.
- Selects the lead specialist.
- Decides which supporting specialists are needed.
- Controls sequential and parallel dispatch.
- Prevents loops and enforces a maximum chain budget configured by the runtime.
- Synthesizes findings without erasing conflict or uncertainty.

### Context packer
Provides each specialist only the relevant:
- User objective.
- Cognitive mode.
- Source snapshot/version and anchors.
- Communication Contract fields.
- Entities and requirements.
- Accepted decisions and open questions.
- Relevant prior interventions.
- Provenance references.
- Constraints and visited skill identifiers.

The context packer should minimize unnecessary conversation history and preserve source references.

### Specialist execution workers
- Load one registered skill and its use-case protocol.
- Receive a typed handoff request.
- Have read-only document access.
- Have no editor mutation tools.
- Return only the structured intervention contract.
- Cannot dispatch other skills directly.

### Research and reference adapters
When explicitly needed, provide read-only access to approved search, source retrieval or domain references. Every retrieved item must carry a source reference and appropriate date/version metadata.

### Policy and schema validator
- Validates the handoff payload before dispatch.
- Validates the specialist response against JSON Schema.
- Enforces registered intervention types and item/length bounds.
- Applies non-drafting policy checks.
- Verifies source anchors and source version.
- Rejects malformed or prohibited output.

A semantic classifier is an additional detector, not a security boundary. No tool permission may allow the specialist to write to the document.

### Provenance and event store
Persists:
- Origin of ideas and claims.
- Decision status and decision actor.
- Source references.
- Handoff request/response events.
- Skill and schema versions.
- Human accept/reject/defer decisions.
- Document snapshot references.
- Validation evidence.

Do not invent history for actions that occurred outside the system.

### Audit and observability
Records:
- Invocation and completion state.
- Skill identifier and version.
- Input and output schema versions.
- Handoff chain and visited skills.
- Validation failures and rejection reasons.
- Stale-anchor conditions.
- Missing tools or dispatch failures.

Avoid logging unnecessary sensitive content. Apply retention and access controls appropriate to the deployment.

## 3. Runtime component diagram

```mermaid
flowchart TB
    subgraph HUMAN["Human-controlled surfaces"]
      ED["Document canvas\nHuman write only"]
      AN["Annotation and diagnostic panel"]
      CT["Communication Contract / mode controls"]
    end

    subgraph ORCH["Control plane"]
      SM["Session and document manager"]
      OR["Root orchestrator"]
      REG["Versioned skill registry"]
      CP["Context packer"]
      HC["Handoff controller\ncycle and budget checks"]
    end

    subgraph EXEC["Specialist execution plane"]
      W1["Lead specialist worker"]
      W2["Supporting specialist worker"]
      WN["Additional specialist workers"]
    end

    subgraph GUARD["Validation and policy plane"]
      SV["Schema validator"]
      NP["Zero-ghostwriting policy gate"]
      AV["Anchor and source-version validator"]
    end

    subgraph STATE["State and evidence"]
      DOC["Immutable document snapshots"]
      PROV["Provenance and decision store"]
      AUD["Audit / observability"]
      SRC["Read-only source adapters"]
    end

    ED --> SM
    CT --> SM
    SM --> DOC
    SM --> OR
    OR --> REG
    OR --> CP
    CP --> HC
    HC --> W1
    HC --> W2
    HC --> WN
    DOC --> CP
    SRC --> CP
    W1 --> SV
    W2 --> SV
    WN --> SV
    SV --> NP
    NP --> AV
    AV --> OR
    OR --> PROV
    OR --> AUD
    OR --> AN
    PROV --> AN
    AN -. "human reviews and decides" .-> SM
    ED -. "human edits only" .-> SM
```


## 4. Execution sequence

1. **Receive:** UI submits user intent, document ID and current version.
2. **Resolve state:** session manager retrieves mode, requirements, anchors and provenance context.
3. **Classify:** orchestrator determines entry path and current objective.
4. **Plan:** orchestrator selects one lead skill and justified supporting skills.
5. **Prepare:** context packer creates a bounded handoff payload.
6. **Validate request:** schema and policy gate reject invalid or unauthorized requests.
7. **Dispatch:** handoff controller invokes the registered worker.
8. **Analyze:** worker uses read-only inputs and returns structured interventions.
9. **Validate response:** schema, non-drafting, provenance and anchor checks run.
10. **Persist:** valid findings and invocation metadata are recorded.
11. **Continue or close:** orchestrator evaluates bounded handoff recommendations and cycle rules.
12. **Present:** annotations and structured findings are shown outside the document canvas.
13. **Human action:** author decides and edits independently.
14. **Reconcile:** a new human snapshot is versioned; affected diagnostics are re-evaluated.

## 5. Sequential and parallel execution

### Sequential
Use when downstream analysis depends on upstream findings. Preserve the dependency and pass only relevant outputs.

### Parallel
Use when multiple analyses are independent and read the same immutable source version. Each worker receives identical version identifiers and has no shared write access.

### Conflict resolution
Do not automatically choose between specialist disagreements. Preserve both findings, their reasoning and evidence; ask the author or a qualified domain reviewer to resolve material conflicts.

## 6. State model

Keep these independent:

- Cognitive mode: thinking / communicating.
- Epistemic status per entity: hypothesis / supported / contested / rejected / unknown / not applicable.
- Composition status per block: draft / under review / accepted.
- Audience metadata: optional and independent.
- Requirement status: addressed / partially addressed / missing / accepted exception.
- Dispatch status: pending / dispatched / completed / failed / unavailable / rejected.
- Provenance origin: human / AI / external source / jointly developed.
- Decision status: proposed / unresolved / accepted / rejected / superseded.

Do not compress these into a single document status.

## 7. Handoff controller

The controller must:
- Validate handoff schema.
- Confirm sender and receiver are registered.
- Confirm receiver has not already been visited in the current chain.
- Confirm source version and input references.
- Apply configured chain-depth, cost and time budgets.
- Dispatch only requested operations.
- Capture response and dispatch status.
- Reject recursive or self-handoff.
- Close the chain when objectives are met or author decision is required.

A specialist recommendation is not a dispatch. Only the orchestrator/controller creates an actual handoff.

## 8. Zero-ghostwriting controls

Defense in depth:
1. No document write tools exposed to AI workers.
2. Document canvas accepts human input only.
3. Specialist outputs conform to the intervention schema.
4. Unknown properties and artifact-drafting operations are rejected.
5. Output length and item bounds are enforced.
6. Non-drafting classifier/heuristics provide secondary detection.
7. Invalid output is quarantined; never auto-rewritten into acceptable text.
8. Audit events record policy rejection.

A classifier cannot guarantee detection of every subtle attempt to ghostwrite. Tool denial and UI separation are the primary controls.

## 9. Failure handling

- **Worker unavailable:** mark dispatch unavailable; do not simulate a result.
- **Invalid schema:** reject response and record validation failure.
- **Prohibited prose:** quarantine response and preserve the document unchanged.
- **Stale anchor:** do not guess; request/retrieve a fresh snapshot.
- **Conflicting specialists:** preserve disagreement and expose uncertainty.
- **Missing evidence:** return a research gap, not an invented conclusion.
- **Budget exhausted:** return partial findings and state which handoffs were not executed.
- **User changes mode:** stop or replan with the new mode; do not silently mix diagnostics.

## 10. Implementation phases

### Phase 1 — Deterministic orchestration
Load skills from the registry, validate handoff/response schemas, execute one specialist at a time, and persist handoff state.

### Phase 2 — Read-only document integration
Add versioned snapshots, block IDs, source anchors and a separate annotation surface. Do not expose write access to agents.

### Phase 3 — Provenance and semantic evolution
Persist origin/decision events, compare snapshots and identify affected analyses.

### Phase 4 — Controlled parallel specialists
Add parallel workers for independent, read-only analyses; implement result reconciliation and chain budgets.

### Phase 5 — Validation capabilities
Add requirement traceability, reader-test workflows, outcome evidence and audit/observability.

Each phase should have tests for schema validity, zero-write permissions, stale anchors, provenance preservation, loop prevention and failure handling.
