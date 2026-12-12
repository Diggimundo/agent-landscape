#!/usr/bin/env python3
"""Wave 5 catalog apply: flip 7 scan->full, refresh Buzz stars, add 18 new full entries.
Neutral data only. Run inside the Dell clone of agent-landscape."""
import json, sys

path = "data/products.json"
d = json.load(open(path))
items = d["products"]
by_slug = {i["slug"]: i for i in items}

flips = ["opencode", "github-spec-kit", "openspec", "buzz", "khoj", "specweave", "pullboard"]
for s in flips:
    e = by_slug.get(s)
    assert e, f"missing {s}"
    assert e["depth"] == "scan", f"{s} not scan: {e['depth']}"
    e["depth"] = "full"
by_slug["buzz"]["stars"] = 38060

def entry(name, slug, one_line, classes, github=None, website=None, docs=None,
            license=None, language=None, stars=None):
    return {"name": name, "slug": slug, "one_line": one_line, "classes": classes,
            "depth": "full", "github": github, "website": website, "docs": docs,
            "license": license, "language": language, "stars": stars, "sources": []}

new = [
    entry("DeepSeek Harness", "deepseek-harness",
          "Coding-agent harness from DeepSeek AI that composes an agent from plugins around an event-sourced session core; model-neutral.",
          ["meta-harness"], "https://github.com/deepseek-ai/deepseek-harness", None, None, "MIT", "TypeScript", 293662),
    entry("Prime Agent", "prime-agent",
          "Self-improving agent harness from Prime Intellect for coding workflows and long-running autonomous tasks; refinements are kept as versioned supplemental state.",
          ["meta-harness"], "https://github.com/PrimeIntellect-ai/prime-agent", None, None, "MIT", "Rust", 23099),
    entry("OpenSquilla", "opensquilla",
          "Self-hosted personal agent with a modular core, sandboxed tool execution, file-based memory and a learned model router.",
          ["autonomous agent"], "https://github.com/TokenRhythm/opensquilla", "https://opensquilla.ai", None, "Apache-2.0", "Python", 7182),
    entry("DeerFlow", "deerflow",
          "SuperAgent harness from ByteDance with sandboxes, memory, skills and sub-agent orchestration; version 2.0 is a full rewrite of the original deep-research codebase.",
          ["meta-harness"], "https://github.com/bytedance/deer-flow", "https://deerflow.tech", None, "MIT", "Python", 86379),
    entry("GenericAgent", "genericagent",
          "Self-evolving computer-use agent that grows a library of skills and procedures in its memory layer as it works.",
          ["autonomous agent"], "https://github.com/lsdefine/GenericAgent", None, None, "MIT", "Python", 14558),
    entry("Happy", "happy",
          "Mobile and web client for steering coding-agent sessions from a phone, with an optional self-hosted relay server.",
          ["GUI cockpit"], "https://github.com/slopus/happy", None, None, "MIT", "TypeScript", 25051),
    entry("Cindy", "cindy",
          "Desktop application from XD Inc. that hosts multiple agent harnesses behind one interface; the clients are open source, the backend is not.",
          ["GUI cockpit"], "https://github.com/makecindy/cindy", None, None, "Apache-2.0", None, 11196),
    entry("tuios", "tuios",
          "Terminal workspace that tracks the state of multiple coding agents and routes approvals through an inbox.",
          ["terminal orchestrator"], "https://github.com/Gaurav-Gosain/tuios", None, None, "MIT", "Go", 6960),
    entry("hapi", "hapi",
          "Self-hosted tool for controlling coding agents from a phone, with approval prompts answerable in chat.",
          ["GUI cockpit"], "https://github.com/tiann/hapi", None, None, "AGPL-3.0", "TypeScript", 5607),
    entry("Zeron", "zeron",
          "Desktop and mobile client for running and supervising coding agents, synchronised through an account cloud.",
          ["GUI cockpit"], "https://github.com/zeronsh/zeron", None, None, "MIT", "Rust", 3918),
    entry("GBrain", "gbrain",
          "Shared memory for agents over plain Markdown notes, with wikilinks and frontmatter compiled into a typed knowledge graph.",
          ["memory component"], "https://github.com/garrytan/gbrain", None, None, "MIT", "TypeScript", 34234),
    entry("EverOS", "everos",
          "Memory system for agents that distils conversations into structured, retrievable memory; offered as an API, a library and an MCP server.",
          ["memory component"], "https://github.com/EverMind-AI/EverOS", None, None, "Apache-2.0", "Python", 14085),
    entry("MemOS", "memos",
          "Memory operating system for agents, providing unified memory storage, retrieval and scheduling across tasks.",
          ["memory component"], "https://github.com/MemTensor/MemOS", None, None, "Apache-2.0", "Python", 12623),
    entry("Honcho", "honcho",
          "Memory and user-modelling service for agents that builds representations of users from conversation history.",
          ["memory component"], "https://github.com/plastic-labs/honcho", None, None, "AGPL-3.0", "Python", 8469),
    entry("MemPalace", "mempalace",
          "Verbatim long-term memory store for agents that keeps full conversation text and retrieves it without LLM summarisation.",
          ["memory component"], "https://github.com/MemPalace/mempalace", None, None, "MIT", "Python", 60915),
    entry("LoopX", "loopx",
          "Harness-neutral control plane for long-running agents: work quotas, quality receipts bound to diffs, and reviewer workflows.",
          ["control plane"], "https://github.com/loopx-project/loopx", None, None, "Apache-2.0", "Python", 6849),
    entry("BitFun", "bitfun",
          "Desktop agent with coding modes and a Personal Assistants subsystem: per-assistant workspaces, persona files, memory and scheduled routines.",
          ["autonomous agent"], "https://github.com/openBitFun/OpenBitFun", None, None, "MIT", "Rust", 4799),
    entry("Obsidian", "obsidian",
          "Local-first Markdown knowledge application with a large community plugin ecosystem; notes are plain files, the core application is closed source.",
          ["other"], None, "https://obsidian.md", None, "Proprietary", None, None),
]

for e in new:
    assert e["slug"] not in by_slug, f"dup {e['slug']}"
    items.append(e)

json.dump(d, open(path, "w"), ensure_ascii=False, indent=1)
full = sum(1 for i in items if i["depth"] == "full")
scan = sum(1 for i in items if i["depth"] == "scan")
print(f"total {len(items)} full {full} scan {scan}")
