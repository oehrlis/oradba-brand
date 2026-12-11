# oradba-brand

Single source of truth for **OraDBA-owned** brand assets: logos, colour tokens,
and Open-Sans document templates. Consumed by OraDBA projects that produce
OraDBA/community output via git submodule or release artefact - **never by copy**.

> This repo is **font-free and OraDBA-only** (blue palette, logos, Open-Sans
> templates). The licensed Accenture fonts moved to the private `accenture-brand`
> repo and were purged from git history in v2.1.0 - see [`NOTICE`](NOTICE).

For **Accenture** deliverables (Graphik, Accenture purple, slide masters) use the
private [`accenture-brand`](https://github.com/oehrlis/accenture-brand) repo.

## Contents

```text
oradba/
  assets/logo/       OraDBA logos + KB logos (SVG + PNG)
  assets/colors/     OraDBA colour tokens (css, scss, json, py)
  templates/         Pandoc/Word/PowerPoint templates (oradba.tex, .docx, .pptx) - Open Sans
references/          full brand style guide
```

The template generators (which read the private Accenture master) live in the
private `accenture-brand` repo under `tools/`; this repo ships only the finished
OraDBA templates.

OraDBA templates use the open-source **Open Sans** typeface (OFL), expected to be
present on the build host (e.g. installed in the docker-pandoc image). No fonts
are bundled here. `make fonts` installs the static Open Sans TTFs (pinned
googlefonts/opensans commit) into `~/Library/Fonts` (Linux: `~/.local/share/fonts`,
override with `FONT_DIR=`). Use the static faces, not the variable font: the
PPTX theme names "Open Sans SemiBold", which only the static set provides.

## How to consume

### Git submodule (PDF builders, ai-toolkit)

Pin to a release tag; assets are then available under the submodule path.

```bash
git submodule add git@github.com:oehrlis/oradba-brand.git shared/brand
cd shared/brand && git checkout v2.0.0 && cd -
git submodule update --init --recursive
```

Templates live at `shared/brand/oradba/templates/`, colours at
`shared/brand/oradba/assets/colors/`, logos at `shared/brand/oradba/assets/logo/`.

## Versioning

SemVer in [`VERSION`](VERSION); see [`CHANGELOG.md`](CHANGELOG.md). Consumers pin
to a tag, never to `main`.

- **v2.1.0**: font history purged (`git filter-repo`); template generators moved
  to `accenture-brand`. Repository is now public-capable.
- **v2.0.0** (breaking): licensed Accenture fonts removed from the tree. Consumers
  that need Graphik must switch their submodule to `accenture-brand`.
- **v1.0.0**: superseded (previously bundled the licensed fonts; purged from history).
