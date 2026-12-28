"""Tests for the MCP server over the tracker data."""

import json
import unittest

import mcp_server


def call(games, method, params=None, msg_id=1):
    return mcp_server.handle(
        games,
        {"jsonrpc": "2.0", "id": msg_id, "method": method,
         "params": params or {}},
    )


def tool_text(response):
    return json.loads(response["result"]["content"][0]["text"])


class McpServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.games = mcp_server.load_games()

    def test_initialize_and_tools_list(self):
        response = call(self.games, "initialize")
        self.assertEqual(
            response["result"]["serverInfo"]["name"],
            "achievement-trackers")
        tools = call(self.games, "tools/list")["result"]["tools"]
        self.assertEqual(
            [t["name"] for t in tools],
            ["list_games", "get_game", "search_achievements",
             "library_totals"])
        for tool in tools:
            self.assertIn("inputSchema", tool)
            self.assertNotIn("handler", tool)

    def test_library_totals_match_data(self):
        totals = tool_text(call(
            self.games, "tools/call", {"name": "library_totals"}))
        self.assertEqual(totals["games"], len(self.games))
        self.assertEqual(
            totals["achievements"],
            sum(g["total_count"] for g in self.games))
        self.assertEqual(
            totals["gamerscore"],
            sum(g["total_gs"] for g in self.games))

    def test_get_game_and_unknown_slug(self):
        game = tool_text(call(
            self.games, "tools/call",
            {"name": "get_game", "arguments": {"slug": "chained-beasts"}}))
        self.assertEqual(game["total_count"], 60)
        self.assertEqual(
            sum(len(s["achievements"]) for s in game["sections"]), 60)
        response = call(
            self.games, "tools/call",
            {"name": "get_game", "arguments": {"slug": "nope"}})
        self.assertTrue(response["result"]["isError"])

    def test_search(self):
        hits = tool_text(call(
            self.games, "tools/call",
            {"name": "search_achievements",
             "arguments": {"query": "jupiter"}}))
        self.assertTrue(any(h["name"] == "King of the Gods"
                            for h in hits))
        response = call(
            self.games, "tools/call",
            {"name": "search_achievements",
             "arguments": {"query": "  "}})
        self.assertTrue(response["result"]["isError"])

    def test_notifications_and_unknown_method(self):
        self.assertIsNone(mcp_server.handle(
            self.games,
            {"jsonrpc": "2.0", "method": "notifications/initialized"}))
        response = call(self.games, "bogus/method")
        self.assertEqual(response["error"]["code"], -32601)


if __name__ == "__main__":
    unittest.main()
