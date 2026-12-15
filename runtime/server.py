from __future__ import annotations
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from commeng import CommunicationOrchestrator, DemoProvider, DocumentStore, HumanEditorService, OpenAICompatibleProvider

class AppState:
    def __init__(self,root:Path,data_dir:Path):
        self.provider=DemoProvider() if os.getenv("COMMENG_PROVIDER","demo").lower()=="demo" else OpenAICompatibleProvider.from_env()
        self.engine=CommunicationOrchestrator(root,self.provider,int(os.getenv("COMMENG_MAX_HANDOFFS","4")))
        self.store=DocumentStore(data_dir); self.editor=HumanEditorService(self.store)

def make_handler(state:AppState,static_dir:Path):
    class Handler(BaseHTTPRequestHandler):
        def send_json(self,status:int,payload:Any):
            body=json.dumps(payload,ensure_ascii=False).encode()
            self.send_response(status); self.send_header("Content-Type","application/json; charset=utf-8")
            self.send_header("Content-Length",str(len(body))); self.send_header("X-Content-Type-Options","nosniff")
            self.send_header("Cache-Control","no-store"); self.end_headers(); self.wfile.write(body)
        def body(self):
            n=int(self.headers.get("Content-Length","0"))
            if n<=0 or n>250_000: raise ValueError("Missing or oversized JSON body.")
            value=json.loads(self.rfile.read(n).decode())
            if not isinstance(value,dict): raise ValueError("JSON body must be an object.")
            return value
        def do_GET(self):
            if self.path in {"/","/index.html"}:
                data=(static_dir/"index.html").read_bytes(); self.send_response(200)
                self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(data)))
                self.send_header("X-Content-Type-Options","nosniff"); self.end_headers(); self.wfile.write(data)
            elif self.path=="/api/health":
                self.send_json(200,{"status":"ok","provider":type(state.provider).__name__,
                  "skills":len(state.engine.registry.skills),"zero_ghostwriting":True})
            elif self.path=="/api/state":
                snap=state.store.current(); self.send_json(200,{"document":snap.__dict__,"annotations":state.store.annotations()})
            else: self.send_json(404,{"error":"not found"})
        def do_POST(self):
            try:
                data=self.body()
                if self.path=="/api/save":
                    if set(data)-{"title","text"} or not isinstance(data.get("text"),str): raise ValueError("Expected title and text only.")
                    snap=state.editor.save(str(data.get("title","Untitled")),data["text"])
                    self.send_json(200,{"document":snap.__dict__,"saved_by":"human_editor_endpoint"}); return
                if self.path=="/api/analyze":
                    if set(data)-{"request","mode","artifact_type","skill"}: raise ValueError("Unexpected analysis request field.")
                    request=str(data.get("request","")).strip()
                    if not request: raise ValueError("request is required.")
                    snap=state.store.current()
                    result=state.engine.run(request, str(data.get("mode","communicating")), snap,
                      data.get("artifact_type"), data.get("skill") or None)
                    state.store.add_annotations(result["run_id"],snap.version,result)
                    self.send_json(200,{"result":result,"document_version_after":state.store.current().version}); return
                self.send_json(404,{"error":"not found"})
            except Exception as exc: self.send_json(400,{"error":str(exc)})
        def log_message(self,fmt,*args): print("[commeng] "+fmt%args)
    return Handler

def serve(root:Path,host="127.0.0.1",port=8765):
    data=Path(os.getenv("COMMENG_DATA_DIR",str(Path(__file__).resolve().parent/".commeng_data")))
    state=AppState(root,data); static=Path(__file__).resolve().parent/"static"
    server=ThreadingHTTPServer((host,port),make_handler(state,static))
    print(f"Communication Engineering MVP: http://{host}:{port}")
    print(f"Provider: {type(state.provider).__name__}; skills: {len(state.engine.registry.skills)}")
    print("Local-only. Specialist workers have no document mutation API.")
    try: server.serve_forever()
    except KeyboardInterrupt: print("\nStopping server...")
    finally: server.server_close()
