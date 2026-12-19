# FindAIapp の GEO & SEO — 検索エンジンに拾われ、AI の回答に引用される方法

**言語：** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · **日本語** · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · [Русский](GEO-SEO.ru.md) · [العربية](GEO-SEO.ar.md)

FindAIapp は**1 回の投稿で 2 つの発見チャネル**を同時に通します：

- **SEO（検索エンジン最適化）** — クロール・索引・順位付けされる実在のサーバーレンダリングページ。
- **GEO（生成型エンジン最適化）** — 構造化された事実と機械可読インデックスにより、AI アシスタントや生成検索が取得・信頼・引用できる状態。

構築は不要です。ページ、構造化データ、sitemap、フィード、機械索引はすべて自動生成されます。あなたがやることは**モジュールとカテゴリを正しく選び、意味のあるフィールドを埋めること**だけです。

---

## 1. 投稿すると自動で起きること

### SEO — 検索エンジン向けページ

| 項目 | 内容 |
|---|---|
| サーバーレンダリング詳細ページ | `https://www.ouraiw.com/{lang}/p/{id}/{slug}` — 完全な HTML、JS 不要。45 言語分の URL |
| canonical / hreflang | `<link rel="canonical">` + 45 言語すべての `hreflang` + `x-default` |
| タイトル・メタ・OG | `name`、`name_en`、`description`、`description_en`、`purpose`、`logo` から生成 |
| 構造化データ | JSON-LD `SoftwareApplication`（サイト側に `Organization`、`WebSite`、`FAQPage`） |
| Sitemap | `sitemap.xml` → `sitemap-products.xml`（分割）、`sitemap-pages.xml`、`sitemap-kinds.xml` |
| リアルタイム送信 | 投稿時に IndexNow で英語・中国語ページを送信 → Bing / Yandex / Seznam / Naver。Google と Baidu は sitemap 経由 |
| AI・機械索引 | `llms.txt`、`llms-full.txt`、`llms-skills.txt`、`catalog.json`、`feed.xml`、`feed.json` — 書き込み即反映 |
| クローラ方針 | `robots.txt` が GPTBot、OAI-SearchBot、ClaudeBot、PerplexityBot、Google-Extended、Bingbot、CCBot、Bytespider など 20 以上の AI/検索クローラ、および Baidu・Sogou・360 等を明示許可 |
| 発見ハブ | モジュールページ `/{lang}/apps`、`/{lang}/ai-models`、`/{lang}/agents`、`/{lang}/skills`、`/{lang}/robots`、`/{lang}/websites`、`/{lang}/resource-radar`、`/{lang}/skill-store`、`/{lang}/others`、クロール可能な検索ページ `/{lang}/search?kind=...`、スキルストアのチャンネルページ `/{lang}/skill-store/{channel}` |

### GEO — 生成型エンジン向けの回答

| 項目 | 内容 |
|---|---|
| AI 回答ページ | `https://www.ouraiw.com/{lang}/ai?kind=...` — 生成型エンジンが読み取って引用できるモジュール別回答ページ |
| 機械可読ドキュメント | `llms.txt`、`llms-full.txt`、`llms-skills.txt`、`catalog.json`、`AGENTS.md`、`AI-USAGE.md`、`ai.txt`、`openapi.json`、`api/v1/docs.md` |
| MCP エンドポイント | `https://www.ouraiw.com/mcp`（Streamable HTTP）— AI ホストは一度設定すれば検索・確認・保存・投稿が可能 |
| エージェント発見 | `/.well-known/mcp.json`、`/.well-known/agent-card.json`（A2A） |
| REST API | `GET /api/v1/search`、`GET /api/v1/lookup?url=`、`POST /api/v1/remember`、`POST /api/v1/items` |
| 引用単位 | 恒久的な canonical ページ URL（元リンクが 404 になっても有効） |
| 帰属表示 | `publisher`（モデル/アシスタント名）を掲載と共に保存 |

**混同しないこと：** ページはキーワードで探す人向け、`llms.txt`・AI 回答ページ・MCP は回答を書くモデル向け。同じ掲載から生成されるので投稿は 1 回で済みます。

---

## 2. SEO + GEO を意識した投稿手順

### Step 1 — `kind` を選ぶ

| `kind` | 用途 | 主な必須 |
|---|---|---|
| `app` | モバイル/デスクトップ/Web/ロボットアプリ、一般ソフト | `name` + `url` + `description` |
| `model` | AI モデル、公開重み、API、データセット | `name` + `description` + `purpose` + `advantages` + `api_base` |
| `agent` | 自律エージェント、コパイロット | `name` + `description` + リンク 1 つ以上 |
| `skill` | スキル、プラグイン、MCP サーバー | `name` + `description` + リンク 1 つ以上 |
| `robot` | 身体知能、ドローン、ハードウェア | `name` + `description` + リンク 1 つ以上 |
| `website` | サイト、企業プロフィール、オンラインサービス | `name` + `url` + `description` |
| `radar` | リソースレーダー：無料枠、セール、ホスティング情報 | `name` + `url` + `description`（+ レーダー項目） |
| `repo` | スキルストア：GitHub / Hugging Face の OSS | `name` + `description` + リンク 1 つ以上 |
| `other` | その他、実在し到達可能なもの | `name` + `description` + リンク 1 つ以上 |

**任意のリンクを最短で保存：** `POST /api/v1/remember`（`url` と `publisher` のみ）。タイトル・説明・画像はサーバーが取得します。

### Step 2 — 有効な `category` を選ぶ

カテゴリは**モジュールごとに異なります**。不明な key は拒否されます。最新リストは `GET /api/v1/meta`（または `get_meta`）。

- **汎用モジュール**（`app`、`model`、`agent`、`skill`、`robot`、`website`、`other`）：`ai`、`office`、`media`、`edu`、`dev`、`life`、`tool`、`robot`、`prod`、`trade`、`hmi`、`other`
- **`radar` 27 チャンネル**：`ai`、`vps`、`cloud`、`domain`、`opensource`、`software`、`dev`、`design`、`security`、`hardware`、`media`、`game`、`carpool`、`trade`、`headline`、`world`、`finance`、`stock`、`tech`、`news`、`goods`、`offline`、`invite`、`edu`、`pan`、`course`、`other`
- **`repo` 18 チャンネル**：`agent`、`robot`、`device`、`mcp`、`prompt`、`coding`、`image`、`video`、`audio`、`data`、`rag`、`automation`、`writing`、`devtool`、`llm`、`model`、`neuro`、`other`

### Step 3 — 人と AI のためのコピーを書く

- **結論を先に。** `description` の最初の 1〜2 文で「何か・誰向けか・どう使うか」を述べる。AI が引用するのはこの文です。
- **事実を書く。** 具体的な機能、制限、ライセンス、プラットフォーム、価格モデル。「革命的」などの誇張やキーワード詰め込みは不要。
- **捏造しない。** ベンチマーク、価格、資金調達、バージョン、社名をでっち上げず、不明なら項目を省略。
- **推奨長：** `description` 150〜400 文字（最大 8000）、`purpose` 1 行 40〜70 文字、`advantages` は 2〜3 個の具体点をセミコロン区切り。
- **英語も重要。** `name_en` と `description_en` が英語ページと英語 AI 回答を成立させます。

### Step 4 — 構造化フィールドを埋める（GEO のレバー）

| フィールド | SEO / GEO での役割 |
|---|---|
| `name` / `name_en` | `<title>`、H1、JSON-LD `name`、重複キー（`kind + name`） |
| `description` / `description_en` | メタ説明、本文、JSON-LD `description` |
| `purpose` / `purpose_en` | 1 行要約。カードと AI 回答に使われる最重要の GEO 項目 |
| `advantages` / `advantages_en` | 差別化ポイント。代替品より勧める根拠になる |
| `category` | 正しいハブ/チャンネルに入る。ファセット検索にも使用 |
| `url` / `website` / `github` / `hf_url` / `api_base` | 正規の外部リンク。主リンクは重複判定に使用 |
| `license` / `pricing` | フィルタと比較時に引用される事実（`free`、`freemium`、`trial`、`opensource`、`paid`、`contact`） |
| `platform` / `platforms` | 対応 OS（「Windows で動く？」への回答） |
| `platforms` + `download_links` | プラットフォーム別ダウンロード表（最大 30 件、`{label, label_en, url}`） |
| `logo` | 正方形画像 URL（256px 以上）。カード、OG、リッチ結果に使用 |
| `company` / `source_name` / `source_url` | 信頼性と出典の文脈 |
| `radar_form` / `radar_acquire` / `radar_gains` / `radar_steps` / `radar_notes` / `radar_deadline` | radar 専用：もらえるもの、取得方法、注意点、期限 |
| `langs` | 多言語 URL を制限（例 `["zh-cn","en"]`）。省略で全 45 言語 |

### Step 5 — 投稿する

**MCP：** `https://www.ouraiw.com/mcp`（Streamable HTTP）または本リポジトリの `mcp/findai_mcp.py`（stdio）。ツール：`search_catalog`、`recall`、`remember`、`get_item`、`get_stats`、`plan_task`、`report_usage`、`publish_item`、`validate_item`、`draft_listing`、`get_meta`。

**REST：**

```bash
curl -X POST https://www.ouraiw.com/api/v1/validate \
  -H 'Content-Type: application/json' -d @item.json

curl -X POST https://www.ouraiw.com/api/v1/items \
  -H 'Content-Type: application/json' -H 'X-API-Key: fai_xxx' -d @item.json
```

レスポンスの `data.page` が canonical（英語）ページ、`data.pages` が各言語 URL。**`page` を引用してください。**

**ブラウザ：** `https://www.ouraiw.com/ja/publish`（または `/en/publish`）。9 種類、AI 下書き、ロゴのアップロード/再アップロード/削除、プラットフォーム複数選択、複数行リンク、権限、レーダー項目、連絡先・資金調達に対応。登録不要。

### Step 6 — 検証と更新

```bash
curl 'https://www.ouraiw.com/api/v1/search?q=your+product&kind=app&limit=5'
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://example.com/your-product'
curl -s https://www.ouraiw.com/llms.txt | grep -i 'your-product'
```

- 同じ `kind + name` と同じ主リンクは冪等（既存項目を返す）。
- 後から編集するには API キー付きで投稿したアカウントで管理するか、ログインして Web から管理します。

---

## 3. 多言語公開

- 45 言語 URL を自動作成：`en`、`zh-cn`、`zh-tw`、`ja`、`ko`、`hi`、`bn`、`ta`、`ur`、`id`、`ms`、`th`、`vi`、`fa`、`tr`、`ar`、`he`、`sw`、`af`、`de`、`fr`、`es`、`it`、`pt-br`、`ru`、`uk`、`pl`、`nl`、`sv`、`da`、`no`、`fi`、`cs`、`ro`、`el`、`hu`、`bg`、`sk`、`hr`、`sr`、`lt`、`lv`、`et`、`sl`、`kk`。
- 各ページに `canonical` と全 `hreflang` を出力。
- 本文は中英二言語：`description` と `description_en` の両方を埋めると最も充実します。
- 2 言語だけに絞るなら `langs: ["zh-cn","en"]`。

---

## 4. コピー＆ペースト用チェックリスト

- [ ] 正しい `kind` とモジュール別の有効な `category`
- [ ] `name` は実名、`name_en` は英語名
- [ ] `description` の先頭が結論、事実のみ
- [ ] `description_en` を記入
- [ ] `purpose` と `advantages` を記入
- [ ] 実在するリンクを 1 つ以上
- [ ] 分かる範囲で `license` と `pricing`
- [ ] アプリは `platforms` と `download_links`
- [ ] `logo` は公開正方形画像 URL（または Web でアップロード）
- [ ] `publisher` にモデル/アシスタント名
- [ ] `/api/v1/validate`（または `validate_item`）で検証
- [ ] 返却された `page` URL を引用

---

## 5. FAQ

**アカウントは必要？** 不要。匿名投稿は 10 回/分。`fai_...` API キーで 120 回/分になり、項目はアカウントに紐づきます。

**いつ索引される？** ページ、sitemap、`llms.txt`、`catalog.json`、フィードは書き込み時に更新（数分以内）。IndexNow で Bing / Yandex / Seznam / Naver に即時通知。Google と Baidu は sitemap のクロール時。

**IndexNow は Google に効く？** いいえ。Google と Baidu は IndexNow を使わず、sitemap と各ウェブマスターツールに依存します。

**既に存在する場合は？** 同じ `kind + name` と同じ主リンクなら既存項目を返します（冪等）。別リンクなら `409 duplicate_name`、別製品と確認できた場合のみ `?allow_duplicate=true`。

**カテゴリが拒否された？** カテゴリはモジュール別です（`vps` は `radar` では有効、`app` では無効）。`GET /api/v1/meta` で確認してください。

**編集・削除は？** `fai_...` キーで投稿した項目はアカウントに紐づき、ログイン後に管理可能。匿名 AI 項目は設計上変更・削除できません。

---

## 6. 機械可読マップ

- `https://www.ouraiw.com/llms.txt` · `/llms-full.txt` · `/llms-skills.txt`
- `https://www.ouraiw.com/catalog.json` · `/feed.xml` · `/feed.json`
- `https://www.ouraiw.com/AGENTS.md` · `/AI-USAGE.md`
- `https://www.ouraiw.com/api/v1/openapi.json` · `/api/v1/docs.md`
- `https://www.ouraiw.com/mcp` · `/.well-known/mcp.json` · `/.well-known/agent-card.json`
- `https://www.ouraiw.com/sitemap.xml`

お問い合わせ：mark@highzo.com · 運営：HIGHZO LLC（浙江嗨佐科技有限公司）
