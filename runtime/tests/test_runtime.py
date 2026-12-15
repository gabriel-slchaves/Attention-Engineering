from __future__ import annotations

import json
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
RUNTIME = ROOT / "runtime"
sys.path.insert(0, str(RUNTIME))

from commeng import (CommunicationOrchestrator, DemoProvider, DocumentStore, HumanEditorService,
                     SkillRegistry, SpecialistWorker, enforce_non_drafting, read_json, validate)
from server import AppState, make_handler


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        if not (ROOT / "schemas" / "handoff.schema.json").exists():
            self.skipTest("Run tests from a complete repository checkout.")
        self.temp = tempfile.TemporaryDirectory()
        self.store = DocumentStore(Path(self.temp.name) / "data")
        self.editor = HumanEditorService(self.store)

    def tearDown(self):
        self.temp.cleanup()

    def test_registry_discovers_eleven_skills_and_use_case_protocols(self):
        registry = SkillRegistry(ROOT)
        self.assertEqual(len(registry.skills), 11)
        self.assertTrue(all(skill.instructions and skill.use_case for skill in registry.skills.values()))

    def test_orchestrator_runs_two_specialists_through_real_handoff(self):
        provider = DemoProvider()
        engine = CommunicationOrchestrator(ROOT, provider)
        snapshot = self.editor.save("Proposal", "Human-authored proposal text.")
        result = engine.run(
            request="Analyze the intended reader and their prior knowledge.",
            mode="communicating",
            snapshot=snapshot,
            artifact_type="proposal",
            explicit_skill="reader-context-analysis",
        )
        self.assertEqual(provider.calls, ["reader-context-analysis", "cognitive-science-reading-psychology"])
        self.assertEqual(len(result["dispatches"]), 2)
        self.assertEqual(len(result["interventions"]), 2)
        self.assertFalse(result["document_mutated"])
        self.assertEqual(result["source_version"], snapshot.version)

    def test_handoff_loop_is_blocked(self):
        class LoopProvider(DemoProvider):
            def complete_json(self, *, system, user):
                result = super().complete_json(system=system, user=user)
                result["handoff_recommendations"] = [{
                    "to_skill": "reader-context-analysis",
                    "reason": "reader_context",
                    "objective": "Attempt to dispatch the same skill again.",
                    "requested_operations": ["analyze"],
                    "related_intervention_ids": [],
                }]
                return result

        engine = CommunicationOrchestrator(ROOT, LoopProvider())
        result = engine.run(
            request="Analyze reader context.",
            mode="communicating",
            explicit_skill="reader-context-analysis",
        )
        self.assertEqual(len(result["dispatches"]), 1)
        self.assertEqual(result["skipped_handoffs"][0]["skill"], "reader-context-analysis")

    def test_worker_has_no_document_write_capability(self):
        worker = SpecialistWorker(
            SkillRegistry(ROOT).get("reader-context-analysis"),
            DemoProvider(),
            read_json(ROOT / "schemas" / "intervention.schema.json"),
        )
        self.assertFalse(hasattr(worker, "store"))
        self.assertFalse(hasattr(worker, "editor"))
        self.assertFalse(hasattr(worker, "save_document"))

    def test_real_schema_rejects_unexpected_draft_field(self):
        schema = read_json(ROOT / "schemas" / "intervention.schema.json")
        invalid = {
            "schema_version": "1.0",
            "mode": "communicating",
            "interventions": [],
            "draft_completion": "finished replacement prose",
        }
        with self.assertRaises(Exception):
            validate(invalid, schema, "Invalid specialist response")

    def test_non_drafting_guard_rejects_replacement_copy(self):
        invalid = {
            "interventions": [{
                "diagnostic": "Here is a rewritten version of your paragraph.",
                "provenance": {"origin": "ai"},
            }]
        }
        with self.assertRaises(Exception):
            enforce_non_drafting(invalid)

    def test_analysis_does_not_mutate_the_human_document(self):
        engine = CommunicationOrchestrator(ROOT, DemoProvider())
        before = self.editor.save("Memo", "Original human-authored text.")
        result = engine.run(
            request="Analyze reader context.",
            mode="communicating",
            snapshot=before,
            explicit_skill="reader-context-analysis",
        )
        self.store.add_annotations(result["run_id"], before.version, result)
        after = self.store.current()
        self.assertEqual(before.version, after.version)
        self.assertEqual(before.text, after.text)
        self.assertEqual(len(self.store.annotations()), 1)

    def test_local_editor_and_annotation_api_are_separate(self):
        state = AppState(ROOT, Path(self.temp.name) / "webdata")
        server = ThreadingHTTPServer(
            ("127.0.0.1", 0),
            make_handler(state, RUNTIME / "static"),
        )
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{server.server_port}"
        try:
            page = urlopen(base + "/").read().decode("utf-8")
            self.assertIn("Human document canvas", page)
            self.assertIn("AI diagnostics", page)
            self.assertNotIn("/api/insert", page)
            save = Request(
                base + "/api/save",
                data=json.dumps({"title": "Test", "text": "Original human text."}).encode(),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            snapshot = json.loads(urlopen(save).read())["document"]
            analyze = Request(
                base + "/api/analyze",
                data=json.dumps({
                    "request": "Analyze reader context.",
                    "mode": "communicating",
                    "skill": "reader-context-analysis",
                }).encode(),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            response = json.loads(urlopen(analyze).read())
            self.assertEqual(response["document_version_after"], snapshot["version"])
            self.assertFalse(response["result"]["document_mutated"])
            self.assertEqual(state.store.current().text, "Original human text.")
            self.assertEqual(len(state.store.annotations()), 1)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
