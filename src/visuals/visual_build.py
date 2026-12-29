"""Visual-first layer for the Soma site.

Runs after the normal build (build.py calls apply() at the end of main()).
It rewrites the generated pages in place:
  * home: picture-led hero, drill card, picture module cards, visual progress
  * written modules: picture first, key points, longer text folded into <details class="vx-fold">, hands-on activities
  * guide and outline pages (08-12): lighter visual-led treatment, long text folded
  * drills.html: 20 visual rounds in 4 short sessions
Content is never removed: folded text stays in the page, and the listen player reads it.
If anything here fails, the plain build is kept and a warning is printed."""
import html, json, os, re, shutil, sys, traceback

HERE = os.path.dirname(os.path.abspath(__file__))          # src/visuals
SITE = os.path.dirname(os.path.dirname(HERE))              # repo root
sys.path.insert(0, HERE)
import art  # noqa: E402
from bs4 import BeautifulSoup, NavigableString  # noqa: E402

MEDIA_SRC = os.path.join(HERE, "media")
MEDIA_DST = os.path.join(SITE, "assets", "visuals")

def esc(s): return html.escape(str(s), quote=True)

def soup_of(s): return BeautifulSoup(s, "html.parser")

def frag(s): return BeautifulSoup(s, "html.parser")

# ------------------------------------------------------------------ art bundle for the browser
def body_map(interactive=True):
    """Module 01 body map without text labels, with tap regions (central vs peripheral vs sympathetic chain)."""
    da = (lambda n: f' class="vx-region" data-region="{n}" tabindex="0" role="button" aria-label="Part of the nervous system"') if interactive else (lambda n: "")
    return f'''<svg class="vx-art vx-body" viewBox="60 16 260 410" role="img" aria-label="Outline of a body showing the brain, spinal cord and nerves." xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="vb-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0D9488"/><stop offset="1" stop-color="#4F46E5"/></linearGradient></defs>
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
 <ellipse cx="190" cy="66" rx="36" ry="38" fill="#E6F6F4" stroke="#B9C4C3" stroke-width="1.5"/>
 <path d="M150 122Q190 108 230 122L242 246Q190 262 138 246Z" fill="#E6F6F4" stroke="#B9C4C3" stroke-width="2"/>
 <path d="M148 134L116 236M232 134L264 236" stroke="#E6F6F4" stroke-width="24"/>
 <path d="M168 262L160 408M212 262L220 408" stroke="#E6F6F4" stroke-width="28"/>
</g>
<g{da("pns")} fill="none" stroke="#14B8A6" stroke-width="3.4" stroke-linecap="round">
 <path d="M190 150C170 160 146 176 128 198C120 210 116 222 114 234"/><path d="M190 150C210 160 234 176 252 198C260 210 264 222 266 234"/>
 <path d="M190 256C178 290 168 340 162 404"/><path d="M190 256C202 290 212 340 218 404"/>
 <path d="M190 172C170 176 150 184 134 192M190 172C210 176 230 184 246 192M190 216C172 220 154 226 140 232M190 216C208 220 226 226 240 232" opacity=".5"/>
 <path d="M184 96C150 130 150 160 172 176C186 186 190 196 190 206" stroke-width="3.6"/>
 <path d="M190 150C170 160 146 176 128 198C120 210 116 222 114 234" stroke="transparent" stroke-width="18"/>
</g>
<g{da("sym")} fill="none" stroke="#D97706" stroke-width="3" stroke-linecap="round">
 <path d="M178 124V250M202 124V250"/>
 <g fill="#D97706" stroke="none"><circle cx="178" cy="136" r="3.4"/><circle cx="178" cy="166" r="3.4"/><circle cx="178" cy="196" r="3.4"/><circle cx="178" cy="226" r="3.4"/><circle cx="202" cy="136" r="3.4"/><circle cx="202" cy="166" r="3.4"/><circle cx="202" cy="196" r="3.4"/><circle cx="202" cy="226" r="3.4"/></g>
</g>
<g{da("cns")}>
 <path d="M190 104V262" fill="none" stroke="url(#vb-g)" stroke-width="10" stroke-linecap="round"/>
 <ellipse cx="190" cy="66" rx="29" ry="26" fill="url(#vb-g)"/>
 <path d="M190 44V88M176 54C182 58 182 66 176 72M204 54C198 58 198 66 204 72" stroke="#fff" stroke-opacity=".55" stroke-width="2" fill="none" stroke-linecap="round"/>
</g>
</svg>'''

def art_bundle():
    tiles = {}
    for k in ["skin", "receptor", "sensory", "cord", "motor", "muscle", "eye", "ear", "hand", "joint", "inner", "heart", "brain",
              "foot-land", "foot-stance", "foot-off", "foot-swing", "stem-mid", "stem-pons", "stem-med"]:
        tiles[k] = art.icon_tile(k)
    pathway = ('<svg viewBox="0 0 240 80" xmlns="http://www.w3.org/2000/svg">' +
               "".join(f'<g transform="translate({6 + i * 58},8) scale(.85)">{art._node_icon(k, 30, 34)}</g>' for i, k in enumerate(["sensory", "cord", "motor", "muscle"])) +
               '</svg>')
    senses = ('<svg viewBox="0 0 240 80" xmlns="http://www.w3.org/2000/svg">' +
              "".join(f'<g transform="translate({6 + i * 58},8) scale(.85)">{art._node_icon(k, 30, 34)}</g>' for i, k in enumerate(["joint", "inner", "heart", "hand"])) +
              '</svg>')
    return {"brain": art.brain_side(uid="ab"), "stem": art.brainstem_side(uid="as"), "cord": art.cord_reflex(uid="ac"),
            "body": body_map(), "tiles": tiles, "pathway": pathway, "senses": senses}

# ------------------------------------------------------------------ helpers
def add_head(soup, drills_js=False):
    head = soup.head
    if not soup.find("link", href=re.compile(r"visuals\.css")):
        link = soup.new_tag("link", rel="stylesheet", href="assets/visuals.css?v={{V}}")
        head.append(link)
    body = soup.body
    cls = body.get("class", [])
    if "vx" not in cls:
        body["class"] = cls + ["vx"]

def add_scripts(soup, with_data):
    body = soup.body
    if with_data:
        s = soup.new_tag("script")
        s.string = with_data
        body.append(s)
    if soup.find("script", src=re.compile(r"play\.js")):
        return
    sc = soup.new_tag("script", src="assets/play.js?v={{V}}")
    sc["defer"] = ""
    body.append(sc)

def fold(soup, nodes, label="Read the full section", count=None):
    d = soup.new_tag("details")
    d["class"] = "vx-fold"
    sm = soup.new_tag("summary")
    sm.append(NavigableString(label))
    if count:
        sp = soup.new_tag("span")
        sp["class"] = "vx-fold-n"
        sp.string = count
        sm.append(sp)
    d.append(sm)
    b = soup.new_tag("div")
    b["class"] = "vx-fold-b"
    for n in nodes:
        b.append(n.extract() if hasattr(n, "extract") else n)
    d.append(b)
    return d

def activity_html(a, idx):
    data = {k: v for k, v in a.items() if k not in ("after",)}
    pic = ""
    if a.get("image"):
        tag = "Real photo" if a.get("kind") == "photo" else "Created scene"
        alt = a.get("alt", "")
        pic = ""  # play.js draws the picture from the data
        data.setdefault("alt", ACTIVITY_ALTS.get(a["image"], ""))
    return (f'<div class="vx-activity" id="try{idx}"><div class="vx-act-tag">Try it</div>'
            f'<script type="application/json" class="vx-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\/")}</script></div>')

ACTIVITY_ALTS = {
    "drill-glare.webp": "A person at a cafe table beside a large window with strong sunlight coming in.",
    "drill-greet.webp": "In a pottery studio doorway, a person in an apron faces a visitor, with both hands raised.",
    "drill-fan.webp": "A person at a desk with a desk fan, and loose papers lifting into the air.",
    "photo-cobbles.webp": "A steep, narrow lane paved with cobblestones between old brick buildings.",
}

def key_points(soup, sixty):
    items = sixty.find_all("li")
    ol = soup.new_tag("ol")
    for li in items:
        import copy
        n = soup.new_tag("li")
        for c in list(li.contents):
            n.append(copy.copy(c))
        ol.append(n)
    sec = soup.new_tag("section")
    sec["class"] = "vx-keys reveal-in"
    sec["id"] = "keys"
    h = soup.new_tag("h2")
    h.string = "Key points"
    sec.append(h)
    sec.append(ol)
    return sec

# ------------------------------------------------------------------ module pages
BANNERS = {
    "05": ("mod-balance.webp", "Balance uses the vestibular sense, vision and body position together.", "A person balancing on one leg on a narrow wooden beam, arms out to the sides."),
    "06": ("drill-greet.webp", "Movement carries meaning, but the setting matters too.", "In a pottery studio doorway, a person in an apron faces a visitor."),
    "07": ("mod-walk.webp", "Watch the walk, and the ground it happens on.", "Two people walking side by side along a riverside path, seen from behind."),
}

def module_page(path, num, acts):
    soup = soup_of(open(path, encoding="utf-8").read())
    add_head(soup)
    main = soup.find("main", class_="module")
    prose = main.find("div", class_="prose")
    sixty = prose.find("section", class_="sixty")
    diagram = prose.find("figure", class_="diagram")
    # lead visual
    lead = soup.new_tag("div")
    lead["class"] = "vx-lead"
    if num in BANNERS:
        src, cap, alt = BANNERS[num]
        lead.append(frag(f'<figure class="vx-banner vx-banner-{num}"><img src="assets/visuals/{src}" alt="{esc(alt)}" decoding="async"><figcaption>{esc(cap)}</figcaption></figure>'))
    if diagram:
        diagram["class"] = diagram.get("class", []) + ["vx-lead-diagram"]
        lead.append(diagram.extract())
    keys = key_points(soup, sixty) if sixty else None
    if sixty:
        # keep the original 60-second section, folded, so nothing is lost
        sixty_fold = fold(soup, [sixty.extract()], "The 60-second version, in full")
    else:
        sixty_fold = None
    first = prose.find(recursive=False)
    prose.insert(0, lead)
    if keys:
        lead.insert_after(keys)
    tools = frag(f'<div class="vx-tools"><a class="vx-chip teal" href="drills.html"><b>Drills</b> for this module</a><a class="vx-chip" href="#quiz">Self-quiz</a><a class="vx-chip" href="#reviews">Reviews</a></div>').div
    (keys or lead).insert_after(tools)
    if sixty_fold:
        tools.insert_after(sixty_fold)
    # chunks
    by_after = {}
    for a in acts.get(num, []):
        by_after.setdefault(a["after"], []).append(a)
    idx = 0
    for ch in prose.find_all("section", class_="chunk", recursive=False):
        h2 = ch.find("h2")
        kids = [k for k in ch.contents if k is not h2 and not (isinstance(k, NavigableString) and not k.strip())]
        # visible: flags, reading-someone takeaway, say-it-better. Folded: the explanatory text.
        visible, folded = [], []
        for k in kids:
            cls = k.get("class", []) if hasattr(k, "get") else []
            (visible if ("flag" in cls or "takeaway" in cls or "sib" in cls) else folded).append(k)
        anchor = h2
        for k in visible:
            anchor.insert_after(k)
            anchor = k
        if folded:
            f = fold(soup, folded, "Read the full section")
            anchor.insert_after(f)
            anchor = f
        for a in by_after.get(ch.get("id"), []):
            idx += 1
            anchor.insert_after(frag(activity_html(a, idx)))
    # words / sources folded
    words = prose.find("section", class_="words")
    if words:
        h2 = words.find("h2")
        rest = [k for k in words.contents if k is not h2 and not (isinstance(k, NavigableString) and not k.strip())]
        words.append(fold(soup, rest, "Show the words"))
    srcs = prose.find("section", class_="sources")
    if srcs:
        h2 = srcs.find("h2")
        rest = [k for k in srcs.contents if k is not h2 and not (isinstance(k, NavigableString) and not k.strip())]
        n = len(srcs.find_all("li", class_="src"))
        srcs.append(fold(soup, rest, "Show the sources", f"{n} sources, rated"))
    add_scripts(soup, "window.SOMA_ART=" + json.dumps(art_bundle(), ensure_ascii=False) + ";")
    open(path, "w", encoding="utf-8").write(str(soup))

# ------------------------------------------------------------------ outline pages
def soon_page(path, num):
    soup = soup_of(open(path, encoding="utf-8").read())
    add_head(soup)
    out = soup.find("div", class_="outline")
    topics = out.find("ul", class_="topics")
    if topics:
        topics["class"] = topics.get("class", []) + ["vx-topicgrid"]
    # fold each h3 block except nothing: keep "Key points to cover" open
    for h3 in out.find_all("h3", recursive=False):
        title = h3.get_text(strip=True)
        if title.lower().startswith("key points"):
            continue
        nodes = []
        n = h3.next_sibling
        while n is not None and not (getattr(n, "name", None) == "h3"):
            nxt = n.next_sibling
            if not (isinstance(n, NavigableString) and not n.strip()):
                nodes.append(n)
            n = nxt
        d = soup.new_tag("details")
        d["class"] = "vx-fold"
        sm = soup.new_tag("summary")
        sm.string = title
        d.append(sm)
        b = soup.new_tag("div")
        b["class"] = "vx-fold-b"
        for x in nodes:
            b.append(x.extract())
        d.append(b)
        h3.replace_with(d)
    add_scripts(soup, None)
    open(path, "w", encoding="utf-8").write(str(soup))

# ------------------------------------------------------------------ guide
def guide_page(path):
    soup = soup_of(open(path, encoding="utf-8").read())
    add_head(soup)
    main = soup.find("main")
    # group content by h2
    h2s = main.find_all("h2", recursive=False)
    for h2 in h2s:
        title = h2.get_text(" ", strip=True)
        nodes = []
        n = h2.next_sibling
        while n is not None and not (getattr(n, "name", None) == "h2"):
            nxt = n.next_sibling
            if not (isinstance(n, NavigableString) and not n.strip()):
                nodes.append(n)
            n = nxt
        keep_open = title.startswith("5.")  # Wealth Trade Map stays open
        if keep_open:
            h2["id"] = "wealth"
            continue
        d = soup.new_tag("details")
        d["class"] = "vx-fold"
        sm = soup.new_tag("summary")
        sm.string = title
        d.append(sm)
        b = soup.new_tag("div")
        b["class"] = "vx-fold-b"
        for x in nodes:
            b.append(x.extract())
        d.append(b)
        h2.replace_with(d)
    # visual tiles at top, after the intro paragraphs
    tiles = frag('''<nav class="vx-gtile" aria-label="Guide sections">
<a href="drills.html"><span class="vx-gico"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><rect x="3" y="4" width="18" height="14" rx="3"/><circle cx="9" cy="10" r="2"/><path d="M4 17l5-4 4 3 3-2 4 3"/></svg></span><b>Visual drills</b><span>20 rounds. Work it out from the picture.</span></a>
<a href="./"><span class="vx-gico"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/></svg></span><b>The 12 modules</b><span>Picture cards and progress.</span></a>
<a href="#wealth"><span class="vx-gico"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M3 7l6-3 6 3 6-3v13l-6 3-6-3-6 3z"/><path d="M9 4v13M15 7v13"/></svg></span><b>Wealth Trade Map</b><span>Where body and mind science helps.</span></a>
<a href="module-11.html"><span class="vx-gico"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M12 8v5M12 16v.4"/></svg></span><b>Myths and limits</b><span>Module 11, coming soon.</span></a>
</nav>''')
    first_fold = main.find(["details", "figure", "h2"])
    if first_fold:
        first_fold.insert_before(tiles)
    else:
        main.append(tiles)
    add_scripts(soup, None)
    open(path, "w", encoding="utf-8").write(str(soup))

# ------------------------------------------------------------------ home
LAYERS = [("Foundation", "module-01.html", "01–04"), ("Senses and movement", "module-05.html", "05–07"),
          ("Emotion and expression", "module-08.html", "08–10"), ("Judgement and use", "module-11.html", "11–12")]

CARD_ART = {
    "05": ("img", "mod-balance.webp"),
    "06": ("img", "drill-fan.webp"),
    "07": ("img", "mod-walk.webp"),
}

DIAGRAM_CACHE = {}
def mini_diagram(num):
    """Small copy of a module's own diagram, taken from the freshly built (plain) module page."""
    if num in DIAGRAM_CACHE:
        return DIAGRAM_CACHE[num]
    p = os.path.join(SITE, f"module-{num}.html")
    out = ""
    if os.path.exists(p):
        soup = soup_of(open(p, encoding="utf-8").read())
        fig = soup.find("figure", class_="diagram")
        svg = fig.find("svg") if fig else None
        if svg:
            for a in ("role", "aria-label"):
                if svg.has_attr(a):
                    del svg[a]
            svg["class"] = svg.get("class", []) + ["vx-mini"]
            svg["aria-hidden"] = "true"
            svg["focusable"] = "false"
            out = str(svg)
            ids = set(re.findall(r'id="([^"]+)"', out))
            for i in ids:
                out = out.replace(f'id="{i}"', f'id="hm{num}-{i}"').replace(f"url(#{i})", f"url(#hm{num}-{i})").replace(f"url('#" + i + "')", f"url('#hm{num}-{i}')")
    DIAGRAM_CACHE[num] = out
    return out

def home_page(path, mods):
    soup = soup_of(open(path, encoding="utf-8").read())
    add_head(soup)
    main = soup.find("main")
    hero = main.find("section", class_="hero")
    # keep useful bits from the old hero
    notice = hero.find("p", class_="notice-first")
    cta = hero.find("div", class_="cta")
    listen = hero.find("p", class_="listen-hint")
    new_hero = frag(f'''<section class="wrap vx-home-hero-wrap"><div class="vx-home-hero">
<img src="assets/visuals/home-hero.webp" alt="Illustration of a bright craft workshop where two people talk across a workbench." decoding="async">
<div class="vx-hero-txt"><p class="eyebrow">Soma · the science behind reading people</p><h1>Notice.</h1>
<p class="lede">People show you their body's state, not their thoughts. Learn the machinery, then read less into each cue and better into the pattern.</p>
</div></div></section>''').section
    txt = new_hero.find("div", class_="vx-hero-txt")
    if listen: txt.append(listen.extract())
    if notice: txt.append(notice.extract())
    if cta: txt.append(cta.extract())
    hero.replace_with(new_hero)
    drill = frag('''<section class="wrap"><h2 class="vx-sr">Visual drills</h2><a class="vx-drill-card" href="drills.html"><img src="assets/visuals/drill-noise.webp" alt="" loading="lazy" decoding="async">
<div><small>Visual drills</small><b>Work it out from the picture</b><span id="vxHomeProg">20 rounds · 4 short sessions</span><div class="vx-drill-bar" id="vxHomeBar"><i></i></div></div><span class="vx-go" aria-hidden="true">›</span></a></section>''').section
    new_hero.insert_after(drill)
    # module cards -> picture cards, keep .card and data-num so progress rings' logic still finds them
    for card in main.find_all("a", class_="card"):
        num = card["data-num"]
        written = "written" in card.get("class", [])
        h3 = card.find("h3").get_text(strip=True)
        goal = card.find("p")
        goal_html = "".join(str(c) for c in goal.contents) if goal else ""
        thumb = ""
        if num in CARD_ART:
            thumb = f'<img class="vx-thumb-{num}" src="assets/visuals/{CARD_ART[num][1]}" alt="" loading="lazy" decoding="async">'
        elif written and num in ("01", "03", "04"):
            import art
            thumb = {"01": art.thumb_body, "03": art.thumb_stem, "04": art.thumb_cord}[num]()
        elif written:
            thumb = mini_diagram(num)
        if not thumb:
            ic = card.find("svg", class_="ico")
            thumb = str(ic) if ic else ""
        steps = "".join("<i></i>" for _ in range(5))
        label = "Not written yet" if not written else "Not started"
        nc = frag(f'''<a class="card vx-mcard {'written' if written else 'soon'}" href="module-{num}.html" data-num="{num}" style="{card.get('style', '')}">
<div class="vx-mthumb{' diagram' if thumb.startswith('<svg') else ''}"><span class="vx-mbadge">{num}</span>{thumb}</div>
<div class="vx-mbody"><h3>{esc(h3)}</h3><p>{goal_html}</p><div class="vx-steps" aria-hidden="true">{steps}<small>{label}</small></div></div></a>''')
        card.replace_with(nc)
    # visual overall progress
    sech = main.find("div", class_="sec-h")
    if sech:
        small = sech.find("p", class_="small")
        ov = frag(f'''<div class="vx-overall"><div class="vx-prog-ring" id="vxOverallRing"><b id="vxOverallPct">0%</b></div>
<div><b>Your progress</b><div class="small">{small.decode_contents() if small else ""}</div></div></div>
<nav class="vx-layers" aria-label="The four layers">{"".join(f'<a href="{h}"><i></i><span>{esc(t)}</span><span class="small">{r}</span></a>' for t, h, r in LAYERS)}</nav>''')
        if small: small.decompose()
        sech.insert_after(ov)
    # fold the flag and rating keys
    keys = main.find("section", class_="keys")
    if keys:
        for h2 in keys.find_all("h2", recursive=False):
            nodes = []
            n = h2.next_sibling
            while n is not None and not (getattr(n, "name", None) == "h2"):
                nxt = n.next_sibling
                if not (isinstance(n, NavigableString) and not n.strip()):
                    nodes.append(n)
                n = nxt
            d = fold(soup, nodes, h2.get_text(strip=True))
            h2.replace_with(d)
    add_scripts(soup, "window.SOMA_DRILLS=" + json.dumps({"rounds": [{"id": r["id"]} for r in json.load(open(os.path.join(HERE, "drills.json")))["rounds"]]}) + ";")
    open(path, "w", encoding="utf-8").write(str(soup))

# ------------------------------------------------------------------ drills page
def drills_page(template_path):
    soup = soup_of(open(template_path, encoding="utf-8").read())
    add_head(soup)
    soup.title.string = "Visual drills · Soma"
    main = soup.find("main")
    main.clear()
    main["class"] = "wrap vx-drills"
    app = soup.new_tag("div")
    app["id"] = "vxApp"
    main.append(app)
    # top bar: back link instead of brand
    data = json.load(open(os.path.join(HERE, "drills.json"), encoding="utf-8"))
    credits = json.load(open(os.path.join(HERE, "photo-credits.json"), encoding="utf-8"))
    add_scripts(soup, "window.SOMA_ART=" + json.dumps(art_bundle(), ensure_ascii=False) + ";window.SOMA_DRILLS=" + json.dumps(data, ensure_ascii=False) +
                ";window.SOMA_CREDITS=" + json.dumps(credits, ensure_ascii=False) + ";")
    out = str(soup)
    out = out.replace('<a class="brand" href="./">', '<a class="brand" href="./">', 1)
    open(os.path.join(SITE, "drills.html"), "w", encoding="utf-8").write(out)

# ------------------------------------------------------------------ entry
def apply(mods):
    try:
        from bs4 import BeautifulSoup  # noqa
    except ImportError:
        print("visual layer skipped: beautifulsoup4 is not installed")
        return
    try:
        os.makedirs(MEDIA_DST, exist_ok=True)
        for f in os.listdir(MEDIA_SRC):
            shutil.copy2(os.path.join(MEDIA_SRC, f), os.path.join(MEDIA_DST, f))
        acts = json.load(open(os.path.join(HERE, "activities.json"), encoding="utf-8"))
        for m in mods:
            if m["written"]:
                mini_diagram(m["num"])
        for m in mods:
            p = os.path.join(SITE, f"module-{m['num']}.html")
            if m["written"]:
                module_page(p, m["num"], acts)
            else:
                soon_page(p, m["num"])
        guide_page(os.path.join(SITE, "guide.html"))
        home_page(os.path.join(SITE, "index.html"), mods)
        drills_page(os.path.join(SITE, "guide.html"))
        print("visual layer applied")
    except Exception:
        traceback.print_exc()
        print("visual layer failed")


def finish_version(v):
    """Add the visual assets' hash to the ?v= stamps and keep the service worker sensible:
    precache the drills page and the visual CSS/JS, but not the images (they are cached as they are viewed)."""
    import glob, hashlib
    for p in glob.glob(os.path.join(SITE, "*.html")):
        t = open(p, encoding="utf-8").read()
        if "{{V}}" in t:
            open(p, "w", encoding="utf-8").write(t.replace("{{V}}", v))
    h = hashlib.sha1()
    for fn in ("assets/visuals.css", "assets/play.js"):
        h.update(open(os.path.join(SITE, fn), "rb").read())
    vv = v + "-" + h.hexdigest()[:5]
    for p in glob.glob(os.path.join(SITE, "*.html")) + [os.path.join(SITE, "sw.js")]:
        s = open(p, encoding="utf-8").read()
        s = s.replace("?v=" + v, "?v=" + vv)
        if p.endswith("sw.js"):
            m = re.search(r"const ASSETS = (\[.*?\]);", s)
            if m:
                assets = json.loads(m.group(1))
                for a in ("drills.html", "assets/visuals.css?v=" + vv, "assets/play.js?v=" + vv):
                    if a not in assets:
                        assets.append(a)
                s = s[:m.start(1)] + json.dumps(assets) + s[m.end(1):]
        open(p, "w", encoding="utf-8").write(s)
