<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md and ./COMPONENT_MAP.md.
     Do NOT write planning content into this file. -->

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# tds3034b-web — TDS 3034B 桌面控制網頁

取代示波器內建已失效的 Java e*Scope 控制頁：左邊即時畫面（約每秒一張），右邊仿實機面板按鍵，按一下送對應 SCPI。

- 只用 Python 3.7+ 標準庫，不需 `pip install`、不需 Homebrew。
- 示波器只開 HTTP 80：截圖 `GET /Image.png`、指令 `POST /Comm.html`（VXI-11、4000/5025 皆關）。
- 對示波器的請求一律排隊，一次只送一個；逾時與錯誤顯示在頁面上方紅條。
- 目前只做桌面版版面（寬 ≥ 1180 px），手機版未做。

## 功能

| 區塊 | 內容 |
|---|---|
| 畫面 | `Image.png` 代理，上一張回來後約 1 秒抓下一張；可關「自動更新」 |
| 量測 | `MEASU:MEAS1–4` 的值與類型（無效值 `9.9E37` 顯示 —） |
| 擷取 | Run/Stop、Single（`ACQ:STOPA SEQ`）、Autoset（`AUTOS EXEC`） |
| 垂直 | CH1–CH4 開關、V/div ▲▼（1-2-5）、位置 ▲▼（0.5 div）、歸零 |
| 水平 | 時基 ◀▶、位置（延遲開：±1 div 延遲時間；延遲關：觸發點 ±10 %）、延遲開關 |
| 觸發 | 準位 ▲▼（0.2 div）、50 %、斜率 上升/下降、信號源 CH1–4/LINE、模式 Auto/Normal |
| SCPI | 任意指令輸入框（≤ 127 字元，韌體上限），回覆顯示在下方紀錄 |

## 在區網 Mac 上執行

```sh
cd AndyToolBox/tds3034b-web
python3 --version          # 需 ≥ 3.7；macOS 內建 /usr/bin/python3 或 MacPorts 的 python3.x 皆可
python3 tds_web.py         # 預設示波器 192.168.50.134、網頁 http://127.0.0.1:8034/
```

瀏覽器開 `http://127.0.0.1:8034/`。

常用參數：

```sh
python3 tds_web.py --scope 192.168.50.134 --port 8034 --timeout 8
python3 tds_web.py --bind 0.0.0.0          # 給區網其他電腦開（http://<Mac IP>:8034/）
TDS_HOST=192.168.50.134 python3 tds_web.py # 也可用環境變數指定示波器 IP
```

- Intel Mac 用 MacPorts：若 `python3` 指令不存在，用已裝的 `python3.x`（例 `python3.12 tds_web.py`）。
- 停止：終端機 `Ctrl+C`。

## 沒有示波器時試介面（假示波器）

```sh
python3 tests/mock_scope.py 8099 &
python3 tds_web.py --scope 127.0.0.1 --scope-port 8099
```

## 測試（離線，不接實機）

```sh
python3 -m unittest discover -s tests -v
```

測試只對 `tests/mock_scope.py` 假示波器跑（模仿 100 Continue、高報 Content-Length、送完斷線、`<TEXTAREA>` 回覆、SCPI 相對路徑），不代表實機行為。

## 接實機時的檢查

1. 畫面每秒更新、無紅條。
2. `*IDN?` 回 `TEKTRONIX,TDS 3034B,...`。
3. 量測 4 格與機台螢幕一致。
4. V/div、時基 ▲▼ 各按幾下，值有跟著變且不卡在同一格（時基假設 1-2-4 序列，實機不同時會自動跳過被修正的值）。
5. 設定類按鍵（Run/Stop、斜率、模式）後狀態列跟著變；若設定後讀回仍是舊值，記下指令與回覆。

## 檔案

| 檔案 | 用途 |
|---|---|
| `tds_web.py` | 網頁伺服器與 API（入口） |
| `scope.py` | 示波器 HTTP 用戶端（raw socket、排隊、逾時） |
| `panel.py` | 面板動作 → SCPI、狀態讀取 |
| `static/` | 網頁（HTML/CSS/JS） |
| `tests/` | 假示波器與單元測試 |
