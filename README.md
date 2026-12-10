# A2A Extension: UPnP Discovery (v1)

**Extension URI:** https://awaku7.github.io/a2a-upnp-discovery/v1
**SSDP service type:** `urn:ukawa.biz:service:a2a-agent:1`
**Status:** draft 0.8 (`draft-ukawa-a2a-upnp-discovery-07`), for discussion
**License:** Apache 2.0, matching A2A

An extension of the [Agent2Agent (A2A) protocol](https://a2a-protocol.org/)
by which A2A agents announce themselves, and clients discover, verify,
register, and subsequently use them, using the discovery mechanism of the
UPnP Device Architecture (SSDP) on a local network.

The extension adds no A2A methods, states, or core fields. Using a
discovered agent is ordinary A2A, and access control remains with the
security schemes of the base protocol: discovery is public, like the
Agent Card itself.

## Read the specification

- Published: https://awaku7.github.io/a2a-upnp-discovery/v1 (English),
  https://awaku7.github.io/a2a-upnp-discovery/v1/ja/ (Japanese)
- Sources in this repository (Internet-Draft plain-text style):
  - `A2A_UPNP_DISCOVERY_EXTENSION.md` — English
  - `A2A_UPNP_DISCOVERY_EXTENSION.ja.md` — Japanese (the English text
    prevails in case of divergence)

## Repository layout

- The two Markdown files above are the canonical texts.
- `tools/build_pages.py` regenerates the GitHub Pages HTML
  (`index.html`, `v1/index.html`, `v1/ja/index.html`) from them.
  Re-run it after editing the sources.
- The design discussion and the implementation tracking for UAG live in
  [awaku7/agentcli issue #562](https://github.com/awaku7/agentcli/issues/562).
