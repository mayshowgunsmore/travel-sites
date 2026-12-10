# AGENTS.md

這個 repo（`mayshowgunsmore/travel-sites`）只放個人旅遊互動式網站的**成品與備份**，不是規則和模板的所在地。

- **不要直接手改正式網站的 `index.html`**：正式旅遊互動網站由技能模板加資料組裝產出，直接改下次重新組裝會被蓋掉。要改網站內容，請改資料後重新組裝。
- **規則、模板、交接紀錄位置**：
  - 公開技能與模板正本：`mayshowgunsmore/ai-skills`（`skills/`）
  - 個人私人總部與交接紀錄：`mayshowgunsmore/ai-center`（讀得到的話先讀那裡的 `AGENTS.md` 與 `docs/projects/travel/<旅程代號>/交接.md`）
- **分支**：`draft`＝全部最新版；`main`＝已上架，GitHub Pages 只發布 `main`。只有使用者說要上架時才動 `main`。
- **公開 repo 安全底線**：本 repo 是公開的！絕對不要放護照號碼、訂房代號、機票訂位碼、集合地址、聯絡電話、機票／憑證 PDF、交接紀錄或任何敏感個資。
- **自動檢查**：推 `draft` 或 `main` 時 GitHub Actions 會跑 `.github/scripts/check_sites.py`。不要強制推送或刪除 `main`。
