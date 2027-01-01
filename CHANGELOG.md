# Changelog

All notable changes to this project are documented here. Dates are
when the change landed, not version numbers — this repo is not
versioned; the git log is the release history.

## 2026-12-30

- Baldur's Gate and Baldur's Gate II: Enhanced Editions added
  (171 achievements / 3,000G, shared Play Anywhere list).
- Diablo II: Resurrected added (43 achievements / 1,000G,
  console list only).
- Hades and Hades II added (49 achievements / 1,000G each,
  shared Play Anywhere lists).
- Buckshot Roulette added (16 achievements / 1,000G, shared
  Play Anywhere list).
- Terminull Brigade added (32 achievements / 1,000G, shared
  Play Anywhere list; server shutdown 30 March 2027 flagged).
- FINAL FANTASY II added (27 achievements / 1,000G, shared
  Play Anywhere list).
- Minecraft added as four platform stacks (Console, Windows,
  Android, iOS; 133 achievements / 2,980G each) with a mobile
  platform kind, phone icons, and a Mobile filter segment.
- Age of Empires II: Definitive Edition added (370 achievements /
  3,640G, base game plus 18 DLC packs, dated snapshot).
- Quantum Break added (42 achievements / 1,000G, shared
  console/Windows list).
- Grim Fandango Remastered added (48 achievements / 1,000G,
  shared Play Anywhere list; tank-controls run flagged).
- Platform filters are a segmented icon toggle (All / Windows /
  Console / Shared) with hover labels, replacing the checkboxes.
- README refreshed: current hub and game-page features, layout,
  and recaptured screenshots with seeded progress.
- Continue row removed; In progress chip is the default filter
  when any game is in progress (fresh visitors start on All).
- Mobile footer centered with equal padding.
- Sidebar game titles at 14px for more fitting text.
- Fixed tile progress bar fill collapsing to zero height
  (padding ate the 5px border-box bar).
- Gallery-style status filter chips (All / In progress /
  Completed / Not started) with a Showing X of Y count.
- Tile progress bars anchor to the tile bottom at equal row
  height; progress text no longer wraps mid-count.: Mobile header brand, slim footer

### Changed

- Hub card icons name the tracked list, like the sidebar:
  separate console stacks show only the gamepad.
- Tiles lift on hover; completed tiles dim their art until
  hovered.
- Footer is one slim right-aligned line at every width.
- Hub tile grid view (default) with A-Z letter badges on the first tile of each letter, whole
  tile opens the tracker, progress bar at the tile bottom;
  list view toggle beside the filters, pick remembered.
- Sidebar icons name the tracked list: paired separate stacks
  show one icon each (Windows version Windows only, console
  version gamepad only); shared lists keep both.
- The Home button beside the theme picker shows on desktop too,
  not just mobile, and the sidebar Home row is removed since
  the header button and sidebar brand both link home.
- Hub cards and game pages show Console and Windows badges with
  equal footing, icons only on the cards since the filters above
  label them; Windows-list trackers show Windows only, and
  console-only trackers show Console only.
- The sidebar toggle is the panel icon on mobile too, and the
  mobile drawer carries a close button in its brand row.
- Below 992px the frozen header carries a Home icon beside the
  theme picker, so Home does not need the drawer. Desktop keeps
  the sidebar brand and Home.
- The pinned footer is one slim line on mobile; the hub footer's
  extra links and credits stay desktop-only. The shell sizes to
  the small viewport (100svh) so the footer stays above mobile
  browser toolbars, refined to the exact visual viewport by
  app-height.js (toolbars, keyboard, rotation), capped at the
  small-viewport height because Brave reports its bottom toolbar
  inside the visual viewport.

## 2026-12-30: Sync across devices

### Added

- Hub sync card: export the whole library's progress as one file,
  import it on another device, or copy a sync link (gzip-compressed
  payload in the URL fragment, never sent to a server) and open it
  there. Importing merges with a preview first: ticks and sub-steps
  union, counters take the higher value, notes fill blanks only,
  and nothing is unticked or overwritten.

## 2026-12-29: Tooltip scroll fix

### Fixed

- Sidebar tooltip no longer hides itself when the scroll that
  brought the hovered link into view lands after mouseenter
  (CI e2e failure on the tooltip test; local runs did not
  scroll). Scrolls within 300ms of showing are ignored.

## 2026-12-29: Drop buggy-tracking note

### Changed

- Removed the "known buggy achievement tracking" note from the
  Hogwarts Legacy Game Information panel at Justin's call: it
  restates the obvious and adds nothing actionable. The
  separate-purchase and Game Pass notes stay.

## 2026-12-29: App shell scroll; panel toggle icon

### Changed

- Header and footer are pinned and only the main content
  scrolls, so the scrollbar lives in the content area instead
  of running through the frozen header and footer. The sidebar
  keeps its own scroll; print restores normal flow.
- Sidebar toggle uses the panel icon (bi-layout-sidebar) on
  desktop and keeps the hamburger on mobile, where it opens
  the drawer.

## 2026-12-29: Console filter, completed games collapsed

### Added

- Console only hub filter beside Windows only: shows every
  tracker earnable on console (shared, separate-stack, and
  console-only lists), hiding the five Windows-list trackers.
  The two filters compose with search.

### Changed

- Completed games now start collapsed on the hub, like
  untouched ones; only in-progress games open by default.

## 2026-12-29: Palworld

### Added

- Game #42: Palworld, full list as of December 29, 2026,
  84 achievements / 2,970G in nine update-ordered sections.
  Dated snapshot; the list grows with updates. Library:
  42 games, 1,751 achievements, 51,215G.

## 2026-12-29: FINAL FANTASY VII (Windows)

### Added

- Game #41: FINAL FANTASY VII (Windows), full Windows list
  31 achievements / 1,000G across five sections, with the
  two missables (Best Bromance, Great Gospel) flagged up
  front. Library: 41 games, 1,667 achievements, 48,245G.

## 2026-12-29: Hub and sidebar UX pass

### Added

- Library totals on the hub (games completed, achievements,
  Gamerscore earned across all trackers).
- Progress bar on every hub card.
- Continue row on the hub: in-progress games, most recently
  touched first (game pages record a last-touched timestamp
  when progress saves).
- Sidebar progress marks on every page: check for completed,
  dot for started.
- "Leaves Game Pass 31 Dec" badge on hub cards inside 30
  days of the date in the game's info notes; it removes
  itself after the date.
- Pressing / focuses search on the hub and game pages.

## 2026-12-29: Service worker stale-asset fix

### Fixed

- Returning browsers paired new markup with the old cached
  sidebar.css, so both toggle icons showed and the app shell
  never applied. The service worker now serves CSS/JS
  network-first (cache is offline fallback only), the cache
  version is bumped to at-v2 so old caches are dropped, and
  first-party CSS/JS references carry a version query.

## 2026-12-29: Windows marker and hub filter

### Added

- Every game now declares `windows` in its data, one of:
  `shared` (same list on console and Windows via Play Anywhere
  or PC Game Pass, 30 games), `windows-list` (the tracked list
  is the Windows stack: Olden Era, Monster Sanctuary,
  Wreckfest), `separate` (a Windows version exists with its
  own stack, so it does not advance the tracked list: Batman),
  or `none` (no Windows Xbox version: Genshin Impact,
  GoldenEye 007; a Steam-only PC version is none). Verified
  per game against Xbox store and TrueAchievements platform
  data on 2026-12-29.
- The Windows icon sits beside the gamepad icon in the sidebar
  (dimmed for separate-stack), with a badge on hub cards, a
  Windows-only hub filter (shared plus windows-list), and a
  pill on the game page header naming the case. The MCP
  `list_games` tool reports the field, and the validator
  requires it on every game.

## 2026-12-29: Sidebar tooltips; Batman Windows tracker

### Added

- Custom sidebar tooltip: hovering or focusing a game in the
  sidebar shows its full title (long titles truncate at 250px)
  plus its Windows status, in a themed floating element. No
  native title attributes.
- Game #37: Batman: The Enemy Within (Windows), the separate
  Windows achievement stack as its own tracker with its own
  progress key, cross-referenced from the console tracker's
  separate-list marker. Library now 37 games, 1,530
  achievements, 44,045G. The pattern is set for any future
  separate-stack title: clone the route, new slug and storage
  key, windows-list marker.

## 2026-12-29: Console stacks; Hogwarts Legacy

### Added

- Monster Sanctuary (Console) and Wreckfest (Console): the
  separate console stacks as their own trackers, mirroring the
  Batman Windows pattern. The existing entries are renamed
  Monster Sanctuary (Windows) and Wreckfest (Windows) so both
  stacks read clearly; slugs and progress keys unchanged.
- Game: Hogwarts Legacy, full list 45 achievements / 1,000G,
  shared with Windows through PC Game Pass. Four house runs,
  relationship lines, and the collection sweep; header art by
  CluckenDip via SteamGridDB. Library now 40 games, 1,636
  achievements, 47,245G.

## 2026-12-29: Game Information panels

### Added

- Every game page now shows a Game Information panel mirroring
  the TrueAchievements sidebar block: publisher, developer,
  release, platform, genres, features, achievement total,
  completion estimate, and note boxes for warnings and Game
  Pass status. Metadata researched for all 40 games against
  TrueAchievements and Xbox store listings on 2026-12-29 and
  stored in each game's info block, validator-checked, with a
  guard test requiring publisher, developer, and release on
  every game. Game Pass notes are dated December 2026 and will
  go stale; several titles leave 31 December 2026.

## 2026-12-28: Portfolio flagship pass

### Added

- Playwright end-to-end tests (hub search and progress, ticking
  persistence, section completion, search/filter restore, theme
  picker, PWA) at desktop and mobile widths, running in CI
  alongside the unit tests. Python coverage is measured in CI
  with a floor below the current level.
- Installable PWA: web app manifest, icons, and a service
  worker (network-first pages, cache-first assets), so the
  tracker works offline mid-game.
- MCP server (`tools/mcp_server.py`, stdlib only) exposing the
  tracker data to AI assistants: list_games, get_game,
  search_achievements, library_totals.
- Per-repo AGENTS.md; README design-decisions section;
  screenshots recaptured at 36 games. The long-commented demo
  GIF slot was dropped: the live site, screenshots, and
  end-to-end tests show the interaction.

## 2026-12-29: External links open in a new tab

### Fixed

- Every external link on the site (game source links, hub
  footer credits, How page repo links) now opens in a new tab
  with `rel="noopener noreferrer"`, per the standing rule.
  116 external anchors across the hub, How page, and 36 game
  pages were opening in the same tab. A unit guard renders
  every page type and fails on any external anchor without the
  attributes, and an end-to-end test checks the live DOM.
  Internal links and media viewer links are unchanged.
- The game footer now links `assets/vendor/` and
  `THIRD_PARTY_NOTICES.md` to the corresponding tree and
  document on GitHub (new tab), instead of naming paths a
  visitor cannot open.

## 2026-12-28: Game #36: Chained Beasts

### Added

- Chained Beasts (#36): full Xbox list, 60 achievements /
  1,000G across arena progression, lifetime kill/execution/trip
  counters, wins as all eight beasts, seven run challenges
  (including Jupiter difficulty), 23 combat feats, and the
  collections long tail. Nothing missable.
- Library now 36 games · 1,500 achievements · 43,045G.

### Fixed

- Guide section headers: completing a section no longer pushes
  the collapse chevron onto a second row. The completion check
  now has its own reserved grid column (visibility instead of
  display:none), on desktop and mobile. The hub was checked and
  is unaffected: its check sits inside the meta text, not as a
  grid item.

## 2026-12-27: Games #33 and #34: Bard's Tale ARPG and The Grinch 2

### Added

- Heroes of Might and Magic: Olden Era (#35), a dated
  snapshot of the Game Preview list: 22 achievements /
  1,000G across tutorial, modes, the Act I campaign with
  its Temple/Necropolis Mission 5 branch, and the finale.
  Only Act I is released, so the list will grow.
- **The Bard's Tale ARPG: Remastered and Resnarkled** as game
  #33: full list, 51 achievements / 1,000G, in five sections
  (Chapters I-IV, V-VIII, IX-XIII, collectibles, difficulty).
  One Olde School playthrough stacks all three difficulty
  achievements; the missable deadlines (pub drinks, area
  closures, the Chapter XII raft, the final ending choice) are
  flagged on the cards, with counters for chickens, cows,
  tokens, and the 20,000 silver donation.
- **The Grinch 2: Saving Christmas** as game #34: full list,
  23 achievements / 1,000G, in three sections (tutorial and
  Cave, Crumpit and gadgets, Who-wood/Who-ville/hub). Nothing
  missable; counters for the 23 unique ornaments, 5,000
  decorations, and buried treasures, sub-steps for the three
  gadgets.
- Library now 35 games · 1,440 achievements · 42,045G.
- Grinch 2 header art from the Xbox store page (SuperHeroArt,
  CDN-resized to 850x478, credited to Outright Games Ltd.),
  since SteamGridDB and RAWG have no entry for the title yet;
  the generator's art-host allowlist now includes Microsoft's
  store image CDN.

## 2026-12-25: Minecraft Dungeons completed to the full list

### Added

- **Minecraft Dungeons is no longer partial:** the 70
  achievements past Jungle Awakens and Creeping Winter are in,
  taking the tracker from 34 / 1,250G to the full Xbox list at
  **104 / 3,000G**. Eight new sections in release order:
  Howling Peaks (10 / 250G), Flames of the Nether (4 / 90G),
  Ancient Hunts (6 / 160G), Hidden Depths (10 / 250G), Echoing
  Void (10 / 250G), Cloudy Climb (10 / 220G), Luminous Night
  (10 / 280G), and Fauna Faire (10 / 250G), with counters on
  the cumulative grinds and sub-steps on the checklists
  (Homecoming, Back to Back, Locally Sourced, Trial by Fire).
  Existing achievement ids and the storage key are unchanged,
  so saved progress carries over. Library now 32 games ·
  1,344 achievements · 39,045G.

## 2026-12-24: Game #32: Batman: The Enemy Within

### Added

- **Batman: The Enemy Within** (30 / 1,000G): all five
  Telltale episodes, one section per episode (The Enigma,
  The Pact, Fractured Mask, What Ails You, Same Stitch),
  six chapter achievements each (20G per chapter, 100G on
  each finale). Story-only list: choices, QTE outcomes, and
  Episode 5's two finales do not change the Gamerscore, so
  one playthrough earns the full 1,000G and nothing is
  missable. Library now 32 games · 1,274 achievements ·
  37,295G.

## 2026-12-11 — Header art on game pages

### Added

- Each game page now shows its SteamGridDB header art left of
  the title (160×90, 112×63 on phones), title/tagline stacked
  to its right, with a visible "Art by … via SteamGridDB"
  caption. Same lazy/async thumbnail as the hub; games
  without art render as before.

## 2026-12-11 — README screenshots

### Changed

- Screenshots recaptured from the real local app at 31 games
  and laid out dark/light side by side, desktop and mobile,
  matching the other projects: hub, tracker (three
  achievements ticked), and phone tracker in both themes.

## 2026-12-11 — Hub scroll performance

### Fixed

- **Animated hero originals replaced** — Genshin Impact's
  header art was a 47.8 MB animated WebP and Relic Hunters
  Legend's 6.3 MB (animated heroes have no generated
  thumbnail, so the full file was hotlinked); scrolling the
  hub held while they decoded/animated. Both now use static
  hero thumbnails (~100 KB). The generator rejects
  `header_art` URLs pointing at hero originals, the weekly
  checker caps art at 512 KB and retries connection failures
  (CDN intermittently closes rapid HEADs), thumbs decode
  async, and hub items use `content-visibility: auto`.

## 2026-12-11 — Games #21–31: December batch

### Added

- **Eleven games** from Justin's TrueAchievements list, full
  Xbox lists incl. DLC/update packs where they carry
  Gamerscore: Brews & Bastards (15 / 1,000G), Lost Records:
  Bloom & Rage (49 / 1,740G incl. Tape 2), Symphonia
  (22 / 1,000G), FINAL FANTASY Pixel Remaster (23 / 1,000G),
  Nickelodeon All-Star Brawl 2 (28 / 1,000G, no online
  required), House Flipper (81 / 2,345G; HGTV/Apocalypse have
  no Xbox achievements), Legend of Mana (29 / 1,000G,
  8 missables flagged), Monster Sanctuary (41 / 1,200G incl.
  Forgotten World), Visions of Mana (45 / 1,000G), Trials of
  Mana (44 / 1,000G, three NG+ routes), For The King II
  (144 / 2,495G incl. eight update packs, Dec 2026 snapshot).
  SteamGridDB header art for all eleven. Library now 31 games ·
  1,244 achievements · 36,295G.

## 2026-12-11 — Game #20: A Game About Digging A Hole

### Added

- **A Game About Digging A Hole** — full Xbox list: all 10
  achievements / 1,000G. Route in three sections: first run to
  unlock Achievement Mode (progress pops retroactively), the
  counter/secret run (stones, wasted ores, crate keys, shovel,
  dynamite, rainbow ores, $20,000, 4-second fall), then the
  sub-30-minute speedrun. SteamGridDB header art included.
  Library now 20 games · 723 achievements · 21,515G.

## 2026-12-11 — Game #19: Clone Drone in the Danger Zone

### Added

- **Clone Drone in the Danger Zone** — full Xbox list: all 70
  achievements / 1,450G, base game 54 / 1,000G plus seven free
  update packs (Zombie, Ally, Spider-tron, Enemy Zombies, Ride
  or Die, Team Battles!, 10th Anniversary) worth 16 / 450G.
  Route order in seven sections: Insane story chapters and
  secrets, solo challenges, Endless tiers and weapon masters
  (counters on the kill grinds), co-op challenges, Last Bot
  Standing, update-pack challenges, Team Battles. SteamGridDB
  header art included. Library now 19 games · 713 achievements ·
  20,515G.

## 2026-12-11 — UI and repo refresh: theme picker, accordion guides

### Changed

- **Theme picker** — the binary light/dark toggle is now the
  standard Light / Dark / Auto picker: one icon button in the top
  bar (sun / moon / half-circle, no visible text) opening a
  labelled dropdown with the active mode highlighted and
  checkmarked, full keyboard support, Auto by default and
  following the system live. The stored `at-theme` value is the
  mode; an existing light/dark value reads as an explicit pick.
  Head script and markup are shared fragments, so hub, game and
  How pages cannot drift.
- **Accordion guides** — sections render as an independent
  AdminLTE/Bootstrap accordion (no one-open-at-a-time rule), with
  progress and a completion check in each header, Expand all /
  Collapse all, and the first incomplete section open by default.
  Search, phase filters and "Incomplete only" open sections
  containing matches — results are no longer stranded behind a
  closed header — and clearing a filter restores the previously
  open sections. Phase pills open and scroll to their section;
  print expands everything. Section ids are now validated unique
  and URL-safe, since they become accordion element ids.
- **Workflows** — Pages is validate → build → deploy as three
  jobs (no same-job artifact upload/deploy), actions bumped
  (checkout/setup-python/setup-node v7, configure-pages v6,
  upload-pages-artifact/deploy-pages v5 as a pair), Node 24,
  ruff pinned, Dependabot grouped monthly for actions only, and
  `docs/workflows.md` documents every workflow and action with
  vendor, link and typical usage.
- Hub games list is now a per-game independent accordion (header:
  title, totals, saved progress, completion check; body: scope
  note + Open tracker). Started games open by default, search
  auto-opens matches and clearing restores the open set, sort
  reorders items, expand/collapse-all beside the sort control,
  print expands everything.
- Accordion card inset is .75rem on every side, top included
  (header padding and section gap to match), so expanded
  sections carry no wide buffer and the first card row does
  not sit flush against the accordion header.
- Hub headers carry SteamGridDB header-art thumbnails (112×63,
  lazy-loaded, author credited on the thumbnail; all 18 games —
  Barbie Horse Trails, Great God Grove and Pigeon Simulator have
  no SteamGridDB heroes, so they use SteamGridDB grid art instead,
  and the controller placeholder remains the no-art fallback). A
  weekly header-art workflow checks every hotlinked URL and opens
  one tracking issue if any die. Hub
  and guide accordion headers are strict grids (fixed thumb /
  title / meta columns) with a 1rem chevron sized to the meta
  text instead of Bootstrap's 1.25rem.
- Accordion cards below the first keep their top border
  (Bootstrap's joined accordion zeroes it; these are separate
  cards), and scrollbars are styled site-wide — thin themed
  thumb, transparent track, stable gutter — from the shared
  shell stylesheet, not just the sidebar.
- Theme picker menu options get explicit padding and an active
  highlight (AdminLTE navbar rules zero both on dropdown items,
  which clipped the icons at the menu edge).
- README badges, recaptured screenshots, and How-it-works text
  for the picker and accordion. Sidebar gets a thin themed
  scrollbar with a stable gutter.

## 2026-12-11 — Game #18: Genshin Impact

### Added

- **Genshin Impact** — full Xbox list as of December
  2026: all 57 achievements / 1,815G, base game plus
  the Series XI, Version Luna I, Version Luna VIII and
  Version 7.0 update packs. Route order by nation in
  nine sections: Mondstadt & Dragonspine, Liyue & the
  Spiral Abyss, ascension, Inazuma, Sumeru, Fontaine,
  Natlan, Nod-Krai, Snezhnaya. Counters track statue
  and offering levels, reputation, Abyss floors and
  ascension phases; checklists cover Second Blooming's
  eleven-day chain, Salsa's six easels and the six
  Graffiti-Marked Stones. Nothing missable, nothing
  event-locked; Unswerving is the only co-op
  achievement and only the host gets it. The list
  grows with new versions, so this is a snapshot.
  About 300–500 hours.

## 2026-12-11 — Game #17: FINAL FANTASY VII REMAKE INTERGRADE

### Added

- **FINAL FANTASY VII REMAKE INTERGRADE** — full game:
  all 63 achievements / 1,000G, with INTERmission's
  nine inside the core Xbox list. Route order in seven
  sections: a thorough first run (Chapters 1–9, then
  10–18), post-game prep, Hard mode and the simulator,
  the final dress/quest replays, INTERmission, and
  completion. Checklists carry the verified sets (31
  music discs, 26 quests, 9 dresses, 20 battle intel
  reports, 24 weapon abilities, 18 Hard chapters, 6
  Happy Turtle flyers). Nothing is permanently
  missable thanks to Chapter Select; Easy, Head Start
  and Streamlined Progression do not block
  achievements. About 50–60 hours.

## 2026-11-24 — README: sync setup moved aside, games list is a table

### Changed

- The Xbox sync setup section left the README: the full
  OpenXBL mapping guide now lives in `docs/xbox-sync.md`,
  and the README carries a one-line pointer to it. The
  guide itself is unchanged — the sync card is still
  built but dormant, with no game mapped yet.
- The "Current games" wall of text is now a table (game,
  achievements, Gamerscore, one-line scope note) with a
  totals row. The per-game route-note sources moved out
  of the README; they are declared in each game's JSON
  and shown on its page.

## 2026-11-24 — Game #16: Generation Zero

### Added

- **Generation Zero** — base game only: all 50
  achievements / 1,000G, in five sections: Story (the
  intro missions and the four named main missions),
  Machine kills, Weapons & feats, Exploration &
  collectibles, and Gear & characters. No
  TrueAchievements walkthrough exists; route notes
  paraphrase the Generation Zero platinum guide
  (messymoddingstore). Nothing is missable; the
  collectible sets carry verified totals (23
  blueprints, 21 gnomes, 22 mixtapes, 14 Dala
  horses). The 3 DLC packs (22 achievements /
  390G) are out of scope. About 40–50 hours.

## 2026-11-24 — Redirect stubs dropped

### Changed

- The redirect stubs at the old `/<slug>/` URLs are gone
  (Justin's call) — game pages live only at
  `games/<slug>/` now, and the old URLs 404. The root
  directory is clean: one `games/` directory, no
  per-game stub directories.

## 2026-11-24 — Game #15: Gabby's Dollhouse: Ready to Party

### Added

- **Gabby's Dollhouse: Ready to Party** — all 16
  achievements / 1,000G, in the walkthrough's roadmap
  order: Crafts Room first (crown, dance, hat, outfit),
  then Kitchen, Music Room, Bathroom, Bedroom, Fairy
  Garden, Playroom, and the party with Marty on the top
  floor. No missables, no counters, no steps, no media.
  Route notes paraphrase the TrueAchievements
  walkthrough draft (Enonymous1, 2026), cross-checked
  against TrueTrophies, Knoef, and ScorpioOfShadows.
  The draft's open checks (dance 3-star, hat-chest spot,
  Garden Guardian sequence, floor labels) are not
  asserted in the tracker.

## 2026-11-24 — Game pages moved under games/

### Changed

- Game pages now live at `games/<slug>/` instead of
  `<slug>/`, so the repo root holds one `games/`
  directory instead of a directory per game. The
  generator, hub, sidebar, and Pages workflow all
  point at the new URLs. The old `/<slug>/` URL stays
  as a generated redirect stub (canonical + meta
  refresh + instant JS replace) to `games/<slug>/`,
  so existing links keep working — the root still
  lists one tiny stub directory per game, each holding
  only that redirect. Dropping the stubs (and breaking
  the old URLs) is a one-line generator change if
  that is ever wanted.

## 2026-11-07 — Grove: Bloodletting steps + slideshow

### Fixed

- Bloodletting (Great God Grove #19) used to be a
  one-liner about the berry and the jam, skipping
  the whole cata-home route that gets you there.
  It now carries an eight-step checklist (the 3
  crows and the scarecrow, Saul's phrase, Budd,
  the 3 hide-and-seek students, the tree and the
  4 song lines in order, Cobigail and the Ol'
  Bloom phrase, the Bayker's jam, then shooting
  Saul at the sacrifice) and an eight-slide
  slideshow of the walkthrough shots in order.
  The crow shots come from the complete
  walkthrough Justin sent over; the other six
  were never in the saved file (lazy-loaded past
  where he'd scrolled), so they were fetched from
  TA's image server at display size through the
  local forwarder — all 820px, none with a
  full-size original, so they link to themselves.

## 2026-11-07 — Grove: COBIGAIL steps + slideshow

### Fixed

- COBIGAIL (Great God Grove #16) used to jump
  straight from the bakery rabbit to the
  bookshelf — the whole insult chain in between
  was missing. It now carries an eight-step
  checklist (Razzmatazz's dumb-burro insult,
  Goody and the lipstick, Capochin's heroic
  insult, the Bayker and the pumpkin, Razzmatazz
  again, Capochin's final insult, the pumpkin
  vines and the bookshelf, then meeting Cobigail)
  and an eight-slide slideshow of the walkthrough
  shots in order, replacing the single BOO image.
  The seven new shots come from the complete
  walkthrough Justin sent over; only the BOO shot
  has a full-size original, the rest link to
  themselves.

## 2026-11-06 — Grove: Da God Awards steps + slideshow

### Fixed

- Da God Awards (Great God Grove #14) used to jump
  straight from the ham to the bakery TV — the
  Milldread steps in between were missing. It now
  carries a five-step checklist (Rodney's
  "ROUGHFFF!!!", Pollina's school-door phrase,
  Saul and Goody, the Bayker and the edible
  lipstick, then the TV) and a six-slide slideshow
  of the walkthrough shots in order, replacing the
  single TV image. The five new shots come from
  the complete walkthrough Justin sent over; only
  the TV shot has a full-size original, the rest
  link to themselves.

## 2026-11-06 — Game #14: Total Chaos

### Added

- Total Chaos — all 37 achievements / 1,000G, the
  full game, no DLC. Six sections in chapter order
  (the nine chapters, the merciful run, the
  endings, combat, crafting, collectibles). Six
  missables: the five chapter variants (spare the
  Protector, spare the Forgotten Ones in Storm and
  Chaos, stay insane through Crossroads, spare the
  Tree Lurker) plus the good ending, each with a
  step checklist — the good-ending card carries the
  eight per-chapter mercies. The good ending and
  the full 45-journal set can't be done in one
  playthrough (a journal in Forgotten sits behind
  the Protector fight), so plan on two runs, with
  the journal run pairing well with Survivalist.
  No counters: every achievement is a one-time
  feat. No TA walkthrough exists (live-checked);
  route notes are paraphrased from the Twinfinite
  good-ending walkthrough (Serhii Patskan, Nov
  2025) and TA achievement solutions. Names and
  Gamerscore come from a saved copy of the TA
  achievements page Justin sent over — and the
  first naive parse was badly misaligned (secret
  achievements carry data-af on the <p> before
  data-bf, so it paired the wrong descriptions and
  missed 10 rows: 27 rows / 680G). The panel-by-
  panel parse gives the correct 37 / 1,000G.
  About 40–50 hours. Library totals now 14 games ·
  457 achievements · 14,250G.

## 2026-11-06 — Game #13: Firefighting Simulator: The Squad

### Added

- Firefighting Simulator: The Squad — all 30
  achievements / 1,000G, the full game, no DLC.
  Eight sections in walkthrough order: tutorials,
  the mission grind (Burning News, Explosive Hot
  Dogs, Inflaming of a Dumpster, Red-Hot Party!),
  multiplayer, victims, the five trucks, the
  ladder tools, then the water and driving grinds
  last. Shared counters per grind (missions
  1/5/10/50/100, multiplayer 1/10/30/50, victims
  1/10/100/200, water 1,000/10,000/100,000 litres,
  distance 50/100/1,000 km) and no missables.
  Co-op makes both grinds far faster: water is
  shared between human players (30 hours solo, 7.5
  with a full squad of four), and passengers earn
  driving kilometres too. Names, Gamerscore, and
  route notes come from saved copies of the TA
  achievements page and the single-page TA
  walkthrough Justin sent over. About 50–60 hours.

## 2026-11-06 — Game #12: Police Simulator: Patrol Officers

### Added

- Police Simulator: Patrol Officers — all 25
  achievements / 1,000G, the full game, no DLC.
  Seven sections in Steam-guide order: the five
  first shifts (North Point, Beaufort Landing,
  Chester, Historic Downtown, Alcombey), the Duty
  Star unlocks (first star at 150 XP, first patrol
  car at the 3rd star / 650 XP), then arrests,
  first aid, towing, photography, and the radar,
  with shared counters per system (towed 1/30/50,
  evidence 1/50/120, ambulances 1/20/30, DUI
  arrests 1/40, arrests 30/50, speeders 40/100)
  and no missables. The two "in a single shift"
  achievements carry no counter, since a running
  total cannot track a per-shift feat. No TA
  walkthrough exists; route notes are paraphrased
  from the Steam 100% Achievement Guide (Blahaj.exe,
  2026). Names and Gamerscore come from a saved
  copy of the TA achievements page Justin sent over
  — the .mhtml parse settled GS in one shot
  (data-bf holds the Gamerscore; data-af is the TA
  score, not GS). About 12–15 hours. Library totals
  now 12 games · 390 achievements · 12,250G.

## 2026-11-06 — Counters stop at their card's max, with a yes/no gate

### Changed

- The theme toggle is an icon-only button now
  (moon in light mode, sun in dark mode, with a
  matching aria-label), like the icon-only sidebar
  toggle and note buttons — no more "Theme" text.
- The sidebar Games list is grouped under A–Z
  letter headers (titles starting with a digit go
  under '#'), sorted by title, so the list stays
  scannable as it grows. The top bar is frozen
  instead of the Gamerscore
  progress card: the navbar sticks to the top while
  scrolling (sidebar toggle always reachable), and
  it carries the compact progress — the text was
  already up there, and a thin bar along its bottom
  edge now mirrors the card's bar. The big progress
  card scrolls away with the rest of the page. A
  unit test pins the sticky header, the navbar bar,
  and the card no longer being sticky. The Home and
  How pages freeze the same way (same rule, no
  progress bar there) — otherwise the sidebar
  toggle scrolled out of reach on those pages too.

### Fixed

- Great God Grove, Godwhisperer: the route used to
  say only "deliver Razzmatazz's line" with no route
  to Razzmatazz or which phrase to use. It now lists
  the four necessary steps as a checklist — shoot
  Razzmatazz (just up from the TVs) with "I miss
  what my eloquent KING had to say!", take "With
  the power of communication, I can bring the gods
  together!" from the conversation, shoot Miss
  Mitternacht with it, and answer "yes" — with the
  Razzmatazz walkthrough shot on the card. Caught
  from a reader's walkthrough screenshot.
- Great God Grove, Da Rift an' You: the five
  walkthrough shots are a slideshow now, not five
  stacked figures — one slide at a time with
  Previous/Next and "N of 5", like INSPEKTA's, so
  the card stops taking up so much vertical space.
  The third wood location (by the van) is in as
  slide 4, completing the set.
- Great God Grove, Da Rift an' You: the route used to
  say only "across the repaired bridge" with no route
  to repairing it. It now lists the five necessary
  steps as a checklist — Marsha's phrase, shooting
  Miss Mitternacht for the next phrase, the 3 pieces
  of wood from the river, opening the bridge with
  Lumber Jacqueline, then the front TV (fast-forward
  works, it pops on exit). Caught from a reader's
  walkthrough screenshot.
- Ticking an achievement now fills its
  sub-requirements, and unchecking clears them:
  every step is checked/unchecked, and each
  counter is raised to at least its target on
  tick, or dropped on untick to the highest
  target still needed by a ticked sibling sharing
  the counter (or 0). Ticking never lowers a
  counter that already sits above the target,
  and unticking never raises one. The How page
  demo cards share the behaviour. Programmatic
  fills never trip the max gate, and Xbox sync
  is untouched — it sets achievements directly,
  so its counters stay manual as designed.
- The Home page has a sort control beside search:
  Name, Completion (highest first), Achievements
  (most first), Started (games with progress first,
  most complete first). Ties always fall back to
  name, and the choice is remembered across visits
  (`at-hub-sort`). Completion and Started read the
  saved progress, so they are computed in the
  browser; the cards carry the static values as
  data attributes.
- The How page's "How the site is built" card now
  shows an example of the format: one real
  achievement as JSON (Scrappy Scout), inside a
  collapsed "Show an example" details element at
  the bottom of the page, with a link to
  `data/schema.json`. The example is generated
  from the Minecraft Dungeons data at build time,
  never pasted, so it can never drift from what
  the pages render; a unit test pins it.

### Fixed

- Counter steppers no longer run past the card's
  own target (Scrappy Scout's level counter ran
  past 10, and the same applied to every counter).
  Pushing past the target pops "Max reached —
  <name> needs <target>. No need to add more.
  Add anyway?": No leaves the value where it was,
  Yes lets that card keep counting for the visit.
  Saying Yes once unlocks that card until reload
  (the override is in-memory only, never saved),
  so counting on toward a sibling achievement
  with a higher target doesn't nag on every tap.
  Typed values are gated the same way on
  blur/Enter, and declining reverts to the value
  the field had before the edit — not to the
  target, since the shared count may already sit
  above it from a sibling card. The How page
  demo counters share the guard. A unit test
  pins the guard text in both templates.

## 2026-11-05 — Game #11: Moonlighter

### Added

- Moonlighter — all 57 achievements / 1,000G, the
  full game across five sections: Golem (trees,
  shop pricing, first shop upgrade, Golem King +
  perfect), Forest (second shop upgrade, Saver+/++,
  Carnivorous Mutae + perfect), Desert (Greedy,
  Banker, Luxury, Naja + perfect — the hardest),
  Tech & Finale (all five weapon trees as step
  checklists, Weapon Master, Emporium, Town Board,
  Notebook, decorations, Janitor, 10,000 kills,
  Energy Flux + perfect, final boss, under-40-deaths),
  and New Game+ (sub-10-hour speedrun, 100%). No
  DLC — Between Dimensions is out of scope, stated
  on the page. Gamerscore values come from
  GamesXtreme, cross-checked against
  mygamerprofile and verified by arithmetic
  (45×12 + 7×30 + 3×60 + 26 + 44 = 1,000); route
  notes are paraphrased from the TrueAchievements
  walkthrough by N18p73pwn3r (linked in the page
  sources). 7 missable flags: the four perfect
  boss kills, Janitor, Careful Merchant, and Gotta
  Go fast! — bosses are once per playthrough, so
  a missed perfect or broom finish waits for New
  Game+. About 25–30 hours. Library totals now 11
  games · 365 achievements · 11,250G.

## 2026-11-05 — Fix: Irresponsible babysitter order on Great God Grove

### Fixed

- Irresponsible babysitter moves from Chapter 4
  (#32) to Chapter 1, right after Shaboingboings
  and before H-h-h-historian (now #5). The
  walkthrough puts the beach-ball feed immediately
  after the bridge BizzyBoy and before the
  historian, and Justin confirmed it in-game —
  the Chapter 4 placement was a bad judgment
  call. Chapter subtitles updated (Ch 1: 11,
  Ch 4: 10); totals unchanged.

## 2026-11-04 — Shaboingboings full-size image

### Added

- The 1920×1080 original for the Shaboingboings
  shot, downloaded by Justin (the direct link
  returns 403 from this build box), is now vendored
  under `walkthrough/full/`, so the card has its
  "Open larger version" link like the other Grove
  shots. That closes the one exception noted in the
  fix entry below.

## 2026-11-04 — Fix: Shaboingboings image on Great God Grove

### Fixed

- Shaboingboings (#4) was missing its walkthrough shot:
  it now carries the BizzyBoy-on-the-bridge image with
  the snack-break phrase, captioned and credited like
  the other Grove shots. This one has no larger-version
  link: the 820w display version loads fine, but its
  1920×1080 original returns 403 from
  TrueAchievements, so the `full` field is omitted
  rather than linked to a dead URL. Grove now has 16
  media entries on 16 cards.
- Viewer fix found while verifying that card: the
  viewer binds `.ach-media a`, so an image with no
  `full` rendered as a bare `<img>` and never opened
  in the viewer. Images without `full` now link to
  their own display src (title "Open image"), in both
  media blocks and slideshow slides, so every shot
  opens in the viewer.

## 2026-11-04 — Game #10: Dragon Ball Xenoverse 2

### Added

- Dragon Ball Xenoverse 2 — 50 achievements /
  1,000G, the base game only, across six sections:
  Story (12 sagas from Raditz's Attack through
  Unknown History, plus the 70G ending sequence),
  Class tests (Easy/Kai/Super), Parallel Quests &
  Expert Missions (50% and full PQ completion, 7
  and all Expert Missions, all Challenge Quests),
  Online (first battle, 7 online wins, 7 endless
  wins), Conton City (26: Shenron and the four
  character wishes, all stages, Majin born/change,
  Frieza Force ranks, QQ Bang, Awoken Skills, half
  of skills/equipment/nicknames, Krillin and Yamcha
  training, level 80, all instructors' lessons),
  and Completion (the 0G Bye Bye, Xenoverse).
  The 11 DLC achievements (300G) are out of scope,
  stated on the page. No TrueAchievements
  walkthrough exists (it needs a new owner);
  Gamerscore values come from GamesXtreme and
  route notes from the GameFAQs trophy guide (both
  linked in the page sources), and the 1,000G total
  was verified by arithmetic against the confirmed
  values. About 60–80 hours. Library totals now 10
  games · 308 achievements · 10,250G.

## 2026-11-04 — Game #9: Wreckfest (Windows)

### Added

- Wreckfest (Windows) — all 20 achievements /
  1,000G, the full game across four sections:
  Career (first win, 5 championships in order, all
  career challenges), Ranks & garage (ranks 10/25/50
  on a shared counter, 10/20 vehicles on a shared
  counter, 50,000 credits), Wrecking & stunts
  (100 wrecks, 100 times wrecked, 50 School Bus
  wrecks, 5 minutes airborne, 1 hour in the Lawn
  Mower, 210 km/h in the Rocket), and Multiplayer
  (20 event wins, private-lobby boostable; AI wins
  don't count). No TrueAchievements walkthrough
  exists; Gamerscore values come from the CheatCC
  table and route notes from the Knoef/Fuzionbyte
  guides (all linked in the page sources). About
  15–20 hours. Library totals now 9 games · 258
  achievements · 9,250G.

## 2026-11-04 — Game #8: Relic Hunters Legend

### Added

- Relic Hunters Legend — all 18 achievements /
  1,000G, the full game in story order across two
  sections: 13 chapters and adventures (first story
  mission through Act 3) plus 5 progression
  achievements (new Hunter, levels 6 and 30 on one
  shared Hunter-level counter, first Relic, first
  Treasure Map). No TrueAchievements walkthrough
  exists, so chapter order follows a completed
  playthrough's unlock sequence and Gamerscore
  values come from that playthrough's profile page
  (both linked in the page sources). About 40–50
  hours. Library totals now 8 games · 238
  achievements · 8,250G.

## 2026-11-04 — Game #7: GoldenEye 007

### Added

- GoldenEye 007 — all 55 achievements / 1,000G, the
  full game in walkthrough order across four
  sections: 20 story missions (18 story + Aztec and
  Egyptian bonus missions), 3 difficulty completions,
  21 cheat time trials (each with its mission,
  difficulty, and par time), and 11 multiplayer
  achievements with step checklists for the 11 maps,
  14 weapon sets, and 7 scenarios, plus counters for
  the 10 matches and 100 kills. No missables; about
  15–20 hours across 3 playthroughs plus the
  split-screen cleanup. Note: TrueAchievements
  blocked direct fetches while this game was being
  built, so the achievement list came from its cached
  pages and Gamerscore values were cross-checked
  against the Pure Xbox list (linked in the page
  sources). Library totals now 7 games · 220
  achievements · 7,250G.

## 2026-11-04 — Game #6: 1000xRESIST

### Added

- 1000xRESIST — all 32 achievements / 1,000G, the full
  game in story order across five sections: prologue
  and Chapter 1, Chapters 2–4 with the Orchard
  landmarks, Chapters 5–6, Chapters 7–X, and the
  endings. The seven talk-to-everyone achievements are
  flagged missable (they must be done before each
  section's confirmation interaction, and most
  characters can't be spoken to twice), the five
  Orchard landmarks carry navigation from the Level 1
  waterfall, and each ending carries its epilogue
  light combination. No TrueAchievements walkthrough
  exists, so route notes are paraphrased from the
  Steam 100% guide (linked in the page sources).
  Library totals now 6 games · 165 achievements ·
  6,250G.

## 2026-11-04 — Game #5: Winter Burrow

### Added

- Winter Burrow — all 32 achievements / 1,000G, the full
  game in walkthrough order (wolfnflowers on
  TrueAchievements) across five sections: the beginning
  (bed, armchair, stove, bridge, basement), following
  the owl (Gnarled Oaks, Shadow Pines, campfire, Aunty
  home), Aunty's recovery (first floor, Bufo, White
  Pillars, flint tools, Willow), rebuilding the burrow
  (burrow repair, Gnawtusk, Moss, the feast), then the
  furnishing cleanup. Thirteen counters cover the
  cumulative totals (wood, kills, yarn, clothing,
  recipes, furniture sets, woodworking). No missables;
  about 8–10 hours. Library totals now 5 games · 133
  achievements · 5,250G.

## 2026-11-04 — Game #4: Pigeon Simulator

### Added

- Pigeon Simulator — all 10 achievements / 1,000G, the full
  game in walkthrough order (MarkLaing07 on
  TrueAchievements): cheese the three tutorial gadgets
  first (Revealer 30, Stabilizer 20, Seal 10 — each with
  its own counter), then the first missions including
  the deliberate day-1 failure, then the grind to 50
  anomalies and all $27,860 of upgrades in one life
  (the four upgrade categories as steps). No missables;
  about 1–2 hours. Library totals now 4 games · 101
  achievements · 4,250G.

## 2026-11-04 — Even card headers, viewer side-tap

### Changed

- Card headers no longer stagger: long names shrink toward
  a floor (1.05rem down to 0.85rem) before they are allowed
  to wrap, and headers in the same visible row are then
  equalised to the row's tallest, so card bodies start on
  one line. Re-runs after every filter pass, on resize,
  when a section opens or closes, and once fonts arrive;
  the How demos get the same treatment, scoped to their
  grid.
- Viewer slideshow navigation is now centered under the
  caption as one group, instead of spread to the edges,
  and tapping the left or right side of the image steps
  it too (buttons underneath stay the discoverable
  control; the image gets a pointer cursor while a
  slideshow is open).

## 2026-11-04 — Credit on hover, viewer steps through slideshows

### Changed

- "Image: TrueAchievements" no longer sits as a permanent
  line under every card image: the credit is now a small
  overlay on the image itself, shown on hover (or keyboard
  focus) and never blocking the click. It stays in the
  viewer caption and in the failed-load placeholder, so
  attribution is not lost — and on touch screens, where
  there is no hover, the viewer is where the credit is
  seen.
- The image viewer gains Previous/Next for slideshow
  shots (with a "N of M" count and arrow-key support),
  hidden for standalone images. Viewer navigation drives
  the card's own slideshow buttons, so the card and the
  viewer never disagree about which slide is current.

## 2026-11-04 — Notes move to per-card icons, slideshow stops jumping

### Changed

- The bottom "My notes" section and its sidebar link are
  gone. Notes now live behind a note icon on every
  achievement card and one on the filter card for
  game-wide notes; tapping an icon opens a popup that
  saves as you type, and the icon swaps to a check while
  its note is set. Storage changed from one string to
  one object (`game` + one key per card id); old saves
  and exports holding a string migrate it to the game
  key on load, and Reset clears the object. The Xbox
  sync path still never touches notes.
- Slideshow cards no longer change height as you step
  through slides: slides now stack in one grid cell, so
  the card renders at the tallest slide's height from
  the start. Hidden slides are pulled out of tab order
  by the nav script, since they are visibility-hidden
  rather than gone.

### Added

- The How page demos gain the slideshow card type
  (INSPEKTA, live, sandboxed like the rest), including
  the image viewer for its slide images. Demo cards
  have their note buttons stripped: the How page has no
  notes popup for them to open.

## 2026-11-04 — Game #3: Barbie Horse Trails

### Added

- Barbie Horse Trails: all 15 achievements / 1,000G in
  story/roadmap order, one section, one counter (Horse
  Bond level, target 11, on Bonded). No missables, no
  steps, no media: no walkthrough screenshots were
  captured, and none were lifted from the guides.
- No TrueAchievements walkthrough exists for this game
  (checked: its walkthrough page carries no guide), so
  the route notes are paraphrased from two full guides
  instead: ScorpioOfShadows (roadmap order, mission
  names) and Knoef (packet bar, side-quest markers,
  bond level 11, checkered-flag races). Both are linked
  in the page sources alongside TA. Hub now lists 3
  games (91 achievements, 3,250G).

## 2026-11-04 — Slideshow guide cards (INSPEKTA first)

### Added

- Achievements gain an optional `slideshow`: an ordered
  step-by-step guide rendered one slide at a time with
  Previous/Next buttons (first slide shown, ends disable
  their button) and a "N of M" count. Slides reuse the media
  entry shape (src, optional full, caption, credit, alt) and
  slide images open in the same viewer as media images. The
  media validation was refactored into one shared entry
  check used by both lists.
- INSPEKTA is the first slideshow card (3 slides, both
  sizes cached like the other shots): grab the 'IT'S
  MEGAPON!' phrase from Vib by the net, show it to Capochin
  to get into the van, then meet Inspekta inside. The card's
  route note alone never said how to get into the van, which
  is exactly the gap a slideshow fills. Route-note text
  stays paraphrased; game phrases stay exact.

### Fixed

- The INSPEKTA slideshow first shipped starting at Vib,
  dropping the opening of the chain: it now starts with
  the Bug Wurth / Lumber Jacqueline lead-up (free Bug
  Wurth, deliver his letter, bring back the crush phrase
  to cross her bridge, past the BizzyBoys) for 5 slides
  total, with the annotated location shot cached at both
  sizes. A test guards the slideshow opening on that shot
  so it can't be dropped again.
- The slideshow then gained a 6th slide: the van sequence
  had ended at "work through the dialogue" without the
  collect-and-shoot-back beat — collecting the TOGETHA
  phrase, shooting it back at the deputy question instead
  of nodding, then the snack-break phrase and the
  automatic exit. The guard test now also checks the last
  slide carries that beat.

## 2026-11-04 — Walkthrough shots open in an on-page viewer

### Changed

- Tapping a walkthrough shot now opens its full-size version
  in a modal viewer on the same page (native `<dialog>`,
  captioned, closable by the close button, Escape, or tapping
  outside) instead of a new tab. The link itself is kept, so
  without scripts the shot still opens in a new tab. A test
  guards the dialog sitting before the page script that wires
  it up — the first placement put it after the script, where
  the wiring would have found nothing.

## 2026-11-04 — Icons removed, walkthrough shots open full-size

### Removed

- The 42 achievement icons from Grove cards (entries and the
  `assets/media/great-god-grove/icons/` files). They identified
  the cards but did not help with the guide; the walkthrough
  screenshots are the images that matter.

### Added

- Media entries gain an optional `full` field: the displayed
  image links to a larger version, opening in a new tab. All
  15 Grove walkthrough shots now link to their 1920×1080
  originals under `assets/media/great-god-grove/walkthrough/full/`
  (3MB total), so tapping a shot shows the full scene.

## 2026-11-04 — Inline walkthrough screenshots on Grove cards

### Added

- 13 inline screenshots from the TrueAchievements walkthrough,
  as 15 media entries on 15 Grove cards (the bakery and
  barracks TV-and-bunny shots each illustrate two cards: the
  video and the bunny). Each sits after the card's icon, with
  a caption naming what it shows and "Image:
  TrueAchievements" credit. Mapping rule, kept strict: only
  shots that directly show an achievement's trigger or
  location were attached (the entrance-gate bunny for him, the
  TVs for each video, the historian, the haircut, the sneeze,
  the Clicky Tower video, the HobbyHoo bunny, the click-clack
  editing, the prom dance, the final rift toss). The
  walkthrough's other ~90 inline shots are route aids for
  phrases and steps, or sequences whose achievement trigger
  could not be pinned down, so they were left out rather than
  guessed — the media mechanism supports adding more later.
  Shots are the 820w versions (674K total), cached in the
  repo under `assets/media/great-god-grove/walkthrough/`, so
  they load from the site itself like the icons. The icons
  from the previous commit stay: they identify the cards,
  these shots show how to get them.

## 2026-11-04 — Guide images on Grove cards, with credit and fallback

### Added

- Every Great God Grove card now shows its achievement icon
  under the route note, matched by exact achievement name +
  Gamerscore (all 42 verified, no guessing) and cached in the
  repo under `assets/media/great-god-grove/icons/` (64px, 168K
  total). Hotlinking was tried first and does not work:
  TrueAchievements serves an icon fine direct (HTTP 200) but
  blocks it embedded in another page (0 of 42 loaded in a real
  browser, all swapped to the placeholder). Each icon is
  credited ("Image: TrueAchievements") under the image, and
  the page's sources link the walkthrough itself. Images are
  lazy-loaded (`loading="lazy"`, so off-screen cards cost
  nothing until scrolled to) and served from the site itself,
  so they cache with the rest of the page.
- Media entries gain an optional `credit` field, rendered as an
  "Image: …" line. A guide image that fails to load (moved, or
  the host blocks loading it here) is swapped by page script for
  a dashed placeholder explaining why, instead of a
  broken-image icon.

## 2026-11-04 — Hub card spacing + CI ruff fix

### Fixed

- Home game cards touched side by side (measured gap 0px at
  1440px): the card itself was the grid column, and Bootstrap's
  horizontal gutter is column padding, which sits inside a
  card-as-column's border. Cards now sit inside their columns
  (`col-12 col-md-6` wrapper + inner `card h-100`), so the gutter
  separates them — measured 16px at 1440px and stacked. A test
  guards the nesting so the structure cannot regress silently.
- CI `ruff check tools/` failed with 3 E501 lines over 100 chars
  in `tools/generate.py` (media validation messages, image tag).
  Messages shortened, tag split; `ruff check tools/` is clean.

## 2026-11-04 — Missable pills and card media

### Added

- `missable: true` on an achievement renders a red Missable pill
  in the header (a choice or one-time window); the How page
  explains it. Great God Grove flags its two deputy answers, the
  only missables the walkthrough identifies (the cloud-save trick
  covers both in one run); Dungeons flags none.
- `media` on an achievement renders screenshots/clips under the
  route note: images as lazy `<img>`, clips as `<video>` for media
  files or a privacy-enhanced YouTube embed for YouTube URLs.
  Sources are `assets/` paths (files under `assets/media/<slug>/`)
  or `https://` URLs, enforced by the generator. No media ships
  yet — captures must be real, never mocked, so cards gain media
  as genuine screenshots/clips are added.

## 2026-11-04 — Microsoft export import removed, explained on How page

### Removed

- The "Import from a Microsoft export" card from every game page
  (fragment, template placeholder, and its parser/analysis script).
  The Xbox sync card and its shared preview/apply machinery are
  untouched, and progress Export/Import is a separate feature and
  stays.

### Added

- "We tried the Microsoft export" on the How it works page: the
  Privacy Dashboard archive was tried and holds app/service usage
  (which apps were opened and when, plus searches) — no achievement
  names, unlock dates, or Gamerscore — so there was nothing to match
  and the import would have reported "no achievement records found"
  for every game. The section names the working alternatives (Xbox
  sync on mapped games, ticking by hand) and says the import can
  return if Microsoft ever ships achievement records in the archive.

## 2026-11-04 — Great God Grove (game #2)

### Added

- `data/great-god-grove.json` + generated `great-god-grove/` page:
  all 42 achievements / 1,000G in walkthrough order across 5
  chapters (Grove Cove, Milldread, HobbyHoo, BuzzHuzz, the finale),
  with the hub now listing 2 games (76 achievements, 2,250G). No
  counters, sub-steps, or step cards — every achievement is a single
  card. Route notes are short paraphrases of the TrueAchievements
  walkthrough; a few miscellaneous pop points (the four rabbits as
  the him chain, the beach ball, the pig) are placed at the
  walkthrough moment that triggers them, and the page's order note
  says chapter-end pops may vary slightly.

## 2026-11-04 — Xbox sync setup documented

### Added

- README section documenting the OpenXBL activation steps (key,
  XUID, title ID via title history, per-title fetch, `map_xbox.py`,
  regenerate and commit) and the key-safety rule: the key never goes
  in the repo, because a key in a public repo is public permanently
  and OpenXBL keys carry no per-gamertag scope.

## 2026-11-04 — Privacy Dashboard import (live on every game page)

### Added

- An "Import from a Microsoft export" card on every game page, with
  step-by-step instructions for getting the file: sign in at
  account.microsoft.com/privacy, "Download your data" → "Create new
  archive" with the gaming/activity types ticked, download under
  "Archives" before it expires, extract the ZIP, and pick its JSON
  files (or the whole folder) here. Files are read with FileReader
  in the browser only; nothing is uploaded.
- Import analysis + mapping, before anything is ticked: the parser
  walks whatever JSON (or CSV) the user picks and collects
  achievement-like records — Microsoft documents no filename or
  field list, so it accepts Xbox-style shapes (`progressState`,
  `progression.timeUnlocked`, `titleAssociations`) and generic
  name/date/Gamerscore shapes, and reports files read, records
  found, and unreadable files. Matches are split into confident
  (the file attributes the record to this game — exact title or a
  known edition suffix, so "Minecraft Dungeons II" never counts),
  possible (no game shown — held back unless the user ticks the
  box), ambiguous (one name, several tracker cards — never
  applied), unmatched records for this game (likely later DLC),
  other-game records (never applied even when a name matches), and
  tracker achievements not found in the export. Confirm then ticks
  through the same shared preview/apply path as Xbox sync: newly
  unlocked achievements and their sub-steps only, never unticks,
  never touches notes or counters.
- The Xbox sync preview/apply code is now shared machinery used by
  both import cards (same plan, preview, and Confirm path); the
  sync browser test was re-run after the refactor and still passes.

## 2026-11-04 — Xbox sync support (built, dormant until a game is mapped)

### Added

- A per-game "Sync from Xbox" card and script, rendered only for
  games whose JSON carries `xbox_title_id` and an `xbox_id` per
  achievement. The user pastes their own OpenXBL key (browser only,
  under a separate `at-xbox` key that Export never writes); sync
  fetches via OpenXBL, shows a preview, and applies only on Confirm.
  It ticks newly unlocked achievements and their sub-steps, and
  never unticks, never touches notes or counters. A paste-JSON
  fallback covers browsers where the direct fetch is blocked.
- `tools/map_xbox.py`: fills `xbox_title_id` + all `xbox_id`
  values in a game JSON from a saved OpenXBL per-title response,
  matched by name at build time (exact, then punctuation-insensitive,
  Gamerscore as tiebreak), refusing to write on any unmatched or
  ambiguous achievement. The runtime sync still matches by Xbox id
  only. The generator now rejects partial or duplicate Xbox
  mappings, and the sync card's config travels as data attributes
  (a JSON `<script>` block would fail `check_js.py`).

### Not yet live

- No game JSON carries a mapping yet, so no page shows the sync
  card today. Activation for Dungeons is: fetch the OpenXBL
  per-title response with your own key, run
  `python3 tools/map_xbox.py --title-id <id> response.json`,
  review the diff, regenerate, and commit. The title id and the 34
  Xbox ids are still unfilled and are never guessed.

## 2026-11-04 — Live demo cards on the How page

### Added

- The How page now has a "The cards, up close" section with four
  live demo cards, rendered from the real Minecraft Dungeons data
  through the same fragments as the tracker: a simple achievement
  (Happy Camper), a multi-step achievement (High and Dry), a
  counter achievement (Wooden Sword), and a step card (Creepy
  Crypt), each with a caption saying what to try. They toggle,
  tick and count exactly like the real cards, but the demo script
  is sandboxed — it never touches localStorage, so trying them
  cannot change saved progress, and reloading resets them.

### Changed

- The tracker card styling moved out of the game template into
  `assets/css/tracker-cards.css`, loaded by both the game pages
  and the How page, so the demos cannot drift from the real
  cards. Card fragments are now bare articles; the grid-column
  wrapper is added by the generator, which lets the demos supply
  their own caption + column wrapper. Game pages look identical;
  their HTML is simply smaller because the card CSS now loads as
  a file instead of sitting inline.
- `check_js.py` no longer special-cases the How page: it now has
  its own inline script (the demo handler), so a template edit
  that deleted it would fail the check like any other page.

## 2026-11-03 — Centered step cards, step progress bars

### Changed

- Secrets & runes step cards now center their header title and
  description text. The step pills themselves stay left-aligned so
  the checklist still reads normally.

### Added

- Achievements with two or more sub-step checkboxes now show a
  progress bar right under the card header, like the counter bars:
  it fills as sub-steps are ticked (High and Dry: 0% → 33% → 67% →
  100%, auto-ticking the achievement at 100%) and survives reload.
  Single-step achievements get no bar — it would just mirror the
  achievement's own tick — and step cards get none either, since
  their steps carry no parent to count against.

## 2026-11-03 — Left sidebar, How page

### Changed

- The top nav is gone: navigation is now a collapsible left sidebar
  (AdminLTE `layout-fixed sidebar-expand-lg`). It holds the
  "Achievement Trackers" brand, Home, a Games header with the games
  listed flat underneath it — no dropdown while the list is short —
  and Notes on game pages. The hamburger in the top bar collapses
  the sidebar, and that state persists across pages on its own
  localStorage key (`at-sidebar`), restored before AdminLTE's own
  init so the drawer does not flash open on navigation. On phones
  the sidebar is a drawer over the content, as before with the
  collapsed top nav.
- "How it works" is its own page (`how-it-works/`), linked from the
  bottom of the sidebar and from the hub welcome text, instead of a
  card on the hub. It covers what a tracker is, ticking, sub-steps,
  counters, search and filters, where progress lives, and how the
  site is built.

### Fixed

- The Gamerscore progress card's sticky pin broke in the sidebar
  layout: AdminLTE's `layout-fixed` sets `.app-main` to
  `overflow:auto`, which made it the sticky element's scrolling
  ancestor even though it never scrolls itself. The tracker
  template now restores `overflow:visible` at the same specificity
  (the first attempt, at lower specificity, was verified not to
  take effect), and the bar pins to the top again.

## 2026-11-03 — Full-width headers, card gaps, steppers, header bars

### Fixed

- Achievement headers now fill the whole card: the card was also
  acting as its own grid column, so Bootstrap's column padding inset
  the tinted header by 9px on each side and left the card borders
  touching with no horizontal gap. Cards are now a column wrapper
  around an inner card, so headers run edge to edge (clipped to the
  card's rounded corners) and there is a 16px gap between cards.
  Filtering still hides the whole wrapper, so no empty column is
  left behind.

### Added

- Counter inputs now have -/+ stepper buttons on either side for
  easy tapping, clamped at 0 and synced across shared counters; the
  tiny native number spinner is hidden so it does not duplicate them.
- Each counter's progress bar now lives right under its card header
  (matched by group and target, so shared counters with different
  thresholds still show their own percentage), instead of under the
  input at the bottom of the card.

## 2026-11-03 — Slim sticky progress bar, colorized headers

### Changed

- Only the progress bar sticks now: the Gamerscore progress card was
  split in two, so the slim card holding the title, counts and bar
  pins to the top while scrolling, and search, filters and the
  Order/Scope text scroll away normally. This supersedes the previous
  whole-card sticky behaviour.
- Achievement card headers are now colorized: a moss-green tint with
  a green rule underneath, stronger when the achievement is done, so
  the header stands out against the plain card body in both themes.
- Header elements are vertically centered with each other: state
  box, number, title and Gamerscore pill share one middle line.

## 2026-11-03 — Clickable card headers, sticky progress card

### Changed

- Each achievement card's header is now the toggle itself: a button
  holding the number, name and Gamerscore pill, with its state in
  `aria-pressed` and a small state box as the visual indicator. The
  small checkbox is gone; clicking anywhere in the header toggles.
  Save, export, import, step auto-tick and the "Incomplete only"
  filter all use the same id / Gamerscore contract as before, so
  existing saved progress carries over unchanged.
- The Gamerscore progress card is now sticky: it pins to the top of
  the viewport while scrolling (the navbar scrolls away first), so
  search, filters and the progress bar stay reachable, and it now
  has a full 1rem gap before the first section.

## 2026-11-03 — Review fixes

### Added

- `tools/test_generate.py`: stdlib-only unit tests for validation and
  rendering, run in CI.
- `data/schema.json`: human-readable JSON Schema for game data.
- `tools/config.py`: single source for the repo URL, shell versions
  and the vendor file list.
- `tools/fragments/`: card markup (achievement, step card, counter)
  moved out of Python f-strings into HTML fragments.
- `assets/js/theme-toggle.js`: shared theme toggle script, replacing
  identical inline copies in both templates.
- `assets/favicon.svg`, Open Graph tags, and a Dependabot config for
  GitHub Actions.
- Reusable `.github/workflows/check.yml`, called by both CI and Pages.

### Changed

- Hub and game pages are now deployed from a staged `_site/`
  directory (site files only) instead of the whole repo root.
- Game sections carry their own `filter_label` in the JSON; the
  code map in the generator is now only a fallback.
- README rewritten (Description, Prerequisites, Installation, Local
  Development, Deployment) with screenshots and an architecture
  diagram.

### Fixed

- Section titles are now HTML-escaped in rendered pages.
- The validator now fails cleanly (one-line error) on malformed
  shapes instead of raising KeyError/AttributeError.
- `gs` and counter targets now reject JSON `true` (bool is an int
  subclass in Python).
- Achievement checkboxes and counter inputs now have accessible
  names (`aria-label`).
- `check_js.py` no longer leaks temp files, now times out subprocess
  calls, and fails (instead of warning) on a page with no scripts.

## 2026-11-03 — Hub tidy

- "Adding a game?" contributor blurb removed from the landing page.
- Hub capped to the same 1100px column as game pages, card headers
  integrated, uniform 1rem gaps.
- Footer replaced with generator-rendered library totals plus a
  disclaimer and a source link.

## 2026-11-02 — v2-style tracker cards

- Game pages restyled inside the AdminLTE shell: contained column,
  integrated card headers, gold outline Gamerscore pill, moss-green
  accents, gradient progress bar, readable phase pills.
- Stale "self-contained" wording fixed in the hub and the generator.

## 2026-11-02 — Initial hub

- Pages hub with Minecraft Dungeons as game #1 (34 achievements,
  1,250G), AdminLTE shell vendored, MIT licence, CI + Pages
  workflows.
