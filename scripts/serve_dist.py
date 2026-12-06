#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serve the built site from dist/ with correct MIME types.

Python's SimpleHTTPRequestHandler does not always know .webp on Windows, which
can make browsers download slide images instead of displaying them. This tiny
server fixes the map and opens the browser.
"""

from __future__ import annotations

import functools
import http.server
import sys
import threading
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

EXTRA_TYPES = {
    ".webp": "image/webp",
    ".woff2": "font/woff2",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    ".webmanifest": "application/manifest+json",
}


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        **EXTRA_TYPES,
    }

    def log_message(self, format, *args):  # keep the console quiet
        pass


def main() -> None:
    if not (DIST / "index.html").exists():
        print("未找到 dist/index.html，请先运行 pnpm build。")
        raise SystemExit(1)

    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    handler = functools.partial(Handler, directory=str(DIST))
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        url = f"http://127.0.0.1:{port}/"
        print(f"明辨 · AI 素养课堂\n本地预览：{url}\n按 Ctrl+C 停止服务")
        threading.Timer(0.4, lambda: webbrowser.open(url)).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\n已停止")


if __name__ == "__main__":
    main()
