"""Offline tests for the source checker, using a local HTTP server."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import importlib.util
from pathlib import Path
import threading
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("verify_usecase", ROOT / "scripts/verify-usecase.py")
verify = importlib.util.module_from_spec(spec)
spec.loader.exec_module(verify)


class Handler(BaseHTTPRequestHandler):
    def reply(self, code):
        self.send_response(code)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_HEAD(self):
        self.reply(404 if self.path == "/missing" else 405)

    def do_GET(self):
        self.reply({"/ok": 200, "/blocked": 403}.get(self.path, 404))

    def log_message(self, *args):
        pass


class SourceCheckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def flag(self, path):
        return verify.check_source_alive(self.base + path)["flag"]

    def test_head_unsupported_falls_back_to_get(self):
        self.assertEqual(self.flag("/ok"), "green")

    def test_fallback_still_reports_dead_and_blocked_pages(self):
        self.assertEqual(self.flag("/gone"), "red")
        self.assertEqual(self.flag("/blocked"), "yellow")

    def test_plain_404_stays_red(self):
        self.assertEqual(self.flag("/missing"), "red")


if __name__ == "__main__":
    unittest.main()
