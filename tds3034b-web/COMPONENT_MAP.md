# COMPONENT_MAP.md — tds3034b-web 不衰減知識庫

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

層級: L1+L2（L1＝〈六十秒進入狀況〉＋〈專案根本法〉；L2＝〈專案環境〉；規則見 AGENTS.md §0）

## 0. 六十秒進入狀況

- **定位**：Tektronix TDS 3034B 桌面控制網頁；取代失效 Java e*Scope；左截圖、右仿面板按鍵送 SCPI。
- **執行**：`python3 tds_web.py`（預設示波器 `192.168.50.134`、網頁 `127.0.0.1:8034`）。
- **測試**：`python3 -m unittest discover -s tests -v`（離線，對 `tests/mock_scope.py`）。
- **依賴**：Python ≥ 3.7 標準庫；無外部套件。
- **實機資料來源**：`Development_Learning_Notes/Xiushui_Home_Network_Topology/TDS-3034B/TDS-3034B.md`。

## 專案根本法（L1；僅 `[plan]` 可刪改）

<!-- LOCKED:START -->

### 最終目標

- 區網桌面瀏覽器即時看畫面＋遙控 TDS 3034B 常用面板功能。

### 長期目標

- （待 user 定案；手機版 user 2026-12-24「手机先不用了，先做桌面版就好了。」暫緩）

### 中期目標

- [ ] 實機區網首測（README〈接實機時的檢查〉）

### 系統架構

- 瀏覽器 → 本機 `tds_web.py`（API＋靜態頁）→ `scope.py`（raw socket HTTP，單一 lock 序列化）→ 示波器 HTTP 80。
- `panel.py`：動作名 → SCPI；步進類＝讀→算→設→讀回，被 coerce 回原值則試下一格（最多 4 格）。

### 核心決策與否決

1. **只用標準庫**（不用 Flask）：Mac 無 Homebrew（Intel Mac 走 MacPorts），免 pip。
2. **raw socket 不用 http.client**：韌體先送 100 Continue、高報 Content-Length、送完斷線 → http.client 報 IncompleteRead。
3. **請求單一 lock 序列化**：示波器 HTTP server 單工，避免截圖與 SCPI 交錯。
4. **API 只收 `application/json`**：跨站網頁需 CORS preflight，本服務不回應 → 擋 CSRF 亂送指令；預設綁 `127.0.0.1`。
5. **只做桌面版**：user 2026-12-24 語音「手机先不用了，先做桌面版就好了。」

### 本專案例外條款

- （無）

### 本專案相關職人主題

- （無）
<!-- LOCKED:END -->

## 專案環境（L2；隨時更新）

### 子檔指路表

| 子檔 path | 觸發情境 |
|-|-|
| （無） | |

### 結構

```
tds3034b-web/
├── tds_web.py      ← 入口；ThreadingHTTPServer；GET / /static/* /api/screen.png /api/status /api/info；POST /api/scpi /api/action
├── scope.py        ← ScopeClient（screenshot/scpi/query_values）、parse_http_response、extract_textarea、split_values
├── panel.py        ← ACTIONS 表、STATUS_QUERIES（5 行）、read_status
├── static/         ← index.html、style.css、app.js（截圖與狀態輪詢：上一個回來後再等 1 s／1.5 s）
└── tests/          ← mock_scope.py（假示波器，可獨立執行）、test_tds_web.py
```

### 契約

- 示波器：`GET /Image.png`（640×480 PNG）；`POST /Comm.html` body `COMMAND=<scpi>\r\ngpibsend=Send\r\n`、`Content-Type: text/plain`，回覆在 `<TEXTAREA>`（html unescape）。
- SCPI 單行 ≤ 127 字元（韌體上限）；`check_command` 擋超長、換行、非 ASCII。
- 狀態 5 行查詢見 `panel.STATUS_QUERIES`；回值無 header 為預設，有 header 也剝除（`split_values`）。
- 量測無效值 `9.9E37` → `None`。
- API 錯誤：參數錯 400、示波器錯 502，皆 `{"ok":false,"error":"繁中訊息"}`。

### 環境隱性條件與地雷

1. 示波器 VXI-11（1008/1005）與 4000/5025 於 2026-12-24 皆關；只剩 HTTP 80。
2. `HOR:MAIN:POS?` 實機回空字串 → 水平位置改用 `HOR:DEL:TIME`（延遲開）或 `HOR:TRIG:POS`（延遲關）。
3. 時基序列 1-2-4、垂直 1-2-5（2026-12-24 實機確認）；步進讀回機制容錯。
4. TDS3034B 四通道機無 EXT 觸發輸入 → 信號源只給 CH1–4／LINE（未實機確認）。
5. 設定類指令的 TEXTAREA 是否殘留前一次查詢回覆：未實機確認（程式忽略設定類回覆）。
6. 改時基（`HOR:MAI:SCA`）會連動 MATH FFT `MATH:HOR:SCA`/`POS`，時基改回不還原（2026-12-24 實機：2.5E3→2.5E2）；測試前存 `SET?`、測後逐項比對還原。
7. 量測 `TYP?` 回短形式（例 `FREQ`、`PK2`、`HIGH`）；前端單位表以前 3 字比對。

### 驗證台帳

| 日期 | 項目 | 環境/方法 | 結果 |
|---|---|---|---|
| 2026-12-24 | 27 項單元測試（解析、逾時、序列化、各動作、API） | 雲端 Linux Python 3.13，對 mock_scope | 全過；**未接實機** |
| 2026-12-24 | 實機首測（README 檢查 1–5） | 區網 Mac Python 3.9.6 → 192.168.50.134 FV:v3.41；curl API＋headless Chrome 截頁 | 全過；截圖約 1.7 s、status 約 1.4 s；修頻率單位 bug |
| 2026-12-24 | 後端＋假示波器實跑 | `curl /api/status`、`/api/screen.png`、`/api/action runstop` | 200；網頁未經瀏覽器實看 |
