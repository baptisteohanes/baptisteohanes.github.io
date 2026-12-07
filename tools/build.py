"""Build the static site: wrap each page in src/pages with the shared layout.

Run from the repository root:  python tools/build.py
Each page is written to <slug>/index.html (the home page to index.html).
Macros in page sources:
  {{i:name}}                       Fluent icon from assets/icons.svg
  {{fact}} {{target}} {{measured}} {{est}}   evidence labels
  {{repo}} {{demo}} {{scenarios}} GitHub links, {{article}} the Tech Community blog post
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "pages"
SITE = "https://baptisteohanes.github.io"
BASE = "/agentictradefinance"
REPO = "https://github.com/baptisteohanes/multi-agent-trade-finance-examination"
LINKS = {
    "repo": REPO,
    "demo": REPO,
    "article": "https://techcommunity.microsoft.com/blog/azurearchitectureblog/autonomy-is-a-permission-not-a-prompt/4577802",
    "scenarios": f"{REPO}/blob/main/Demo/docs/scenarios.md",
    "assets": f"{REPO}/tree/main/Assets",
}

# slug, nav label, section class, number, title, lede, description
PAGES = [
    ("", "Home", "s1", None, "Autonomy is a permission, not a prompt", "",
     "Agentic trade-finance examination inside a regulator's boundary: the story, the design, the proof, the trust case and the ask."),
    ("why-act", "Why act", "s1", "01", "Why act now", "Mariam's file, the examiner ceiling and the value at stake.",
     "Why a fictional UAE Islamic bank should act now: the five-day clock, the examiner ceiling and the value at stake."),
    ("design", "Design", "s2", "02", "The design", "Autonomy written as permissions, approvals bound to evidence.",
     "The design of agentic trade-finance examination: non-negotiables, permissions, the workflow, the five agents and signed approvals."),
    ("proof", "Proof", "s3", "03", "The proof", "Mariam's Monday on the live workbench, and the other journeys.",
     "Recorded journeys from the live prototype workbench, measured timings, AML closure, the roadmap and an honest list of what is not real yet."),
    ("trust", "Trust", "s4", "04", "Trust", "Evaluation, kill switch, security, residency and cost.",
     "Model risk, evaluation, security, hallucination, zone resilience, residency, operations and cost for agentic trade-finance examination."),
    ("the-ask", "The ask", "s5", "05", "The ask", "Prove, assist, scale: four decisions to start now.",
     "Phases, the path to production, scorecard and the four decisions that start an agentic trade-finance programme."),
    ("deep-dives", "Deep dives", "sA", None, "Deep dives", "The orchestration, identity, each agent, and signing for audit: one animated flow each.",
     "How it works: Durable orchestration, identity end to end, the six agents, and signing, journal and replay."),
    ("appendix", "Appendix", "sA", None, "Appendix", "Scope, decisions, accountability, Responsible AI, risks, reuse, lessons and sources.",
     "Backup material: scope, twenty design decisions, accountability, Responsible AI, secrets, cost model, risks, reuse, lessons and sources."),
]
CHAPTERS = [p for p in PAGES if p[3]]


def href(slug):
    return f"{BASE}/" if not slug else f"{BASE}/{slug}/"


def icon(name, extra=""):
    return f'<svg class="ic"{extra} aria-hidden="true"><use href="/assets/icons.svg#i-{name}"/></svg>'


def expand(text):
    text = re.sub(r"\{\{i:([a-z_]+)\}\}", lambda m: icon(m.group(1)), text)
    for k, label in (("fact", "Fact"), ("target", "Target"), ("measured", "Measured"), ("est", "Estimate")):
        text = text.replace("{{" + k + "}}", f'<span class="tag {k}">{label}</span>')
    for k, v in LINKS.items():
        text = text.replace("{{" + k + "}}", v)
    return text


def header(slug):
    cur = ' aria-current="page"'
    items = "".join(
        f'<a href="{href(s)}"{cur if s == slug else ""}>{label}</a>'
        for s, label, *_ in PAGES[1:]
    )
    kb_cur = cur if slug == "knowbeforeyougo" else ""
    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"><i></i></div>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="{BASE}/">{icon("globe_location")}<span>Agentic Trade Finance</span></a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="menu"><span class="sr">Menu</span>{icon("text_bullet_list_square")}</button>
    <nav id="menu" class="menu" aria-label="Site">{items}<a class="kb" href="/knowbeforeyougo/"{kb_cur}>Know before you go</a><a href="{LINKS['article']}" title="The article on Tech Community">{icon("book_open")}<span class="sr">The article on Tech Community</span></a><a href="{REPO}" title="Source code on GitHub">{icon("code")}<span class="sr">Source code on GitHub</span></a></nav>
  </div>
</header>"""


def chapter_hero(page):
    slug, _, sec, num, title, lede, _ = page
    parts = "".join(
        f'<a class="{"on" if c[0] == slug else ""}" href="{href(c[0])}">{c[3]} · {c[1]}</a>' for c in CHAPTERS
    )
    crumbs = f"Part {num} of 05" if num else "Agentic Trade Finance · backup"
    numhtml = f'<div class="num" aria-hidden="true">{num}</div>' if num else ""
    style = "" if num else ' style="grid-template-columns:1fr"'
    return f"""<section class="chap">
  <div class="wrap"{style}>
    {numhtml}
    <p class="crumbs">{crumbs}</p>
    <h1>{title}</h1>
    <p>{lede}</p>
    <nav class="parts" aria-label="Parts">{parts}</nav>
  </div>
</section>"""


GO_FURTHER = """<section class="sec alt" aria-labelledby="further">
  <div class="wrap">
    <div class="head"><p class="eyebrow">Go further</p><h2 id="further">Read, explore, run it</h2></div>
    <div class="grid g3 stagger">
      <a class="card link" href="/knowbeforeyougo/"><div class="badge">{{i:globe_location}}</div><h3>Know before you go</h3><p>Trade finance, Islamic finance and UAE regulation: the context to read before the design.</p><span class="go">Open the briefing {{i:arrow_right}}</span></a>
      <a class="card link" href="{{article}}"><div class="badge">{{i:book_open}}</div><h3>The article</h3><p>"Autonomy is a permission, not a prompt": the full design argument, with its tables and references.</p><span class="go">Read on Tech Community {{i:arrow_right}}</span></a>
      <a class="card link" href="{{demo}}"><div class="badge">{{i:code}}</div><h3>The demo</h3><p>The working prototype: workbench, workflow, agents, gateway, infrastructure as code and the scenario tests.</p><span class="go">Open the code {{i:arrow_right}}</span></a>
    </div>
  </div>
</section>"""


def pager(i):
    prev_p = PAGES[i - 1] if i > 0 else None
    next_p = PAGES[i + 1] if i + 1 < len(PAGES) else None
    out = []
    if prev_p:
        out.append(f'<a class="prev" href="{href(prev_p[0])}"><small>Previous</small><b>{prev_p[4] if prev_p[0] else "Home"}</b></a>')
    if next_p:
        out.append(f'<a class="next" href="{href(next_p[0])}"><small>Next</small><b>{next_p[4]}</b></a>')
    return f'<div class="wrap"><nav class="pager" aria-label="Pages">{"".join(out)}</nav></div>'


def footer():
    chapters = "".join(f'<li><a href="{href(c[0])}">{c[3]} · {c[4]}</a></li>' for c in CHAPTERS)
    return f"""<footer class="site-foot">
  <div class="wrap">
    <div class="cols">
      <div>
        <h2>Legal notice</h2>
        <p>A fictional bank, a fictional examiner and synthetic data. Every figure attributed to the bank is invented, and design targets, scenario figures and prototype measurements are labelled where they appear.</p>
        <p>This site reflects the author's own views. It isn't official Microsoft documentation, and it isn't legal, regulatory or Sharia advice. Regulatory points summarise the author's reading of public sources in late 2026; confirm each one with your own Legal, Compliance and Sharia functions. Azure facts, availability and prices change often: check them again before any decision.</p>
        <p>Microsoft, Azure and other Microsoft product names are trademarks of the Microsoft group of companies.</p>
      </div>
      <div>
        <h2>The story</h2>
        <ul><li><a href="{BASE}/">Prologue</a></li>{chapters}<li><a href="{BASE}/deep-dives/">Deep dives</a></li><li><a href="{BASE}/appendix/">Appendix</a></li></ul>
      </div>
      <div>
        <h2>Go further</h2>
        <ul>
          <li><a href="/knowbeforeyougo/">Know before you go</a></li>
          <li><a href="{LINKS['article']}">The article on Tech Community</a></li>
          <li><a href="{LINKS['demo']}">The demo code on GitHub</a></li>
          <li><a href="{LINKS['scenarios']}">The demo scenarios</a></li>
        </ul>
      </div>
    </div>
    <p class="credit">Baptiste Ohanes · Senior Cloud Solution Architect, Microsoft. Illustrations and photographs are AI-generated and have no documentary value; the interview voices are synthetic (Azure AI Speech). Icons: Fluent UI System Icons, Copyright (c) 2020 Microsoft Corporation, MIT License. Animations respect your system's reduced-motion setting.</p>
  </div>
</footer>
<button class="totop" type="button" aria-label="Back to top">{icon("chevron_down")}</button>"""


def asset_version(rel):
    import hashlib
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:10]


def page_html(i, page):
    slug, _, sec, num, title, lede, desc = page
    css_v, js_v = asset_version("assets/css/site.css"), asset_version("assets/js/site.js")
    body = (SRC / f"{slug or 'home'}.html").read_text(encoding="utf-8-sig")
    full_title = title if not slug else f"{title} · Agentic Trade Finance"
    hero = chapter_hero(page) if slug else ""
    further = GO_FURTHER if slug else ""
    url = SITE + href(slug)
    return expand(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="author" content="Baptiste Ohanes">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/cartoon-five-agents.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0D0061">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%230D0061'/%3E%3Cpath d='M8 22 16 8l8 14z' fill='%23D12ACA'/%3E%3C/svg%3E">
<link rel="stylesheet" href="/assets/css/site.css?v={css_v}">
<script src="/assets/js/site.js?v={js_v}" defer></script>
</head>
<body class="{sec}">
{header(slug)}
<main id="main">
{hero}
{body}
{further}
</main>
{pager(i)}
{footer()}
</body>
</html>
""")


def main():
    for i, page in enumerate(PAGES):
        out = ROOT / BASE.strip("/") / (page[0] or "") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page_html(i, page), encoding="utf-8", newline="\n")
        print("wrote", out.relative_to(ROOT))
    write_redirects()


REDIRECT = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Moved</title>
<link rel="canonical" href="{url}"><meta http-equiv="refresh" content="0; url={path}">
<script>location.replace("{path}" + location.hash)</script></head>
<body><p>This page has moved to <a href="{path}">{url}</a>.</p></body></html>
"""


def write_redirects():
    # The site root and the pre-move chapter URLs forward to their new place.
    for page in PAGES:
        out = ROOT / (page[0] or "") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(REDIRECT.format(path=href(page[0]), url=SITE + href(page[0])), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
