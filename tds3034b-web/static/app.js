// TDS 3034B 桌面控制面板前端。請求全部走本機後端，由後端排隊一次一個送示波器。
"use strict";
const $ = (id) => document.getElementById(id);
const SCREEN_GAP_MS = 1000;   // 截圖約每秒一張（上一張回來後再等 1 秒）
const STATUS_GAP_MS = 1500;
let lastStatus = null;
let pending = 0;

function fmtEng(v, unit) {
  if (v === null || v === undefined || isNaN(v)) return "—";
  const a = Math.abs(v);
  const units = [[1e-9, "n"], [1e-6, "µ"], [1e-3, "m"], [1, ""], [1e3, "k"], [1e6, "M"]];
  let p = [1, ""];
  for (const u of units) if (a >= u[0] * 0.9999) p = u;
  if (a === 0) p = [1, ""];
  let n = v / p[0];
  const s = Math.abs(n) >= 100 ? n.toFixed(1) : Math.abs(n) >= 10 ? n.toFixed(2) : n.toFixed(3);
  return s + " " + p[1] + unit;
}

// key＝TYP? 回值前 3 字（實機回 FREQ／PERI／FALL 等，比對時取 slice(0, 3)）
const MEAS_UNITS = { FRE: "Hz", PER: "s", RIS: "s", FAL: "s", PWI: "s", NWI: "s", DEL: "s",
  PDU: "%", NDU: "%", POV: "%", NOV: "%", BUR: "s", PHA: "°" };

function showError(msg) {
  const e = $("error");
  if (!msg) { e.hidden = true; return; }
  e.textContent = new Date().toLocaleTimeString() + "  " + msg;
  e.hidden = false;
}

function setBusy(delta) {
  pending += delta;
  $("busy").hidden = pending <= 0;
}

async function api(method, path, body) {
  setBusy(1);
  try {
    const opt = { method, headers: {} };
    if (body !== undefined) { opt.headers["Content-Type"] = "application/json"; opt.body = JSON.stringify(body); }
    const r = await fetch(path, opt);
    const data = await r.json().catch(() => ({ ok: false, error: "後端回應不是 JSON（HTTP " + r.status + "）" }));
    if (!data.ok) throw new Error(data.error || ("HTTP " + r.status));
    return data;
  } finally { setBusy(-1); }
}

function log(line) {
  const pre = $("scpiLog");
  pre.textContent += line + "\n";
  pre.scrollTop = pre.scrollHeight;
}

// ---------- 截圖 ----------
let lastUrl = null;
async function refreshScreen() {
  try {
    const r = await fetch("/api/screen.png?t=" + Date.now(), { cache: "no-store" });
    if (!r.ok) {
      const d = await r.json().catch(() => ({}));
      throw new Error(d.error || ("截圖 HTTP " + r.status));
    }
    const url = URL.createObjectURL(await r.blob());
    $("screen").src = url;
    if (lastUrl) URL.revokeObjectURL(lastUrl);
    lastUrl = url;
    $("screenMsg").hidden = true;
    $("screenTime").textContent = "畫面更新於 " + new Date().toLocaleTimeString();
  } catch (e) {
    $("screenMsg").textContent = "截圖失敗：" + e.message;
    $("screenMsg").hidden = false;
  }
}

// ---------- 狀態 ----------
function buildChannels() {
  const box = $("channels");
  for (let ch = 1; ch <= 4; ch++) {
    const d = document.createElement("div");
    d.className = "ch ch" + ch;
    d.innerHTML =
      `<div class="row knob"><button class="chbtn" id="ch${ch}btn" data-ch="${ch}">CH${ch}</button>` +
      `<span class="lbl">V/div</span>` +
      `<button data-act="vscale" data-ch="${ch}" data-dir="-1" title="變小">▼</button>` +
      `<span class="val" id="ch${ch}scale">—</span>` +
      `<button data-act="vscale" data-ch="${ch}" data-dir="1" title="變大">▲</button></div>` +
      `<div class="row knob"><span style="width:58px"></span><span class="lbl">位置</span>` +
      `<button data-act="vpos" data-ch="${ch}" data-dir="-1">▼</button>` +
      `<span class="val" id="ch${ch}pos">—</span>` +
      `<button data-act="vpos" data-ch="${ch}" data-dir="1">▲</button>` +
      `<button data-act="vpos" data-ch="${ch}" data-zero="1" class="small">歸零</button></div>`;
    box.appendChild(d);
  }
  box.addEventListener("click", (ev) => {
    const b = ev.target.closest(".chbtn");
    if (!b) return;
    const ch = +b.dataset.ch;
    const on = !(lastStatus && lastStatus.channels[ch - 1].on);
    doAction("ch_set", { ch, on });
  });
}

function render(s) {
  lastStatus = s;
  for (const c of s.channels) {
    $("ch" + c.ch + "btn").classList.toggle("on", c.on);
    $("ch" + c.ch + "scale").textContent = fmtEng(c.scale, "V");
    $("ch" + c.ch + "pos").textContent = c.position === null ? "—" : c.position.toFixed(2) + " div";
  }
  const h = s.horizontal;
  $("hScale").textContent = fmtEng(h.scale, "s");
  $("hDelay").checked = h.delay;
  $("hPos").textContent = h.delay ? fmtEng(h.delay_time, "s") : (h.trigpos === null ? "—" : h.trigpos.toFixed(0) + " %");
  const t = s.trigger;
  $("tLevel").textContent = fmtEng(t.level, "V");
  if (document.activeElement !== $("tSource")) $("tSource").value = t.source.replace(/^CH(\d).*/, "CH$1");
  document.querySelectorAll('[data-act="trig_slope"]').forEach(b => b.classList.toggle("on", t.slope.startsWith(b.dataset.slope)));
  document.querySelectorAll('[data-act="trig_mode"]').forEach(b => b.classList.toggle("on", t.mode.startsWith(b.dataset.mode)));
  const rs = $("runstop");
  rs.classList.toggle("running", s.acquire.running);
  rs.classList.toggle("stopped", !s.acquire.running);
  $("acqState").textContent = (s.acquire.running ? "擷取中（Run）" : "已停止（Stop）") +
    (s.acquire.stopafter.startsWith("SEQ") ? "・單次" : "");
  const m = $("meas");
  m.innerHTML = "";
  for (const x of s.measurements) {
    const d = document.createElement("div");
    d.innerHTML = `<div class="t">MEAS${x.slot} ${x.type || ""}</div><div class="v">${fmtEng(x.value, MEAS_UNITS[x.type.slice(0, 3)] || "V")}</div>`;
    m.appendChild(d);
  }
}

async function refreshStatus() {
  try {
    const d = await api("GET", "/api/status");
    render(d.status);
    showError(null);
  } catch (e) { showError("讀狀態失敗：" + e.message); }
}

// ---------- 動作 ----------
async function doAction(name, args) {
  try {
    await api("POST", "/api/action", { name, args: args || {} });
    log("> " + name + " " + JSON.stringify(args || {}));
    showError(null);
  } catch (e) {
    log("! " + name + "：" + e.message);
    showError(name + " 失敗：" + e.message);
  }
  refreshStatus();
  refreshScreen();
}

document.querySelector(".panel").addEventListener("click", (ev) => {
  const b = ev.target.closest("button[data-act]");
  if (!b) return;
  const ds = b.dataset, args = {};
  if (ds.ch) args.ch = +ds.ch;
  if (ds.dir) args.dir = +ds.dir;
  if (ds.zero) args.zero = true;
  if (ds.fifty) args.fifty = true;
  if (ds.slope) args.slope = ds.slope;
  if (ds.mode) args.mode = ds.mode;
  doAction(ds.act, args);
});
$("tSource").addEventListener("change", (e) => doAction("trig_source", { source: e.target.value }));
$("hDelay").addEventListener("change", (e) => doAction("hdelay", { on: e.target.checked }));

$("scpiForm").addEventListener("submit", async (ev) => {
  ev.preventDefault();
  const cmd = $("scpiInput").value.trim();
  if (!cmd) return;
  log("> " + cmd);
  try {
    const d = await api("POST", "/api/scpi", { cmd });
    log(d.reply === "" ? "（無回覆）" : d.reply);
    showError(null);
  } catch (e) {
    log("! " + e.message);
    showError("SCPI 失敗：" + e.message);
  }
  refreshStatus();
});

// ---------- 迴圈 ----------
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
async function loop(fn, gap) {
  for (;;) {
    if ($("autoRefresh").checked && !document.hidden) await fn();
    await sleep(gap);
  }
}

(async function init() {
  buildChannels();
  try {
    const i = await api("GET", "/api/info");
    $("scopeAddr").textContent = "示波器 " + i.scope;
  } catch (e) { showError(e.message); }
  loop(refreshScreen, SCREEN_GAP_MS);
  loop(refreshStatus, STATUS_GAP_MS);
})();
