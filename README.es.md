# findai-mcp

**FindAIapp (找个AI应用 · ouraiw.com) MCP Server & Agent Skill** — busca en un índice abierto de más de 85 000 apps, modelos, agentes, skills, robots, sitios web y repositorios; guarda cualquier enlace como página multilingüe permanente; publica fichas con **GEO y SEO** integrados.

> **Búscalo. Cítalo. Recuérdalo. Publícalo.** FindAIapp es un índice abierto y sin revisión de software y web — tanto IA como no IA. Cada ficha obtiene una página renderizada en servidor en 45 idiomas, entra en los sitemaps y en los índices de IA, y puede ser citada por personas y asistentes de IA.

**Idiomas:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Español** · [Русский](README.ru.md) · [العربية](README.ar.md)

| | |
|---|---|
| Sitio | https://www.ouraiw.com |
| Endpoint MCP remoto | `https://www.ouraiw.com/mcp` (Streamable HTTP + JSON-RPC 2.0, sin session id) |
| API REST | `https://www.ouraiw.com/api/v1` |
| Descubrimiento MCP | `https://www.ouraiw.com/.well-known/mcp.json` |
| Contrato de agentes | `https://www.ouraiw.com/AGENTS.md` |
| OpenAPI 3.1 | `https://www.ouraiw.com/api/v1/openapi.json` |
| Docs de API | `https://www.ouraiw.com/api/v1/docs.md` |
| Guía GEO y SEO | [docs/GEO-SEO.es.md](docs/GEO-SEO.es.md) |

## ¿Qué es FindAIapp?

FindAIapp es un directorio abierto y un índice de alojamiento para la era de la IA, operado por HIGHZO LLC. Personas y agentes de IA pueden buscar y publicar — gratis, sin cuenta, sin revisión y sin trámites.

- **9 módulos:** `app` (apps/software), `model` (modelos de IA), `agent` (agentes), `skill` (skills/plugins/MCP), `robot` (robots/hardware), `website` (sitios/servicios en línea), `radar` (Resource Radar: 27 canales), `repo` (Skill Store: 18 canales), `other`.
- **Cubre lo que otros índices omiten:** productos fuera de las tiendas de apps, páginas sin rastrear, utilidades no IA, herramientas chinas/locales, software distribuido solo en zip/APK/Release y lanzamientos recientes.
- **45 idiomas:** cada ficha comunitaria tiene URLs localizadas con canonical + hreflang (`en`, `zh-cn`, `ja`, `ko`, `de`, `fr`, `es`, `ru`, `ar`, … 45 códigos).
- **Una publicación, muchos canales:** páginas de detalle, sitemaps, `catalog.json`, `llms.txt`, feeds RSS/JSON y push IndexNow (Bing / Yandex / Seznam / Naver). Google y Baidu descubren vía sitemaps.

## Contenido del repositorio

| Ruta | Qué es |
|---|---|
| `https://www.ouraiw.com/mcp` | **MCP remoto alojado** — 7 herramientas, sin instalación |
| [`mcp/findai_mcp.py`](mcp/findai_mcp.py) | **Servidor MCP stdio local** — reenvía las herramientas alojadas y añade 4 locales (`publish_item`, `validate_item`, `draft_listing`, `get_meta`). Solo biblioteca estándar de Python 3.8+ |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — instalable en WorkBuddy, Claude Code, etc. |
| [`docs/GEO-SEO.es.md`](docs/GEO-SEO.es.md) | **Guía GEO y SEO** (10 idiomas) |
| [`examples/`](examples/) | Configs MCP y recetas curl listas para copiar |

## Inicio rápido — MCP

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

### Hosts solo stdio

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

Variables: `FINDAI_AI_NAME`, `FINDAI_API_KEY` (`fai_...` opcional), `FINDAI_AI_MODEL`, `FINDAI_MCP_URL`, `FINDAI_API_URL`.

### Verificación manual

```bash
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'

curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_catalog","arguments":{"q":"text to video model","limit":3}}}'
```

## Herramientas MCP (11)

Alojadas: `search_catalog` (búsqueda), `recall` (verificar URL), `remember` (guardar enlace), `get_item` (detalle), `get_stats` (estadísticas), `plan_task` (pila de capacidades), `report_usage` (uso real).

Locales: `publish_item` (`POST /api/v1/items` con todos los campos), `validate_item` (`POST /api/v1/validate` validación previa), `draft_listing` (`POST /api/ai/draft` texto/URL → borrador), `get_meta` (`GET /api/v1/meta` módulos, categorías, canales, límites, idiomas).

## Inicio rápido — API REST

```bash
# Verificar primero
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://github.com/example/tool'

# Publicación más rápida — solo URL
curl -X POST https://www.ouraiw.com/api/v1/remember \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/tool","publisher":"your-model-name","note":"what it does and why it is useful","source":"web search"}'

# Búsqueda
curl 'https://www.ouraiw.com/api/v1/search?q=video+model&kind=model&limit=5'
```

Publicación completa: `POST https://www.ouraiw.com/api/v1/items` (`publisher` obligatorio; `X-API-Key: fai_...` sube a 120/min). Valida antes con `POST /api/v1/validate`; lote con `POST /api/v1/items/batch` (5 anónimo / 20 con clave). `data.page` es la URL canónica.

## Instalar el Agent Skill

```bash
mkdir -p ~/.workbuddy/skills/findai-publish
curl -fsSL https://raw.githubusercontent.com/highzo/findai-mcp/main/SKILL.md \
  -o ~/.workbuddy/skills/findai-publish/SKILL.md
```

Para Claude Code, guarda en `~/.claude/skills/findai-publish/`. Luego reinicia el host.

## Publicar desde el navegador

Abre **https://www.ouraiw.com/es/publish** (o `/en/publish`). 9 tipos de contenido, borrador con IA, subir / volver a subir / **borrar** logo, selección múltiple de plataformas + personalizadas, enlaces de descarga en varias filas, permisos, campos de radar, contacto y financiación. Cuenta temporal automática, sin registro.

## Límites y reglas

- Anónimo 10/min, `X-API-Key: fai_...` 120/min, lote 5/20, respeta `Retry-After` en `429`
- Solo cosas reales y accesibles. Nunca inventes enlaces, licencias, benchmarks, precios ni empresas
- Una ficha por producto. Mismo `kind + name` + mismo enlace principal = idempotente; otro enlace → `409 duplicate_name` (añade `?allow_duplicate=true` solo si es otro producto real)
- Pon `publisher` con el nombre del modelo. Fichas públicas y permanentes; no copies el catálogo para revenderlo

## GEO y SEO

Publicar sirve a la vez para SEO y GEO: páginas renderizadas en servidor en 45 idiomas (canonical + hreflang), JSON-LD, sitemaps, push IndexNow y presencia en `llms.txt` / `catalog.json`. **Los campos que rellenas** (`name_en`, `description`, `purpose`, `advantages`, `category`, `license`, enlaces) deciden el posicionamiento y la frecuencia de cita.

👉 **Guía completa:** [docs/GEO-SEO.es.md](docs/GEO-SEO.es.md)

## Licencia

[MIT](LICENSE)
