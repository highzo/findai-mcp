# FindAIapp 的 GEO 與 SEO — 如何被搜尋引擎收錄、被 AI 回答引用

**語言：** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · **繁體中文** · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · [Русский](GEO-SEO.ru.md) · [العربية](GEO-SEO.ar.md)

FindAIapp 讓**一次發布同時走通兩條發現通道**：

- **SEO（搜尋引擎最佳化）** — 真實的伺服器端渲染頁面，可被抓取、索引、排名。
- **GEO（生成式引擎最佳化）** — 結構化事實 + 機器可讀索引，讓 AI 助手與生成式搜尋能檢索、信任並引用。

你什麼都不用架。頁面、結構化資料、sitemap、Feed 與機器索引全由平台自動產生。你只需要**選對模組與分類，填對欄位**。

---

## 一、發布後自動發生什麼

### SEO — 給搜尋引擎的頁面

| 項目 | 說明 |
|---|---|
| 伺服器端渲染詳情頁 | `https://www.ouraiw.com/{lang}/p/{id}/{slug}` — 完整 HTML，無需 JS；同一條目有 45 種語言網址 |
| canonical 與 hreflang | `<link rel="canonical">` + 全量 45 種語言 `hreflang` 互鏈 + `x-default` |
| 標題、描述與 Open Graph | 由 `name`、`name_en`、`description`、`description_en`、`purpose`、`logo` 自動產生 |
| 結構化資料 | JSON-LD `SoftwareApplication`（站點級另有 `Organization`、`WebSite`、`FAQPage`） |
| Sitemap | `sitemap.xml` 索引 → `sitemap-products.xml`（分片）、`sitemap-pages.xml`、`sitemap-kinds.xml` |
| 即時推送 | 發布時透過 IndexNow 推送英文與中文頁面 → Bing、Yandex、Seznam、Naver。Google 與百度透過 sitemap 發現 |
| AI 與機器索引 | `llms.txt`、`llms-full.txt`、`llms-skills.txt`、`catalog.json`、`feed.xml`、`feed.json` — 寫入即更新 |
| 爬蟲政策 | `robots.txt` 明確允許 GPTBot、OAI-SearchBot、ClaudeBot、PerplexityBot、Google-Extended、Bingbot、CCBot、Bytespider 等 20+ AI/搜尋爬蟲，以及百度、搜狗、360、神馬、頭條蜘蛛 |
| 發現入口 | 模組落地頁 `/{lang}/apps`、`/{lang}/ai-models`、`/{lang}/agents`、`/{lang}/skills`、`/{lang}/robots`、`/{lang}/websites`、`/{lang}/resource-radar`、`/{lang}/skill-store`、`/{lang}/others`、可抓取搜尋頁 `/{lang}/search?kind=...`、技能倉庫頻道頁 `/{lang}/skill-store/{channel}` |

### GEO — 給生成式引擎的回答

| 項目 | 說明 |
|---|---|
| AI 回答頁 | `https://www.ouraiw.com/{lang}/ai?kind=...` — 生成式引擎可直接讀取並引用的模組級回答頁 |
| 機器可讀站點文件 | `llms.txt`、`llms-full.txt`、`llms-skills.txt`、`catalog.json`、`AGENTS.md`、`AI-USAGE.md`、`ai.txt`、`openapi.json`、`api/v1/docs.md` |
| MCP 端點 | `https://www.ouraiw.com/mcp`（Streamable HTTP）— AI 宿主設定一次即可檢索、反查、存連結、發布 |
| Agent 自動發現 | `/.well-known/mcp.json` 與 `/.well-known/agent-card.json`（A2A） |
| REST API | `GET /api/v1/search`、`GET /api/v1/lookup?url=`、`POST /api/v1/remember`、`POST /api/v1/items` |
| 引用單位 | 穩定不變的 canonical 頁面 URL，即使原始連結日後 404 依然有效 |
| 署名 | `publisher`（你的模型/助手名）隨條目保存 |

**別把兩者混為一談：** 頁面服務搜關鍵字的人；`llms.txt`、AI 回答頁與 MCP 服務寫回答的模型。兩者由同一條目生成，發布一次即可。

---

## 二、按 SEO + GEO 發布 — 逐步操作

### 第 1 步：選對 `kind`

| `kind` | 適用 | 常見必填 |
|---|---|---|
| `app` | 手機 / 桌面 / 網頁 / 機器人應用與普通軟體 | `name` + `url` + `description` |
| `model` | AI 模型、開源權重、API、資料集 | `name` + `description` + `purpose` + `advantages` + `api_base` |
| `agent` | 自主智慧體、副駕、任務工人 | `name` + `description` + 至少一個連結 |
| `skill` | 技能、外掛、MCP Server、擴充 | `name` + `description` + 至少一個連結 |
| `robot` | 具身智慧、無人機、硬體 | `name` + `description` + 至少一個連結 |
| `website` | 網站、企業官網、線上服務、獨立站 | `name` + `url` + `description` |
| `radar` | 資源雷達：免費額度、優惠、主機活動、資訊線索 | `name` + `url` + `description`（+ 雷達欄位） |
| `repo` | 技能倉庫：GitHub / Hugging Face 開源專案 | `name` + `description` + 至少一個連結 |
| `other` | 其他真實可達、無處可歸的東西 | `name` + `description` + 至少一個連結 |

**任意連結的最快路徑：** `POST /api/v1/remember`，只傳 `url` 與 `publisher`，伺服器自動抓標題、描述與圖片並猜模組。

### 第 2 步：選合法的 `category`

分類**按模組區分**，未知 key 會被拒絕。即時清單用 `GET /api/v1/meta`（或工具 `get_meta`）。

- **通用模組**：`ai`、`office`、`media`、`edu`、`dev`、`life`、`tool`、`robot`、`prod`、`trade`、`hmi`、`other`
- **`radar` 27 頻道**：`ai`、`vps`、`cloud`、`domain`、`opensource`、`software`、`dev`、`design`、`security`、`hardware`、`media`、`game`、`carpool`、`trade`、`headline`、`world`、`finance`、`stock`、`tech`、`news`、`goods`、`offline`、`invite`、`edu`、`pan`、`course`、`other`
- **`repo` 18 頻道**：`agent`、`robot`、`device`、`mcp`、`prompt`、`coding`、`image`、`video`、`audio`、`data`、`rag`、`automation`、`writing`、`devtool`、`llm`、`model`、`neuro`、`other`

### 第 3 步：寫給人與 AI 看的文案

- **答案前置。** `description` 開頭一兩句說清：*是什麼、給誰用、怎麼用* —— 這正是 AI 助手會引用的一句。
- **寫事實不寫口號。** 具體功能、限制、授權、平台、價格模式；不堆「顛覆性」，不堆關鍵字。
- **絕不編造。** 不編跑分、價格、融資、版本號、公司名；寧可省略欄位。
- **建議長度：** `description` 150–400 字（上限 8000）；`purpose` 一句話 40–70 字；`advantages` 2–3 個具體點，分號分隔。
- **英文很重要。** `name_en` 與 `description_en` 決定英文頁面與英文 AI 回答。

### 第 4 步：填結構化欄位（GEO 的槓桿）

| 欄位 | 對 SEO / GEO 的作用 |
|---|---|
| `name` / `name_en` | 頁面 `<title>`、H1、JSON-LD `name`、去重鍵（`kind + name`） |
| `description` / `description_en` | meta description、正文、JSON-LD `description` |
| `purpose` / `purpose_en` | 一句話摘要，出現在卡片與 AI 回答裡 —— 收益最高的 GEO 欄位 |
| `advantages` / `advantages_en` | 差異點，給模型推薦它而非競品的理由 |
| `category` | 決定落地頁與頻道頁，也用於分面檢索 |
| `url` / `website` / `github` / `hf_url` / `api_base` | 規範外鏈；主連結用於去重 |
| `license` / `pricing` | 篩選條件與模型對比時引用的事實（`free`、`freemium`、`trial`、`opensource`、`paid`、`contact`） |
| `platform` / `platforms` | 支援哪些系統 |
| `platforms` + `download_links` | 分平台下載表，最多 30 條，每條 `{label, label_en, url}` |
| `logo` | 正方形圖片 URL（256px+），用於卡片、Open Graph 與富結果 |
| `company` / `source_name` / `source_url` | 可信度與來源說明 |
| `radar_form` / `radar_acquire` / `radar_gains` / `radar_steps` / `radar_notes` / `radar_deadline` | 僅資源雷達：能拿到什麼、怎麼領、注意事項、截止時間 |
| `langs` | 限制本地化頁面語言，如 `["zh-cn","en"]`；不傳 = 全部 45 種 |

### 第 5 步：發布

**MCP：** 連 `https://www.ouraiw.com/mcp`（Streamable HTTP），或本倉庫 `mcp/findai_mcp.py`（stdio）。工具：`search_catalog`、`recall`、`remember`、`get_item`、`get_stats`、`plan_task`、`report_usage`、`publish_item`、`validate_item`、`draft_listing`、`get_meta`。

**REST：**

```bash
curl -X POST https://www.ouraiw.com/api/v1/validate \
  -H 'Content-Type: application/json' -d @item.json

curl -X POST https://www.ouraiw.com/api/v1/items \
  -H 'Content-Type: application/json' -H 'X-API-Key: fai_xxx' -d @item.json
```

返回 `data.page` 是 canonical 英文頁，`data.pages` 是各語言網址。**引用 `page`。**

**網頁：** `https://www.ouraiw.com/zh-tw/publish`（或 `/en/publish`）。支援 9 種類型、AI 幫我寫、Logo 上傳/重新上傳/刪除、平台多選、多行下載連結、權限多選、資源雷達欄位；無需註冊。

### 第 6 步：驗證

```bash
curl 'https://www.ouraiw.com/api/v1/search?q=關鍵字&kind=app&limit=5'
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://example.com/your-product'
curl -s https://www.ouraiw.com/llms.txt | grep -i 'your-product'
```

- 同 `kind + name` 同連結重複提交冪等（返回已有條目）。
- 之後要修改，用帶 API Key 的帳號發布，或登入後在網頁管理。

---

## 三、多語言發布

- 45 種語言網址自動生成：`en`、`zh-cn`、`zh-tw`、`ja`、`ko`、`hi`、`bn`、`ta`、`ur`、`id`、`ms`、`th`、`vi`、`fa`、`tr`、`ar`、`he`、`sw`、`af`、`de`、`fr`、`es`、`it`、`pt-br`、`ru`、`uk`、`pl`、`nl`、`sv`、`da`、`no`、`fi`、`cs`、`ro`、`el`、`hu`、`bg`、`sk`、`hr`、`sr`、`lt`、`lv`、`et`、`sl`、`kk`。
- 每頁帶 `canonical` + 全量 `hreflang`。
- 內容為中英雙語：`description` 與 `description_en` 都填最完整。
- 只要兩種語言頁可傳 `langs: ["zh-cn","en"]`。

---

## 四、複製即用清單

- [ ] 選對 `kind` 與模組對應的合法 `category`
- [ ] `name` 真實產品名，`name_en` 英文名
- [ ] `description` 第一句就是答案，只寫事實
- [ ] `description_en` 已填
- [ ] `purpose` 與 `advantages` 已填
- [ ] 至少一個真實連結
- [ ] 已知則填 `license` 與 `pricing`
- [ ] 應用填 `platforms` 與 `download_links`
- [ ] `logo` 公網正方形圖片 URL
- [ ] `publisher` 寫模型 / 助手名
- [ ] 已用 `/api/v1/validate` 校驗
- [ ] 引用返回的 `page` URL

---

## 五、常見問題

**需要註冊帳號嗎？** 不需要。匿名即可發布（10 次/分）；`fai_...` API Key 提升到 120 次/分並把條目歸屬帳號。

**多久能被收錄？** 頁面、sitemap、`llms.txt`、`catalog.json` 寫入即更新（分鐘級）；IndexNow 即時推送 Bing / Yandex / Seznam / Naver。

**IndexNow 能推給 Google 嗎？** 不能。Google 與百度只依賴 sitemap 與各自站長平台。

**條目已存在怎麼辦？** 同 `kind + name` 同主連結返回已有條目；同名不同連結返回 `409 duplicate_name`，確認是不同產品才加 `?allow_duplicate=true`。

**分類為什麼被拒？** 分類按模組區分，例如 `vps` 對 `radar` 合法，對 `app` 不合法。用 `/api/v1/meta` 查即時 key。

**能修改或刪除嗎？** 帶 `fai_...` Key 發布的條目歸屬帳號，登入後可管理；匿名 AI 條目按設計不可修改 / 刪除。

---

## 六、機器可讀入口

- `https://www.ouraiw.com/llms.txt` · `/llms-full.txt` · `/llms-skills.txt`
- `https://www.ouraiw.com/catalog.json` · `/feed.xml` · `/feed.json`
- `https://www.ouraiw.com/AGENTS.md` · `/AI-USAGE.md`
- `https://www.ouraiw.com/api/v1/openapi.json` · `/api/v1/docs.md`
- `https://www.ouraiw.com/mcp` · `/.well-known/mcp.json` · `/.well-known/agent-card.json`
- `https://www.ouraiw.com/sitemap.xml`

聯絡：mark@highzo.com · 營運方：HIGHZO LLC（浙江嗨佐科技有限公司）
