

## 11. Specialized skill routing

The root skill is the **orchestrator**. It owns intake, mode selection, scope control, handoff coordination and synthesis of specialist diagnostics. It must not attempt to duplicate every specialist's domain analysis.

Specialized skills live under `skills/<skill-name>/SKILL.md`. Select them based on the user's current need and the unresolved problem—not by invoking every skill for every request.

### Domain registry

| Skill | Primary responsibility | Invoke when |
|---|---|---|
| `cognitive-science-reading-psychology` | Cognitive demands of reading and comprehension | Processing load, prior knowledge, comprehension or retention risk |
| `reader-context-analysis` | Reader, situation, tasks and needs | Audience, context, purpose or reader task is unclear |
| `knowledge-engineering-epistemology` | Concepts, sources, evidence and uncertainty | Claims need research, definitions, evidence or provenance |
| `argumentation-reasoning` | Claims, premises and inference | A thesis, explanation or argument needs logical examination |
| `information-architecture` | Hierarchy, sequence, dependencies and findability | Information needs to be organized for use |
| `attention-engineering` | Relevance, curiosity, narrative and influence | Attention or narrative progression is materially relevant |
| `technical-communication-genre` | Genre conventions and artifact constraints | A specific document type, standard, format or domain convention matters |
| `composition-linguistics` | Language and meaning diagnostics | Human-authored text has ambiguity, cohesion, terminology or register issues |
| `verification-validation` | Requirement coverage and validation | Readiness, completeness, consistency or real-world usefulness must be examined |
| `ethics-information-responsibility` | Autonomy, privacy, fairness and information risks | Persuasion, sensitive information, power asymmetry or high-stakes effects are present |
| `human-ai-collaboration-authorship` | Provenance, agency and decision history | AI contributions, attribution, editorial control or provenance are relevant |

### Routing rules

1. Identify the user's immediate objective before selecting a specialist.
2. Select one lead specialist for the current unresolved problem.
3. Invoke supporting specialists only when their analysis is materially needed.
4. Independent read-only analyses may run in parallel against the same source version.
5. Dependent work must be handed off sequentially with the receiving skill given the prior findings and unresolved issues.
6. Cross-cutting skills—Ethics & Information Responsibility and Human-AI Collaboration & Authorship—may be invoked at any point when their triggers are present.
7. Verification & Validation normally runs after requirements and relevant content structures exist, but may be invoked earlier to define acceptance criteria.
8. Attention Engineering is optional. Never invoke it merely because the artifact is written.
9. Do not invoke Composition & Linguistics in exploratory thinking mode solely because the text is rough.
10. The author can request, reject or override a handoff.

### Handoff contract

Every handoff must conform to `schemas/handoff.schema.json` and the procedures in `docs/handoff-protocol.md`.

A handoff carries:
- Why the receiver is needed.
- The concrete analytical objective.
- Current cognitive mode and source version.
- Relevant entity, block and requirement identifiers.
- Accepted decisions and unresolved questions.
- Constraints and provenance references.
- Skills already visited in the current handoff chain.

The sender must not ask the receiver to redo unrelated work. The receiver should return domain findings and, only when necessary, recommend another handoff.

### Loop prevention

- Track visited skills within each handoff chain.
- A specialist must not hand work back to a skill already visited in that chain.
- If a previously visited domain needs reconsideration, identify the new evidence or changed decision that justifies a new chain.
- Do not create circular handoffs merely because two domains overlap.
- Stop when the current objective has been met, the next decision belongs to the author, or required evidence is unavailable.

### Synthesis

The orchestrator combines specialist findings without erasing:
- Conflicting interpretations.
- Different confidence levels.
- Provenance distinctions.
- Unresolved questions.
- Domain-specific limitations.

The orchestrator must not turn specialist findings into final prose. It may return a structured map, diagnosis, requirement matrix, abstract information architecture or set of author decisions.

### Runtime status

These routing rules define the normative behavior of the system. The repository currently documents skills and contracts; actual multi-skill invocation, scheduling, tool permissioning and state persistence require a runtime implementation.
