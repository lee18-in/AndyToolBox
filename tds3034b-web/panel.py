# -*- coding: utf-8 -*-
"""面板動作 → SCPI 對照與狀態讀取。

每個旋鈕／按鍵＝一個 action；步進類動作「讀目前值 → 算下一格 → 設定 → 讀回」，
示波器若把值修正（coerce）回原值，就再試下一格，避免卡住（例如時基可能是 1-2-4 序列）。
所有 SCPI 用短形式，單行 ≤ 127 字元。
"""
from scope import split_values

INVALID = 9.0e37            # 量測無效時回 9.9E37
CHANNELS = (1, 2, 3, 4)
VSCALE_MANT = (1.0, 2.0, 5.0)    # 垂直 1-2-5
HSCALE_MANT = (1.0, 2.0, 4.0)    # 時基 1-2-4（TDS3000；若實機不同，讀回機制會自動跳過）
VSCALE_RANGE = (1e-3, 100.0)     # V/div（含 10X 探棒）
HSCALE_RANGE = (2e-9, 10.0)      # s/div
VPOS_STEP, VPOS_LIMIT = 0.5, 5.0  # div
TRIGPOS_STEP = 10.0               # %
TRIG_SOURCES = ("CH1", "CH2", "CH3", "CH4", "LINE")
TRIG_SLOPES = ("RIS", "FALL")
TRIG_MODES = ("AUTO", "NORM")
MEAS_SLOTS = (1, 2, 3, 4)

STATUS_QUERIES = (
    "SEL:CH1?;CH2?;CH3?;CH4?",
    "CH1:SCA?;POS?;:CH2:SCA?;POS?;:CH3:SCA?;POS?;:CH4:SCA?;POS?",
    "HOR:MAI:SCA?;:HOR:DEL:STATE?;TIME?;:HOR:TRIG:POS?",
    "TRIG:A:MOD?;LEV?;EDGE:SOU?;SLO?;:ACQ:STATE?;STOPA?",
    "MEASU:MEAS1:VAL?;TYP?;:MEASU:MEAS2:VAL?;TYP?;:MEASU:MEAS3:VAL?;TYP?;:MEASU:MEAS4:VAL?;TYP?",
)


class ActionError(ValueError):
    """動作參數錯誤。"""


# ---------- 數值工具 ----------
def to_float(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def to_bool(text):
    t = (text or "").strip().upper()
    return t in ("1", "ON", "RUN")


def scale_candidates(lo, hi, mantissas):
    vals = []
    exp = -10
    while exp <= 3:
        for m in mantissas:
            v = m * (10 ** exp)
            if lo * (1 - 1e-9) <= v <= hi * (1 + 1e-9):
                vals.append(float("%.6g" % v))
        exp += 1
    return sorted(set(vals))


def next_scales(current, direction, lo, hi, mantissas=VSCALE_MANT):
    """依方向回傳候選值（近→遠），供 set→讀回 逐一嘗試。"""
    cands = scale_candidates(lo, hi, mantissas)
    if direction > 0:
        return [v for v in cands if v > current * (1 + 1e-6)]
    return [v for v in reversed(cands) if v < current * (1 - 1e-6)]


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def _num(v):
    return "%.6g" % v


# ---------- 參數驗證 ----------
def _ch(args):
    try:
        ch = int(args.get("ch"))
    except (TypeError, ValueError):
        raise ActionError("ch 必須是 1–4")
    if ch not in CHANNELS:
        raise ActionError("ch 必須是 1–4")
    return ch


def _dir(args):
    d = args.get("dir")
    if d in (1, "1", "+1", "up"):
        return 1
    if d in (-1, "-1", "down"):
        return -1
    raise ActionError("dir 必須是 1 或 -1")


def _choice(args, key, choices):
    v = str(args.get(key, "")).upper()
    if v not in choices:
        raise ActionError("%s 必須是 %s 之一" % (key, "/".join(choices)))
    return v


# ---------- 步進核心 ----------
def _step_scale(scope, query, setter, current_text, direction, lo, hi, mantissas):
    cur = to_float(current_text)
    if cur is None or cur <= 0:
        raise ActionError("讀不到目前刻度：%r" % current_text)
    for cand in next_scales(cur, direction, lo, hi, mantissas)[:4]:
        scope.scpi(setter % _num(cand))
        vals = split_values(scope.scpi(query))
        got = to_float(vals[0]) if vals else None
        if got is not None and abs(got - cur) > cur * 1e-6:
            return got
    return cur  # 已到極限


def act_ch_set(scope, args):
    ch = _ch(args)
    on = bool(args.get("on"))
    scope.scpi("SEL:CH%d %s" % (ch, "ON" if on else "OFF"))
    return {"ch": ch, "on": on}


def act_vscale(scope, args):
    ch, d = _ch(args), _dir(args)
    q = "CH%d:SCA?" % ch
    cur = split_values(scope.scpi(q))[0]
    v = _step_scale(scope, q, "CH%d:SCA %%s" % ch, cur, d, VSCALE_RANGE[0], VSCALE_RANGE[1], VSCALE_MANT)
    return {"ch": ch, "scale": v}


def act_vpos(scope, args):
    ch = _ch(args)
    if args.get("zero"):
        new = 0.0
    else:
        cur = to_float(split_values(scope.scpi("CH%d:POS?" % ch))[0]) or 0.0
        new = clamp(round((cur + _dir(args) * VPOS_STEP) * 100) / 100, -VPOS_LIMIT, VPOS_LIMIT)
    scope.scpi("CH%d:POS %s" % (ch, _num(new)))
    return {"ch": ch, "position": new}


def act_hscale(scope, args):
    d = _dir(args)
    q = "HOR:MAI:SCA?"
    cur = split_values(scope.scpi(q))[0]
    v = _step_scale(scope, q, "HOR:MAI:SCA %s", cur, d, HSCALE_RANGE[0], HSCALE_RANGE[1], HSCALE_MANT)
    return {"scale": v}


def act_hpos(scope, args):
    """延遲開：HOR:DEL:TIME ±1 div；延遲關：HOR:TRIG:POS ±10 %（0–100）。zero＝歸位。"""
    vals = split_values(scope.scpi("HOR:DEL:STATE?;TIME?;:HOR:MAI:SCA?;:HOR:TRIG:POS?"))
    delay_on = to_bool(vals[0]) if vals else False
    if delay_on:
        if args.get("zero"):
            new = 0.0
        else:
            cur = to_float(vals[1]) or 0.0
            scale = to_float(vals[2]) or 1e-3
            new = cur + _dir(args) * scale
        scope.scpi("HOR:DEL:TIME %s" % _num(new))
        return {"delay": True, "time": new}
    if args.get("zero"):
        new = 50.0
    else:
        cur = to_float(vals[3]) if len(vals) > 3 else 50.0
        new = clamp((cur if cur is not None else 50.0) + _dir(args) * TRIGPOS_STEP, 0.0, 100.0)
    scope.scpi("HOR:TRIG:POS %s" % _num(new))
    return {"delay": False, "trigpos": new}


def act_hdelay(scope, args):
    on = bool(args.get("on"))
    scope.scpi("HOR:DEL:STATE %s" % ("ON" if on else "OFF"))
    return {"delay": on}


def act_trig_level(scope, args):
    if args.get("fifty"):
        scope.scpi("TRIG:A SETLEV")
        return {"level": "50%"}
    d = _dir(args)
    vals = split_values(scope.scpi("TRIG:A:LEV?;EDGE:SOU?"))
    cur = to_float(vals[0]) or 0.0
    src = vals[1].upper() if len(vals) > 1 else ""
    step = 0.1
    if src.startswith("CH") and src[2:].isdigit():
        sc = to_float(split_values(scope.scpi("%s:SCA?" % src))[0])
        if sc:
            step = sc * 0.2   # 0.2 div
    new = cur + d * step
    scope.scpi("TRIG:A:LEV %s" % _num(new))
    return {"level": new}


def act_trig_slope(scope, args):
    v = _choice(args, "slope", TRIG_SLOPES)
    scope.scpi("TRIG:A:EDGE:SLO %s" % v)
    return {"slope": v}


def act_trig_source(scope, args):
    v = _choice(args, "source", TRIG_SOURCES)
    scope.scpi("TRIG:A:EDGE:SOU %s" % v)
    return {"source": v}


def act_trig_mode(scope, args):
    v = _choice(args, "mode", TRIG_MODES)
    scope.scpi("TRIG:A:MOD %s" % v)
    return {"mode": v}


def act_runstop(scope, args):
    running = to_bool(split_values(scope.scpi("ACQ:STATE?"))[0])
    if running:
        scope.scpi("ACQ:STATE STOP")
    else:
        scope.scpi("ACQ:STOPA RUNST;:ACQ:STATE RUN")
    return {"running": not running}


def act_single(scope, args):
    scope.scpi("ACQ:STOPA SEQ;:ACQ:STATE RUN")
    return {"single": True}


def act_autoset(scope, args):
    scope.scpi("AUTOS EXEC")
    return {"autoset": True}


ACTIONS = {
    "ch_set": act_ch_set,
    "vscale": act_vscale,
    "vpos": act_vpos,
    "hscale": act_hscale,
    "hpos": act_hpos,
    "hdelay": act_hdelay,
    "trig_level": act_trig_level,
    "trig_slope": act_trig_slope,
    "trig_source": act_trig_source,
    "trig_mode": act_trig_mode,
    "runstop": act_runstop,
    "single": act_single,
    "autoset": act_autoset,
}


def run_action(scope, name, args=None):
    fn = ACTIONS.get(name)
    if fn is None:
        raise ActionError("不認得的動作：%s" % name)
    return fn(scope, args or {})


# ---------- 狀態 ----------
def _meas(v):
    f = to_float(v)
    if f is None or abs(f) >= INVALID:
        return None
    return f


def read_status(scope):
    r = [split_values(scope.scpi(q)) for q in STATUS_QUERIES]
    sel, vert, hor, trig, meas = r

    def get(lst, i, default=""):
        return lst[i] if i < len(lst) else default

    channels = []
    for i, ch in enumerate(CHANNELS):
        channels.append({
            "ch": ch,
            "on": to_bool(get(sel, i)),
            "scale": to_float(get(vert, 2 * i)),
            "position": to_float(get(vert, 2 * i + 1)),
        })
    measurements = []
    for i, slot in enumerate(MEAS_SLOTS):
        measurements.append({
            "slot": slot,
            "value": _meas(get(meas, 2 * i)),
            "type": get(meas, 2 * i + 1).upper(),
        })
    return {
        "channels": channels,
        "horizontal": {
            "scale": to_float(get(hor, 0)),
            "delay": to_bool(get(hor, 1)),
            "delay_time": to_float(get(hor, 2)),
            "trigpos": to_float(get(hor, 3)),
        },
        "trigger": {
            "mode": get(trig, 0).upper(),
            "level": to_float(get(trig, 1)),
            "source": get(trig, 2).upper(),
            "slope": get(trig, 3).upper(),
        },
        "acquire": {
            "running": to_bool(get(trig, 4)),
            "stopafter": get(trig, 5).upper(),
        },
        "measurements": measurements,
    }
