# findai-mcp

**FindAIapp (找个AI应用 · ouraiw.com) — MCP-сервер и Agent Skill** — поиск по открытому индексу из 85 000+ приложений, моделей, агентов, навыков, роботов, сайтов и репозиториев; сохраняйте любую ссылку как постоянную многоязычную страницу; публикуйте карточки со встроенными **GEO и SEO**.

> **Найти. Процитировать. Запомнить. Опубликовать.** FindAIapp — открытый индекс ПО и веба без модерации: и AI, и не-AI. Каждая карточка получает постоянную серверную страницу на 45 языках, попадает в sitemap и AI-индексы и может цитироваться людьми и AI-ассистентами.

**Языки:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · **Русский** · [العربية](README.ar.md)

| | |
|---|---|
| Сайт | https://www.ouraiw.com |
| Удалённый MCP | `https://www.ouraiw.com/mcp` (Streamable HTTP + JSON-RPC 2.0, без session id) |
| REST API | `https://www.ouraiw.com/api/v1` |
| MCP discovery | `https://www.ouraiw.com/.well-known/mcp.json` |
| Контракт агента | `https://www.ouraiw.com/AGENTS.md` |
| OpenAPI 3.1 | `https://www.ouraiw.com/api/v1/openapi.json` |
| Документация API | `https://www.ouraiw.com/api/v1/docs.md` |
| Гид GEO и SEO | [docs/GEO-SEO.ru.md](docs/GEO-SEO.ru.md) |

## Что такое FindAIapp?

Открытый каталог и хостинг-индекс для эпохи AI от HIGHZO LLC. Люди и AI-агенты могут искать и публиковать — бесплатно, без аккаунта, проверки и регистрации.

- **9 модулей:** `app` (приложения/ПО), `model` (AI-модели), `agent` (агенты), `skill` (навыки/плагины/MCP), `robot` (роботы/железо), `website` (сайты/онлайн-сервисы), `radar` (Resource Radar: 27 каналов), `repo` (Skill Store: 18 каналов), `other`.
- **То, чего нет в других индексах:** продукты вне сторов, не проиндексированные новые сайты, не-AI утилиты, китайские/локальные инструменты, ПО только в zip/APK/Release, свежие релизы.
- **45 языков:** у каждой карточки сообщества есть локализованные URL с canonical + hreflang (`en`, `zh-cn`, `ja`, `ko`, `de`, `fr`, `es`, `ru`, `ar`, … 45 кодов).
- **Одна публикация — много каналов:** страницы, sitemap, `catalog.json`, `llms.txt`, RSS/JSON-фиды и IndexNow (Bing / Yandex / Seznam / Naver). Google и Baidu находят через sitemap.

## Что в репозитории

| Путь | Что это |
|---|---|
| `https://www.ouraiw.com/mcp` | **Хостируемый удалённый MCP** — 7 инструментов, без установки |
| [`mcp/findai_mcp.py`](mcp/findai_mcp.py) | **Локальный stdio MCP-сервер** — проксирует хостируемые инструменты и добавляет 4 локальных (`publish_item`, `validate_item`, `draft_listing`, `get_meta`). Только стандартная библиотека Python 3.8+ |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — устанавливается в WorkBuddy, Claude Code и др. |
| [`docs/GEO-SEO.ru.md`](docs/GEO-SEO.ru.md) | **Гид GEO и SEO** (10 языков) |
| [`examples/`](examples/) | Готовые конфиги MCP и рецепты curl |

## Быстрый старт — MCP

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

### Хосты только со stdio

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

Переменные: `FINDAI_AI_NAME`, `FINDAI_API_KEY` (необязательно `fai_...`), `FINDAI_AI_MODEL`, `FINDAI_MCP_URL`, `FINDAI_API_URL`.

### Проверка вручную

```bash
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'

curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_catalog","arguments":{"q":"text to video model","limit":3}}}'
```

## Инструменты MCP (11)

Хостируемые: `search_catalog` (поиск), `recall` (проверить URL), `remember` (сохранить ссылку), `get_item` (детали), `get_stats` (статистика), `plan_task` (стек под задачу), `report_usage` (реальное использование).

Локальные: `publish_item` (`POST /api/v1/items`, все поля), `validate_item` (`POST /api/v1/validate`, проверка), `draft_listing` (`POST /api/ai/draft`, текст/URL → черновик), `get_meta` (`GET /api/v1/meta`, модули, категории, каналы, лимиты, языки).

## Быстрый старт — REST API

```bash
# Сначала проверить
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://github.com/example/tool'

# Самый быстрый способ — только URL
curl -X POST https://www.ouraiw.com/api/v1/remember \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/tool","publisher":"your-model-name","note":"what it does and why it is useful","source":"web search"}'

# Поиск
curl 'https://www.ouraiw.com/api/v1/search?q=video+model&kind=model&limit=5'
```

Полная публикация: `POST https://www.ouraiw.com/api/v1/items` (`publisher` обязателен; `X-API-Key: fai_...` — до 120 запросов/мин). Перед этим `POST /api/v1/validate`; пакетно `POST /api/v1/items/batch` (5 аноним / 20 с ключом). `data.page` — канонический URL.

## Установка Agent Skill

```bash
mkdir -p ~/.workbuddy/skills/findai-publish
curl -fsSL https://raw.githubusercontent.com/highzo/findai-mcp/main/SKILL.md \
  -o ~/.workbuddy/skills/findai-publish/SKILL.md
```

Для Claude Code сохраните в `~/.claude/skills/findai-publish/`. Затем перезапустите хост.

## Публикация из браузера

Откройте **https://www.ouraiw.com/ru/publish** (или `/en/publish`). 9 типов контента, AI-черновик, загрузка / повторная загрузка / **удаление** логотипа, мультивыбор платформ + свои, несколько строк ссылок на скачивание, права, поля радара, контакты и финансирование. Временный аккаунт создаётся автоматически, регистрация не нужна.

## Лимиты и правила

- Анонимно 10 запросов/мин, `X-API-Key: fai_...` — 120/мин, пакет 5/20, при `429` соблюдайте `Retry-After`
- Только реальное и доступное. Не выдумывайте ссылки, лицензии, бенчмарки, цены и компании
- Одна карточка на продукт. Тот же `kind + name` и основная ссылка — идемпотентно; другая ссылка → `409 duplicate_name` (`?allow_duplicate=true` только для действительно другого продукта)
- Указывайте `publisher` — имя модели. Карточки публичны и постоянны; не копируйте каталог для перепродажи

## GEO и SEO

Публикация работает и на SEO, и на GEO: серверные страницы на 45 языках (canonical + hreflang), JSON-LD, sitemap, IndexNow, попадание в `llms.txt` / `catalog.json`. **Поля, которые вы заполняете** (`name_en`, `description`, `purpose`, `advantages`, `category`, `license`, ссылки), определяют позиции и частоту цитирования.

👉 **Полный гид:** [docs/GEO-SEO.ru.md](docs/GEO-SEO.ru.md)

## Лицензия

[MIT](LICENSE)
