# OraDBA Brand & Style Guide

Working reference for oradba.ch - colors, typography, OG images, tone, and
content conventions. Use as `@`-include in CLAUDE.md or as context for any
project that produces content for oradba.ch.

Source of truth for colors: `docs/stylesheets/extra.css` in the knowledge repo.
Source of truth for OG style: `scripts/generate-og-images.py`.

---

## 1. Color Palette

Derived from `oradba-rss-logo.png`. Four core tones, two semantic-only extensions.

### Core Brand Colors

| Token       | Hex       | RGB            | Name              | Primary use                          |
|-------------|-----------|----------------|-------------------|--------------------------------------|
| `BG_DARK`   | `#1E3446` | (30, 52, 70)   | Dark Slate Blue   | Header, OG background, dark surfaces |
| `BG_MID`    | `#3D6B8A` | (61, 107, 138) | Warm Steel Blue   | Primary accent, links, highlights    |
| `ICE_LIGHT` | `#A8C8D8` | (168, 200, 216)| Ice Blue          | Light accent, dark-mode primary      |
| `WHITE`     | `#F0F5F8` | (240, 245, 248)| Near White        | Text on dark bg, light bg surface    |

### OG Image Extensions

Used only in `generate-og-images.py` for rendered preview images:

| Token    | Hex       | RGB            | Use                         |
|----------|-----------|----------------|-----------------------------|
| `BG2`    | `#16263A` | (22, 38, 52)   | Slightly darker strip/gradient |
| `MUTED`  | `#A0B9C8` | (160, 185, 200)| Secondary text, captions    |

### Contrast Rules

| Text       | Background  | Status     |
|------------|-------------|------------|
| `#FFFFFF`  | `#1E3446`   | OK         |
| `#FFFFFF`  | `#3D6B8A`   | OK         |
| `#000000`  | `#A8C8D8`   | OK         |
| `#000000`  | `#F0F5F8`   | OK         |
| `#FFFFFF`  | `#A8C8D8`   | Avoid - too low contrast |

---

## 2. CSS Variables (MkDocs Material)

Applied via `docs/stylesheets/extra.css`. Theme palette is set to `primary: custom` /
`accent: custom` in `mkdocs.yml` - these CSS variables are the single definition point.

```css
/* Light mode */
:root {
  --md-primary-fg-color:        #3D6B8A;
  --md-primary-fg-color--light: #A8C8D8;
  --md-primary-fg-color--dark:  #1E3446;
  --md-accent-fg-color:         #3D6B8A;
  --md-primary-bg-color:        #F0F5F8;
}

/* Dark mode */
[data-md-color-scheme="slate"] {
  --md-primary-fg-color:        #A8C8D8;
  --md-primary-fg-color--light: #C8DDE8;
  --md-primary-fg-color--dark:  #3D6B8A;
  --md-accent-fg-color:         #A8C8D8;
  --md-default-bg-color:        #1A2D3F;
}

/* Header - always dark slate blue */
.md-header {
  background-color: #1E3446;
}
```

---

## 3. Typography

Fonts differ per output medium (each uses what is natively available), but the
rules are the same everywhere: **one sans-serif family per medium, monospace only
for code / terminal, never a serif face** (Stefan, 2026-08-06).

| Medium | Body / heading font | Code / mono | Notes |
|--------|---------------------|-------------|-------|
| MkDocs site | Roboto | Roboto Mono | Material default, Google Fonts |
| HTML / reveal.js decks | Helvetica Neue, Helvetica, Arial | SF Mono, Courier New | System sans, no web-font dependency; see `oradba-html-deck` skill |
| PPTX template | Open Sans (static TTFs, `make fonts`) | Consolas / Courier New | `templates/oradba.pptx` (13 layouts, same names as the Accenture template; `talk` with `brand: oradba`) |
| Pandoc PDF / DOCX | template default | template default | `templates/oradba.docx`, `oradba.tex` |
| OG images | Arial Bold | - | macOS system font (Pillow rendering) |

Rules that hold across all media:

- **No serif faces** anywhere (no Cambria/Georgia/Times) - headings are sans, same
  family as body, differentiated by weight/size/color only.
- **Monospace exclusively for code and terminal blocks** (command examples, file
  paths in code context) - never for prose or headings.
- Code block style (MkDocs): left border `4px solid var(--md-primary-fg-color)` (Steel Blue).

For HTML/reveal.js presentations the full type scale + component tokens live in the
`oradba-html-deck` skill (`ai-toolkit/claude/skills/oradba-html-deck/`).

---

## 4. Logo & Assets

### Site Assets (relative to `docs/`)

| Asset                       | Path                                        | Use                        |
|-----------------------------|---------------------------------------------|----------------------------|
| Logo (RSS / favicon)        | `assets/images/oradba-rss-logo.png`         | Site logo, favicon, OG strip |
| Oracle ACE Director badge   | `assets/images/oracle-ace-director_rgb.png` | Bio pages, slides          |
| Hero image                  | `assets/images/hero.jpg`                    | Homepage hero banner       |

### Brand Logo Files (`shared/brand/oradba/assets/logo/`)

| File                      | Size      | Format | Use                                          |
|---------------------------|-----------|--------|----------------------------------------------|
| `oradba-logo.svg`         | SVG       | SVG    | Master logo, color, with dark bg - prominent placement on dark |
| `oradba-logo-icon.svg`    | SVG       | SVG    | Icon only (no background), source for export |
| `oradba-logo-white.svg`   | SVG       | SVG    | White MONO silhouette - small marks only (see note) |
| `oradba-logo-32.png`      | 32×32     | PNG    | Favicon standard                             |
| `oradba-logo-64.png`      | 64×64     | PNG    | Favicon HiDPI / 2x                           |
| `oradba-logo-180.png`     | 180×180   | PNG    | oradba.ch iOS Homescreen (apple-touch-icon)  |
| `oradba-logo-192.png`     | 192×192   | PNG    | PWA manifest icon                            |
| `oradba-logo-512.png`     | 512×512   | PNG    | PWA manifest icon / Splash                   |
| `oradba-icon-key.svg`     | SVG       | SVG    | Padlock security mark (dark bg) - security topics, footers |
| `oradba-icon-key-32/64/180/512.png` | 32-512 | PNG | Key icon raster sizes                     |
| `kb-logo-brain-nodes.svg` | SVG       | SVG    | KB logo - brain + knowledge-node ring + DB cylinder (prominent, deck title) |
| `kb-logo-brain-db.svg`    | SVG       | SVG    | KB logo variant - brain over DB cylinder     |
| `kb-logo-neural-hub.svg`  | SVG       | SVG    | KB logo variant - neural hub motif           |
| `kb-logo-180.png`         | 180×180   | PNG    | kb.oradba.ch iOS Homescreen (apple-touch-icon) |

> **White vs color logo:** `oradba-logo-white.svg` is a monochrome white silhouette;
> on dark backgrounds its internal detail collapses to a flat white shape. Use it only
> for small single-color marks. For a prominent logo on dark, use the color
> `oradba-logo.svg` (own dark rounded-rect bg) or a `kb-logo-*` variant.

Regenerate from SVG (requires `rsvg-convert`):

```bash
rsvg-convert -w 180 -h 180 oradba-logo-icon.svg -o oradba-logo-180.png
rsvg-convert -w 192 -h 192 oradba-logo-icon.svg -o oradba-logo-192.png
rsvg-convert -w 512 -h 512 oradba-logo-icon.svg -o oradba-logo-512.png
```

`kb-logo-180.png` is derived from `oradba-logo-180.png` via Pillow: tagline replaced
with "knowledge base" (ice-blue `#A8C8D8`) and a steel-blue `#3D6B8A` "KB" badge
added top-right. Regenerate with `scripts/gen-kb-logo.py` (if it exists) or
re-run the PIL snippet in the brand session.

### iOS Homescreen / PWA

#### oradba.ch

```html
<link rel="apple-touch-icon" sizes="180x180" href="/assets/logo/oradba-logo-180.png">
<link rel="manifest" href="/manifest.json">
```

#### kb.oradba.ch

```html
<link rel="apple-touch-icon" sizes="180x180" href="/assets/logo/kb-logo-180.png">
<link rel="manifest" href="/manifest.json">
```

`manifest.json` icons entry (shared base, adjust `src` per site):

```json
"icons": [
  { "src": "/assets/logo/oradba-logo-192.png", "sizes": "192x192", "type": "image/png" },
  { "src": "/assets/logo/oradba-logo-512.png", "sizes": "512x512", "type": "image/png" }
]
```

Logo appearance: dark slate blue background (`#1E3446`) with ice-blue icon - keep
the dark bg visible whenever the logo is embedded (do not crop to icon-only on
light backgrounds without padding).

---

## 5. OG Preview Images

Format: `1200 x 630 px` PNG.
Naming: `docs/assets/images/blog/YYYY-MM-DD-slug-og.png`
Generation: `make og-images` (skips existing) / `make og-images-force` (overwrite all)

### OG Image Layout

```text
┌─────────────────────────────────────────────────────────┐
│  [#1E3446 background, full bleed]                        │
│                                                          │
│  oradba.ch                          [logo strip right]  │
│                                                          │
│  POST TITLE                                              │
│  (Arial Bold, white, large)                              │
│                                                          │
│  Category  ·  Date                                       │
│  (Arial, #A8C8D8, small)                                 │
│                                                          │
│  [#3D6B8A accent bar at bottom]                          │
└─────────────────────────────────────────────────────────┘
```

Colors used:

- Background: `#1E3446` (with darker strip `#16263A`)
- Title text: `#FFFFFF`
- Subtitle / metadata: `#A8C8D8`
- Accent bar: `#3D6B8A`

---

## 6. Mermaid Diagrams

Full init block for Mermaid on oradba.ch. Set the themeVariables completely -
otherwise Mermaid's default tan leaks into clusters and edges. Set subgraph
backgrounds explicitly via `style <id>`; the `clusterBkg` theme variable is ignored
by some renderers. Use rounded nodes with `("...")`.

```mermaid
%%{init: {"theme":"base","themeVariables":{
  "background":"#1E3446",
  "primaryColor":"#3D6B8A",
  "primaryTextColor":"#F0F5F8",
  "primaryBorderColor":"#A8C8D8",
  "lineColor":"#A8C8D8",
  "textColor":"#F0F5F8",
  "titleColor":"#F0F5F8",
  "edgeLabelBackground":"#1E3446",
  "fontFamily":"SF Pro Text, Helvetica, Arial, sans-serif"
}}}%%
flowchart LR
    classDef dark   fill:#1E3446,stroke:#A8C8D8,color:#F0F5F8,font-weight:bold
    classDef steel  fill:#3D6B8A,stroke:#1E3446,color:#FFFFFF,font-weight:bold
    classDef light  fill:#A8C8D8,stroke:#3D6B8A,color:#1E3446
    classDef subtle fill:#F0F5F8,stroke:#A8C8D8,color:#1E3446

    subgraph G["Group"]
        A("Source"):::subtle
    end
    A --> B("Anchor"):::dark --> C("Output"):::steel

    style G fill:#24455A,stroke:#3D6B8A,color:#F0F5F8
```

Depth mapping: `subtle` (light entry) -> `dark` (anchor, light text) -> `steel`
(prominent output); `light` for intermediate accents. Cluster fill `#24455A` is a
derived tone (lighter than the canvas, for separation); token-pure alternative is
`BG2 #16263A` (darker).

Optional semantic classes break the blue-only look - use only when traffic-light
semantics are needed (see palette in section 7):

```text
    classDef success  fill:#00885A,stroke:#000000,color:#FFFFFF,font-weight:bold
    classDef warning  fill:#EF6C00,stroke:#000000,color:#FFFFFF,font-weight:bold
    classDef critical fill:#C62828,stroke:#000000,color:#FFFFFF,font-weight:bold
```

---

## 7. Python / Pillow / matplotlib Palette

```python
ORADBA_PALETTE = {
    "bg_dark":   "#1E3446",   # header, OG background
    "bg_mid":    "#3D6B8A",   # primary accent
    "ice_light": "#A8C8D8",   # light accent, dark-mode primary
    "white":     "#F0F5F8",   # near white, body bg
    "bg2":       "#16263A",   # OG gradient strip
    "muted":     "#A0B9C8",   # secondary text
    # semantic (non-brand, but compatible)
    "success":   "#00885A",
    "warning":   "#EF6C00",
    "critical":  "#C62828",
}
```

---

## 8. Tone & Voice

- **Audience:** Oracle practitioners (DBAs, security architects, OCI engineers) - DACH/EMEA + global Oracle community.
- **Language:** English only for all published content.
- **Tone:** Direct, technical, evidence-based. No marketing clichés.
- **Avoid:** "renowned", "passion for", "world-class", "thought leader", "sought-after".
- **Evidence over claims:** cite versions, SQL output, benchmark numbers - not adjectives.
- **Post length:** deep technical (1500-4000 words), never thin filler.

---

## 9. Content Structure

### Blog Post

```text
# Title (H1 - matches frontmatter title)

Short lead paragraph - 1-3 sentences, states the problem or finding.

<!-- more -->

## Section (H2)
### Subsection (H3)

...full content...

## Conclusion / Summary

## Related Articles / Further Reading
```

### KB Article

```text
# Title

## Overview / Introduction

## Prerequisites

## Configuration / Steps
(all commands, config snippets, verification queries)

## Verification

## Rollback / Cleanup

## References
```

---

## 10. Markdown Conventions

- Line length: max 120 characters (`.markdownlint.json` config)
- Code blocks: always specify language - `bash`, `sql`, `hcl`, `yaml`, `python`
- Tables: MD013 is configured with `tables: false` and MD060 is off, so long
  tables need no markers. If a block ever does need suppressing, open it with a
  `markdownlint-disable` HTML comment naming the rules and close it with
  `markdownlint-restore` - never with `enable`, which switches on rules the
  config deliberately disables. Write the bare names in prose: markdownlint
  parses these comments everywhere, inline code and fenced blocks included, so a
  spelled-out example is a live marker.
- Typography: hyphen-minus ` - ` only, never em-dash or en-dash in prose
- TODOs: always `<!-- TODO: text -->` HTML comments - never blockquotes or admonitions
- First line: must be a top-level H1 heading (MD041)
- Internal editorial hints: HTML comments only - they are stripped at build time

---

## 11. Social Publishing

### Channel Order

1. LinkedIn (post first)
2. Bluesky (immediately after)
3. X/Twitter (immediately after)
4. Oracle ACE contribution entry (same day)

### Optimal Timing

- **Best:** Thursday 08:00 CEST
- **Good:** Tuesday-Wednesday 07:30-09:00 CEST
- Rationale: hits DACH/EMEA morning, UK morning, remains visible all US workday

### Short URLs

All social posts use shortened URLs via YOURLS at `url.oradba.ch`.
Generate: `make shorten url=https://oradba.ch/blog/... keyword=slug`
Store in frontmatter: `short_url: https://url.oradba.ch/keyword`

### Use `/publish` skill

The `/publish` skill generates LinkedIn, Bluesky, and X post drafts and the
ACE contribution entry from a blog post path. Run after OG image is generated
and `short_url` is set in frontmatter.

---

## 12. Frontmatter Reference

```yaml
---
title: "Post Title"
slug: post-title-slug              # always explicit
date: YYYY-MM-DD                   # planned release date = URL date
author: Stefan Oehrli
draft: true                        # remove when publishing
image: blog/YYYY-MM-DD-slug-og.png # generate with: make og-images
short_url: https://url.oradba.ch/keyword  # add after: make shorten
categories:
  - Oracle Database                # exactly one, two max
tags:
  - auditing                       # 3-6 tags from OraDBA taxonomy
published:
  social: YYYY-MM-DD               # set after posting social
  ace: YYYY-MM-DD                  # set after ACE contribution
---
```

---

## History

- 2026-08-06 - Section 3 (Typography) rewritten: per-medium font table incl.
  HTML/reveal.js decks; codified no-serif + mono-only-for-code rule. Section 4:
  KB logo variants (`kb-logo-brain-nodes/brain-db/neural-hub.svg`) + `oradba-icon-key`
  added; white-vs-color logo usage note. New `oradba-html-deck` skill referenced.
- 2026-07-07 - Section 4: `kb-logo-180.png` added for kb.oradba.ch homescreen icon
  (knowledge base tagline + KB badge); iOS/PWA section split per site.
- 2026-07-07 - Section 4: Brand Logo Files table + iOS/PWA icon references added;
  `oradba-logo-180.png` (180×180) generated from SVG for `apple-touch-icon`.
- 2026-07-06 - Section 6 (Mermaid) rewritten: full themeVariables override to stop
  default-tan leakage, blue-only classes, explicit `style` for subgraph backgrounds,
  rounded nodes.
- 2026-07-04 - Initial version created from `docs/stylesheets/extra.css`,
  `scripts/generate-og-images.py`, `docs/private/author-guide.md`, and
  `mkdocs.yml` in the knowledge repo.
