"""Exercise the actual handler in memory, without binding a port."""
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest


def handler_module():
    source = Path(__file__).resolve().parents[1] / "scripts" / "serve.py"
    spec = importlib.util.spec_from_file_location("cinema_fixture", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Request:
    def __init__(self, path, method, headers):
        extra = "".join(f"{key}: {value}\r\n" for key, value in headers.items())
        self.input = f"{method} {path} HTTP/1.0\r\nHost: fixture.invalid\r\n{extra}\r\n".encode()
        self.output = bytearray()

    def makefile(self, *args, **kwargs):
        return io.BytesIO(self.input)

    def sendall(self, data):
        self.output.extend(data)


class CachePolicy(unittest.TestCase):
    def setUp(self):
        module = handler_module()
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        module.ROOT = directory.name
        self.root = Path(directory.name)
        root = self.root
        for folder in ("nested", "nested/sub", "with spaces", "legacy", "folder.v1.css"):
            (root / folder).mkdir()
        for page in ("index.html", "nested/index.html", "nested/sub/index.html",
                     "with spaces/index.html", "legacy/index.htm", "folder.v1.css/index.html",
                     "file.css", "bundle.v2.js", "style.v6.css", "clip.mp4", "type.woff2"):
            (root / page).write_text("synthetic")

        class QuietHandler(module.CacheSafeHandler):
            def log_message(self, *args):
                pass

        self.handler = QuietHandler

    def request(self, path, method="GET", status=200, **headers):
        request = Request(path, method, headers)
        self.handler(request, ("fixture.invalid", 0), None)
        raw, body = bytes(request.output).split(b"\r\n\r\n", 1)
        lines = raw.decode("ascii").splitlines()
        self.assertEqual(int(lines[0].split()[1]), status)
        self.assertEqual(sum(line.startswith("Cache-Control:") for line in lines), 1)
        if method == "HEAD" or status == 304:
            self.assertEqual(body, b"")
        elif status == 200:
            self.assertEqual(body, b"synthetic")
        return dict(line.split(": ", 1) for line in lines[1:])

    def no_store(self, path, **kwargs):
        headers = self.request(path, **kwargs)
        self.assertEqual(headers["Cache-Control"], "no-cache, no-store, must-revalidate")
        self.assertEqual(headers["Pragma"], "no-cache")
        self.assertEqual(headers["Expires"], "0")

    def test_nested_directory_entry(self):
        self.no_store("/nested/")

    def test_nested_head_with_query(self):
        self.no_store("/nested/sub/?preview=1", method="HEAD")

    def test_encoded_directory_redirect(self):
        self.no_store("/with%20spaces?preview=1", status=301)

    def test_legacy_directory_entry(self):
        self.no_store("/legacy/")

    def test_directory_takes_precedence_over_asset_rule(self):
        self.no_store("/folder.v1.css", status=301)

    def test_root_and_direct_html(self):
        for path in ("/", "/nested/index.html?preview=1", "/legacy/index.htm"):
            self.no_store(path)

    def test_versioned_and_media_policy(self):
        for path in ("/bundle.v2.js", "/style.v6.css?new", "/clip.mp4", "/type.woff2"):
            self.assertEqual(self.request(path)["Cache-Control"],
                             "public, max-age=31536000, immutable")

    def test_unversioned_assets_keep_short_cache(self):
        self.assertEqual(self.request("/file.css")["Cache-Control"], "public, max-age=300")

    def test_missing_immutable_asset_is_not_cached(self):
        for path in ("/widget.v5.js", "/unavailable.woff2", "/miss.mp4"):
            with self.subTest(path=path):
                self.no_store(path, status=404)

    def test_encoded_html_is_a_navigation(self):
        self.no_store("/nested/index%2Ehtml?refresh=2")

    def test_case_insensitive_html_keeps_navigation_policy(self):
        (self.root / "second.HTML").write_text("synthetic")
        self.no_store("/second.HTML")

    def test_revalidation_preserves_asset_headers(self):
        path = "/bundle.v2.js"
        headers = self.request(path)
        since = {"If-Modified-Since": headers["Last-Modified"]}
        self.assertIn("immutable", headers["Cache-Control"])
        for method in ("HEAD", "GET"):
            self.assertEqual(self.request(path, method, status=304, **since)["Cache-Control"],
                             headers["Cache-Control"])

    def test_revalidated_index_stays_uncached(self):
        headers = self.request("/nested/")
        since = {"If-Modified-Since": headers["Last-Modified"]}
        self.no_store("/nested/", status=304, **since)

    def test_file_appears_after_miss(self):
        self.no_store("/app.v20.js", method="HEAD", status=404)
        (self.root / "app.v20.js").write_text("synthetic")
        self.assertIn("immutable", self.request("/app.v20.js")["Cache-Control"])
