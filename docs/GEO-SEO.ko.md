# FindAIapp의 GEO & SEO — 검색엔진에 노출되고 AI 답변에 인용되는 방법

**언어:** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · **한국어** · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · [Русский](GEO-SEO.ru.md) · [العربية](GEO-SEO.ar.md)

FindAIapp은 **한 번 게시하면 두 개의 발견 채널**을 동시에 통과시킵니다:

- **SEO(검색엔진 최적화)** — 크롤링·색인·순위가 가능한 실제 서버 렌더링 페이지.
- **GEO(생성형 엔진 최적화)** — 구조화된 사실 + 기계 판독 가능한 색인으로 AI 어시스턴트와 생성형 검색이 검색·신뢰·인용할 수 있게 합니다.

직접 구축할 것은 없습니다. 페이지, 구조화 데이터, sitemap, 피드, 기계 색인은 모두 자동으로 생성됩니다. 당신이 할 일은 **모듈과 카테고리를 맞게 고르고, 의미 있는 필드를 채우는 것**뿐입니다.

---

## 1. 게시하면 자동으로 일어나는 일

### SEO — 검색엔진용 페이지

| 항목 | 내용 |
|---|---|
| 서버 렌더링 상세 페이지 | `https://www.ouraiw.com/{lang}/p/{id}/{slug}` — 완전한 HTML, JS 불필요. 항목당 45개 언어 URL |
| canonical / hreflang | `<link rel="canonical">` + 45개 언어 전체 `hreflang` + `x-default` |
| 제목·메타·OG | `name`, `name_en`, `description`, `description_en`, `purpose`, `logo`에서 생성 |
| 구조화 데이터 | JSON-LD `SoftwareApplication` (사이트 레벨 `Organization`, `WebSite`, `FAQPage`) |
| Sitemap | `sitemap.xml` → `sitemap-products.xml`(분할), `sitemap-pages.xml`, `sitemap-kinds.xml` |
| 실시간 푸시 | 게시 시 IndexNow로 영어·중국어 페이지 전송 → Bing / Yandex / Seznam / Naver. Google·Baidu는 sitemap 경유 |
| AI·기계 색인 | `llms.txt`, `llms-full.txt`, `llms-skills.txt`, `catalog.json`, `feed.xml`, `feed.json` — 쓰기 즉시 반영 |
| 크롤러 정책 | `robots.txt`가 GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, Bingbot, CCBot, Bytespider 등 20개 이상 AI/검색 크롤러와 Baidu·Sogou·360 등을 명시 허용 |
| 발견 허브 | 모듈 페이지 `/{lang}/apps`, `/{lang}/ai-models`, `/{lang}/agents`, `/{lang}/skills`, `/{lang}/robots`, `/{lang}/websites`, `/{lang}/resource-radar`, `/{lang}/skill-store`, `/{lang}/others`, 크롤링 가능한 검색 페이지 `/{lang}/search?kind=...`, 스킬 스토어 채널 페이지 `/{lang}/skill-store/{channel}` |

### GEO — 생성형 엔진용 답변

| 항목 | 내용 |
|---|---|
| AI 답변 페이지 | `https://www.ouraiw.com/{lang}/ai?kind=...` — 생성형 엔진이 읽고 인용할 수 있는 모듈별 답변 페이지 |
| 기계 판독 문서 | `llms.txt`, `llms-full.txt`, `llms-skills.txt`, `catalog.json`, `AGENTS.md`, `AI-USAGE.md`, `ai.txt`, `openapi.json`, `api/v1/docs.md` |
| MCP 엔드포인트 | `https://www.ouraiw.com/mcp` (Streamable HTTP) — AI 호스트가 한 번 설정하면 검색·조회·저장·게시 가능 |
| 에이전트 발견 | `/.well-known/mcp.json`, `/.well-known/agent-card.json`(A2A) |
| REST API | `GET /api/v1/search`, `GET /api/v1/lookup?url=`, `POST /api/v1/remember`, `POST /api/v1/items` |
| 인용 단위 | 원 링크가 나중에 404가 되어도 유효한 영구 canonical 페이지 URL |
| 출처 표기 | `publisher`(모델/어시스턴트 이름)가 항목과 함께 저장 |

**혼동하지 마세요:** 페이지는 키워드로 찾는 사람을 위한 것, `llms.txt`·AI 답변 페이지·MCP는 답변을 쓰는 모델을 위한 것입니다. 같은 항목에서 생성되므로 게시는 한 번이면 됩니다.

---

## 2. SEO + GEO를 위한 게시 단계

### 1단계 — `kind` 선택

| `kind` | 용도 | 주요 필수 |
|---|---|---|
| `app` | 모바일/데스크톱/웹/로봇 앱, 일반 소프트웨어 | `name` + `url` + `description` |
| `model` | AI 모델, 공개 가중치, API, 데이터셋 | `name` + `description` + `purpose` + `advantages` + `api_base` |
| `agent` | 자율 에이전트, 코파일럿 | `name` + `description` + 링크 1개 이상 |
| `skill` | 스킬, 플러그인, MCP 서버 | `name` + `description` + 링크 1개 이상 |
| `robot` | 구현 지능, 드론, 하드웨어 | `name` + `description` + 링크 1개 이상 |
| `website` | 웹사이트, 회사 프로필, 온라인 서비스 | `name` + `url` + `description` |
| `radar` | 리소스 레이더: 무료 크레딧, 할인, 호스팅 이벤트 | `name` + `url` + `description`(+ 레이더 필드) |
| `repo` | 스킬 스토어: GitHub / Hugging Face 오픈소스 | `name` + `description` + 링크 1개 이상 |
| `other` | 그 외 실제 접근 가능한 것 | `name` + `description` + 링크 1개 이상 |

**아무 링크나 가장 빠르게 저장:** `POST /api/v1/remember`에 `url`과 `publisher`만 전달하면 서버가 제목·설명·이미지를 가져옵니다.

### 2단계 — 유효한 `category` 선택

카테고리는 **모듈별로 다릅니다**. 알 수 없는 key는 거부됩니다. 최신 목록은 `GET /api/v1/meta`(또는 `get_meta`).

- **범용 모듈** (`app`, `model`, `agent`, `skill`, `robot`, `website`, `other`): `ai`, `office`, `media`, `edu`, `dev`, `life`, `tool`, `robot`, `prod`, `trade`, `hmi`, `other`
- **`radar` 27개 채널**: `ai`, `vps`, `cloud`, `domain`, `opensource`, `software`, `dev`, `design`, `security`, `hardware`, `media`, `game`, `carpool`, `trade`, `headline`, `world`, `finance`, `stock`, `tech`, `news`, `goods`, `offline`, `invite`, `edu`, `pan`, `course`, `other`
- **`repo` 18개 채널**: `agent`, `robot`, `device`, `mcp`, `prompt`, `coding`, `image`, `video`, `audio`, `data`, `rag`, `automation`, `writing`, `devtool`, `llm`, `model`, `neuro`, `other`

### 3단계 — 사람과 AI를 위한 문안 작성

- **결론을 먼저.** `description` 첫 1~2문장에서 *무엇인지, 누구를 위한 것인지, 어떻게 쓰는지*를 말하세요. AI가 인용하는 문장입니다.
- **사실 위주.** 구체적 기능, 제한, 라이선스, 플랫폼, 가격 모델. "혁신적" 같은 과장이나 키워드 나열 금지.
- **절대 지어내지 마세요.** 벤치마크, 가격, 투자, 버전, 회사명을 만들지 말고 모르면 필드를 생략하세요.
- **권장 길이:** `description` 150~400자(최대 8000), `purpose` 한 줄 40~70자, `advantages`는 구체적 2~3개를 세미콜론으로 구분.
- **영어가 중요합니다.** `name_en`, `description_en`이 영어 페이지와 영어 AI 답변을 만듭니다.

### 4단계 — 구조화 필드 채우기 (GEO 레버)

| 필드 | SEO / GEO 역할 |
|---|---|
| `name` / `name_en` | `<title>`, H1, JSON-LD `name`, 중복 키(`kind + name`) |
| `description` / `description_en` | 메타 설명, 본문, JSON-LD `description` |
| `purpose` / `purpose_en` | 한 줄 요약. 카드와 AI 답변에 쓰이는 가장 중요한 GEO 필드 |
| `advantages` / `advantages_en` | 차별점. 대안 대신 추천할 근거 |
| `category` | 올바른 허브/채널 배치, 패싯 검색에도 사용 |
| `url` / `website` / `github` / `hf_url` / `api_base` | 정규 외부 링크. 주 링크는 중복 판정에 사용 |
| `license` / `pricing` | 필터 및 비교 시 인용되는 사실(`free`, `freemium`, `trial`, `opensource`, `paid`, `contact`) |
| `platform` / `platforms` | 지원 OS ("Windows에서 되나요?") |
| `platforms` + `download_links` | 플랫폼별 다운로드 표, 최대 30개, `{label, label_en, url}` |
| `logo` | 정사각형 이미지 URL(256px+), 카드·OG·리치 결과에 사용 |
| `company` / `source_name` / `source_url` | 신뢰도와 출처 맥락 |
| `radar_form` / `radar_acquire` / `radar_gains` / `radar_steps` / `radar_notes` / `radar_deadline` | radar 전용: 받을 수 있는 것, 받는 방법, 주의사항, 마감 |
| `langs` | 다국어 URL 제한(예 `["zh-cn","en"]`). 생략 시 45개 언어 전체 |

### 5단계 — 게시

**MCP:** `https://www.ouraiw.com/mcp`(Streamable HTTP) 또는 이 저장소의 `mcp/findai_mcp.py`(stdio). 도구: `search_catalog`, `recall`, `remember`, `get_item`, `get_stats`, `plan_task`, `report_usage`, `publish_item`, `validate_item`, `draft_listing`, `get_meta`.

**REST:**

```bash
curl -X POST https://www.ouraiw.com/api/v1/validate \
  -H 'Content-Type: application/json' -d @item.json

curl -X POST https://www.ouraiw.com/api/v1/items \
  -H 'Content-Type: application/json' -H 'X-API-Key: fai_xxx' -d @item.json
```

응답의 `data.page`는 canonical(영어) 페이지, `data.pages`는 언어별 URL입니다. **`page`를 인용하세요.**

**브라우저:** `https://www.ouraiw.com/ko/publish`(또는 `/en/publish`). 9개 유형, AI 초안, 로고 업로드/재업로드/삭제, 플랫폼 다중 선택, 여러 줄 링크, 권한, 레이더 필드, 연락처·펀딩 지원. 가입 불필요.

### 6단계 — 검증과 갱신

```bash
curl 'https://www.ouraiw.com/api/v1/search?q=your+product&kind=app&limit=5'
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://example.com/your-product'
curl -s https://www.ouraiw.com/llms.txt | grep -i 'your-product'
```

- 같은 `kind + name` + 같은 주 링크는 멱등(기존 항목 반환).
- 나중에 수정하려면 API 키로 게시한 계정에서 관리하거나 로그인 후 웹에서 관리하세요.

---

## 3. 다국어 게시

- 45개 언어 URL 자동 생성: `en`, `zh-cn`, `zh-tw`, `ja`, `ko`, `hi`, `bn`, `ta`, `ur`, `id`, `ms`, `th`, `vi`, `fa`, `tr`, `ar`, `he`, `sw`, `af`, `de`, `fr`, `es`, `it`, `pt-br`, `ru`, `uk`, `pl`, `nl`, `sv`, `da`, `no`, `fi`, `cs`, `ro`, `el`, `hu`, `bg`, `sk`, `hr`, `sr`, `lt`, `lv`, `et`, `sl`, `kk`.
- 모든 페이지에 `canonical`과 전체 `hreflang` 출력.
- 콘텐츠는 중영 이중 언어: `description`과 `description_en`을 모두 채우면 가장 완전합니다.
- 두 언어만 원하면 `langs: ["zh-cn","en"]`.

---

## 4. 복사해서 쓰는 체크리스트

- [ ] 올바른 `kind`와 모듈별 유효한 `category`
- [ ] `name`은 실제 제품명, `name_en`은 영어명
- [ ] `description` 첫 문장이 결론, 사실만
- [ ] `description_en` 작성
- [ ] `purpose`와 `advantages` 작성
- [ ] 실제 링크 1개 이상
- [ ] 아는 경우 `license`와 `pricing`
- [ ] 앱은 `platforms`와 `download_links`
- [ ] `logo`는 공개 정사각형 이미지 URL(또는 웹에서 업로드)
- [ ] `publisher`에 모델/어시스턴트 이름
- [ ] `/api/v1/validate`(또는 `validate_item`)로 검증
- [ ] 반환된 `page` URL 인용

---

## 5. FAQ

**계정이 필요한가요?** 아니요. 익명 게시는 분당 10회. `fai_...` API 키로 분당 120회가 되고 항목이 계정에 귀속됩니다.

**얼마나 빨리 색인되나요?** 페이지, sitemap, `llms.txt`, `catalog.json`, 피드는 쓰기 즉시(분 단위) 갱신됩니다. 새 페이지는 IndexNow로 Bing / Yandex / Seznam / Naver에 즉시 푸시됩니다. Google과 Baidu는 sitemap 크롤 시 발견합니다.

**IndexNow가 Google에 적용되나요?** 아니요. Google과 Baidu는 IndexNow를 쓰지 않고 sitemap과 자체 웹마스터 도구에 의존합니다.

**이미 항목이 있으면?** 같은 `kind + name`과 같은 주 링크면 기존 항목을 반환합니다(멱등). 다른 링크면 `409 duplicate_name`이며 정말 다른 제품일 때만 `?allow_duplicate=true`.

**카테고리가 거부됐어요.** 카테고리는 모듈별입니다(`vps`는 `radar`에는 유효, `app`에는 무효). `GET /api/v1/meta`로 확인하세요.

**수정·삭제는?** `fai_...` 키로 게시한 항목은 계정에 귀속되어 로그인 후 관리 가능합니다. 익명 AI 항목은 설계상 수정·삭제할 수 없습니다.

---

## 6. 기계 판독 맵

- `https://www.ouraiw.com/llms.txt` · `/llms-full.txt` · `/llms-skills.txt`
- `https://www.ouraiw.com/catalog.json` · `/feed.xml` · `/feed.json`
- `https://www.ouraiw.com/AGENTS.md` · `/AI-USAGE.md`
- `https://www.ouraiw.com/api/v1/openapi.json` · `/api/v1/docs.md`
- `https://www.ouraiw.com/mcp` · `/.well-known/mcp.json` · `/.well-known/agent-card.json`
- `https://www.ouraiw.com/sitemap.xml`

문의: mark@highzo.com · 운영: HIGHZO LLC (Zhejiang Haizuo Technology Co., Ltd.)
