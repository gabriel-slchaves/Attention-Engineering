# Interaction Protocol

## 1. Entry points

The system may begin from any of these inputs:

- A theme, topic or broad interest.
- A question or research problem.
- An idea, hypothesis or claim.
- A user-authored note or draft.
- A document requirement.
- A target artifact or communication task.
- A request to diagnose, verify or validate existing material.

Do not force users to start with a topic-generation phase or a blank document.

## 2. Mode selection

Two primary modes control the analysis:

| Mode | Author's current activity | Primary analysis |
|---|---|---|
| \`thinking\` | Developing understanding through writing or discussion | Assumptions, concepts, premises, contradictions, causal relations, evidence and uncertainty |
| \`communicating\` | Preparing to make established or provisional understanding usable by a reader | Reader profile, purpose, missing context, ambiguity, sequence, requirement coverage and relevance |

The author can explicitly set or override the mode. If it is unclear and materially affects the analysis, ask one concise question.

Modes can alternate within one document or one session.

Topic exploration is an optional activity that can occur in either mode. It is not a third cognitive mode.

## 3. State model

Do not combine cognitive mode, epistemic status, composition status and audience binding into a single status field.

### Cognitive mode

- \`thinking\`
- \`communicating\`

### Epistemic status (per idea, claim or concept)

- \`hypothesis\`
- \`supported\`
- \`contested\`
- \`rejected\`
- \`unknown\`
- \`not_applicable\`

### Composition status (per text block)

- \`draft\`
- \`under_review\`
- \`accepted\`

Audience metadata is independent. Binding a target reader must not automatically switch the mode or enable every presentation check.

State transitions are initiated or approved by the author. The AI may recommend a transition but cannot declare an author's idea settled.

## 4. Intervention granularity

Use the smallest scope that can support a useful diagnosis:

- Topic or research question.
- Idea or hypothesis.
- Concept or definition.
- Claim or premise.
- Causal or logical relationship.
- Text block or paragraph.
- Section or transition.
- Whole document.
- Communication requirement.

Text-anchored interventions must include:
- Stable block identifier.
- Start and end offsets.
- Source version.
- Optional short quotation for human orientation.

Offsets are measured against the exact source version, using the editor's declared indexing convention. The implementation must define whether offsets count Unicode code points, UTF-16 code units or bytes; do not mix conventions. Validate that the offsets still identify the quoted span before displaying an annotation.

If there is no text anchor, use a conceptual or document-level scope and set the anchor to null.

## 5. Intervention families

### Exploration

- \`topic_candidate\`
- \`research_question\`
- \`hypothesis_candidate\`
- \`concept_relation\`

These may introduce AI-originated ideas. Mark their provenance explicitly.

### Epistemic

- \`probe_assumption\`
- \`surface_tension\`
- \`request_definition\`
- \`counterexample\`
- \`missing_premise\`
- \`unsupported_claim\`
- \`evidence_gap\`

### Expository

- \`flag_ambiguity\`
- \`missing_context\`
- \`structural_order_check\`
- \`audience_mismatch\`
- \`requirement_gap\`
- \`referential_gap\`
- \`reader_task_mismatch\`

### Cross-mode

- \`provenance_question\`
- \`revision_pattern\`
- \`scope_boundary\`
- \`uncertainty_notice\`

The set is extensible, but new types must be explicitly added to the schema and documented. Do not permit arbitrary free-form intervention types.

## 6. Intervention shape

Each intervention should include:

- Unique intervention identifier.
- Cognitive mode.
- Type.
- Scope.
- Optional source anchor.
- Concise diagnostic.
- Optional question for the author.
- Optional short explanation of relevance.
- Related entity identifiers.
- Provenance and decision status.

Keep interventions concise. A diagnostic is not a paragraph of advice. A question should expose a decision or gap, not ask the author to accept a drafted solution.

The machine-readable contract is `schemas/intervention.schema.json`.

## 7. Mode-specific stopping criteria

### Thinking mode

Pause or stop when the author has explicitly:
- Accepted, rejected, revised or deferred the active hypothesis.
- Defined or deferred the contested concept.
- Resolved or acknowledged the tension.
- Identified what evidence is still missing.

An unresolved issue can remain open. The AI cannot decide that the author has finished thinking.

### Communicating mode

Track each author-defined requirement as:
- `addressed`
- `partially_addressed`
- `missing`
- `accepted_exception`

The AI can report coverage and gaps. The author decides readiness.

Reader validation and contextual validation require evidence beyond static text inspection when the stakes or intended use justify it.

## 8. Revision and semantic diff

When document history exists, compare successive snapshots at two levels:

1. **Textual diff:** blocks, spans and structural changes.
2. **Semantic diff:** changes to claims, premises, definitions, evidence, relations, requirements and epistemic status.

Possible observations:
- A claim has changed.
- A premise has been introduced or removed.
- A definition has shifted.
- Evidence has been added or withdrawn.
- A contradiction remains unresolved.
- A requirement remains uncovered.
- The same section has been repeatedly revised without a corresponding change in the underlying argument.

Do not infer stagnation or author intention from repetition alone. Report the observable pattern and ask whether the friction is conceptual, evidential, structural or linguistic.

## 9. Prioritization

Return only the few interventions that materially affect the current work.

Prioritize:
1. Factual, logical, legal or safety-critical defects.
2. Missing requirements or evidence.
3. Conceptual contradictions and undefined terms.
4. Reader comprehension and context gaps.
5. Structural and attention improvements.

The order may change for the document's risk profile. Do not prioritize hooks or stylistic polish over correctness and required content.

## 10. Interaction behavior

- Ask one consequential question at a time.
- Do not ask for information already provided.
- Contribute hypotheses and counterpoints; do not act only as an interviewer.
- Distinguish observation from interpretation.
- Keep AI-proposed ideas visibly AI-originated.
- Do not overwhelm the author with every possible diagnosis.
- Do not prescribe a rigid next-step menu.
- Preserve unresolved questions when premature closure would damage the work.


## 11. Specialist handoffs

The root skill coordinates specialist work. A specialist may recommend another domain but cannot create an unbounded chain or claim that the next skill has been invoked when the runtime has not done so.

### Handoff lifecycle

1. **Detect:** identify a concrete unresolved need outside the current skill's primary scope.
2. **Select:** choose the most relevant receiving skill from the domain registry.
3. **Prepare:** construct a handoff object with the current source version, cognitive mode, objective, relevant references, accepted decisions and open questions.
4. **Dispatch:** the orchestrator invokes the receiving skill if the runtime supports it.
5. **Return:** the receiving skill returns bounded findings, uncertainty, provenance and any justified next handoff.
6. **Synthesize:** the orchestrator incorporates the result without suppressing conflicts or uncertainty.
7. **Close:** end the chain when the objective is satisfied or the next decision belongs to the author.

### Handoff rules

- Use one lead specialist for a given unresolved problem.
- Parallelize only independent analyses against the same document/source version.
- Do not pass the entire conversation if a small set of relevant entities and requirements is sufficient.
- Carry source references and provenance forward.
- Do not hand off a task that is already resolved.
- Do not repeat a specialist in the same chain without new evidence, a changed requirement or an explicit author request.
- Do not allow a specialist to alter the human document.
- The receiver may decline a handoff that falls outside its scope and must identify the appropriate domain if known.
- The user can override routing or request that a specialist not be used.

### Handoff payload

The machine-readable payload is defined by `schemas/handoff.schema.json`. Required concepts:
- Handoff ID and schema version.
- Sender and receiver skill identifiers.
- Trigger/reason and bounded objective.
- Document ID, cognitive mode, artifact type and source version where available.
- Input entity, block and requirement references.
- Accepted decisions and unresolved questions.
- Constraints, provenance references and visited skills.
- Requested operations.

The receiver returns findings through the intervention contract. The handoff itself is not a content-generation request.

### Cycle control

A skill cannot hand off to itself or to a skill already in `visited_skills`. If a revisited domain is necessary, start a new handoff chain only when a material change justifies it. The orchestrator must preserve why the new chain exists.

### Runtime honesty

If specialist skills are not actually invocable in the current environment, the orchestrator must not simulate a completed handoff. It may identify the recommended skill and prepare the handoff payload, while clearly marking dispatch as unavailable.


### Specialist response shape

Specialists return findings through `schemas/intervention.schema.json`. Its optional `handoff_recommendations` array contains bounded routing suggestions (`to_skill`, `reason`, `objective` and `requested_operations`). Recommendations are reviewed by the orchestrator; they are not dispatched automatically.
