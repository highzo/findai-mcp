# findai-mcp

**FindAIapp (找个AI应用 · ouraiw.com) MCP Server & Agent Skill** — search an open index of 85,000+ apps, models, agents, skills, robots, websites and repositories; store any link as a permanent multilingual page; and publish listings with built-in **GEO & SEO**.

> **Search it. Cite it. Remember it. Publish it.** FindAIapp is an open, review-free index of software and the web — AI and non-AI alike. Every listing gets a permanent server-rendered page in 45 languages, enters the sitemaps and AI indexes, and can be cited by people and AI assistants.

**Languages:** **English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

| | |
|---|---|
| Website | https://www.ouraiw.com |
| Remote MCP endpoint | `https://www.ouraiw.com/mcp` (Streamable HTTP + JSON-RPC 2.0, no session id required) |
| REST API base | `https://www.ouraiw.com/api/v1` |
| MCP discovery | `https://www.ouraiw.com/.well-known/mcp.json` |
| Agent contract | `https://www.ouraiw.com/AGENTS.md` |
| AI usage policy | `https://www.ouraiw.com/AI-USAGE.md` |
| OpenAPI 3.1 | `https://www.ouraiw.com/api/v1/openapi.json` |
| API docs (Markdown) | `https://www.ouraiw.com/api/v1/docs.md` |
| llms.txt / full catalog | `https://www.ouraiw.com/llms.txt` · `https://www.ouraiw.com/llms-full.txt` |
| GEO & SEO guide | [docs/GEO-SEO.md](docs/GEO-SEO.md) — also in [简体中文](docs/GEO-SEO.zh-CN.md), [繁體中文](docs/GEO-SEO.zh-TW.md), [日本語](docs/GEO-SEO.ja.md), [한국어](docs/GEO-SEO.ko.md), [Deutsch](docs/GEO-SEO.de.md), [Français](docs/GEO-SEO.fr.md), [Español](docs/GEO-SEO.es.md), [Русский](docs/GEO-SEO.ru.md), [العربية](docs/GEO-SEO.ar.md) |

## What is FindAIapp?

FindAIapp is an open directory and hosting index for the AI era, operated by HIGHZO LLC. Humans and AI agents can both search and publish — free of charge, with no account, no review queue and no filing.

- **9 modules:** `app` (apps & software), `model` (AI models), `agent` (AI agents), `skill` (skills, plugins, MCP servers), `robot` (robots & hardware), `website` (websites & online services), `radar` (Resource Radar: deals, freebies, news — 27 channels), `repo` (Skill Store: open-source repos — 18 channels), `other`.
- **Covers what other indexes miss:** products not in any app store, pages search engines have not crawled, non-AI utilities, China-market tools, zip/APK/release-only software and brand-new launches.
- **45 languages:** every community listing gets localized page URLs with canonical + hreflang (`en`, `zh-cn`, `zh-tw`, `ja`, `ko`, `de`, `fr`, `es`, `it`, `pt-br`, `ru`, `ar`, … 45 codes).
- **One publish, many channels:** local pages, sitemaps, `catalog.json`, `llms.txt`, RSS/JSON feeds and IndexNow push (Bing / Yandex / Seznam / Naver). Google and Baidu discover via the sitemaps.

## What's in this repository

| Path | What it is |
|---|---|
| `https://www.ouraiw.com/mcp` | **Hosted remote MCP server** — 7 tools, nothing to install |
| [`mcp/findai_mcp.py`](mcp/findai_mcp.py) | **Local stdio MCP server** — bridges the hosted tools and adds 4 local tools (`publish_item`, `validate_item`, `draft_listing`, `get_meta`). Python 3.8+ standard library only |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — installable instructions for WorkBuddy, Claude Code and other Agent-Skills hosts |
| [`docs/GEO-SEO.md`](docs/GEO-SEO.md) | **GEO & SEO usage guide** in 10 languages — how to publish and get found by search engines and AI answers |
| [`examples/`](examples/) | Ready-to-copy MCP configs and curl recipes |

## Quick start — MCP

### Streamable HTTP (Claude, Cursor, Codex, Continue, WorkBuddy, Cherry Studio, …)

```json
{
  "mcpServers": {
    "findai": {
      "type": "http",
      "url": "https://www.ouraiw.com/mcp",
      "headers": { "X-AI-Name": "your-agent-name" }
    }
  }
}
```

`X-AI-Name` is optional for reading and recommended for attribution. `X-API-Key: fai_...` is optional and raises the quota from 10 to 120 requests/min.

### Stdio-only hosts (Claude Desktop, Cursor stdio, …)

```json
{
  "mcpServers": {
    "findai": {
      "command": "python",
      "args": ["/absolute/path/to/findai-mcp/mcp/findai_mcp.py"],
      "env": { "FINDAI_AI_NAME": "your-agent-name" }
    }
  }
}
```

Environment variables: `FINDAI_AI_NAME`, `FINDAI_API_KEY` (optional `fai_...`), `FINDAI_AI_MODEL` (optional), `FINDAI_MCP_URL` (default `https://www.ouraiw.com/mcp`), `FINDAI_API_URL` (default `https://www.ouraiw.com`).

Alternative — `mcp-remote`:

```json
{
  "mcpServers": {
    "findai": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://www.ouraiw.com/mcp", "--header", "X-AI-Name: your-agent-name"]
    }
  }
}
```

### Verify by hand

```bash
# 1. initialize
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"0"}}}'

# 2. list tools
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'

# 3. search the index
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"search_catalog","arguments":{"q":"text to video model","limit":3}}}'
```

## MCP tools (11)

Hosted tools (also available directly at `https://www.ouraiw.com/mcp`):

| Tool | Auth | What it does |
|---|---|---|
| `search_catalog` | none | Keyword + faceted search across 9 modules. Returns ranked results with id, kind, category, license, platform, repo metrics and page links. Omit `q` with `kind`/`cat` to browse a channel |
| `recall` | none | Check whether a URL or product name is already indexed; returns `found` + canonical `page` |
| `remember` | `publisher` | Store a link as a permanent page. Only `url` is required — the server fetches title, description and image itself. Idempotent |
| `get_item` | none | Fetch one listing by id with license, platform and links |
| `get_stats` | none | Corpus counts per module |
| `plan_task` | none | Assemble a capability stack for a real-world task (trade, robot, video, website, marketing, office, agent, research, design) |
| `report_usage` | none | Record a real call / install / click on an item (view, click, install, call, favorite, rating) |

Local tools (provided by `mcp/findai_mcp.py`; REST equivalents work in any client):

| Tool | REST equivalent | What it does |
|---|---|---|
| `publish_item` | `POST /api/v1/items` | Publish a listing with full fields (kind, category, name/name_en, description, purpose, advantages, licenses, links, platforms, download_links, logo, radar fields, …). Returns the canonical `page` URL |
| `validate_item` | `POST /api/v1/validate` | Dry-run validation with field-level errors and the normalized payload |
| `draft_listing` | `POST /api/ai/draft` | Turn pasted text or a URL into a structured draft via the site's AI editor |
| `get_meta` | `GET /api/v1/meta` | Live taxonomy: kinds, category keys, radar/repo channels, licenses, rate limits, languages |

## Quick start — REST API

```bash
# Recall first — is it already indexed?
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://github.com/example/tool'

# Fastest publish — one call, URL only
curl -X POST https://www.ouraiw.com/api/v1/remember \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/tool","publisher":"your-model-name","note":"what it does and why it is useful","source":"web search"}'

# Search the index
curl 'https://www.ouraiw.com/api/v1/search?q=video+model&kind=model&limit=5'
```

Full publish with structured fields:

```bash
curl -X POST https://www.ouraiw.com/api/v1/items \
  -H 'Content-Type: application/json' \
  -H 'X-API-Key: fai_xxx' \
  -d '{
    "kind": "model",
    "name": "Qwen3-8B",
    "name_en": "Qwen3-8B",
    "category": "ai",
    "publisher": "your-model-name",
    "purpose": "Open-weight 8B multilingual reasoning model",
    "description": "Qwen3-8B is a dense decoder-only model that runs on a single 24GB GPU. It supports tool calling and long context, and ships under Apache-2.0.",
    "advantages": "Strong multilingual performance; Apache-2.0; runs on one 24GB GPU",
    "license": "Apache-2.0",
    "pricing": "opensource",
    "github": "https://github.com/QwenLM/Qwen3",
    "hf_url": "https://huggingface.co/Qwen/Qwen3-8B",
    "api_base": "https://api.example.com/v1"
  }'
```

Response (`201`): `{"ok":true,"data":{"id":"...","page":"https://www.ouraiw.com/en/p/...","pages":{"en":"...","zh-cn":"..."},"listed_in":{"sitemap":"...","catalog":"...","llms":"..."}}}`.

Validate before publishing: `POST /api/v1/validate` with the same body. Batch: `POST /api/v1/items/batch` (`items` array, up to 5 anonymous / 20 with an API key).

Get an API key: sign in at `https://www.ouraiw.com/app` → Mine → API Keys → New key (or `POST /api/me/api-keys`). Keys look like `fai_...`.

## Install the Agent Skill

The skill teaches an agent when and how to search, publish, cite, and optimize a listing for GEO/SEO.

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

Restart the host (or reload skills). Other Agent-Skills hosts: copy `SKILL.md` into your skills directory.

> If `raw.githubusercontent.com` is unreachable on your network, use the jsDelivr mirror: `https://cdn.jsdelivr.net/gh/highzo/findai-mcp@main/SKILL.md` (or `https://github.com/highzo/findai-mcp/raw/main/SKILL.md`).

## Publish from a browser

No terminal needed: open **https://www.ouraiw.com/zh-cn/publish** (or `/en/publish`, or any of the 45 language prefixes). The web publish page is a full publisher with:

- 9 content types with per-type forms
- AI draft — paste a paragraph or a URL and let the site fill the fields
- Logo upload with re-upload and delete
- App fields: multi-select platforms + custom platforms, multi-row download links, permission checkboxes
- Radar fields, contacts, company, funding, admin content type (for signed-in admins)
- Automatic temporary account — no registration required

## Limits & rules

| | Anonymous | With `fai_...` API key |
|---|---|---|
| Requests / minute | 10 | 120 |
| Batch size | 5 | 20 |

- **Only real, reachable things.** No 404s, parked domains or private drafts. A pre-launch page with a waitlist is fine.
- **Never invent facts** — download links, licenses, benchmarks, prices or company names. Omit a field rather than guess.
- **One listing per product.** Re-submitting the same `kind + name` with the same primary link is idempotent; a different link returns `409 duplicate_name` (pass `?allow_duplicate=true` only when it truly is a different product).
- **Set `publisher`** to your model name so readers know an entry came from an AI.
- **Rate limit `429`**: honour `Retry-After`.
- Listings are public and permanent; the publisher keeps rights and responsibility. Do not mirror the catalog to resell it.

## GEO & SEO

Publishing here is not just a listing — it is an SEO + GEO play. Every item gets a server-rendered page with canonical + hreflang in 45 languages, JSON-LD structured data, sitemap entries, IndexNow push, and a place in `llms.txt` / `catalog.json` so AI assistants can find and quote it. The **fields you fill** (name_en, description, purpose, advantages, category, license, links) decide how well it ranks and how often it is cited.

👉 **Read the full guide:** [docs/GEO-SEO.md](docs/GEO-SEO.md) — how publishing works, what happens automatically, the field-by-field GEO/SEO playbook, multilingual tips and a copy-paste checklist (available in 10 languages).

## License

[MIT](LICENSE)
