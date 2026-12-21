# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

層級: L3 工作記憶（規則見 AGENTS.md）
>
> 三份檔案分工（`AGENTS.md`／`LLM_MEMORY.md`／[`COMPONENT_MAP.md`](./COMPONENT_MAP.md)）見 `AGENTS.md` §0。

## A. 目前狀態(每次交接必更新)

- 目前階段: build（user 2026-12-21 一次授權：v22 遷移完成後切回原階段）
- 最後更新: 2026-12-21 12:57 / 當時階段: build
- 交接基準 commit: e05c3bc [build] 填職人主題完切回原階段
- 遠端狀態: 已整併入 `AndyToolBox/VoltMatch/` 隨新倉首推 `origin/main`（不記雜湊，見 AGENTS.md §2）
- 進行中任務: 不同作業系統的uiux相容 畫面顯示 字形排版調整 for 不同作業系統(已完成 Circuit 電路圖區塊)
- 阻塞點: 無（舊版控已清零；整併已於 2026-12-03 14:44 審結）

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B1. 架構決策草稿(定案後移至 COMPONENT_MAP.md L1)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|

### B2. 短期目標(本週)

- [ ] 跨作業系統 UI/UX 相容性優化：針對不同作業系統（Windows / Linux 等）進行畫面顯示與字體排版調整，確保視覺體驗一致。

<!-- 中／長期目標屬 L1，見同 dir COMPONENT_MAP.md〈專案根本法〉 -->

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

### 2026-12-21 12:57 [build] Claude Code (Opus 5.5) 雲端

- 完成了什麼: 補記審結：下方 2026-12-21 09:57 v22 遷移之 `需要審閱` 已由 AGY（Gemini）2026-12-21 審閱 Pass（user 12-21 同意補標）。
- 驗證方式: 對照母倉頻道 12-21 審閱結果與本 WF〈阻塞點〉已清；僅改本檔。
- 下一個 agent 該做什麼: 無
- 地雷警告: 無

### 2026-12-21 09:57 [plan] Claude Code (Opus 5.5) 雲端

- 完成了什麼: user 12-21 授權 v22 遷移；依 D42 整份覆蓋 Online v21→v22（舊版留存 Git hash `62e1d9a`）；補配套 0 檔；無待審已覆蓋交接基準為 `dd69d64`。
- 驗證方式: ①③ finalize 已驗；②完成（原§3 執行緒邊界、§6 決策與否決→L1 核心決策；§2 模組圖、§4 否定性事實、§5 config 影響面、§7…）；④完成（已核§7 環境 5 條：Ubuntu PEP 668 無 pip 屬預期 標 #職人候選；tk scaling、con…）；AGENTS.md 與 bundled v22 逐 byte 一致（16,234 B）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff dd69d64..HEAD -- VoltMatch` 核對 Online v22 條文一致且 A 區進行中任務未改寫。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 禁自審；未經 user 明示不 push；配套警告 無；hooksPath 保留。

### 2026-12-03 14:44 [build] Claude Code

- 完成了什麼: 倉根 new session 審初始整併 `e97566f` **通過**（含本 dir 搬遷、`COMPONENT_MAP.md` 與 CI 移轉；詳倉根同時筆），移出〈阻塞點〉，覆寫基準 `4c0fb7b`。
- 驗證方式: 同倉根（`py_compile`、workflow YAML 解析、引用檔存在）。
- 下一個 agent 該做什麼: 無。
- 地雷警告: 無。

### 2026-11-30 15:37 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 選 `2A` 簽結 A 類（純 Online 升版、`pre-commit` 同步、升版日誌清理），記**使用者已審閱結案**，自〈阻塞點〉移除對應 0 項；B／C 類未簽結，守原交接基準（僅改本檔免審）。
- 驗證方式: 全倉 35 份 `AGENTS.md` 與 8 份 `pre-commit` 和母倉 `cmp` 一致；未跑 test（未動 code）。
- 下一個 agent 該做什麼: 由 new session 審閱〈阻塞點〉所列待審項。
- 地雷警告: 無。

### 2026-11-27 10:11 [maintain] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user「推 全倉 套WF」將本 dir `AGENTS.md` 自 Online v16 整份覆蓋升至 v17（§5 禁假優缺點＋§1 `[build]` PDCA Act 閉環；無模板外自訂規則；覆蓋前 hash `611c967`），並依 §0 壓縮 10-22～11-24 舊升級日誌至〈D〉控 C 區 `<10 KB`；守原交接基準。為何改：全 8 倉同步 Online v17 憲法（D41）。
- 驗證方式: `head -n 2 AGENTS.md` 為 `Playbook-Version: 17`/`Playbook-Variant: online`，全文 `12,791 B`/93 行與母倉逐 byte 一致；日誌 `<10 KB`、本檔 `<16 KB`、本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 3bd0bf7..HEAD -- VoltMatch` 核對 Online v17 條文一致且 A 區進行中任務未改寫。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 明示同步後 push；依 §2.1 本 context 禁自審。

### 2026-11-26 10:51 [maintain] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 授權與 Online v16 `B-Step 4` 於本 dir `ARCHIVE.md` 檔頭補建 `## 0. 索引總表`（15 筆，最新在上）；原首筆 v16 待審下壓入〈阻塞點〉並守原基準/階段/進行中任務。為何改：落實 `ARCHIVE.md > 16 KB` 防膨脹索引。
- 驗證方式: `git diff --numstat -- VoltMatch/ARCHIVE.md` 驗 `+19/-0`（刪 0 行）；`python3` 驗 15/15 錨點精確命中；本檔 `<16 KB`、C 區 `<10 KB`、本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 純改 `ARCHIVE.md`＋`LLM_MEMORY.md` 屬 §2.1 免審；續待 new session 審結〈阻塞點〉未結待審。
- 地雷警告: 未 push（待 user 明示）。

### 2026-11-24 16:07 [maintain] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 拍板 `1B 2B 3A 4A` 整併入 `AndyToolBox/VoltMatch/` 並清零舊 `.git` 歷史：(1) 移除 `AppDir/` 342 檔(25 MB)並於 `.gitignore` 補 `AppDir/`；(2) 移出重複 `scripts/hooks/` 與 `.gitattributes`（統一歸根目錄）；(3) `.github/workflows/package.yml` 上移改為 `../.github/workflows/voltmatch-package.yml`（tag 改 `voltmatch-v*`、補 `working-directory: VoltMatch`、`paths: VoltMatch/**` 與 `workflow_dispatch`，維持 `gh release create`）；(4) 同步 `COMPONENT_MAP.md`。為何改：5 工具整併瘦身並防 monorepo CI 誤觸發。
- 驗證方式: `ruby YAML.load_file` 過；`git check-ignore -v` 驗 `AppDir/` 命中且 `VoltMatch.spec` 未被擋；整檔 `<16 KB`、C 區 `<10 KB`、`COMPONENT_MAP <16 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對 `../.github/workflows/voltmatch-package.yml`、`AppDir/` 排除與 `COMPONENT_MAP.md` 更新。等待 new session（或 `/clear`）審閱。
- 地雷警告: 舊 commit hash 已失效，首次審結請覆蓋新倉基準；本 context 禁自審。

### 2026-09-12 11:17 [build] 使用工具: Claude Opus 5 (Cursor)

- 完成了什麼: 使用者裁示 A2（**明確保留 B2 AppDir/**）：`git filter-repo` 僅移除 `bin/VoltMatch*.AppImage`／`bin/*.exe`；AppDir/ 342 檔仍在版控。`.git` 95M→13M。
- 下一個 agent 該做什麼: 本次改動需要審閱: AppDir 保留是否仍符合預期；bin 安裝檔改走 Releases。等待新 session 審閱。
- 地雷警告: 未 push；待使用者確認後 force-push（覆寫遠端歷史）。filter-repo 後舊 SHA 全部失效。

### 2026-09-12 10:47 [build] 使用工具: Claude Opus 5 (Cursor)

- 完成了什麼: 全機 repo 同步比對時,發現本 repo 工作樹有未提交的 `bin/VoltMatch-x86_64.AppImage` 刪除。依使用者 10:45 裁示提交(42.1MB 移出索引),並在 `.gitignore`〈Binary files〉區 `*.exe` 後補 `*.AppImage`。理由與「未 rewrite history」後果見 `COMPONENT_MAP.md` §6 #13;驗證見同檔 §8 新增兩列。使用者明示 push。
- 下一個 agent 該做什麼: 本次改動需要審閱: ①`*.AppImage` 置於全域〈Binary files〉區(非 `bin/` 限定)是否過寬——若未來要版控範例 AppImage 會被擋;②`bin/` 現已無任何版控檔案,確認 README〈⬇️ Download〉段與 `package.yml` 是否有指向 `bin/` 的路徑失效(本次未檢查);③42.1MB 仍在 git 歷史,是否要裁示 rewrite history。續行 B2 Windows 實機驗證 UI。等待新 session/新工具審閱。
- 地雷警告: 接手時 `core.hooksPath` 為空,hook 未生效(已於 10:39 對本機 12 個 repo 重設,並經反向測試確認兩支 hook 均能攔截);此設定不隨 clone 帶過來,換機器必須重設,已記入 `COMPONENT_MAP.md` §8。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

原文保留於 [`ARCHIVE.md`](./ARCHIVE.md)；不衰減知識已萃取至 [`COMPONENT_MAP.md`](./COMPONENT_MAP.md)。

- **2026-10-22～11-24 [maintain]** Online v11→v15 歷次憲法升級與 11-18 §0 分流（均已簽結並由 v16/v17 覆蓋）。

- **2026-09-03 18:13 [build]** 新 session 審閱通過 Playbook v10 升級（`0e0176e..HEAD`），細節見 `COMPONENT_MAP.md` §8。
- **2026-09-03 18:04 [build]** `AGENTS.md` 升級至 Playbook v10、重構 `COMPONENT_MAP.md` 8 節並封存 10 筆舊日誌至 `ARCHIVE.md`。
- **2026-07-29 17:33 [build]** `.gitignore` 補 `.venv*/` 並 `git rm -r --cached .venv2`（2225 檔）；Ubuntu 安裝 uv 0.12.0；待審 3 檢核點見 `ARCHIVE.md` 與〈阻塞點〉。
- **2026-07-26 22:25 [build]** 新增 `tags: ["v*"]` release job 與 README〈⬇️ Download〉改版（`config.py` 版號 `26.0726.1`）；待審 3 檢核點見 `ARCHIVE.md` 與〈阻塞點〉。
- **2026-09-03 11:26 [build]** 建立 `COMPONENT_MAP.md` 初版（同日由 v10 重構取代）。
- **2026-08-27 [build] / 08-24 / 07-26 21:55** 移出 `bin/VoltMatch.exe`、`環境部屬.md` 補 Linux 指令、`CircuitCanvas` 動態排版防無限重繪（詳 `COMPONENT_MAP.md` §6–§8）。
- **2026-07-05～07-06** 導入 AI 工作流並升級 Playbook v1→v2，驗證 Git Hooks 攔截正常。

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
