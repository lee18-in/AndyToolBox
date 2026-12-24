# -*- coding: utf-8 -*-
"""離線用假示波器：模仿 TDS 3034B e*Scope 的 HTTP 行為（僅供測試，非實機）。

模仿重點：
- 先送 100 Continue 再送 200
- Content-Length 固定高報（Image.png 80000），送完即斷線
- POST /Comm.html 解析 COMMAND=…，回應放在 <TEXTAREA>
- 簡化 SCPI：; 串接、: 絕對路徑、相對路徑沿用上一層、查詢回值（無 header）
- 時基 coerce 成 1-2-4 序列、垂直 coerce 成 1-2-5（測讀回跳格）
"""
import html
import math
import socketserver
import threading
import time
import zlib
import struct


def tiny_png(w=4, h=3):
    raw = b"".join(b"\x00" + b"\x10\x20\x30" * w for _ in range(h))

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


ALIASES = {
    "SELECT": "SEL", "HORIZONTAL": "HOR", "MAIN": "MAI", "SCALE": "SCA", "POSITION": "POS",
    "TRIGGER": "TRIG", "MODE": "MOD", "LEVEL": "LEV", "SOURCE": "SOU", "SLOPE": "SLO",
    "ACQUIRE": "ACQ", "STOPAFTER": "STOPA", "MEASUREMENT": "MEASU", "VALUE": "VAL", "TYPE": "TYP",
    "DELAY": "DEL", "AUTOSET": "AUTOS", "RISE": "RIS", "NORMAL": "NORM", "SEQUENCE": "SEQ",
    "RUNSTOP": "RUNST", "EXECUTE": "EXEC", "SETLEVEL": "SETLEV",
}


def _norm_node(n):
    n = n.upper()
    return ALIASES.get(n, n)


def coerce(v, mants):
    if v <= 0:
        return v
    e = math.floor(math.log10(v))
    best = None
    for ee in (e - 1, e, e + 1):
        for m in mants:
            c = m * 10 ** ee
            if best is None or abs(math.log(c / v)) < abs(math.log(best / v)):
                best = c
    return float("%.6g" % best)


class MockScopeState:
    def __init__(self):
        self.lock = threading.Lock()
        self.v = {
            "SEL:CH1": "1", "SEL:CH2": "0", "SEL:CH3": "0", "SEL:CH4": "0",
            "CH1:SCA": "1.0E0", "CH1:POS": "-3.0", "CH2:SCA": "2.0E-1", "CH2:POS": "0",
            "CH3:SCA": "1.0E0", "CH3:POS": "0", "CH4:SCA": "5.0E-2", "CH4:POS": "0",
            "HOR:MAI:SCA": "2.0E-5", "HOR:DEL:STATE": "1", "HOR:DEL:TIME": "8.0E-5",
            "HOR:TRIG:POS": "10",
            "TRIG:A:MOD": "NORMAL", "TRIG:A:LEV": "2.6", "TRIG:A:EDGE:SOU": "CH1",
            "TRIG:A:EDGE:SLO": "FALL", "ACQ:STATE": "1", "ACQ:STOPA": "RUNSTOP",
            "MEASU:MEAS1:VAL": "4.62E0", "MEASU:MEAS1:TYP": "HIGH",
            "MEASU:MEAS2:VAL": "4.6E-1", "MEASU:MEAS2:TYP": "LOW",
            "MEASU:MEAS3:VAL": "5.0E0", "MEASU:MEAS3:TYP": "PK2",
            "MEASU:MEAS4:VAL": "9.9E37", "MEASU:MEAS4:TYP": "FREQ",
        }
        self.log = []          # 收到的完整指令行
        self.sets = []         # 解析後的設定 (path, value)
        self.inflight = 0
        self.max_inflight = 0
        self.delay = 0.0       # 每個請求延遲秒數
        self.hang = False      # True＝收到請求後不回應（測逾時）

    def execute(self, line):
        self.log.append(line)
        replies = []
        prefix = []
        for part in [p.strip() for p in line.split(";") if p.strip()]:
            if part.startswith("*"):
                if part.upper() == "*IDN?":
                    replies.append("TEKTRONIX,TDS 3034B,0,CF:91.1CT FV:v3.41 TDS3FFT:v1.00 TDS3TRG:v1.00")
                continue
            absolute = part.startswith(":")
            body = part.lstrip(":")
            if " " in body:
                head, arg = body.split(None, 1)
            else:
                head, arg = body, None
            query = head.endswith("?")
            nodes = [_norm_node(n) for n in head.rstrip("?").split(":")]
            path = nodes if (absolute or not prefix) else prefix + nodes
            prefix = path[:-1]
            key = ":".join(path)
            if query:
                replies.append(self.v.get(key, ""))
            else:
                self._set(key, arg)
        return ";".join(replies)

    def _set(self, key, arg):
        arg = (arg or "").strip()
        self.sets.append((key, arg))
        if key.startswith("SEL:CH"):
            self.v[key] = "1" if arg.upper() in ("ON", "1") else "0"
        elif key.endswith(":SCA") and key.startswith("CH"):
            self.v[key] = "%.6g" % coerce(float(arg), (1, 2, 5))
        elif key == "HOR:MAI:SCA":
            self.v[key] = "%.6g" % coerce(float(arg), (1, 2, 4))
        elif key == "ACQ:STATE":
            self.v[key] = "1" if arg.upper() in ("RUN", "ON", "1") else "0"
        elif key == "TRIG:A":
            pass  # SETLEV
        elif key in ("AUTOS",):
            pass
        else:
            self.v[key] = _norm_node(arg) if arg.isalpha() else arg


class _Handler(socketserver.StreamRequestHandler):
    def handle(self):
        st = self.server.state
        with st.lock:
            st.inflight += 1
            st.max_inflight = max(st.max_inflight, st.inflight)
        try:
            self._handle(st)
        finally:
            with st.lock:
                st.inflight -= 1

    def _handle(self, st):
        reqline = self.rfile.readline().decode("latin-1").strip()
        headers = {}
        while True:
            line = self.rfile.readline().decode("latin-1")
            if line in ("\r\n", "\n", ""):
                break
            k, _, v = line.partition(":")
            headers[k.strip().lower()] = v.strip()
        body = self.rfile.read(int(headers.get("content-length", "0") or 0))
        if st.hang:
            time.sleep(30)
            return
        if st.delay:
            time.sleep(st.delay)
        parts = reqline.split()
        method, path = (parts + ["", ""])[:2]
        out = b"HTTP/1.1 100 Continue\r\n\r\n"
        if method == "GET" and path == "/Image.png":
            png = tiny_png()
            out += (b"HTTP/1.1 200 OK\r\nContent-Type: image/png\r\nContent-Length: 80000\r\n"
                    b"Cache-Control: no-cache\r\n\r\n") + png
        elif method == "POST" and path == "/Comm.html":
            text = body.decode("latin-1")
            cmd = ""
            for line in text.split("\r\n"):
                if line.startswith("COMMAND="):
                    cmd = line[len("COMMAND="):]
            reply = st.execute(cmd)
            page = ("<HTML><BODY><FORM ACTION=\"Comm.html\" METHOD=POST ENCTYPE=\"text/plain\">"
                    "<TEXTAREA NAME=\"name\" ROWS=8 COLS=60>%s</TEXTAREA></FORM></BODY></HTML>"
                    % html.escape(reply))
            out += ("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nContent-Length: 5121\r\n\r\n"
                    + page).encode("latin-1")
        else:
            out += b"HTTP/1.1 404 Not Found\r\nContent-Length: 0\r\n\r\n"
        self.wfile.write(out)
        self.wfile.flush()
        # 送完即斷線（不管 Content-Length）


class MockScope(socketserver.ThreadingTCPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, addr=("127.0.0.1", 0)):
        super().__init__(addr, _Handler)
        self.state = MockScopeState()
        self.thread = threading.Thread(target=self.serve_forever, daemon=True)

    @property
    def port(self):
        return self.server_address[1]

    def start(self):
        self.thread.start()
        return self

    def stop(self):
        self.shutdown()
        self.server_close()


if __name__ == "__main__":
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8099
    s = MockScope(("127.0.0.1", port))
    print("假示波器：http://127.0.0.1:%d/ （Ctrl+C 結束）" % port)
    try:
        s.serve_forever()
    except KeyboardInterrupt:
        pass
