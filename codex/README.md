# OpenAI Codex

OpenAI Codex desktop uses a compact color-only theme schema (no SVG Home wallpapers or animations). The flagship Lexideck string below uses the exact obsidian foundation (`#0a0c0e`), ink (`#e9ecee`), contrast (`60`), opaque windows (`true`), and federation semantic colors from the Antigravity flagship preset.

## Import (recommended)

1. Copy the single line from [`lexideck.txt`](lexideck.txt):

```text
codex-theme-v1:{"codeThemeId":"codex","theme":{"accent":"#4d9fff","contrast":60,"fonts":{"code":null,"ui":null},"ink":"#e9ecee","opaqueWindows":true,"semanticColors":{"diffAdded":"#4ade80","diffRemoved":"#f472b6","skill":"#a78bfa"},"surface":"#0a0c0e"},"variant":"dark"}
```

2. Open **OpenAI Codex** desktop.
3. Open **Settings > Appearance**.
4. Under **Dark theme**, choose **Import theme**.
5. Paste the string and click **Import**.

## Config file alternative

Paste [`config.toml`](config.toml) into `~/.codex/config.toml` (or `%USERPROFILE%\.codex\config.toml` on Windows) to apply the same values directly.

## Optional agent accent swaps

To match one of the six individual Antigravity presets, replace only the `accent` hex value in the string (or `config.toml`):

| Preset | Accent hex |
| --- | --- |
| Lexideck / Lexi | `#4d9fff` |
| Dexter | `#ffffff` |
| Maisie | `#a78bfa` |
| Gus | `#4ade80` |
| Anna | `#f472b6` |
| Titus | `#fb923c` |
