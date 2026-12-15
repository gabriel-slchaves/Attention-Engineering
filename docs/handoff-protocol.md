# Specialist Handoff Protocol

## Purpose

A handoff transfers a bounded analytical task from one specialized skill to another while preserving context, source version, decisions, uncertainty and provenance.

The root `SKILL.md` is the orchestrator. Specialists can recommend a handoff but cannot independently create an unbounded chain.

## 1. When to hand off

Create a handoff only when:
- The current task requires expertise outside the sender's defined scope.
- A concrete unresolved question can be stated.
- The receiving skill can materially improve the result.
- Necessary input references or constraints can be supplied.

Do not hand off simply because another skill exists or because a domain is adjacent.

## 2. Choose a receiver

Use the domain registry in the root skill.

Typical routing:
- Reader and task uncertainty → Reader & Context Analysis.
- Cognitive processing and comprehension risk → Cognitive Science & Reading Psychology.
- Facts, definitions, sources and uncertainty → Knowledge Engineering & Epistemology.
- Premises, inference and counterexamples → Argumentation & Reasoning.
- Hierarchy, sequence and navigation → Information Architecture.
- Attention, curiosity and narrative → Attention Engineering.
- Artifact conventions and genre constraints → Technical Communication & Genre Theory.
- Meaning, ambiguity, cohesion and terminology in human text → Composition & Linguistics Diagnostics.
- Requirements, traceability and readiness → Verification & Validation.
- Manipulation, privacy, accessibility and information responsibility → Ethics & Information Responsibility.
- AI contribution, authorship and decision history → Human-AI Collaboration & Authorship.

## 3. Handoff payload

Use `schemas/handoff.schema.json`.

A payload includes:
- Sender and receiver.
- Reason and bounded objective.
- Current document version and cognitive mode, if known.
- Relevant block, entity and requirement IDs.
- Accepted decisions.
- Unresolved questions.
- Constraints.
- Provenance references.
- Visited skills in the current chain.
- Requested operations.

Pass the smallest sufficient context. Do not send the entire conversation when references and a concise context summary are enough.

## 4. Receiver behavior

The receiver must:

1. Confirm that the task falls within its scope.
2. Respect the supplied cognitive mode and source version.
3. Use only the relevant inputs.
4. Preserve fact/inference/hypothesis distinctions.
5. Return bounded findings through `schemas/intervention.schema.json`.
6. Preserve provenance for any AI-proposed idea.
7. Identify unresolved questions and limitations.
8. Recommend a further handoff only when a concrete dependency remains.

A receiver may decline an out-of-scope handoff. It should not invent missing context or silently change the task.

## 5. Return and synthesis

The orchestrator:
- Associates findings with the originating handoff.
- Preserves disagreements and confidence differences.
- Avoids duplicate findings.
- Updates requirement coverage or decision references only when the source evidence supports the update.
- Presents author-facing decisions and unresolved questions.
- Does not convert findings into final prose.

The orchestrator should distinguish a specialist recommendation from an author decision.

## 6. Loop prevention and bounded delegation

Each handoff chain carries `visited_skills`.

Rules:
- A skill cannot hand off to itself.
- A skill cannot hand back to a skill already visited in the same chain.
- Parallel handoffs are permitted only for independent read-only analyses using the same source version.
- Dependent handoffs run sequentially.
- A new chain may revisit a prior skill only after a material change: new evidence, changed requirements, a new source version or explicit author request.
- The orchestrator closes the chain when the objective is met, the next decision belongs to the author or required evidence is unavailable.

This prevents loops such as Reader Analysis → Cognitive Science → Reader Analysis with no new input.

## 7. Failure behavior

If a receiver is unavailable:
- Do not claim that the handoff was completed.
- Record `dispatch_unavailable` in the orchestration state.
- Preserve the recommended receiver and payload.
- Continue only with work that can be done honestly without that specialist.

If the payload fails schema validation:
- Do not dispatch it.
- Return the validation issue to the sender/orchestrator.
- Do not silently convert it into an unstructured prompt.

If source anchors no longer match the supplied version:
- Mark the anchor stale.
- Request a fresh snapshot or use a non-anchored conceptual reference.
- Never attach a diagnostic to a guessed span.

## 8. Runtime boundary

This document specifies handoff behavior. It does not implement:
- Skill discovery or loading.
- Delegated execution.
- Parallel scheduling.
- Persistent chain state.
- Permission isolation.
- Schema validation at runtime.
- Retries, observability or audit storage.

A production orchestrator must implement and test these capabilities before claiming automated, enforced handoff behavior.


## 9. Specialist response contract

A specialist returns a response conforming to `schemas/intervention.schema.json`:
- `schema_version` identifies the response contract.
- `mode` records the applicable exploration, thinking or communicating mode.
- `interventions` contains bounded findings and questions.
- `handoff_recommendations` may suggest a next specialist, but does not dispatch it.

The orchestrator validates the response, checks that the recommended receiver has not already been visited in the current chain, and decides whether dispatch is justified. A recommendation is not an author decision and not proof that a handoff happened.
