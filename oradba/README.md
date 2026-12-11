# OraDBA Brand Kit

Central asset kit for oradba.ch. Single source of truth for logos, color
tokens, and design assets across all OraDBA projects.

Full style guide: [`../../references/oradba-brand.md`](../../references/oradba-brand.md)

---

## Logo Assets

| File | Format | Size | Use |
|---|---|---|---|
| `assets/logo/oradba-logo.svg` | SVG | scalable | Primary (color, with dark bg) - web, docs, print, prominent placement on dark |
| `assets/logo/oradba-logo-icon.svg` | SVG | scalable | Icon without bg - embed in other layouts |
| `assets/logo/oradba-logo-white.svg` | SVG | scalable | White MONO variant - small marks / headers only (see note) |
| `assets/logo/oradba-logo-32.png` | PNG | 32x32 | Favicon |
| `assets/logo/oradba-logo-64.png` | PNG | 64x64 | 2x Favicon / small icon |
| `assets/logo/oradba-logo-192.png` | PNG | 192x192 | PWA / touch icon |
| `assets/logo/oradba-logo-512.png` | PNG | 512x512 | High-res icon (note: upscaled from 144px - see below) |
| `assets/logo/oradba-icon-key.svg` | SVG | scalable | Padlock security mark (dark bg) - security topics, footers |
| `assets/logo/oradba-icon-key-32/64/180/512.png` | PNG | 32-512 | Key icon raster sizes |
| `assets/logo/oradba-mark.svg` | SVG | scalable | OraDBA mark: the padlock of the key icon, one colour (`#3d6b8a`), no tile, no label - footer mark of `oradba.pptx` |
| `assets/logo/oradba-mark-white.svg` | SVG | scalable | Same mark in white - divider slides (`Section` / `Salutation` gradient) |
| `assets/logo/oradba-mark-512.png`, `oradba-mark-white-512.png` | PNG | 429x512 | Mark raster sizes (`rsvg-convert -h 512`), read by the PPTX generator |
| `assets/logo/kb-logo-brain-nodes.svg` | SVG | scalable | Knowledge Base logo - brain + knowledge-node ring + DB cylinder (prominent, e.g. deck title) |
| `assets/logo/kb-logo-brain-db.svg` | SVG | scalable | KB logo variant - brain over DB cylinder |
| `assets/logo/kb-logo-neural-hub.svg` | SVG | scalable | KB logo variant - neural hub motif |
| `assets/logo/kb-logo-180.png` | PNG | 180x180 | kb.oradba.ch iOS homescreen icon |

> **SVG text:** Text in `oradba-logo*` SVGs is converted to paths via `rsvg-convert + pdftocairo`;
> path-only, safe for print/embroidery/large-format without font dependencies.
> **White vs color:** `oradba-logo-white.svg` is a MONOCHROME white silhouette - on a dark
> background its internal detail (cylinder rings at low opacity, wordmark) collapses to a flat
> white shape. Use it only for small marks or where a single-color logo is required. For a
> prominent logo on dark, use the COLOR `oradba-logo.svg` (it carries its own dark rounded-rect
> background) or a `kb-logo-*` variant.
> **Note on 512px PNG:** Upscaled from the 144px source PNG using LANCZOS resampling.
> For print-quality output, render the SVG at target resolution instead.

---

## Color Tokens

| Token | Hex | Name | Use |
|---|---|---|---|
| `bg_dark` | `#1E3446` | Dark Slate Blue | Header, OG background, dark surfaces |
| `bg_mid` | `#3D6B8A` | Warm Steel Blue | Primary accent, links, cylinder body |
| `ice_light` | `#A8C8D8` | Ice Blue | Light accent, dark-mode primary |
| `white` | `#F0F5F8` | Near White | Text on dark bg, light surface |
| `surface_dark` | `#1A2D3F` | Dark Surface | Dark mode page bg |
| `ring_light` | `#82AAC3` | Ring Light | Cylinder ring 1 |
| `ring_mid` | `#6496B4` | Ring Mid | Cylinder ring 2 |
| `ring_dark` | `#5082A0` | Ring Dark / Bottom Rim | Cylinder ring 3 |
| `success` | `#00885A` | Success | Semantic: safe, compliant |
| `warning` | `#EF6C00` | Warning | Semantic: elevated risk |
| `critical` | `#C62828` | Critical | Semantic: breach, failure |
| `muted` | `#A0B9C8` | Muted | Secondary text, captions |

### Color Token Files

| File | Format | Use |
|---|---|---|
| `assets/colors/oradba-colors.css` | CSS custom properties | Web projects, MkDocs |
| `assets/colors/oradba-colors.scss` | SCSS variables | SCSS/Sass projects |
| `assets/colors/oradba-palette.py` | Python dict + RGB tuples | Pillow, matplotlib, OG image scripts |
| `assets/colors/oradba-palette.json` | JSON tokens | JS projects, design tools |

---

## Diagrams & Visualizations

- **Excalidraw:** see `excalidraw-palette.md` for copy-paste color values and element combinations
- **Mermaid:** classDefs in `../../references/oradba-brand.md` (Section 6)
- **matplotlib/Pillow:** `ORADBA_PALETTE` dict in `assets/colors/oradba-palette.py`

---

## Templates (Source of Truth)

All OraDBA brand templates live in `templates/` in this directory. Consumers read them
here (submodule, release artefact or the checkout path) - never copy them into another repo.

| File | Format | Use |
|---|---|---|
| `templates/oradba.pptx` | PowerPoint | Presentation template: same 16:9 master, 13 layout names and placeholders as the canonical Accenture template, Open Sans, OraDBA gradients, padlock mark, footer `© <year> OraDBA · oradba.ch` |
| `templates/oradba.docx` | Word/Pandoc | Document template with OraDBA palette |
| `templates/oradba_no_gradient.docx` | Word/Pandoc | Variant without gradient header |
| `templates/oradba.tex` | LaTeX/Pandoc | LaTeX template with OraDBA colors |
| `templates/pandoc_reference.pptx` | PowerPoint/Pandoc | Pandoc style reference (OraDBA palette) |

### oradba.pptx with talk

`talk assemble` (ai-toolkit, oradba-pytools >= 0.56.0) builds on this template with
`brand: oradba` in `talk.yaml` (or `TALK_BRAND=oradba`, or `pptx_template:` pointing here).
Layouts are picked by name, so recipes, modules and `sec-core report --slides` work
unchanged on both brands. The template is generated - never edit it by hand:

```bash
# in the private accenture-brand checkout (reads the canonical Accenture template)
python3 tools/make_oradba_pptx.py   # writes ../oradba-brand/oradba/templates/oradba.pptx
```

The output is reproducible (same inputs, same md5); talk lists the md5 of each released
template as canonical. A new revision therefore needs a matching md5 in
`ai-toolkit/pytools/src/oradba_talk/brands.py`. PDF/PNG export and the fit check need the
static Open Sans TTFs: `make fonts` in this repo.

---

## Contrast Rules

| Text | Background | Status |
|---|---|---|
| `#FFFFFF` | `#1E3446` | OK |
| `#FFFFFF` | `#3D6B8A` | OK |
| `#1E3446` | `#A8C8D8` | OK |
| `#1E3446` | `#F0F5F8` | OK |
| `#FFFFFF` | `#A8C8D8` | Avoid - too low contrast |
