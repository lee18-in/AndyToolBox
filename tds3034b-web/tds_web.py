#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TDS 3034B 桌面控制網頁（僅標準庫）。

用法：python3 tds_web.py [--scope 192.168.50.134] [--port 8034] [--bind 127.0.0.1]
瀏覽器開 http://127.0.0.1:8034/
"""
import argparse
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from scope import ScopeClient, ScopeError  # noqa: E402
import panel  # noqa: E402

STATIC_DIR = os.path.join(HERE, "static")
STATIC_FILES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/static/app.js": ("app.js", "application/javascript; charset=utf-8"),
    "/static/style.css": ("style.css", "text/css; charset=utf-8"),
}
MAX_BODY = 4096


class Handler(BaseHTTPRequestHandler):
    server_version = "tds3034b-web"
    scope = None  # 由 make_server 設定

    def log_message(self, fmt, *args):
        if getattr(self.server, "quiet", False):
            return
        sys.stderr.write("[%s] %s\n" % (self.log_date_time_string(), fmt % args))

    # ---------- 回應工具 ----------
    def _send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code, obj):
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"),
                   "application/json; charset=utf-8")

    def _read_json(self):
        # 只收 application/json：瀏覽器跨站送此類型需 CORS preflight，本服務不回應 → 擋 CSRF
        if not self.headers.get("Content-Type", "").lower().startswith("application/json"):
            raise ValueError("Content-Type 必須是 application/json")
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_BODY:
            raise ValueError("請求內容過大")
        data = json.loads(self.rfile.read(n).decode("utf-8") or "{}")
        if not isinstance(data, dict):
            raise ValueError("請求內容必須是 JSON 物件")
        return data

    def _scope_call(self, fn):
        try:
            self._json(200, dict(ok=True, **fn()))
        except (ValueError, panel.ActionError) as e:
            self._json(400, {"ok": False, "error": str(e)})
        except ScopeError as e:
            self._json(502, {"ok": False, "error": str(e)})

    # ---------- 路由 ----------
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in STATIC_FILES:
            name, ctype = STATIC_FILES[path]
            with open(os.path.join(STATIC_DIR, name), "rb") as f:
                return self._send(200, f.read(), ctype)
        if path == "/api/screen.png":
            try:
                return self._send(200, self.scope.screenshot(), "image/png")
            except ScopeError as e:
                return self._json(502, {"ok": False, "error": str(e)})
        if path == "/api/status":
            return self._scope_call(lambda: {"status": panel.read_status(self.scope)})
        if path == "/api/info":
            return self._json(200, {"ok": True, "scope": "%s:%d" % (self.scope.host, self.scope.port),
                                    "timeout": self.scope.timeout})
        self._json(404, {"ok": False, "error": "找不到 %s" % path})

    def do_POST(self):
        path = self.path.split("?", 1)[0]
        try:
            data = self._read_json()
        except ValueError as e:
            return self._json(400, {"ok": False, "error": str(e)})
        if path == "/api/scpi":
            return self._scope_call(lambda: {"reply": self.scope.scpi(data.get("cmd", ""))})
        if path == "/api/action":
            args = data.get("args") or {}
            if not isinstance(args, dict):
                return self._json(400, {"ok": False, "error": "args 必須是物件"})
            return self._scope_call(lambda: {"result": panel.run_action(self.scope, data.get("name"), args)})
        self._json(404, {"ok": False, "error": "找不到 %s" % path})


def make_server(scope, bind="127.0.0.1", port=8034, quiet=False):
    handler = type("BoundHandler", (Handler,), {"scope": scope})
    srv = ThreadingHTTPServer((bind, port), handler)
    srv.daemon_threads = True
    srv.quiet = quiet
    return srv


def main(argv=None):
    ap = argparse.ArgumentParser(description="TDS 3034B 桌面控制網頁")
    ap.add_argument("--scope", default=os.environ.get("TDS_HOST", "192.168.50.134"),
                    help="示波器 IP（預設 192.168.50.134，或環境變數 TDS_HOST）")
    ap.add_argument("--scope-port", type=int, default=80)
    ap.add_argument("--timeout", type=float, default=8.0, help="單次請求逾時秒數（預設 8）")
    ap.add_argument("--bind", default="127.0.0.1", help="網頁綁定位址；給區網其他電腦用改 0.0.0.0")
    ap.add_argument("--port", type=int, default=8034, help="網頁埠（預設 8034）")
    a = ap.parse_args(argv)
    scope = ScopeClient(a.scope, a.scope_port, a.timeout)
    srv = make_server(scope, a.bind, a.port)
    host = "127.0.0.1" if a.bind in ("0.0.0.0", "") else a.bind
    print("TDS 3034B 控制網頁：http://%s:%d/  （示波器 %s:%d，Ctrl+C 結束）"
          % (host, a.port, a.scope, a.scope_port))
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
