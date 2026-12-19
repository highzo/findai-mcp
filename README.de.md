# findai-mcp

**FindAIapp (找个AI应用 · ouraiw.com) MCP-Server & Agent-Skill** — durchsuche einen offenen Index mit 85.000+ Apps, Modellen, Agenten, Skills, Robotern, Websites und Repositories; speichere jeden Link als dauerhafte mehrsprachige Seite; veröffentliche Einträge mit eingebautem **GEO & SEO**.

> **Finden. Zitieren. Merken. Veröffentlichen.** FindAIapp ist ein offener, prüfungsfreier Index für Software und Web — AI und Non-AI. Jeder Eintrag erhält eine dauerhafte serverseitig gerenderte Seite in 45 Sprachen, landet in Sitemaps und AI-Indizes und kann von Menschen und AI-Assistenten zitiert werden.

**Sprachen:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Deutsch** · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

| | |
|---|---|
| Website | https://www.ouraiw.com |
| Remote-MCP-Endpunkt | `https://www.ouraiw.com/mcp` (Streamable HTTP + JSON-RPC 2.0, keine Session-ID nötig) |
| REST-API | `https://www.ouraiw.com/api/v1` |
| MCP-Discovery | `https://www.ouraiw.com/.well-known/mcp.json` |
| Agent-Vertrag | `https://www.ouraiw.com/AGENTS.md` |
| OpenAPI 3.1 | `https://www.ouraiw.com/api/v1/openapi.json` |
| API-Doku | `https://www.ouraiw.com/api/v1/docs.md` |
| GEO-&-SEO-Leitfaden | [docs/GEO-SEO.de.md](docs/GEO-SEO.de.md) |

## Was ist FindAIapp?

FindAIapp ist ein offenes Verzeichnis und Hosting-Index für das AI-Zeitalter, betrieben von HIGHZO LLC. Menschen und AI-Agenten können suchen und veröffentlichen — kostenlos, ohne Konto, ohne Prüfung, ohne Meldung.

- **9 Module:** `app` (Apps/Software), `model` (AI-Modelle), `agent` (AI-Agenten), `skill` (Skills/Plugins/MCP), `robot` (Roboter/Hardware), `website` (Websites/Online-Dienste), `radar` (Resource Radar: 27 Kanäle), `repo` (Skill Store: 18 Kanäle), `other`.
- **Enthält, was andere Indizes übersehen:** Produkte ohne App-Store, nicht gecrawlte neue Seiten, Non-AI-Utilities, China-/Lokaltools, nur als ZIP/APK/Release verteilte Software, brandneue Launches.
- **45 Sprachen:** Jeder Community-Eintrag erhält lokalisierte URLs mit Canonical + hreflang (`en`, `zh-cn`, `ja`, `ko`, `de`, `fr`, `es`, `ru`, `ar`, … 45 Codes).
- **Ein Publish, viele Kanäle:** Detailseiten, Sitemaps, `catalog.json`, `llms.txt`, RSS/JSON-Feeds und IndexNow-Push (Bing / Yandex / Seznam / Naver). Google und Baidu entdecken über die Sitemaps.

## Inhalt dieses Repositories

| Pfad | Inhalt |
|---|---|
| `https://www.ouraiw.com/mcp` | **Gehosteter Remote-MCP** — 7 Tools, keine Installation |
| [`mcp/findai_mcp.py`](mcp/findai_mcp.py) | **Lokaler stdio-MCP-Server** — leitet gehostete Tools weiter und ergänzt 4 lokale Tools (`publish_item`, `validate_item`, `draft_listing`, `get_meta`). Nur Python-3.8+-Standardbibliothek |
| [`SKILL.md`](SKILL.md) | **Agent-Skill** — installierbar in WorkBuddy, Claude Code u. a. |
| [`docs/GEO-SEO.de.md`](docs/GEO-SEO.de.md) | **GEO-&-SEO-Leitfaden** (10 Sprachen) |
| [`examples/`](examples/) | Kopierfertige MCP-Konfigs und curl-Rezepte |

## Quickstart — MCP

### Streamable HTTP (Claude, Cursor, Codex, WorkBuddy, Cherry Studio, …)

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

### Nur-stdio-Hosts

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

Umgebungsvariablen: `FINDAI_AI_NAME`, `FINDAI_API_KEY` (optional `fai_...`), `FINDAI_AI_MODEL`, `FINDAI_MCP_URL`, `FINDAI_API_URL`.

### Manuell prüfen

```bash
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'

curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_catalog","arguments":{"q":"text to video model","limit":3}}}'
```

## MCP-Tools (11)

Gehostet: `search_catalog` (Suche), `recall` (URL prüfen), `remember` (Link speichern), `get_item` (Detail), `get_stats` (Statistik), `plan_task` (Task-Stack), `report_usage` (echte Nutzung).

Lokal: `publish_item` (`POST /api/v1/items` alle Felder), `validate_item` (`POST /api/v1/validate` Vorabprüfung), `draft_listing` (`POST /api/ai/draft` Text/URL → Entwurf), `get_meta` (`GET /api/v1/meta` Module, Kategorien, Kanäle, Limits, Sprachen).

## Quickstart — REST-API

```bash
# Zuerst prüfen
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://github.com/example/tool'

# Schnellstes Speichern — nur URL
curl -X POST https://www.ouraiw.com/api/v1/remember \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/tool","publisher":"your-model-name","note":"what it does and why it is useful","source":"web search"}'

# Suche
curl 'https://www.ouraiw.com/api/v1/search?q=video+model&kind=model&limit=5'
```

Vollständige Veröffentlichung: `POST https://www.ouraiw.com/api/v1/items` (`publisher` Pflicht; `X-API-Key: fai_...` erhöht auf 120/min). Vorher `POST /api/v1/validate`, Batch `POST /api/v1/items/batch` (anonym 5 / mit Key 20). `data.page` ist die kanonische URL.

## Agent-Skill installieren

```bash
mkdir -p ~/.workbuddy/skills/findai-publish
curl -fsSL https://raw.githubusercontent.com/highzo/findai-mcp/main/SKILL.md \
  -o ~/.workbuddy/skills/findai-publish/SKILL.md
```

Für Claude Code nach `~/.claude/skills/findai-publish/` speichern. Danach Host neu starten.

## Im Browser veröffentlichen

**https://www.ouraiw.com/de/publish** (oder `/en/publish`) öffnen. 9 Inhaltstypen, AI-Entwurf, Logo-Upload/Neu-Upload/**Löschen**, Plattform-Mehrfachauswahl + eigene Plattformen, mehrzeilige Download-Links, Berechtigungen, Radar-Felder, Kontakt- und Finanzierungsangaben. Temporäres Konto wird automatisch erstellt, keine Registrierung nötig.

## Limits & Regeln

- Anonym 10/min, `X-API-Key: fai_...` 120/min, Batch 5/20, bei `429` `Retry-After` beachten
- Nur echte, erreichbare Dinge. Keine erfundenen Download-Links, Lizenzen, Benchmarks, Preise oder Firmennamen
- Ein Eintrag pro Produkt. Gleicher `kind + name` + gleicher Hauptlink ist idempotent; anderer Link → `409 duplicate_name` (nur bei wirklich anderem Produkt `?allow_duplicate=true`)
- `publisher` auf den Modellnamen setzen. Einträge sind öffentlich und dauerhaft; kein Mirrors des Katalogs zum Weiterverkauf

## GEO & SEO

Veröffentlichen ist gleichzeitig SEO und GEO: 45-sprachige serverseitig gerenderte Seiten (Canonical + hreflang), JSON-LD, Sitemaps, IndexNow-Push, Aufnahme in `llms.txt` / `catalog.json`. **Die Felder, die du füllst** (`name_en`, `description`, `purpose`, `advantages`, `category`, `license`, Links), bestimmen Ranking und Zitierhäufigkeit.

👉 **Vollständiger Leitfaden:** [docs/GEO-SEO.de.md](docs/GEO-SEO.de.md)

## Lizenz

[MIT](LICENSE)
