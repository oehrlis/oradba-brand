# CLAUDE.md - oradba-brand

## Purpose

Single source of truth for **OraDBA-owned** brand assets (logos, colour tokens,
Open-Sans document templates). Extracted from `ai-toolkit/shared/brand`
(G2 repo-entflechtung, Phase 1). As of v2.0.0 the licensed Accenture fonts have
been split out to the private `accenture-brand` repo. Consumers use submodule or
release artefact, never copy.

## Host

GitHub primary, **public-capable** (community/OraDBA per G2 host model). The tree
is font-free and OraDBA-only, and the licensed fonts were purged from git history
in v2.1.0 (`git filter-repo`) - no licensed assets remain in any revision. Do not
add anything Accenture-licensed here. See `NOTICE`.

## Structure

- `oradba/assets/` - logos, colour tokens (OraDBA blue)
- `oradba/templates/` - Pandoc/Word/PowerPoint templates (Open Sans)
- `references/oradba-brand.md` - full style guide

## Companion repo

`accenture-brand` (private) holds the Accenture assets (licensed Graphik/GT-Sectra
fonts, Accenture colours, slide masters) and the template generators (`tools/`)
that read the private Accenture master. A consumer picks the submodule matching
the output brand it produces. Never copy assets between the two.

## Conventions

- SemVer in `VERSION`; tag every release `vX.Y.Z`; update `CHANGELOG.md`
- Markdown: markdownlint MD001-MD053, line length 120
- Consumers pin to a tag, never to `main`
