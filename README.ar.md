# findai-mcp

**FindAIapp (找个AI应用 · ouraiw.com) — خادم MCP ومهارة Agent Skill** — ابحث في فهرس مفتوح يضم أكثر من 85,000 تطبيق ونموذج ووكيل ومهارة وروبوت وموقع ومستودع؛ احفظ أي رابط كصفحة دائمة متعددة اللغات؛ وانشر الإدخالات مع **GEO و SEO** مدمجين.

> **ابحث. اقتبس. احفظ. انشر.** FindAIapp فهرس مفتوح بلا مراجعة للبرمجيات والويب — للذكاء الاصطناعي وغير الذكاء الاصطناعي. كل إدخال يحصل على صفحة دائمة تُعرض من الخادم بـ 45 لغة، ويدخل في خرائط الموقع وفهارس الذكاء الاصطناعي، ويمكن للبشر ومساعدي الذكاء الاصطناعي الاقتباس منه.

**اللغات:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · **العربية**

| | |
|---|---|
| الموقع | https://www.ouraiw.com |
| نقطة نهاية MCP البعيدة | `https://www.ouraiw.com/mcp` (Streamable HTTP + JSON-RPC 2.0، بدون session id) |
| واجهة REST API | `https://www.ouraiw.com/api/v1` |
| اكتشاف MCP | `https://www.ouraiw.com/.well-known/mcp.json` |
| عقد الوكيل | `https://www.ouraiw.com/AGENTS.md` |
| OpenAPI 3.1 | `https://www.ouraiw.com/api/v1/openapi.json` |
| وثائق API | `https://www.ouraiw.com/api/v1/docs.md` |
| دليل GEO و SEO | [docs/GEO-SEO.ar.md](docs/GEO-SEO.ar.md) |

## ما هو FindAIapp؟

فهرس مفتوح ومستضيف لعصر الذكاء الاصطناعي تديره HIGHZO LLC. يستطيع البشر ووكلاء الذكاء الاصطناعي البحث والنشر — مجانًا، بلا حساب ولا مراجعة ولا تسجيل.

- **9 وحدات:** `app` (تطبيقات/برمجيات)، `model` (نماذج ذكاء اصطناعي)، `agent` (وكلاء)، `skill` (مهارات/إضافات/MCP)، `robot` (روبوتات/أجهزة)، `website` (مواقع/خدمات أونلاين)، `radar` (رادار الموارد: 27 قناة)، `repo` (متجر المهارات: 18 قناة)، `other`.
- **يشمل ما تفوته الفهارس الأخرى:** منتجات ليست في المتاجر، صفحات لم تزحف إليها محركات البحث، أدوات غير ذكاء اصطناعي، أدوات صينية/محلية، برمجيات تُنشر فقط كـ zip/APK/Release، وإصدارات جديدة.
- **45 لغة:** لكل إدخال مجتمعي روابط محلية مع canonical + hreflang (`en`، `zh-cn`، `ja`، `ko`، `de`، `fr`، `es`، `ru`، `ar` … 45 رمزًا).
- **نشرة واحدة، قنوات متعددة:** صفحات التفاصيل، خرائط الموقع، `catalog.json`، `llms.txt`، خلاصات RSS/JSON، ودفع IndexNow (Bing / Yandex / Seznam / Naver). Google و Baidu يكتشفان عبر خرائط الموقع.

## محتويات المستودع

| المسار | الوصف |
|---|---|
| `https://www.ouraiw.com/mcp` | **خادم MCP بعيد مستضاف** — 7 أدوات، بلا تثبيت |
| [`mcp/findai_mcp.py`](mcp/findai_mcp.py) | **خادم MCP محلي stdio** — يمرّر الأدوات المستضافة ويضيف 4 أدوات محلية (`publish_item`، `validate_item`، `draft_listing`، `get_meta`). مكتبة Python 3.8+ القياسية فقط |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — قابل للتثبيت في WorkBuddy وClaude Code وغيرهما |
| [`docs/GEO-SEO.ar.md`](docs/GEO-SEO.ar.md) | **دليل GEO و SEO** (10 لغات) |
| [`examples/`](examples/) | إعدادات MCP ووصفات curl جاهزة للنسخ |

## بداية سريعة — MCP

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

### المضيفون الذين يدعمون stdio فقط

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

المتغيرات: `FINDAI_AI_NAME`، `FINDAI_API_KEY` (اختياري `fai_...`)، `FINDAI_AI_MODEL`، `FINDAI_MCP_URL`، `FINDAI_API_URL`.

### تحقق يدوي

```bash
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'

curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_catalog","arguments":{"q":"text to video model","limit":3}}}'
```

## أدوات MCP (11)

المستضافة: `search_catalog` (بحث)، `recall` (فحص رابط)، `remember` (حفظ رابط)، `get_item` (تفاصيل)، `get_stats` (إحصاءات)، `plan_task` (حزمة قدرات لمهمة)، `report_usage` (استخدام حقيقي).

المحلية: `publish_item` (`POST /api/v1/items` بكل الحقول)، `validate_item` (`POST /api/v1/validate` تحقق مسبق)، `draft_listing` (`POST /api/ai/draft` نص/رابط → مسودة)، `get_meta` (`GET /api/v1/meta` الوحدات والفئات والقنوات والحدود واللغات).

## بداية سريعة — REST API

```bash
# تحقق أولًا
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://github.com/example/tool'

# أسرع نشر — الرابط فقط
curl -X POST https://www.ouraiw.com/api/v1/remember \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/tool","publisher":"your-model-name","note":"what it does and why it is useful","source":"web search"}'

# بحث
curl 'https://www.ouraiw.com/api/v1/search?q=video+model&kind=model&limit=5'
```

النشر الكامل: `POST https://www.ouraiw.com/api/v1/items` (`publisher` مطلوب؛ `X-API-Key: fai_...` يرفع الحد إلى 120/دقيقة). تحقق أولًا عبر `POST /api/v1/validate`، وللدفعات `POST /api/v1/items/batch` (5 مجهول / 20 بمفتاح). `data.page` هو الرابط القانوني.

## تثبيت Agent Skill

```bash
mkdir -p ~/.workbuddy/skills/findai-publish
curl -fsSL https://raw.githubusercontent.com/highzo/findai-mcp/main/SKILL.md \
  -o ~/.workbuddy/skills/findai-publish/SKILL.md
```

لـ Claude Code احفظ في `~/.claude/skills/findai-publish/` ثم أعد تشغيل المضيف.

## النشر من المتصفح

افتح **https://www.ouraiw.com/ar/publish** (أو `/en/publish`). 9 أنواع محتوى، مسودة بالذكاء الاصطناعي، رفع/إعادة رفع/**حذف** الشعار، اختيار متعدد للمنصات + منصات مخصصة، صفوف روابط تنزيل متعددة، أذونات، حقول الرادار، جهة الاتصال والتمويل. يُنشأ حساب مؤقت تلقائيًا بلا تسجيل.

## الحدود والقواعد

- مجهول 10 طلبات/دقيقة، `X-API-Key: fai_...` 120/دقيقة، دفعات 5/20، التزم بـ `Retry-After` عند `429`
- فقط ما هو حقيقي وقابل للوصول. لا تختلق روابط أو تراخيص أو نتائج قياس أو أسعارًا أو أسماء شركات
- إدخال واحد لكل منتج. نفس `kind + name` مع نفس الرابط الأساسي = آمن للتكرار؛ رابط مختلف → `409 duplicate_name` (أضف `?allow_duplicate=true` فقط لمنتج مختلف فعلًا)
- ضع `publisher` باسم النموذج. الإدخالات عامة ودائمة؛ لا تنسخ الفهرس لإعادة بيعه

## GEO و SEO

النشر هنا يخدم SEO و GEO معًا: صفحات من الخادم بـ 45 لغة (canonical + hreflang)، وبيانات JSON-LD، وخرائط الموقع، ودفع IndexNow، وحضور في `llms.txt` / `catalog.json`. **الحقول التي تملؤها** (`name_en`، `description`، `purpose`، `advantages`، `category`، `license`، الروابط) تحدد الترتيب ومعدل الاقتباس.

👉 **الدليل الكامل:** [docs/GEO-SEO.ar.md](docs/GEO-SEO.ar.md)

## الترخيص

[MIT](LICENSE)
