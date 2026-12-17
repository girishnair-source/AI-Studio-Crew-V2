#!/usr/bin/env python3
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Security regression tests: XSS escaping, CSRF/Origin enforcement, host allowlist, path traversal."""
import http.client
import json
import os
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "skills", "camera-roll", "scripts"))
sys.path.insert(0, os.path.join(ROOT, "skills", "model-cards", "scripts"))
sys.path.insert(0, os.path.join(ROOT, "skills", "studio-protocol", "scripts"))
sys.path.insert(0, os.path.join(ROOT, "skills", "dailies-qc", "scripts"))
sys.path.insert(0, os.path.join(ROOT, "skills", "editor-assemble", "scripts"))

import camera_roll  # noqa: E402
import contracts  # noqa: E402
import dailies_qc  # noqa: E402
import deliver  # noqa: E402
import model_card  # noqa: E402
import provenance  # noqa: E402
import studio_board  # noqa: E402


class TestSecurityHardening(unittest.TestCase):
    def test_camera_roll_blocks_non_vertex_host(self):
        with self.assertRaises(camera_roll.RollError):
            camera_roll._http("POST", "https://evil.example/v1beta1/interactions", "secret-tok", {})
        with self.assertRaises(camera_roll.RollError):
            camera_roll._http("POST", "http://aiplatform.googleapis.com/v1beta1/interactions", "secret-tok", {})
        with self.assertRaises(camera_roll.RollError):
            camera_roll._validate_vertex_parts("evil.example", "valid-proj-123")
        with self.assertRaises(camera_roll.RollError):
            camera_roll._validate_vertex_parts("aiplatform.googleapis.com", "../bad-proj")

    def test_model_card_blocks_path_traversal(self):
        with self.assertRaises(ValueError):
            model_card.path("../../README")
        with self.assertRaises(ValueError):
            model_card.path("..")
        self.assertTrue(model_card.path("omni-1.2-flash").endswith("omni-1.2-flash.md"))

    def test_contracts_and_deliver_and_provenance_block_traversal(self):
        with self.assertRaises(ValueError):
            deliver._safe_id("../evil", "show")
        with self.assertRaises(ValueError):
            provenance._safe_char("../lead")
        sl = {
            "scene": "EP01_SC01",
            "aspect": "9:16",
            "style": "clean",
            "audio": "room tone",
            "shots": [{"id": "../pwn", "duration_s": 4, "camera": "CU", "action": "Looks up.", "characters": ["lead"]}],
        }
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ValueError):
                contracts.compile_manifest(sl, os.path.join(td, "bible"), os.path.join(td, "dailies"), "EP01_SC01", production_dir=td)

    def test_studio_board_prevents_script_breakout_and_inline_xss(self):
        xss_note = "</script><script>alert(1)</script>"
        page = studio_board._wrap_page("T", "S", studio_board._note_widget("SC01/1A'\" onclick='x", {"SC01/1A'\" onclick='x": {"comment": xss_note}}), initial_notes={"SC01/1A": {"comment": xss_note}})
        self.assertNotIn("</script><script>alert(1)</script>", page)
        self.assertIn("\\u003c/script\\u003e", page)
        self.assertNotIn("oninput=", page)

    def test_dailies_board_escapes_uris_and_avoids_inline_handlers(self):
        with tempfile.TemporaryDirectory() as td:
            weird = "1A'_take1.mp4"
            with open(os.path.join(td, weird), "wb") as f:
                f.write(b"00")
            html_path = dailies_qc.build_board(td)
            body = open(html_path, encoding="utf-8").read()
            self.assertNotIn("onclick=", body)
            self.assertNotIn("oninput=", body)
            self.assertNotIn("src='1A'_take1.mp4'", body)

    def test_studio_hub_server_csrf_origin_and_static_restrictions(self):
        with tempfile.TemporaryDirectory() as td:
            os.makedirs(os.path.join(td, "callsheets"), exist_ok=True)
            os.makedirs(os.path.join(td, "reports"), exist_ok=True)
            with open(os.path.join(td, "reports", "ledger.csv"), "w", encoding="utf-8") as f:
                f.write("secret,ledger\n")
            csrf = "test-csrf-token-123"
            hub = studio_board.build_hub(td, csrf_token=csrf)
            handler = studio_board._make_handler(td, "EP01", None, hub, 0, csrf)
            srv = ThreadingHTTPServer(("127.0.0.1", 0), handler)
            port = srv.server_address[1]
            # Rebuild handler with bound port for Origin check
            srv.RequestHandlerClass = studio_board._make_handler(td, "EP01", None, hub, port, csrf)
            th = threading.Thread(target=srv.serve_forever, daemon=True)
            th.start()
            try:
                # 1. Blocked static report file
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                c.request("GET", "/reports/ledger.csv")
                self.assertEqual(c.getresponse().status, 403)
                c.close()

                # 2. POST without CSRF token -> 403
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                c.request("POST", "/api/notes", body=b'{"notes":{}}', headers={"Content-Type": "application/json"})
                self.assertEqual(c.getresponse().status, 403)
                c.close()

                # 3. POST with evil Origin -> 403
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                c.request("POST", "/api/notes", body=b'{"notes":{}}', headers={"Content-Type": "application/json", "X-Studio-Token": csrf, "Origin": "https://evil.example"})
                self.assertEqual(c.getresponse().status, 403)
                c.close()

                # 4. POST with valid CSRF + Origin -> 200
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                c.request("POST", "/api/notes", body=b'{"notes":{"EP01_SC01":{"comment":"tighter"}}}', headers={"Content-Type": "application/json", "X-Studio-Token": csrf, "Origin": f"http://127.0.0.1:{port}"})
                r = c.getresponse()
                self.assertEqual(r.status, 200)
                self.assertEqual(json.loads(r.read().decode())["count"], 1)
                c.close()
            finally:
                srv.shutdown()
                srv.server_close()


if __name__ == "__main__":
    unittest.main()
