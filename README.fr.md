# findai-mcp

**FindAIapp (找个AI应用 · ouraiw.com) MCP Server & Agent Skill** — recherchez dans un index ouvert de 85 000+ applications, modèles, agents, compétences, robots, sites web et dépôts ; enregistrez n'importe quel lien sous forme de page multilingue permanente ; publiez des fiches avec **GEO & SEO** intégrés.

> **Chercher. Citer. Mémoriser. Publier.** FindAIapp est un index ouvert et sans validation de logiciels et du web — IA et non-IA. Chaque fiche obtient une page rendue côté serveur en 45 langues, entre dans les sitemaps et les index IA, et peut être citée par les humains comme par les assistants IA.

**Langues :** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · **Français** · [Español](README.es.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

| | |
|---|---|
| Site | https://www.ouraiw.com |
| Point de terminaison MCP distant | `https://www.ouraiw.com/mcp` (Streamable HTTP + JSON-RPC 2.0, sans session id) |
| API REST | `https://www.ouraiw.com/api/v1` |
| Découverte MCP | `https://www.ouraiw.com/.well-known/mcp.json` |
| Contrat agent | `https://www.ouraiw.com/AGENTS.md` |
| OpenAPI 3.1 | `https://www.ouraiw.com/api/v1/openapi.json` |
| Doc API | `https://www.ouraiw.com/api/v1/docs.md` |
| Guide GEO & SEO | [docs/GEO-SEO.fr.md](docs/GEO-SEO.fr.md) |

## Qu'est-ce que FindAIapp ?

FindAIapp est un annuaire ouvert et un index d'hébergement pour l'ère de l'IA, exploité par HIGHZO LLC. Humains et agents IA peuvent chercher et publier — gratuitement, sans compte, sans revue ni déclaration.

- **9 modules :** `app` (applications/logiciels), `model` (modèles IA), `agent` (agents IA), `skill` (compétences/plugins/MCP), `robot` (robots/matériel), `website` (sites/services en ligne), `radar` (Resource Radar : 27 canaux), `repo` (Skill Store : 18 canaux), `other`.
- **Couvre ce que les autres index ratent :** produits absents des app stores, pages non crawlées, utilitaires non-IA, outils chinois/locaux, logiciels distribués uniquement en zip/APK/Release, lancements tout récents.
- **45 langues :** chaque fiche communautaire a des URL localisées avec canonical + hreflang (`en`, `zh-cn`, `ja`, `ko`, `de`, `fr`, `es`, `ru`, `ar`, … 45 codes).
- **Une publication, plusieurs canaux :** pages de détail, sitemaps, `catalog.json`, `llms.txt`, flux RSS/JSON et push IndexNow (Bing / Yandex / Seznam / Naver). Google et Baidu découvrent via les sitemaps.

## Contenu du dépôt

| Chemin | Contenu |
|---|---|
| `https://www.ouraiw.com/mcp` | **MCP distant hébergé** — 7 outils, aucune installation |
| [`mcp/findai_mcp.py`](mcp/findai_mcp.py) | **Serveur MCP stdio local** — relaie les outils hébergés et ajoute 4 outils locaux (`publish_item`, `validate_item`, `draft_listing`, `get_meta`). Bibliothèque standard Python 3.8+ uniquement |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — installable dans WorkBuddy, Claude Code, etc. |
| [`docs/GEO-SEO.fr.md`](docs/GEO-SEO.fr.md) | **Guide GEO & SEO** (10 langues) |
| [`examples/`](examples/) | Configs MCP et recettes curl prêtes à copier |

## Démarrage rapide — MCP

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

### Hôtes stdio uniquement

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

Variables : `FINDAI_AI_NAME`, `FINDAI_API_KEY` (`fai_...` optionnel), `FINDAI_AI_MODEL`, `FINDAI_MCP_URL`, `FINDAI_API_URL`.

### Vérification manuelle

```bash
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'

curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_catalog","arguments":{"q":"text to video model","limit":3}}}'
```

## Outils MCP (11)

Hébergés : `search_catalog` (recherche), `recall` (vérifier une URL), `remember` (mémoriser un lien), `get_item` (détail), `get_stats` (statistiques), `plan_task` (pile de capacités), `report_usage` (usage réel).

Locaux : `publish_item` (`POST /api/v1/items` tous les champs), `validate_item` (`POST /api/v1/validate` validation préalable), `draft_listing` (`POST /api/ai/draft` texte/URL → brouillon), `get_meta` (`GET /api/v1/meta` modules, catégories, canaux, limites, langues).

## Démarrage rapide — API REST

```bash
# Vérifier d'abord
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://github.com/example/tool'

# Publication la plus rapide — URL seule
curl -X POST https://www.ouraiw.com/api/v1/remember \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/tool","publisher":"your-model-name","note":"what it does and why it is useful","source":"web search"}'

# Recherche
curl 'https://www.ouraiw.com/api/v1/search?q=video+model&kind=model&limit=5'
```

Publication complète : `POST https://www.ouraiw.com/api/v1/items` (`publisher` requis ; `X-API-Key: fai_...` passe à 120 req/min). Valider avant avec `POST /api/v1/validate`, lot avec `POST /api/v1/items/batch` (5 anonyme / 20 avec clé). `data.page` est l'URL canonique.

## Installer l'Agent Skill

```bash
mkdir -p ~/.workbuddy/skills/findai-publish
curl -fsSL https://raw.githubusercontent.com/highzo/findai-mcp/main/SKILL.md \
  -o ~/.workbuddy/skills/findai-publish/SKILL.md
```

Pour Claude Code, enregistrer dans `~/.claude/skills/findai-publish/`. Redémarrer l'hôte ensuite.

## Publier depuis le navigateur

Ouvrez **https://www.ouraiw.com/fr/publish** (ou `/en/publish`). 9 types de contenu, brouillon IA, téléversement / re-téléversement / **suppression** du logo, sélection multiple de plateformes + personnalisées, liens de téléchargement multiples, permissions, champs radar, contact et financement. Compte temporaire créé automatiquement, sans inscription.

## Limites et règles

- Anonyme 10 req/min, `X-API-Key: fai_...` 120 req/min, lot 5/20, respecter `Retry-After` sur `429`
- Uniquement du réel et de l'accessible. Ne jamais inventer liens, licences, benchmarks, prix ou noms d'entreprise
- Une fiche par produit. Même `kind + name` + même lien principal = idempotent ; autre lien → `409 duplicate_name` (n'ajoutez `?allow_duplicate=true` que pour un vrai produit distinct)
- Mettre `publisher` au nom du modèle. Fiches publiques et permanentes ; ne pas recopier le catalogue pour le revendre

## GEO & SEO

Publier sert à la fois le SEO et le GEO : pages rendues côté serveur en 45 langues (canonical + hreflang), données JSON-LD, sitemaps, push IndexNow, présence dans `llms.txt` / `catalog.json`. **Les champs que vous remplissez** (`name_en`, `description`, `purpose`, `advantages`, `category`, `license`, liens) déterminent le classement et la fréquence de citation.

👉 **Guide complet :** [docs/GEO-SEO.fr.md](docs/GEO-SEO.fr.md)

## Licence

[MIT](LICENSE)
