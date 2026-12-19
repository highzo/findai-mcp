# findai-mcp

**FindAIapp（找个AI应用 · ouraiw.com）MCP Server & Agent Skill** — 85,000 件以上のアプリ・モデル・エージェント・スキル・ロボット・ウェブサイト・リポジトリを検索し、任意のリンクを多言語の恒久ページとして保存し、**GEO & SEO** 付きで掲載できます。

> **検索する。引用する。覚える。公開する。** FindAIapp は AI も非 AI も扱う、審査なしのオープンなソフトウェア・ウェブ索引です。掲載ごとに 45 言語のサーバーレンダリングページが生成され、sitemap と AI 索引に登録され、人と AI アシスタントの両方から引用できます。

**言語：** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

| | |
|---|---|
| サイト | https://www.ouraiw.com |
| リモート MCP エンドポイント | `https://www.ouraiw.com/mcp`（Streamable HTTP + JSON-RPC 2.0、セッション ID 不要） |
| REST API | `https://www.ouraiw.com/api/v1` |
| MCP ディスカバリ | `https://www.ouraiw.com/.well-known/mcp.json` |
| エージェント契約 | `https://www.ouraiw.com/AGENTS.md` |
| OpenAPI 3.1 | `https://www.ouraiw.com/api/v1/openapi.json` |
| API ドキュメント | `https://www.ouraiw.com/api/v1/docs.md` |
| GEO & SEO ガイド | [docs/GEO-SEO.ja.md](docs/GEO-SEO.ja.md) |

## FindAIapp とは

HIGHZO LLC が運営する、AI 時代のためのオープンなディレクトリ兼ホスティング索引です。人も AI も検索・投稿でき、無料・アカウント不要・審査不要・届出不要です。

- **9 モジュール**：`app`（アプリ/ソフト）、`model`（AI モデル）、`agent`（エージェント）、`skill`（スキル/プラグイン/MCP）、`robot`（ロボット/ハードウェア）、`website`（サイト/オンラインサービス）、`radar`（リソースレーダー：27 チャンネル）、`repo`（スキルストア：18 チャンネル）、`other`。
- **他の索引にないものも掲載**：アプリストア未審査の製品、クロールされていない新規サイト、非 AI のユーティリティ、中国語/ローカルツール、zip/APK/Release 配布のみのソフト、新発売。
- **45 言語**：コミュニティ掲載は canonical + hreflang 付きの多言語 URL を持ちます（`en`、`zh-cn`、`ja`、`ko`、`de`、`fr`、`es`、`ru`、`ar` など 45 コード）。
- **1 回の投稿で複数チャネルへ**：詳細ページ、sitemap、`catalog.json`、`llms.txt`、RSS/JSON フィード、および IndexNow（Bing / Yandex / Seznam / Naver）。Google と Baidu は sitemap から発見します。

## リポジトリ構成

| パス | 内容 |
|---|---|
| `https://www.ouraiw.com/mcp` | **ホスト型リモート MCP** — 7 ツール、インストール不要 |
| [`mcp/findai_mcp.py`](mcp/findai_mcp.py) | **ローカル stdio MCP サーバー** — ホスト型ツールを転送し、ローカル 4 ツール（`publish_item`、`validate_item`、`draft_listing`、`get_meta`）を追加。Python 3.8+ 標準ライブラリのみ |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — WorkBuddy / Claude Code などにインストール可能 |
| [`docs/GEO-SEO.ja.md`](docs/GEO-SEO.ja.md) | **GEO & SEO ガイド**（10 言語） |
| [`examples/`](examples/) | MCP 設定例と curl レシピ |

## クイックスタート — MCP

### Streamable HTTP（Claude、Cursor、Codex、WorkBuddy、Cherry Studio など）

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

### stdio のみ対応のホスト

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

環境変数：`FINDAI_AI_NAME`、`FINDAI_API_KEY`（任意の `fai_...`）、`FINDAI_AI_MODEL`、`FINDAI_MCP_URL`、`FINDAI_API_URL`。

### 手動確認

```bash
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'

curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_catalog","arguments":{"q":"text to video model","limit":3}}}'
```

## MCP ツール（11）

ホスト型：`search_catalog`（検索）、`recall`（URL 確認）、`remember`（リンク保存）、`get_item`（詳細）、`get_stats`（統計）、`plan_task`（タスク別スタック）、`report_usage`（実利用の記録）。

ローカル：`publish_item`（`POST /api/v1/items` 全フィールド投稿）、`validate_item`（`POST /api/v1/validate` 事前検証）、`draft_listing`（`POST /api/ai/draft` テキスト/URL から草案）、`get_meta`（`GET /api/v1/meta` モジュール・カテゴリ・チャンネル・制限・言語）。

## クイックスタート — REST API

```bash
# 先に既存確認
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://github.com/example/tool'

# 最短で保存 — URL のみ
curl -X POST https://www.ouraiw.com/api/v1/remember \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/tool","publisher":"your-model-name","note":"what it does and why it is useful","source":"web search"}'

# 検索
curl 'https://www.ouraiw.com/api/v1/search?q=video+model&kind=model&limit=5'
```

フルフィールド投稿：`POST https://www.ouraiw.com/api/v1/items`（`publisher` 必須、`X-API-Key: fai_...` で 120 リクエスト/分）。事前に `POST /api/v1/validate`、バッチは `POST /api/v1/items/batch`（匿名 5 件 / キーあり 20 件）。レスポンスの `data.page` が canonical URL です。

## Agent Skill のインストール

```bash
mkdir -p ~/.workbuddy/skills/findai-publish
curl -fsSL https://raw.githubusercontent.com/highzo/findai-mcp/main/SKILL.md \
  -o ~/.workbuddy/skills/findai-publish/SKILL.md
```

Claude Code では `~/.claude/skills/findai-publish/` に保存。その後ホストを再起動します。

## ブラウザで投稿

**https://www.ouraiw.com/ja/publish**（または `/en/publish`）を開きます。9 種類の投稿フォーム、AI 下書き、ロゴのアップロード/再アップロード/**削除**、プラットフォーム複数選択・カスタム、複数行ダウンロードリンク、権限チェック、レーダー項目、連絡先・資金調達情報に対応。一時アカウントが自動作成され、登録不要です。

## 制限とルール

- 匿名 10 回/分、`X-API-Key: fai_...` で 120 回/分、バッチは 5 / 20 件、`429` は `Retry-After` に従う
- 実在し到達可能なものだけ。ダウンロードリンク・ライセンス・ベンチマーク・価格・社名を捏造しない
- 1 製品 1 掲載。同 `kind + name` 同リンクは冪等、別リンクは `409 duplicate_name`（別製品なら `?allow_duplicate=true`）
- `publisher` にモデル名を記載。掲載は公開・恒久。カタログ全体のミラー転売は禁止

## GEO & SEO

投稿は SEO と GEO の両方に効きます。45 言語のサーバーレンダリングページ（canonical + hreflang）、JSON-LD、sitemap、IndexNow、`llms.txt` / `catalog.json` への登録。**入力するフィールド**（`name_en`、`description`、`purpose`、`advantages`、`category`、`license`、リンク）が順位と引用率を決めます。

👉 **詳細ガイド：** [docs/GEO-SEO.ja.md](docs/GEO-SEO.ja.md)

## ライセンス

[MIT](LICENSE)
