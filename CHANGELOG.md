# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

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
