# Zero-Ghostwriting Enforcement

## 1. Policy

The AI is an analytical participant, not a document author.

It may inspect, classify, question, map, compare and diagnose. It must not generate final prose or rewrite passages that could be inserted as the author's document.

This is a capability and product-boundary requirement, not merely a prompt preference.

## 2. Allowed and prohibited behavior

### Allowed

- Topic, theme and research-question exploration.
- Hypothesis and counter-hypothesis proposals.
- Short conceptual labels and taxonomies.
- Questions about assumptions, definitions and evidence.
- Identification of contradictions and missing premises.
- Reader and context diagnostics.
- Requirement matrices and traceability.
- Abstract information architecture and non-prose outlines.
- Anchored annotations and verification reports.
- Short diagnostic explanations.

### Prohibited

- Drafting, completing or extending paragraphs.
- Rewriting, polishing, paraphrasing or replacing the author's text.
- Generating ready-to-publish emails, posts, articles, reports, proposals, specifications or scripts.
- Producing dialogue, narration or copy.
- Writing in the author's voice.
- Inserting, replacing or deleting document content.
- Returning a sequence of "examples" that collectively constitutes a finished artifact.

A short source quotation can be used as an anchor. It must be clearly identified as source text, not AI-generated replacement wording.

## 3. Enforcement layers

No single layer is sufficient. Use defense in depth.

### Layer A — Capability boundary

- The AI document connector is read-only.
- The AI has no editor mutation tools.
- No \`insert\`, \`replace\`, \`append\`, \`rewrite\` or \`delete\` document actions are exposed to the analysis agent.
- User input events are the only mechanism that can alter the human-authored document.
- Any later integration that introduces write-capable tools must be treated as a policy change and explicitly reviewed.

### Layer B — Structured output contract

- Model responses must conform to a strict, versioned JSON Schema.
- Only registered intervention types are accepted.
- Unknown properties are rejected.
- Text fields have short maximum lengths.
- Arrays have bounded item counts.
- Anchors are typed and tied to a source version.
- There are no schema fields for drafts, replacement passages or final text.

The initial contract is `schemas/intervention.schema.json`.

Structured outputs constrain shape, not meaning. They reduce the available surface for ghostwriting but cannot alone prove that a short field is non-drafting.

### Layer C — Interface separation

- The human document editor is the canvas.
- AI output appears in a separate annotation or diagnostic layer.
- No "insert", "replace", "accept rewrite" or equivalent action exists.
- The user can dismiss, resolve, bookmark or respond to an annotation.
- The user can make their own edits through the editor.
- AI annotations must never silently become document content.

### Layer D — Output validation

Before display:
- Validate against the current JSON Schema.
- Reject unexpected fields.
- Enforce maximum lengths and item counts.
- Detect obvious drafting patterns such as replacement imperatives or long contiguous copy-ready passages.
- Check whether a proposed output is a diagnostic or an artifact-ready expression.
- Reject the entire invalid intervention rather than silently rewriting it into a different one.

A heuristic or classifier is a secondary safeguard, not a guarantee. It may miss subtle ghostwriting or incorrectly flag a legitimate diagnostic. Log rejection reasons and support review.

### Layer E — Provenance

- Mark AI-proposed ideas as AI-originated.
- Preserve origin after human acceptance.
- Record human acceptance, rejection or revision as a separate decision event.
- Keep source references and decision history.
- Never silently attribute AI-generated concepts to the author.
- Do not invent authorship percentages.

## 4. UI channel separation

The document canvas and AI annotation layer have separate authority.

| Surface | Allowed writer |
|---|---|
| Human-authored document | Human input only |
| AI diagnostic panel | AI structured interventions |
| Provenance and decision records | System records events; human controls decisions |
| Requirement state | Human-defined requirements; system may report observed coverage |

The system must not offer an action that turns an AI intervention directly into document prose.

If a user independently uses an AI suggestion while writing, the editor should not claim the resulting text was necessarily human-originated. Provenance should record the suggestion and subsequent decision when that history is available.

## 5. Epistemic state must not be confused with composition state

Maintain separate fields for:
- Cognitive mode: `thinking` or `communicating`.
- Epistemic status: `hypothesis`, `supported`, `contested`, `rejected`, `unknown` or `not_applicable`.
- Composition status: `draft`, `under_review` or `accepted`.
- Audience binding: optional metadata independent of mode.

While a block is exploratory, focus on reasoning and conceptual integrity. Do not activate style, tone and cohesion checks solely because text exists.

When the author explicitly works in communicating mode, reader and exposition checks may become relevant. Audience binding alone must not change mode.

## 6. Semantic evolution tracking

When snapshots are available, compare both text and reasoning entities.

The system may identify repeated edits, changing claims, shifting definitions and unresolved dependencies. It must report observable patterns without declaring author intent or diagnosing stagnation automatically.

A useful question distinguishes:
- Conceptual uncertainty.
- Missing evidence.
- Structural difficulty.
- Linguistic difficulty.

## 7. Security and failure behavior

If the model:
- Returns prose that appears ready to paste,
- Adds an unregistered field,
- Exceeds length limits,
- Uses an invalid anchor,
- Attempts to invoke an unavailable write operation, or
- Cannot establish the source version,

then the system should reject or quarantine the intervention and preserve the human document unchanged.

Do not silently fall back to free-form generation when schema validation fails.

If the environment cannot enforce read-only access or isolate the editor, describe the setup as **prompt-constrained**, not as technically guaranteed zero-ghostwriting.

## 8. What this policy does not guarantee

- It does not guarantee that the AI will never suggest an idea that substantially shapes the author's thinking.
- It does not establish legal authorship or intellectual-property ownership.
- It does not prove reader comprehension.
- It does not guarantee that a classifier detects every prohibited output.
- It does not replace domain review for legal, medical, scientific, financial or safety-critical communication.

The policy preserves the human's control over composition and makes intellectual contributions more visible. It does not pretend that influence on thinking can be eliminated.
