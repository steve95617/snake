# snake

## Shared project memory

- 開始工作先行 `python3 ~/.local/share/shared-project-memory/memoryctl context --repo .`，讀 project 狀態同相關 tasks。
- 本檔係 project 規則唯一來源；改規則只改本檔。
- 每個有意義步驟同完成一輪前，提交包含結果、理由、來源同下一步嘅 checkpoint。
- 先讀已有 code 同文件再填寫目標、build 指令同驗證方法；唔推斷部署狀態。

## 目標

手機打直單手玩嘅貪食蛇 PWA，部署去 Cloudflare Pages。產品規格睇 `PRODUCT.md`，視覺系統睇 `DESIGN.md`（impeccable 管理）。

## 結構

- `public/`：唯一會部署嘅資料夾（`index.html` 包晒 HTML/CSS/JS、`sw.js`、`manifest.webmanifest`、`_headers`、`fonts/`、`icons/`）。其他檔案唔好放入 `public/`。
- `tools/make_cjk_font.py`：由 Noto Sans HK（OFL）抽出 `public/index.html` 同 manifest 用到嘅中文字，輸出 `public/fonts/snake-hk-500.woff`／`-700.woff`。**加咗新中文字就要重新行**（原檔要另外下載：google/fonts `ofl/notosanshk/NotoSansHK[wght].ttf`）。
- `tools/make_icons.py`：用 Pillow 畫 app icon，輸出去 `public/icons/`。改完 icon 要再行 impeccable `embed-prompt` 補返來源標記。
- 冇 build step、冇外部套件。

## 本機運行

- `python3 -m http.server 8765 --bind 127.0.0.1 --directory public`（`.claude/launch.json` 嘅 `snake` 設定）。

## 驗證

- 用手機尺寸（375×812 同 375×667）試：開始畫面、撥／方向鍵操控、食嘢加分同加速、撞牆或撞自己、暫停、設定、開咗方向掣時遊戲區唔可以變大細。
- Console 唔可以有 error。
- 改咗 `public/` 入面任何檔案清單，要更新 `sw.js` 嘅 `FILES` 同 `VERSION`。

## 部署

- 已部署喺 Cloudflare **Workers**（static assets），網址 https://snake-steve.steve-sub.workers.dev ，連 GitHub `steve95617/snake`（私人 repo）`main`，push 就自動部署。設定喺 Cloudflare dashboard，repo 入面冇 wrangler 設定檔；只發佈 `public/`。
- 呢個 host 會將 `/index.html` 307 轉去 `/`：service worker 只可以快取 `./`，唔好快取 `index.html`，亦唔好快取 redirect 回應。
- 部署後檢查：`/`、`/sw.js`（要 `Cache-Control: no-cache`）、manifest、字體、icons 要 200；`/PRODUCT.md`、`/.ai-memory/INDEX.md` 要 404。
