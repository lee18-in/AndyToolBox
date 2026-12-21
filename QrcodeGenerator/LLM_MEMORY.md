# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

層級: L3 工作記憶（規則見 AGENTS.md）

## A. 目前狀態(每次交接必更新)

- 目前階段: maintain（user 2026-12-21 一次授權：v22 遷移完成後切回原階段）
- 最後更新: 2026-12-21 12:11 / 當時階段: maintain
- 交接基準 commit: 0e6ff4e [build] AndyToolBox v22 記憶搬移完切回 build（4 個 WF）
- 進行中任務: 測試現有功能，邊用邊測發現並修復 bug
- 阻塞點: 12-21 12:11 `COMPONENT_MAP.md` `#職人候選`→指路 CR-GIT-001（母倉 crafts 收錄）。本次改動需要審閱：`git diff efa56ba..HEAD -- COMPONENT_MAP.md LLM_MEMORY.md`；等待 new session 審閱；無（舊版控已清零；整併已於 2026-12-03 14:44 審結）

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B1. 架構決策草稿(定案後移至 COMPONENT_MAP.md L1)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|

### B2. 短期目標(本週)

- [ ] 我幫妳測試應用功能，發現並記錄 bug

<!-- 中／長期目標屬 L1，見同 dir COMPONENT_MAP.md〈專案根本法〉 -->

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

### 2026-12-21 10:35 [maintain] Antigravity

- 完成了什麼: new session 審閱 v22 遷移（`c81879f..HEAD`）：Pass（內容零遺失、L1/L2 分層、B1、指路、目標標題、規則合規）；覆蓋交接基準。
- 驗證方式: `git diff c81879f..HEAD` 逐段比對、`workflow_check.py` 0 FAIL。
- 下一個 agent 該做什麼: 無
- 地雷警告: 接手自檢原 core.hooksPath 空，已設 scripts/hooks 並 chmod +x；僅本地提交未 push。

### 2026-12-21 09:57 [plan] Claude Code (Opus 5.5) 雲端

- 完成了什麼: user 12-21 授權 v22 遷移；依 D42 整份覆蓋 Online v21→v22（舊版留存 Git hash `a159635`）；補配套 0 檔；無待審已覆蓋交接基準為 `c81879f`。
- 驗證方式: ①③ finalize 已驗；②完成（§1 結構 CI 契約、§2 地雷台帳→L2；無決策段；六十秒留首）；④完成（已核§2 地雷 3 條：1 .gitignore 引號語法不生效 標 #職人候選；2 *.spec 本專案；3 hoo…）；AGENTS.md 與 bundled v22 逐 byte 一致（16,234 B）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff c81879f..HEAD -- QrcodeGenerator` 核對 Online v22 條文一致且 A 區進行中任務未改寫。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 禁自審；未經 user 明示不 push；配套警告 無；hooksPath 保留。

### 2026-12-03 14:44 [maintain] Claude Code

- 完成了什麼: 倉根 new session 審初始整併 `e97566f` **通過**（含本 dir 搬遷、`COMPONENT_MAP.md` 與 CI 移轉；詳倉根同時筆），移出〈阻塞點〉，覆寫基準 `4c0fb7b`。
- 驗證方式: 同倉根（`py_compile`、workflow YAML 解析、引用檔存在）。
- 下一個 agent 該做什麼: 無。
- 地雷警告: 無。

### 2026-11-30 15:37 [maintain] Claude Code (Opus 5.5)

- 完成了什麼: user 選 `2A` 簽結 A 類（純 Online 升版、`pre-commit` 同步、升版日誌清理），記**使用者已審閱結案**，自〈阻塞點〉移除對應 1 項；B／C 類未簽結，守原交接基準（僅改本檔免審）。
- 驗證方式: 全倉 35 份 `AGENTS.md` 與 8 份 `pre-commit` 和母倉 `cmp` 一致；未跑 test（未動 code）。
- 下一個 agent 該做什麼: 由 new session 審閱〈阻塞點〉所列待審項。
- 地雷警告: 無。

### 2026-11-24 16:07 [maintain] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 拍板 `1B 2B 3A` 整併入 `AndyToolBox/QrcodeGenerator/` 並清零舊 `.git` 歷史；移出重複 `scripts/hooks/` 與 `.gitattributes`（統一歸根目錄）；原 `.github/workflows/package.yml` 上移改為 `../.github/workflows/qrcode-package.yml`（tag 改 `qrcode-v*`、增 `workflow_dispatch` 與 `refs/tags/qrcode-v` guard、補 `working-directory: QrcodeGenerator`）；同步更新 `COMPONENT_MAP.md`。為何改：5 工具整併並避免 monorepo tag 衝突。
- 驗證方式: `ruby YAML.load_file` 過；`QrcodeGenerator.py`/`assets/qrcodegenerator.png`/`requirements.txt`/`.gitignore` 完整；整檔 `<16 KB`、C 區 `<10 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對 `../.github/workflows/qrcode-package.yml` 路徑與 `qrcode-v*` guard 及 `COMPONENT_MAP.md` 同步。等待 new session（或 `/clear`）審閱。
- 地雷警告: 舊 commit hash 已失效，首次審結請覆蓋新倉基準；本 context 禁自審。

### 2026-11-24 14:07 [maintain] 使用工具: Antigravity (Gemini 4 Neon)

- 完成了什麼: 依使用者「12全區佈署」指示將本目錄 `AGENTS.md` 自 Online v13 整份覆蓋升級至 v14（無模板外自訂規則；覆蓋前 hash `ce7601a`）；併合遠端 `cdc83e4` 補建之 `COMPONENT_MAP.md`／`ARCHIVE.md` 與 09-12 審結紀錄，保留遠端基準 `ee26633` 並將 11-23 待審下壓入〈阻塞點〉。為何改：全 12 倉同步 Online v14 憲法。
- 驗證方式: `head -n 2 AGENTS.md` 為 `Playbook-Version: 14` 與 `Playbook-Variant: online`，全文 `10,191 B`/89 行與 `Andy_AI_AGENT_WorkFlow/AGENTS.md` 逐位元組一致。
- 下一個 agent 該做什麼: 本次改動需要審閱：對照 Online v14 模板確認條文一致且 A 區進行中任務未遭改寫、`COMPONENT_MAP.md` 萃取與舊日誌壓縮無遺失。等待 `new session`（或 `/clear` 清空 `context`，建議換模型）審閱。
- 地雷警告: 未 push；依 §2.1 本 `context` 禁自審。

### 2026-11-23 17:00 [maintain] 使用工具: Antigravity

- 完成了什麼: ①依 §2.1 獨立審結 `2026-09-12`（`48d6b16`/`384646a`）通過：`venv*/` 僅配目錄、無 tracked `.spec`、`README.md` 無殘留 `bin/` 連結、Releases 與 `package.yml` 完整、`filter-repo` 已瘦身，清阻塞點並覆蓋基準 `ee26633`；②依 2A 建 `COMPONENT_MAP.md`、依 §0 移 07-05～09-12 10:46 五筆至 `ARCHIVE.md` 並壓入 D 區；③啟用 `core.hooksPath`。為何改：補三檔並防日誌超 10 KB。
- 驗證方式: `hooksPath=scripts/hooks`；`git check-ignore -v venv/ .venv2/ build/ dist/ foo.spec bin/test.AppImage bin/test.exe` 全命中；對讀 `README.md`／`package.yml`；`python3` 驗本筆 `<1200 B`、C 區 `<10 KB`、`COMPONENT_MAP <16 KB`。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對新建 `COMPONENT_MAP.md` 與 `ARCHIVE.md` 無遺漏不衰減事實與原文。等待 `new session` 審閱。
- 地雷警告: 接手自檢原 `core.hooksPath` 空，已設 `scripts/hooks` 並 `chmod +x`；僅本地提交未 `push`。

### 2026-11-18 19:39 [maintain] 使用工具: Antigravity

- 完成了什麼: 使用者於 2026-11-18 19:39 明示「我看過結案」，依 §2.1 正式簽結 v12／Online v13 憲法升級，自〈阻塞點〉移除（保留既有待決／待審項與原基準）。
- 驗證方式: `git diff --name-only` 僅異動 `LLM_MEMORY.md`；純記憶更新免新審閱；C 區 `< 10 KB`。
- 下一個 agent 該做什麼: 由新 session 審結 2026-09-12 `venv/bin` 移出版控。
- 地雷警告: 無

### 2026-09-12 11:17 [maintain] 使用工具: Claude Opus 5 (Cursor)

- 完成了什麼: 使用者裁示 A1：`git filter-repo` 自歷史徹底移除 `bin/*.AppImage`／`bin/*.exe`／`venv/`。`.git` 65M→180K。gitignore 規則已存在，無需再改。
- 下一個 agent 該做什麼: 本次改動需要審閱: 確認 Releases 流程仍可取得安裝檔。等待新 session 審閱。
- 地雷警告: 未 push；待使用者確認後 force-push（覆寫遠端歷史）。filter-repo 後舊 SHA 全部失效。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

- **2026-07-05 ～ 2026-09-12 10:46（5 筆完整日誌已搬入 [ARCHIVE.md](ARCHIVE.md)）**：完成 Playbook 導入與 v9 升級、切換 `maintain` 階段、修復 `.gitignore` 引號失效（改 `venv*/`/`.venv*/` 與建置產物規則並移出 1,327 檔 `venv/` 與 `bin/`，已於 11-23 審結）。不衰減技術契約見 [COMPONENT_MAP.md](COMPONENT_MAP.md)。

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
