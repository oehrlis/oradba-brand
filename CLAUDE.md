# CLAUDE.md - oradba-brand

## Purpose

Single source of truth for **OraDBA-owned** brand assets (logos, colour tokens,
Open-Sans document templates). Extracted from `ai-toolkit/shared/brand`
(G2 repo-entflechtung, Phase 1). As of v2.0.0 the licensed Accenture fonts have
been split out to the private `accenture-brand` repo. Consumers use submodule or
release artefact, never copy.

## Host

GitHub primary. Currently **private**: the working tree is font-free and
OraDBA-only, but the licensed fonts still exist in git history (v1.0.0). The repo
stays private until that history is purged (`git filter-repo` + retag); after
that it can be published. See `NOTICE`.

## Structure

- `oradba/assets/` - logos, colour tokens (OraDBA blue)
- `oradba/templates/` - Pandoc/Word/PowerPoint templates (Open Sans)
- `oradba/make_oradba_*.py` - template generators
- `references/oradba-brand.md` - full style guide

## Companion repo

`accenture-brand` (private) holds the Accenture assets (licensed Graphik/GT-Sectra
fonts, Accenture colours, slide masters). A consumer picks the submodule matching
the output brand it produces. Never copy assets between the two.

## Conventions

- SemVer in `VERSION`; tag every release `vX.Y.Z`; update `CHANGELOG.md`
- Markdown: markdownlint MD001-MD053, line length 120
- Consumers pin to a tag, never to `main`
