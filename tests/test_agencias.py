import json, re, sys, threading, unittest, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from agencias_espaciais.core import analyze_agencies, chart_svg, demo
from agencias_espaciais.web import PAGINA
class Core(unittest.TestCase):
    def test_full_capability_scores_100(self):
        r = analyze_agencies([{"name": "X", "country": "Y", "founded": 2000,
                               "crewed": True, "launchers": True, "probes": True, "stations": True}])
        self.assertEqual(r["agencies"][0]["score"], 100)
        self.assertEqual(r["agencies"][0]["age"], 26)
        self.assertEqual(r["agencies"][0]["tier"], "full-spectrum")
    def test_demo_summary(self):
        d = demo()
        self.assertEqual(d["summary"]["count"], 8)
        self.assertEqual(d["summary"]["oldest"], "NASA")
        self.assertEqual(d["summary"]["crewedCapable"], 3)
        self.assertEqual(chart_svg(), chart_svg())
    def test_invalid_founded_rejected(self):
        with self.assertRaises(ValueError):
            analyze_agencies([{"name": "X", "country": "Y", "founded": 1800}])
        with self.assertRaises(ValueError):
            analyze_agencies([])
class I18n(unittest.TestCase):
    def test_dictionaries_identical_keys_and_selector(self):
        m = re.search(r"const I18N=(\{.*?\});\nlet lang", PAGINA, re.S)
        self.assertIsNotNone(m)
        d = json.loads(m.group(1))
        self.assertEqual(sorted(d), ["en", "es", "pt"])
        self.assertEqual(sorted(d["pt"]), sorted(d["en"]))
        self.assertEqual(sorted(d["es"]), sorted(d["en"]))
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGINA)
        self.assertIn("localStorage.getItem('ara1486-lang')||'en'", PAGINA)
    def test_readmes_link_each_other(self):
        root = Path(__file__).resolve().parent.parent
        en = (root / "README.md").read_text(encoding="utf-8")
        pt = (root / "README.pt-BR.md").read_text(encoding="utf-8")
        es = (root / "README.es.md").read_text(encoding="utf-8")
        self.assertIn("README.pt-BR.md", en); self.assertIn("README.es.md", en)
        self.assertIn("README.md", pt); self.assertIn("README.md", es)
        for r in (en, pt, es):
            self.assertIn("assets/demo.gif", r); self.assertIn("127.0.0.1:14860", r)
class Server(unittest.TestCase):
    def test_health_demo_atlas_page(self):
        from http.server import HTTPServer
        from agencias_espaciais.server import Handler
        srv = HTTPServer(("127.0.0.1", 0), Handler)
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True); t.start()
        try:
            h = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health").read())
            self.assertEqual(h, {"ok": True, "agente": "ara1486", "porta": 14860})
            d = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo").read())
            self.assertEqual(len(d["items"]), 8)
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/atlas", method="POST",
                data=json.dumps([{"name": "X", "country": "Y", "founded": 2000, "crewed": True}]).encode())
            a = json.loads(urllib.request.urlopen(req).read())
            self.assertEqual(a["agencies"][0]["score"], 35)
            page = urllib.request.urlopen(f"http://127.0.0.1:{port}/").read().decode()
            self.assertIn('data-lang="es"', page)
        finally:
            srv.shutdown()
if __name__ == "__main__":
    unittest.main()
