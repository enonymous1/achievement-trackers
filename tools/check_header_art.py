#!/usr/bin/env python3
"""Check every header_art URL in data/*.json still loads.

Header art is hotlinked (SteamGridDB / RAWG / Xbox store CDNs),
so it can rot
without any change here. The header-art workflow runs this weekly
and opens one tracking issue when something dies; it never edits
data itself — picking replacement art is a human call.

Exit 0 when every URL answers 200 with an image content type,
1 otherwise (each failure printed as slug, URL, reason).
"""

import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
USER_AGENT = "achievement-trackers header-art check"


def collect(data_dir=DATA_DIR):
    """(slug, src) for every game that carries header_art."""
    found = []
    for path in sorted(Path(data_dir).glob("*.json")):
        if path.name == "schema.json":
            continue
        game = json.loads(path.read_text())
        art = game.get("header_art")
        if art and art.get("src"):
            found.append((game.get("slug", path.stem), art["src"]))
    return found


def check_url(url, timeout=20, attempts=3):
    """None when the URL serves an image, else a short reason.

    Connection-level failures retry: the CDN intermittently
    closes rapid HEAD requests, and a false alarm would open a
    tracking issue for art that is fine.
    """
    reason = "unreachable"
    for attempt in range(attempts):
        if attempt:
            time.sleep(2 * attempt)
        reason = _check_once(url, timeout)
        if reason is None or reason.startswith(("HTTP", "image")):
            return reason
    return reason


def _check_once(url, timeout=20):
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(
            url, method=method, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as resp:
                content_type = resp.headers.get_content_type()
                if resp.status == 200 and content_type.startswith("image/"):
                    length = resp.headers.get("Content-Length")
                    if length and int(length) > 512 * 1024:
                        return (f"image too large: "
                                f"{int(length) // 1024} KB (cap 512 KB); "
                                "use a thumbnail, not an original")
                    return None
                return f"HTTP {resp.status}, content-type {content_type}"
        except urllib.error.HTTPError as error:
            if method == "HEAD" and error.code in (403, 405, 500):
                # Some CDNs refuse HEAD (Microsoft's store CDN
                # 500s HEAD on resized variants); retry as GET.
                continue
            return f"HTTP {error.code}"
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            return str(error)
    return "unreachable"


def main():
    entries = collect()
    failures = []
    for slug, url in entries:
        reason = check_url(url)
        status = "ok" if reason is None else f"FAIL ({reason})"
        print(f"{slug}: {status} {url}")
        if reason is not None:
            failures.append((slug, url, reason))
    print(f"{len(entries) - len(failures)}/{len(entries)} header art URLs alive")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
