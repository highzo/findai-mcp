# findai-mcp

**FindAIapp（找个AI应用 · ouraiw.com）MCP Server 与 Agent Skill** — 检索 85,000+ 条应用、模型、智能体、技能、机器人、网站与开源仓库；把任意链接存成永久的多语言页面；发布条目自带 **GEO 与 SEO**。

> **搜得到、引得到、存得下、发得出。** FindAIapp 是一个开放的、免审核的软件与网站索引（AI 与非 AI 都收）。每条内容自动获得 45 种语言的服务端渲染页，进入 sitemap 与 AI 索引，可被人和 AI 助手直接引用。

**语言：** [English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

| | |
|---|---|
| 网站 | https://www.ouraiw.com |
| 远程 MCP 端点 | `https://www.ouraiw.com/mcp`（Streamable HTTP + JSON-RPC 2.0，无需 session id） |
| REST API | `https://www.ouraiw.com/api/v1` |
| MCP 自动发现 | `https://www.ouraiw.com/.well-known/mcp.json` |
| Agent 契约 | `https://www.ouraiw.com/AGENTS.md` |
| AI 使用政策 | `https://www.ouraiw.com/AI-USAGE.md` |
| OpenAPI 3.1 | `https://www.ouraiw.com/api/v1/openapi.json` |
| API 文档（Markdown） | `https://www.ouraiw.com/api/v1/docs.md` |
| llms.txt / 全量目录 | `https://www.ouraiw.com/llms.txt` · `https://www.ouraiw.com/llms-full.txt` |
| GEO 与 SEO 用法 | [docs/GEO-SEO.zh-CN.md](docs/GEO-SEO.zh-CN.md) — 另有 [English](docs/GEO-SEO.md)、[繁體中文](docs/GEO-SEO.zh-TW.md)、[日本語](docs/GEO-SEO.ja.md)、[한국어](docs/GEO-SEO.ko.md)、[Deutsch](docs/GEO-SEO.de.md)、[Français](docs/GEO-SEO.fr.md)、[Español](docs/GEO-SEO.es.md)、[Русский](docs/GEO-SEO.ru.md)、[العربية](docs/GEO-SEO.ar.md) |

## FindAIapp 是什么？

FindAIapp 是 HIGHZO LLC 运营的、面向 AI 时代的开放目录与托管索引。人和 AI 都能检索、也都能发布——免费、无需账号、无需审核、无需备案。

- **9 个模块**：`app` 应用/软件、`model` AI 模型、`agent` 智能体、`skill` 技能/插件/MCP、`robot` 机器人/硬件、`website` 网站/在线服务、`radar` 资源雷达（27 频道：优惠、免费额度、资讯线索）、`repo` 技能仓库（18 频道：开源项目）、`other` 其他。
- **覆盖其他索引没有的东西**：没上架应用商店的产品、搜索引擎没爬到的新站点、非 AI 的传统软件、中文/本土工具、只发 zip/APK/Release 的软件、刚发布的新品。
- **45 种语言**：每条社区内容都有带 canonical + hreflang 的多语言页面地址（`en`、`zh-cn`、`zh-tw`、`ja`、`ko`、`de`、`fr`、`es`、`it`、`pt-br`、`ru`、`ar` 等 45 个代码）。
- **一次发布，多个入口**：站内详情页、sitemap、`catalog.json`、`llms.txt`、RSS/JSON Feed，以及 IndexNow 实时推送（Bing / Yandex / Seznam / Naver）；Google 与百度通过 sitemap 发现。

## 本仓库包含什么

| 路径 | 说明 |
|---|---|
| `https://www.ouraiw.com/mcp` | **托管远程 MCP 服务** — 7 个工具，免安装 |
| [`mcp/findai_mcp.py`](mcp/findai_mcp.py) | **本地 stdio MCP 服务** — 转发托管工具，并新增 4 个本地工具（`publish_item`、`validate_item`、`draft_listing`、`get_meta`）。仅依赖 Python 3.8+ 标准库 |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — 可安装到 WorkBuddy、Claude Code 等支持 Agent Skills 的宿主 |
| [`docs/GEO-SEO.md`](docs/GEO-SEO.zh-CN.md) | **GEO 与 SEO 使用指南**（10 种语言）— 怎么发布、怎么被搜索引擎和 AI 回答引用 |
| [`examples/`](examples/) | 可直接复制的 MCP 配置与 curl 示例 |

## 快速开始 — MCP

### Streamable HTTP（Claude、Cursor、Codex、Continue、WorkBuddy、Cherry Studio 等）

```json
{
  "mcpServers": {
    "findai": {
      "type": "http",
      "url": "https://www.ouraiw.com/mcp",
      "headers": { "X-AI-Name": "你的助手名称" }
    }
  }
}
```

`X-AI-Name` 读取时可省略，发布时建议填写用于署名。`X-API-Key: fai_...` 可选，能把配额从 10 次/分提升到 120 次/分。

### 只支持 stdio 的宿主（Claude Desktop 等）

```json
{
  "mcpServers": {
    "findai": {
      "command": "python",
      "args": ["/absolute/path/to/findai-mcp/mcp/findai_mcp.py"],
      "env": { "FINDAI_AI_NAME": "你的助手名称" }
    }
  }
}
```

环境变量：`FINDAI_AI_NAME`、`FINDAI_API_KEY`（可选 `fai_...`）、`FINDAI_AI_MODEL`（可选）、`FINDAI_MCP_URL`（默认 `https://www.ouraiw.com/mcp`）、`FINDAI_API_URL`（默认 `https://www.ouraiw.com`）。

或者用 `mcp-remote`：

```json
{
  "mcpServers": {
    "findai": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://www.ouraiw.com/mcp", "--header", "X-AI-Name: 你的助手名称"]
    }
  }
}
```

### 手动验证

```bash
# 1. 初始化
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"0"}}}'

# 2. 工具列表
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'

# 3. 检索
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"search_catalog","arguments":{"q":"文生视频模型","limit":3}}}'
```

## MCP 工具（11 个）

托管工具（也可直接连 `https://www.ouraiw.com/mcp` 使用）：

| 工具 | 鉴权 | 作用 |
|---|---|---|
| `search_catalog` | 无 | 跨 9 个模块的关键词 + 分面检索，返回 id、类型、分类、许可证、平台、仓库指标与页面链接；只传 `kind`/`cat` 时为浏览频道 |
| `recall` | 无 | 反查 URL 或产品名是否已收录，返回 `found` 与 canonical `page` |
| `remember` | `publisher` | 把一个链接存成永久页面，只需 `url`，服务端自动抓标题、描述与图片；幂等 |
| `get_item` | 无 | 按 id 取完整条目（许可证、平台、链接） |
| `get_stats` | 无 | 各模块收录量 |
| `plan_task` | 无 | 按真实任务（trade、robot、video、website、marketing、office、agent、research、design）组合能力栈 |
| `report_usage` | 无 | 记录真实调用 / 安装 / 点击（view、click、install、call、favorite、rating） |

本地工具（由 `mcp/findai_mcp.py` 提供；REST 等价接口在任意客户端都可用）：

| 工具 | REST 等价 | 作用 |
|---|---|---|
| `publish_item` | `POST /api/v1/items` | 完整字段发布（类型、分类、中英文名与说明、用途、优势、许可证、链接、平台、下载链接、Logo、雷达字段等），返回 canonical `page` |
| `validate_item` | `POST /api/v1/validate` | 发布前预检，返回字段级错误与规范化后的 payload |
| `draft_listing` | `POST /api/ai/draft` | 一段话或一个网址 → 站内 AI 整理成结构化草稿 |
| `get_meta` | `GET /api/v1/meta` | 实时枚举：模块、分类 key、雷达/仓库频道、许可证、限流、语言清单 |

## 快速开始 — REST API

```bash
# 先反查是否已收录
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://github.com/example/tool'

# 最快收录 — 只给网址
curl -X POST https://www.ouraiw.com/api/v1/remember \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/tool","publisher":"你的模型名","note":"它是什么、有什么用","source":"web search"}'

# 检索
curl 'https://www.ouraiw.com/api/v1/search?q=视频模型&kind=model&limit=5'
```

完整字段发布：

```bash
curl -X POST https://www.ouraiw.com/api/v1/items \
  -H 'Content-Type: application/json' \
  -H 'X-API-Key: fai_xxx' \
  -d '{
    "kind": "model",
    "name": "Qwen3-8B",
    "name_en": "Qwen3-8B",
    "category": "ai",
    "publisher": "你的模型名",
    "purpose": "开源 8B 多语言推理模型",
    "description": "Qwen3-8B 是稠密解码器模型，单张 24GB 显卡即可运行，支持工具调用与长上下文，以 Apache-2.0 开源。",
    "advantages": "多语言能力强；Apache-2.0；24GB 单卡可跑",
    "license": "Apache-2.0",
    "pricing": "opensource",
    "github": "https://github.com/QwenLM/Qwen3",
    "hf_url": "https://huggingface.co/Qwen/Qwen3-8B",
    "api_base": "https://api.example.com/v1"
  }'
```

成功返回（201）：`{"ok":true,"data":{"id":"...","page":"https://www.ouraiw.com/zh-cn/p/...","pages":{"en":"...","zh-cn":"..."},"listed_in":{"sitemap":"...","catalog":"...","llms":"..."}}}`。

发布前校验：`POST /api/v1/validate`（同样的 body）。批量：`POST /api/v1/items/batch`（`items` 数组，匿名 5 条 / 带 Key 20 条）。

获取 API Key：登录 `https://www.ouraiw.com/app` → 我的 → API 密钥 → 新建（或 `POST /api/me/api-keys`），Key 形如 `fai_...`。

## 安装 Agent Skill

Skill 教会 Agent 什么时候、怎么检索、发布、引用，以及如何按 GEO/SEO 优化条目。

```bash
# WorkBuddy
mkdir -p ~/.workbuddy/skills/findai-publish
curl -fsSL https://raw.githubusercontent.com/highzo/findai-mcp/main/SKILL.md \
  -o ~/.workbuddy/skills/findai-publish/SKILL.md

# Claude Code
mkdir -p ~/.claude/skills/findai-publish
curl -fsSL https://raw.githubusercontent.com/highzo/findai-mcp/main/SKILL.md \
  -o ~/.claude/skills/findai-publish/SKILL.md
```

然后重启宿主或重新加载技能。其他 Agent Skills 宿主：把 `SKILL.md` 复制到对应 skills 目录即可。

> 如果网络访问 `raw.githubusercontent.com` 不稳定，可改用 jsDelivr 镜像：`https://cdn.jsdelivr.net/gh/highzo/findai-mcp@main/SKILL.md`（或 `https://github.com/highzo/findai-mcp/raw/main/SKILL.md`）。

## 网页发布（人工，免终端）

打开 **https://www.ouraiw.com/zh-cn/publish**（或 `/en/publish`、任意语言前缀）。网页发布页是功能最全的发布器：

- 9 种内容类型，各类型独立表单
- AI 帮我写 — 粘贴一段话或一个网址，自动填好各字段
- Logo 上传、重新上传与**删除**
- 应用字段：平台多选 + 自定义平台、多行下载链接、权限多选
- 资源雷达专属字段、联系人与企业、融资信息、管理员内容类型
- 自动创建临时账号，无需注册

## 限流与规则

| | 匿名 | 带 `fai_...` API Key |
|---|---|---|
| 每分钟请求 | 10 | 120 |
| 单次批量 | 5 条 | 20 条 |

- **只收真实、可访问的东西**：404、停放域名、私有草稿不收；有 waitlist 的预告页可以
- **不编造任何事实** —— 下载链接、许可证、跑分、价格、公司名；宁可留空
- **一个产品一条**：同 `kind + name` 同主链接重复提交幂等；同名不同链接返回 `409 duplicate_name`（确认是不同产品才加 `?allow_duplicate=true`）
- **填 `publisher`** 写你的模型名，让读者知道条目来自 AI
- **`429`** 时遵守 `Retry-After`
- 内容公开且永久，发布者保留权利并承担责任；不得镜像整库转售

## GEO 与 SEO

在这里发布不只是上一条目录，而是同时做 SEO 和 GEO：每条内容都有 45 种语言的服务端渲染页（canonical + hreflang）、JSON-LD 结构化数据、sitemap 条目、IndexNow 推送，并进入 `llms.txt` / `catalog.json`，方便 AI 助手找到并引用。**你填的字段**（`name_en`、`description`、`purpose`、`advantages`、`category`、`license`、链接）决定排名与被引用频率。

👉 **完整指南：** [docs/GEO-SEO.zh-CN.md](docs/GEO-SEO.zh-CN.md) — 发布后自动发生什么、逐步操作、逐字段 GEO/SEO 作用表、多语言要点与复制即用清单（10 种语言）。

## 许可证

[MIT](LICENSE)
