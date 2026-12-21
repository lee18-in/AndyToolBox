# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

層級: L3 工作記憶（規則見 AGENTS.md）

## A. 目前狀態(每次交接必更新)

- 目前階段: build（user 2026-12-21 一次授權：v22 遷移完成後切回原階段）
- 最後更新: 2026-12-21 12:57 / 當時階段: build
- 交接基準 commit: c67ac7d [build] FibonacciSpiralDotPattern v22 遷移完切回 build
- 進行中任務: 等待新 session/新工具審閱 `package.yml` 與 `.gitignore` 異動（CI 實測已通過，見〈交接日誌〉最上方條目的檢查點 1-5）
- 阻塞點: 無（舊版控已清零；整併已於 2026-12-03 14:44 審結）

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B1. 架構決策草稿(定案後移至 COMPONENT_MAP.md L1)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|

### B2. 短期目標(本週)

- [ 測試是否正常 ]

<!-- 中／長期目標屬 L1，見同 dir COMPONENT_MAP.md〈專案根本法〉 -->

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

### 2026-12-21 12:57 [build] Claude Code (Opus 5.5) 雲端

- 完成了什麼: 補記審結：下方 2026-12-21 09:57 v22 遷移之 `需要審閱` 已由 AGY（Gemini）2026-12-21 審閱 Pass（user 12-21 同意補標）。
- 驗證方式: 對照母倉頻道 12-21 審閱結果與本 WF〈阻塞點〉已清；僅改本檔。
- 下一個 agent 該做什麼: 無
- 地雷警告: 無

### 2026-12-21 09:57 [plan] Claude Code (Opus 5.5) 雲端

- 完成了什麼: user 12-21 授權 v22 遷移；依 D42 整份覆蓋 Online v21→v22（舊版留存 Git hash `62e1d9a`）；補配套 0 檔；無待審已覆蓋交接基準為 `c67ac7d`。
- 驗證方式: ①③ finalize 已驗；②完成（原§2 決策理由（含 user 07-26 tag-only 裁定）→L1 核心決策；§1 結構發版契約、§3 台帳→…）；④不適用（已核§2 地雷：.gitignore、AppImage PIL 依賴、hooks 約束皆本專案或已屬母倉候選）；AGENTS.md 與 bundled v22 逐 byte 一致（16,234 B）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff c67ac7d..HEAD -- PythonCPK` 核對 Online v22 條文一致且 A 區進行中任務未改寫。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 禁自審；未經 user 明示不 push；配套警告 無；hooksPath 保留。

### 2026-12-03 14:44 [build] Claude Code

- 完成了什麼: 倉根 new session 審初始整併 `e97566f` **通過**（含本 dir 搬遷、`COMPONENT_MAP.md` 與 CI 移轉；詳倉根同時筆），移出〈阻塞點〉，覆寫基準 `4c0fb7b`。
- 驗證方式: 同倉根（`py_compile`、workflow YAML 解析、引用檔存在）。
- 下一個 agent 該做什麼: 無。
- 地雷警告: 無。

### 2026-11-24 16:07 [maintain] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 拍板 `1B 2B 3A` 整併入 `AndyToolBox/PythonCPK/` 並清零舊 `.git` 歷史；移出重複 `scripts/hooks/` 與 `.gitattributes`（統一歸根目錄）；原 `.github/workflows/package.yml` 上移改為 `../.github/workflows/pythoncpk-package.yml`（tag 改 `pythoncpk-v*`、補 `working-directory: PythonCPK` 與根相對路徑）；同步更新 `COMPONENT_MAP.md`。為何改：5 工具整併並避免 monorepo `v*` tag 衝突。
- 驗證方式: `ruby YAML.load_file` 過；`app.py`/`DATA.csv`/`requirements.txt`/`.gitignore` 完整；整檔 `<16 KB`、C 區 `<10 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對 `../.github/workflows/pythoncpk-package.yml` 路徑與 `pythoncpk-v*` guard 及 `COMPONENT_MAP.md` 同步。等待 new session（或 `/clear`）審閱。
- 地雷警告: 舊 commit hash 已失效，首次審結請覆蓋新倉基準；本 context 禁自審。

### 2026-11-18 19:39 [maintain] 使用工具: Antigravity

- 完成了什麼: 使用者於 2026-11-18 19:39 明示「我看過結案」，依 §2.1 正式簽結 v12／v13 憲法升級及 §0 記憶整理（`COMPONENT_MAP.md`／`ARCHIVE.md`），自〈阻塞點〉移除（保留既有待決／待審項與原基準）。
- 驗證方式: `git diff --name-only` 僅異動 `LLM_MEMORY.md`；純記憶更新免新審閱；C 區 `< 10 KB`。
- 下一個 agent 該做什麼: 由新 session 審結 2026-07-26 `package.yml` 與 `.gitignore`（`a4aeac2..34cccec`）。
- 地雷警告: 無

### 2026-11-18 16:59 [maintain] 使用工具: Antigravity

- 完成了什麼: 依 AGENTS.md §0 防膨脹維護執行記憶整理：(1) 建立 `COMPONENT_MAP.md`，自〈E〉與 2026-07-26～08-25 舊日誌完整萃取專案結構、發版契約、`.gitignore`／Pillow 地雷與 CI 驗證台帳；(2) 將 2026-08-25～07-06 舊日誌移入 `ARCHIVE.md` 並壓縮入〈D〉（2026-07-26 待審 5 檢查點已寫入〈阻塞點〉）；(3) 2026-11-18 16:01 v13 待審依下壓抄入〈阻塞點〉。為何改：〈交接日誌〉超 10 KB 且補齊三層架構。
- 驗證方式: `python3` 驗 `C. 交接日誌` 降至 2.8 KB（`<10KB`）、`COMPONENT_MAP.md` 2.6 KB（`<16KB`）、本筆 `<1200B`、時間戳嚴格遞減。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對新建 `COMPONENT_MAP.md`（已萃取技術脈絡與 07-26 知識無遺漏）及 `ARCHIVE.md` 完整性（與〈阻塞點〉前次待審可批次審結）。等待 `new session` 審閱。
- 地雷警告: 無

### 2026-11-18 16:01 [maintain] 使用工具: Antigravity

- 完成了什麼: 依使用者指示將本目錄 `AGENTS.md` 自 Online v12 整份覆蓋升級至 v13（無模板外自訂規則；覆蓋前 hash `5cfe749`）。為何改：同步全 12 專案憲法至 v13。
- 驗證方式: `head -n 2 AGENTS.md` 為 `Playbook-Version: 13` 與 `Playbook-Variant: online`，全文與 `Andy_AI_AGENT_WorkFlow/AGENTS.md` 一致。
- 下一個 agent 該做什麼: 本次改動需要審閱：對照 Online v13 模板確認條文一致且 A 區進行中任務未遭改寫；並於〈阻塞點〉續列前次待審。等待 `new session` 審閱。
- 地雷警告: 〈交接日誌〉約 12.0 KB（>10 KB），接續工作須依 §0 壓縮

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

原文保留於 [`ARCHIVE.md`](./ARCHIVE.md)；不衰減知識已萃取至 [`COMPONENT_MAP.md`](./COMPONENT_MAP.md)。

- **2026-08-25 16:04 [maintain]** `AGENTS.md` 升級至 Playbook v9，同步更新 `scripts/hooks/` 與〈交接基準 commit〉欄；舊版 v2 存於 `4462419`。
- **2026-07-26 [build]** `.github/workflows/package.yml` 補齊 `workflow_dispatch`、`upload-artifact@v4` 與 `refs/tags/` guard（CI run `30203433189` 綠燈）；新增 `.gitignore` 8 規則並移除 `.pyc` 追蹤；README 調整為 H3 分段版式；07-26 待審 5 檢查點保留於〈阻塞點〉。
- **2026-07-06 [plan/build]** 導入 Playbook v1→v2 並推送 `7ca4b86..7b6d112`。

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
