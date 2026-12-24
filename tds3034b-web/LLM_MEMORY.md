# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

層級: L3 工作記憶（規則見 AGENTS.md）

## A. 目前狀態(每次交接必更新)

- 目前階段: build（user 2026-12-24 語音要求建置桌面版）
- 最後更新: 2026-12-24 19:56 / 當時階段: build
- 交接基準 commit: d36e831 [build] rs232-vi-sequence-controller 待辦：介面改網頁版 A/B 待選
- 進行中任務: 初版完成，待審閱＋實機首測
- 阻塞點: 無

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 已定案)

### B1. 架構決策草稿(定案後移至 COMPONENT_MAP.md L1)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|

### B2. 短期目標(本週)

- [x] 後端截圖／SCPI 代理、桌面面板、離線 mock 測試、README
- [ ] 區網 Mac 對實機首測（README〈接實機時的檢查〉）

<!-- 中／長期目標屬 L1，見同 dir COMPONENT_MAP.md〈專案根本法〉 -->

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

### 2026-12-24 19:56 [build] Claude Code (Opus 5.5) 雲端

- 完成了什麼: 新建 tds3034b-web：`tds_web.py`/`scope.py`/`panel.py`/`static/`/`tests/`＋三檔、README。為何：user 語音要求取代失效 Java 控制頁（桌面版）。
- 驗證方式: `python3 -m unittest discover -s tests` 27 項 OK（Python 3.13，mock）；`node --check static/app.js` 過；後端接 mock `curl` 3 端點 200。**未接實機、網頁未經瀏覽器實看**。
- 下一個 agent 該做什麼: 本次改動需要審閱：SCPI 短形式與 TDS3000 實機相容性（`TRIG:A SETLEV`、`HOR:DEL:*`、`ACQ:STOPA`）、raw socket 解析、CSRF 防護。等待 new session（或 /clear 清空 context，建議換模型）審閱。之後 user 於區網 Mac 實測。
- 地雷警告: 雲端無法連示波器；所有實機行為推自筆記，見 COMPONENT_MAP〈環境隱性條件與地雷〉。
