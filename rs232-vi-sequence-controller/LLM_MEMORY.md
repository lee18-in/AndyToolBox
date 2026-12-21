# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

層級: L3 工作記憶（規則見 AGENTS.md）

## A. 目前狀態(每次交接必更新)

- 目前階段: build（user 2026-12-21 一次授權：v22 遷移完成後切回原階段）
- 最後更新: 2026-12-21 13:07 / 當時階段: build
- 交接基準 commit: 0e6ff4e [build] AndyToolBox v22 記憶搬移完切回 build（4 個 WF）
- 進行中任務: 測試中
- 阻塞點: 無（舊版控已清零；整併已於 2026-12-03 14:44 審結）

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B1. 架構決策草稿(定案後移至 COMPONENT_MAP.md L1)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|

### B2. 短期目標(本週)

- [ ] 待 user 選（user 2026-12-21 通話提出）：介面改網頁版。A＝純網頁 Web Serial（限 Chrome／Edge；背景分頁計時不準，緊急停止不可靠）；B＝Python 保留時序與緊急停止，另做本機網頁介面，HTML 與 Python 分開（`CR-WEB-001`）。建議 B。只借做法，不搬外部倉程式碼。

<!-- 中／長期目標屬 L1，見同 dir COMPONENT_MAP.md〈專案根本法〉 -->

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

### 2026-12-21 10:35 [build] Antigravity

- 完成了什麼: new session 審閱 v22 遷移（`bcb65e9..HEAD`）：Pass（內容零遺失、L1/L2 分層、B1、指路、目標標題、規則合規）；覆蓋交接基準。
- 驗證方式: `git diff bcb65e9..HEAD` 逐段比對、`workflow_check.py` 0 FAIL。
- 下一個 agent 該做什麼: 無
- 地雷警告: 接手自檢原 core.hooksPath 空，已設 scripts/hooks 並 chmod +x；僅本地提交未 push。

### 2026-12-21 09:57 [plan] Claude Code (Opus 5.5) 雲端

- 完成了什麼: user 12-21 授權 v22 遷移；依 D42 整份覆蓋 Online v21→v22（舊版留存 Git hash `62e1d9a`）；補配套 0 檔；無待審已覆蓋交接基準為 `bcb65e9`。
- 驗證方式: ①③ finalize 已驗；②完成（§1 結構控制契約、§2 落差地雷→L2；無決策段；六十秒留首）；④不適用（已核§2 2 條：README 檔名落差屬本專案；hooksPath 已屬母倉候選）；AGENTS.md 與 bundled v22 逐 byte 一致（16,234 B）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff bcb65e9..HEAD -- rs232-vi-sequence-controller` 核對 Online v22 條文一致且 A 區進行中任務未改寫。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 禁自審；未經 user 明示不 push；配套警告 無；hooksPath 保留。

### 2026-12-03 14:44 [build] Claude Code

- 完成了什麼: 倉根 new session 審初始整併 `e97566f` **通過**（含本 dir 搬遷、`COMPONENT_MAP.md` 與 CI 移轉；詳倉根同時筆），移出〈阻塞點〉，覆寫基準 `4c0fb7b`。
- 驗證方式: 同倉根（`py_compile`、workflow YAML 解析、引用檔存在）。
- 下一個 agent 該做什麼: 無。
- 地雷警告: 無。

### 2026-11-30 15:37 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 選 `2A` 簽結 A 類（純 Online 升版、`pre-commit` 同步、升版日誌清理），記**使用者已審閱結案**，自〈阻塞點〉移除對應 1 項；B／C 類未簽結，守原交接基準（僅改本檔免審）。
- 驗證方式: 全倉 35 份 `AGENTS.md` 與 8 份 `pre-commit` 和母倉 `cmp` 一致；未跑 test（未動 code）。
- 下一個 agent 該做什麼: 由 new session 審閱〈阻塞點〉所列待審項。
- 地雷警告: 無。

### 2026-11-27 10:11 [maintain] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user「推 全倉 套WF」將本 dir `AGENTS.md` 自 Online v16 整份覆蓋升至 v17（§5 禁假優缺點＋§1 `[build]` PDCA Act 閉環；無模板外自訂規則；覆蓋前 hash `611c967`），並依 §0 壓縮 07-06～11-18 舊升級日誌至〈D〉控 C 區 `<10 KB`；原首筆待審依 §0 下壓入〈阻塞點〉並守原交接基準。為何改：全 8 倉同步 Online v17 憲法（D41）。
- 驗證方式: `head -n 2 AGENTS.md` 為 `Playbook-Version: 17`/`Playbook-Variant: online`，全文 `12,791 B`/93 行與母倉逐 byte 一致；日誌 `<10 KB`、本檔 `<16 KB`、本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 3bd0bf7..HEAD -- rs232-vi-sequence-controller` 核對 Online v17 條文一致且 A 區進行中任務未改寫。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 明示同步後 push；依 §2.1 本 context 禁自審。

### 2026-11-24 16:07 [maintain] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 拍板 `1B 2B` 整併入 `AndyToolBox/rs232-vi-sequence-controller/` 並清零舊 `.git` 歷史；移除子目錄重複 `scripts/hooks/` 與 `.gitattributes`（統一改由上層 `AndyToolBox/` 根目錄管轄），同步更新 `COMPONENT_MAP.md`；原 15:28 v15 已於母倉 15:54 簽結。為何改：5 工具整併為單一 monorepo 並保留獨立三檔交接。
- 驗證方式: `AGENTS.md` Online v15 完整保留；`232.py`/`requirements.txt`/`README.md` 完整；整檔 `<16 KB`、C 區 `<10 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對整併檔案完整與 `COMPONENT_MAP.md` 同步。等待 new session（或 `/clear`）審閱。
- 地雷警告: 舊 commit hash 已失效，首次審結請覆蓋新倉基準；本 context 禁自審。

### 2026-11-23 17:00 [build] 使用工具: Antigravity

- 完成了什麼: 依使用者 2A 補建 `COMPONENT_MAP.md`（遷移舊 E 區、萃取 `232.py` SCPI／50ms 斜坡／緊急停止安全契約與 `README.md` 誤寫 `RS232.py` 檔名落差），啟用本機 `core.hooksPath=scripts/hooks` 並覆蓋基準 `73c92dc`；未改程式碼。為何改：補齊 v13 三檔。
- 驗證方式: `git config --get core.hooksPath`=`scripts/hooks`；對讀 `232.py`、`requirements.txt`、`README.md`；`python3` 驗本筆 `<1200 B`、C 區 `<10 KB`、`COMPONENT_MAP <16 KB`。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對 `COMPONENT_MAP.md` 與 `232.py` 實況一致且未動程式碼。等待 `new session` 審閱。
- 地雷警告: 接手自檢原 `core.hooksPath` 空，已設 `scripts/hooks` 並 `chmod +x`；僅本地提交未 `push`。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

- **2026-07-06～11-18 [maintain]** 歷次 Playbook v2→v13 憲法升級與 hooks/LF 配置（11-18 19:39 user 簽結；均已由後續版本覆蓋，長期脈絡見 `COMPONENT_MAP.md`）。

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
