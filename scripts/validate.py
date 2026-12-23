#!/usr/bin/env python3
"""Validate Lexideck Theme for Agentic Harnesses (JSON, pure SVGs, Codex, Claude Code)."""

from __future__ import annotations

import json
import re
import sys
import tomllib
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    # 1. All JSON files parse as UTF-8
    json_files = sorted(ROOT.rglob("*.json"))
    if not json_files:
        fail("No JSON files found")
    for jf in json_files:
        try:
            json.loads(jf.read_text(encoding="utf-8"))
        except Exception as exc:
            fail(f"Invalid JSON in {jf.relative_to(ROOT)}: {exc}")

    # 2. Antigravity plugin.json
    plugin = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    for key in ("name", "displayName", "version", "repository", "homepage"):
        if not plugin.get(key):
            fail(f"plugin.json missing required key: {key}")

    # 3. Antigravity theme presets and wallpaper links
    themes = sorted((ROOT / "themes").glob("*.json"))
    if len(themes) != 7:
        fail(f"Expected 7 Antigravity presets in themes/, found {len(themes)}")
    for tf in themes:
        data = json.loads(tf.read_text(encoding="utf-8"))
        for key in ("id", "label", "mode", "seeds", "syntax"):
            if key not in data:
                fail(f"{tf.relative_to(ROOT)} missing {key}")
        if data["mode"] != "dark":
            fail(f"{tf.relative_to(ROOT)} mode must be 'dark'")
        wp = data.get("wallpapers", {}).get("home", {}).get("src")
        if not wp or not (ROOT / wp).is_file():
            fail(f"{tf.relative_to(ROOT)} missing wallpaper asset: {wp}")

    # 4. Pure UTF-8 vector SVGs (no script, DOCTYPE, embedded raster, or external URLs)
    svgs = sorted((ROOT / "assets").rglob("*.svg"))
    if not svgs:
        fail("No SVG files found in assets/")
    for sf in svgs:
        raw = sf.read_text(encoding="utf-8")
        low = raw.lower()
        if "<!doctype" in low:
            fail(f"{sf.relative_to(ROOT)} contains DOCTYPE")
        if "<script" in low:
            fail(f"{sf.relative_to(ROOT)} contains <script>")
        if "<image" in low:
            fail(f"{sf.relative_to(ROOT)} contains embedded <image>")
        try:
            tree = ET.fromstring(raw)
        except ET.ParseError as exc:
            fail(f"Invalid XML in {sf.relative_to(ROOT)}: {exc}")
        for elem in tree.iter():
            for attr, val in elem.attrib.items():
                if attr in ("xmlns",) or attr.startswith("xmlns:"):
                    continue
                if "http://" in val.lower() or "https://" in val.lower():
                    fail(f"{sf.relative_to(ROOT)} has external URL in {attr}={val!r}")

    # 5. OpenAI Codex import string matches codex/config.toml
    codex_line = (ROOT / "codex" / "lexideck.txt").read_text(encoding="utf-8").strip()
    if not codex_line.startswith("codex-theme-v1:"):
        fail("codex/lexideck.txt must start with 'codex-theme-v1:'")
    codex = json.loads(codex_line.removeprefix("codex-theme-v1:"))
    if codex.get("variant") != "dark":
        fail("codex/lexideck.txt variant must be 'dark'")
    toml = tomllib.loads((ROOT / "codex" / "config.toml").read_text(encoding="utf-8"))
    chrome = toml["desktop"]["appearanceDarkChromeTheme"]
    sem = chrome["semanticColors"]
    ct = codex["theme"]
    for k in ("accent", "contrast", "ink", "opaqueWindows", "surface"):
        if ct.get(k) != chrome.get(k):
            fail(f"Codex mismatch on '{k}': {ct.get(k)!r} != {chrome.get(k)!r}")
    for k in ("diffAdded", "diffRemoved", "skill"):
        if ct["semanticColors"].get(k) != sem.get(k):
            fail(f"Codex semantic mismatch on '{k}': {ct['semanticColors'].get(k)!r} != {sem.get(k)!r}")

    # 6. Claude Code reference JSON
    cc = json.loads((ROOT / "claude-code" / "lexideck.json").read_text(encoding="utf-8"))
    if not cc.get("name") or cc.get("base") != "dark" or not isinstance(cc.get("overrides"), dict):
        fail("claude-code/lexideck.json invalid schema")
    for k, v in cc["overrides"].items():
        if not isinstance(v, str) or not HEX_RE.match(v):
            fail(f"claude-code/lexideck.json override '{k}' invalid hex: {v!r}")

    print(
        f"OK: {len(json_files)} JSON, {len(themes)} Antigravity presets, "
        f"{len(svgs)} pure SVGs, Codex string matches config.toml, Claude Code reference valid."
    )


if __name__ == "__main__":
    main()
