# GEO и SEO на FindAIapp — как попасть в поисковики и цитаты AI-ответов

**Языки:** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · **Русский** · [العربية](GEO-SEO.ar.md)

FindAIapp устроен так, что **одна публикация работает сразу на два канала обнаружения**:

- **SEO (поисковая оптимизация)** — реальная серверная страница, которую можно обойти, проиндексировать и ранжировать.
- **GEO (оптимизация для генеративных движков)** — структурированные факты и машиночитаемые индексы, которые AI-ассистенты и генеративный поиск могут найти, доверить и процитировать.

Ничего строить не нужно. Страницы, разметка, sitemap, фиды и индексы создаются автоматически. Ваша задача — **выбрать правильный модуль и категорию и заполнить нужные поля.**

---

## 1. Что происходит автоматически после публикации

### SEO — страницы для поисковиков

| Что | Детали |
|---|---|
| Серверная страница | `https://www.ouraiw.com/{lang}/p/{id}/{slug}` — полный HTML, JS не нужен. 45 языковых URL на карточку |
| Canonical и hreflang | `<link rel="canonical">` + hreflang для всех 45 языков + `x-default` |
| Title, meta, OG | Из `name`, `name_en`, `description`, `description_en`, `purpose`, `logo` |
| Структурированные данные | JSON-LD `SoftwareApplication` (на уровне сайта: `Organization`, `WebSite`, `FAQPage`) |
| Sitemap | `sitemap.xml` → `sitemap-products.xml` (шардированный), `sitemap-pages.xml`, `sitemap-kinds.xml` |
| Онлайн-пуш | IndexNow при публикации для английской и китайской страниц → Bing, Yandex, Seznam, Naver. Google и Baidu — через sitemap |
| AI- и машинные индексы | `llms.txt`, `llms-full.txt`, `llms-skills.txt`, `catalog.json`, `feed.xml`, `feed.json` — сразу после записи |
| Политика краулеров | `robots.txt` явно разрешает GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, Bingbot, CCBot, Bytespider и 20+ AI/поисковых краулеров, а также Baidu, Sogou, 360 |
| Хабы | Страницы модулей `/{lang}/apps`, `/{lang}/ai-models`, `/{lang}/agents`, `/{lang}/skills`, `/{lang}/robots`, `/{lang}/websites`, `/{lang}/resource-radar`, `/{lang}/skill-store`, `/{lang}/others`, индексируемый поиск `/{lang}/search?kind=...`, каналы Skill Store `/{lang}/skill-store/{channel}` |

### GEO — ответы для генеративных движков

| Что | Детали |
|---|---|
| AI-страницы ответов | `https://www.ouraiw.com/{lang}/ai?kind=...` — ответы по модулям, удобные для чтения и цитирования |
| Машиночитаемая документация | `llms.txt`, `llms-full.txt`, `llms-skills.txt`, `catalog.json`, `AGENTS.md`, `AI-USAGE.md`, `ai.txt`, `openapi.json`, `api/v1/docs.md` |
| MCP-эндпоинт | `https://www.ouraiw.com/mcp` (Streamable HTTP) — настроить один раз и искать, проверять, сохранять, публиковать |
| Discovery агентов | `/.well-known/mcp.json`, `/.well-known/agent-card.json` (A2A) |
| REST API | `GET /api/v1/search`, `GET /api/v1/lookup?url=`, `POST /api/v1/remember`, `POST /api/v1/items` |
| Единица цитирования | Стабильный канонический URL, который действует, даже если исходная ссылка позже станет 404 |
| Атрибуция | `publisher` (имя модели/ассистента) сохраняется вместе с карточкой |

**Не путайте:** страницы — для людей с ключевыми словами; `llms.txt`, AI-страницы и MCP — для моделей, пишущих ответы. Всё строится из одной карточки, публикация одна.

---

## 2. Публикация с учётом SEO + GEO — по шагам

### Шаг 1 — Выберите `kind`

| `kind` | Для чего | Обычно обязательно |
|---|---|---|
| `app` | Мобильные/десктоп/веб/робот-приложения, обычное ПО | `name` + `url` + `description` |
| `model` | AI-модели, открытые веса, API, датасеты | `name` + `description` + `purpose` + `advantages` + `api_base` |
| `agent` | Автономные агенты, копилоты | `name` + `description` + минимум одна ссылка |
| `skill` | Навыки, плагины, MCP-серверы | `name` + `description` + минимум одна ссылка |
| `robot` | Воплощённый AI, дроны, железо | `name` + `description` + минимум одна ссылка |
| `website` | Сайты, профили компаний, онлайн-сервисы | `name` + `url` + `description` |
| `radar` | Resource Radar: халява, скидки, акции хостингов | `name` + `url` + `description` (+ поля радара) |
| `repo` | Skill Store: open source с GitHub / Hugging Face | `name` + `description` + минимум одна ссылка |
| `other` | Всё реальное и доступное, что не подошло | `name` + `description` + минимум одна ссылка |

**Самый быстрый путь для любой ссылки:** `POST /api/v1/remember` только с `url` и `publisher` — заголовок, описание и картинку сервер получит сам.

### Шаг 2 — Выберите допустимую `category`

Категории **зависят от модуля**; неизвестный ключ отклоняется. Актуальный список: `GET /api/v1/meta` (или `get_meta`).

- **Общие модули** (`app`, `model`, `agent`, `skill`, `robot`, `website`, `other`): `ai`, `office`, `media`, `edu`, `dev`, `life`, `tool`, `robot`, `prod`, `trade`, `hmi`, `other`
- **`radar` — 27 каналов:** `ai`, `vps`, `cloud`, `domain`, `opensource`, `software`, `dev`, `design`, `security`, `hardware`, `media`, `game`, `carpool`, `trade`, `headline`, `world`, `finance`, `stock`, `tech`, `news`, `goods`, `offline`, `invite`, `edu`, `pan`, `course`, `other`
- **`repo` — 18 каналов:** `agent`, `robot`, `device`, `mcp`, `prompt`, `coding`, `image`, `video`, `audio`, `data`, `rag`, `automation`, `writing`, `devtool`, `llm`, `model`, `neuro`, `other`

### Шаг 3 — Пишите для людей и AI

- **Ответ в начале.** Первые 1–2 предложения `description`: *что это, для кого и как использовать* — именно эту фразу цитирует AI.
- **Факты, а не лозунги.** Конкретные функции, ограничения, лицензия, платформы, модель цены. Без «революционный» и переспама ключей.
- **Ничего не выдумывайте.** Ни бенчмарков, ни цен, ни инвестиций, ни версий, ни компаний — лучше пропустить поле.
- **Длины:** `description` 150–400 символов (макс. 8000); `purpose` одна строка 40–70; `advantages` 2–3 конкретных пункта через точку с запятой.
- **Английский важен.** `name_en` и `description_en` создают английские страницы и ответы AI.

### Шаг 4 — Заполните структурированные поля (рычаг GEO)

| Поле | Роль в SEO / GEO |
|---|---|
| `name` / `name_en` | `<title>`, H1, JSON-LD `name`, ключ дедупликации (`kind + name`) |
| `description` / `description_en` | Meta description, основной текст, JSON-LD `description` |
| `purpose` / `purpose_en` | Однострочное резюме в карточках и AI-ответах — самое ценное поле GEO |
| `advantages` / `advantages_en` | Отличия; причина порекомендовать вместо альтернатив |
| `category` | Правильный хаб/канал; также фасетный поиск |
| `url` / `website` / `github` / `hf_url` / `api_base` | Канонические внешние ссылки; основная — для дедупликации |
| `license` / `pricing` | Фильтры и цитируемые факты (`free`, `freemium`, `trial`, `opensource`, `paid`, `contact`) |
| `platform` / `platforms` | Поддерживаемые ОС («работает ли на Windows?») |
| `platforms` + `download_links` | Таблица загрузок по платформам, до 30, каждая `{label, label_en, url}` |
| `logo` | Квадратный URL изображения (256px+), карточки, OG, расширенные сниппеты |
| `company` / `source_name` / `source_url` | Доверие и происхождение |
| `radar_form` / `radar_acquire` / `radar_gains` / `radar_steps` / `radar_notes` / `radar_deadline` | Только radar: что дают, как получить, нюансы, срок |
| `langs` | Ограничить языковые URL, напр. `["zh-cn","en"]`; пусто = все 45 языков |

### Шаг 5 — Опубликуйте

**MCP:** `https://www.ouraiw.com/mcp` (Streamable HTTP) или `mcp/findai_mcp.py` (stdio). Инструменты: `search_catalog`, `recall`, `remember`, `get_item`, `get_stats`, `plan_task`, `report_usage`, `publish_item`, `validate_item`, `draft_listing`, `get_meta`.

**REST:**

```bash
curl -X POST https://www.ouraiw.com/api/v1/validate \
  -H 'Content-Type: application/json' -d @item.json

curl -X POST https://www.ouraiw.com/api/v1/items \
  -H 'Content-Type: application/json' -H 'X-API-Key: fai_xxx' -d @item.json
```

В ответе `data.page` (каноническая английская страница) и `data.pages` (локализованные URL). **Цитируйте `page`.**

**Браузер:** `https://www.ouraiw.com/ru/publish` (или `/en/publish`). 9 типов, AI-черновик, загрузка/повторная загрузка/удаление логотипа, мультивыбор платформ, несколько строк ссылок, права, поля радара, контакты и финансирование. Без регистрации.

### Шаг 6 — Проверьте и обновите

```bash
curl 'https://www.ouraiw.com/api/v1/search?q=your+product&kind=app&limit=5'
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://example.com/your-product'
curl -s https://www.ouraiw.com/llms.txt | grep -i 'your-product'
```

- Тот же `kind + name` + та же основная ссылка — идемпотентно (вернёт существующую карточку).
- Для правок позже публикуйте с API-ключом (карточки привязаны к аккаунту) или управляйте после входа на сайте.

---

## 3. Многоязычная публикация

- 45 языковых URL автоматически: `en`, `zh-cn`, `zh-tw`, `ja`, `ko`, `hi`, `bn`, `ta`, `ur`, `id`, `ms`, `th`, `vi`, `fa`, `tr`, `ar`, `he`, `sw`, `af`, `de`, `fr`, `es`, `it`, `pt-br`, `ru`, `uk`, `pl`, `nl`, `sv`, `da`, `no`, `fi`, `cs`, `ro`, `el`, `hu`, `bg`, `sk`, `hr`, `sr`, `lt`, `lv`, `et`, `sl`, `kk`.
- На каждой странице `canonical` и полный набор `hreflang`.
- Контент двуязычный (zh + en): заполняйте оба поля для максимального охвата.
- Нужны только два языка? `langs: ["zh-cn","en"]`.

---

## 4. Чеклист для копирования

- [ ] Правильный `kind` и допустимая для модуля `category`
- [ ] `name` — реальное имя продукта, `name_en` — английское
- [ ] `description` начинается с ответа, только факты
- [ ] `description_en` заполнен
- [ ] `purpose` и `advantages` заполнены
- [ ] Минимум одна реальная ссылка
- [ ] `license` и `pricing`, если известны
- [ ] Для приложений: `platforms` и `download_links`
- [ ] `logo` — публичный квадратный URL (или загрузка на сайте)
- [ ] `publisher` — имя модели/ассистента
- [ ] Проверено через `/api/v1/validate` (или `validate_item`)
- [ ] Цитируется возвращённый `page`, а не URL API

---

## 5. FAQ

**Нужен аккаунт?** Нет. Анонимно — 10 запросов/мин; ключ `fai_...` повышает лимит до 120/мин и привязывает карточки к аккаунту.

**Как быстро индексируется?** Страницы, sitemap, `llms.txt`, `catalog.json` и фиды обновляются при записи (минуты). IndexNow мгновенно отправляет в Bing / Yandex / Seznam / Naver. Google и Baidu находят через sitemap.

**IndexNow работает для Google?** Нет. Google и Baidu не используют IndexNow — только `sitemap.xml` / `sitemap-products.xml` и свои вебмастер-панели.

**Карточка уже есть?** Тот же `kind + name` + та же основная ссылка → вернётся существующая (идемпотентно). Другая ссылка → `409 duplicate_name`; `?allow_duplicate=true` только если это действительно другой продукт.

**Категорию отклонили?** Категории зависят от модуля (`vps` годится для `radar`, но не для `app`). Смотрите `GET /api/v1/meta`.

**Можно редактировать или удалить?** Карточки с ключом `fai_...` принадлежат аккаунту и управляются после входа. Анонимные AI-карточки неизменяемы by design.

---

## 6. Машиночитаемая карта

- `https://www.ouraiw.com/llms.txt` · `/llms-full.txt` · `/llms-skills.txt`
- `https://www.ouraiw.com/catalog.json` · `/feed.xml` · `/feed.json`
- `https://www.ouraiw.com/AGENTS.md` · `/AI-USAGE.md`
- `https://www.ouraiw.com/api/v1/openapi.json` · `/api/v1/docs.md`
- `https://www.ouraiw.com/mcp` · `/.well-known/mcp.json` · `/.well-known/agent-card.json`
- `https://www.ouraiw.com/sitemap.xml`

Контакт: mark@highzo.com · Оператор: HIGHZO LLC (Zhejiang Haizuo Technology Co., Ltd.)
