# AGENTS.md

Interactive Xbox achievement trackers as a static GitHub Pages
site. `data/<slug>.json` is the source of truth; a stdlib-only
Python generator renders every page, and the generated HTML is
committed. Progress lives in the visitor's localStorage only.

## Commands

- Preview: `python3 -m http.server 8000` (hub at `/`, games at
  `/games/<slug>/`)
- Regenerate: `python3 tools/generate.py` (required after any
  data or template edit; `--check` verifies outputs are current)
- Unit tests: `python3 -m unittest discover -s tools`
- Lint: `ruff check --no-cache tools/` (pinned 0.17.6 in CI)
- JS check: `python3 tools/check_js.py` (needs Node)
- End-to-end: `npm ci && npx playwright install chromium`, then
  `npx playwright test` (desktop and mobile projects)
- Header art: `python3 tools/check_header_art.py`
- MCP server: `python3 tools/mcp_server.py` (stdio, no deps)

Done means: unit tests, ruff, `generate.py --check`,
`check_js.py`, and Playwright all pass and are reported with
real numbers. Never claim a gate passed without running it.

## Boundaries

Always:
- Edit data JSON or templates, then regenerate. Generated pages
  (`index.html`, `games/*/index.html`, `how-it-works/`) are
  outputs, never hand-edited.
- Preserve existing achievement ids, card order, and each game's
  `storage_key` when extending a guide; saved browser progress
  must carry over. New sections append.
- Route notes are original paraphrases with sources linked on
  the page. Never copy guide text or media from another author.
- Header art is a static thumbnail with a matched author credit
  (SteamGridDB hero_thumb, RAWG, or Xbox store CDN resized);
  never another game's art, never an animated or full-size
  original. The checker caps art at 512 KB.
- Keep README totals, the games table, and CHANGELOG in step
  with the data; guard tests pin each game's shape.

Ask first:
- Adding a dependency (Python tools stay stdlib-only; Playwright
  is the one npm devDependency), schema changes to the data
  format, anything that sends visitor data off the device.

Never:
- Weaken guard tests, the coverage floor, or validation rules to
  go green.
- Commit real Xbox credentials, keys, or exported progress.
- Break the no-backend rule: no analytics, no uploads, no
  third-party runtime requests beyond hotlinked header art.

## Further context

- `README.md` — architecture, decisions, adding a game, content
  rules. Keep it truthful when behavior changes.
- `docs/workflows.md` — read before touching `.github/workflows/`;
  validate/build/deploy stay separate jobs.
- `docs/xbox-sync.md` — read before touching Xbox sync; it is
  built but dormant, with no game mapped.
- `CHANGELOG.md` — dated entries; the git log is the release
  history.
