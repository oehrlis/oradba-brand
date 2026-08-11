# CLAUDE.md - oradba-brand

## Purpose

Single source of truth for OraDBA/Accenture brand assets (logos, colours,
document templates, licensed fonts). Extracted from `ai-toolkit/shared/brand`
(G2 repo-entflechtung, Phase 1). Consumers use submodule or release artefact,
never copy.

## Host

GitHub primary, **private** (holds commercially licensed Accenture fonts).
See `NOTICE`. Do not publish.

## Structure

- `brand/oradba/assets/` - logos, colour tokens
- `brand/oradba/fonts/` - licensed fonts (Graphik, GT-Sectra)
- `brand/oradba/templates/` - Pandoc/Word/PowerPoint templates
- `brand/oradba/make_oradba_*.py` - template generators
- `references/oradba-brand.md` - full style guide

## Conventions

- SemVer in `VERSION`; tag every release `vX.Y.Z`; update `CHANGELOG.md`
- Markdown: markdownlint MD001-MD053, line length 120
- Consumers pin to a tag, never to `main`
