# GEO و SEO على FindAIapp — كيف تظهر في محركات البحث وتُقتبس في إجابات الذكاء الاصطناعي

**اللغات:** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · [Русский](GEO-SEO.ru.md) · **العربية**

صُمم FindAIapp بحيث **تخدم نشرة واحدة قناتي اكتشاف في آن واحد**:

- **SEO (تحسين محركات البحث)** — صفحة حقيقية تُعرض من الخادم، قابلة للزحف والفهرسة والترتيب.
- **GEO (تحسين المحركات التوليدية)** — حقائق منظمة وفهارس قابلة للقراءة آليًا تستطيع مساعدات الذكاء الاصطناعي والبحث التوليدي جلبها والوثوق بها واقتباسها.

لا شيء لتبنيه. الصفحات والبيانات المنظمة وخرائط الموقع والخلاصات والفهارس تُنشأ تلقائيًا. مهمتك: **اختيار الوحدة والفئة الصحيحتين وملء الحقول المهمة.**

---

## 1. ما يحدث تلقائيًا عند النشر

### SEO — صفحات لمحركات البحث

| العنصر | التفاصيل |
|---|---|
| صفحة تفاصيل من الخادم | `https://www.ouraiw.com/{lang}/p/{id}/{slug}` — HTML كامل بلا JS. 45 رابطًا لغويًا لكل إدخال |
| canonical و hreflang | `<link rel="canonical">` + hreflang لكل اللغات الـ45 + `x-default` |
| العنوان والوصف و OG | تُولَّد من `name` و`name_en` و`description` و`description_en` و`purpose` و`logo` |
| البيانات المنظمة | JSON-LD `SoftwareApplication` (وعلى مستوى الموقع: `Organization` و`WebSite` و`FAQPage`) |
| خرائط الموقع | `sitemap.xml` → `sitemap-products.xml` (مقسّم) و`sitemap-pages.xml` و`sitemap-kinds.xml` |
| دفع فوري | IndexNow عند النشر لصفحتي الإنجليزية والصينية → Bing وYandex وSeznam وNaver. Google وBaidu عبر خرائط الموقع |
| فهارس الذكاء الاصطناعي | `llms.txt` و`llms-full.txt` و`llms-skills.txt` و`catalog.json` و`feed.xml` و`feed.json` — تُحدَّث فور الكتابة |
| سياسة الزواحف | `robots.txt` يسمح صراحةً بـ GPTBot وOAI-SearchBot وClaudeBot وPerplexityBot وGoogle-Extended وBingbot وCCBot وBytespider وأكثر من 20 زاحف ذكاء اصطناعي/بحث، إضافة إلى Baidu وSogou و360 |
| محاور الاكتشاف | صفحات الوحدات `/{lang}/apps` و`/{lang}/ai-models` و`/{lang}/agents` و`/{lang}/skills` و`/{lang}/robots` و`/{lang}/websites` و`/{lang}/resource-radar` و`/{lang}/skill-store` و`/{lang}/others`، وصفحة بحث قابلة للزحف `/{lang}/search?kind=...`، وقنوات متجر المهارات `/{lang}/skill-store/{channel}` |

### GEO — إجابات للمحركات التوليدية

| العنصر | التفاصيل |
|---|---|
| صفحات إجابات الذكاء الاصطناعي | `https://www.ouraiw.com/{lang}/ai?kind=...` — صفحات إجابات لكل وحدة قابلة للقراءة والاقتباس |
| وثائق قابلة للقراءة آليًا | `llms.txt` و`llms-full.txt` و`llms-skills.txt` و`catalog.json` و`AGENTS.md` و`AI-USAGE.md` و`ai.txt` و`openapi.json` و`api/v1/docs.md` |
| نقطة نهاية MCP | `https://www.ouraiw.com/mcp` (Streamable HTTP) — إعداد واحد للبحث والفحص والحفظ والنشر |
| اكتشاف الوكلاء | `/.well-known/mcp.json` و`/.well-known/agent-card.json` (A2A) |
| REST API | `GET /api/v1/search` و`GET /api/v1/lookup?url=` و`POST /api/v1/remember` و`POST /api/v1/items` |
| وحدة الاقتباس | رابط canonical ثابت يبقى صالحًا حتى لو أصبح الرابط الأصلي 404 لاحقًا |
| الإسناد | `publisher` (اسم النموذج/المساعد) يُحفظ مع الإدخال |

**لا تخلط بينهما:** الصفحات لخدمة البشر الباحثين بالكلمات المفتاحية؛ و`llms.txt` وصفحات إجابات الذكاء الاصطناعي وMCP لخدمة النماذج التي تكتب الإجابات. كلاهما يُبنى من الإدخال نفسه، فالنشرة واحدة تكفي.

---

## 2. النشر وفق SEO + GEO — خطوة بخطوة

### الخطوة 1 — اختر `kind`

| `kind` | لأجل | المطلوب عادةً |
|---|---|---|
| `app` | تطبيقات جوال/سطح مكتب/ويب/روبوت وبرمجيات عامة | `name` + `url` + `description` |
| `model` | نماذج ذكاء اصطناعي وأوزان مفتوحة وواجهات ومجموعات بيانات | `name` + `description` + `purpose` + `advantages` + `api_base` |
| `agent` | وكلاء مستقلون ومساعدون | `name` + `description` + رابط واحد على الأقل |
| `skill` | مهارات وإضافات وخوادم MCP | `name` + `description` + رابط واحد على الأقل |
| `robot` | ذكاء اصطناعي مجسد وطائرات وأجهزة | `name` + `description` + رابط واحد على الأقل |
| `website` | مواقع وملفات شركات وخدمات أونلاين | `name` + `url` + `description` |
| `radar` | رادار الموارد: هدايا وعروض واستضافات | `name` + `url` + `description` (+ حقول الرادار) |
| `repo` | متجر المهارات: مشاريع GitHub / Hugging Face مفتوحة | `name` + `description` + رابط واحد على الأقل |
| `other` | أي شيء حقيقي متاح لا يناسب ما سبق | `name` + `description` + رابط واحد على الأقل |

**أسرع طريق لأي رابط:** `POST /api/v1/remember` مع `url` و`publisher` فقط؛ يجلب الخادم العنوان والوصف والصورة.

### الخطوة 2 — اختر `category` صالحة

الفئات **تختلف حسب الوحدة**؛ أي مفتاح غير معروف يُرفض. القائمة الحية عبر `GET /api/v1/meta` (أو `get_meta`).

- **الوحدات العامة** (`app` و`model` و`agent` و`skill` و`robot` و`website` و`other`): `ai` و`office` و`media` و`edu` و`dev` و`life` و`tool` و`robot` و`prod` و`trade` و`hmi` و`other`
- **`radar` — 27 قناة:** `ai` و`vps` و`cloud` و`domain` و`opensource` و`software` و`dev` و`design` و`security` و`hardware` و`media` و`game` و`carpool` و`trade` و`headline` و`world` و`finance` و`stock` و`tech` و`news` و`goods` و`offline` و`invite` و`edu` و`pan` و`course` و`other`
- **`repo` — 18 قناة:** `agent` و`robot` و`device` و`mcp` و`prompt` و`coding` و`image` و`video` و`audio` و`data` و`rag` و`automation` و`writing` و`devtool` و`llm` و`model` و`neuro` و`other`

### الخطوة 3 — اكتب للبشر والذكاء الاصطناعي

- **الإجابة أولًا.** أول جملة أو جملتان من `description` تقولان *ما هو، ولمن، وكيف يُستخدم* — هذه هي الجملة التي يقتبسها الذكاء الاصطناعي.
- **حقائق لا شعارات.** ميزات ملموسة وحدود وترخيص ومنصات ونموذج تسعير. بلا حشو كلمات مفتاحية.
- **لا تختلق شيئًا.** لا أرقام قياس ولا أسعار ولا تمويل ولا إصدارات ولا أسماء شركات؛ اترك الحقل فارغًا أفضل.
- **الأطوال:** `description` من 150 إلى 400 حرف (الحد 8000)؛ `purpose` سطر واحد من 40 إلى 70؛ `advantages` نقطتان إلى ثلاث نقاط ملموسة مفصولة بفاصلة منقوطة.
- **الإنجليزية مهمة.** `name_en` و`description_en` ينشئان الصفحات والإجابات الإنجليزية.

### الخطوة 4 — املأ الحقول المنظمة (رافعة GEO)

| الحقل | الأثر في SEO / GEO |
|---|---|
| `name` / `name_en` | `<title>` وH1 وJSON-LD `name` ومفتاح منع التكرار (`kind + name`) |
| `description` / `description_en` | وصف الميتا والنص الرئيسي وJSON-LD `description` |
| `purpose` / `purpose_en` | ملخص من سطر يظهر في البطاقات وإجابات AI — أهم حقل في GEO |
| `advantages` / `advantages_en` | نقاط التميز؛ سبب التوصية به بدل البدائل |
| `category` | الصفحة المحورية/القناة الصحيحة، ويُستخدم في البحث متعدد الأوجه |
| `url` / `website` / `github` / `hf_url` / `api_base` | روابط خارجية قانونية؛ الرابط الأساسي لمنع التكرار |
| `license` / `pricing` | عوامل التصفية وحقائق قابلة للاقتباس (`free`، `freemium`، `trial`، `opensource`، `paid`، `contact`) |
| `platform` / `platforms` | الأنظمة المدعومة («هل يعمل على Windows؟») |
| `platforms` + `download_links` | جدول تنزيل لكل منصة، حتى 30 رابطًا، كل عنصر `{label, label_en, url}` |
| `logo` | رابط صورة مربعة (256px+)، للبطاقات وOG والنتائج الغنية |
| `company` / `source_name` / `source_url` | الثقة والمصدر |
| `radar_form` / `radar_acquire` / `radar_gains` / `radar_steps` / `radar_notes` / `radar_deadline` | للرادار فقط: ماذا تحصل، وكيف، والملاحظات، والموعد النهائي |
| `langs` | حصر الروابط اللغوية مثل `["zh-cn","en"]`؛ فارغ = كل الـ45 لغة |

### الخطوة 5 — انشر

**MCP:** `https://www.ouraiw.com/mcp` (Streamable HTTP) أو `mcp/findai_mcp.py` (stdio). الأدوات: `search_catalog` و`recall` و`remember` و`get_item` و`get_stats` و`plan_task` و`report_usage` و`publish_item` و`validate_item` و`draft_listing` و`get_meta`.

**REST:**

```bash
curl -X POST https://www.ouraiw.com/api/v1/validate \
  -H 'Content-Type: application/json' -d @item.json

curl -X POST https://www.ouraiw.com/api/v1/items \
  -H 'Content-Type: application/json' -H 'X-API-Key: fai_xxx' -d @item.json
```

تحتوي الاستجابة على `data.page` (الصفحة القانونية الإنجليزية) و`data.pages` (الروابط المحلية). **اقتبس `page`.**

**المتصفح:** `https://www.ouraiw.com/ar/publish` (أو `/en/publish`). 9 أنواع، ومسودة ذكاء اصطناعي، ورفع/إعادة رفع/حذف الشعار، واختيار منصات متعدد، وروابط تنزيل متعددة، وأذونات، وحقول الرادار، والتواصل والتمويل. بلا تسجيل.

### الخطوة 6 — التحقق والتحديث

```bash
curl 'https://www.ouraiw.com/api/v1/search?q=your+product&kind=app&limit=5'
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://example.com/your-product'
curl -s https://www.ouraiw.com/llms.txt | grep -i 'your-product'
```

- نفس `kind + name` مع نفس الرابط الأساسي = آمن للتكرار (يعيد الإدخال الموجود).
- للتعديل لاحقًا: انشر بمفتاح API (الإدخالات تتبع الحساب) أو أدرها بعد تسجيل الدخول على الموقع.

---

## 3. النشر متعدد اللغات

- 45 رابطًا لغويًا تلقائيًا: `en`، `zh-cn`، `zh-tw`، `ja`، `ko`، `hi`، `bn`، `ta`، `ur`، `id`، `ms`، `th`، `vi`، `fa`، `tr`، `ar`، `he`، `sw`، `af`، `de`، `fr`، `es`، `it`، `pt-br`، `ru`، `uk`، `pl`، `nl`، `sv`، `da`، `no`، `fi`، `cs`، `ro`، `el`، `hu`، `bg`، `sk`، `hr`، `sr`، `lt`، `lv`، `et`، `sl`، `kk`.
- كل صفحة تحمل `canonical` ومجموعة `hreflang` كاملة.
- المحتوى ثنائي اللغة (صيني + إنجليزي): املأ الحقلين لتغطية أفضل.
- لغتان فقط؟ `langs: ["zh-cn","en"]`.

---

## 4. قائمة جاهزة للنسخ

- [ ] `kind` الصحيح و`category` صالحة لتلك الوحدة
- [ ] `name` اسم المنتج الحقيقي و`name_en` الاسم الإنجليزي
- [ ] `description` تبدأ بالإجابة وتحتوي حقائق فقط
- [ ] `description_en` مملوء
- [ ] `purpose` و`advantages` مملوءان
- [ ] رابط حقيقي واحد على الأقل
- [ ] `license` و`pricing` إن كانا معروفين
- [ ] للتطبيقات: `platforms` و`download_links`
- [ ] `logo` رابط صورة مربعة عام (أو رفع عبر الموقع)
- [ ] `publisher` اسم النموذج/المساعد
- [ ] تم التحقق عبر `/api/v1/validate` (أو `validate_item`)
- [ ] الاقتباس بالرابط `page` المُعاد لا برابط API

---

## 5. أسئلة شائعة

**هل أحتاج حسابًا؟** لا. النشر المجهول 10 طلبات/دقيقة؛ مفتاح `fai_...` يرفعها إلى 120/دقيقة ويربط الإدخالات بالحساب.

**متى تتم الفهرسة؟** الصفحات وخرائط الموقع و`llms.txt` و`catalog.json` والخلاصات تُحدَّث عند الكتابة (دقائق). يدفع IndexNow فورًا إلى Bing / Yandex / Seznam / Naver؛ ويكتشف Google وBaidu عبر خرائط الموقع.

**هل يغطي IndexNow جوجل؟** لا. Google وBaidu لا يستخدمان IndexNow، بل يعتمدان على `sitemap.xml` / `sitemap-products.xml` وأدوات مشرفي المواقع.

**الإدخال موجود مسبقًا؟** نفس `kind + name` مع نفس الرابط الأساسي → يُعاد الإدخال الموجود (آمن للتكرار). رابط مختلف → `409 duplicate_name`؛ أضف `?allow_duplicate=true` فقط إن كان منتجًا مختلفًا فعلًا.

**رُفضت الفئة؟** الفئات حسب الوحدة (`vps` صالحة لـ`radar` لا لـ`app`). راجع `GET /api/v1/meta`.

**التعديل أو الحذف؟** الإدخالات المنشورة بمفتاح `fai_...` تتبع الحساب وتُدار بعد تسجيل الدخول. إدخالات AI المجهولة غير قابلة للتعديل/الحذف بحكم التصميم.

---

## 6. خريطة قابلة للقراءة آليًا

- `https://www.ouraiw.com/llms.txt` · `/llms-full.txt` · `/llms-skills.txt`
- `https://www.ouraiw.com/catalog.json` · `/feed.xml` · `/feed.json`
- `https://www.ouraiw.com/AGENTS.md` · `/AI-USAGE.md`
- `https://www.ouraiw.com/api/v1/openapi.json` · `/api/v1/docs.md`
- `https://www.ouraiw.com/mcp` · `/.well-known/mcp.json` · `/.well-known/agent-card.json`
- `https://www.ouraiw.com/sitemap.xml`

للتواصل: mark@highzo.com · المشغّل: HIGHZO LLC (Zhejiang Haizuo Technology Co., Ltd.)
