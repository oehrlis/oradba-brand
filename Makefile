# Makefile - oradba-brand
# Single source of truth for OraDBA-owned brand assets (font-free, OraDBA-only).

SHELL        := /usr/bin/env bash
VERSION      := $(shell cat VERSION)

.DEFAULT_GOAL := help

.PHONY: help
help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	  awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'

.PHONY: lint
lint: ## Lint markdown (fails on findings)
	@if ! command -v markdownlint >/dev/null 2>&1; then \
	  echo "ERROR: markdownlint not found - nothing was checked. Install: npm install -g markdownlint-cli" >&2; \
	  exit 1; \
	fi
	markdownlint --config .markdownlint.json '**/*.md'

.PHONY: tag
tag: ## Create and push the release tag vX.Y.Z; NO_PUSH=1 to keep local
	@git diff --quiet || { echo "ERROR: working tree not clean" >&2; exit 1; }
	@if git rev-parse "v$(VERSION)" >/dev/null 2>&1; then \
	  echo "ERROR: tag v$(VERSION) already exists" >&2; exit 1; \
	fi
	git tag -a "v$(VERSION)" -m "oradba-brand v$(VERSION)"
	@echo "created tag v$(VERSION)"
	# Push by explicit name only - never --tags/--follow-tags, which would also
	# push the 4 purged-history tags (v0.2.0 v0.13.0 v0.19.1 v0.19.3).
	@if [ -n "$(NO_PUSH)" ]; then \
	  echo "NO_PUSH set - not pushed. To push manually:"; \
	  echo "  git push origin $(shell git rev-parse --abbrev-ref HEAD)"; \
	  echo "  git push origin v$(VERSION)"; \
	else \
	  BRANCH=$$(git rev-parse --abbrev-ref HEAD); \
	  git push origin "$${BRANCH}" && git push origin "v$(VERSION)" \
	    && echo "pushed: $${BRANCH} + v$(VERSION)" \
	    || { echo "ERROR: push failed - tag is local only. Run: git push origin $${BRANCH} && git push origin v$(VERSION)" >&2; exit 1; }; \
	fi
