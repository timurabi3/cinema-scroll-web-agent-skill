#!/usr/bin/env python3
"""Zero-dependency static HTTP server with Cache-Control hygiene.

Sends no-cache/no-store on HTML documents to prevent RFC 9111 browser
heuristic disk caching, and immutable long-term caching on versioned assets.
"""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
import re
import sys

ROOT = os.environ.get("SITE_ROOT", os.getcwd())
PORT = int(os.environ.get("SITE_PORT", "8080"))
VERSIONED_RE = re.compile(r"\.v\d+\.(css|js)$|\.(woff2|mp4)$")


class CacheSafeHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def send_response_only(self, code, message=None):
        # A missing versioned file can appear later in the same deployment.
        self._asset_response = code in (200, 206, 304)
        super().send_response_only(code, message)

    def end_headers(self):
        path = self.translate_path(getattr(self, "path", ""))
        if not self._asset_response or path.lower().endswith((os.sep, ".html", ".htm")):
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
            self.send_header("Pragma", "no-cache")
            self.send_header("Expires", "0")
        elif VERSIONED_RE.search(path):
            self.send_header("Cache-Control", "public, max-age=31536000, immutable")
        else:
            self.send_header("Cache-Control", "public, max-age=300")
        super().end_headers()


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", PORT), CacheSafeHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        sys.exit(0)
