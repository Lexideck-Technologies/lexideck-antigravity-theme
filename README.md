<p align="center">
  <img src="assets/readme/banner.svg" width="840" alt="Lexideck Theme for Agentic Harnesses">
</p>

<h1 align="center">Lexideck Theme for Agentic Harnesses</h1>

<p align="center">High-contrast obsidian dark theme suite modeled on the Lexideck Technologies website.</p>

<p align="center">Google Antigravity full suite. OpenAI Codex one-paste import. Untested Claude Code reference.</p>

<p align="center">
  <a href="plugin.json"><img src="https://img.shields.io/badge/version-1.1.0-4d9fff?style=flat-square&labelColor=111417" alt="Version 1.1.0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC--BY--4.0-a78bfa?style=flat-square&labelColor=111417" alt="License CC-BY-4.0"></a>
  <img src="https://img.shields.io/badge/presets-7%20dark-4ade80?style=flat-square&labelColor=111417" alt="7 Dark Presets">
  <img src="https://img.shields.io/badge/contrast-WCAG%20AA%2FAAA-fb923c?style=flat-square&labelColor=111417" alt="WCAG AA/AAA">
  <img src="https://img.shields.io/badge/assets-pure%20SVG-f472b6?style=flat-square&labelColor=111417" alt="Pure Vector SVG">
</p>

<p align="center">
  <a href="#harness-support">Harnesses</a> ·
  <a href="#openai-codex-quick-import">Codex</a> ·
  <a href="#the-six-ocular-assemblies">Ocular Assemblies</a> ·
  <a href="#included-dark-presets-7">Presets</a> ·
  <a href="#palette-and-contrast">Palette</a> ·
  <a href="#install-google-antigravity">Install</a> ·
  <a href="#license">License</a>
</p>

<p align="center">
  <img src="assets/readme/divider.svg" width="800" alt="">
</p>

Built on the exact obsidian foundation of the Lexideck Technologies website (`#0a0c0e` background, `#111417` sidebar, `#161a1e` cards, `#232a30` borders, `#e9ecee` text), pairing high-contrast readability with pure UTF-8 vector SVG art and zero embedded rasters.

## Harness support

| Harness | Status | Contents |
| --- | --- | --- |
| **Google Antigravity** | Supported | Full plugin suite: 7 dark presets and animated pure-vector SVG Home wallpapers (`themes/`, `assets/`, `plugin.json`). |
| **OpenAI Codex** | Supported | One-paste `codex-theme-v1:` import string, `config.toml` snippet, and 6 optional accent swaps ([`codex/`](codex/)). Color-only; no SVG wallpapers. |
| **Claude Code** | Unsupported / untested | Reference `~/.claude/themes/lexideck.json` matching public theme docs ([`claude-code/`](claude-code/)). Not tested on a live CLI session. |

## OpenAI Codex quick import

**[Open the Lexideck Codex theme picker](https://lexideck-codex-themes.lexideck.chatgpt.site/)**

Choose the flagship or one of six agent presets and select **Copy**. In Codex desktop, go to **Settings → Appearance → Dark theme → Import theme**, paste the copied text, and select **Import**.

The flagship import string is also available in [`codex/lexideck.txt`](codex/lexideck.txt) and below.

```text
codex-theme-v1:{"codeThemeId":"codex","theme":{"accent":"#4d9fff","contrast":60,"fonts":{"code":null,"ui":null},"ink":"#e9ecee","opaqueWindows":true,"semanticColors":{"diffAdded":"#4ade80","diffRemoved":"#f472b6","skill":"#a78bfa"},"surface":"#0a0c0e"},"variant":"dark"}
```

See [`codex/README.md`](codex/README.md) for the raw `config.toml` block and the six optional agent accent swaps.

## The six ocular assemblies

In Google Antigravity, each individual agent preset replaces the flagship bilateral brain-network logo with a bespoke LED pointillism ocular assembly using that agent's signature motif and eye color.

<p align="center">
  <img src="assets/readme/showcase-eyes.svg" width="840" alt="Six agent LED pointillism ocular assemblies: Lexi blue, Dexter white, Maisie violet, Gus green, Anna pink, Titus orange">
</p>

## Included dark presets (7)

1. **Lexideck** (flagship): Spreads all six agent accents across UI chrome and syntax highlighting (Dexter white text, Lexi blue primary controls and links, Maisie violet inline code and ambient glow, Gus green success, Titus orange warning, Anna pink error). Home wallpaper features a hand-authored pure-vector bilateral brain-network logo over the cyan-blue-violet isometric deck with the geometric `LEXIDECK` wordmark.
2. **Lexideck Lexi**: Blue accent (`#4d9fff`) with LED information-point pointillism ocular assembly.
3. **Lexideck Dexter**: White accent (`#ffffff`) with circuit-trace neon ocular assembly.
4. **Lexideck Maisie**: Violet accent (`#a78bfa`) with voxel-sparkle particle ocular assembly.
5. **Lexideck Gus**: Green accent (`#4ade80`) with verdant constellation-thread ocular assembly.
6. **Lexideck Anna**: Pink accent (`#f472b6`) with luminous logic-lattice ocular assembly.
7. **Lexideck Titus**: Orange accent (`#fb923c`) with branching molten kintsugi-seam ocular assembly.

## Palette and contrast

<p align="center">
  <img src="assets/readme/palette-strip.svg" width="840" alt="Lexideck obsidian palette and six agent accent colors with WCAG contrast ratios against #0a0c0e">
</p>

## Accessibility and performance

- Dark-only high-contrast palette verified against WCAG AA/AAA (`>= 7.20:1` body text and `>= 6.60:1` accents, status tokens, and comments across all seven Antigravity presets).
- Chat panes stay pure obsidian with no wallpaper for clean reading.
- Pure UTF-8 vector SVGs with no scripts, external URLs, DOCTYPE declarations, or embedded rasters.
- Pre-baked static glow halos and radial gradients avoid continuous per-frame SVG blur repaints for smooth laptop performance.
- All Home wallpaper animations respect `prefers-reduced-motion: reduce`.

## Install (Google Antigravity)

Copy this folder into your global Antigravity plugins directory as `lexideck/`:

- **Windows:** `%USERPROFILE%\.gemini\config\plugins\lexideck`
- **macOS / Linux:** `~/.gemini/config/plugins/lexideck`

Or clone this repository and install the directory with the Antigravity CLI:

```powershell
git clone https://github.com/Lexideck-Technologies/lexideck-harness-themes
agy plugin install .\lexideck-harness-themes
```

Then open **Plugins > Installed > Lexideck** and click **Apply** on any preset under **Themes** (or switch anytime under **Settings > Appearance > Preset**).

## Validation

- Google Antigravity plugin (`v1.0.0` baseline): passed `agy plugin validate --strict` with zero errors (`7` dark themes, pure UTF-8 vector SVGs). `v1.1.0` adds `codex/`, `claude-code/`, and updated metadata/docs without modifying `themes/` or `assets/home-*.svg`.
- OpenAI Codex: values copied directly from a working `~/.codex/config.toml` import (`codex-theme-v1:` format verified against public Codex theme docs).
- Claude Code: **unsupported / untested**.

<p align="center">
  <img src="assets/readme/divider.svg" width="800" alt="">
</p>

## License

Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). Credit: Lexideck Technologies.
