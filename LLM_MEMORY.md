# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

層級: L3 工作記憶（規則見 AGENTS.md）

## A. 目前狀態(每次交接必更新)

- 目前階段: maintain（user 2026-12-21 一次授權：v22 遷移完成後切回原階段）
- 最後更新: 2026-12-24 20:03 / 當時階段: maintain
- 交接基準 commit: c7235bb [maintain] 新增 tds3034b-web：TDS 3034B 示波器桌面控制網頁
- 進行中任務: 5 工具整併為 AndyToolBox 已審結（2026-12-03 14:44 new session 通過）。
- 阻塞點: 無

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 已定案)

### B1. 架構決策草稿(定案後移至 COMPONENT_MAP.md L1)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|

### B2. 短期目標(本週)

- [x] 建立 `AndyToolBox` 根層骨架、搬入 5 工具、改寫 3 支 monorepo CI workflow 並推上公開遠端倉
- [ ] 完成初始整併審閱（或 user 簽結）並確認遠端 5 舊倉刪除狀態

<!-- 中／長期目標屬 L1，見同 dir COMPONENT_MAP.md〈專案根本法〉 -->

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

### 2026-12-24 20:03 [maintain] Claude Code (Opus 5.5) 區網 Mac

- 完成了什麼: new session 審根 `d36e831..c7235bb`：Pass（README 表、結構樹指向實存子 dir；無 CI 合理＝僅標準庫不打包）；覆蓋交接基準。修六十秒定位括號不成對（1 字元級）。依 user 指示合併 `claude/project-thread-u2b32q` 入 main 並 push；之後一律直接提交 main。
- 驗證方式: `git diff d36e831..c7235bb` 逐段讀；子 dir 實機測見 `tds3034b-web/LLM_MEMORY.md`。
- 下一個 agent 該做什麼: 本次改動需要審閱：根 COMPONENT_MAP 六十秒定位句括號修正是否語意不變。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 帶待審推 main（user 明示合併並推；push≠審結）。

### 2026-12-24 19:56 [maintain] Claude Code (Opus 5.5) 雲端

- 完成了什麼: 新增子工具 `tds3034b-web/`（自帶三檔，詳見其 LLM_MEMORY）；根 README 表加 1 列、COMPONENT_MAP 結構樹加 1 行＋六十秒定位改 6 工具。為何：user 語音要求 TDS3034B 桌面控制網頁。
- 驗證方式: 子目錄 27 項離線測試 OK；根僅文件改動，未跑其他測試。
- 下一個 agent 該做什麼: 本次改動需要審閱：根 COMPONENT_MAP 結構樹與六十秒措辭；新子目錄未接 CI 是否可。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 接手自檢原 core.hooksPath 空，已設 scripts/hooks 並 chmod +x；推至工作分支 claude/project-thread-u2b32q 開 draft PR，未動 main。

### 2026-12-21 10:35 [maintain] Antigravity

- 完成了什麼: new session 審閱 v22 遷移（`cf23b73..HEAD`）：Pass（內容零遺失、L1/L2 分層、B1、指路、目標標題、規則合規）；覆蓋交接基準。
- 驗證方式: `git diff cf23b73..HEAD` 逐段比對、`workflow_check.py` 0 FAIL。
- 下一個 agent 該做什麼: 無
- 地雷警告: 接手自檢原 core.hooksPath 空，已設 scripts/hooks 並 chmod +x；僅本地提交未 push。

<!-- 規則見 AGENTS.md §0/§2；標題：### YYYY-MM-DD HH:MM [階段] <工具>；欄：完成了什麼/驗證方式/下一個 agent 該做什麼/地雷警告 -->

### 2026-12-21 09:56 [plan] Claude Code (Opus 5.5) 雲端

- 完成了什麼: user 12-21 授權 v22 遷移；依 D42 整份覆蓋 Online v21→v22（舊版留存 Git hash `a159635`）；補配套 0 檔；無待審已覆蓋交接基準為 `cf23b73`。
- 驗證方式: ①③ finalize 已驗；②完成（原§2 決策與否決→L1 核心決策；§1 結構子專案契約、§3 地雷、§4 台帳→L2；六十秒留首）；④不適用（已核§3 地雷 3 條：*.spec 規則屬本倉；hooksPath、編碼聲明已屬母倉 #職人候選，不重複標）；AGENTS.md 與 bundled v22 逐 byte 一致（16,234 B）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff cf23b73..HEAD` 核對 Online v22 條文一致且 A 區進行中任務未改寫。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 禁自審；未經 user 明示不 push；配套警告 無；hooksPath 保留。

### 2026-12-17 11:04 [maintain] Claude Code (Opus 5.5)

- 完成了什麼: 自母倉 `Andy_AI_AGENT_WorkFlow` 同步模板 6 雙 hook 至 `hook-rev: 1`（D52 五檢：日誌時間、鎖定區保護、md 相對連結、韓文、已刪字串殘留；缺 perl 自動略過）；`AGENTS.md` 未變（仍 v21）。經 `workflow_upgrade.py --apply`。
- 驗證方式: 本倉 hook 與母倉 `cmp` byte 一致；母倉 `run_tests.py` 5/5 PASS（hooks 87）。使用者已審閱結案（母倉 user 2026-12-17 11:03「我看過 直接部屬」）。
- 下一個 agent 該做什麼: 無。若 D52 誤擋：修內容或改走 `[plan]`，禁 `--no-verify`；誤報回報母倉（D52 步驟⑤試行 2 週統計）。
- 地雷警告: 新 hook 依賴 perl（macOS/Git for Windows 內建）。

### 2026-12-03 14:44 [maintain] Claude Code

- 完成了什麼: new session 審〈阻塞點〉初始整併 `e97566f`**通過**（含 5 子 dir 同筆）：3 支 workflow 於根 `.github/workflows/`，前綴 tag 不撞，`working-directory`/`hashFiles`/`path`/`files` 皆指實存檔；`.gitignore` 未擋 `VoltMatch.spec`；根＋5 子 dir 三檔齊全，子 dir `COMPONENT_MAP.md` 指令與 `requirements.txt`、import 一致。移出〈阻塞點〉，覆寫基準 `4c0fb7b`。
- 驗證方式: 全 `.py` `py_compile` 過；3 支 workflow `yaml.safe_load` 過；`git ls-files -ci` 空。未實跑 CI。
- 下一個 agent 該做什麼: 無。
- 地雷警告: 本 session 設 `core.hooksPath=scripts/hooks`（原空）並 `chmod +x`。

### 2026-11-30 15:37 [maintain] Claude Code (Opus 5.5)

- 完成了什麼: user 選 `2A` 簽結 A 類（純 Online 升版、`pre-commit` 同步、升版日誌清理），記**使用者已審閱結案**，自〈阻塞點〉移除對應 1 項；B／C 類未簽結，守原交接基準（僅改本檔免審）。
- 驗證方式: 全倉 35 份 `AGENTS.md` 與 8 份 `pre-commit` 和母倉 `cmp` 一致；未跑 test（未動 code）。
- 下一個 agent 該做什麼: 由 new session 審閱〈阻塞點〉所列待審項。
- 地雷警告: 無。

### 2026-11-27 21:45 [maintain] Antigravity (Gemini 4 Hydrogen)

- 完成了什麼: 依 user `1A` 全同步指示從母倉 `Andy_AI_AGENT_WorkFlow`（`36e5a6a`）同步修復 macOS Bash 3.2.57 相容性之 `scripts/hooks/pre-commit`（抽 `is_exempt_const_file()`），並依 §0 下壓 14:50 待審入〈阻塞點〉、守原初始基準。為何改：修復 macOS `/bin/sh` 語法錯阻塞提交。
- 驗證方式: `cmp -s` 與母倉 `scripts/hooks/pre-commit` 一致（6,143 B）；`/bin/sh -n scripts/hooks/pre-commit` 通過；`hooksPath=scripts/hooks`；日誌 `<10 KB`、本檔 `<16 KB`、本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 7a56b9c..HEAD -- scripts/hooks/pre-commit` 核對與母倉逐 byte 一致並併審既有待審。等待 new session（或 `/clear` 清空 context）審閱。
- 地雷警告: 依 user 1A 全同步帶待審推遠端（D42，push≠審結）；禁自審。

### 2026-11-27 14:50 [maintain] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user「開工 做完再推」將本倉全部工作流同步至 Online v19（D45 純憲法同步免寫記憶）並更新 `scripts/hooks/pre-commit`；依 user 指示清理 v10～v18 純升版洗版日誌與假下壓（保留全部實質專案紀錄與待審）。
- 驗證方式: `AGENTS.md`（13,590 B/95L）與 `scripts/hooks/pre-commit` 與母倉逐 byte 一致；`workflow_scan` v19 clean、`check_hooks` OK、記憶檔全合規。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對 `scripts/hooks/pre-commit` 與記憶清理未傷任何專案待審（日後純同步憲法不再觸碰記憶檔）。等待 new session 審閱。
- 地雷警告: 依 user 明示驗證後推送（D42，push≠審結）；禁自審。

### 2026-11-24 16:06 [maintain] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 拍板 `1B 2B 3A 4A 5A` 建立 `AndyToolBox`：(1) 建根三檔(`AGENTS.md` v15)、`README`/`.gitattributes`/`.gitignore` 與模板 6 `scripts/hooks/`；(2) 純工作檔遷入 5 工具留獨立子三檔(去重複 `.git`/`scripts/`/`.gitattributes`/`.github/` 與 `VoltMatch/AppDir/` 342 檔)；(3) 3 支 `package.yml` 上移改前綴 tag(`pythoncpk-v*`/`qrcode-v*`/`voltmatch-v*`) 與 `working-directory`/`paths`。為何改：5 工具整併降維護並清膨脹。
- 驗證方式: `hooksPath=scripts/hooks`；`ruby YAML.load_file` 驗 3 支 workflow 過；`git check-ignore -v` 驗 `VoltMatch/AppDir/` 命中且 `VoltMatch.spec` 未被擋；6 處 `AGENTS.md` 一致(`10,219 B`)、全數記憶 `<16 KB`/日誌 `<10 KB`/本筆 `<1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對 5 工具檔案、3 支 monorepo workflow、`.gitignore` 未誤擋 `VoltMatch.spec` 及 6 套三檔架構。等待 new session（或 `/clear`）審閱。
- 地雷警告: 初始提交無既有基準 hash，審結後請覆蓋為首筆 commit；本 context 禁自審。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
