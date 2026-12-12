# Agent Landscape

A neutral, descriptive catalog of AI-agent tools surveyed in December 2026:
agent homes, harnesses, terminal orchestrators, GUI cockpits, control planes,
meta-harnesses, memory components, gateways and bot workspaces.

**Browse the catalog:** https://diggimundo.github.io/agent-landscape/

Each entry says what a tool **is** — in one or two factual lines — and links to
its own repository, website and documentation, plus notable public coverage.
The catalog is deliberately flat: **no scores, no rankings, no verdicts, no
recommendations.** It is a map of what exists, not advice on what to use.

## Contents

| Path | What it is |
|---|---|
| `data/products.json` | The catalog data — the single source of truth |
| `build.py` | Renders the static site from the data file |
| `docs/index.html` | The generated site (GitHub Pages serves this folder) |
| `PRODUCT.md` | What the catalog is and is not |

## Data schema

`data/products.json` is a JSON object with a `meta` block and a `products`
array. Each product entry has these fields:

| Field | Type | Meaning |
|---|---|---|
| `name` | string | Display name of the product |
| `slug` | string | Lowercase hyphenated identifier, unique |
| `one_line` | string | Neutral factual description (1–2 sentences): what the product is |
| `classes` | string[] | One or more of: `terminal orchestrator`, `GUI cockpit`, `autonomous agent`, `control plane`, `meta-harness`, `memory component`, `gateway`, `bot workspace`, `other` |
| `depth` | string | `full` = a full research file exists for this product; `scan` = recorded at scan level in a landscape sweep |
| `github` | string \| null | Repository URL |
| `website` | string \| null | Project website |
| `docs` | string \| null | Documentation URL |
| `license` | string \| null | License, SPDX short form where applicable |
| `language` | string \| null | Main implementation language |
| `stars` | integer \| null | GitHub star count **as recorded in December 2026** — a snapshot and a popularity indicator only |
| `sources` | object[] | Up to 3 links to notable public coverage: `{title, url}` |

Fields that could not be sourced are `null` (or an empty array for `sources`)
rather than guessed.

## Contributing

Additions and corrections are welcome by pull request:

1. Edit `data/products.json` — one entry per product, following the schema
   above. Keep `one_line` descriptive and neutral: what the product is, no
   evaluative language, no comparisons.
2. Run `python3 build.py` to regenerate `docs/index.html` and commit both
   files.
3. If you refresh a star count, note the date in your pull request; the
   catalog treats stars as a dated snapshot, not a live figure.

## License

Content (the catalog data and site text) is licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — see `LICENSE`.
The build script is provided under the same terms for simplicity.
