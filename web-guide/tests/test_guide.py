"""Controlla parser, pagina compilata e server locale.

I modelli devono mantenere il prefisso del sottosistema; il server deve
consegnare HTML senza rendere accessibili gli altri file del pacchetto.
"""

import http.client
import json
import re
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from build import build_document, find_reference
from package import package
from serve import make_handler


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document, cls.catalog = build_document()
        cls.commands = {command["id"]: command for command in cls.catalog["commands"]}

    def test_command_forms_keep_subsystem_prefix(self):
        jencore = [
            form
            for variant in self.commands["JENCORE"]["variants"]
            for form in variant["forms"]
        ]
        rnode = [
            form
            for variant in self.commands["JRNODE"]["variants"]
            for form in variant["forms"]
        ]
        self.assertIn("JENCORE ID", jencore)
        self.assertIn("JRNODE SF <5-12>", rnode)
        self.assertNotIn("ID", jencore)
        self.assertNotIn("SF", rnode)

    def test_enum_choices_become_separate_commands(self):
        forms = [
            form
            for variant in self.commands["SETFSK"]["variants"]
            for form in variant["forms"]
        ]
        self.assertIn("SETFSK OFF", forms)
        self.assertIn("SETFSK RESET", forms)
        self.assertNotIn("SETFSK OFF|RESET|DEFAULT", forms)

    def test_every_command_has_text_and_category(self):
        categories = {category["id"] for category in self.catalog["categories"]}
        for command in self.commands.values():
            with self.subTest(command=command["id"]):
                self.assertTrue(command["description"])
                self.assertIn(command["category"], categories)

    def test_page_has_no_external_runtime_resources(self):
        self.assertNotRegex(
            self.document, r"<(?:script|link|img|iframe)[^>]*(?:src|href)="
        )
        self.assertNotRegex(self.document, r"\b(?:fetch|XMLHttpRequest|WebSocket)\s*\(")
        self.assertNotIn("__GUIDE_DATA__", self.document)
        self.assertNotIn("GUIDE_SCRIPTS", self.document)

    def test_checked_in_catalog_matches_reference(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        match = re.search(
            r'<script\s+type="application/json"\s+id="guide-data"\s*>(.*?)</script>',
            page,
            re.S,
        )
        self.assertIsNotNone(match)
        self.assertEqual(json.loads(match.group(1)), self.catalog)

    def test_reference_change_requires_metadata_update(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reference.md"
            path.write_bytes(find_reference().read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "reference"):
                build_document(path)

    def test_crlf_checkout_keeps_the_reference_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reference.md"
            path.write_bytes(find_reference().read_bytes().replace(b"\n", b"\r\n"))
            _, catalog = build_document(path)
            self.assertEqual(catalog, self.catalog)

    def test_archive_is_repeatable_and_has_one_page(self):
        with tempfile.TemporaryDirectory() as directory:
            first = package(Path(directory) / "first.zip")
            second = package(Path(directory) / "second.zip")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with ZipFile(first) as archive:
                self.assertIn(
                    "web-guide/reference/nexus-commands.md", archive.namelist()
                )
                self.assertEqual(
                    [
                        name
                        for name in archive.namelist()
                        if len(PurePosixPath(name).parts) == 2
                        and name.endswith(".html")
                    ],
                    ["web-guide/index.html"],
                )
                self.assertTrue(
                    (
                        archive.getinfo("web-guide/avvia_macos.command").external_attr
                        >> 16
                    )
                    & 0o111
                )


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = b"<!doctype html><title>Nexus</title>"
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(cls.document))
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def request(self, method, path):
        connection = http.client.HTTPConnection(
            "127.0.0.1", self.server.server_port, timeout=3
        )
        try:
            connection.request(method, path)
            response = connection.getresponse()
            return response.status, dict(response.getheaders()), response.read()
        finally:
            connection.close()

    def test_get_and_head_use_html_content_type(self):
        for method in ("GET", "HEAD"):
            with self.subTest(method=method):
                status, headers, body = self.request(method, "/index.html")
                self.assertEqual(status, 200)
                self.assertEqual(headers["Content-Type"], "text/html; charset=utf-8")
                self.assertTrue(headers["Content-Disposition"].startswith("inline;"))
                self.assertEqual(body, self.document if method == "GET" else b"")

    def test_server_does_not_expose_sources(self):
        for path in ("/content.py", "/src/guide.js", "/../reference.json"):
            with self.subTest(path=path):
                self.assertEqual(self.request("GET", path)[0], 404)


if __name__ == "__main__":
    unittest.main()
