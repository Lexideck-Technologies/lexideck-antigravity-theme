<p align="center">
  <img src="assets/readme/banner.svg" width="840" alt="Lexideck Antigravity Theme">
</p>

<h1 align="center">Lexideck Antigravity Theme</h1>

<p align="center">High-contrast dark theme suite for Google Antigravity modeled on the Lexideck Technologies website.</p>

<p align="center">Seven dark presets. Six federation accents. Pure-vector animated SVG Home wallpapers.</p>

<p align="center">
  <a href="plugin.json"><img src="https://img.shields.io/badge/version-1.0.0-4d9fff?style=flat-square&labelColor=111417" alt="Version 1.0.0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC--BY--4.0-a78bfa?style=flat-square&labelColor=111417" alt="License CC-BY-4.0"></a>
  <img src="https://img.shields.io/badge/presets-7%20dark-4ade80?style=flat-square&labelColor=111417" alt="7 Dark Presets">
  <img src="https://img.shields.io/badge/contrast-WCAG%20AA%2FAAA-fb923c?style=flat-square&labelColor=111417" alt="WCAG AA/AAA">
  <img src="https://img.shields.io/badge/assets-pure%20SVG-f472b6?style=flat-square&labelColor=111417" alt="Pure Vector SVG">
</p>

<p align="center">
  <a href="#the-six-ocular-assemblies">Ocular Assemblies</a> ·
  <a href="#included-dark-presets-7">Presets</a> ·
  <a href="#palette-and-contrast">Palette</a> ·
  <a href="#install">Install</a> ·
  <a href="#license">License</a>
</p>

<p align="center">
  <img src="assets/readme/divider.svg" width="800" alt="">
</p>

Built on the exact obsidian foundation of the Lexideck Technologies website (`#0a0c0e` background, `#111417` sidebar, `#161a1e` cards, `#232a30` borders, `#e9ecee` text), pairing high-contrast readability with pure UTF-8 vector SVG art and zero embedded rasters.

## The six ocular assemblies

Each individual agent preset replaces the flagship bilateral brain-network logo with a bespoke LED pointillism ocular assembly using that agent's signature motif and eye color.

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

- Dark-only high-contrast palette verified against WCAG AA/AAA (`>= 7.20:1` body text and `>= 6.60:1` accents, status tokens, and comments across all seven presets).
- Chat panes stay pure obsidian with no wallpaper for clean reading.
- Pure UTF-8 vector SVGs with no scripts, external URLs, DOCTYPE declarations, or embedded rasters.
- Pre-baked static glow halos and radial gradients avoid continuous per-frame SVG blur repaints for smooth laptop performance.
- All Home wallpaper animations respect `prefers-reduced-motion: reduce`.

## Install

Copy this folder into your global Antigravity plugins directory as `lexideck/`:

- **Windows:** `%USERPROFILE%\.gemini\config\plugins\lexideck`
- **macOS / Linux:** `~/.gemini/config/plugins/lexideck`

Or clone this repository and install the directory with the Antigravity CLI:

```powershell
git clone https://github.com/Lexideck-Technologies/lexideck-antigravity-theme
agy plugin install .\lexideck-antigravity-theme
```

Then open **Plugins > Installed > Lexideck** and click **Apply** on any preset under **Themes** (or switch anytime under **Settings > Appearance > Preset**).

## Validation

Passed `agy plugin validate --strict` with zero errors (`7` dark themes, pure UTF-8 vector SVGs).

<p align="center">
  <img src="assets/readme/divider.svg" width="800" alt="">
</p>

## License

Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). Credit: Lexideck Technologies.
