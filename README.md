# Lexideck Antigravity Theme Plugin

High-contrast dark theme suite modeled on the Lexideck Technologies website (`#0a0c0e` obsidian ground, `#111417` sidebar, `#161a1e` cards, `#232a30` borders, `#e9ecee` text) with the six-agent federation color system and pure-vector animated SVG Home wallpapers.

## Included Dark Presets (7)

1. **Lexideck** (flagship): Spreads all six agent accents across UI chrome and syntax highlighting (Dexter white text, Lexi blue primary controls and links, Maisie violet inline code and ambient glow, Gus green success, Titus orange warning, Anna pink error). Home wallpaper features a hand-authored pure-vector bilateral brain-network logo over the cyan-blue-violet isometric deck with the geometric `LEXIDECK` wordmark.
2. **Lexideck Lexi**: Blue accent (`#4d9fff`) with LED information-point pointillism ocular assembly.
3. **Lexideck Dexter**: White accent (`#ffffff`) with circuit-trace neon ocular assembly.
4. **Lexideck Maisie**: Violet accent (`#a78bfa`) with voxel-sparkle particle ocular assembly.
5. **Lexideck Gus**: Green accent (`#4ade80`) with verdant constellation-thread ocular assembly.
6. **Lexideck Anna**: Pink accent (`#f472b6`) with luminous logic-lattice ocular assembly.
7. **Lexideck Titus**: Orange accent (`#fb923c`) with branching molten kintsugi-seam ocular assembly.

## Accessibility and Performance

- Dark-only high-contrast palette verified against WCAG AA/AAA (`>= 7.20:1` body text and `>= 6.60:1` accents/status/comments across all seven presets).
- Chat panes stay pure obsidian with no wallpaper for clean reading.
- Pure UTF-8 vector SVGs with no scripts, external URLs, DOCTYPE declarations, or embedded rasters.
- Pre-baked static glow halos and radial gradients avoid continuous per-frame SVG blur repaints for smooth laptop performance.
- All animations respect `prefers-reduced-motion: reduce`.

## Local Install

Copy this folder into your global Antigravity plugins directory as `lexideck/`:

- **Windows:** `%USERPROFILE%\.gemini\config\plugins\lexideck`
- **macOS / Linux:** `~/.gemini/config/plugins/lexideck`

Or clone this repo and install the directory with the Antigravity CLI if available:

```powershell
git clone https://github.com/Lexideck-Technologies/lexideck-antigravity-theme
agy plugin install .\lexideck-antigravity-theme
```

Then open **Plugins > Installed > Lexideck** and click **Apply** on any preset under **Themes** (or switch anytime under **Settings > Appearance > Preset**).

## Validation Notes

Passed `agy plugin validate --strict` with zero errors (`7` dark themes, `8` pure UTF-8 vector SVGs). All presets clear WCAG AA/AAA contrast checks.

## License

Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). Credit: Lexideck Technologies.

