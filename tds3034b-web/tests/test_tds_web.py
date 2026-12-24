# -*- coding: utf-8 -*-
"""離線測試：全部對 mock_scope（假示波器），未接實機。

執行：cd tds3034b-web && python3 -m unittest discover -s tests -v
"""
import json
import os
import sys
import threading
import time
import unittest
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)

import panel  # noqa: E402
import tds_web  # noqa: E402
from mock_scope import MockScope  # noqa: E402
from scope import (ScopeClient, ScopeError, check_command, extract_textarea,  # noqa: E402
                   parse_http_response, split_values)


class ParseTests(unittest.TestCase):
    def test_skip_100_continue_and_ignore_length(self):
        raw = (b"HTTP/1.1 100 Continue\r\n\r\nHTTP/1.1 200 OK\r\nContent-Length: 80000\r\n\r\nABC")
        st, h, body = parse_http_response(raw)
        self.assertEqual((st, body), (200, b"ABC"))
        self.assertEqual(h["content-length"], "80000")

    def test_textarea(self):
        self.assertEqual(extract_textarea('<x><TEXTAREA NAME="a" ROWS=2>1;0&amp;</TEXTAREA></x>'), "1;0&")
        with self.assertRaises(ScopeError):
            extract_textarea("<html>no area</html>")

    def test_split_values_with_and_without_header(self):
        self.assertEqual(split_values("1;0;0;0"), ["1", "0", "0", "0"])
        self.assertEqual(split_values(":SELECT:CH1 1;:SELECT:CH2 0"), ["1", "0"])
        self.assertEqual(split_values("RIS"), ["RIS"])
        self.assertEqual(split_values(""), [""])

    def test_command_checks(self):
        self.assertEqual(check_command(" *IDN? "), "*IDN?")
        for bad in ("", "A\nB", "X" * 128, "中文"):
            with self.assertRaises(ValueError):
                check_command(bad)
        check_command("X" * 127)

    def test_status_queries_fit_limit(self):
        for q in panel.STATUS_QUERIES:
            self.assertLessEqual(len(q), 127, q)

    def test_next_scales(self):
        self.assertEqual(panel.next_scales(0.02, 1, 1e-3, 100)[:2], [0.05, 0.1])
        self.assertEqual(panel.next_scales(0.02, -1, 1e-3, 100)[:2], [0.01, 0.005])
        self.assertEqual(panel.next_scales(4e-6, 1, 2e-9, 10, panel.HSCALE_MANT)[:1], [1e-5])
        self.assertEqual(panel.next_scales(100, 1, 1e-3, 100), [])


class MockCase(unittest.TestCase):
    def setUp(self):
        self.mock = MockScope().start()
        self.scope = ScopeClient("127.0.0.1", self.mock.port, timeout=3)

    def tearDown(self):
        self.mock.stop()


class ClientTests(MockCase):
    def test_screenshot(self):
        png = self.scope.screenshot()
        self.assertTrue(png.startswith(b"\x89PNG"))

    def test_idn_and_compound(self):
        self.assertIn("TDS 3034B", self.scope.scpi("*IDN?"))
        self.assertEqual(self.scope.query_values("SEL:CH1?;CH2?;CH3?;CH4?"), ["1", "0", "0", "0"])

    def test_wire_format(self):
        self.scope.scpi("ACQ:STATE STOP")
        self.assertEqual(self.mock.state.log[-1], "ACQ:STATE STOP")

    def test_timeout_reports_error(self):
        self.mock.state.hang = True
        s = ScopeClient("127.0.0.1", self.mock.port, timeout=0.5)
        t0 = time.monotonic()
        with self.assertRaises(ScopeError) as cm:
            s.scpi("*IDN?")
        self.assertIn("逾時", str(cm.exception))
        self.assertLess(time.monotonic() - t0, 3)

    def test_connection_refused(self):
        s = ScopeClient("127.0.0.1", 1, timeout=0.5)
        with self.assertRaises(ScopeError):
            s.scpi("*IDN?")

    def test_serialized(self):
        self.mock.state.delay = 0.05
        errs = []

        def worker():
            try:
                for _ in range(3):
                    self.scope.scpi("*IDN?")
            except Exception as e:  # pragma: no cover
                errs.append(e)
        ts = [threading.Thread(target=worker) for _ in range(5)]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        self.assertEqual(errs, [])
        self.assertEqual(self.mock.state.max_inflight, 1)


class PanelTests(MockCase):
    def test_status(self):
        s = panel.read_status(self.scope)
        self.assertTrue(s["channels"][0]["on"])
        self.assertFalse(s["channels"][1]["on"])
        self.assertAlmostEqual(s["channels"][0]["scale"], 1.0)
        self.assertAlmostEqual(s["horizontal"]["scale"], 2e-5)
        self.assertTrue(s["horizontal"]["delay"])
        self.assertEqual(s["trigger"]["slope"], "FALL")
        self.assertTrue(s["acquire"]["running"])
        self.assertAlmostEqual(s["measurements"][0]["value"], 4.62)
        self.assertIsNone(s["measurements"][3]["value"])   # 9.9E37 → 無效

    def test_vscale_up_down(self):
        self.assertAlmostEqual(panel.run_action(self.scope, "vscale", {"ch": 1, "dir": 1})["scale"], 2.0)
        self.assertAlmostEqual(panel.run_action(self.scope, "vscale", {"ch": 1, "dir": -1})["scale"], 1.0)
        self.assertAlmostEqual(panel.run_action(self.scope, "vscale", {"ch": 1, "dir": -1})["scale"], 0.5)

    def test_hscale_skips_coerced_values(self):
        # mock 時基為 1-2-4；2e-5 往上 → 4e-5 → 1e-4
        self.assertAlmostEqual(panel.run_action(self.scope, "hscale", {"dir": 1})["scale"], 4e-5)
        self.assertAlmostEqual(panel.run_action(self.scope, "hscale", {"dir": 1})["scale"], 1e-4)
        self.assertAlmostEqual(panel.run_action(self.scope, "hscale", {"dir": -1})["scale"], 4e-5)

    def test_hscale_coerce_retry(self):
        # 若實機只接受 1-2-5，mock 改成 1-2-5 時讀回機制仍能前進
        import mock_scope
        orig = mock_scope.MockScopeState._set

        def set125(st, key, arg):
            orig(st, key, arg)
            if key == "HOR:MAI:SCA":
                st.v[key] = "%.6g" % mock_scope.coerce(float(arg), (1, 2, 5))
        mock_scope.MockScopeState._set = set125
        try:
            self.mock.state.v["HOR:MAI:SCA"] = "5.0E-5"
            r = panel.run_action(self.scope, "hscale", {"dir": 1})["scale"]
            self.assertAlmostEqual(r, 1e-4)   # 試 1e-4 成功
            self.mock.state.v["HOR:MAI:SCA"] = "2.0E-5"
            r = panel.run_action(self.scope, "hscale", {"dir": 1})["scale"]
            self.assertAlmostEqual(r, 5e-5)   # 試 4e-5 被修成 5e-5，仍算前進
        finally:
            mock_scope.MockScopeState._set = orig

    def test_vpos_clamp_and_zero(self):
        self.mock.state.v["CH1:POS"] = "4.8"
        self.assertEqual(panel.run_action(self.scope, "vpos", {"ch": 1, "dir": 1})["position"], 5.0)
        self.assertEqual(panel.run_action(self.scope, "vpos", {"ch": 1, "zero": True})["position"], 0.0)
        self.assertEqual(self.mock.state.v["CH1:POS"], "0")

    def test_hpos_delay_and_trigpos(self):
        r = panel.run_action(self.scope, "hpos", {"dir": 1})
        self.assertTrue(r["delay"])
        self.assertAlmostEqual(r["time"], 1.0e-4)          # 80 µs + 1 div(20 µs)
        panel.run_action(self.scope, "hdelay", {"on": False})
        self.assertEqual(self.mock.state.v["HOR:DEL:STATE"], "OFF")
        r = panel.run_action(self.scope, "hpos", {"dir": -1})
        self.assertEqual(r, {"delay": False, "trigpos": 0.0})

    def test_trig_level_step_uses_source_scale(self):
        r = panel.run_action(self.scope, "trig_level", {"dir": 1})
        self.assertAlmostEqual(r["level"], 2.8)   # CH1 1 V/div × 0.2
        panel.run_action(self.scope, "trig_level", {"fifty": True})
        self.assertEqual(self.mock.state.log[-1], "TRIG:A SETLEV")

    def test_trigger_choices(self):
        panel.run_action(self.scope, "trig_slope", {"slope": "ris"})
        panel.run_action(self.scope, "trig_source", {"source": "CH2"})
        panel.run_action(self.scope, "trig_mode", {"mode": "AUTO"})
        v = self.mock.state.v
        self.assertEqual((v["TRIG:A:EDGE:SLO"], v["TRIG:A:EDGE:SOU"], v["TRIG:A:MOD"]), ("RIS", "CH2", "AUTO"))
        with self.assertRaises(panel.ActionError):
            panel.run_action(self.scope, "trig_source", {"source": "EXT"})

    def test_run_stop_single_autoset(self):
        self.assertFalse(panel.run_action(self.scope, "runstop", {})["running"])
        self.assertEqual(self.mock.state.v["ACQ:STATE"], "0")
        self.assertTrue(panel.run_action(self.scope, "runstop", {})["running"])
        self.assertEqual(self.mock.state.log[-1], "ACQ:STOPA RUNST;:ACQ:STATE RUN")
        panel.run_action(self.scope, "single", {})
        self.assertEqual(self.mock.state.v["ACQ:STOPA"], "SEQ")
        panel.run_action(self.scope, "autoset", {})
        self.assertEqual(self.mock.state.log[-1], "AUTOS EXEC")

    def test_ch_set_and_bad_args(self):
        panel.run_action(self.scope, "ch_set", {"ch": 3, "on": True})
        self.assertEqual(self.mock.state.v["SEL:CH3"], "1")
        for name, args in (("ch_set", {"ch": 5}), ("vscale", {"ch": 1, "dir": 2}), ("nope", {})):
            with self.assertRaises(panel.ActionError):
                panel.run_action(self.scope, name, args)

    def test_all_sent_lines_within_limit(self):
        for name, args in (("vscale", {"ch": 2, "dir": 1}), ("hscale", {"dir": -1}),
                           ("hpos", {"dir": 1}), ("trig_level", {"dir": -1})):
            panel.run_action(self.scope, name, args)
        panel.read_status(self.scope)
        self.assertTrue(all(len(x) <= 127 for x in self.mock.state.log))


class ServerTests(MockCase):
    def setUp(self):
        super().setUp()
        self.srv = tds_web.make_server(self.scope, "127.0.0.1", 0, quiet=True)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.base = "http://127.0.0.1:%d" % self.srv.server_address[1]

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        super().tearDown()

    def req(self, path, body=None, ctype="application/json"):
        data = None if body is None else json.dumps(body).encode()
        r = urllib.request.Request(self.base + path, data=data)
        if data is not None:
            r.add_header("Content-Type", ctype)
        try:
            with urllib.request.urlopen(r, timeout=5) as resp:
                return resp.status, resp.headers.get("Content-Type"), resp.read()
        except urllib.error.HTTPError as e:
            return e.code, e.headers.get("Content-Type"), e.read()

    def test_pages(self):
        for p in ("/", "/static/app.js", "/static/style.css"):
            st, ct, body = self.req(p)
            self.assertEqual(st, 200, p)
        self.assertEqual(self.req("/static/../tds_web.py")[0], 404)

    def test_screen_proxy(self):
        st, ct, body = self.req("/api/screen.png")
        self.assertEqual((st, ct), (200, "image/png"))
        self.assertTrue(body.startswith(b"\x89PNG"))

    def test_status_and_action_and_scpi(self):
        st, _, body = self.req("/api/status")
        self.assertEqual(st, 200)
        self.assertTrue(json.loads(body)["status"]["channels"][0]["on"])
        st, _, body = self.req("/api/action", {"name": "vscale", "args": {"ch": 1, "dir": 1}})
        self.assertEqual(json.loads(body)["result"]["scale"], 2.0)
        st, _, body = self.req("/api/scpi", {"cmd": "*IDN?"})
        self.assertIn("3034B", json.loads(body)["reply"])

    def test_errors_shown_as_json(self):
        st, _, body = self.req("/api/scpi", {"cmd": "X" * 200})
        self.assertEqual(st, 400)
        self.assertIn("127", json.loads(body)["error"])
        st, _, body = self.req("/api/scpi", {"cmd": "*IDN?"}, ctype="text/plain")
        self.assertEqual(st, 400)   # 非 JSON 拒收（擋跨站送指令）
        self.mock.stop()
        self.mock = MockScope().start()   # 讓 tearDown 可正常關
        self.scope.port = 1               # 指向不存在的埠
        st, _, body = self.req("/api/status")
        self.assertEqual(st, 502)
        self.assertFalse(json.loads(body)["ok"])


if __name__ == "__main__":
    unittest.main()
