# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

層級: L3 工作記憶（規則見 AGENTS.md）

## A. 目前狀態(每次交接必更新)

- 目前階段: build（user 2026-12-21 一次授權：v22 遷移完成後切回原階段）
- 最後更新: 2026-12-21 12:11 / 當時階段: build
- 交接基準 commit: 0e6ff4e [build] AndyToolBox v22 記憶搬移完切回 build（4 個 WF）
- 進行中任務: 把圓點改成像向日葵花蕊中的類菱形排列
- 阻塞點: 12-21 12:11 `COMPONENT_MAP.md` `#職人候選`→指路 CR-MAC-004（母倉 crafts 收錄）。本次改動需要審閱：`git diff efa56ba..HEAD -- COMPONENT_MAP.md LLM_MEMORY.md`；等待 new session 審閱；無（舊版控已清零；整併已於 2026-12-03 14:44 審結）

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B1. 架構決策草稿(定案後移至 COMPONENT_MAP.md L1)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|

### B2. 短期目標(本週)

- [ ] 把滑塊邏輯弄得更直觀（包含細調、粗調、還原等功能）
- [ ] 實作設定的匯入與匯出

<!-- 中／長期目標屬 L1，見同 dir COMPONENT_MAP.md〈專案根本法〉 -->

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

### 2026-12-21 10:35 [build] Antigravity

- 完成了什麼: new session 審閱 v22 遷移（`32e5ca7..HEAD`）：Pass（內容零遺失、L1/L2 分層、B1、指路、目標標題、規則合規）；覆蓋交接基準。
- 驗證方式: `git diff 32e5ca7..HEAD` 逐段比對、`workflow_check.py` 0 FAIL。
- 下一個 agent 該做什麼: 無
- 地雷警告: 接手自檢原 core.hooksPath 空，已設 scripts/hooks 並 chmod +x；僅本地提交未 push。

### 2026-12-21 09:57 [plan] Claude Code (Opus 5.5) 雲端

- 完成了什麼: user 12-21 授權 v22 遷移；依 D42 整份覆蓋 Online v21→v22（舊版留存 Git hash `62e1d9a`）；補配套 0 檔；無待審已覆蓋交接基準為 `32e5ca7`。
- 驗證方式: ①③ finalize 已驗；②完成（§1 結構相依、§2 地雷→L2；無決策段；六十秒留首）；④完成（已核§2 地雷 2 條：1 macOS matplotlib 首次建字型快取 標 #職人候選；2 hooksPath …）；AGENTS.md 與 bundled v22 逐 byte 一致（16,234 B）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 32e5ca7..HEAD -- FibonacciSpiralDotPattern` 核對 Online v22 條文一致且 A 區進行中任務未改寫。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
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

### 2026-11-26 10:35 [maintain] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user「我看過 同步8倉後推」將本 dir `AGENTS.md` 自 Online v15 整份覆蓋升至 v16（精簡英文＋`ARCHIVE` 16 KB 索引規則；無模板外自訂規則；覆蓋前 hash `e97566f`）；原首筆待審依 §0 下壓入〈阻塞點〉並守原交接基準；壓 07-06～09-08 舊日誌入〈已封存結論〉（user 明示 `>16 KB` `ARCHIVE` 索引留便宜模型另做）。為何改：全 8 倉同步 Online v16 憲法（D39）。
- 驗證方式: `head -n 2 AGENTS.md` 為 `Playbook-Version: 16`/`Playbook-Variant: online`，全文 `12,405 B`/93 行與母倉逐 byte 一致；日誌 `<10 KB`、本檔 `<16 KB`、本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff e97566f..HEAD -- FibonacciSpiralDotPattern` 核對 Online v16 條文一致且 A 區進行中任務未改寫。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 明示同步後 push；依 §2.1 本 context 禁自審。

### 2026-11-24 16:07 [maintain] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 拍板 `1B 2B` 整併入 `AndyToolBox/FibonacciSpiralDotPattern/` 並清零舊 `.git` 歷史；移除子目錄重複 `scripts/hooks/` 與 `.gitattributes`（統一改由上層 `AndyToolBox/` 根目錄管轄），同步更新 `COMPONENT_MAP.md`；原 15:28 v15 待審已於母倉 15:54 簽結。為何改：5 工具整併為單一 monorepo 並保留本目錄獨立三檔交接。
- 驗證方式: `AGENTS.md` Online v15 完整保留；工作檔與 `fibonacci_spiral.py`、`init_env.bat`、`requirements.txt` 完整；整檔 `<16 KB`、C 區 `<10 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對整併檔案完整與 `COMPONENT_MAP.md` 同步，並續推原任務「把圓點改成像向日葵花蕊中的類菱形排列」。等待 new session（或 `/clear`）審閱。
- 地雷警告: 舊 commit hash 已因清版控失效，首次審結請以新倉 commit 覆蓋基準；本 context 禁自審。

### 2026-11-23 17:00 [build] 使用工具: Antigravity

- 完成了什麼: 依使用者 2A 補建 `COMPONENT_MAP.md`（遷移舊 E 區指令、套件與 2026-09-08 macOS `matplotlib` 首次字型快取地雷），啟用本機 `core.hooksPath=scripts/hooks` 並覆蓋基準 `3b45374`；未改程式碼。為何改：補齊 v13 三檔結構。
- 驗證方式: `git config --get core.hooksPath`=`scripts/hooks`；對讀 `README.md`、`requirements.txt` 與日誌；`python3` 驗本筆 `<1200 B`、C 區 `<10 KB`、`COMPONENT_MAP <16 KB`。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對 `COMPONENT_MAP.md` 完整收錄技術脈絡與 macOS 字型快取地雷。等待 `new session` 審閱。
- 地雷警告: 接手自檢原 `core.hooksPath` 空，已設 `scripts/hooks` 並 `chmod +x`；僅本地提交未 `push`。

### 2026-11-18 19:39 [maintain] 使用工具: Antigravity

- 完成了什麼: 使用者於 2026-11-18 19:39 明示「我看過結案」，依 §2.1 正式簽結 v12／Online v13 憲法升級，自〈阻塞點〉移除並覆蓋交接基準為 `eff9b40`。
- 驗證方式: `git diff --name-only` 僅異動 `LLM_MEMORY.md`；純記憶更新免新審閱；C 區 `< 10 KB`。
- 下一個 agent 該做什麼: 繼續「把圓點改成像向日葵花蕊中的類菱形排列」（已覆蓋基準為 `eff9b40`）。
- 地雷警告: 無

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

- 2026-07-06～09-08：導入 Playbook v2 並於 08-25 升至 Online v9（補 hook 與 `.gitattributes`）；09-08 確認 macOS 首次 `import matplotlib.pyplot` 掃描系統字型快取屬正常等待行為（已入 `COMPONENT_MAP.md`）。

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
