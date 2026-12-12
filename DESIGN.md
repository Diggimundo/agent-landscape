# Agent Landscape — design system

One generated page (`docs/index.html`, produced by `build.py`). No external
assets, no webfonts, no JavaScript dependencies.

## Palette (CSS custom properties on `:root`)

Restrained strategy: green-grey tinted neutrals + one verdigris accent.
Light is the default; dark follows `prefers-color-scheme`.

| Token | Light | Dark | Role |
|---|---|---|---|
| `--bg` | `#f5f7f4` | `#0f1411` | page ground |
| `--surface` | `#ffffff` | `#171e19` | cards, controls |
| `--ink` | `#182119` | `#e7ede8` | primary text |
| `--ink-2` | `#43524a` | `#a7b8ac` | secondary text |
| `--line` | `#d5dcd2` | `#2c3a30` | borders, rules |
| `--accent` | `#0b6b52` | `#45cf9f` | links, active controls |
| `--chip` / `--chip-ink` | `#e2ede6` / `#274b3d` | `#223129` / `#b9d8c6` | class tags, filter chips |
| `--star` | `#8a6d1a` | `#d9b64a` | star counts (data only) |

## Type

System sans stack (`ui-sans-system, system-ui, …`). Headings use tight
tracking (−0.03em display, −0.015em card titles) and balanced wrapping.
Star counts, counts and license/language facts use tabular numerals.

## Components

- **Sticky control bar:** search field, depth switch (All / In-depth /
  Scan-level), sort select, class filter chips with per-class counts.
  Translucent background with backdrop blur over the scrolling grid.
- **Card:** full 1px border, 14px radius, offset soft shadow. Contents:
  name, neutral description, class tags, depth label (accent for in-depth,
  muted for scan-level), star snapshot, language · license, optional
  Coverage list, project links pinned to the card foot.
- **Grid:** `repeat(auto-fill, minmax(min(330px, 100%), 1fr))`, 1rem gap;
  single column on phones.

## Interaction

Client-side filtering only (search text, one class at a time, depth,
sort by name or stars). Live "Showing N of M" count, a dashed empty-state
panel when nothing matches, `:focus-visible` rings in the accent colour,
themed text selection.
