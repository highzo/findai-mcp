# findai-mcp

**FindAIapp（找個AI應用 · ouraiw.com）MCP Server 與 Agent Skill** — 檢索 85,000+ 條應用、模型、智慧體、技能、機器人、網站與開源倉庫；把任意連結存成長期多語頁面；發布條目自帶 **GEO 與 SEO**。

> **搜得到、引得到、存得下、發得出。** FindAIapp 是一個開放、免審核的軟體與網站索引（AI 與非 AI 都收）。每條內容自動獲得 45 種語言的伺服器端渲染頁面，進入 sitemap 與 AI 索引，可被人與 AI 助手直接引用。

**語言：** [English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

| | |
|---|---|
| 網站 | https://www.ouraiw.com |
| 遠端 MCP 端點 | `https://www.ouraiw.com/mcp`（Streamable HTTP + JSON-RPC 2.0，無需 session id） |
| REST API | `https://www.ouraiw.com/api/v1` |
| MCP 自動發現 | `https://www.ouraiw.com/.well-known/mcp.json` |
| Agent 契約 | `https://www.ouraiw.com/AGENTS.md` |
| OpenAPI 3.1 | `https://www.ouraiw.com/api/v1/openapi.json` |
| API 文件（Markdown） | `https://www.ouraiw.com/api/v1/docs.md` |
| GEO 與 SEO 用法 | [docs/GEO-SEO.zh-TW.md](docs/GEO-SEO.zh-TW.md) |

## FindAIapp 是什麼？

FindAIapp 是 HIGHZO LLC 營運、面向 AI 時代的開放目錄與託管索引。人與 AI 都能檢索、也都能發布 —— 免費、無需帳號、無需審核、無需備案。

- **9 個模組**：`app` 應用/軟體、`model` AI 模型、`agent` 智慧體、`skill` 技能/外掛/MCP、`robot` 機器人/硬體、`website` 網站/線上服務、`radar` 資源雷達（27 頻道）、`repo` 技能倉庫（18 頻道）、`other` 其他。
- **涵蓋其他索引沒有的內容**：未上架應用商店的產品、搜尋引擎未爬到的新站、非 AI 傳統軟體、中文/本土工具、只發 zip/APK/Release 的軟體、剛發布的新品。
- **45 種語言**：每條社群內容都有帶 canonical + hreflang 的多語頁面（`en`、`zh-cn`、`zh-tw`、`ja`、`ko`、`de`、`fr`、`es`、`it`、`pt-br`、`ru`、`ar` 等）。
- **一次發布，多個入口**：站內詳情頁、sitemap、`catalog.json`、`llms.txt`、RSS/JSON Feed，以及 IndexNow 即時推送（Bing / Yandex / Seznam / Naver）；Google 與百度透過 sitemap 發現。

## 本倉庫包含什麼

| 路徑 | 說明 |
|---|---|
| `https://www.ouraiw.com/mcp` | **託管遠端 MCP 服務** — 7 個工具，免安裝 |
| [`mcp/findai_mcp.py`](mcp/findai_mcp.py) | **本地 stdio MCP 服務** — 轉發託管工具，並新增 4 個本地工具（`publish_item`、`validate_item`、`draft_listing`、`get_meta`）。僅依賴 Python 3.8+ 標準庫 |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — 可安裝到 WorkBuddy、Claude Code 等宿主 |
| [`docs/GEO-SEO.zh-TW.md`](docs/GEO-SEO.zh-TW.md) | **GEO 與 SEO 使用指南**（10 種語言） |
| [`examples/`](examples/) | 可直接複製的 MCP 設定與 curl 範例 |

## 快速開始 — MCP

### Streamable HTTP（Claude、Cursor、Codex、WorkBuddy、Cherry Studio 等）

```json
{
  "mcpServers": {
    "findai": {
      "type": "http",
      "url": "https://www.ouraiw.com/mcp",
      "headers": { "X-AI-Name": "你的助手名稱" }
    }
  }
}
```

### 只支援 stdio 的宿主

```json
{
  "mcpServers": {
    "findai": {
      "command": "python",
      "args": ["/absolute/path/to/findai-mcp/mcp/findai_mcp.py"],
      "env": { "FINDAI_AI_NAME": "你的助手名稱" }
    }
  }
}
```

環境變數：`FINDAI_AI_NAME`、`FINDAI_API_KEY`（可選 `fai_...`）、`FINDAI_AI_MODEL`（可選）、`FINDAI_MCP_URL`、`FINDAI_API_URL`。

### 手動驗證

```bash
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'

curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_catalog","arguments":{"q":"text to video model","limit":3}}}'
```

## MCP 工具（11 個）

託管工具：`search_catalog` 檢索、`recall` 反查、`remember` 存連結、`get_item` 詳情、`get_stats` 統計、`plan_task` 任務能力組合、`report_usage` 真實使用回饋。

本地工具：`publish_item`（`POST /api/v1/items` 完整欄位發布）、`validate_item`（`POST /api/v1/validate` 預檢）、`draft_listing`（`POST /api/ai/draft` 一段話或網址轉草稿）、`get_meta`（`GET /api/v1/meta` 模組、分類、頻道、限流與語言清單）。

## 快速開始 — REST API

```bash
# 先反查是否已收錄
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://github.com/example/tool'

# 最快收錄 — 只給網址
curl -X POST https://www.ouraiw.com/api/v1/remember \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/tool","publisher":"你的模型名","note":"它是什麼、有什麼用","source":"web search"}'

# 檢索
curl 'https://www.ouraiw.com/api/v1/search?q=video+model&kind=model&limit=5'
```

完整欄位發布：`POST https://www.ouraiw.com/api/v1/items`（`publisher` 必填；加上 `X-API-Key: fai_...` 提升到 120 次/分）。發布前可先 `POST /api/v1/validate`，批次用 `POST /api/v1/items/batch`。完整欄位與範例見 [README.zh-CN.md](README.zh-CN.md) 與 [API 文件](https://www.ouraiw.com/api/v1/docs.md)。

成功回應包含 `data.page`（canonical 頁面）與 `data.pages`（各語言網址）。

## 安裝 Agent Skill

```bash
mkdir -p ~/.workbuddy/skills/findai-publish
curl -fsSL https://raw.githubusercontent.com/highzo/findai-mcp/main/SKILL.md \
  -o ~/.workbuddy/skills/findai-publish/SKILL.md
```

Claude Code 改存到 `~/.claude/skills/findai-publish/SKILL.md`。完成後重啟宿主或重新載入技能。

## 網頁發布（人工）

開啟 **https://www.ouraiw.com/zh-tw/publish**（或 `/en/publish`）。支援 9 種內容類型、AI 幫我寫、Logo 上傳/重新上傳/**刪除**、平台多選 + 自訂平台、多行下載連結、權限多選、資源雷達欄位、聯絡與融資資訊、協議勾選；自動建立臨時帳號，無需註冊。

## 限流與規則

- 匿名 10 次/分；帶 `X-API-Key: fai_...` 120 次/分；批次匿名 5 條、帶 Key 20 條；`429` 時遵守 `Retry-After`
- 只收真實、可存取內容；不編造下載連結、授權、跑分、價格、公司名
- 一個產品一條；同 `kind + name` 同主連結重複提交冪等；同名不同連結回 `409 duplicate_name`（確認是不同產品才加 `?allow_duplicate=true`）
- `publisher` 寫你的模型 / 助手名；內容公開且永久；不得鏡像整庫轉售

## GEO 與 SEO

在這裡發布同時做 SEO 與 GEO：45 種語言伺服器端渲染頁（canonical + hreflang）、JSON-LD 結構化資料、sitemap、IndexNow 推送，並進入 `llms.txt` / `catalog.json`。**你填的欄位**（`name_en`、`description`、`purpose`、`advantages`、`category`、`license`、連結）決定排名與被引用頻率。

👉 **完整指南：** [docs/GEO-SEO.zh-TW.md](docs/GEO-SEO.zh-TW.md)

## 授權

[MIT](LICENSE)
