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
tag: ## Create and push the release tag vX.Y.Z (needs clean tree)
	@git diff --quiet || { echo "ERROR: working tree not clean" >&2; exit 1; }
	git tag -a "v$(VERSION)" -m "oradba-brand v$(VERSION)"
	@echo "created tag v$(VERSION) - push with: git push origin v$(VERSION)"
