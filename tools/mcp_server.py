#!/usr/bin/env python3
"""Model Context Protocol server over the tracker data.

Exposes the same data/*.json files the site is generated from as
MCP tools, so an AI assistant can answer questions like "what is
left in Chained Beasts" or "which games have missables" from the
source of truth instead of scraping the pages.

Transport is stdio with newline-delimited JSON-RPC 2.0, per the
MCP specification. No third-party dependencies: the protocol
surface used here (initialize, tools/list, tools/call, ping) is
small enough to implement directly and test.

Run it from the repo root:

    python3 tools/mcp_server.py

Tools:
  list_games        every game with totals and scope note
  get_game          one game's sections and achievements
  search            achievements matching a text query
  library_totals    games / achievements / Gamerscore across all
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
PROTOCOL_VERSION = "2025-06-18"
SERVER_INFO = {"name": "achievement-trackers", "version": "1.0.0"}


def load_games(data_dir=DATA_DIR):
    games = []
    for path in sorted(Path(data_dir).glob("*.json")):
        if path.name == "schema.json":
            continue
        games.append(json.loads(path.read_text(encoding="utf-8")))
    return games


def achievements_of(game):
    for section in game["sections"]:
        for ach in section.get("achievements", []):
            yield section, ach


def tool_list_games(games, _args):
    return [
        {
            "slug": g["slug"],
            "title": g["title"],
            "achievements": g["total_count"],
            "gamerscore": g["total_gs"],
            "windows": g["windows"],
            "scope_note": g["scope_note"],
        }
        for g in games
    ]


def tool_get_game(games, args):
    slug = args.get("slug", "")
    for game in games:
        if game["slug"] == slug:
            return {
                "slug": game["slug"],
                "title": game["title"],
                "tagline": game["tagline"],
                "scope_note": game["scope_note"],
                "order_note": game["order_note"],
                "total_count": game["total_count"],
                "total_gs": game["total_gs"],
                "sources": game["sources"],
                "sections": [
                    {
                        "id": s["id"],
                        "title": s["title"],
                        "intro": s.get("intro", ""),
                        "achievements": [
                            {
                                "id": a["id"],
                                "name": a["name"],
                                "gs": a["gs"],
                                "req": a["req"],
                                "how": a["how"],
                            }
                            for a in s.get("achievements", [])
                        ],
                    }
                    for s in game["sections"]
                ],
            }
    raise ValueError(f"no game with slug {slug!r}")


def tool_search(games, args):
    query = (args.get("query") or "").strip().lower()
    if not query:
        raise ValueError("query must not be empty")
    limit = int(args.get("limit") or 25)
    hits = []
    for game in games:
        for section, ach in achievements_of(game):
            haystack = " ".join(
                [ach["name"], ach["req"], ach["how"], game["title"]]
            ).lower()
            if query in haystack:
                hits.append(
                    {
                        "game": game["title"],
                        "slug": game["slug"],
                        "section": section["title"],
                        "name": ach["name"],
                        "gs": ach["gs"],
                        "req": ach["req"],
                    }
                )
                if len(hits) >= limit:
                    return hits
    return hits


def tool_library_totals(games, _args):
    return {
        "games": len(games),
        "achievements": sum(g["total_count"] for g in games),
        "gamerscore": sum(g["total_gs"] for g in games),
    }


TOOLS = [
    {
        "name": "list_games",
        "description": "List every tracked game with its achievement "
        "count, Gamerscore total, and scope note.",
        "inputSchema": {"type": "object", "properties": {}},
        "handler": tool_list_games,
    },
    {
        "name": "get_game",
        "description": "Get one game's full guide: sections in route "
        "order, each achievement with Gamerscore, requirement, and "
        "route note.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "slug": {
                    "type": "string",
                    "description": "Game slug, e.g. chained-beasts",
                }
            },
            "required": ["slug"],
        },
        "handler": tool_get_game,
    },
    {
        "name": "search_achievements",
        "description": "Search achievement names, requirements, and "
        "route notes across every game.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "limit": {"type": "integer", "default": 25},
            },
            "required": ["query"],
        },
        "handler": tool_search,
    },
    {
        "name": "library_totals",
        "description": "Total games, achievements, and Gamerscore "
        "across the whole library.",
        "inputSchema": {"type": "object", "properties": {}},
        "handler": tool_library_totals,
    },
]


def handle(games, message):
    """One JSON-RPC message in, one response dict or None out.

    Notifications (no id) get no response, per JSON-RPC.
    """
    method = message.get("method", "")
    msg_id = message.get("id")
    params = message.get("params") or {}

    def result(value):
        if msg_id is None:
            return None
        return {"jsonrpc": "2.0", "id": msg_id, "result": value}

    def error(code, text):
        if msg_id is None:
            return None
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "error": {"code": code, "message": text},
        }

    if method == "initialize":
        return result(
            {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            }
        )
    if method == "ping":
        return result({})
    if method == "tools/list":
        return result(
            {
                "tools": [
                    {k: t[k] for k in ("name", "description", "inputSchema")}
                    for t in TOOLS
                ]
            }
        )
    if method == "tools/call":
        name = params.get("name", "")
        args = params.get("arguments") or {}
        for tool in TOOLS:
            if tool["name"] == name:
                try:
                    value = tool["handler"](games, args)
                except (ValueError, KeyError, TypeError) as exc:
                    return result(
                        {
                            "content": [
                                {"type": "text", "text": str(exc)}
                            ],
                            "isError": True,
                        }
                    )
                return result(
                    {
                        "content": [
                            {
                                "type": "text",
                                "text": json.dumps(
                                    value, indent=2, ensure_ascii=False
                                ),
                            }
                        ],
                        "isError": False,
                    }
                )
        return error(-32602, f"unknown tool {name!r}")
    if msg_id is None:
        return None  # notification we do not act on
    return error(-32601, f"method not found: {method}")


def main():
    games = load_games()
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            continue
        response = handle(games, message)
        if response is not None:
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
