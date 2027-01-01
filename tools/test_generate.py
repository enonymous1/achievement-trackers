#!/usr/bin/env python3
"""Tests for tools/generate.py. Run from the repo root:

    python3 -m unittest discover -s tools -v

Deliberately stdlib-only (unittest): the project has no Python
dependencies, and this file must not become the first one.
"""

import json
import re
import unittest
from pathlib import Path

from generate import (
    GAMES_DIR,
    load_games,
    render_achievement,
    render_demos,
    render_game,
    render_how,
    render_hub,
    render_json_example,
    render_media,
    render_sections,
    render_slideshow,
    render_xbox_sync_card,
    sidebar_how_href,
    sidebar_menu,
    validate_game,
)
from map_xbox import (
    MatchError,
    apply_mapping,
    entry_gamerscore,
    extract_achievements,
    match_entries,
)


def make_game(**overrides):
    game = {
        "slug": "test",
        "title": "Test",
        "tagline": "T",
        "windows": "shared",
        "order_note": "O",
        "scope_note": "S",
        "storage_key": "test-key",
        "sources": [{"label": "S", "url": "https://example.com"}],
        "total_gs": 10,
        "total_count": 1,
        "sections": [
            {
                "id": "story",
                "title": "Story",
                "filter_label": "Story",
                "achievements": [
                    {"id": "a1", "name": "A", "gs": 10, "req": "R", "how": "H"}
                ],
            }
        ],
    }
    game.update(overrides)
    return game


class TestValidate(unittest.TestCase):
    def test_valid_game_passes(self):
        game = validate_game("test.json", make_game())
        self.assertEqual(game["_total_gs"], 10)
        self.assertEqual(game["_total_count"], 1)

    def test_gs_mismatch_fails(self):
        with self.assertRaises(SystemExit):
            validate_game("test.json", make_game(total_gs=999))

    def test_count_mismatch_fails(self):
        with self.assertRaises(SystemExit):
            validate_game("test.json", make_game(total_count=2))

    def test_bool_gs_fails(self):
        game = make_game()
        game["sections"][0]["achievements"][0]["gs"] = True
        with self.assertRaises(SystemExit):
            validate_game("test.json", game)

    def test_zero_gs_passes(self):
        # Genuine 0G achievements exist (e.g. Xenoverse 2's
        # completion achievement); they must validate and sum as 0.
        game = make_game(total_gs=10, total_count=2)
        game["sections"][0]["achievements"].append(
            {"id": "a0", "name": "Z", "gs": 0, "req": "R", "how": "H"}
        )
        validated = validate_game("test.json", game)
        self.assertEqual(validated["_total_gs"], 10)
        self.assertEqual(validated["_total_count"], 2)

    def test_duplicate_achievement_id_fails(self):
        game = make_game()
        game["sections"][0]["achievements"].append(
            {"id": "a1", "name": "B", "gs": 10, "req": "R", "how": "H"}
        )
        game["total_gs"] = 20
        game["total_count"] = 2
        with self.assertRaises(SystemExit):
            validate_game("test.json", game)

    def test_duplicate_section_id_fails(self):
        # Section ids become accordion element ids and filter keys.
        game = make_game()
        game["sections"].append(dict(game["sections"][0]))
        with self.assertRaises(SystemExit):
            validate_game("test.json", game)

    def test_unsafe_section_id_fails(self):
        game = make_game()
        game["sections"][0]["id"] = "Story Mode!"
        with self.assertRaises(SystemExit):
            validate_game("test.json", game)

    def test_missing_achievement_id_fails_cleanly(self):
        game = make_game()
        del game["sections"][0]["achievements"][0]["id"]
        with self.assertRaises(SystemExit):
            validate_game("test.json", game)

    def test_non_object_top_level_fails_cleanly(self):
        with self.assertRaises(SystemExit):
            validate_game("test.json", ["not", "a", "dict"])

    def test_slug_must_match_filename(self):
        with self.assertRaises(SystemExit):
            validate_game("other.json", make_game())

    def test_source_must_be_https(self):
        game = make_game()
        game["sources"] = [{"label": "S", "url": "http://example.com"}]
        with self.assertRaises(SystemExit):
            validate_game("test.json", game)


def make_xbox_game():
    game = make_game(xbox_title_id="1234567890")
    game["sections"][0]["achievements"][0]["xbox_id"] = "7"
    return game


class TestXboxValidation(unittest.TestCase):
    def test_synced_game_passes(self):
        game = validate_game("test.json", make_xbox_game())
        self.assertEqual(game["_achievements"][0]["xbox_id"], "7")

    def test_title_id_must_be_digits(self):
        with self.assertRaises(SystemExit):
            validate_game("test.json", make_game(xbox_title_id="abc"))

    def test_missing_xbox_id_fails(self):
        with self.assertRaises(SystemExit):
            validate_game("test.json", make_game(xbox_title_id="123"))

    def test_duplicate_xbox_id_fails(self):
        game = make_xbox_game()
        game["sections"][0]["achievements"].append(
            {"id": "a2", "name": "B", "gs": 10, "req": "R", "how": "H",
             "xbox_id": "7"})
        game["total_gs"] = 20
        game["total_count"] = 2
        with self.assertRaises(SystemExit):
            validate_game("test.json", game)

    def test_xbox_id_without_title_fails(self):
        game = make_game()
        game["sections"][0]["achievements"][0]["xbox_id"] = "7"
        with self.assertRaises(SystemExit):
            validate_game("test.json", game)

    def test_missable_badge_and_media_render(self):
        base = {"id": "a1", "name": "A", "gs": 10, "req": "R", "how": "H"}
        plain = render_achievement(dict(base), 1)
        self.assertNotIn("Missable", plain)
        self.assertNotIn("ach-media", plain)
        flagged = render_achievement(dict(base, missable=True), 1)
        self.assertIn("Missable", flagged)
        self.assertIn("can be passed without popping", flagged)
        media = render_achievement(dict(base, media=[
            {"type": "image", "src": "assets/media/x.png", "alt": "Alt", "caption": "Cap"},
            {"type": "image", "src": "https://example.com/i.jpg", "credit": "Guide"},
            {"type": "video", "src": "assets/media/x.mp4"},
            {"type": "video", "src": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"},
        ]), 1)
        self.assertIn('<img src="../assets/media/x.png" alt="Alt"', media)
        self.assertIn("<figcaption", media)
        # Credit is a hover overlay on the image now, not a
        # permanent caption line — but it is still rendered.
        self.assertIn('<span class="media-credit">Image: Guide</span>', media)
        self.assertIn('<img src="https://example.com/i.jpg"', media)
        linked = render_achievement(dict(base, media=[
            {"type": "image", "src": "assets/media/x.png",
             "full": "assets/media/x-full.png"},
        ]), 1)
        self.assertIn('<a href="../assets/media/x-full.png" target="_blank"', linked)
        self.assertIn('title="Open larger version"', linked)
        self.assertIn('<video controls', media)
        self.assertIn("youtube-nocookie.com/embed/dQw4w9WgXcQ", media)
        template = (Path(__file__).parent / "template.html").read_text()
        self.assertIn("ach-media-fallback", template)
        self.assertIn("Guide image unavailable", template)
        # The viewer dialog must sit before the page script that
        # wires it up, or getElementById finds nothing.
        self.assertLess(template.index('<dialog id="media-modal"'),
                        template.index("modal.showModal"))

    def test_bad_missable_and_media_fail_validation(self):
        game = make_game()
        game["sections"][0]["achievements"][0]["missable"] = "yes"
        with self.assertRaises(SystemExit):
            validate_game("test.json", game)
        for bad in (
            {"type": "audio", "src": "assets/media/x.mp3"},
            {"type": "image", "src": "/tmp/x.png"},
            {"type": "image", "src": "assets/media/x.png", "credit": 5},
            {"type": "image", "src": "assets/media/x.png", "full": "/tmp/x.png"},
            {"type": "video", "src": "https://example.com/page"},
        ):
            game = make_game()
            game["sections"][0]["achievements"][0]["media"] = [bad]
            with self.assertRaises(SystemExit):
                validate_game("test.json", game)

    def test_slideshow_renders_with_first_slide_active(self):
        base = {"id": "a1", "name": "A", "gs": 10, "req": "R", "how": "H"}
        self.assertEqual(render_slideshow(dict(base)), "")
        html = render_slideshow(dict(base, slideshow=[
            {"src": "assets/media/s1.png", "full": "assets/media/s1-full.png",
             "caption": "Step one", "credit": "Guide"},
            {"src": "assets/media/s2.png", "caption": "Step two"},
        ]))
        self.assertIn('class="slideshow-slide active"', html)
        self.assertIn('class="slideshow-slide"', html)
        self.assertIn("1 of 2", html)
        self.assertIn("slideshow-prev", html)
        self.assertIn("slideshow-next", html)
        self.assertIn('<a href="../assets/media/s1-full.png"', html)
        self.assertIn("Step one", html)
        self.assertIn('<span class="media-credit">Image: Guide</span>', html)
        self.assertNotIn("Step one Image: Guide", html)
        full = render_achievement(dict(base, slideshow=[
            {"src": "assets/media/s1.png", "caption": "Step one"},
        ]), 1)
        self.assertIn('class="slideshow mt-2"', full)

    def test_bad_slideshow_fails_validation(self):
        game = make_game()
        game["sections"][0]["achievements"][0]["slideshow"] = "nope"
        with self.assertRaises(SystemExit):
            validate_game("test.json", game)
        for bad in (
            {"caption": "No src"},
            {"src": "/tmp/s.png"},
            {"src": "assets/media/s.png", "full": "notaurl"},
        ):
            game = make_game()
            game["sections"][0]["achievements"][0]["slideshow"] = [bad]
            with self.assertRaises(SystemExit):
                validate_game("test.json", game)

    def test_inspekta_slideshow_starts_with_bug_wurth(self):
        """The INSPEKTA slideshow must open with the Bug Wurth /
        Lumber Jacqueline lead-up: dropping it strands the
        reader at Vib with no route to the van."""
        game = next(g for g in load_games() if g["slug"] == "great-god-grove")
        inspekta = next(
            a for s in game["sections"] for a in s["achievements"]
            if a["id"] == "ach-inspekta")
        slides = inspekta["slideshow"]
        self.assertEqual(len(slides), 6)
        self.assertIn("TOGETHA", slides[-1]["caption"])
        self.assertTrue(slides[0]["src"].endswith("lumber-jacqueline-location.jpg"))
        self.assertTrue(slides[1]["src"].endswith("lumber-jacqueline-location.jpg"))

    def test_shaboingboings_has_snack_break_image(self):
        """Shaboingboings (#4) must carry its walkthrough shot:
        the BizzyBoy on the bridge with the snack-break phrase.
        It shipped without one and the gap was caught from a
        reader's screenshot."""
        game = next(g for g in load_games() if g["slug"] == "great-god-grove")
        shaboing = next(
            a for s in game["sections"] for a in s["achievements"]
            if a["id"] == "ach-shaboing")
        self.assertEqual(len(shaboing["media"]), 1)
        self.assertTrue(
            shaboing["media"][0]["src"].endswith("bizzyboy-snack-break.jpg"))

    def test_da_rift_lists_bridge_steps(self):
        """Da Rift an' You must list the bridge-opening chain:
        it shipped as just 'across the repaired bridge' with no
        route to repairing it, and the gap was caught from a
        reader's walkthrough screenshot."""
        game = next(g for g in load_games() if g["slug"] == "great-god-grove")
        rift = next(
            a for s in game["sections"] for a in s["achievements"]
            if a["id"] == "ach-rift")
        steps = rift["steps"]
        self.assertEqual(len(steps), 5)
        self.assertIn("Marsha", steps[0]["label"])
        self.assertIn("INSPEKTA WILL SAVE THE DAY", steps[0]["label"])
        self.assertIn("wood", steps[2]["label"])
        self.assertIn("Jacqueline", steps[3]["label"])
        self.assertIn("front TV", steps[4]["label"])
        self.assertIn("broken bridge", rift["how"])
        # The five walkthrough shots as a slideshow, in step
        # order: Marsha's phrase, the three wood locations,
        # then the TVs. Five stacked figures took too much
        # vertical space, so the card is a slideshow like
        # INSPEKTA's.
        slides = rift["slideshow"]
        self.assertEqual(len(slides), 5)
        self.assertTrue(slides[0]["src"].endswith("marsha-inspekta-phrase.jpg"))
        self.assertTrue(slides[1]["src"].endswith("river-wood-posters.jpg"))
        self.assertTrue(slides[2]["src"].endswith("river-wood-dogs.jpg"))
        self.assertTrue(slides[3]["src"].endswith("river-wood-van.jpg"))
        self.assertTrue(slides[4]["src"].endswith("bizzyboy-tv-video-1.jpg"))
        self.assertNotIn("media", rift)

    def test_godwhisperer_lists_razzmatazz_steps(self):
        """Godwhisperer must list the Razzmatazz chain: it
        shipped as a vague 'deliver Razzmatazz's line' with no
        route to Razzmatazz or which phrase to use, and the gap
        was caught from a reader's walkthrough screenshot."""
        game = next(g for g in load_games() if g["slug"] == "great-god-grove")
        god = next(
            a for s in game["sections"] for a in s["achievements"]
            if a["id"] == "ach-godwhisperer")
        steps = god["steps"]
        self.assertEqual(len(steps), 4)
        self.assertIn("Razzmatazz", steps[0]["label"])
        self.assertIn("eloquent KING", steps[0]["label"])
        self.assertIn("power of communication", steps[1]["label"])
        self.assertIn("Mitternacht", steps[2]["label"])
        self.assertIn("yes", steps[3]["label"])
        self.assertIn("Razzmatazz", god["how"])
        self.assertEqual(len(god["media"]), 1)
        self.assertTrue(
            god["media"][0]["src"].endswith("razzmatazz-eloquent-king.jpg"))

    def test_police_simulator_shares_career_counters(self):
        """Police Simulator's cumulative achievements must share
        one counter group per system, with the firsts as the
        lowest threshold — and the two 'in a single shift'
        achievements must carry no counter, since a running
        total cannot track a per-shift feat."""
        game = next(
            g for g in load_games()
            if g["slug"] == "police-simulator-patrol-officers")
        self.assertEqual(game["total_count"], 25)
        self.assertEqual(game["total_gs"], 1000)
        self.assertEqual(len(game["sections"]), 7)
        achs = {a["id"]: a for s in game["sections"]
                for a in s["achievements"]}

        def targets(aid):
            return [(c["group"], c["target"])
                    for c in achs[aid].get("counters", [])]

        self.assertEqual(targets("ach-wrecker"), [("towed", 1)])
        self.assertEqual(targets("ach-elite-hauler"), [("towed", 30)])
        self.assertEqual(targets("ach-no-more-cars"), [("towed", 50)])
        self.assertEqual(targets("ach-good-eye"), [("evidence", 1)])
        self.assertEqual(targets("ach-mr-evidence"), [("evidence", 50)])
        self.assertEqual(targets("ach-paparazzi"), [("evidence", 120)])
        self.assertEqual(targets("ach-first-aid"), [("ambulances", 1)])
        self.assertEqual(targets("ach-call-ambulance"),
                         [("ambulances", 20)])
        self.assertEqual(targets("ach-saving-lives"),
                         [("ambulances", 30)])
        self.assertEqual(targets("ach-dont-drugs"), [("dui-arrests", 1)])
        self.assertEqual(targets("ach-dont-drink"), [("dui-arrests", 40)])
        self.assertEqual(targets("ach-remarkable"), [("arrests", 30)])
        self.assertEqual(targets("ach-citizens-hero"), [("arrests", 50)])
        self.assertEqual(targets("ach-flash-furious"), [("speeders", 40)])
        self.assertEqual(targets("ach-not-race"), [("speeders", 100)])
        self.assertNotIn("counters", achs["ach-impressive"])
        self.assertNotIn("counters", achs["ach-drive-safe"])

    def test_firefighting_simulator_shares_grind_counters(self):
        """Firefighting Simulator's grind achievements must share
        one counter group per grind — missions, multiplayer
        missions, victims, water, distance — with the firsts as
        the lowest threshold."""
        game = next(
            g for g in load_games()
            if g["slug"] == "firefighting-simulator-the-squad")
        self.assertEqual(game["total_count"], 30)
        self.assertEqual(game["total_gs"], 1000)
        self.assertEqual(len(game["sections"]), 8)
        achs = {a["id"]: a for s in game["sections"]
                for a in s["achievements"]}

        def targets(aid):
            return [(c["group"], c["target"])
                    for c in achs[aid].get("counters", [])]

        self.assertEqual(targets("ach-rookie"), [("missions", 1)])
        self.assertEqual(targets("ach-firefighter"), [("missions", 5)])
        self.assertEqual(targets("ach-lieutenant"), [("missions", 10)])
        self.assertEqual(targets("ach-captain"), [("missions", 50)])
        self.assertEqual(targets("ach-work-horse"), [("missions", 100)])
        self.assertEqual(targets("ach-part-team"), [("mp-missions", 1)])
        self.assertEqual(targets("ach-team-player"),
                         [("mp-missions", 10)])
        self.assertEqual(targets("ach-gang"), [("mp-missions", 30)])
        self.assertEqual(targets("ach-not-alone"), [("mp-missions", 50)])
        self.assertEqual(targets("ach-saved-life"), [("victims", 1)])
        self.assertEqual(targets("ach-semi-pro"), [("victims", 10)])
        self.assertEqual(targets("ach-cannot-stopped"),
                         [("victims", 100)])
        self.assertEqual(targets("ach-guardian"), [("victims", 200)])
        self.assertEqual(targets("ach-hose"), [("water", 1000)])
        self.assertEqual(targets("ach-spray"), [("water", 10000)])
        self.assertEqual(targets("ach-let-flow"), [("water", 100000)])
        self.assertEqual(targets("ach-road-master"), [("distance", 50)])
        self.assertEqual(targets("ach-asphalt"), [("distance", 100)])
        self.assertEqual(targets("ach-forever"), [("distance", 1000)])

    def test_total_chaos_merciful_run_is_missable(self):
        """Total Chaos's five chapter variants plus the good
        ending must be flagged missable — one wrong kill locks
        each out for the run — and the good-ending card must
        carry the per-chapter mercy checklist. The game has no
        cumulative counters: every achievement is a one-time
        feat."""
        game = next(g for g in load_games() if g["slug"] == "total-chaos")
        self.assertEqual(game["total_count"], 37)
        self.assertEqual(game["total_gs"], 1000)
        self.assertEqual(len(game["sections"]), 6)
        achs = {a["id"]: a for s in game["sections"]
                for a in s["achievements"]}
        for aid in ("ach-love-kid", "ach-keep-touch", "ach-thought",
                    "ach-keep-growing", "ach-wont-kill", "ach-good-ending"):
            self.assertTrue(achs[aid].get("missable"), aid)
        self.assertEqual(len(achs["ach-good-ending"]["steps"]), 8)
        self.assertEqual(len(achs["ach-love-kid"]["steps"]), 5)
        self.assertEqual(len(achs["ach-thought"]["steps"]), 4)
        self.assertFalse(any("counters" in a for a in achs.values()))
        self.assertIn("45 journals", achs["ach-journal"]["how"])

    def test_da_god_awards_lists_milldread_steps(self):
        """Da God Awards must carry the five Milldread steps
        between the ham and the bakery TV, with a six-slide
        slideshow of the walkthrough shots in order — the
        single media image it had before showed only the
        TV, skipping Rodney, Pollina, Goody, and the bakery."""
        game = next(g for g in load_games() if g["slug"] == "great-god-grove")
        achs = {a["id"]: a for s in game["sections"]
                for a in s["achievements"]}
        awards = achs["ach-godawards"]
        self.assertEqual(len(awards["steps"]), 5)
        self.assertEqual(len(awards["slideshow"]), 6)
        self.assertNotIn("media", awards)
        slugs = [s["src"].split("/")[-1] for s in awards["slideshow"]]
        self.assertEqual(slugs, ["rodney-dog-roughfff.jpg",
                                 "pollina-smash-the-door.jpg",
                                 "goody-edible-lipstick.jpg",
                                 "bakery.jpg",
                                 "edible-lipstick.jpg",
                                 "milldread-tv-and-bunny.jpg"])
        self.assertIn("full", awards["slideshow"][-1])

    def test_cobigail_lists_insult_chain(self):
        """COBIGAIL must carry the eight steps between the
        bakery rabbit and the school — the Razzmatazz /
        Capochin insult chain, the pumpkin, and the
        bookshelf — with an eight-slide slideshow of the
        walkthrough shots in order. The card used to jump
        straight from the rabbit to the bookshelf."""
        game = next(g for g in load_games() if g["slug"] == "great-god-grove")
        achs = {a["id"]: a for s in game["sections"]
                for a in s["achievements"]}
        cobi = achs["ach-cobigail"]
        self.assertEqual(len(cobi["steps"]), 8)
        self.assertEqual(len(cobi["slideshow"]), 8)
        self.assertNotIn("media", cobi)
        slugs = [s["src"].split("/")[-1] for s in cobi["slideshow"]]
        self.assertEqual(slugs, ["razzma-insult-dumb-burro.jpg",
                                 "goody-i-love-it.jpg",
                                 "capochin-insult-draw-something-heroic.jpg",
                                 "bayker-swear-it-on-my-life.jpg",
                                 "razzma-insult-kings-toenails.jpg",
                                 "capo-insult-evil-tyrant.jpg",
                                 "bookshelf-inside-school.jpg",
                                 "cobigail-boo.jpg"])
        self.assertIn("full", cobi["slideshow"][-1])

    def test_genshin_impact_full_xbox_list(self):
        # Game #18: full Xbox list as of Dec 2026, 57 /
        # 1,815G — base 42 / 1,440G plus four update
        # packs (Series XI, Luna I, Luna VIII, 7.0) at
        # 15 / 375G. The list grows per version, so this
        # pins the snapshot. Nothing missable or
        # event-locked; counters carry the verified
        # levels (statues 10, offerings 50, reputation
        # 8/8/10, Frostbearing Tree 12).
        game = next(
            g for g in load_games() if g["slug"] == "genshin-impact"
        )
        self.assertEqual(game["_total_count"], 57)
        self.assertEqual(game["_total_gs"], 1815)
        achs = {a["id"]: a for s in game["sections"]
                for a in s["achievements"]}
        self.assertEqual(len(achs), 57)
        self.assertEqual(
            [c["target"]
             for c in achs["ach-scarlet-sprouts-3"]["counters"]],
            [12])
        self.assertEqual(
            [c["target"]
             for c in achs["ach-divine-roots"]["counters"]],
            [50])
        self.assertEqual(
            [c["target"]
             for c in achs["ach-natures-infinite-wit"]["counters"]],
            [10])
        self.assertEqual(
            [c["target"]
             for c in achs["ach-down-we-go-3"]["counters"]],
            [12])
        self.assertEqual(len(achs["ach-second-blooming"]["steps"]), 5)
        self.assertEqual(len(achs["ach-into-the-painting"]["steps"]), 6)
        self.assertFalse(any(a.get("missable") for a in achs.values()))
        self.assertEqual(
            [s["id"] for s in game["sections"]],
            ["mondstadt", "liyue", "ascension", "inazuma",
             "sumeru", "fontaine", "natlan", "nod-krai",
             "snezhnaya"])

    def test_ffvii_remake_intergrade_full_game(self):
        # Game #17: full game, 63 / 1,000G — INTERmission's
        # nine are inside the core Xbox list, unlike PS5.
        # Nothing is permanently missable (Chapter Select),
        # so no missable pills. The shared counters carry
        # the verified totals (31 discs, 9 dresses, 26
        # quests, 20 reports, 24 weapon abilities), and
        # the Hard achievements sit after the first clear.
        game = next(
            g for g in load_games()
            if g["slug"] == "final-fantasy-vii-remake-intergrade"
        )
        self.assertEqual(game["_total_count"], 63)
        self.assertEqual(game["_total_gs"], 1000)
        achs = {a["id"]: a for s in game["sections"]
                for a in s["achievements"]}
        self.assertEqual(len(achs), 63)
        self.assertEqual(
            [c["target"] for c in achs["ach-disc-jockey"]["counters"]],
            [31])
        self.assertEqual(len(achs["ach-disc-jockey"]["steps"]), 31)
        self.assertEqual(
            [c["target"]
             for c in achs["ach-dressed-to-the-nines"]["counters"]],
            [9])
        self.assertEqual(
            [c["target"]
             for c in achs["ach-best-in-the-business"]["counters"]],
            [26])
        self.assertEqual(len(achs["ach-best-in-the-business"]["steps"]),
                         26)
        self.assertEqual(
            [c["target"]
             for c in achs["ach-intelligence-agent"]["counters"]],
            [20])
        self.assertEqual(
            [c["target"] for c in achs["ach-weapons-expert"]["counters"]],
            [24])
        self.assertEqual(len(achs["ach-hardened-veteran"]["steps"]), 18)
        self.assertEqual(achs["ach-master-of-fate"]["gs"], 80)
        self.assertFalse(any(a.get("missable") for a in achs.values()))
        self.assertEqual(
            [s["id"] for s in game["sections"]],
            ["first-run-1", "first-run-2", "post-game-prep",
             "hard-mode", "dress-replays", "intermission",
             "completion"])

    def test_generation_zero_base_game_only(self):
        # Game #16: base game only, 50 / 1,000G — the full TA
        # list is 72 / 1,390G with 3 DLC packs, which are out
        # of scope. No TA walkthrough exists; route notes come
        # from the platinum guide. Nothing is missable. The
        # collectible sets carry verified totals (23
        # blueprints, 21 gnomes, 22 mixtapes, 14 Dala horses),
        # and the streak/peak feats (no-damage 3, 8 on one
        # flare) deliberately carry no counter, like the
        # single-shift achievements in Police Simulator.
        game = next(
            g for g in load_games() if g["slug"] == "generation-zero"
        )
        self.assertEqual(game["_total_count"], 50)
        self.assertEqual(game["_total_gs"], 1000)
        achs = {a["id"]: a for s in game["sections"]
                for a in s["achievements"]}
        self.assertEqual(len(achs), 50)
        self.assertEqual(
            [c["target"] for c in achs["ach-engineer"]["counters"]], [23])
        self.assertEqual(
            [c["target"] for c in achs["ach-gardener"]["counters"]], [21])
        self.assertEqual(
            [c["target"] for c in achs["ach-dj"]["counters"]], [22])
        self.assertEqual(
            [c["target"] for c in achs["ach-tourist"]["counters"]], [14])
        self.assertEqual(
            [c["target"] for c in achs["ach-decimation"]["counters"]], [500])
        self.assertNotIn("counters", achs["ach-offence"])
        self.assertNotIn("counters", achs["ach-hot-property"])
        self.assertFalse(any(a.get("missable") for a in achs.values()))
        self.assertEqual([s["id"] for s in game["sections"]],
                         ["story", "machines", "weapons", "explore", "gear"])

    def test_gabbys_dollhouse_crafts_first(self):
        # Game #15: all 16 / 1,000G, in the walkthrough's
        # roadmap order — Crafts Room first (it gives the
        # crown, the dance, a hat, and an outfit), then the
        # other rooms, Marty on the top floor last. No
        # missables, no counters, no steps, no media: every
        # achievement pops from finishing a level or a single
        # activity. The [VERIFY] items from the draft (dance
        # 3-star, hat-chest spot, Garden Guardian sequence)
        # are not asserted here.
        game = next(
            g for g in load_games()
            if g["slug"] == "gabbys-dollhouse-ready-to-party"
        )
        self.assertEqual(game["_total_count"], 16)
        self.assertEqual(game["_total_gs"], 1000)
        ids = [a["id"] for s in game["sections"]
               for a in s["achievements"]]
        self.assertEqual(ids[:4], ["ach-thinking-box", "ach-kitten-steps",
                                   "ach-dance-pawty", "ach-royal-delivery"])
        self.assertEqual(ids[-1], "ach-ultimate-catventure")
        self.assertEqual([s["id"] for s in game["sections"]],
                         ["crafts", "kitchen", "music", "bathroom",
                          "bedroom", "fairy-garden", "playroom", "party"])
        self.assertFalse(any(a.get("missable") for a in
                             (a for s in game["sections"]
                              for a in s["achievements"])))

    def test_bloodletting_lists_catahome_route(self):
        """Bloodletting must carry the eight steps from the
        crows to the sacrifice — the crow hunt, Saul's
        phrase, Budd, the three students, the tree, the
        jam — with an eight-slide slideshow of the
        walkthrough shots in order. The card used to be a
        one-liner about the berry and the jam, skipping
        the whole cata-home route."""
        game = next(g for g in load_games() if g["slug"] == "great-god-grove")
        achs = {a["id"]: a for s in game["sections"]
                for a in s["achievements"]}
        blood = achs["ach-bloodletting"]
        self.assertEqual(len(blood["steps"]), 8)
        self.assertEqual(len(blood["slideshow"]), 8)
        self.assertNotIn("media", blood)
        slugs = [s["src"].split("/")[-1] for s in blood["slideshow"]]
        self.assertEqual(slugs, ["crow-bush-by-school.jpg",
                                 "crow-out-by-school.jpg",
                                 "saul-hate-shaggy-man.jpg",
                                 "budd-song-line.jpg",
                                 "frenke-hiding.jpg",
                                 "mildreadberry-tree.jpg",
                                 "cobigail-mildreadberry-jam.jpg",
                                 "mildreadberry-jam.jpg"])
        self.assertIn("cata-home", blood["how"])

    def test_media_without_full_links_to_itself(self):
        """A media image with no larger version must still open
        in the viewer: the viewer binds .ach-media links, so a
        bare <img> would never open. It links to its own
        display src instead."""
        html = render_media({"name": "N", "media": [
            {"type": "image", "src": "assets/media/x.jpg",
             "caption": "C", "credit": "T"}]})
        self.assertIn(
            '<a href="../assets/media/x.jpg" target="_blank" '
            'rel="noopener" title="Open image">', html)

    def test_hub_games_are_independent_accordion(self):
        # One accordion item per game, no data-bs-parent (several
        # games can stay open): header carries title/totals/progress,
        # body carries scope + Open tracker. Started games open on
        # load, search auto-opens matches and restores on clear.
        html = render_hub([validate_game("test.json", make_game())])
        self.assertIn('<div class="accordion games-accordion mb-3" id="games">', html)
        self.assertIn('<section class="game accordion-item"', html)
        self.assertNotIn("data-bs-parent", html)
        self.assertIn('id="heading-game-test"', html)
        self.assertIn('data-bs-target="#collapse-game-test"', html)
        self.assertIn('aria-controls="collapse-game-test"', html)
        self.assertIn('id="collapse-game-test"', html)
        self.assertIn('class="game-progress" data-slug="test"', html)
        self.assertIn("Open tracker", html)
        self.assertIn('id="expandAllBtn"', html)
        self.assertIn('id="collapseAllBtn"', html)
        template = (Path(__file__).parent / "hub_template.html").read_text()
        for needle in ("preFilterOpen", "setAllVisible",
                       "In-progress games open by default",
                       ".game-body{padding:.75rem}"):
            self.assertIn(needle, template)

    def test_december_batch_games(self):
        # Games #21-31: full lists incl. DLC packs, art present.
        root = Path(__file__).parent.parent
        expected = {
            "brews-and-bastards": (15, 1000),
            "lost-records-bloom-and-rage": (49, 1740),
            "symphonia": (22, 1000),
            "final-fantasy-pixel-remaster": (23, 1000),
            "nickelodeon-all-star-brawl-2": (28, 1000),
            "house-flipper": (81, 2345),
            "legend-of-mana": (29, 1000),
            "monster-sanctuary": (41, 1200),
            "visions-of-mana": (45, 1000),
            "trials-of-mana": (44, 1000),
            "for-the-king-ii": (144, 2495),
        }
        for slug, (count, gs) in expected.items():
            with self.subTest(slug=slug):
                game = json.loads(
                    (root / "data" / f"{slug}.json").read_text())
                validate_game(f"{slug}.json", game)
                self.assertEqual(game["_total_count"], count)
                self.assertEqual(game["_total_gs"], gs)
                self.assertIn("header_art", game)

    def test_bards_tale_arpg_full_game(self):
        # Game #33 (2026-12-27): 51 / 1,000G, chapters in three
        # groups, collectibles, stacked difficulty finishes.
        root = Path(__file__).parent.parent
        game = json.loads((root / "data"
                           / "the-bards-tale-arpg-remastered"
                           "-and-resnarkled.json").read_text())
        validate_game("the-bards-tale-arpg-remastered-and-resnarkled.json", game)
        self.assertEqual(game["_total_count"], 51)
        self.assertEqual(game["_total_gs"], 1000)
        self.assertEqual(
            [(len(s["achievements"]),
              sum(a["gs"] for a in s["achievements"]))
             for s in game["sections"]],
            [(17, 285), (12, 170), (10, 150), (9, 220), (3, 175)])

    def test_grinch_2_full_game(self):
        # Game #34 (2026-12-27): 23 / 1,000G, three sections.
        root = Path(__file__).parent.parent
        game = json.loads((root / "data"
                           / "the-grinch-2-saving-christmas.json"
                           ).read_text())
        validate_game("the-grinch-2-saving-christmas.json", game)
        self.assertEqual(game["_total_count"], 23)
        self.assertEqual(game["_total_gs"], 1000)
        self.assertEqual(
            [(len(s["achievements"]),
              sum(a["gs"] for a in s["achievements"]))
             for s in game["sections"]],
            [(8, 310), (9, 350), (6, 340)])
        # No SteamGridDB/RAWG art for this title; the Xbox store
        # SuperHeroArt is used, CDN-resized to thumbnail size.
        self.assertTrue(game["header_art"]["src"].startswith(
            "https://store-images.s-microsoft.com/"))
        self.assertEqual(game["header_art"]["source"], "Xbox store")

    def test_olden_era_snapshot(self):
        # Game #35 (2026-12-27): Game Preview snapshot, Act I only,
        # 22 / 1,000G in six sections. The list will grow as later
        # acts ship; extending it should update this test, not
        # renumber existing cards.
        root = Path(__file__).parent.parent
        game = json.loads((root / "data"
                           / "heroes-of-might-and-magic-olden-era.json"
                           ).read_text())
        validate_game("heroes-of-might-and-magic-olden-era.json",
                      game)
        self.assertEqual(game["_total_count"], 22)
        self.assertEqual(game["_total_gs"], 1000)
        self.assertEqual(
            [(len(s["achievements"]),
              sum(a["gs"] for a in s["achievements"]))
             for s in game["sections"]],
            [(2, 175), (3, 150), (8, 325), (4, 125), (3, 100),
             (2, 125)])
        self.assertIn("snapshot", game["scope_note"].lower())

    def test_chained_beasts_full_game(self):
        # Game #36 (2026-12-28): 60 / 1,000G, six sections.
        root = Path(__file__).parent.parent
        game = json.loads((root / "data"
                           / "chained-beasts.json").read_text())
        validate_game("chained-beasts.json", game)
        self.assertEqual(game["_total_count"], 60)
        self.assertEqual(game["_total_gs"], 1000)
        self.assertEqual(
            [(len(s["achievements"]),
              sum(a["gs"] for a in s["achievements"]))
             for s in game["sections"]],
            [(6, 70), (7, 120), (8, 160), (7, 170), (23, 230),
             (9, 250)])

    def test_minecraft_dungeons_full_list(self):
        # Game #1 completed 2026-12-25: full Xbox list, base +
        # all DLC/seasonal updates, 104 / 3,000G in 13 sections
        # (one is the non-achievement secrets/runes step card).
        root = Path(__file__).parent.parent
        game = json.loads((root / "data"
                           / "minecraft-dungeons.json").read_text())
        validate_game("minecraft-dungeons.json", game)
        self.assertEqual(game["_total_count"], 104)
        self.assertEqual(game["_total_gs"], 3000)
        self.assertEqual(
            [(len(s.get("achievements", [])),
              sum(a["gs"] for a in s.get("achievements", [])))
             for s in game["sections"]],
            [(11, 350), (0, 0), (13, 650), (5, 130), (5, 120),
             (10, 250), (4, 90), (6, 160), (10, 250), (10, 250),
             (10, 220), (10, 280), (10, 250)])
        # Saved progress must survive the expansion.
        self.assertEqual(game["storage_key"],
                         "md-dungeons-tracker-v2")

    def test_batman_enemy_within_full_game(self):
        # Game #32: 30 / 1,000G, five episode sections of six
        # chapter achievements (20G chapters, 100G finales).
        root = Path(__file__).parent.parent
        game = json.loads((root / "data"
                           / "batman-the-enemy-within.json")
                          .read_text())
        validate_game("batman-the-enemy-within.json", game)
        self.assertEqual(game["_total_count"], 30)
        self.assertEqual(game["_total_gs"], 1000)
        self.assertEqual(
            [len(s["achievements"]) for s in game["sections"]],
            [6, 6, 6, 6, 6])
        self.assertEqual(
            [a["gs"] for s in game["sections"]
             for a in s["achievements"]],
            [20, 20, 20, 20, 20, 100] * 5)
        self.assertIn("header_art", game)

    def test_digging_a_hole_full_game(self):
        # Game #20: 10 / 1,000G, three sections, counters present.
        root = Path(__file__).parent.parent
        game = json.loads((root / "data"
                           / "a-game-about-digging-a-hole.json")
                          .read_text())
        validate_game("a-game-about-digging-a-hole.json", game)
        self.assertEqual(game["_total_count"], 10)
        self.assertEqual(game["_total_gs"], 1000)
        self.assertEqual(
            [len(s["achievements"]) for s in game["sections"]],
            [1, 8, 1])
        self.assertIn("header_art", game)

    def test_clone_drone_full_game(self):
        # Game #19: 70 / 1,450G incl. seven update packs (one 0G),
        # seven route sections, counters on the kill masters.
        root = Path(__file__).parent.parent
        game = json.loads((root / "data"
                           / "clone-drone-in-the-danger-zone.json")
                          .read_text())
        validate_game("clone-drone-in-the-danger-zone.json", game)
        self.assertEqual(game["_total_count"], 70)
        self.assertEqual(game["_total_gs"], 1450)
        self.assertEqual(
            [len(s["achievements"]) for s in game["sections"]],
            [9, 12, 19, 12, 2, 10, 6])
        self.assertIn("header_art", game)

    def test_hub_header_art_and_grid(self):
        # SteamGridDB header art renders as a lazy 112x63 thumb with
        # author credit; games without art get the controller
        # placeholder. Header is a strict grid with a 1rem chevron.
        game = make_game()
        game["header_art"] = {
            "src": "https://cdn2.steamgriddb.com/hero_thumb/abc.jpg",
            "credit": "someone", "source": "SteamGridDB"}
        html = render_hub([validate_game("test.json", game)])
        self.assertIn('class="game-thumb"', html)
        self.assertIn('loading="lazy"', html)
        self.assertIn("Header art by someone via SteamGridDB", html)
        self.assertIn("header art via", html)
        plain = render_hub([validate_game("test.json", make_game())])
        self.assertIn("game-thumb-empty", plain)
        bad = make_game()
        bad["header_art"] = {"src": "https://example.com/x.jpg",
                             "credit": "x"}
        with self.assertRaises(SystemExit):
            validate_game("test.json", bad)
        # Hero originals are rejected: animated WebP heroes have
        # no thumbnail and the original can be tens of MB, which
        # made the hub scroll jank (Genshin was 47.8 MB).
        original = make_game()
        original["header_art"] = {
            "src": "https://cdn2.steamgriddb.com/hero/abc.webp",
            "credit": "x"}
        with self.assertRaises(SystemExit):
            validate_game("test.json", original)
        self.assertIn('decoding="async"', html)
        # Game pages carry the same art left of the title, with a
        # visible credit caption.
        from generate import render_header_art
        figure = render_header_art(game)
        self.assertIn('class="page-thumb"', figure)
        self.assertIn("Art by someone via SteamGridDB", figure)
        self.assertEqual(render_header_art(make_game()), "")
        template = (Path(__file__).parent / "hub_template.html").read_text()
        self.assertIn(
            "grid-template-columns:112px minmax(0,1fr) 1rem", template)
        self.assertIn(".game-button::after{width:1rem", template)
        guide = (Path(__file__).parent / "template.html").read_text()
        self.assertIn(".guide-section-button::after{width:1rem", guide)
        # The completion check gets its own reserved grid column
        # (visibility, not display:none). Otherwise completing a
        # section adds a fourth grid item to a three-column grid
        # and the chevron wraps to a second row (2026-12-28).
        self.assertIn(
            "grid-template-columns:minmax(0,1fr) auto 1rem 1rem",
            guide)
        self.assertIn(".guide-section-check{visibility:hidden", guide)
        self.assertNotIn(
            ".guide-section-check{display:none", guide)
        # Separate accordion cards keep their top border (Bootstrap
        # zeroes it after the first joined item) and scrollbars are
        # styled site-wide from the shared shell stylesheet.
        self.assertIn(".games-accordion .game{border-top:1px", template)
        self.assertIn("content-visibility:auto", template)
        self.assertIn(
            ".guide-accordion .guide-section{border-top:1px", guide)
        shell = (Path(__file__).parent.parent
                 / "assets/css/sidebar.css").read_text()
        self.assertIn("scrollbar-gutter: stable", shell)
        self.assertIn("::-webkit-scrollbar-thumb", shell)
        # Theme options carry their own padding/highlight: AdminLTE
        # navbar rules zero both on .dropdown-item.
        self.assertIn("padding: 0.4rem 0.9rem", shell)
        self.assertIn(".theme-option.active", shell)

    def test_hub_sort_control(self):
        # The hub carries a sort control (name / completion /
        # achievements / started), remembered across visits, and
        # each item carries the static values sorting needs.
        html = render_hub([validate_game("test.json", make_game())])
        self.assertIn('id="sort"', html)
        self.assertIn('value="completion"', html)
        self.assertIn('value="achievements"', html)
        self.assertIn('value="started"', html)
        self.assertIn('data-count="1"', html)
        self.assertIn('data-gs="10"', html)
        self.assertIn('data-slug="test"', html)
        template = (Path(__file__).parent / "hub_template.html").read_text()
        self.assertIn("at-hub-sort", template)
        self.assertIn("sortGames", template)

    def test_no_privacy_import_on_game_pages(self):
        # The Microsoft export import was removed (the archive holds
        # app usage, not achievement records); its explainer lives on
        # the How page instead. Game pages must not render the card,
        # and the template must not still carry its placeholder.
        html = render_game(validate_game("test.json", make_game()), [])
        self.assertNotIn('id="privacy-import"', html)
        self.assertNotIn('id="privacy-files"', html)
        template = (Path(__file__).parent / "template.html").read_text()
        self.assertNotIn("@@PRIVACY_IMPORT_CARD@@", template)
        self.assertNotIn("privacy_import", template)
        how = (Path(__file__).parent / "how_template.html").read_text()
        self.assertIn("We tried the Microsoft export", how)

    def test_sync_card_only_for_synced_games(self):
        self.assertEqual(render_xbox_sync_card(make_game()), "")
        game = validate_game("test.json", make_xbox_game())
        card = render_xbox_sync_card(game)
        self.assertIn('data-xbox-title-id="1234567890"', card)
        self.assertIn('&quot;7&quot;: &quot;a1&quot;', card)
        template = (Path(__file__).parent / "template.html").read_text()
        self.assertIn("@@XBOX_SYNC_CARD@@", template)


class TestMapXbox(unittest.TestCase):
    def test_extract_shapes(self):
        entries = [{"id": "1", "name": "A"}]
        self.assertEqual(extract_achievements(entries), entries)
        self.assertEqual(
            extract_achievements({"achievements": entries}), entries)
        self.assertIsNone(extract_achievements({"titles": []}))

    def test_gamerscore_from_rewards(self):
        entry = {"rewards": [{"name": "Gamerscore", "value": "30"},
                             {"name": "Other", "value": "5"}]}
        self.assertEqual(entry_gamerscore(entry), 30)
        self.assertEqual(entry_gamerscore({"gamerscore": 10}), 10)
        self.assertIsNone(entry_gamerscore({}))

    def test_match_exact_then_normalized(self):
        achs = [{"id": "a1", "name": "Cha-ching!", "gs": 30},
                {"id": "a2", "name": "Wooden Sword", "gs": 10}]
        entries = [{"id": "9", "name": "Cha-ching!",
                    "rewards": [{"name": "Gamerscore", "value": "30"}]},
                   {"id": "3", "name": "Wooden Sword "}]
        mapping, report = match_entries(achs, entries)
        self.assertEqual(mapping, {"a1": "9", "a2": "3"})
        self.assertEqual(report[1][2], "normalized")

    def test_match_unmatched_and_ambiguous_fail(self):
        achs = [{"id": "a1", "name": "Missing", "gs": 10}]
        with self.assertRaises(MatchError):
            match_entries(achs, [{"id": "1", "name": "Other"}])
        achs = [{"id": "a1", "name": "Same", "gs": 10}]
        entries = [{"id": "1", "name": "Same"}, {"id": "2", "name": "Same"}]
        with self.assertRaises(MatchError):
            match_entries(achs, entries)

    def test_apply_mapping_is_surgical(self):
        game = validate_game("test.json", make_game())
        text = ('{\n  "slug": "test",\n  "sections": [],\n'
                '  "ach": {"id": "a1", "name": "A", "gs": 10}\n}\n')
        out = apply_mapping(text, game, "123", {"a1": "7"})
        self.assertIn('"xbox_title_id": "123"', out)
        self.assertIn('{"id": "a1", "xbox_id": "7",', out)
        self.assertEqual(out.count("xbox_id"), 1)
        game2 = validate_game("test.json", make_xbox_game())
        with self.assertRaises(MatchError):
            apply_mapping(text, game2, "123", {"a1": "7"})


class TestRender(unittest.TestCase):
    def test_section_title_is_escaped(self):
        game = make_game()
        game["sections"][0]["title"] = '<b>Bold & "quoted"</b>'
        html = render_sections(game)
        self.assertNotIn("<b>Bold", html)
        self.assertIn("&lt;b&gt;Bold", html)
        self.assertIn("&amp;", html)

    def test_sections_render_as_independent_accordion(self):
        # AdminLTE/Bootstrap accordion markup, but no data-bs-parent:
        # opening one guide section must never close another. First
        # section renders open as the no-JS fallback; the tracker
        # script moves openness to the first incomplete section.
        game = make_game()
        game["sections"].append(
            {"id": "second", "title": "Second", "achievements": [] ,
             "step_cards": [{"title": "T", "how": "H",
                             "steps": [{"id": "s1", "label": "L"}]}]}
        )
        html = render_sections(game)
        self.assertIn('class="accordion guide-accordion"', html)
        self.assertNotIn("data-bs-parent", html)
        self.assertIn('id="section-story" data-cat="story"', html)
        self.assertIn('data-bs-target="#collapse-story"', html)
        self.assertIn('aria-expanded="true" aria-controls="collapse-story"',
                      html)
        self.assertIn('id="collapse-story" '
                      'class="accordion-collapse collapse show"', html)
        self.assertIn('aria-expanded="false" aria-controls="collapse-second"',
                      html)
        self.assertIn('id="collapse-second" '
                      'class="accordion-collapse collapse"', html)
        self.assertIn("guide-section-check", html)
        self.assertIn("sec-progress", html)

    def test_accordion_filter_behaviour_is_wired(self):
        # Search/filter opens matching sections and clearing restores
        # the pre-filter open set; first incomplete opens on load;
        # expand/collapse-all and print expansion exist.
        template = (Path(__file__).parent / "template.html").read_text()
        for needle in ("openFirstIncompleteSection", "preFilterOpen",
                       "expandAllBtn", "collapseAllBtn",
                       "shown.bs.collapse", "prefers-reduced-motion",
                       ".guide-section .accordion-collapse{display:block",
                       ".section-body{padding:.75rem}"):
            self.assertIn(needle, template)
        self.assertNotIn("details[data-cat]", template)

    def test_counter_bar_and_steppers(self):
        # The bar lives under the header (before the card body), the
        # input gets -/+ steppers, and both are matched by group.
        game = make_game()
        game["sections"][0]["achievements"][0]["counters"] = [
            {"group": "mobs", "target": 50}
        ]
        html = render_sections(game)
        self.assertIn('class="progress counter-bar', html)
        self.assertLess(html.index("counter-bar"), html.index("card-body"))
        self.assertIn('data-step="-1"', html)
        self.assertIn('data-step="1"', html)
        self.assertIn('data-counter="mobs"', html)

    def test_counter_stops_at_max_with_confirm(self):
        # Steppers stop at the card's own target: pushing past it
        # pops a yes/no gate, and Yes only unlocks that card for
        # the visit (in-memory override, never saved). Typed values
        # are gated on change, and declining reverts to the
        # pre-edit value. The How page demos share the guard.
        template = (Path(__file__).parent / "template.html").read_text()
        self.assertIn("Max reached", template)
        self.assertIn("Add anyway?", template)
        self.assertIn("overMax", template)
        self.assertIn("_prev", template)
        how = (Path(__file__).parent / "how_template.html").read_text()
        self.assertIn("Max reached", how)
        self.assertIn("Add anyway?", how)

    def test_progress_lives_in_sticky_header(self):
        # The top bar is frozen and carries the compact progress
        # (text already lived there; the thin bar along its bottom
        # edge mirrors the card's bar). The big progress card is
        # no longer sticky — it scrolls away with the page.
        template = (Path(__file__).parent / "template.html").read_text()
        self.assertIn(".app-header{position:sticky;top:0", template)
        self.assertIn('id="overallBarNav"', template)
        self.assertIn("overallBarNav.style.width", template)
        self.assertNotIn("progress-card{position:sticky", template)

    def test_header_freezes_on_hub_and_how_pages(self):
        # The Home and How pages have no progress card, but the
        # top bar freezes the same way, so the sidebar toggle
        # stays reachable while scrolling.
        for name in ("hub_template.html", "how_template.html"):
            template = (Path(__file__).parent / name).read_text()
            self.assertIn(".app-header{position:sticky;top:0", template)

    def test_theme_picker_is_standard(self):
        # Single icon button (sun Light / moon Dark / half-circle
        # Auto, no visible text) opening a labelled dropdown with
        # the active mode checkmarked. Shared fragments only: the
        # three templates carry placeholders, never their own copy.
        root = Path(__file__).parent
        for name in ("template.html", "hub_template.html", "how_template.html"):
            html = (root / name).read_text()
            self.assertIn("@@THEME_HEAD@@", html)
            self.assertIn("@@THEME_PICKER@@", html)
            self.assertIn("theme-picker.js", html)
            self.assertNotIn("theme-toggle", html)
        head = (root / "fragments" / "theme_head.html").read_text()
        self.assertIn('<meta name="color-scheme" content="light dark">', head)
        self.assertIn("data-theme-mode", head)
        picker = (root / "fragments" / "theme_picker.html").read_text()
        for needle in ("bi-sun-fill", "bi-moon-fill", "bi-circle-half",
                       ">Light<", ">Dark<", ">Auto<",
                       'role="menuitemradio"', "theme-check"):
            self.assertIn(needle, picker)
        js = (root.parent / "assets" / "js" / "theme-picker.js").read_text()
        for needle in ('localStorage.setItem("at-theme", mode)',
                       "prefers-color-scheme: dark", "addEventListener",
                       "ArrowDown", "ArrowUp", "Home", "End", "Escape",
                       "aria-checked"):
            self.assertIn(needle, js)
        self.assertFalse(
            (root.parent / "assets" / "js" / "theme-toggle.js").exists())

    def test_workflows_are_current_and_documented(self):
        # Pages validate/build/deploy split, paired Pages actions,
        # grouped monthly Dependabot, and docs/workflows.md naming
        # every action used.
        root = Path(__file__).parent.parent
        pages = (root / ".github" / "workflows" / "pages.yml").read_text()
        for needle in ("validate:", "build:", "deploy:",
                       "actions/checkout@v7", "actions/configure-pages@v6",
                       "actions/upload-pages-artifact@v5",
                       "actions/deploy-pages@v5"):
            self.assertIn(needle, pages)
        check = (root / ".github" / "workflows" / "check.yml").read_text()
        for needle in ("actions/setup-python@v7", "actions/setup-node@v7",
                       'node-version: "24"', "ruff==0.17.6"):
            self.assertIn(needle, check)
        dependabot = (root / ".github" / "dependabot.yml").read_text()
        self.assertIn("interval: monthly", dependabot)
        self.assertIn("groups:", dependabot)
        docs = (root / "docs" / "workflows.md").read_text()
        for action in ("checkout", "setup-python", "setup-node",
                       "configure-pages", "upload-pages-artifact",
                       "deploy-pages"):
            self.assertIn(f"actions/{action}", docs)
            self.assertIn(f"https://github.com/actions/{action}", docs)
        # Header art is hotlinked, so a weekly workflow checks the
        # URLs and opens one tracking issue instead of editing data.
        art = (root / ".github" / "workflows"
               / "header-art.yml").read_text()
        for needle in ("schedule:", "check_header_art.py",
                       "issues: write", "gh issue create"):
            self.assertIn(needle, art)
        self.assertIn("Header art check", docs)
        from check_header_art import collect
        entries = collect()
        self.assertGreaterEqual(len(entries), 15)
        for slug, url in entries:
            self.assertTrue(url.startswith("https://"), slug)

    def test_ticking_achievement_fills_sub_requirements(self):
        # Clicking an achievement header fills its sub-requirements
        # (all steps checked, counters raised to target) and
        # unchecking clears them (steps unchecked, counters dropped
        # to what a still-ticked sibling needs, or 0). The How
        # page demos share the behaviour.
        template = (Path(__file__).parent / "template.html").read_text()
        self.assertIn("syncSubRequirements", template)
        self.assertIn("fills its sub-requirements", template)
        how = (Path(__file__).parent / "how_template.html").read_text()
        self.assertIn("syncDemoSubs", how)

    def test_sidebar_menu_groups_by_letter(self):
        # Games sit under A–Z letter headers (digits under '#'),
        # sorted by title — the flat list is gone.
        games = [
            make_game(slug="b", title="Barbie"),
            make_game(slug="a", title="1000xRESIST"),
            make_game(slug="m", title="Moonlighter"),
        ]
        html = sidebar_menu(games, "./", "home")
        self.assertIn('<li class="nav-header">#</li>', html)
        self.assertIn('<li class="nav-header">B</li>', html)
        self.assertIn('<li class="nav-header">M</li>', html)
        self.assertLess(html.index("#</li>"), html.index("B</li>"))
        self.assertLess(html.index("B</li>"), html.index("M</li>"))
        self.assertLess(html.index("1000xRESIST"), html.index("Barbie"))

    def test_sidebar_menu_and_how_href(self):
        games = [make_game(), make_game(slug="other", title="Other")]
        html = sidebar_menu(games, "../", "test")
        # No sidebar Home row: the header button covers it.
        self.assertNotIn("<p>Home</p>", html)
        self.assertIn('href="../games/other/"', html)
        self.assertIn("Games</li>", html)
        # The old Notes section and its sidebar link are gone:
        # notes live behind per-card icons now.
        self.assertNotIn('#notes-section', html)
        self.assertEqual(sidebar_how_href("../", "test"), "../how-it-works/")
        self.assertEqual(sidebar_how_href("../", "how"), "./")

    def test_game_pages_live_under_games(self):
        # Game pages live at games/<slug>/, two levels deep, so
        # their asset/media prefixes climb twice (../../assets/)
        # and their sidebar climbs twice to Home (../../), with
        # sibling games at ../../games/<slug>/. The How page
        # demos stay one level deep (../assets/) — the prefix
        # is threaded per page, not global.
        self.assertEqual(GAMES_DIR, "games")
        game = make_game()
        game["sections"][0]["achievements"][0]["media"] = [
            {"type": "image", "src": "assets/media/x.png", "alt": "Alt"}
        ]
        html = render_game(validate_game("test.json", game), [])
        self.assertIn('src="../../assets/media/x.png"', html)
        self.assertIn('href="../../assets/vendor/', html)
        self.assertIn('href="../../"', html)
        self.assertIn('href="../../how-it-works/"', html)
        self.assertNotIn('href="../assets/', html)
        self.assertNotIn('href="../how-it-works/"', html)
        other = make_game(slug="other", title="Other")
        html = render_game(
            validate_game("test.json", game),
            [validate_game("other.json", other)],
        )
        self.assertIn('href="../../games/other/"', html)

    def test_hub_cards_link_into_games(self):
        html = render_hub([validate_game("test.json", make_game())])
        self.assertIn('href="games/test/"', html)
        self.assertNotIn('href="test/"', html)

    def test_media_prefix_is_depth_aware(self):
        # Default prefix is one level (the How page demos);
        # game pages pass two.
        ach = {"name": "N", "media": [
            {"type": "image", "src": "assets/media/x.png", "alt": "Alt"}]}
        self.assertIn('src="../assets/media/x.png"',
                      render_media(ach))
        self.assertIn('src="../../assets/media/x.png"',
                      render_media(ach, "../../"))

    def test_step_bar_and_step_card_centering(self):
        # Multi-step achievements get a step bar under the header,
        # matched to their steps by parent id; step cards get the
        # centering class instead of a bar.
        game = make_game()
        ach = game["sections"][0]["achievements"][0]
        ach["steps"] = [{"id": "s1", "label": "One"}, {"id": "s2", "label": "Two"}]
        game["sections"].append({
            "id": "secrets", "title": "Secrets", "filter_label": "Secrets",
            "step_cards": [{"title": "Secret", "how": "How",
                           "steps": [{"id": "sc1", "label": "Go"}]}],
        })
        html = render_sections(game)
        self.assertIn('class="progress step-bar', html)
        self.assertIn('data-step-parent="a1"', html)
        self.assertIn('class="ach step-card card', html)
        # A single step is not enough for a bar: it would just
        # mirror the achievement's own tick.
        game2 = make_game()
        game2["sections"][0]["achievements"][0]["steps"] = [
            {"id": "s1", "label": "Only"}
        ]
        self.assertNotIn("step-bar", render_sections(game2))

    def test_how_page_demos(self):
        # Demos are rendered from the real game data, with
        # demo-prefixed ids, and a missing source game fails loudly
        # instead of shipping empty demo slots.
        game = make_game(slug="minecraft-dungeons")
        grove = make_game(slug="great-god-grove")
        grove["sections"][0]["achievements"][0] = {
            "id": "ach-inspekta", "name": "INSPEKTA", "gs": 15,
            "req": "R", "how": "H",
            "slideshow": [{"src": "assets/media/s1.png", "caption": "Step one"}],
        }
        ach = game["sections"][0]["achievements"][0]
        ach["id"] = "ach-happy"
        game["sections"][0]["achievements"].append({
            "id": "ach-highdry", "name": "High", "gs": 80,
            "req": "R", "how": "H",
            "steps": [{"id": "s1", "label": "One"},
                      {"id": "s2", "label": "Two"},
                      {"id": "s3", "label": "Three"}],
        })
        game["sections"][0]["achievements"].append({
            "id": "ach-wooden", "name": "Wood", "gs": 10,
            "req": "R", "how": "H",
            "counters": [{"group": "mobs", "target": 50}],
        })
        game["sections"].append({
            "id": "secrets", "title": "Secrets", "filter_label": "Secrets",
            "step_cards": [{"title": "Creepy Crypt — secret mission",
                           "how": "How",
                           "steps": [{"id": "sc1", "label": "Go"}]}],
        })
        html = render_demos([game, grove])
        self.assertIn('id="demo-ach-happy"', html)
        self.assertIn('data-step-parent="demo-ach-highdry"', html)
        self.assertIn('data-counter="mobs"', html)
        self.assertIn("Creepy Crypt", html)
        self.assertNotIn('id="ach-happy"', html)
        # The slideshow demo renders, but demo cards carry no note
        # buttons: the How page has no notes modal for them.
        self.assertIn('id="demo-ach-inspekta"', html)
        self.assertIn('class="slideshow mt-2"', html)
        self.assertNotIn('note-btn', html)
        with self.assertRaises(SystemExit):
            render_demos([make_game()])
        with self.assertRaises(SystemExit):
            render_how([make_game()])

    def test_how_page_json_example(self):
        # The example is one real achievement, pretty-printed from
        # the data — never pasted — so it can never drift, and it
        # lives in a collapsed details element at the bottom of
        # the How page, not in the way of players.
        game = make_game(slug="minecraft-dungeons")
        game["sections"][0]["achievements"][0] = {
            "id": "ach-scrappy", "name": "Scrappy Scout", "gs": 10,
            "req": "Reach Level 10.", "how": "H",
            "counters": [{"group": "level", "target": 10}],
        }
        example = render_json_example([game])
        self.assertIn('"id": "ach-scrappy"', example)
        self.assertIn('"name": "Scrappy Scout"', example)
        self.assertIn('"group": "level"', example)
        self.assertIn('"target": 10', example)
        with self.assertRaises(SystemExit):
            render_json_example([make_game()])
        template = (Path(__file__).parent / "how_template.html").read_text()
        self.assertIn("@@GAME_JSON_EXAMPLE@@", template)
        self.assertIn("Show an example", template)
        self.assertIn("data/schema.json", template)

    def test_notes_modal_and_icons(self):
        # Game pages carry a notes popup and a note icon per card
        # plus one on the filter card — and no bottom notes section.
        html = render_game(validate_game("test.json", make_game()), [])
        self.assertIn('id="notes-modal"', html)
        self.assertIn('data-note-key="a1"', html)
        self.assertIn('data-note-key="game"', html)
        self.assertNotIn('notes-section', html)
        self.assertNotIn('id="notes"', html)
        template = (Path(__file__).parent / "template.html").read_text()
        self.assertIn("refreshNoteIcons", template)
        self.assertIn("notesData", template)

    def test_slideshow_slides_stack_without_shifting(self):
        # Slides share one grid cell so the card renders at the
        # tallest slide's height: stepping never moves content
        # below the card.
        css = (Path(__file__).parent.parent
               / "assets" / "css" / "tracker-cards.css").read_text()
        self.assertIn(".slideshow-slides{display:grid}", css)
        self.assertIn(".slideshow-slide{grid-area:1/1;visibility:hidden}", css)
        self.assertIn(".slideshow-slide.active{visibility:visible}", css)

    def test_headers_normalise_and_viewer_side_tap(self):
        # Header normalisation (shrink + per-row equalisation)
        # and viewer side-tap navigation exist on game pages.
        template = (Path(__file__).parent / "template.html").read_text()
        self.assertIn("fitHeaders", template)
        self.assertIn("0.85rem", template)
        self.assertIn("media-modal-slideshow", template)
        css = (Path(__file__).parent.parent
               / "assets" / "css" / "tracker-cards.css").read_text()
        self.assertIn("justify-content:center", css)

    def test_viewer_has_slideshow_navigation(self):
        # The viewer carries Previous/Next for slideshow shots
        # (hidden for standalone images), and the credit overlay
        # style exists for the cards.
        template = (Path(__file__).parent / "template.html").read_text()
        self.assertIn('id="media-modal-nav"', template)
        self.assertIn('class="media-modal-prev', template)
        self.assertIn('class="media-modal-next', template)
        self.assertIn("modalStep", template)
        css = (Path(__file__).parent.parent
               / "assets" / "css" / "tracker-cards.css").read_text()
        self.assertIn(".media-credit", css)
        self.assertIn(".media-modal-nav", css)

    def test_achievement_header_is_a_toggle_button(self):
        # The whole header toggles via aria-pressed; there is no
        # checkbox, and the button's text content is its accessible
        # name (number + achievement name + Gamerscore).
        html = render_sections(make_game())
        self.assertIn('<button type="button" class="task"', html)
        self.assertIn('aria-pressed="false"', html)
        self.assertIn('<span class="ach-name">A</span>', html)
        self.assertNotIn('input.task', html)


class WindowsMarkerTest(unittest.TestCase):
    def test_windows_field_required_and_rendered(self):
        with self.assertRaises(SystemExit):
            validate_game("test.json", make_game(windows="yes"))
        games = load_games()
        by_kind = {}
        for g in games:
            by_kind.setdefault(g["windows"], []).append(g["slug"])
        self.assertEqual(len(by_kind["shared"]), 40)
        self.assertEqual(sorted(by_kind["windows-list"]),
                         ["batman-the-enemy-within-windows",
                          "final-fantasy-vii-windows",
                          "heroes-of-might-and-magic-olden-era",
                          "minecraft-windows",
                          "monster-sanctuary", "wreckfest"])
        self.assertEqual(sorted(by_kind["separate"]),
                         ["batman-the-enemy-within", "minecraft",
                          "monster-sanctuary-console",
                          "wreckfest-console"])
        self.assertEqual(sorted(by_kind["none"]),
                         ["diablo-ii-resurrected", "genshin-impact", "goldeneye-007"])
        hub = render_hub(games)
        # Sidebar marks: 40 shared + 6 windows-list; separate-stack
        # console entries show the gamepad only.
        self.assertEqual(hub.count("windows-mark"), 46)
        # 3 hub card badges, dimmed; sidebar console entries are
        # gamepad-only now.
        self.assertEqual(hub.count("windows-separate"), 0)
        chained = next(g for g in games
                       if g["slug"] == "chained-beasts")
        self.assertIn("Same list on Windows",
                      render_game(chained, games))
        batman = next(g for g in games
                      if g["slug"] == "batman-the-enemy-within")
        self.assertIn("Separate Windows list",
                      render_game(batman, games))
        genshin = next(g for g in games
                       if g["slug"] == "genshin-impact")
        self.assertNotIn("windows-pill", render_game(genshin, games))

    def test_final_fantasy_vii_windows_full_game(self):
        games = load_games()
        ff7 = next(g for g in games
                   if g["slug"] == "final-fantasy-vii-windows")
        self.assertEqual((ff7["_total_count"], ff7["_total_gs"]), (31, 1000))
        self.assertEqual(
            [(len(s["achievements"]),
              sum(a["gs"] for a in s["achievements"]))
             for s in ff7["sections"]],
            [(5, 75), (8, 215), (2, 30), (9, 315), (7, 365)])
        self.assertEqual(ff7["windows"], "windows-list")
        self.assertEqual(ff7["storage_key"], "ff7-windows-tracker-v1")

    def test_minecraft_stacks(self):
        games = load_games()
        for slug, kind in [("minecraft", "separate"),
                           ("minecraft-windows", "windows-list"),
                           ("minecraft-android", "android-list"),
                           ("minecraft-ios", "ios-list")]:
            g = next(x for x in games if x["slug"] == slug)
            self.assertEqual((g["_total_count"], g["_total_gs"]),
                             (133, 2980))
            self.assertEqual(g["windows"], kind)

    def test_age_of_empires_ii(self):
        games = load_games()
        aoe = next(g for g in games
                   if g["slug"] == "age-of-empires-ii-definitive-edition")
        self.assertEqual((aoe["_total_count"], aoe["_total_gs"]),
                         (370, 3640))
        self.assertEqual(len(aoe["sections"]), 19)
        self.assertEqual(aoe["windows"], "shared")
        self.assertEqual(aoe["storage_key"], "aoe2-de-tracker-v1")

    def test_quantum_break(self):
        games = load_games()
        qb = next(g for g in games if g["slug"] == "quantum-break")
        self.assertEqual((qb["_total_count"], qb["_total_gs"]),
                         (42, 1000))
        self.assertEqual(
            [(len(s["achievements"]),
              sum(a["gs"] for a in s["achievements"]))
             for s in qb["sections"]],
            [(14, 335), (8, 160), (8, 215), (8, 145), (4, 145)])
        self.assertEqual(qb["windows"], "shared")
        self.assertEqual(qb["storage_key"], "quantum-break-tracker-v1")

    def test_grim_fandango(self):
        games = load_games()
        grim = next(g for g in games
                    if g["slug"] == "grim-fandango-remastered")
        self.assertEqual((grim["_total_count"], grim["_total_gs"]),
                         (48, 1000))
        self.assertEqual(
            [(len(s["achievements"]),
              sum(a["gs"] for a in s["achievements"]))
             for s in grim["sections"]],
            [(1, 30), (15, 250), (16, 285), (7, 135), (9, 300)])
        self.assertEqual(grim["windows"], "shared")
        self.assertEqual(grim["storage_key"], "grim-fandango-tracker-v1")

    def test_palworld_snapshot(self):
        games = load_games()
        pal = next(g for g in games if g["slug"] == "palworld")
        self.assertEqual((pal["_total_count"], pal["_total_gs"]), (84, 2970))
        self.assertEqual(
            [(len(s["achievements"]),
              sum(a["gs"] for a in s["achievements"]))
             for s in pal["sections"]],
            [(10, 1000), (2, 200), (19, 570), (2, 60), (11, 330),
             (12, 195), (1, 30), (18, 435), (9, 150)])
        self.assertIn("snapshot", pal["scope_note"])


class GameInfoTest(unittest.TestCase):
    def test_every_game_has_info_panel(self):
        root = Path(__file__).parent.parent
        for path in sorted((root / "data").glob("*.json")):
            if path.name == "schema.json":
                continue
            game = json.loads(path.read_text())
            info = game.get("info") or {}
            self.assertTrue(info.get("publisher"), path.name)
            self.assertTrue(info.get("developer"), path.name)
            self.assertTrue(info.get("release"), path.name)
            page = (root / "games" / game["slug"]
                    / "index.html").read_text()
            self.assertIn("Game Information", page, path.name)
            self.assertIn(info["publisher"].replace("&", "&amp;")
                          .replace("'", "&#x27;"),
                          page, path.name)


class ExternalLinkTest(unittest.TestCase):
    def test_external_links_open_in_new_tab(self):
        # Standing rule: any link that takes the visitor off the
        # site opens in a new tab with noopener noreferrer, on
        # every page type. Internal links stay same-tab.
        games = load_games()
        pages = {
            "hub": render_hub(games),
            "how": render_how(games),
        }
        for game in games:
            pages[game["slug"]] = render_game(game, games)
        bad = []
        external = 0
        for name, page in pages.items():
            for tag in re.findall(r"<a [^>]*>", page):
                if 'href="https://' not in tag and 'href="http://' not in tag:
                    continue
                external += 1
                if 'target="_blank"' not in tag or \
                        'rel="noopener noreferrer"' not in tag:
                    bad.append((name, tag[:120]))
        self.assertGreater(external, 100)
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
