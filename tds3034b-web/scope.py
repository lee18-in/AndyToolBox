# -*- coding: utf-8 -*-
"""TDS 3034B e*Scope HTTP 用戶端（僅標準庫）。

示波器只開 HTTP 80：
- 截圖  GET  /Image.png
- SCPI  POST /Comm.html，body "COMMAND=<scpi>\\r\\ngpibsend=Send\\r\\n"，回應在 <TEXTAREA>
韌體固定高報 Content-Length 並在送完後斷線，且會先回 100 Continue，
故不用 http.client，改用 raw socket 讀到 EOF 再自行解析。
所有對示波器的請求經同一把 lock 序列化（一次只送一個）。
"""
import html
import re
import socket
import threading
import time

SCPI_MAX_LEN = 127          # 韌體單次指令上限 127 字元
MAX_RESPONSE = 4 * 1024 * 1024
_TEXTAREA_RE = re.compile(r"<TEXTAREA[^>]*>(.*?)</TEXTAREA>", re.I | re.S)


class ScopeError(Exception):
    """示波器連線／回應錯誤（訊息為繁中，可直接顯示給使用者）。"""


class ScopeClient:
    def __init__(self, host="192.168.50.134", port=80, timeout=8.0):
        self.host = host
        self.port = int(port)
        self.timeout = float(timeout)
        self._lock = threading.Lock()

    # ---------- 低階 HTTP ----------
    def _request(self, method, path, body=b"", content_type=None):
        if not self._lock.acquire(timeout=self.timeout * 3):
            raise ScopeError("示波器忙碌中（前一個請求尚未結束）")
        try:
            return self._request_unlocked(method, path, body, content_type)
        finally:
            self._lock.release()

    def _request_unlocked(self, method, path, body, content_type):
        head = ["%s %s HTTP/1.0" % (method, path),
                "Host: %s" % self.host,
                "Connection: close",
                "User-Agent: tds3034b-web"]
        if body or method == "POST":
            head.append("Content-Length: %d" % len(body))
        if content_type:
            head.append("Content-Type: %s" % content_type)
        raw = ("\r\n".join(head) + "\r\n\r\n").encode("ascii") + body
        deadline = time.monotonic() + self.timeout
        try:
            sock = socket.create_connection((self.host, self.port), timeout=self.timeout)
        except socket.timeout:
            raise ScopeError("連線逾時：%s:%d（%.0f 秒）" % (self.host, self.port, self.timeout))
        except OSError as e:
            raise ScopeError("連不上示波器 %s:%d：%s" % (self.host, self.port, e))
        chunks = []
        total = 0
        try:
            sock.sendall(raw)
            while True:
                left = deadline - time.monotonic()
                if left <= 0:
                    raise ScopeError("示波器回應逾時（%.0f 秒）" % self.timeout)
                sock.settimeout(left)
                try:
                    data = sock.recv(65536)
                except socket.timeout:
                    raise ScopeError("示波器回應逾時（%.0f 秒）" % self.timeout)
                except ConnectionResetError:
                    break  # 韌體送完即斷線，視同 EOF
                if not data:
                    break
                chunks.append(data)
                total += len(data)
                if total > MAX_RESPONSE:
                    raise ScopeError("示波器回應過大（> %d B）" % MAX_RESPONSE)
        except OSError as e:
            raise ScopeError("與示波器通訊失敗：%s" % e)
        finally:
            sock.close()
        return parse_http_response(b"".join(chunks))

    # ---------- 高階 ----------
    def screenshot(self):
        status, headers, body = self._request("GET", "/Image.png")
        if status != 200:
            raise ScopeError("截圖失敗：HTTP %d" % status)
        if not body.startswith(b"\x89PNG"):
            raise ScopeError("截圖回應不是 PNG（%d B）" % len(body))
        return body

    def scpi(self, command):
        """送一行 SCPI，回傳 TEXTAREA 內文字（設定類指令通常為空字串）。"""
        cmd = check_command(command)
        body = ("COMMAND=%s\r\ngpibsend=Send\r\n" % cmd).encode("latin-1")
        status, headers, page = self._request("POST", "/Comm.html", body, "text/plain")
        if status != 200:
            raise ScopeError("SCPI 失敗：HTTP %d" % status)
        return extract_textarea(page.decode("latin-1", "replace"))

    def query_values(self, command):
        return split_values(self.scpi(command))


def check_command(command):
    cmd = (command or "").strip()
    if not cmd:
        raise ValueError("SCPI 指令是空的")
    if "\r" in cmd or "\n" in cmd:
        raise ValueError("SCPI 指令不可含換行")
    if len(cmd) > SCPI_MAX_LEN:
        raise ValueError("SCPI 指令 %d 字元，超過韌體上限 %d" % (len(cmd), SCPI_MAX_LEN))
    try:
        cmd.encode("ascii")
    except UnicodeEncodeError:
        raise ValueError("SCPI 指令只能用 ASCII 字元")
    return cmd


def parse_http_response(data):
    """解析 raw HTTP 回應；略過 1xx（含韌體自送的 100 Continue），忽略 Content-Length。"""
    while True:
        sep = data.find(b"\r\n\r\n")
        if sep < 0:
            if not data:
                raise ScopeError("示波器沒有回應任何資料")
            raise ScopeError("示波器回應格式錯誤（無 header 結尾）")
        head = data[:sep].decode("latin-1", "replace").split("\r\n")
        rest = data[sep + 4:]
        m = re.match(r"HTTP/\d\.\d\s+(\d{3})", head[0])
        if not m:
            raise ScopeError("示波器回應格式錯誤：%r" % head[0][:60])
        status = int(m.group(1))
        headers = {}
        for line in head[1:]:
            if ":" in line:
                k, v = line.split(":", 1)
                headers[k.strip().lower()] = v.strip()
        if 100 <= status < 200:
            data = rest
            continue
        if headers.get("transfer-encoding", "").lower() == "chunked":
            rest = _dechunk(rest)
        return status, headers, rest


def _dechunk(data):
    out = []
    i = 0
    while i < len(data):
        j = data.find(b"\r\n", i)
        if j < 0:
            break
        try:
            n = int(data[i:j].split(b";")[0], 16)
        except ValueError:
            break
        if n == 0:
            break
        out.append(data[j + 2:j + 2 + n])
        i = j + 2 + n + 2
    return b"".join(out)


def extract_textarea(page):
    m = _TEXTAREA_RE.search(page)
    if not m:
        raise ScopeError("Comm.html 回應中找不到 TEXTAREA")
    return html.unescape(m.group(1)).strip()


_HEADER_RE = re.compile(r"^:?[A-Z*][A-Z0-9:*]*\s+(.*)$", re.S)


def split_values(reply):
    """'1;0;0;0' 或含 header 的 ':SEL:CH1 1;:SEL:CH2 0' → ['1','0',...]。"""
    if reply is None:
        return []
    parts = [p.strip() for p in reply.strip().split(";")]
    out = []
    for p in parts:
        m = _HEADER_RE.match(p)
        out.append(m.group(1).strip() if m else p)
    return out
