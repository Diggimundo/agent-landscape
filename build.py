#!/usr/bin/env python3
"""Build the Agent Landscape static site from data/products.json.

Usage:  python3 build.py
Output: docs/index.html  (single self-contained page, no external assets)

The data file is the source of truth; this script only renders it.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "products.json"
OUT = ROOT / "docs" / "index.html"
REPO_URL = "https://github.com/Diggimundo/agent-landscape"
DATA_URL = REPO_URL + "/blob/main/data/products.json"

CSS = """
:root{
  --bg:#f5f7f4; --surface:#ffffff; --surface-2:#eef1ec;
  --ink:#182119; --ink-2:#43524a; --line:#d5dcd2;
  --accent:#0b6b52; --accent-ink:#ffffff; --chip:#e2ede6; --chip-ink:#274b3d;
  --star:#8a6d1a; --shadow:0 1px 2px rgba(24,33,25,.05),0 8px 24px -18px rgba(24,33,25,.35);
  --focus:#0b6b52;
}
@media (prefers-color-scheme: dark){
  :root{
    --bg:#0f1411; --surface:#171e19; --surface-2:#1e2821;
    --ink:#e7ede8; --ink-2:#a7b8ac; --line:#2c3a30;
    --accent:#45cf9f; --accent-ink:#0c1712; --chip:#223129; --chip-ink:#b9d8c6;
    --star:#d9b64a; --shadow:0 1px 2px rgba(0,0,0,.4),0 10px 26px -18px rgba(0,0,0,.8);
    --focus:#45cf9f;
  }
}
*{box-sizing:border-box}
html{scrollbar-color:var(--line) var(--bg)}
body{
  margin:0; background:var(--bg); color:var(--ink);
  font-family:ui-sans-system,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  font-size:16px; line-height:1.55;
  -webkit-font-smoothing:antialiased;
}
::selection{background:var(--accent); color:var(--accent-ink)}
a{color:var(--accent); text-decoration-thickness:1px; text-underline-offset:2px}
a:hover{text-decoration-thickness:2px}
:focus-visible{outline:2px solid var(--focus); outline-offset:2px; border-radius:4px}

header.site{
  max-width:1180px; margin:0 auto; padding:2.6rem 1.25rem 0;
}
h1{
  font-size:clamp(1.9rem,4.5vw,2.9rem); line-height:1.08; letter-spacing:-0.03em;
  margin:0 0 .55rem; font-weight:750; text-wrap:balance;
}
.lede{max-width:68ch; color:var(--ink-2); margin:0 0 1.1rem; font-size:1.05rem}
.counts{font-variant-numeric:tabular-nums; color:var(--ink-2); font-size:.95rem; margin:0 0 1.6rem}
.counts strong{color:var(--ink); font-weight:650}

.controls{
  position:sticky; top:0; z-index:10;
  background:color-mix(in srgb, var(--bg) 92%, transparent);
  backdrop-filter:blur(10px);
  border-bottom:1px solid var(--line);
}
.controls-inner{max-width:1180px; margin:0 auto; padding:.85rem 1.25rem .95rem}
.searchrow{display:flex; flex-wrap:wrap; gap:.6rem; align-items:center}
input[type=search]{
  flex:1 1 260px; padding:.62rem .85rem; font:inherit; font-size:1rem;
  color:var(--ink); background:var(--surface); border:1px solid var(--line);
  border-radius:10px; caret-color:var(--accent);
}
input[type=search]::placeholder{color:var(--ink-2)}
select{
  padding:.62rem .6rem; font:inherit; color:var(--ink);
  background:var(--surface); border:1px solid var(--line); border-radius:10px;
}
.depthswitch{display:flex; border:1px solid var(--line); border-radius:10px; overflow:hidden}
.depthswitch button{
  font:inherit; padding:.6rem .85rem; border:0; background:var(--surface);
  color:var(--ink-2); cursor:pointer;
}
.depthswitch button[aria-pressed="true"]{background:var(--accent); color:var(--accent-ink); font-weight:600}
.chips{display:flex; flex-wrap:wrap; gap:.45rem; margin-top:.7rem}
.chip{
  font:inherit; font-size:.88rem; padding:.32rem .7rem; border-radius:999px;
  border:1px solid var(--line); background:var(--chip); color:var(--chip-ink); cursor:pointer;
}
.chip .n{font-variant-numeric:tabular-nums; opacity:.75}
.chip[aria-pressed="true"]{background:var(--accent); border-color:var(--accent); color:var(--accent-ink)}
.chip[aria-pressed="true"] .n{opacity:.85}

main{max-width:1180px; margin:0 auto; padding:1.4rem 1.25rem 3rem}
.grid{
  display:grid; gap:1rem;
  grid-template-columns:repeat(auto-fill,minmax(min(330px,100%),1fr));
}
.card{
  background:var(--surface); border:1px solid var(--line); border-radius:14px;
  box-shadow:var(--shadow); padding:1.05rem 1.1rem 1rem;
  display:flex; flex-direction:column; gap:.55rem;
}
.card h2{font-size:1.18rem; letter-spacing:-0.015em; margin:0; font-weight:680; text-wrap:balance}
.card p{margin:0; color:var(--ink-2); font-size:.96rem}
.meta{display:flex; flex-wrap:wrap; gap:.4rem .55rem; align-items:center; font-size:.85rem}
.tag{
  background:var(--chip); color:var(--chip-ink); border-radius:6px; padding:.12rem .5rem;
  font-size:.8rem; font-weight:550;
}
.depth{font-size:.8rem; font-weight:650; letter-spacing:.01em}
.depth.full{color:var(--accent)}
.depth.scan{color:var(--ink-2)}
.stars{font-variant-numeric:tabular-nums; color:var(--star); font-weight:600}
.facts{font-variant-numeric:tabular-nums; color:var(--ink-2)}
.links{display:flex; flex-wrap:wrap; gap:.35rem .9rem; margin-top:auto; padding-top:.35rem; font-size:.92rem}
.sources{border-top:1px solid var(--line); padding-top:.55rem; font-size:.88rem}
.sources span{display:block; color:var(--ink-2); margin-bottom:.25rem}
.sources ul{margin:0; padding-left:1.05rem}
.sources li{margin:.15rem 0}
.empty{
  display:none; text-align:center; color:var(--ink-2);
  padding:3.5rem 1rem; border:1px dashed var(--line); border-radius:14px;
}
.empty.show{display:block}
footer.site{
  border-top:1px solid var(--line); color:var(--ink-2); font-size:.92rem;
}
footer.site .inner{max-width:1180px; margin:0 auto; padding:1.4rem 1.25rem 2.4rem}
@media (max-width:560px){
  header.site{padding-top:1.8rem}
  .depthswitch button{padding:.6rem .6rem}
}
"""

JS = """
const cards=[...document.querySelectorAll('.card')];
const chips=[...document.querySelectorAll('.chip')];
const depthBtns=[...document.querySelectorAll('.depthswitch button')];
const search=document.getElementById('q');
const sortSel=document.getElementById('sort');
const grid=document.getElementById('grid');
const shown=document.getElementById('shown');
const empty=document.getElementById('empty');
let activeClass='all', activeDepth='all';
function apply(){
  const q=search.value.trim().toLowerCase();
  let n=0;
  for(const c of cards){
    const okClass=activeClass==='all'||c.dataset.classes.split(' ').includes(activeClass);
    const okDepth=activeDepth==='all'||c.dataset.depth===activeDepth;
    const okQ=!q||c.dataset.search.includes(q);
    const show=okClass&&okDepth&&okQ;
    c.style.display=show?'':'none';
    if(show)n++;
  }
  shown.textContent=n;
  empty.classList.toggle('show',n===0);
  const vis=cards.filter(c=>c.style.display!=='none');
  vis.sort((a,b)=>{
    if(sortSel.value==='stars')return (parseInt(b.dataset.stars||'-1')-parseInt(a.dataset.stars||'-1'))||a.dataset.name.localeCompare(b.dataset.name);
    if(sortSel.value==='name-desc')return b.dataset.name.localeCompare(a.dataset.name);
    return a.dataset.name.localeCompare(b.dataset.name);
  });
  for(const c of vis)grid.appendChild(c);
}
chips.forEach(ch=>ch.addEventListener('click',()=>{
  activeClass=ch.dataset.class;
  chips.forEach(x=>x.setAttribute('aria-pressed',x===ch?'true':'false'));
  apply();
}));
depthBtns.forEach(b=>b.addEventListener('click',()=>{
  activeDepth=b.dataset.depth;
  depthBtns.forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));
  apply();
}));
search.addEventListener('input',apply);
sortSel.addEventListener('change',apply);
apply();
"""


def esc(s):
    return html.escape(str(s), quote=True)


def card(p):
    classes = p.get("classes") or []
    class_attr = " ".join(c.replace(" ", "-") for c in classes)
    search_blob = " ".join(
        [p["name"], p["one_line"], " ".join(classes), p.get("language") or "", p.get("license") or ""]
    ).lower()
    tags = "".join(f'<span class="tag">{esc(c)}</span>' for c in classes)
    depth_label = "In-depth entry" if p["depth"] == "full" else "Scan-level entry"
    stars = ""
    if p.get("stars") is not None:
        stars = f'<span class="stars" title="GitHub stars, December 2026 snapshot">★ {p["stars"]:,}</span>'
    facts = " · ".join(x for x in [p.get("language"), p.get("license")] if x)
    facts_html = f'<span class="facts">{esc(facts)}</span>' if facts else ""
    links = []
    if p.get("github"):
        links.append(f'<a href="{esc(p["github"])}">GitHub</a>')
    if p.get("website"):
        links.append(f'<a href="{esc(p["website"])}">Website</a>')
    if p.get("docs"):
        links.append(f'<a href="{esc(p["docs"])}">Docs</a>')
    links_html = f'<nav class="links">{"".join(links)}</nav>' if links else ""
    sources_html = ""
    if p.get("sources"):
        items = "".join(
            f'<li><a href="{esc(s["url"])}">{esc(s["title"])}</a></li>' for s in p["sources"]
        )
        sources_html = f'<div class="sources"><span>Coverage</span><ul>{items}</ul></div>'
    return f"""<article class="card" data-name="{esc(p['name'].lower())}" data-classes="{esc(class_attr)}" data-depth="{esc(p['depth'])}" data-stars="{p.get('stars') if p.get('stars') is not None else ''}" data-search="{esc(search_blob)}">
<h2>{esc(p['name'])}</h2>
<p>{esc(p['one_line'])}</p>
<div class="meta">{tags}<span class="depth {esc(p['depth'])}">{depth_label}</span>{stars}{facts_html}</div>
{sources_html}
{links_html}
</article>"""


def main():
    doc = json.loads(DATA.read_text(encoding="utf-8"))
    products = doc["products"]
    meta = doc.get("meta", {})
    snapshot = meta.get("snapshot", "December 2026")
    full = [p for p in products if p["depth"] == "full"]
    scan = [p for p in products if p["depth"] == "scan"]
    from collections import Counter

    class_counts = Counter()
    for p in products:
        for c in p.get("classes") or []:
            class_counts[c] += 1
    chips = [("all", "All classes", len(products))]
    for c in sorted(class_counts):
        chips.append((c.replace(" ", "-"), c, class_counts[c]))
    chips_html = "".join(
        f'<button class="chip" data-class="{esc(slug)}" aria-pressed="{"true" if slug == "all" else "false"}">{esc(label)} <span class="n">{n}</span></button>'
        for slug, label, n in chips
    )
    cards_html = "\n".join(card(p) for p in products)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Agent Landscape — a descriptive catalog of AI agent tools</title>
<meta name="description" content="A neutral, descriptive catalog of AI agent homes, harnesses, orchestrators, control planes and related tools surveyed in {esc(snapshot)}. No scores, no rankings — just what each tool is, with links to sources.">
<style>{CSS}</style>
</head>
<body>
<header class="site">
<h1>Agent Landscape</h1>
<p class="lede">A descriptive catalog of the AI-agent tools surveyed in {esc(snapshot)} — agent homes,
harnesses, terminal orchestrators, GUI cockpits, control planes, meta-harnesses, memory
components, gateways and bot workspaces. Each entry says what the tool is and links to its
own project pages and to public coverage. There are no scores, rankings or recommendations.</p>
<p class="counts"><strong>{len(products)} entries</strong> — {len(full)} researched in depth, {len(scan)} recorded at scan level.
Star counts are a {esc(snapshot)} snapshot and a popularity indicator only.</p>
</header>
<div class="controls">
  <div class="controls-inner">
    <div class="searchrow">
      <input type="search" id="q" placeholder="Search names, descriptions, languages…" aria-label="Search the catalog">
      <div class="depthswitch" role="group" aria-label="Filter by research depth">
        <button data-depth="all" aria-pressed="true">All</button>
        <button data-depth="full" aria-pressed="false">In-depth</button>
        <button data-depth="scan" aria-pressed="false">Scan-level</button>
      </div>
      <select id="sort" aria-label="Sort entries">
        <option value="name">Name A–Z</option>
        <option value="name-desc">Name Z–A</option>
        <option value="stars">Stars, high to low</option>
      </select>
    </div>
    <div class="chips" role="group" aria-label="Filter by class">{chips_html}</div>
  </div>
</div>
<main>
  <p class="counts" aria-live="polite">Showing <strong id="shown">{len(products)}</strong> of {len(products)} entries</p>
  <div class="grid" id="grid">
{cards_html}
  </div>
  <div class="empty" id="empty">No entries match the current search and filters.</div>
</main>
<footer class="site">
  <div class="inner">
    <p>Data: <a href="{DATA_URL}">data/products.json</a> in the
    <a href="{REPO_URL}">Diggimundo/agent-landscape</a> repository — contributions and
    corrections are welcome by pull request. Content is licensed
    <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.
    Star counts were recorded in {esc(snapshot)} and change over time; check the
    linked repositories for current figures.</p>
  </div>
</footer>
<script>{JS}</script>
</body>
</html>
"""
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT} ({len(page):,} bytes, {len(products)} entries)")


if __name__ == "__main__":
    main()
