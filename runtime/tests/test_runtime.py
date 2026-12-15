from __future__ import annotations
import json, sys, tempfile, threading, unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.request import Request, urlopen

RUNTIME=Path(__file__).resolve().parents[1]
REPO_ROOT=RUNTIME.parent
sys.path.insert(0,str(RUNTIME))
from commeng import (CommunicationOrchestrator,DemoProvider,DocumentStore,HumanEditorService,
                     SkillRegistry,SpecialistWorker,enforce_non_drafting,read_json,validate)
from server import AppState,make_handler

SKILLS=[
"cognitive-science-reading-psychology","reader-context-analysis","knowledge-engineering-epistemology",
"argumentation-reasoning","information-architecture","attention-engineering",
"technical-communication-genre","composition-linguistics","verification-validation",
"ethics-information-responsibility","human-ai-collaboration-authorship"]

def fixture_repo(root):
 (root/"skills").mkdir();(root/"protocols"/"use-cases").mkdir(parents=True);(root/"schemas").mkdir()
 for name in SKILLS:
  folder=root/"skills"/name;folder.mkdir()
  (folder/"SKILL.md").write_text(f"---\nname: {name}\ndescription: Fixture {name}.\n---\nRead-only; never draft or rewrite.\n")
  (root/"protocols"/"use-cases"/(name+".md")).write_text("# "+name+"\nStructured diagnostics only.\n")
 schema={"$schema":"https://json-schema.org/draft/2020-12/schema","type":"object","additionalProperties":False,
 "required":["schema_version","mode","interventions"],"properties":{
  "schema_version":{"const":"1.0"},"mode":{"enum":["exploration","thinking","communicating"]},
  "interventions":{"type":"array","maxItems":8,"items":{"type":"object","additionalProperties":False,
   "required":["id","type","scope","anchor","diagnostic","provenance"],"properties":{
    "id":{"type":"string","maxLength":80},"type":{"enum":["audience_mismatch","missing_context"]},
    "scope":{"enum":["document"]},"anchor":{"type":"null"},"diagnostic":{"type":"string","maxLength":320},
    "prompt_to_author":{"type":"string","maxLength":240},"why_it_matters":{"type":"string","maxLength":180},
    "related_entity_ids":{"type":"array","items":{"type":"string"}},"alternatives":{"type":"array","items":{"type":"string"}},
    "provenance":{"type":"object","required":["origin","decision_status"],"properties":{
     "origin":{"enum":["ai"]},"decision_status":{"enum":["proposed","unresolved","accepted","rejected","superseded"]},
     "decision_actor":{"enum":["human","ai","system","external_source","unknown"]},"source_refs":{"type":"array","items":{"type":"string"}}}}}}},
  "handoff_recommendations":{"type":"array","maxItems":5,"items":{"type":"object","additionalProperties":False,
   "required":["to_skill","reason","objective","requested_operations"],"properties":{
    "to_skill":{"enum":SKILLS},"reason":{"enum":["reader_context","cognitive_comprehension","author_request"]},
    "objective":{"type":"string","maxLength":400},"requested_operations":{"type":"array","items":{"enum":["analyze","identify_gaps","propose_questions"]}},
    "related_intervention_ids":{"type":"array","items":{"type":"string"}}}}}}
 handoff={"$schema":"https://json-schema.org/draft/2020-12/schema","type":"object","additionalProperties":False,
 "required":["schema_version","handoff_id","from_skill","to_skill","reason","objective","context","requested_operations","inputs","carry_forward","visited_skills","no_ghostwriting"],
 "properties":{"schema_version":{"const":"1.0"},"handoff_id":{"type":"string"},
  "from_skill":{"enum":["communication-engineering",*SKILLS]},"to_skill":{"enum":SKILLS},
  "reason":{"enum":["author_request","reader_context","cognitive_comprehension"]},"objective":{"type":"string","maxLength":400},
  "context":{"type":"object","required":["mode"],"properties":{"document_id":{"type":["string","null"]},"source_version":{"type":["string","null"]},
   "mode":{"enum":["exploration","thinking","communicating"]},"artifact_type":{"type":["string","null"]},"summary":{"type":"string"}}},
  "requested_operations":{"type":"array","items":{"enum":["analyze","identify_gaps","propose_questions"]}},
  "inputs":{"type":"object","properties":{"block_ids":{"type":"array"},"entity_ids":{"type":"array"},"requirement_ids":{"type":"array"},"source_refs":{"type":"array"},"intervention_ids":{"type":"array"}}},
  "carry_forward":{"type":"object","required":["accepted_decisions","unresolved_questions","constraints","provenance_refs"],
   "properties":{"accepted_decisions":{"type":"array"},"unresolved_questions":{"type":"array"},"constraints":{"type":"array"},"provenance_refs":{"type":"array"}}},
  "visited_skills":{"type":"array","items":{"enum":["communication-engineering",*SKILLS]}},"no_ghostwriting":{"const":True}}}
 (root/"schemas"/"intervention.schema.json").write_text(json.dumps(schema))
 (root/"schemas"/"handoff.schema.json").write_text(json.dumps(handoff))

class RuntimeTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)/"fixture";self.root.mkdir();fixture_repo(self.root)
  self.store=DocumentStore(Path(self.tmp.name)/"data");self.editor=HumanEditorService(self.store)
 def tearDown(self):self.tmp.cleanup()
 def test_registry_loads_eleven_skills_and_protocols(self):
  registry=SkillRegistry(self.root);self.assertEqual(len(registry.skills),11)
  self.assertTrue(all(x.use_case for x in registry.skills.values()))
 def test_orchestrator_dispatches_two_workers_through_handoff(self):
  provider=DemoProvider();engine=CommunicationOrchestrator(self.root,provider);snap=self.editor.save("Proposal","Human-authored proposal.")
  result=engine.run(request="Analyze the intended reader and prior knowledge",mode="communicating",snapshot=snap)
  self.assertEqual(provider.calls,["reader-context-analysis","cognitive-science-reading-psychology"])
  self.assertEqual(len(result["dispatches"]),2);self.assertEqual(len(result["interventions"]),2);self.assertFalse(result["document_mutated"])
 def test_handoff_cycle_is_blocked(self):
  class LoopProvider(DemoProvider):
   def complete_json(self,*,system,user):
    r=super().complete_json(system=system,user=user);r["handoff_recommendations"]=[{
     "to_skill":"reader-context-analysis","reason":"reader_context","objective":"Attempt a cycle.",
     "requested_operations":["analyze"],"related_intervention_ids":[]}];return r
  result=CommunicationOrchestrator(self.root,LoopProvider()).run(request="reader",mode="communicating",explicit_skill="reader-context-analysis")
  self.assertEqual(len(result["dispatches"]),1);self.assertEqual(result["skipped_handoffs"][0]["skill"],"reader-context-analysis")
 def test_worker_has_no_document_write_capability(self):
  w=SpecialistWorker(SkillRegistry(self.root).get("reader-context-analysis"),DemoProvider(),read_json(self.root/"schemas"/"intervention.schema.json"))
  self.assertFalse(hasattr(w,"store"));self.assertFalse(hasattr(w,"editor"));self.assertFalse(hasattr(w,"save_document"))
 def test_schema_rejects_unexpected_draft_field(self):
  schema=read_json(self.root/"schemas"/"intervention.schema.json")
  with self.assertRaises(Exception):validate({"schema_version":"1.0","mode":"communicating","interventions":[],"draft_completion":"finished"},schema,"test")
 def test_non_drafting_guard_rejects_replacement_copy(self):
  with self.assertRaises(Exception):enforce_non_drafting({"interventions":[{"diagnostic":"Here is a rewritten version of your paragraph.","provenance":{"origin":"ai"}}]})
 def test_analysis_does_not_mutate_document(self):
  engine=CommunicationOrchestrator(self.root,DemoProvider());before=self.editor.save("Memo","Original human text.")
  result=engine.run(request="Analyze reader context",mode="communicating",snapshot=before);self.store.add_annotations(result["run_id"],before.version,result)
  after=self.store.current();self.assertEqual(before.version,after.version);self.assertEqual(before.text,after.text);self.assertEqual(len(self.store.annotations()),1)
 def test_local_editor_and_annotation_api_are_separate(self):
  state=AppState(self.root,Path(self.tmp.name)/"webdata");static=RUNTIME/"static"
  server=ThreadingHTTPServer(("127.0.0.1",0),make_handler(state,static));thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
  base=f"http://127.0.0.1:{server.server_port}"
  try:
   page=urlopen(base+"/").read().decode();self.assertIn("Human document canvas",page);self.assertIn("AI diagnostics",page);self.assertNotIn("/api/insert",page)
   save=Request(base+"/api/save",data=json.dumps({"title":"Test","text":"Original text."}).encode(),headers={"Content-Type":"application/json"},method="POST")
   snap=json.loads(urlopen(save).read())["document"]
   req=Request(base+"/api/analyze",data=json.dumps({"request":"Analyze reader context","mode":"communicating","skill":"reader-context-analysis"}).encode(),headers={"Content-Type":"application/json"},method="POST")
   result=json.loads(urlopen(req).read());self.assertEqual(result["document_version_after"],snap["version"])
   self.assertEqual(state.store.current().text,"Original text.");self.assertEqual(len(state.store.annotations()),1)
  finally:server.shutdown();server.server_close();thread.join(timeout=2)
 def test_demo_provider_matches_repository_schemas_when_run_from_repo(self):
  if not (REPO_ROOT/"schemas"/"intervention.schema.json").exists():self.skipTest("Not running from a complete repository checkout.")
  engine=CommunicationOrchestrator(REPO_ROOT,DemoProvider());result=engine.run(request="Analyze reader context",mode="communicating",explicit_skill="reader-context-analysis")
  self.assertEqual(len(result["dispatches"]),2);self.assertFalse(result["document_mutated"])

if __name__=="__main__":unittest.main(verbosity=2)
