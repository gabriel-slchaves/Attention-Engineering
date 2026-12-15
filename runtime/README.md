# Communication Engineering MVP Runtime

This local prototype exercises the three pending capabilities:

1. Executable orchestrator: discovers specialist skills, routes a request and enforces a handoff budget.
2. Workers and handoffs: executes specialist workers, validates structured responses, follows recommendations and blocks cycles.
3. Human editor boundary: the editor and AI diagnostics are separate. Workers receive immutable snapshots and have no document mutation API.

## Run

From repository root, with Python 3.11+:

    python -m pip install -r runtime/requirements.txt
    python runtime/run.py

Open http://127.0.0.1:8765.

Demo mode is deterministic and uses fixtures to prove the dispatch path:
Reader & Context Analysis → Cognitive Science & Reading Psychology.
The handoff and worker execution are real in-process orchestration, but the demo findings are not model-generated analysis.

## Connect an OpenAI-compatible model

Set environment variables before starting:

    export COMMENG_PROVIDER=openai-compatible
    export COMMENG_BASE_URL=https://api.openai.com/v1
    export COMMENG_MODEL=gpt-4.1-mini
    export COMMENG_API_KEY='...'
    python runtime/run.py

For a local OpenAI-compatible server, set COMMENG_BASE_URL to its /v1 endpoint and configure the model. The runtime validates every response against the repository JSON Schema.

## Zero-ghostwriting boundary

- The editor's /api/save endpoint is the human editing surface.
- /api/analyze reads the latest snapshot and sends an immutable copy to the worker.
- Specialist workers do not receive DocumentStore, HumanEditorService or document-write tools.
- AI results are stored in a separate annotation log.
- There is no AI insert, replace, append or document-update route.
- The server binds to 127.0.0.1 by default. Do not expose this demo server to an untrusted network.

This is a prototype, not a security certification. The text guard is heuristic; the primary control is that workers have no document-write capability and the UI has no AI-to-canvas action.

## Tests

    python -m unittest discover -s runtime/tests -v

Tests cover skill loading, routing, worker dispatch, handoffs, loop prevention, schema rejection, worker isolation, document immutability and editor/annotation separation. When run from a complete repository checkout, an integration test also validates the demo path against the actual repository schemas.

## Data and limitations

Local snapshots and annotations are stored in runtime/.commeng_data by default; this path is gitignored. Set COMMENG_DATA_DIR to change it.

The router is deterministic and keyword-assisted, not an LLM planner. DemoProvider uses fixtures. Real model execution requires a configured endpoint and credentials. Handoffs are sequential; parallel scheduling, rich accept/reject event capture and a full provenance UI are not included in this MVP.
