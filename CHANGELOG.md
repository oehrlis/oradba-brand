# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- `oradba/oradba.excalidrawlib`: Excalidraw library with the palette element combinations (primary, secondary,
  callout, success, warning, critical, dark header, muted box, arrow); import described in
  `oradba/excalidraw-palette.md`.

## [2.3.0] - 2026-12-11

### Added

- `oradba/assets/logo/oradba-mark.svg` and `oradba-mark-white.svg` (plus 512 px PNGs): the padlock of the key icon as
  a one-colour mark without tile and label - the footer and divider mark of `oradba.pptx`.
- `make fonts`: installs the static Open Sans TTFs (OFL, googlefonts/opensans, pinned commit) into `~/Library/Fonts`
  (Linux `~/.local/share/fonts`, `FONT_DIR=` to override). The repo stays font-free. The variable font is not enough:
  the PPTX theme names "Open Sans SemiBold", which only the static set has; LibreOffice rendered every title in a
  serif without it.

### Changed

- `oradba.pptx` regenerated from the canonical Accenture template (md5 `63c8fdad...`) by the reworked
  `accenture-brand/tools/make_oradba_pptx.py`, so it can be used 1:1 like the Accenture template - with `talk`
  (`brand: oradba`, oradba-pytools 0.56.0) and `sec-core report --slides --theme oradba`. The 13 layout names,
  placeholders and 16:9 size are unchanged. Footer: the Accenture ">" mark (master, `Section: gradient`,
  `Salutation: gradient`) is replaced by the OraDBA padlock mark, the bare "Copyright" placeholder text now reads
  `© 2026 OraDBA · oradba.ch`. Cover logo from the 512 px PNG (was 192 px), shape names, theme name, document
  properties and thumbnail (was the purple Accenture one) are OraDBA, Graphik panose hints are gone. The file is
  reproducible: same inputs, same md5 (`f28e97df48fb948293a45f30852500a6`) - talk lists it as canonical.
- `oradba/README.md`, `README.md`, `references/oradba-brand.md`, `CLAUDE.md`: how `oradba.pptx` is generated and used
  with talk, `make fonts`.
- PDF template: tables, captions and code blocks (decision D12, ai-toolkit doc templates). Table text is
  `\footnotesize` with a 4 pt column gap and no hyphenation, so header words stay whole instead of breaking after
  one letter. Table captions are small, label bold, colon separator, always above the table. Code blocks (highlighted
  and plain `verbatim`) wrap long lines (fvextra is now loaded unconditionally) and are kept on one page; a block taller
  than 90 percent of the text height flows instead of being clipped. Without `monofont` the template falls back to
  DejaVu Sans Mono, then Liberation Mono, instead of the Latin Modern default.
- DOCX reference docs (`oradba.docx`, `oradba_no_gradient.docx`, `oradba_simple.docx`): layout styles aligned with the
  PDF. Body paragraphs 0/6 pt, list and table cell paragraphs (`Compact`) 0/2 pt, table text 9 pt with bold header row
  that does not wrap and thin rules, `Caption` and `Table Caption` 10 pt grey and not italic (table caption above, kept
  with the table), new `Source Code` style (light grey block, 9 pt, brand monospace, lines kept together). Written by
  `tools/docx_layout_styles.py` in the private `accenture-brand` repo; the generated output is committed here.

- `make tag` now pushes the commit and the new tag by explicit name (`git push
  origin <branch>` and `git push origin v$(VERSION)`). The old target only created
  the tag locally and printed a manual push command. Push is skipped when
  `NO_PUSH=1` is set; in that case the target prints the two commands needed to
  complete the push. Explicit name is used instead of `--tags` or `--follow-tags`
  to avoid pushing the 4 purged-history local tags (v0.2.0, v0.13.0, v0.19.1,
  v0.19.3) that must never reach the remote.

### Removed

- `ppt/authors.xml` in `oradba.pptx`: comment-author list inherited from the Accenture master (names and mail
  addresses of people outside this project, no comment referenced it). The generator now drops it and aborts on any
  Accenture, Graphik or purple remnant before it writes the file.
- `tasks/` is no longer tracked (working notes are kept outside this public repo, now gitignored together with
  `CLAUDE.local.md`, `.claude/aitk.toml`, `prompts/`, `.mcp.json`). Last tracked content:
  `git show 2ae8dcb:tasks/state-2026-09-08.md`.

## [2.2.0] - 2026-09-08

### Added

- `.markdownlint.json` - the config `references/oradba-brand.md` already cited as
  the source of the 120-character limit but that never existed in this repo.
  Byte-identical to the `ai-toolkit` config, so this repo and the consumers that
  embed it as the `shared/brand` submodule lint against one standard. Without it
  `make lint` ran against the markdownlint default of 80 characters and produced
  101 findings, almost all MD013.

### Changed

- `make lint` now separates "tool missing" from "tool found problems". It was a
  single `&& ... || echo "markdownlint not installed - skipping"`, so any
  non-zero markdownlint exit hit the `||`: 101 findings printed "not installed"
  and exited 0. The target had no red state at all, which is why the missing
  config went unnoticed for two releases. It now fails on findings, and reports a
  missing tool separately, naming the install command and the fact that nothing
  was checked.
- `references/oradba-brand.md` markdown conventions: the table rule documented
  `enable` as the way to close a suppression block. `enable` switches on rules
  the config deliberately disables; only `markdownlint-restore` reinstates the
  configured state. The rule now names `restore` and, because markdownlint parses
  these HTML comments everywhere - inline code and fenced blocks included -
  spells the marker names in prose instead of writing out a full comment that
  would act as a live marker mid-document.

### Removed

- All three `markdownlint-disable MD013` blocks (`oradba/README.md`,
  `references/oradba-brand.md` x2). Each wrapped a table only; with
  `MD013 tables: false` and `MD060` off they are redundant. The repo now lints
  clean with zero suppressions.
- 14 em-dashes replaced with hyphen-minus across `references/oradba-brand.md`,
  `oradba/README.md`, and `oradba/excalidraw-palette.md`. The style guide
  requires "hyphen-minus only, never em-dash" two lines above where it broke its
  own rule. No occurrence was a quotation or a proper name, so none were kept.

## [2.1.0] - 2026-08-12

### Changed

- Licensed Accenture fonts **purged from the full git history**
  (`git filter-repo`), not just the working tree - no licensed fonts remain in
  any revision. The repository is now public-capable. A pre-purge safety branch
  was kept temporarily and then deleted.

### Removed

- Template generators (`make_oradba_*.py`) moved to the private `accenture-brand`
  repo (`tools/`) - they read the private Accenture master and embed the
  Accenture colour map, so they must not live in a public repo. This repo now
  ships only the finished OraDBA templates.

### Notes

- Consumers pinned to `v2.0.0` are unaffected (the finished templates and the
  `v2.0.0` tag commit are unchanged by the follow-on `v2.1.0`).

## [2.0.0] - 2026-08-11

### Removed

- **BREAKING:** licensed Accenture fonts (Graphik, GT-Sectra) removed from
  `oradba/fonts/`. They now live in the private `accenture-brand` repository.
  Consumers producing Accenture deliverables (`cpu-patch-tests`,
  `ora-db-audit-eng`) must switch their `shared/brand` submodule to
  `accenture-brand`. OraDBA-output consumers (`ai-toolkit`, `docker-pandoc`,
  `oci-datasafe-siem`) are unaffected - OraDBA templates use Open Sans, which
  is provided by the build host, not this repo.
- `make package` font-pack target and `dist/oradba-fonts-*.tar.gz` artefact
  (there are no fonts to pack).

### Changed

- Repository is now **OraDBA-only** and font-free in the working tree. `NOTICE`,
  `README.md`, `CLAUDE.md` updated accordingly.

### Context

- Part of the G2 repo-entflechtung Phase 1 two-repo brand split. The repo stays
  **private** until the font git-history is purged (`git filter-repo` + retag);
  after that it becomes public-capable.

## [1.0.0] - 2026-08-11

### Added

- Initial `oradba-brand` repository, extracted from `ai-toolkit/shared/brand`
  with full git history preserved (`git subtree split`).
- Licensed Accenture fonts (Graphik, GT-Sectra) as single source under
  `oradba/fonts/`.
- Repository scaffolding: `CLAUDE.md`, `README.md`, `Makefile`, `VERSION`,
  `NOTICE`, `.gitignore`.
- Full brand style guide under `references/oradba-brand.md`.
- `make package` target producing `dist/oradba-fonts-<version>.tar.gz` for
  release-artefact consumers (docker-pandoc).

### Context

- Part of G2 repo-entflechtung Phase 1: brand becomes a single source; consumers
  (cpu-patch-tests, ora-db-audit-eng, oci-datasafe-siem, docker-pandoc, ai-toolkit)
  switch from vendored copies to submodule/release artefact.
