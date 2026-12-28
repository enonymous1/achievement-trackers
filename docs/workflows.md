# GitHub Actions workflows

Four workflows, one shared check. Dependabot watches the action
versions and the one npm devDependency (Playwright, grouped,
monthly — see `.github/dependabot.yml`); there is no pip
ecosystem to watch because the Python tools are stdlib-only.
Ruff and coverage are pinned in `check.yml` instead, so a tool
release cannot turn CI red on an unrelated change.

## Workflows

| Workflow | Trigger | What it does |
| --- | --- | --- |
| [CI](../.github/workflows/ci.yml) | Push / pull request to `main`, manual | Calls the shared check workflow. |
| [Check](../.github/workflows/check.yml) | Reusable (`workflow_call`) | Two jobs: unit tests with a coverage floor, ruff, `generate.py --check`, `check_js.py`; and Playwright end-to-end tests at desktop and mobile widths. Called by CI and by Pages' validate job, so the two can never drift. |
| [Pages](../.github/workflows/pages.yml) | Push to `main`, manual | Validate → build → deploy as three separate jobs. Build stages only site files into `_site/` and uploads the Pages artifact; deploy publishes it. |
| [Header art check](../.github/workflows/header-art.yml) | Weekly (Mon 14:23 UTC), manual | HEAD/GET every `header_art` URL in `data/*.json` (`tools/check_header_art.py`); on failure opens or reuses one tracking issue with the report. Never edits data — replacement art is a human pick. |

Validate, build and deploy are separate jobs on purpose: uploading
the Pages artifact and deploying it from the same job can hit
GitHub's "Found 0 artifact(s)" visibility transient, and
re-running a failed deploy job never uploads a second artifact
(which would trip the "multiple artifacts" failure instead).
The build job holds no Pages write permission; only the deploy
job gets `pages: write` + `id-token: write`, and it runs no
project code.

## Actions used

All actions are first-party GitHub actions, pinned to a major
version tag. `upload-pages-artifact` and `deploy-pages` move
together — bump them as a pair.

| Action | Vendor | Where to find it | Typical usage |
| --- | --- | --- | --- |
| `actions/checkout@v7` | GitHub | [github.com/actions/checkout](https://github.com/actions/checkout) | Check out the repository onto the runner. Used by the check, Pages build and header-art jobs. |
| `actions/setup-python@v7` | GitHub | [github.com/actions/setup-python](https://github.com/actions/setup-python) | Install a Python version (3.12 here) for the generator, tests and header-art check. |
| `actions/setup-node@v7` | GitHub | [github.com/actions/setup-node](https://github.com/actions/setup-node) | Install Node.js (24 here) so `check_js.py` can `node --check` the page scripts, and to run Playwright. |
| `actions/upload-artifact@v7` | GitHub | [github.com/actions/upload-artifact](https://github.com/actions/upload-artifact) | Keep Playwright traces for 7 days when an end-to-end test fails. |
| `actions/configure-pages@v6` | GitHub | [github.com/actions/configure-pages](https://github.com/actions/configure-pages) | Read the repo's Pages configuration before building the site artifact. |
| `actions/upload-pages-artifact@v5` | GitHub | [github.com/actions/upload-pages-artifact](https://github.com/actions/upload-pages-artifact) | Package `_site/` as the `github-pages` artifact the deploy job publishes. |
| `actions/deploy-pages@v5` | GitHub | [github.com/actions/deploy-pages](https://github.com/actions/deploy-pages) | Publish the uploaded artifact to GitHub Pages; outputs the live `page_url`. |
