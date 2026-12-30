# Soma (site)

Mobile-first, offline-ready site for the Soma curriculum: the science of the body and mind behind reading people.

**Live:** https://mhccog.github.io/soma/

Features: module map with progress rings, one page per module, tap-to-reveal quiz answers (with self-scoring), High / Medium / Low source badges, myth / contested flags, spaced reviews (day 1 / 3 / 7 / 21) with dates, dark mode, offline use via a service worker. Progress is stored only in your browser (`localStorage` key `soma.v1`).

## How it is built

The curriculum lives as plain markdown in `/workspace/soma/` (on the author's box): `backbone.md` and `modules/NN-slug.md`. `build.py` turns it into this static site.

```bash
# one-time: a virtualenv with the markdown package
python3 -m venv /workspace/.venv-soma && /workspace/.venv-soma/bin/pip install markdown

# every publish
cd /workspace/soma-site
/workspace/.venv-soma/bin/python build.py            # reads /workspace/soma by default
git add -A && git commit -m "Rebuild" && git push
```

What `build.py` does:
- Reads `backbone.md`. Each `### NN · Title` block is a module card. A module is **ready** when its heading links to `modules/NN-slug.md`; otherwise it shows as **Coming soon** with its outline.
- Only files linked from the backbone are published. Other files in `/workspace/soma` are ignored.
- Writes `index.html`, `guide.html` (the backbone's how-to, source key, flag key and business notes), `module-NN.html`, `manifest.webmanifest` and `sw.js`.
- **Bumps the service-worker cache name on every run** (`soma-v<build number>-<content hash>`), so phones pick up each deploy. The build number is kept in `build-version.txt`: commit it.

### Publishing a new module
1. Write `/workspace/soma/modules/NN-slug.md` in the same format as module 01 (60-second version, numbered chunks each ending with a "What this means when reading someone" blockquote, flags starting with 🚩 ⚠️ 🧪 ✅ 🔁, `## Self-quiz`, `## Spaced-review prompts`, `## Sources`, `## Answers` in a `<details>`).
2. In `backbone.md`, change that module's heading to `### NN · Title ✅ *written* → [`modules/NN-slug.md`](modules/NN-slug.md)`.
3. Re-run the build and push (above).

### Layout
```
build.py            the converter
src/                diagrams + icons (diagrams.py), service worker and manifest templates
assets/             style.css, app.js, icons, og.png (hand-written; icons rendered once)
*.html, sw.js       generated output: committed because GitHub Pages serves the repo root
```

The module markdown is also the source of truth for the site's content, so edit it there, not in the HTML.

## Visual-first layer

The site has a visual-first layer on top of the normal build. `build.py` still writes the plain pages first, then `src/visuals/visual_build.py` rearranges them: pictures and key points first, longer text folded into "Read the full section", and short tap / order / match / choose activities inside modules 01–07. It also writes `drills.html`.

Set `SOMA_VISUAL=0` to build the plain site with no visual layer.

Nothing in `/workspace/soma` is changed by this layer. Module text still comes from the markdown.

### Files
```
src/visuals/visual_build.py   post-build step: home, guide, modules, outlines, drills page
src/visuals/art.py            drawn anatomy (brain, brainstem, spinal cord) and small icons
src/visuals/activities.json   in-module "Try it" activities, keyed by module number
src/visuals/drills.json       the drill rounds and the four sessions
src/visuals/photo-credits.json  Wikimedia Commons credits for real photos
src/visuals/media/            compressed WebP pictures used by the site
assets/visuals.css            styles for the visual layer
assets/play.js                tap, order, match and choice engine; drill scores in localStorage "soma.visual.v1"
assets/visuals/               copied from src/visuals/media on each build
drills.html                   generated
```

Drill scores use a new key, `soma.visual.v1`. Module progress stays in `soma.v1`, and listen settings stay in `soma.listen.v1`.

The service worker precaches `drills.html`, `assets/visuals.css` and `assets/play.js`. It does not precache the pictures; those are cached when a page asks for them.

### Adding visuals and drills for a new module (08 and later)
1. Write and link the module as usual, then build. A newly written module gets the visual treatment automatically: its diagram moves up, key points are copied from the 60-second list, and longer explanations fold away. It still builds if you add no activities.
2. Picture on the home card and at the top of the module: put a WebP in `src/visuals/media/`, then add the module number to `CARD_ART` and `BANNERS` in `src/visuals/visual_build.py`. If you skip this, the home card uses the module's own diagram, or its icon.
3. "Try it" activities: add a list under the module number in `src/visuals/activities.json`. Each item needs `"after"` set to a chunk id on that page (`c1`, `c2`, ...), a `"type"` (`tap`, `order`, `match` or `choice`), a `"prompt"`, an `"answer"` and a `"why"`. Tap items also need `"art"` (`brain`, `stem`, `cord` or `body`). Choice items can name an `"image"` from `src/visuals/media/`.
4. Drills: add rounds to `"rounds"` in `src/visuals/drills.json` and put each round in a session. Keep headings, alt text and labels from naming the answer. Do not ask what a real photographed person feels, and do not treat a posture as a lie or a mood.
5. If you add a real photo, use an openly licensed file and add its credit to `src/visuals/photo-credits.json`.
6. Rebuild and check the page at phone width. Anatomy should stay drawn SVG, not a generated picture.
7. Created pictures: avoid the AI look (glossy or waxy surfaces, glowing or dramatic golden light, painterly fantasy detail, warped hands or objects, garbled text). Keep the site's one style: polished mid-century editorial screen-print illustration, limited inks of deep teal, pale teal, warm ochre, clay red and charcoal on warm cream paper, ink grain and carved hatching, believable proportions and environmental detail, with a narrow cream border. Don't swing to basic flat clip art. A real, openly licensed photo is fine where it looks more natural; credit it.
