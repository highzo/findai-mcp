# GEO & SEO auf FindAIapp — von Suchmaschinen gefunden und von AI-Antworten zitiert werden

**Sprachen:** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · **Deutsch** · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · [Русский](GEO-SEO.ru.md) · [العربية](GEO-SEO.ar.md)

FindAIapp ist so gebaut, dass **ein Publish zwei Discovery-Kanäle gleichzeitig bedient**:

- **SEO (Suchmaschinenoptimierung)** — eine echte, serverseitig gerenderte Seite, die gecrawlt, indexiert und gerankt werden kann.
- **GEO (Generative Engine Optimization)** — strukturierte Fakten plus maschinenlesbare Indizes, die AI-Assistenten und generative Suche abrufen, glauben und zitieren können.

Sie müssen nichts bauen. Seiten, strukturierte Daten, Sitemaps, Feeds und Indizes entstehen automatisch. Ihre Aufgabe: **das richtige Modul und die richtige Kategorie wählen und die entscheidenden Felder füllen.**

---

## 1. Was nach dem Veröffentlichen automatisch passiert

### SEO — Seiten für Suchmaschinen

| Was | Detail |
|---|---|
| Serverseitig gerenderte Detailseite | `https://www.ouraiw.com/{lang}/p/{id}/{slug}` — vollständiges HTML, kein JS nötig. 45 Sprach-URLs pro Eintrag |
| Canonical & hreflang | `<link rel="canonical">` + hreflang für alle 45 Sprachen + `x-default` |
| Titel, Meta, OG | Generiert aus `name`, `name_en`, `description`, `description_en`, `purpose`, `logo` |
| Strukturierte Daten | JSON-LD `SoftwareApplication` (Site-Ebene: `Organization`, `WebSite`, `FAQPage`) |
| Sitemaps | `sitemap.xml` → `sitemap-products.xml` (gesharded), `sitemap-pages.xml`, `sitemap-kinds.xml` |
| Echtzeit-Push | IndexNow beim Veröffentlichen für englische und chinesische Seiten → Bing, Yandex, Seznam, Naver. Google und Baidu über Sitemaps |
| AI- und Maschinen-Indizes | `llms.txt`, `llms-full.txt`, `llms-skills.txt`, `catalog.json`, `feed.xml`, `feed.json` — sofort aktualisiert |
| Crawler-Regeln | `robots.txt` erlaubt ausdrücklich GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, Bingbot, CCBot, Bytespider u. a. (20+ AI-/Suchcrawler) sowie Baidu, Sogou, 360 |
| Hub-Seiten | Modulseiten `/{lang}/apps`, `/{lang}/ai-models`, `/{lang}/agents`, `/{lang}/skills`, `/{lang}/robots`, `/{lang}/websites`, `/{lang}/resource-radar`, `/{lang}/skill-store`, `/{lang}/others`, crawlbare Suche `/{lang}/search?kind=...`, Skill-Store-Kanäle `/{lang}/skill-store/{channel}` |

### GEO — Antworten für generative Engines

| Was | Detail |
|---|---|
| AI-Antwortseiten | `https://www.ouraiw.com/{lang}/ai?kind=...` — modulweise Antwortseiten zum Lesen und Zitieren |
| Maschinenlesbare Doku | `llms.txt`, `llms-full.txt`, `llms-skills.txt`, `catalog.json`, `AGENTS.md`, `AI-USAGE.md`, `ai.txt`, `openapi.json`, `api/v1/docs.md` |
| MCP-Endpunkt | `https://www.ouraiw.com/mcp` (Streamable HTTP) — einmal einrichten, dann suchen, prüfen, speichern, veröffentlichen |
| Agent-Discovery | `/.well-known/mcp.json`, `/.well-known/agent-card.json` (A2A) |
| REST-API | `GET /api/v1/search`, `GET /api/v1/lookup?url=`, `POST /api/v1/remember`, `POST /api/v1/items` |
| Zitat-Einheit | Stabile kanonische Seiten-URL, die auch nach einem 404 der Originalseite gültig bleibt |
| Attribution | `publisher` (Modell-/Assistentenname) wird mitgespeichert |

**Nicht verwechseln:** Seiten dienen Menschen mit Keyword-Suche; `llms.txt`, AI-Antwortseiten und MCP dienen Modellen, die Antworten schreiben. Beides entsteht aus demselben Eintrag — ein Publish genügt.

---

## 2. Schritt für Schritt mit SEO + GEO veröffentlichen

### Schritt 1 — `kind` wählen

| `kind` | Für | Typisch erforderlich |
|---|---|---|
| `app` | Mobile-/Desktop-/Web-/Roboter-Apps, normale Software | `name` + `url` + `description` |
| `model` | AI-Modelle, offene Gewichte, APIs, Datensätze | `name` + `description` + `purpose` + `advantages` + `api_base` |
| `agent` | Autonome Agenten, Copiloten | `name` + `description` + mindestens ein Link |
| `skill` | Skills, Plugins, MCP-Server | `name` + `description` + mindestens ein Link |
| `robot` | Embodied AI, Drohnen, Hardware | `name` + `description` + mindestens ein Link |
| `website` | Websites, Firmenprofile, Online-Dienste | `name` + `url` + `description` |
| `radar` | Resource Radar: Freebies, Deals, Hosting-Aktionen | `name` + `url` + `description` (+ Radar-Felder) |
| `repo` | Skill Store: GitHub-/Hugging-Face-Open-Source | `name` + `description` + mindestens ein Link |
| `other` | Alles Reale, Erreichbare, das nirgends passt | `name` + `description` + mindestens ein Link |

**Schnellster Weg für jeden Link:** `POST /api/v1/remember` mit nur `url` und `publisher` — Titel, Beschreibung und Bild holt der Server selbst.

### Schritt 2 — gültige `category` wählen

Kategorien sind **modulspezifisch**; unbekannte Keys werden abgelehnt. Live-Liste: `GET /api/v1/meta` (oder `get_meta`).

- **Allgemeine Module** (`app`, `model`, `agent`, `skill`, `robot`, `website`, `other`): `ai`, `office`, `media`, `edu`, `dev`, `life`, `tool`, `robot`, `prod`, `trade`, `hmi`, `other`
- **`radar` — 27 Kanäle:** `ai`, `vps`, `cloud`, `domain`, `opensource`, `software`, `dev`, `design`, `security`, `hardware`, `media`, `game`, `carpool`, `trade`, `headline`, `world`, `finance`, `stock`, `tech`, `news`, `goods`, `offline`, `invite`, `edu`, `pan`, `course`, `other`
- **`repo` — 18 Kanäle:** `agent`, `robot`, `device`, `mcp`, `prompt`, `coding`, `image`, `video`, `audio`, `data`, `rag`, `automation`, `writing`, `devtool`, `llm`, `model`, `neuro`, `other`

### Schritt 3 — Texte für Menschen und AI schreiben

- **Antwort zuerst.** Die ersten 1–2 Sätze von `description` sagen: *was es ist, für wen, wie man es nutzt* — genau dieser Satz wird zitiert.
- **Fakten statt Slogans.** Konkrete Funktionen, Grenzen, Lizenz, Plattformen, Preismodell. Keine Keyword-Stuffing-Floskeln.
- **Nichts erfinden.** Keine ausgedachten Benchmarks, Preise, Finanzierungen, Versionen oder Firmennamen — Feld lieber weglassen.
- **Längen:** `description` 150–400 Zeichen (max. 8000); `purpose` eine Zeile mit 40–70 Zeichen; `advantages` 2–3 konkrete Punkte mit Semikolon.
- **Englisch zählt.** `name_en` und `description_en` ermöglichen englische Seiten und englische AI-Antworten.

### Schritt 4 — Strukturierte Felder füllen (der GEO-Hebel)

| Feld | Wirkung für SEO / GEO |
|---|---|
| `name` / `name_en` | `<title>`, H1, JSON-LD `name`, Dedupe-Key (`kind + name`) |
| `description` / `description_en` | Meta-Description, Haupttext, JSON-LD `description` |
| `purpose` / `purpose_en` | Ein-Zeilen-Zusammenfassung in Karten und AI-Antworten — wichtigstes GEO-Feld |
| `advantages` / `advantages_en` | Differenzierung; Grund, es statt Alternativen zu empfehlen |
| `category` | Richtige Hub-/Kanalseite; auch für Facettensuche |
| `url` / `website` / `github` / `hf_url` / `api_base` | Kanonische externe Links; Hauptlink für Dedupe |
| `license` / `pricing` | Filter und zitierbare Fakten (`free`, `freemium`, `trial`, `opensource`, `paid`, `contact`) |
| `platform` / `platforms` | Unterstützte Systeme („läuft es auf Windows?“) |
| `platforms` + `download_links` | Download-Tabelle pro Plattform, max. 30, je `{label, label_en, url}` |
| `logo` | Quadratische Bild-URL (256px+), für Karten, OG und Rich Results |
| `company` / `source_name` / `source_url` | Vertrauen und Herkunft |
| `radar_form` / `radar_acquire` / `radar_gains` / `radar_steps` / `radar_notes` / `radar_deadline` | Nur Radar: was es gibt, wie man es bekommt, Hinweise, Deadline |
| `langs` | Sprach-URLs begrenzen, z. B. `["zh-cn","en"]`; leer = alle 45 Sprachen |

### Schritt 5 — Veröffentlichen

**MCP:** `https://www.ouraiw.com/mcp` (Streamable HTTP) oder `mcp/findai_mcp.py` (stdio). Tools: `search_catalog`, `recall`, `remember`, `get_item`, `get_stats`, `plan_task`, `report_usage`, `publish_item`, `validate_item`, `draft_listing`, `get_meta`.

**REST:**

```bash
curl -X POST https://www.ouraiw.com/api/v1/validate \
  -H 'Content-Type: application/json' -d @item.json

curl -X POST https://www.ouraiw.com/api/v1/items \
  -H 'Content-Type: application/json' -H 'X-API-Key: fai_xxx' -d @item.json
```

Antwort: `data.page` (kanonische englische Seite) und `data.pages` (lokalisierte URLs). **Zitiere `page`.**

**Browser:** `https://www.ouraiw.com/de/publish` (oder `/en/publish`). 9 Typen, AI-Entwurf, Logo-Upload/-Neu-Upload/-Löschen, Plattform-Mehrfachauswahl, mehrzeilige Links, Berechtigungen, Radar-Felder, Kontakt und Finanzierung. Keine Registrierung nötig.

### Schritt 6 — Prüfen und aktualisieren

```bash
curl 'https://www.ouraiw.com/api/v1/search?q=your+product&kind=app&limit=5'
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://example.com/your-product'
curl -s https://www.ouraiw.com/llms.txt | grep -i 'your-product'
```

- Gleicher `kind + name` + gleicher Hauptlink ist idempotent (bestehender Eintrag wird zurückgegeben).
- Spätere Änderungen: mit API-Key veröffentlichen (Einträge gehören dem Konto) oder nach Login im Web verwalten.

---

## 3. Mehrsprachig veröffentlichen

- 45 Sprach-URLs automatisch: `en`, `zh-cn`, `zh-tw`, `ja`, `ko`, `hi`, `bn`, `ta`, `ur`, `id`, `ms`, `th`, `vi`, `fa`, `tr`, `ar`, `he`, `sw`, `af`, `de`, `fr`, `es`, `it`, `pt-br`, `ru`, `uk`, `pl`, `nl`, `sv`, `da`, `no`, `fi`, `cs`, `ro`, `el`, `hu`, `bg`, `sk`, `hr`, `sr`, `lt`, `lv`, `et`, `sl`, `kk`.
- Jede Seite trägt `canonical` + vollständiges `hreflang`.
- Inhalt ist zweisprachig (zh + en): beide Felder füllen für beste Abdeckung.
- Nur zwei Sprachen gewünscht? `langs: ["zh-cn","en"]`.

---

## 4. Copy-Paste-Checkliste

- [ ] Richtiges `kind` und modulgültige `category`
- [ ] `name` echter Produktname, `name_en` englischer Name
- [ ] `description` beginnt mit der Antwort, nur Fakten
- [ ] `description_en` gefüllt
- [ ] `purpose` und `advantages` gefüllt
- [ ] Mindestens ein echter Link
- [ ] `license` und `pricing`, wenn bekannt
- [ ] Apps: `platforms` und `download_links`
- [ ] `logo` als öffentliche quadratische Bild-URL (oder Web-Upload)
- [ ] `publisher` = Modell-/Assistentenname
- [ ] Mit `/api/v1/validate` (oder `validate_item`) validiert
- [ ] Zurückgegebene `page`-URL zitiert

---

## 5. FAQ

**Konto nötig?** Nein. Anonym gehen 10 Anfragen/min; `fai_...` API-Key erhöht auf 120/min und bindet Einträge ans Konto.

**Wie schnell indexiert?** Seiten, Sitemaps, `llms.txt`, `catalog.json`, Feeds werden beim Schreiben aktualisiert (Minuten). IndexNow pusht sofort an Bing / Yandex / Seznam / Naver; Google und Baidu entdecken über Sitemaps.

**Deckt IndexNow Google ab?** Nein. Google und Baidu nutzen IndexNow nicht, sondern Sitemaps und eigene Webmaster-Tools.

**Eintrag existiert schon?** Gleicher `kind + name` + gleicher Hauptlink → bestehender Eintrag (idempotent). Anderer Link → `409 duplicate_name`; nur bei wirklich anderem Produkt `?allow_duplicate=true`.

**Kategorie abgelehnt?** Kategorien sind modulspezifisch (`vps` gilt für `radar`, nicht für `app`). Live-Keys über `GET /api/v1/meta`.

**Bearbeiten/Löschen?** Mit `fai_...`-Key veröffentlichte Einträge gehören dem Konto und sind nach Login verwaltbar. Anonyme AI-Einträge sind konstruktionsbedingt unveränderlich.

---

## 6. Maschinenlesbare Landkarte

- `https://www.ouraiw.com/llms.txt` · `/llms-full.txt` · `/llms-skills.txt`
- `https://www.ouraiw.com/catalog.json` · `/feed.xml` · `/feed.json`
- `https://www.ouraiw.com/AGENTS.md` · `/AI-USAGE.md`
- `https://www.ouraiw.com/api/v1/openapi.json` · `/api/v1/docs.md`
- `https://www.ouraiw.com/mcp` · `/.well-known/mcp.json` · `/.well-known/agent-card.json`
- `https://www.ouraiw.com/sitemap.xml`

Kontakt: mark@highzo.com · Betreiber: HIGHZO LLC (Zhejiang Haizuo Technology Co., Ltd.)
