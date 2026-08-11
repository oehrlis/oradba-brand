# oradba-brand

Single source of truth for OraDBA/Accenture brand assets: logos, colour tokens,
document templates, and licensed fonts. Consumed by all OraDBA projects via git
submodule or release artefact - **never by copy**.

> Private repository. Contains commercially licensed Accenture fonts (Graphik,
> GT-Sectra) - see [`NOTICE`](NOTICE). Do not make public or redistribute.

## Contents

```text
brand/oradba/
  assets/logo/       OraDBA logos + KB logos (SVG + PNG)
  assets/colors/     colour tokens (css, scss, json, py)
  fonts/             licensed fonts (Graphik, GT-Sectra) - Accenture
  templates/         Pandoc/Word/PowerPoint templates (oradba.tex, .docx, .pptx)
  make_oradba_*.py   template generators
references/          full brand style guide
```

## How to consume

### Git submodule (PDF builders, ai-toolkit)

Pin to a release tag; assets are then available under the submodule path.

```bash
git submodule add git@github.com:oehrlis/oradba-brand.git shared/brand
cd shared/brand && git checkout v1.0.0 && cd -
git submodule update --init --recursive
```

Fonts live at `shared/brand/brand/oradba/fonts/`, templates at
`shared/brand/brand/oradba/templates/`.

### Release artefact (docker-pandoc)

For image builds that bake fonts in, pull the versioned font pack from the GitHub
release instead of nesting a submodule:

```bash
make package            # builds dist/oradba-fonts-<version>.tar.gz locally
# or in CI: download the asset from the oradba-brand GitHub release
```

## Versioning

SemVer in [`VERSION`](VERSION); see [`CHANGELOG.md`](CHANGELOG.md). Consumers pin
to a tag, never to `main`.

## Phase 2 (planned)

A font-free OraDBA brand variant that does not depend on Accenture-licensed fonts,
so the OraDBA-owned brand can live in a public repo. Tracked in
`~/notes/projects/repo-entflechtung.md`.
