#!/usr/bin/env python3
"""Build the Soma static site from the curriculum markdown.

Usage:  python3 build.py [--src /workspace/soma] [--base-url https://mhccog.github.io/soma/]
Reads  <src>/backbone.md and the module files it links (modules/NN-slug.md).
Writes index.html, guide.html, module-NN.html, assets/*, sw.js, manifest into this folder.
Only files linked from the backbone are published: other files in <src> are ignored.
"""
import argparse, hashlib, html, json, os, re, sys, datetime
import markdown
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
from diagrams import ICONS, HUES, DIAGRAMS, icon

HERE = os.path.dirname(os.path.abspath(__file__))
LINKS = {
    "Read the Room": "https://mhccog.github.io/read-the-room/",
    "Read Anyone": "https://mhccog.github.io/read-anyone/",
    "Read & Connect": "https://mhccog.github.io/behavior-ops/",
}
FLAGS = {"🚩": ("myth", "Myth"), "⚠️": ("contested", "Contested"), "🧪": ("untested", "Untested"),
         "✅": ("solid", "Solid"), "🔁": ("replication", "Replication")}

def md(text, inline=False):
    h = markdown.markdown(text, extensions=["tables", "sane_lists", "fenced_code"])
    if inline:
        h = re.sub(r"^<p>|</p>$", "", h.strip())
    return h

def esc(s): return html.escape(s, quote=True)

def link_out(h):
    for name, url in LINKS.items():
        pat = re.escape(html.escape(name, quote=False)) if "&" in name else re.escape(name)
        h = re.sub(r"(?<![\w>/])(" + pat + r")(?![\w])", rf'<a class="out" href="{url}" target="_blank" rel="noopener">\1</a>', h)
    return h

def cites(h):
    return re.sub(r"\[(\d{1,2})\]", r'<a class="cite" href="#src-\1">\1</a>', h)

# ---------------------------------------------------------------- backbone
def parse_backbone(path):
    text = open(path, encoding="utf-8").read()
    mods = []
    for m in re.finditer(r"^### (\d\d) · (.+?)\n(.*?)(?=^### |^---\s*$|^## )", text, re.S | re.M):
        num, title, body = m.group(1), m.group(2), m.group(3)
        fm = re.search(r"modules/([\w\-]+\.md)", title)
        written = bool(fm)
        title_clean = re.sub(r"\s*✅.*$", "", title).strip()
        fields = {}
        for fl in re.finditer(r"^- \*\*(.+?):\*\*\s*(.+)$", body, re.M):
            fields[fl.group(1).strip().lower()] = fl.group(2).strip()
        short = re.split(r" \(", title_clean)[0]
        mods.append(dict(num=num, title=title_clean, short=short, file=fm.group(1) if fm else None,
                         written=written, fields=fields, body=body))
    # guide = everything except the modules section
    guide = re.split(r"^## 4\. ", text, flags=re.M)
    before = guide[0]
    rest = guide[1] if len(guide) > 1 else ""
    after = re.split(r"^## 5\. ", rest, flags=re.M)
    after = ("## 5. " + after[1]) if len(after) > 1 else ""
    return mods, before + "\n" + after

# ---------------------------------------------------------------- module page
def split_sections(text):
    parts = re.split(r"^## ", text, flags=re.M)
    head, secs = parts[0], parts[1:]
    out = []
    for s in secs:
        title, _, body = s.partition("\n")
        out.append((title.strip(), re.sub(r"\n---\s*$", "", body.strip()).strip()))
    return head, out

def render_body(body):
    """Render a chunk body: flags and takeaways become callouts."""
    blocks = re.split(r"\n\s*\n", body.strip())
    out, buf = [], []
    def flush():
        if buf:
            out.append(cites(md("\n\n".join(buf))))
            buf.clear()
    for b in blocks:
        bs = b.strip()
        if bs.startswith(">") and re.match(r">\s*\*\*Say it better", bs):
            flush()
            lines = [re.sub(r"^>\s?", "", l).strip() for l in bs.splitlines()]
            lines = [l for l in lines if l and not re.match(r"\*\*Say it better\*\*$", l)]
            rows = []
            for l in lines:
                mm = re.match(r"\*\*(Quick version|Clearer version|Why):\*\*\s*(.*)", l)
                if mm:
                    cls = {"Quick version": "sib-q", "Clearer version": "sib-c", "Why": "sib-w"}[mm.group(1)]
                    rows.append(f'<div class="sib-row {cls}"><span class="sib-l">{mm.group(1)}</span><span class="sib-t">{cites(md(mm.group(2), True))}</span></div>')
                else:
                    rows.append(f'<div class="sib-row"><span class="sib-t">{cites(md(l, True))}</span></div>')
            out.append('<aside class="sib"><div class="sib-tag"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-5.1A8 8 0 1 1 21 12z"/></svg>Say it better</div>' + "".join(rows) + "</aside>")
            continue
        if bs.startswith(">") and re.match(r">\s*\*\*What this means", bs):
            flush()
            inner = re.sub(r"^>\s?", "", bs, flags=re.M)
            inner = re.sub(r"^\*\*What this means when reading someone:\*\*\s*", "", inner)
            out.append('<aside class="takeaway"><div class="tk-tag"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/></svg>Reading someone</div>'
                       + cites(md(inner)) + "</aside>")
            continue
        fl = None
        for em, (cls, label) in FLAGS.items():
            if bs.startswith(em):
                fl = (em, cls, label, ""); break
            if bs.startswith(">") and re.match(r">\s*" + re.escape(em), bs):
                fl = (em, cls, label, ">"); break
        if fl:
            flush()
            if fl[3]:
                bs = "\n".join(re.sub(r"^>\s?", "", l) for l in bs.splitlines()).strip()
            rest = bs[len(fl[0]):].strip()
            rest = re.sub(r"^\*\*(?:MYTH|CONTESTED|UNTESTED|SOLID|REPLICATION|Unsupported|Oversimplified)[^*:]*:\s*", "**", rest)
            rest = re.sub(r"^\*\*\*\*\s*", "", rest)
            out.append(f'<aside class="flag flag-{fl[1]}"><div class="flag-tag"><span class="dot"></span>{fl[2]}</div>' + cites(md(rest)) + "</aside>")
            continue
        buf.append(b)
    flush()
    h = "\n".join(out)
    return re.sub(r"<table>", '<div class="tbl"><table>', h).replace("</table>", "</table></div>")

def parse_table(body):
    rows = [r for r in body.splitlines() if r.strip().startswith("|")]
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    return [r for r in cells[2:]] if len(cells) > 2 else []

def build_sources(body):
    rows = parse_table(body)
    out = []
    for r in rows:
        if len(r) < 5: continue
        n, src, rating, used, link = r[0], r[1], r[2], r[3], r[4]
        mm = re.match(r"\*\*(High|Medium|Low)\*\*(.*)", rating)
        lvl = mm.group(1) if mm else "Low"
        note = mm.group(2).strip() if mm else rating
        url = re.search(r"https?://\S+", link)
        a = f'<a class="src-link" href="{esc(url.group(0))}" target="_blank" rel="noopener">Open source ↗</a>' if url else ""
        out.append(f'<li class="src" id="src-{esc(n)}"><div class="src-n">{esc(n)}</div><div class="src-b">'
                   f'<div class="src-t">{md(src, True)}</div>'
                   f'<div class="src-m"><span class="badge b-{lvl.lower()}">{lvl}</span><span class="src-note">{md(note, True)}</span></div>'
                   f'<div class="src-u"><b>Used for:</b> {md(used, True)}</div>{a}</div></li>')
    # trailing note paragraph(s)
    tail = [p for p in re.split(r"\n\s*\n", body) if p.strip() and not p.strip().startswith("|") and not p.strip().startswith("Ratings:")]
    intro = [p for p in re.split(r"\n\s*\n", body) if p.strip().startswith("Ratings:")]
    return (f'<p class="small">{md(intro[0], True)}</p>' if intro else "") + '<ol class="srcs">' + "".join(out) + "</ol>" + \
           "".join(f'<p class="small">{md(t, True)}</p>' for t in tail)

def build_quiz(qbody, abody):
    intro = ""
    qs = []
    for ln in qbody.splitlines():
        mm = re.match(r"^\s*(\d+)\.\s+(.*)", ln)
        if mm: qs.append(mm.group(2))
        elif ln.strip() and not qs: intro = ln.strip()
    ans = {}
    for ln in re.sub(r"</?details>|<summary>.*?</summary>", "", abody, flags=re.S).splitlines():
        mm = re.match(r"^\s*(\d+)\.\s+(.*)", ln)
        if mm: ans[int(mm.group(1))] = mm.group(2)
    out = [f'<p class="small">{md(intro, True) if intro else ""}</p>', '<div class="quiz" data-total="%d">' % len(qs)]
    for i, q in enumerate(qs, 1):
        a = ans.get(i, "")
        out.append(f'<div class="q" data-q="{i}"><div class="q-n">{i}</div><div class="q-b"><p class="q-t">{cites(md(q, True))}</p>'
                   f'<button class="reveal" type="button" aria-expanded="false">Tap to reveal answer</button>'
                   f'<div class="ans" hidden><div class="ans-t">{cites(md(a, True))}</div>'
                   f'<div class="self"><button type="button" data-s="1">I had it</button><button type="button" data-s="0">Missed it</button></div></div></div></div>')
    out.append('<div class="quiz-score" aria-live="polite"></div></div>')
    return "\n".join(out)

def build_reviews(body):
    rows = parse_table(body)
    cards = []
    for r in rows:
        if len(r) < 2: continue
        m = re.search(r"Day\s*(\d+)", r[0])
        if not m: continue
        d = int(m.group(1))
        cards.append(f'<li class="rv" data-day="{d}"><button class="rv-check" type="button" aria-label="Mark day {d} review done"></button>'
                     f'<div class="rv-b"><div class="rv-h"><b>Day {d}</b><span class="rv-date"></span></div><p>{md(r[1], True)}</p></div></li>')
    extra = [p for p in re.split(r"\n\s*\n", body) if p.strip() and not p.strip().startswith("|")]
    return '<ol class="rvs">' + "".join(cards) + "</ol>" + "".join(f'<aside class="practice">{md(p, True)}</aside>' for p in extra)

def build_module(mod, src_dir):
    path = os.path.join(src_dir, "modules", mod["file"])
    text = open(path, encoding="utf-8").read()
    head, secs = split_sections(text)
    hl = head.splitlines()
    title = re.sub(r"^\d+\s*·\s*", "", hl[0].lstrip("# ")).strip()
    meta = {}
    for ln in hl[1:]:
        for mm in re.finditer(r"\*\*(Goal|Time|Needs|Reviews|Connects to|Flags used here):\*\*\s*(.*?)(?=\s{2,}\*\*|\s+·\s+\*\*|$)", ln):
            meta[mm.group(1).lower()] = mm.group(2).strip()
    mh = "\n".join(hl[1:])
    goal = (re.search(r"\*\*Goal:\*\*\s*(.+)", mh) or [None, ""])[1].strip()
    time = (re.search(r"\*\*Time:\*\*\s*([^·\n]+)", mh) or [None, "25–35 min"])[1].strip()
    connects = (re.search(r"\*\*Connects to:\*\*\s*(.+)", mh) or [None, ""])[1].strip()
    chunks, quiz_q, quiz_a, rev, srcs, sixty, words = [], "", "", "", "", "", ""
    for t, b in secs:
        if t.lower().startswith("words to own"): words = b
        elif t.lower().startswith("the 60-second"): sixty = b
        elif re.match(r"\d+\.", t): chunks.append((t, b))
        elif t.lower().startswith("self-quiz"): quiz_q = b
        elif t.lower().startswith("answers"): quiz_a = b
        elif t.lower().startswith("spaced-review"): rev = b
        elif t.lower().startswith("sources"): srcs = b
    return dict(title=title, goal=goal, time=time, connects=connects, chunks=chunks, quiz_q=quiz_q, quiz_a=quiz_a,
                reviews=rev, sources=srcs, sixty=sixty, words=words)

def build_words(body):
    if not body.strip():
        return ""
    items = []
    for ln in body.splitlines():
        mm = re.match(r"^\s*[-*]\s+\*\*(.+?):\*\*\s*(.*)", ln)
        if not mm:
            continue
        term, rest = mm.group(1), mm.group(2)
        sm = re.search(r"\*Say it:\*\s*(.*)$", rest)
        meaning = rest[:sm.start()].strip() if sm else rest
        say = sm.group(1).strip() if sm else ""
        items.append(f'<li class="wd"><b class="wd-t">{md(term, True)}</b><span class="wd-m">{cites(md(meaning, True))}</span>'
                     + (f'<span class="wd-s"><i>Say it:</i> {cites(md(say, True))}</span>' if say else "") + "</li>")
    return ('<section class="words reveal-in" id="words"><h2><span class="cn w">Aa</span>Words to own</h2>'
            '<p class="small">Key terms in plain words, each with a sentence you could say out loud.</p><ul class="wds">' + "".join(items) + "</ul></section>")

# ---------------------------------------------------------------- templates
def style_vars(num):
    h1, h2 = HUES[num]
    return f"--h1:{h1};--h2:{h2};"

def layout(title, body, base, page="", desc="", extra_head="", body_cls="", num=None):
    st = f' style="{style_vars(num)}"' if num else ""
    return f"""<!doctype html>
<html lang="en-GB" data-theme="auto">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc or 'Soma: the science of the body and mind behind reading people.')}">
<meta name="theme-color" content="#0b0f1e" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#f5f4fb" media="(prefers-color-scheme: light)">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Soma">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml">
<link rel="icon" type="image/png" sizes="192x192" href="assets/icon-192.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="canonical" href="{BASE}{page}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc or 'The science of the body and mind behind reading people.')}">
<meta property="og:image" content="{BASE}assets/og.png">
<script>try{{var t=localStorage.getItem('soma.theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/style.css?v={{{{V}}}}">
{extra_head}
</head>
<body class="{body_cls}"{st}>
<div class="progress-top" aria-hidden="true"><i></i></div>
{body}
<footer class="foot"><div class="wrap"><p><b>Soma</b> · the science behind reading people. Built from plain-text notes; sources rated High / Medium / Low. Not medical advice.</p>
<p class="small">Sister sites: <a href="https://mhccog.github.io/read-the-room/" target="_blank" rel="noopener">Read the Room</a> · <a href="https://mhccog.github.io/read-anyone/" target="_blank" rel="noopener">Read Anyone</a> · <a href="https://mhccog.github.io/behavior-ops/" target="_blank" rel="noopener">Read &amp; Connect</a> · Build {{{{BUILD}}}}</p></div></footer>
<script src="assets/app.js?v={{{{V}}}}" defer></script>
<script src="assets/listen.js?v={{{{V}}}}" defer></script>
</body></html>"""

MARK = '<svg viewBox="0 0 32 32" width="28" height="28" aria-hidden="true"><defs><linearGradient id="mk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3de0c0"/><stop offset=".55" stop-color="#8b7bff"/><stop offset="1" stop-color="#ff5fa2"/></linearGradient></defs><rect width="32" height="32" rx="9" fill="#0b0f1e"/><path d="M22 9.5C19 6.5 11 7 10.5 12S20 16.5 21.5 21 13.5 27 10 23" fill="none" stroke="url(#mk)" stroke-width="2.6" stroke-linecap="round"/><circle cx="22" cy="9.5" r="2.4" fill="#3de0c0"/><circle cx="10" cy="23" r="2.4" fill="#ff5fa2"/></svg>'

def topbar(active="", back=None):
    b = f'<a class="back" href="{back[0]}" aria-label="Back">←<span>{esc(back[1])}</span></a>' if back else \
        f'<a class="brand" href="./"><span class="mark">{MARK}</span><b>Soma</b></a>'
    return f"""<header class="top"><div class="wrap row">{b}
<nav class="nav"><a href="./"{' class="on"' if active=='home' else ''}>Modules</a><a href="guide.html"{' class="on"' if active=='guide' else ''}>Guide</a>
<button id="listenBtn" class="theme lsn-open" type="button" aria-label="Listen to this page" title="Listen"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/></svg><span>Listen</span></button>
<button id="themeBtn" class="theme" type="button" aria-label="Toggle dark mode"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3 7 7 0 0 0 21 12.8z"/></svg></button></nav></div></header>"""

def module_card(m, i):
    num = m["num"]
    cls = "card written" if m["written"] else "card soon"
    badge = '<span class="pill ok">Ready</span>' if m["written"] else '<span class="pill soon">Coming soon</span>'
    topics = m["fields"].get("key topics", "")
    def chip(t):
        t = re.sub(r"\s*\(.*$", "", t.strip()).strip()
        return t if len(t) <= 30 else t[:28].rsplit(" ", 1)[0] + "…"
    chips = "".join(f"<li>{esc(chip(t))}</li>" for t in re.split(r"\s·\s", re.sub(r"[*`]", "", topics))[:3])
    return f"""<a class="{cls}" href="module-{num}.html" data-num="{num}" style="{style_vars(num)}--i:{i}">
<div class="ring"><svg viewBox="0 0 48 48" aria-hidden="true"><circle class="rt" cx="24" cy="24" r="21"/><circle class="rp" cx="24" cy="24" r="21" pathLength="100"/></svg><div class="ri">{icon(num, 22)}</div></div>
<div class="cb"><div class="cnum">{num}{badge}</div><h3>{esc(m['short'])}</h3><p>{md(m['fields'].get('goal',''), True)}</p><ul class="chips">{chips}</ul></div></a>"""

HERO_SVG = """<svg class="net" viewBox="0 0 400 300" aria-hidden="true" preserveAspectRatio="xMaxYMin meet">
<g class="edges" stroke="currentColor" stroke-opacity=".28" stroke-width="1" fill="none">
<path d="M40 60L130 110L220 70L320 130L370 60M130 110L100 210L210 190L320 130M210 190L300 250M100 210L40 260M220 70L230 20M320 130L360 210"/></g>
<g class="nodes" fill="currentColor"><circle cx="40" cy="60" r="4"/><circle cx="130" cy="110" r="6"/><circle cx="220" cy="70" r="5"/><circle cx="320" cy="130" r="7"/><circle cx="370" cy="60" r="3.5"/><circle cx="100" cy="210" r="5"/><circle cx="210" cy="190" r="6"/><circle cx="300" cy="250" r="4"/><circle cx="40" cy="260" r="3.5"/><circle cx="230" cy="20" r="3"/><circle cx="360" cy="210" r="4"/></g></svg>"""

def home_page(mods, base):
    written = [m for m in mods if m["written"]]
    cards = "\n".join(module_card(m, i) for i, m in enumerate(mods))
    first = written[0]["num"] if written else "01"
    body = topbar("home") + f"""
<main>
<section class="hero"><div class="hero-bg">{HERO_SVG}</div><div class="wrap">
<p class="eyebrow">Soma · the science behind reading people</p>
<h1 class="grab"><span>Notice.</span></h1>
<p class="lede">People show you their body's state, not their thoughts. Learn the machinery: brain, nerves, senses, movement. Then you'll read <em>less</em> into each cue, and <em>better</em> into the pattern.</p>
<p class="listen-hint"><button class="lh-btn" type="button" data-lsn-start><svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg>Listen to this page</button><span>Any page, any time. Pick a voice and a speed. Works offline.</span></p>
<p class="notice-first" id="noticeFirst"><b>Notice first</b><span></span></p>
<div class="cta"><a class="btn primary" id="continueBtn" href="module-{first}.html">Start module {first}</a><a class="btn ghost" href="guide.html">How it works</a></div>
<ul class="stats"><li><b>{len(mods)}</b> modules</li><li><b>25–35</b> min each</li><li><b>4</b> spaced reviews</li><li><b>3</b> source ratings</li></ul>
</div></section>
<section class="wrap due" id="due" hidden><h2>Review today</h2><ul id="dueList"></ul></section>
<section class="wrap"><div class="sec-h"><h2>The map</h2><p class="small"><span id="overall">0%</span> through · <span id="doneCount">0</span> of {len(written)} ready modules finished</p></div>
<div class="grid">{cards}</div></section>
<section class="wrap keys"><h2>Read the flags</h2>
<div class="keygrid">
<div class="flag flag-myth"><div class="flag-tag"><span class="dot"></span>Myth</div><p>Widely believed, contradicted by good evidence. Always followed by the correction.</p></div>
<div class="flag flag-contested"><div class="flag-tag"><span class="dot"></span>Contested</div><p>Experts disagree. Both sides are named.</p></div>
<div class="flag flag-untested"><div class="flag-tag"><span class="dot"></span>Untested</div><p>Plausible, or a coach's view, with no good test behind it.</p></div>
<div class="flag flag-solid"><div class="flag-tag"><span class="dot"></span>Solid</div><p>Replicated, reviewed, or textbook-level.</p></div></div>
<h2>Rate the source</h2>
<div class="keygrid three"><div class="rate"><span class="badge b-high">High</span><p>Peer-reviewed reviews, meta-analyses, textbooks, expert-panel consensus.</p></div>
<div class="rate"><span class="badge b-medium">Medium</span><p>Single studies, opinion papers, science press, one side of a live debate.</p></div>
<div class="rate"><span class="badge b-low">Low</span><p>Popular books, blogs, coach claims. Treat as hypotheses.</p></div></div></section>
</main>"""
    return layout("Soma · the science behind reading people", body, base, "", "A mobile-first, offline-ready curriculum on the brain, senses and movement behind reading people. Quizzes, spaced review and honest source ratings.", body_cls="home")

def guide_page(guide_md, base):
    map_html = ""
    mp = os.path.join(HERE, "src", "map-12.svg")
    if "<!-- MAP12 -->" in guide_md and os.path.exists(mp):
        svg = open(mp, encoding="utf-8").read()
        map_html = ('<figure class="mapfig"><figcaption class="mapcap"><b>The 12-module map</b><span>Four layers, in learning order. Tap a module to open it.</span></figcaption>'
                    + svg + '</figure>')
        guide_md = guide_md.replace("<!-- MAP12 -->", "MAPTWELVEPLACEHOLDER")
    h = md(guide_md)
    if map_html:
        h = h.replace("<p>MAPTWELVEPLACEHOLDER</p>", map_html).replace("MAPTWELVEPLACEHOLDER", map_html)
    h = re.sub(r"<table>", '<div class="tbl"><table>', h).replace("</table>", "</table></div>")
    h = link_out(h)
    # lead-in
    body = topbar("guide") + f'<main class="wrap prose guide"><p class="eyebrow">Guide</p>{h}</main>'
    return layout("Guide · Soma", body, base, "guide.html", "How to use Soma, the source ratings, the myth flags and where it helps in business.")

def soon_page(m, mods, base):
    num = m["num"]; f = m["fields"]
    def li(k):
        v = f.get(k, "")
        return link_out(md(v, True)) if v else ""
    topics = "".join(f"<li>{md(t.strip(), True)}</li>" for t in re.split(r"\s·\s", f.get("key topics", "")))
    body = topbar(back=("./", "Modules")) + f"""
<main><section class="mhero"><div class="wrap"><div class="mnum">{icon(num, 28)}<span>Module {num}</span><span class="pill soon">Coming soon</span></div>
<h1>{esc(m['short'])}</h1><p class="goal">{md(f.get('goal',''), True)}</p></div></section>
<div class="wrap prose"><div class="outline"><h2>What's planned</h2><ul class="topics">{topics}</ul>
<h3>Connects to</h3><p>{li('connects to')}</p>
{"" if "#### Candidate sources" in m.get("body","") else "<h3>Candidate sources</h3><p>" + md(f.get('candidate sources','To be chosen when the module is written.'), True) + "</p>"}
{merged_outline(m)}<h3>Reviews</h3><p>Day 1 · 3 · 7 · 21 once the module is written.</p></div>
{pager(mods, num)}</div></main>"""
    return layout(f"Module {num}: {m['short']} · Soma", body, base, f"module-{num}.html", m["fields"].get("goal", ""), num=num, body_cls="module soonp")

def merged_outline(m):
    """Render extra '#### Heading' sub-blocks inside a backbone module outline (coming-soon pages)."""
    body = m.get("body", "")
    parts = re.split(r"^#### (.+?)\s*$", body, flags=re.M)
    out = []
    for i in range(1, len(parts), 2):
        title = parts[i].strip()
        content = parts[i + 1].strip()
        if not content:
            continue
        out.append(f'<h3>{esc(title)}</h3><div class="xo">' + link_out(md(content)) + "</div>")
    return "".join(out)

def pager(mods, num):
    i = [m["num"] for m in mods].index(num)
    p = mods[i-1] if i > 0 else None
    n = mods[i+1] if i < len(mods)-1 else None
    a = f'<a class="pg" href="module-{p["num"]}.html"><small>Previous</small><b>{p["num"]} · {esc(p["short"])}</b></a>' if p else "<span></span>"
    b = f'<a class="pg r" href="module-{n["num"]}.html"><small>Next</small><b>{n["num"]} · {esc(n["short"])}</b></a>' if n else "<span></span>"
    return f'<nav class="pager">{a}{b}</nav>'

def module_page(m, mods, base, src_dir):
    d = build_module(m, src_dir)
    num = m["num"]
    chunks = []
    for t, b in d["chunks"]:
        mm = re.match(r"(\d+)\.\s*(.*)", t)
        chunks.append(f'<section class="chunk reveal-in" id="c{mm.group(1)}"><h2><span class="cn">{mm.group(1)}</span>{esc(mm.group(2))}</h2>{render_body(b)}</section>')
    sixty = md(d["sixty"])
    connects = link_out(cites(md(d["connects"], True)))
    chips = re.split(r"\s·\s", connects)
    conn_html = "".join(f"<li>{c}</li>" for c in chips if c.strip())
    nav_chunks = "".join(f'<a href="#c{i+1}">{i+1}</a>' for i in range(len(d["chunks"])))
    body = topbar(back=("./", "Modules")) + f"""
<main class="module" data-num="{num}">
<section class="mhero"><div class="wrap"><div class="mnum">{icon(num, 28)}<span>Module {num}</span><span class="pill ok">{esc(d['time'])}</span></div>
<h1>{esc(d['title'])}</h1><p class="goal"><b>Goal.</b> {md(d['goal'], True)}</p></div></section>
<div class="wrap prose">
<section class="sixty reveal-in"><h2>The 60-second version</h2>{sixty}</section>
{DIAGRAMS.get(num, '')}
<details class="connects"><summary>Connects to</summary><ul class="cl">{conn_html}</ul></details>
<nav class="chunknav" aria-label="Sections"><span>Jump</span>{nav_chunks}{"" if not d['words'] else '<a href="#words" title="Words to own">W</a>'}<a href="#quiz">Quiz</a><a href="#reviews">Reviews</a><a href="#sources">Sources</a></nav>
{''.join(chunks)}
{build_words(d['words'])}
<section class="quizbox reveal-in" id="quiz"><h2><span class="cn q">?</span>Self-quiz</h2>{build_quiz(d['quiz_q'], d['quiz_a'])}</section>
<section class="finish reveal-in" id="reviews"><h2><span class="cn r">↻</span>Spaced review</h2>
<div class="fin-box"><p class="small">Tap when you've finished the module. Soma works out your day 1 / 3 / 7 / 21 review dates and keeps them on this device.</p>
<button class="btn primary" id="finishBtn" type="button">I've finished this module</button><button class="btn ghost" id="resetBtn" type="button" hidden>Reset progress</button></div>
{build_reviews(d['reviews'])}</section>
<section class="sources reveal-in" id="sources"><h2><span class="cn s">§</span>Sources</h2>{build_sources(d['sources'])}</section>
{pager(mods, num)}
</div></main>"""
    return layout(f"Module {num}: {d['title']} · Soma", body, base, f"module-{num}.html", d["goal"], num=num, body_cls="module")

# ---------------------------------------------------------------- assets
def write(path, s):
    full = os.path.join(HERE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(s)

def main():
    global BASE
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="/workspace/soma")
    ap.add_argument("--base-url", default="https://mhccog.github.io/soma/")
    a = ap.parse_args()
    BASE = a.base_url
    mods, guide_md = parse_backbone(os.path.join(a.src, "backbone.md"))
    pages = {}
    pages["index.html"] = home_page(mods, BASE)
    pages["guide.html"] = guide_page(guide_md, BASE)
    for m in mods:
        pages[f"module-{m['num']}.html"] = (module_page(m, mods, BASE, a.src) if m["written"] else soon_page(m, mods, BASE))
    # version stamp
    vfile = os.path.join(HERE, "build-version.txt")
    n = int(open(vfile).read().strip()) + 1 if os.path.exists(vfile) else 1
    open(vfile, "w").write(str(n))
    h = hashlib.sha1()
    for k in sorted(pages): h.update(pages[k].encode())
    for fn in ("style.css", "app.js", "listen.js", "icon.svg"):
        h.update(open(os.path.join(HERE, "assets", fn), "rb").read())
    v = f"{n}-{h.hexdigest()[:7]}"
    build = datetime.date.today().isoformat() + f" (v{n})"
    for k, s in pages.items():
        write(k, s.replace("{{V}}", v).replace("{{BUILD}}", build))
    mods_json = [dict(num=m["num"], title=m["short"], written=m["written"]) for m in mods]
    write("assets/modules.json", json.dumps(mods_json))
    precache = ["./", "index.html", "guide.html", "manifest.webmanifest", "assets/style.css?v=" + v, "assets/app.js?v=" + v, "assets/listen.js?v=" + v,
                "assets/icon.svg", "assets/icon-192.png", "assets/icon-512.png", "assets/apple-touch-icon.png", "assets/modules.json"] + \
               [f"module-{m['num']}.html" for m in mods]
    sw = open(os.path.join(HERE, "src", "sw.template.js")).read().replace("__CACHE__", f"soma-v{v}").replace("__ASSETS__", json.dumps(precache))
    write("sw.js", sw)
    man = json.load(open(os.path.join(HERE, "src", "manifest.json")))
    write("manifest.webmanifest", json.dumps(man, indent=2))
    write(".nojekyll", "")
    print(f"built {len(pages)} pages · cache soma-v{v} · written modules: {[m['num'] for m in mods if m['written']]}")

if __name__ == "__main__":
    main()
