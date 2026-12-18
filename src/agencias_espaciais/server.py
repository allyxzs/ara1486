import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze_agencies, demo
from .web import PAGINA
PORT = 14860
class Handler(BaseHTTPRequestHandler):
    def _send(self, code, ctype, body):
        data = body.encode("utf-8")
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/api/health":
            self._send(200, "application/json", json.dumps({"ok": True, "agente": "ara1486", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, "application/json", json.dumps(demo(), ensure_ascii=False))
        elif self.path == "/":
            self._send(200, "text/html; charset=utf-8", PAGINA)
        else:
            self._send(404, "application/json", json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/atlas":
            return self._send(404, "application/json", json.dumps({"error": "not found"}))
        try:
            body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            result = analyze_agencies(json.loads(body.decode("utf-8")))
            self._send(200, "application/json", json.dumps(result, ensure_ascii=False))
        except Exception as exc:
            self._send(400, "application/json", json.dumps({"error": str(exc)}))
    def log_message(self, *args):
        pass
def serve():
    print(f"ARA 1486 at http://127.0.0.1:{PORT}")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
