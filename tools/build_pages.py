#!/usr/bin/env python3
"""Build the GitHub Pages HTML files from the Markdown spec sources.

The canonical texts are A2A_UPNP_DISCOVERY_EXTENSION.md (English) and
A2A_UPNP_DISCOVERY_EXTENSION.ja.md (Japanese), kept in Internet-Draft
plain-text style.  The extension URI
(https://awaku7.github.io/a2a-upnp-discovery/v1) must serve the
specification, so this script wraps the English text in a <pre> page
at v1/index.html, the Japanese text at v1/ja/index.html, and writes a
small landing page at index.html.  Re-run after editing the sources.
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PAGE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
</head>
<body>
<pre>{body}</pre>
</body>
</html>
"""

LANDING = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>A2A Extension: UPnP Discovery (v1)</title>
</head>
<body>
<h1>A2A Extension: UPnP Discovery (v1)</h1>
<p>Extension URI: <code>https://awaku7.github.io/a2a-upnp-discovery/v1</code></p>
<p>An A2A extension by which agents announce themselves, and clients
discover, verify, register, and subsequently use them, using UPnP
discovery (SSDP) on a local network.</p>
<ul>
<li><a href="v1/">Specification v1 (English)</a></li>
<li><a href="v1/ja/">Specification v1 (Japanese)</a></li>
</ul>
<p>Status: draft 0.3 (draft-ukawa-a2a-upnp-discovery-02), for
discussion. See the repository README for details.</p>
</body>
</html>
"""


def build(source: str, target: str, lang: str, title: str) -> None:
    text = (ROOT / source).read_text(encoding="utf-8")
    page = PAGE.format(lang=lang, title=title, body=html.escape(text))
    out = ROOT / target
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"wrote {target}")


def main() -> None:
    build(
        "A2A_UPNP_DISCOVERY_EXTENSION.md",
        "v1/index.html",
        "en",
        "A2A Extension: UPnP Discovery (v1)",
    )
    build(
        "A2A_UPNP_DISCOVERY_EXTENSION.ja.md",
        "v1/ja/index.html",
        "ja",
        "A2A 拡張：UPnP ディスカバリ (v1)",
    )
    (ROOT / "index.html").write_text(LANDING, encoding="utf-8")
    print("wrote index.html")


if __name__ == "__main__":
    main()
