# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-08-11

### Added

- Initial `oradba-brand` repository, extracted from `ai-toolkit/shared/brand`
  with full git history preserved (`git subtree split`).
- Licensed Accenture fonts (Graphik, GT-Sectra) as single source under
  `brand/oradba/fonts/`.
- Repository scaffolding: `CLAUDE.md`, `README.md`, `Makefile`, `VERSION`,
  `NOTICE`, `.gitignore`.
- Full brand style guide under `references/oradba-brand.md`.
- `make package` target producing `dist/oradba-fonts-<version>.tar.gz` for
  release-artefact consumers (docker-pandoc).

### Context

- Part of G2 repo-entflechtung Phase 1: brand becomes a single source; consumers
  (cpu-patch-tests, ora-db-audit-eng, oci-datasafe-siem, docker-pandoc, ai-toolkit)
  switch from vendored copies to submodule/release artefact.
