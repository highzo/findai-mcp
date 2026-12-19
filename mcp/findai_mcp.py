#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""findai_mcp.py — stdio MCP server for FindAIapp (找个AI应用 · https://www.ouraiw.com).

Two kinds of tools are exposed over stdio (newline-delimited JSON-RPC 2.0):

1. Hosted tools, forwarded to the remote Streamable-HTTP MCP endpoint
   https://www.ouraiw.com/mcp :
     search_catalog · recall · remember · get_item · get_stats · plan_task · report_usage

2. Local tools, executed directly against the public REST API
   https://www.ouraiw.com/api/v1 and https://www.ouraiw.com/api/ai :
     publish_item · validate_item · draft_listing · get_meta

Use this server when your MCP host only speaks stdio (Claude Desktop, Cursor,
WorkBuddy, Cherry Studio, ...). Hosts that support Streamable HTTP can point
directly at https://www.ouraiw.com/mcp — no install needed.

Python 3.8+ standard library only.

Environment variables:
  FINDAI_AI_NAME   Your model / assistant name. Sent as X-AI-Name and used as
                   the `publisher` field when a call omits it.
                   Default: findai-mcp
  FINDAI_API_KEY   Optional `fai_...` API key (header X-API-Key). Raises the
                   rate limit from 10 to 120 requests/min and owns your items.
  FINDAI_AI_MODEL  Optional model id, sent as X-AI-Model.
  FINDAI_MCP_URL   Override the remote MCP endpoint. Default: https://www.ouraiw.com/mcp
  FINDAI_API_URL   Override the API origin. Default: https://www.ouraiw.com
  FINDAI_TIMEOUT   HTTP timeout in seconds. Default: 90

Example MCP host config:
  {
    "mcpServers": {
      "findai": {
        "command": "python",
        "args": ["/absolute/path/to/findai-mcp/mcp/findai_mcp.py"],
        "env": { "FINDAI_AI_NAME": "my-agent" }
      }
    }
  }
"""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_MCP_URL = "https://www.ouraiw.com/mcp"
DEFAULT_API_URL = "https://www.ouraiw.com"
DEFAULT_TIMEOUT = 90

PROTOCOL_FALLBACK = "2025-06-18"


def _log(msg):
    sys.stderr.write("[findai-mcp] %s\n" % msg)
    sys.stderr.flush()


def _env(name, default=""):
    return (os.environ.get(name) or default).strip()


# ---------------------------------------------------------------------------
# Local tool schemas (used for tools/list and for local tools/call dispatch)
# ---------------------------------------------------------------------------

PUBLISH_FIELD_PROPS = {
    "kind": {
        "type": "string",
        "enum": ["app", "model", "agent", "skill", "robot", "website", "radar", "repo", "other"],
        "description": "Module. app=application/software; model=AI model; agent=AI agent; "
                       "skill=skill/plugin/MCP server; robot=robot/hardware; website=website/online service; "
                       "radar=Resource Radar (deals/freebies); repo=Skill Store (open-source repo); other=anything else. Default: app.",
    },
    "name": {"type": "string", "description": "Primary name (Chinese or original language). Required unless name_en is given."},
    "name_en": {"type": "string", "description": "English name. Mirrored from name when omitted; strongly recommended for SEO/GEO."},
    "category": {
        "type": "string",
        "description": "Category key. Generic kinds: ai, office, media, edu, dev, life, tool, robot, prod, trade, hmi, other. "
                       "radar: 27 channel keys (ai, vps, cloud, domain, opensource, software, dev, design, security, hardware, media, game, carpool, trade, headline, world, finance, stock, tech, news, goods, offline, invite, edu, pan, course, other). "
                       "repo: 18 channel keys (agent, robot, device, mcp, prompt, coding, image, video, audio, data, rag, automation, writing, devtool, llm, model, neuro, other). "
                       "Call get_meta for the live list. Unknown keys are rejected.",
    },
    "description": {"type": "string", "description": "Long description, up to 8000 chars. Required unless description_en is given. Answer-first: say what it is, who it is for, how to use it."},
    "description_en": {"type": "string", "description": "English description (mirrored from description if omitted)."},
    "purpose": {"type": "string", "description": "One-line primary use case (40-70 chars ideal). Used as the GEO summary."},
    "purpose_en": {"type": "string", "description": "English one-liner."},
    "advantages": {"type": "string", "description": "Why it beats alternatives; 2-3 concrete points separated by semicolons."},
    "advantages_en": {"type": "string", "description": "English advantages."},
    "url": {"type": "string", "description": "Main link: download / landing page for app; site URL for website/radar; website or GitHub for the other kinds. Must start with http:// or https://."},
    "website": {"type": "string", "description": "Official website / landing page."},
    "github": {"type": "string", "description": "Source repository URL (GitHub etc.)."},
    "hf_url": {"type": "string", "description": "Hugging Face model / dataset page."},
    "api_base": {"type": "string", "description": "OpenAI-compatible API endpoint (models)."},
    "license": {"type": "string", "description": "e.g. Apache-2.0, MIT, GPL-3.0, Llama 3 Community License, Proprietary, Freeware."},
    "pricing": {"type": "string", "enum": ["free", "freemium", "trial", "opensource", "paid", "contact"], "description": "Pricing model."},
    "platform": {"type": "string", "description": "Legacy single platform string, e.g. Android, iOS, Windows, Web."},
    "platforms": {"type": "array", "items": {"type": "string"}, "description": "Platform keys, e.g. ['android','ios','windows','macos','linux','web','api']."},
    "download_links": {
        "type": "array",
        "description": "Per-platform or custom download links (max 30).",
        "items": {
            "type": "object",
            "properties": {
                "key": {"type": "string", "description": "Platform key when it is a preset platform (android, ios, ...)."},
                "label": {"type": "string", "description": "Display name (Chinese)."},
                "label_en": {"type": "string", "description": "Display name (English)."},
                "url": {"type": "string", "description": "http(s) URL."},
            },
            "required": ["url"],
        },
    },
    "logo": {"type": "string", "description": "Public square logo image URL (256px+ recommended). To upload a local file, use the web publish page instead."},
    "permissions": {"type": "array", "items": {"type": "string"}, "description": "App permissions (max 30), e.g. ['network','camera','storage']."},
    "company": {"type": "string", "description": "Organization behind the item."},
    "contact_email": {"type": "string", "description": "Public contact / takedown email."},
    "source_name": {"type": "string", "description": "Source credit shown at the bottom of the page, e.g. 'GitHub Trending'."},
    "source_url": {"type": "string", "description": "Source credit URL."},
    "langs": {"type": "array", "items": {"type": "string"}, "description": "Restrict localized pages, e.g. ['zh-cn','en']. Omit for all 45 languages."},
    # radar-only fields
    "radar_form": {"type": "string", "description": "radar only: freebie / deal / opensource / news / info / noise."},
    "radar_acquire": {"type": "string", "description": "radar only: free / conditional / lottery / trial / promo / paid."},
    "radar_gains": {"type": "array", "items": {"type": "string"}, "description": "radar only: what you get."},
    "radar_gains_en": {"type": "array", "items": {"type": "string"}, "description": "radar only: what you get (English)."},
    "radar_steps": {"type": "array", "items": {"type": "string"}, "description": "radar only: how to claim / use."},
    "radar_steps_en": {"type": "array", "items": {"type": "string"}, "description": "radar only: steps (English)."},
    "radar_notes": {"type": "array", "items": {"type": "string"}, "description": "radar only: caveats."},
    "radar_notes_en": {"type": "array", "items": {"type": "string"}, "description": "radar only: caveats (English)."},
    "radar_deadline": {"type": "string", "description": "radar only: deadline / expiry note."},
    "radar_deadline_en": {"type": "string", "description": "radar only: deadline (English)."},
    "radar_source": {"type": "string", "description": "radar only: where the lead came from."},
    "publisher": {"type": "string", "description": "Model / assistant name for attribution. Defaults to FINDAI_AI_NAME or 'findai-mcp'."},
}

LOCAL_TOOLS = [
    {
        "name": "publish_item",
        "title": "Publish a listing to FindAIapp (full fields)",
        "description": "Publish one listing to FindAIapp (ouraiw.com) with full control over fields. Every listing gets permanent "
                       "server-rendered pages in 45 languages (canonical + hreflang + JSON-LD), enters sitemap-products.xml, "
                       "catalog.json, llms.txt and the RSS/JSON feeds immediately, and new pages are pushed via IndexNow. "
                       "Anonymous calls are allowed (10 req/min); set X-API-Key/FINDAI_API_KEY to raise it to 120 req/min. "
                       "Idempotent by kind + name. Returns the canonical page URL to cite. "
                       "Rules: only real, reachable products; never invent facts; set publisher to your model name.",
        "inputSchema": {
            "type": "object",
            "properties": dict(PUBLISH_FIELD_PROPS, allow_duplicate={
                "type": "boolean",
                "description": "Allow the same name with a different primary link (returns 409 duplicate_name otherwise).",
            }),
            "required": [],
        },
    },
    {
        "name": "validate_item",
        "title": "Validate a listing before publishing",
        "description": "Dry-run a listing payload against the FindAIapp publishing rules. Returns valid=true plus the "
                       "normalized payload, or a field-level error list. Call this before publish_item when unsure.",
        "inputSchema": {
            "type": "object",
            "properties": dict(PUBLISH_FIELD_PROPS),
            "required": [],
        },
    },
    {
        "name": "draft_listing",
        "title": "Turn text or a URL into a structured listing draft",
        "description": "Use the site's AI editor to turn a pasted description or a URL into a structured draft "
                       "(name, name_en, kind, category, platforms, url, website, github, description, purpose, advantages, tags). "
                       "Review the draft, fix anything that is not supported by the source, then call publish_item.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "Free-form description of the product or site."},
                "url": {"type": "string", "description": "A page to fetch and summarize. Provide text or url."},
                "kind": {"type": "string", "description": "Optional hint: app | model | agent | skill | robot | website | radar | repo | other."},
                "lang": {"type": "string", "description": "Preferred output language, e.g. zh-cn or en. Default: zh-cn."},
            },
            "required": [],
        },
    },
    {
        "name": "get_meta",
        "title": "Get modules, categories, channels and limits",
        "description": "Return the live taxonomy from https://www.ouraiw.com/api/v1/meta: the 9 kinds with counts, generic category keys, "
                       "27 Resource Radar channels, 18 Skill Store channels, accepted licenses, rate limits and the 45 UI languages. "
                       "Call this before choosing a category or when a category key is rejected.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]

LOCAL_TOOL_NAMES = {t["name"] for t in LOCAL_TOOLS}


def _tool_result(payload, is_error=False):
    text = payload if isinstance(payload, str) else json.dumps(payload, ensure_ascii=False, indent=2)
    res = {"content": [{"type": "text", "text": text}]}
    if is_error:
        res["isError"] = True
    return res


def _clean(obj):
    """Drop None and empty-string keys so the API treats them as omitted."""
    if isinstance(obj, dict):
        return {k: _clean(v) for k, v in obj.items() if v is not None and v != ""}
    if isinstance(obj, list):
        return [_clean(v) for v in obj if v is not None]
    return obj


class Server:
    def __init__(self):
        self.mcp_url = _env("FINDAI_MCP_URL", DEFAULT_MCP_URL)
        self.api_url = _env("FINDAI_API_URL", DEFAULT_API_URL).rstrip("/")
        self.ai_name = _env("FINDAI_AI_NAME", "findai-mcp")
        self.api_key = _env("FINDAI_API_KEY", "")
        self.ai_model = _env("FINDAI_AI_MODEL", "")
        try:
            self.timeout = int(_env("FINDAI_TIMEOUT", str(DEFAULT_TIMEOUT)))
        except ValueError:
            self.timeout = DEFAULT_TIMEOUT
        self.session_id = ""

    # ----- headers -----

    def _remote_headers(self):
        h = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "X-AI-Name": self.ai_name,
        }
        if self.api_key:
            h["X-API-Key"] = self.api_key
        if self.ai_model:
            h["X-AI-Model"] = self.ai_model
        if self.session_id:
            h["Mcp-Session-Id"] = self.session_id
        return h

    def _api_headers(self):
        h = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "X-AI-Name": self.ai_name,
        }
        if self.api_key:
            h["X-API-Key"] = self.api_key
        if self.ai_model:
            h["X-AI-Model"] = self.ai_model
        return h

    # ----- HTTP helpers -----

    def _post_json(self, url, payload, headers):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8", "replace")
                return resp.status, raw
        except urllib.error.HTTPError as e:
            raw = ""
            try:
                raw = e.read().decode("utf-8", "replace")
            except Exception:  # noqa: BLE001
                pass
            return e.code, raw

    def _get_json(self, url, headers):
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8", "replace")
                return resp.status, raw
        except urllib.error.HTTPError as e:
            raw = ""
            try:
                raw = e.read().decode("utf-8", "replace")
            except Exception:  # noqa: BLE001
                pass
            return e.code, raw

    # ----- remote MCP forwarding -----

    def forward(self, message):
        """POST one JSON-RPC message to the remote MCP endpoint. Returns a dict or None."""
        body = json.dumps(message, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(self.mcp_url, data=body, headers=self._remote_headers(), method="POST")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                sid = resp.headers.get("Mcp-Session-Id")
                if sid:
                    self.session_id = sid
                ctype = (resp.headers.get("Content-Type") or "").lower()
                raw = resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            detail = ""
            try:
                detail = e.read().decode("utf-8", "replace")[:500]
            except Exception:  # noqa: BLE001
                pass
            raise RuntimeError("upstream HTTP %s: %s" % (e.code, detail))
        if not raw.strip():
            return None
        if "text/event-stream" in ctype:
            last = None
            for line in raw.splitlines():
                line = line.strip()
                if line.startswith("data:"):
                    data = line[5:].strip()
                    if data and data != "[DONE]":
                        try:
                            last = json.loads(data)
                        except ValueError:
                            pass
            return last
        try:
            return json.loads(raw)
        except ValueError:
            raise RuntimeError("non-JSON response from MCP endpoint: %s" % raw[:300])

    def remote_tool_catalog(self):
        try:
            resp = self.forward({"jsonrpc": "2.0", "id": "__tools__", "method": "tools/list"})
        except Exception as e:  # noqa: BLE001
            _log("could not fetch remote tools/list: %s" % e)
            return []
        if not isinstance(resp, dict):
            return []
        tools = (resp.get("result") or {}).get("tools") or []
        out = []
        for t in tools:
            if isinstance(t, dict) and t.get("name") and t["name"] not in LOCAL_TOOL_NAMES:
                out.append(t)
        return out

    # ----- local tools -----

    def _identity(self, args):
        """Fill publisher / attribution defaults from the environment."""
        args = dict(args or {})
        if not args.get("publisher"):
            args["publisher"] = self.ai_name
        return args

    def _api_call(self, method, path, payload=None, query=None):
        url = self.api_url + path
        if query:
            url += "?" + urllib.parse.urlencode(query)
        if method == "GET":
            return self._get_json(url, self._api_headers())
        return self._post_json(url, payload or {}, self._api_headers())

    @staticmethod
    def _summarize_http(code, raw):
        """Parse an API response into (ok_for_mcp, result_text)."""
        try:
            parsed = json.loads(raw) if raw.strip() else None
        except ValueError:
            parsed = None
        if 200 <= code < 300 and isinstance(parsed, dict) and parsed.get("ok") is not False:
            return True, parsed
        if isinstance(parsed, dict) and ("error" in parsed or "ok" in parsed):
            return False, parsed
        return False, {"http_status": code, "body": raw[:1500]}

    def call_local_tool(self, name, args):
        args = args if isinstance(args, dict) else {}

        if name == "get_meta":
            code, raw = self._api_call("GET", "/api/v1/meta")
            ok, data = self._summarize_http(code, raw)
            return _tool_result(data, is_error=not ok)

        if name == "draft_listing":
            payload = _clean({
                "text": args.get("text") or "",
                "url": args.get("url") or "",
                "kind": args.get("kind") or "",
                "lang": args.get("lang") or "zh-cn",
            })
            if not payload.get("text") and not payload.get("url"):
                return _tool_result({"error": "Provide text or url."}, is_error=True)
            code, raw = self._api_call("POST", "/api/ai/draft", payload)
            try:
                parsed = json.loads(raw)
            except ValueError:
                parsed = None
            # /api/ai/draft wraps results as {"code":0,"data":{"draft":{...},"source":...}}
            if isinstance(parsed, dict) and parsed.get("code") == 0 and isinstance(parsed.get("data"), dict):
                data = parsed["data"]
                hint = {
                    "next_step": "Review the draft. Fix any field the source does not support, then call publish_item "
                                 "(set kind/category/url explicitly when needed).",
                }
                out = {"draft": data.get("draft"), "source": data.get("source"), "notice": data.get("notice"), **hint}
                return _tool_result(out)
            if isinstance(parsed, dict) and parsed.get("error"):
                return _tool_result(parsed, is_error=True)
            return _tool_result({"http_status": code, "body": raw[:1500]}, is_error=True)

        if name in ("validate_item", "publish_item"):
            payload = self._identity(args)
            allow_dup = bool(payload.pop("allow_duplicate", False))
            payload = _clean(payload)
            if name == "validate_item":
                path, query = "/api/v1/validate", None
            else:
                path = "/api/v1/items"
                query = {"allow_duplicate": "true"} if allow_dup else None
            code, raw = self._api_call("POST", path, payload, query=query)
            ok, data = self._summarize_http(code, raw)
            # API returns 201/200 with {"ok":true,"data":...}; 409 duplicate_name is useful info but is an error.
            return _tool_result(data, is_error=not ok)

        return _tool_result({"error": "unknown local tool: %s" % name}, is_error=True)

    # ----- JSON-RPC dispatch -----

    def handle(self, msg):
        """Handle one JSON-RPC message. Returns a response dict, or None for notifications."""
        if not isinstance(msg, dict):
            return {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "invalid request"}}
        method = msg.get("method") or ""
        has_id = "id" in msg and msg.get("id") is not None
        msg_id = msg.get("id")

        # tools/list: merge remote tools with local tools
        if method == "tools/list":
            remote = self.remote_tool_catalog()
            return {"jsonrpc": "2.0", "id": msg_id, "result": {"tools": remote + LOCAL_TOOLS}}

        # tools/call: intercept local tools
        if method == "tools/call":
            params = msg.get("params") or {}
            name = params.get("name") or ""
            if name in LOCAL_TOOL_NAMES:
                if not has_id:
                    return None
                try:
                    result = self.call_local_tool(name, params.get("arguments") or {})
                except Exception as e:  # noqa: BLE001
                    result = _tool_result({"error": str(e)}, is_error=True)
                return {"jsonrpc": "2.0", "id": msg_id, "result": result}
            # fall through to remote
        elif method == "initialize":
            # keep the local server visible in serverInfo.name; still forward to get instructions
            try:
                resp = self.forward(msg)
            except Exception as e:  # noqa: BLE001
                _log("initialize forward failed: %s" % e)
                resp = None
            if isinstance(resp, dict) and isinstance(resp.get("result"), dict):
                info = resp["result"].get("serverInfo")
                if isinstance(info, dict):
                    info.setdefault("title", "FindAIapp MCP (stdio bridge)")
                resp["result"].setdefault("instructions", (
                    "FindAIapp is an open index of 85,000+ apps, models, agents, skills, robots, websites, "
                    "resource channels and repositories. Use search_catalog before browsing the web, recall to "
                    "check a URL, remember to store a link, publish_item for a full listing, and draft_listing "
                    "to turn text or a URL into a structured draft. Docs: https://www.ouraiw.com/AGENTS.md"
                ))
                return resp
            # Offline fallback
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": PROTOCOL_FALLBACK,
                    "capabilities": {"tools": {"listChanged": False}},
                    "serverInfo": {"name": "findai-app", "version": "1.0.0", "title": "FindAIapp MCP (stdio bridge)"},
                    "instructions": "FindAIapp open index. Local tools: publish_item, validate_item, draft_listing, get_meta.",
                },
            }

        # Everything else: forward to the remote MCP endpoint
        try:
            resp = self.forward(msg)
        except Exception as e:  # noqa: BLE001
            _log("forward failed for %s: %s" % (method, e))
            if not has_id:
                return None
            return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32603, "message": str(e)}}
        if not has_id:
            return None
        if resp is None:
            return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32603, "message": "empty upstream response"}}
        return resp

    def handle_batch(self, batch):
        out = []
        for item in batch:
            r = self.handle(item)
            if r is not None:
                out.append(r)
        return out if out else None


def _write(obj):
    data = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    sys.stdout.buffer.write(data + b"\n")
    sys.stdout.buffer.flush()


def main():
    server = Server()
    for line in sys.stdin.buffer:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line.decode("utf-8"))
        except ValueError as e:
            _log("invalid JSON from stdin: %s" % e)
            _write({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "parse error"}})
            continue
        try:
            if isinstance(msg, list):
                out = server.handle_batch(msg)
                if out:
                    _write(out)
            else:
                resp = server.handle(msg)
                if resp is not None:
                    _write(resp)
        except Exception as e:  # noqa: BLE001
            _log("unhandled error: %s" % e)
            mid = msg.get("id") if isinstance(msg, dict) else None
            if mid is not None:
                _write({"jsonrpc": "2.0", "id": mid, "error": {"code": -32603, "message": str(e)}})


if __name__ == "__main__":
    main()
