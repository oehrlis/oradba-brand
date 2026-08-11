# Makefile - oradba-brand
# Single source of truth for OraDBA/Accenture brand assets.

SHELL        := /usr/bin/env bash
VERSION      := $(shell cat VERSION)
BRAND_DIR    := brand/oradba
FONTS_DIR    := $(BRAND_DIR)/fonts
DIST         := dist
FONT_PACK    := $(DIST)/oradba-fonts-$(VERSION).tar.gz

.DEFAULT_GOAL := help

.PHONY: help
help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	  awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'

.PHONY: lint
lint: ## Lint markdown
	@command -v markdownlint >/dev/null 2>&1 && markdownlint '**/*.md' || \
	  echo "markdownlint not installed - skipping"

.PHONY: package
package: $(FONT_PACK) ## Build the font pack release artefact
	@echo "built $(FONT_PACK)"

$(FONT_PACK): $(wildcard $(FONTS_DIR)/*)
	@mkdir -p $(DIST)
	@tar -czf $@ -C $(BRAND_DIR) fonts
	@shasum -a 256 $@ | tee $@.sha256

.PHONY: tag
tag: ## Create and push the release tag vX.Y.Z (needs clean tree)
	@git diff --quiet || { echo "ERROR: working tree not clean" >&2; exit 1; }
	git tag -a "v$(VERSION)" -m "oradba-brand v$(VERSION)"
	@echo "created tag v$(VERSION) - push with: git push origin v$(VERSION)"

.PHONY: clean
clean: ## Remove build artefacts
	@rm -rf $(DIST)
