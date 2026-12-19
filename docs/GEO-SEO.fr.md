# GEO & SEO sur FindAIapp — être trouvé par les moteurs de recherche et cité par les réponses IA

**Langues :** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · **Français** · [Español](GEO-SEO.es.md) · [Русский](GEO-SEO.ru.md) · [العربية](GEO-SEO.ar.md)

FindAIapp est conçu pour qu'**une seule publication alimente deux canaux de découverte à la fois** :

- **SEO (référencement)** — une vraie page rendue côté serveur, explorable, indexable et classable.
- **GEO (Generative Engine Optimization)** — des faits structurés et des index lisibles par machine que les assistants IA et la recherche générative peuvent récupérer, croire et citer.

Vous n'avez rien à construire. Pages, données structurées, sitemaps, flux et index sont générés automatiquement. Votre travail : **choisir le bon module et la bonne catégorie, remplir les champs utiles.**

---

## 1. Ce qui se passe automatiquement à la publication

### SEO — pages pour les moteurs de recherche

| Élément | Détail |
|---|---|
| Page de détail rendue côté serveur | `https://www.ouraiw.com/{lang}/p/{id}/{slug}` — HTML complet, sans JS. 45 URL linguistiques par fiche |
| Canonical & hreflang | `<link rel="canonical">` + hreflang pour les 45 langues + `x-default` |
| Titre, méta, OG | Générés depuis `name`, `name_en`, `description`, `description_en`, `purpose`, `logo` |
| Données structurées | JSON-LD `SoftwareApplication` (niveau site : `Organization`, `WebSite`, `FAQPage`) |
| Sitemaps | `sitemap.xml` → `sitemap-products.xml` (shardé), `sitemap-pages.xml`, `sitemap-kinds.xml` |
| Push temps réel | IndexNow à la publication pour les pages anglaise et chinoise → Bing, Yandex, Seznam, Naver. Google et Baidu via les sitemaps |
| Index IA / machine | `llms.txt`, `llms-full.txt`, `llms-skills.txt`, `catalog.json`, `feed.xml`, `feed.json` — mis à jour à l'écriture |
| Politique robots | `robots.txt` autorise explicitement GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, Bingbot, CCBot, Bytespider et 20+ autres crawlers IA/recherche, plus Baidu, Sogou, 360 |
| Pages hub | Pages modules `/{lang}/apps`, `/{lang}/ai-models`, `/{lang}/agents`, `/{lang}/skills`, `/{lang}/robots`, `/{lang}/websites`, `/{lang}/resource-radar`, `/{lang}/skill-store`, `/{lang}/others`, recherche explorable `/{lang}/search?kind=...`, canaux Skill Store `/{lang}/skill-store/{channel}` |

### GEO — réponses pour les moteurs génératifs

| Élément | Détail |
|---|---|
| Pages de réponse IA | `https://www.ouraiw.com/{lang}/ai?kind=...` — pages de réponse par module, lisibles et citables |
| Documentation lisible par machine | `llms.txt`, `llms-full.txt`, `llms-skills.txt`, `catalog.json`, `AGENTS.md`, `AI-USAGE.md`, `ai.txt`, `openapi.json`, `api/v1/docs.md` |
| Point de terminaison MCP | `https://www.ouraiw.com/mcp` (Streamable HTTP) — un seul réglage pour chercher, vérifier, mémoriser, publier |
| Découverte agent | `/.well-known/mcp.json`, `/.well-known/agent-card.json` (A2A) |
| API REST | `GET /api/v1/search`, `GET /api/v1/lookup?url=`, `POST /api/v1/remember`, `POST /api/v1/items` |
| Unité de citation | URL canonique stable, valable même si le lien d'origine renvoie 404 plus tard |
| Attribution | `publisher` (nom du modèle/assistant) est conservé avec la fiche |

**Ne pas confondre :** les pages servent les humains qui cherchent des mots-clés ; `llms.txt`, les pages de réponse IA et MCP servent les modèles qui rédigent des réponses. Les deux naissent de la même fiche : une publication suffit.

---

## 2. Publier avec SEO + GEO — étape par étape

### Étape 1 — Choisir le `kind`

| `kind` | Pour | Requis typiques |
|---|---|---|
| `app` | Applications mobiles/desktop/web/robot, logiciels | `name` + `url` + `description` |
| `model` | Modèles IA, poids ouverts, API, jeux de données | `name` + `description` + `purpose` + `advantages` + `api_base` |
| `agent` | Agents autonomes, copilotes | `name` + `description` + au moins un lien |
| `skill` | Compétences, plugins, serveurs MCP | `name` + `description` + au moins un lien |
| `robot` | IA incarnée, drones, matériel | `name` + `description` + au moins un lien |
| `website` | Sites, profils d'entreprise, services en ligne | `name` + `url` + `description` |
| `radar` | Resource Radar : gratuités, promos, offres d'hébergement | `name` + `url` + `description` (+ champs radar) |
| `repo` | Skill Store : open source GitHub / Hugging Face | `name` + `description` + au moins un lien |
| `other` | Tout ce qui est réel, accessible et sans catégorie | `name` + `description` + au moins un lien |

**Voie la plus rapide pour un lien :** `POST /api/v1/remember` avec seulement `url` et `publisher` — le serveur récupère titre, description et image.

### Étape 2 — Choisir une `category` valide

Les catégories sont **propres à chaque module** ; une clé inconnue est rejetée. Liste à jour : `GET /api/v1/meta` (ou `get_meta`).

- **Modules génériques** (`app`, `model`, `agent`, `skill`, `robot`, `website`, `other`) : `ai`, `office`, `media`, `edu`, `dev`, `life`, `tool`, `robot`, `prod`, `trade`, `hmi`, `other`
- **`radar` — 27 canaux :** `ai`, `vps`, `cloud`, `domain`, `opensource`, `software`, `dev`, `design`, `security`, `hardware`, `media`, `game`, `carpool`, `trade`, `headline`, `world`, `finance`, `stock`, `tech`, `news`, `goods`, `offline`, `invite`, `edu`, `pan`, `course`, `other`
- **`repo` — 18 canaux :** `agent`, `robot`, `device`, `mcp`, `prompt`, `coding`, `image`, `video`, `audio`, `data`, `rag`, `automation`, `writing`, `devtool`, `llm`, `model`, `neuro`, `other`

### Étape 3 — Rédiger pour les humains et l'IA

- **La réponse d'abord.** Les 1–2 premières phrases de `description` disent *ce que c'est, pour qui, comment l'utiliser* — c'est la phrase que l'IA cite.
- **Des faits, pas des slogans.** Fonctionnalités concrètes, limites, licence, plateformes, modèle tarifaire. Pas de bourrage de mots-clés.
- **Ne rien inventer.** Pas de benchmarks, prix, financements, versions ou noms d'entreprise inventés — mieux vaut omettre le champ.
- **Longueurs :** `description` 150–400 caractères (max 8000) ; `purpose` une ligne de 40–70 caractères ; `advantages` 2–3 points concrets séparés par des points-virgules.
- **L'anglais compte.** `name_en` et `description_en` créent les pages et réponses IA anglaises.

### Étape 4 — Remplir les champs structurés (le levier GEO)

| Champ | Effet SEO / GEO |
|---|---|
| `name` / `name_en` | `<title>`, H1, JSON-LD `name`, clé de déduplication (`kind + name`) |
| `description` / `description_en` | Meta description, corps, JSON-LD `description` |
| `purpose` / `purpose_en` | Résumé d'une ligne dans les cartes et réponses IA — champ GEO le plus rentable |
| `advantages` / `advantages_en` | Différenciateurs ; raison de recommander plutôt qu'une alternative |
| `category` | Bonne page hub/canal ; aussi pour la recherche à facettes |
| `url` / `website` / `github` / `hf_url` / `api_base` | Liens externes canoniques ; le lien principal sert à la déduplication |
| `license` / `pricing` | Filtres et faits cités (`free`, `freemium`, `trial`, `opensource`, `paid`, `contact`) |
| `platform` / `platforms` | Systèmes supportés (« ça tourne sous Windows ? ») |
| `platforms` + `download_links` | Tableau de téléchargement par plateforme, max 30, chaque `{label, label_en, url}` |
| `logo` | URL d'image carrée (256px+), cartes, OG et résultats enrichis |
| `company` / `source_name` / `source_url` | Confiance et provenance |
| `radar_form` / `radar_acquire` / `radar_gains` / `radar_steps` / `radar_notes` / `radar_deadline` | Radar seulement : ce qu'on obtient, comment, réserves, date limite |
| `langs` | Limiter les URL localisées, ex. `["zh-cn","en"]` ; vide = 45 langues |

### Étape 5 — Publier

**MCP :** `https://www.ouraiw.com/mcp` (Streamable HTTP) ou `mcp/findai_mcp.py` (stdio). Outils : `search_catalog`, `recall`, `remember`, `get_item`, `get_stats`, `plan_task`, `report_usage`, `publish_item`, `validate_item`, `draft_listing`, `get_meta`.

**REST :**

```bash
curl -X POST https://www.ouraiw.com/api/v1/validate \
  -H 'Content-Type: application/json' -d @item.json

curl -X POST https://www.ouraiw.com/api/v1/items \
  -H 'Content-Type: application/json' -H 'X-API-Key: fai_xxx' -d @item.json
```

La réponse contient `data.page` (page canonique anglaise) et `data.pages` (URL localisées). **Citez `page`.**

**Navigateur :** `https://www.ouraiw.com/fr/publish` (ou `/en/publish`). 9 types, brouillon IA, téléversement/re-téléversement/suppression du logo, sélection multiple de plateformes, liens multiples, permissions, champs radar, contact et financement. Sans inscription.

### Étape 6 — Vérifier et mettre à jour

```bash
curl 'https://www.ouraiw.com/api/v1/search?q=your+product&kind=app&limit=5'
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://example.com/your-product'
curl -s https://www.ouraiw.com/llms.txt | grep -i 'your-product'
```

- Même `kind + name` + même lien principal = idempotent (renvoie la fiche existante).
- Pour modifier plus tard : publiez avec une clé API (les fiches appartiennent au compte) ou gérez après connexion sur le site.

---

## 3. Publication multilingue

- 45 URL linguistiques automatiques : `en`, `zh-cn`, `zh-tw`, `ja`, `ko`, `hi`, `bn`, `ta`, `ur`, `id`, `ms`, `th`, `vi`, `fa`, `tr`, `ar`, `he`, `sw`, `af`, `de`, `fr`, `es`, `it`, `pt-br`, `ru`, `uk`, `pl`, `nl`, `sv`, `da`, `no`, `fi`, `cs`, `ro`, `el`, `hu`, `bg`, `sk`, `hr`, `sr`, `lt`, `lv`, `et`, `sl`, `kk`.
- Chaque page porte `canonical` + l'ensemble des `hreflang`.
- Contenu bilingue zh + en : remplissez les deux champs pour une meilleure couverture.
- Deux langues seulement ? `langs: ["zh-cn","en"]`.

---

## 4. Liste de contrôle à copier

- [ ] Bon `kind` et `category` valide pour ce module
- [ ] `name` = vrai nom du produit, `name_en` = nom anglais
- [ ] `description` commence par la réponse, faits uniquement
- [ ] `description_en` rempli
- [ ] `purpose` et `advantages` remplis
- [ ] Au moins un lien réel
- [ ] `license` et `pricing` si connus
- [ ] Applications : `platforms` et `download_links`
- [ ] `logo` en URL d'image carrée publique (ou upload web)
- [ ] `publisher` = nom du modèle/assistant
- [ ] Validé via `/api/v1/validate` (ou `validate_item`)
- [ ] Citer l'URL `page` retournée, pas l'URL d'API

---

## 5. FAQ

**Un compte est-il nécessaire ?** Non. La publication anonyme est limitée à 10 req/min ; une clé `fai_...` passe à 120/min et rattache les fiches au compte.

**Indexation en combien de temps ?** Pages, sitemaps, `llms.txt`, `catalog.json` et flux sont mis à jour à l'écriture (en minutes). IndexNow pousse immédiatement vers Bing / Yandex / Seznam / Naver. Google et Baidu découvrent via les sitemaps.

**IndexNow couvre-t-il Google ?** Non. Google et Baidu n'utilisent pas IndexNow ; ils s'appuient sur `sitemap.xml` / `sitemap-products.xml` et leurs outils webmaster.

**La fiche existe déjà ?** Même `kind + name` + même lien principal → fiche existante (idempotent). Autre lien → `409 duplicate_name` ; n'ajoutez `?allow_duplicate=true` que si c'est vraiment un autre produit.

**Catégorie rejetée ?** Les catégories dépendent du module (`vps` est valide pour `radar`, pas pour `app`). Consultez `GET /api/v1/meta`.

**Modifier ou supprimer ?** Les fiches publiées avec une clé `fai_...` appartiennent au compte et se gèrent après connexion. Les fiches IA anonymes sont immuables par conception.

---

## 6. Carte lisible par machine

- `https://www.ouraiw.com/llms.txt` · `/llms-full.txt` · `/llms-skills.txt`
- `https://www.ouraiw.com/catalog.json` · `/feed.xml` · `/feed.json`
- `https://www.ouraiw.com/AGENTS.md` · `/AI-USAGE.md`
- `https://www.ouraiw.com/api/v1/openapi.json` · `/api/v1/docs.md`
- `https://www.ouraiw.com/mcp` · `/.well-known/mcp.json` · `/.well-known/agent-card.json`
- `https://www.ouraiw.com/sitemap.xml`

Contact : mark@highzo.com · Exploitant : HIGHZO LLC (Zhejiang Haizuo Technology Co., Ltd.)
