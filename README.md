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
