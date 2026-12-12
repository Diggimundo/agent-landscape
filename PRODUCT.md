# Agent Landscape — product context

A public, neutral catalog of the AI-agent tools surveyed in December 2026:
agent homes, harnesses, terminal orchestrators, GUI cockpits, control planes,
meta-harnesses, memory components, gateways and bot workspaces.

- **Audience:** anyone mapping the AI-agent tooling landscape — researchers,
  builders, the open-source community.
- **Job of the site:** find an entry fast (search, filter by class and by
  research depth), read a factual 1–2 line description, follow links to the
  project's own repo/site/docs and to public coverage.
- **Hard constraints:** descriptive only — no scores, rankings, verdicts or
  recommendations anywhere in data or UI. Star counts are a December 2026
  snapshot and are labelled as such. No personal context from the original
  survey.
- **Form:** one static page generated from `data/products.json` by `build.py`;
  no framework, no external assets, works on a phone, light and dark.

## Direction contract

THESIS: a field-guide index, not a leaderboard — the page's one idea is
"every surveyed tool, findable in seconds, described in plain facts."
It refuses the ranked-list / hero-metric arrangement.
OWN-WORLD: green-grey tinted neutrals with one verdigris accent; system
type stack with tabular numerals for data; full borders and offset soft
shadows; class chips as small tinted labels. Recognisable with content
removed by the chip row + ruled card grid.
STORY: the visitor lands, sees the whole landscape's size, narrows by
class/depth/search, reads a card, leaves via the project's own links.
FIRST VIEWPORT: compact header (title, one-line scope, live counts),
then the control row (search, class chips, depth switch, sort), then the
card grid starting immediately — no hero.
FORM: single generated HTML page, code-led build.
FINISH: unreviewed and undocumented is unfinished; this build ends with
the finish review, the verdict, DESIGN.md, and every shipping raster
carrying its provenance.
