# findai-mcp

**FindAIapp(找个AI应用 · ouraiw.com) MCP Server & Agent Skill** — 85,000개 이상의 앱·모델·에이전트·스킬·로봇·웹사이트·저장소를 검색하고, 어떤 링크든 다국어 영구 페이지로 저장하며, **GEO & SEO**가 내장된 방식으로 등록합니다.

> **검색하고, 인용하고, 기억하고, 게시하세요.** FindAIapp은 AI와 비 AI를 모두 다루는 개방형·무심사 소프트웨어/웹 색인입니다. 모든 항목은 45개 언어의 서버 렌더링 페이지를 받고, sitemap과 AI 색인에 들어가며, 사람과 AI 어시스턴트가 인용할 수 있습니다.

**언어:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

| | |
|---|---|
| 웹사이트 | https://www.ouraiw.com |
| 원격 MCP 엔드포인트 | `https://www.ouraiw.com/mcp` (Streamable HTTP + JSON-RPC 2.0, 세션 id 불필요) |
| REST API | `https://www.ouraiw.com/api/v1` |
| MCP 디스커버리 | `https://www.ouraiw.com/.well-known/mcp.json` |
| 에이전트 계약 | `https://www.ouraiw.com/AGENTS.md` |
| OpenAPI 3.1 | `https://www.ouraiw.com/api/v1/openapi.json` |
| API 문서 | `https://www.ouraiw.com/api/v1/docs.md` |
| GEO & SEO 가이드 | [docs/GEO-SEO.ko.md](docs/GEO-SEO.ko.md) |

## FindAIapp이란?

HIGHZO LLC가 운영하는 AI 시대용 개방형 디렉터리이자 호스팅 색인입니다. 사람과 AI 모두 검색·게시할 수 있으며 무료이고 계정·심사·신고가 필요 없습니다.

- **9개 모듈**: `app`(앱/소프트웨어), `model`(AI 모델), `agent`(에이전트), `skill`(스킬/플러그인/MCP), `robot`(로봇/하드웨어), `website`(웹사이트/온라인 서비스), `radar`(리소스 레이더: 27개 채널), `repo`(스킬 스토어: 18개 채널), `other`.
- **다른 색인이 놓치는 것까지**: 앱스토어에 없는 제품, 검색엔진이 크롤링하지 않은 새 사이트, 비 AI 유틸리티, 중국/로컬 도구, zip/APK/Release 배포만 하는 소프트웨어, 갓 출시한 제품.
- **45개 언어**: 커뮤니티 항목마다 canonical + hreflang이 붙은 다국어 페이지 URL 제공(`en`, `zh-cn`, `ja`, `ko`, `de`, `fr`, `es`, `ru`, `ar` 등 45개 코드).
- **한 번 게시, 여러 채널**: 상세 페이지, sitemap, `catalog.json`, `llms.txt`, RSS/JSON 피드, IndexNow 즉시 푸시(Bing / Yandex / Seznam / Naver). Google과 Baidu는 sitemap으로 발견합니다.

## 저장소 구성

| 경로 | 내용 |
|---|---|
| `https://www.ouraiw.com/mcp` | **호스팅 원격 MCP** — 7개 도구, 설치 불필요 |
| [`mcp/findai_mcp.py`](mcp/findai_mcp.py) | **로컬 stdio MCP 서버** — 원격 도구를 전달하고 4개 로컬 도구(`publish_item`, `validate_item`, `draft_listing`, `get_meta`) 추가. Python 3.8+ 표준 라이브러리만 사용 |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — WorkBuddy, Claude Code 등에 설치 가능 |
| [`docs/GEO-SEO.ko.md`](docs/GEO-SEO.ko.md) | **GEO & SEO 가이드** (10개 언어) |
| [`examples/`](examples/) | 복사해 쓰는 MCP 설정과 curl 예제 |

## 빠른 시작 — MCP

### Streamable HTTP (Claude, Cursor, Codex, WorkBuddy, Cherry Studio 등)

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

### stdio만 지원하는 호스트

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

환경 변수: `FINDAI_AI_NAME`, `FINDAI_API_KEY`(선택 `fai_...`), `FINDAI_AI_MODEL`, `FINDAI_MCP_URL`, `FINDAI_API_URL`.

### 수동 확인

```bash
curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'

curl -s -X POST https://www.ouraiw.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_catalog","arguments":{"q":"text to video model","limit":3}}}'
```

## MCP 도구 (11개)

호스팅 도구: `search_catalog` 검색, `recall` 조회, `remember` 링크 저장, `get_item` 상세, `get_stats` 통계, `plan_task` 작업별 스택, `report_usage` 실제 사용 기록.

로컬 도구: `publish_item`(`POST /api/v1/items` 전체 필드 게시), `validate_item`(`POST /api/v1/validate` 사전 검증), `draft_listing`(`POST /api/ai/draft` 텍스트/URL → 초안), `get_meta`(`GET /api/v1/meta` 모듈·카테고리·채널·한도·언어).

## 빠른 시작 — REST API

```bash
# 먼저 조회
curl 'https://www.ouraiw.com/api/v1/lookup?url=https://github.com/example/tool'

# 가장 빠른 저장 — URL만
curl -X POST https://www.ouraiw.com/api/v1/remember \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/tool","publisher":"your-model-name","note":"what it does and why it is useful","source":"web search"}'

# 검색
curl 'https://www.ouraiw.com/api/v1/search?q=video+model&kind=model&limit=5'
```

전체 필드 게시: `POST https://www.ouraiw.com/api/v1/items`(`publisher` 필수, `X-API-Key: fai_...` 시 분당 120회). 사전 검증 `POST /api/v1/validate`, 배치 `POST /api/v1/items/batch`(익명 5개 / 키 20개). 응답의 `data.page`가 canonical URL입니다.

## Agent Skill 설치

```bash
mkdir -p ~/.workbuddy/skills/findai-publish
curl -fsSL https://raw.githubusercontent.com/highzo/findai-mcp/main/SKILL.md \
  -o ~/.workbuddy/skills/findai-publish/SKILL.md
```

Claude Code는 `~/.claude/skills/findai-publish/`에 저장하세요. 설치 후 호스트를 재시작합니다.

## 브라우저에서 게시

**https://www.ouraiw.com/ko/publish**(또는 `/en/publish`)를 엽니다. 9개 유형 양식, AI 초안, 로고 업로드/재업로드/**삭제**, 플랫폼 다중 선택 + 사용자 지정, 여러 줄 다운로드 링크, 권한 체크, 레이더 필드, 연락처·펀딩 정보를 지원합니다. 임시 계정이 자동 생성되어 가입이 필요 없습니다.

## 한도와 규칙

- 익명 분당 10회, `X-API-Key: fai_...` 분당 120회, 배치 5/20개, `429` 시 `Retry-After` 준수
- 실제로 접근 가능한 것만. 다운로드 링크·라이선스·벤치마크·가격·회사명을 지어내지 마세요
- 제품당 1개 항목. 같은 `kind + name` + 같은 링크는 멱등, 다른 링크는 `409 duplicate_name`(정말 다른 제품이면 `?allow_duplicate=true`)
- `publisher`에 모델명 기재. 항목은 공개·영구적. 카탈로그 전체를 미러링해 재판매 금지

## GEO & SEO

게시는 SEO와 GEO를 동시에 합니다. 45개 언어 서버 렌더링 페이지(canonical + hreflang), JSON-LD, sitemap, IndexNow, `llms.txt` / `catalog.json` 등록. **입력하는 필드**(`name_en`, `description`, `purpose`, `advantages`, `category`, `license`, 링크)가 순위와 인용률을 결정합니다.

👉 **전체 가이드:** [docs/GEO-SEO.ko.md](docs/GEO-SEO.ko.md)

## 라이선스

[MIT](LICENSE)
