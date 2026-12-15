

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
- `handoff_id` and schema version.
- Sender and receiver skill identifiers.
- Trigger/reason and bounded objective.
- Document ID, cognitive mode, artifact type and source version where available.
- Input entity, block and requirement references.
- Accepted decisions and unresolved questions.
- Constraints, provenance references and visited skills.
- Requested operations.

The receiver returns its findings through the intervention contract. The handoff itself is not a content-generation request.

### Cycle control

A skill cannot hand off to itself or to a skill already in `visited_skills`. If a revisited domain is necessary, start a new handoff chain only when a material change justifies it. The orchestrator must preserve a record of why the new chain exists.

### Runtime honesty

If specialist skills are not actually invocable in the current environment, the orchestrator must not simulate a completed handoff. It may identify the recommended skill and prepare the handoff payload, while clearly marking dispatch as unavailable.
