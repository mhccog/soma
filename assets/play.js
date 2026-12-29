/* Soma visual drills and module activities.
   Round types: tap (tap a part of a picture), choice (pick an answer), order (tap steps in order), match (pair items).
   Drill scores live in localStorage "soma.visual.v1". Module progress stays in "soma.v1" (untouched). */
(function () {
  "use strict";
  var KEY = "soma.visual.v1";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function shuffled(a) { var b = shuffle(a), n = 0; while (a.length > 2 && b.every(function (x, i) { return x === a[i]; }) && n++ < 10) b = shuffle(a); return b; }

  var ART = window.SOMA_ART || {};
  var DATA = window.SOMA_DRILLS || null;

  /* ------------------------------------------------------------ rendering one round */
  function picture(r) {
    if (r.art && ART[r.art]) return '<div class="vx-pic vx-svg">' + ART[r.art] + "</div>";
    if (r.image) {
      var tag = r.kind === "photo" ? "Real photo" : "Created scene";
      return '<figure class="vx-pic"><img src="assets/visuals/' + esc(r.image) + '" alt="' + esc(r.alt || "") + '" loading="lazy" decoding="async"><span class="vx-kind">' + tag + "</span></figure>";
    }
    return "";
  }

  function mount(host, r, opts) {
    opts = opts || {};
    var state = { tries: 0, done: false, firstTry: true };
    var html = '<div class="vx-round" data-type="' + r.type + '">';
    if (opts.head) html += opts.head;
    html += '<p class="vx-prompt">' + esc(r.prompt) + "</p>";
    html += picture(r);
    if (r.type === "tap") html += '<p class="vx-hint">Tap a part of the picture.</p>';
    if (r.type === "choice") {
      html += '<div class="vx-opts">' + r.options.map(function (o, i) {
        return '<button type="button" class="vx-opt" data-id="' + esc(o.id) + '"><span class="vx-letter">' + "ABCD"[i] + '</span><span>' + esc(o.label) + "</span></button>";
      }).join("") + "</div>";
    }
    if (r.type === "order") {
      var items = shuffled(r.items);
      html += '<ol class="vx-slots" aria-label="Your order">' + r.items.map(function (_, i) { return '<li class="vx-slot"><span class="vx-sn">' + (i + 1) + "</span></li>"; }).join("") + "</ol>";
      html += '<div class="vx-pool">' + items.map(function (it) {
        return '<button type="button" class="vx-card" data-id="' + esc(it.id) + '">' + (it.icon && ART.tiles && ART.tiles[it.icon] ? ART.tiles[it.icon] : "") + '<span>' + esc(it.label) + "</span></button>";
      }).join("") + "</div>";
      html += '<div class="vx-order-actions"><button type="button" class="vx-link" data-a="undo">Undo</button><button type="button" class="vx-link" data-a="clear">Start again</button></div>';
    }
    if (r.type === "match") {
      html += '<p class="vx-hint">Tap a sense, then tap its job.</p><div class="vx-match"><div class="vx-ml">' +
        r.left.map(function (it) { return '<button type="button" class="vx-m vx-ml-i" data-id="' + esc(it.id) + '">' + (it.icon && ART.tiles && ART.tiles[it.icon] ? ART.tiles[it.icon] : "") + '<span>' + esc(it.label) + '</span><i class="vx-pair"></i></button>'; }).join("") +
        '</div><div class="vx-mr">' + shuffled(r.right).map(function (it) { return '<button type="button" class="vx-m vx-mr-i" data-id="' + esc(it.id) + '"><span>' + esc(it.label) + '</span><i class="vx-pair"></i></button>'; }).join("") + "</div></div>";
    }
    html += '<div class="vx-fb" role="status" aria-live="polite" hidden></div>';
    if (opts.next) html += '<div class="vx-next" hidden><button type="button" class="btn primary" data-a="next">' + esc(opts.nextLabel || "Next") + "</button></div>";
    html += "</div>";
    host.innerHTML = html;
    var root = $(".vx-round", host);

    function feedback(ok, title, body) {
      var fb = $(".vx-fb", root);
      fb.hidden = false;
      fb.className = "vx-fb " + (ok ? "ok" : "no");
      fb.innerHTML = '<b>' + esc(title) + "</b>" + (body ? "<p>" + esc(body) + "</p>" : "");
    }
    function finish(ok) {
      state.done = true;
      var nx = $(".vx-next", root); if (nx) nx.hidden = false;
      if (opts.onDone) opts.onDone(ok && state.firstTry, state);
    }
    function label(id) { return (r.labels && r.labels[id]) || id; }

    if (r.type === "tap") {
      var regions = $$(".vx-region", root);
      regions.forEach(function (g) {
        function pick() {
          if (state.done) return;
          var id = g.dataset.region;
          if (id === r.answer) {
            g.classList.add("right");
            regions.forEach(function (x) { x.classList.add("locked"); });
            feedback(true, state.firstTry ? "Yes. " + label(id) + "." : "That's it. " + label(id) + ".", r.why);
            finish(true);
          } else {
            state.firstTry = false;
            g.classList.add("wrong");
            setTimeout(function () { g.classList.remove("wrong"); }, 900);
            feedback(false, "Not that one.", "You tapped the " + label(id).toLowerCase() + ". Try again.");
          }
        }
        g.addEventListener("click", pick);
        g.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pick(); } });
      });
    }

    if (r.type === "choice") {
      $$(".vx-opt", root).forEach(function (b) {
        b.addEventListener("click", function () {
          if (state.done || b.classList.contains("wrong")) return;
          if (b.dataset.id === r.answer) {
            b.classList.add("right");
            $$(".vx-opt", root).forEach(function (x) { x.disabled = true; });
            feedback(true, state.firstTry ? "Yes." : "Yes, that's the one.", r.why);
            finish(true);
          } else {
            state.firstTry = false;
            b.classList.add("wrong");
            b.disabled = true;
            feedback(false, "Not quite.", "Try another answer.");
          }
        });
      });
    }

    if (r.type === "order") {
      var seq = [];
      function paintOrder() {
        var slots = $$(".vx-slot", root);
        slots.forEach(function (s, i) {
          var id = seq[i];
          var card = id ? $('.vx-card[data-id="' + id + '"]', root) : null;
          s.classList.toggle("filled", !!id);
          s.innerHTML = '<span class="vx-sn">' + (i + 1) + "</span>" + (card ? '<span class="vx-sl">' + esc($("span:last-child", card).textContent) + "</span>" : "");
        });
        $$(".vx-card", root).forEach(function (c) { c.classList.toggle("used", seq.indexOf(c.dataset.id) >= 0); c.disabled = seq.indexOf(c.dataset.id) >= 0 || state.done; });
      }
      function checkOrder() {
        var ok = seq.every(function (id, i) { return id === r.answer[i]; });
        var slots = $$(".vx-slot", root);
        if (ok) {
          slots.forEach(function (s) { s.classList.add("right"); });
          feedback(true, state.firstTry ? "Yes, that's the order." : "That's the order.", r.why);
          state.done = true; paintOrder(); finish(true);
        } else {
          state.firstTry = false;
          slots.forEach(function (s, i) { s.classList.toggle("wrong", seq[i] !== r.answer[i]); s.classList.toggle("right", seq[i] === r.answer[i]); });
          feedback(false, "Not yet.", "The steps marked in red are out of place. Undo or start again.");
        }
      }
      $$(".vx-card", root).forEach(function (c) {
        c.addEventListener("click", function () {
          if (state.done || seq.indexOf(c.dataset.id) >= 0) return;
          seq.push(c.dataset.id); paintOrder();
          if (seq.length === r.answer.length) checkOrder();
        });
      });
      root.addEventListener("click", function (e) {
        var b = e.target.closest("[data-a]"); if (!b || state.done) return;
        if (b.dataset.a === "undo") seq.pop();
        if (b.dataset.a === "clear") seq = [];
        if (b.dataset.a === "undo" || b.dataset.a === "clear") { $$(".vx-slot", root).forEach(function (s) { s.classList.remove("wrong", "right"); }); $(".vx-fb", root).hidden = true; paintOrder(); }
      });
      paintOrder();
    }

    if (r.type === "match") {
      var sel = null, pairs = {}, n = 0, mistakes = 0;
      var total = r.left.length;
      $$(".vx-ml-i", root).forEach(function (b) {
        b.addEventListener("click", function () {
          if (state.done || b.classList.contains("paired")) return;
          $$(".vx-ml-i", root).forEach(function (x) { x.classList.remove("sel"); });
          sel = b; b.classList.add("sel");
        });
      });
      $$(".vx-mr-i", root).forEach(function (b) {
        b.addEventListener("click", function () {
          if (state.done || b.classList.contains("paired")) return;
          if (!sel) { feedback(false, "Pick a sense first.", "Tap one on the left, then its job."); return; }
          if (r.answer[sel.dataset.id] === b.dataset.id) {
            n++;
            var mark = String(n);
            sel.classList.remove("sel"); sel.classList.add("paired"); b.classList.add("paired");
            $(".vx-pair", sel).textContent = mark; $(".vx-pair", b).textContent = mark;
            sel = null;
            if (n === total) {
              state.firstTry = mistakes === 0;
              feedback(true, mistakes === 0 ? "All matched, first time." : "All matched.", r.why);
              finish(true);
            } else feedback(true, "Matched.", n + " of " + total + ".");
          } else {
            mistakes++;
            b.classList.add("wrong"); setTimeout(function () { b.classList.remove("wrong"); }, 800);
            feedback(false, "Not a match.", "Try a different job for that sense.");
          }
        });
      });
    }

    var nb = $('[data-a="next"]', root);
    if (nb) nb.addEventListener("click", function () { if (opts.onNext) opts.onNext(); });
    return state;
  }

  /* ------------------------------------------------------------ drills page */
  function drillsPage() {
    var app = $("#vxApp"); if (!app || !DATA) return;
    var S = load(); S.rounds = S.rounds || {};
    var rounds = DATA.rounds, sessions = DATA.sessions;

    function best(id) { return S.rounds[id]; }
    function sessionRounds(sid) { return rounds.filter(function (r) { return r.session === sid; }); }
    function solvedCount() { return rounds.filter(function (r) { return best(r.id); }).length; }

    function home() {
      var solved = solvedCount();
      var h = '<section class="vx-dhero"><p class="eyebrow">Visual drills</p><h1>Work it out from the picture.</h1>' +
        '<p class="vx-lede">Twenty short rounds in four sessions. Tap, order, match or choose. You get feedback straight away.</p>' +
        '<div class="vx-prog"><div class="vx-prog-ring" style="--p:' + Math.round(solved / rounds.length * 100) + '"><b>' + solved + '</b><small>/ ' + rounds.length + '</small></div>' +
        '<div><b>' + (solved === rounds.length ? "All rounds solved" : solved + " of " + rounds.length + " rounds solved") + '</b><span>Saved on this device only.</span></div></div>' +
        '<button class="btn primary vx-big" type="button" data-go="all">' + (solved ? "Keep going" : "Start the drills") + "</button></section>";
      h += '<section class="vx-sessions">' + sessions.map(function (s, i) {
        var rs = sessionRounds(s.id), done = rs.filter(function (r) { return best(r.id); }).length;
        var pics = rs.filter(function (r) { return r.image; }).slice(0, 1);
        var thumb = pics.length ? '<img src="assets/visuals/' + pics[0].image + '" alt="" loading="lazy" decoding="async">' :
          '<div class="vx-thumb-svg">' + (ART[rs[0].art || (rs[0].type === "match" ? "senses" : "pathway")] || "") + "</div>";
        return '<a class="vx-session" href="#s=' + s.id + '"><div class="vx-sthumb">' + thumb + '<span class="vx-snum">' + (i + 1) + '</span></div>' +
          '<div class="vx-sbody"><b>' + esc(s.title) + '</b><span>' + esc(s.blurb) + '</span><div class="vx-dots">' + rs.map(function (r) { return '<i class="' + (best(r.id) ? "on" : "") + '"></i>'; }).join("") + '<small>' + done + "/" + rs.length + "</small></div></div></a>";
      }).join("") + "</section>";
      h += credits();
      app.innerHTML = h;
      $$("[data-go]", app).forEach(function (b) { b.addEventListener("click", function () { start(b.dataset.go); }); });
      window.scrollTo(0, 0);
    }

    function credits() {
      var c = window.SOMA_CREDITS || {};
      var rows = Object.keys(c).map(function (k) {
        var m = c[k];
        return '<li><img src="assets/visuals/' + k + '.webp" alt="" loading="lazy" decoding="async"><div><a href="' + esc(m.page) + '" target="_blank" rel="noopener">' + esc(m.title.replace(/\.(jpg|jpeg)$/i, "")) + "</a><span>" + esc(m.artist) + " · " + (m.licurl ? '<a href="' + esc(m.licurl) + '" target="_blank" rel="noopener">' + esc(m.lic) + "</a>" : esc(m.lic)) + (m.note ? " · " + esc(m.note) : "") + "</span></div></li>";
      }).join("");
      return '<details class="vx-credits"><summary>Photo credits</summary><p class="small">Real photos come from Wikimedia Commons and are used under the licences below. They were resized and compressed. Created scenes are illustrations made for Soma, not photographs. Anatomy pictures are drawn for Soma.</p><ul>' + rows + "</ul></details>";
    }

    var queue = [], qi = 0, score = 0, sid = "";
    function start(which) {
      sid = which;
      queue = which === "all" ? rounds.slice() : sessionRounds(which);
      if (which === "all") {
        var un = queue.filter(function (r) { return !best(r.id); });
        queue = un.length ? un : queue;
      }
      qi = 0; score = 0;
      show();
    }
    function show() {
      if (qi >= queue.length) return results();
      var r = queue[qi];
      var sess = sessions.filter(function (s) { return s.id === r.session; })[0];
      var head = '<div class="vx-top"><button type="button" class="vx-link" data-a="quit">← Drills</button><span>' + esc(sess.title) + " · " + (qi + 1) + " of " + queue.length + '</span></div>' +
        '<div class="vx-bar"><i style="width:' + (qi / queue.length * 100) + '%"></i></div>';
      mount(app, r, {
        head: head, next: true, nextLabel: qi + 1 === queue.length ? "See results" : "Next",
        onDone: function (first) {
          if (first) score++;
          S.rounds[r.id] = S.rounds[r.id] || { solved: true };
          S.rounds[r.id].first = S.rounds[r.id].first || first;
          save(S);
        },
        onNext: function () { qi++; show(); }
      });
      var q = $('[data-a="quit"]', app); if (q) q.addEventListener("click", home);
      window.scrollTo(0, 0);
    }
    function results() {
      var n = queue.length;
      app.innerHTML = '<section class="vx-results"><div class="vx-prog-ring big" style="--p:' + Math.round(score / n * 100) + '"><b>' + score + '</b><small>/ ' + n + '</small></div>' +
        "<h1>" + (score === n ? "All first time." : score >= n * 0.6 ? "Good work." : "Worth another look.") + "</h1>" +
        "<p>" + score + " of " + n + " solved on the first try.</p>" +
        '<div class="vx-dots big">' + queue.map(function (r) { return '<i class="' + (best(r.id) ? "on" : "") + '"></i>'; }).join("") + "</div>" +
        '<div class="cta"><button class="btn primary" type="button" data-a="again">Play again</button><button class="btn ghost" type="button" data-a="home">All sessions</button></div>' +
        '<p class="small"><a href="./">Back to modules</a></p></section>';
      $('[data-a="again"]', app).addEventListener("click", function () { start(sid); });
      $('[data-a="home"]', app).addEventListener("click", home);
      window.scrollTo(0, 0);
    }
    home();
    function fromHash() {
      var want = (location.hash.match(/s=[a-z0-9]+/) || [])[0];
      if (want) start(want.slice(2));
    }
    addEventListener("hashchange", fromHash);
    fromHash();
  }

  /* ------------------------------------------------------------ module activities */
  function activities() {
    $$(".vx-activity").forEach(function (el) {
      var r;
      try { r = JSON.parse($("script.vx-data", el).textContent); } catch (e) { return; }
      var body = document.createElement("div");
      el.appendChild(body);
      mount(body, r, {});
    });
  }

  /* ------------------------------------------------------------ home drill card progress */
  function homeCard() {
    var el = $("#vxHomeProg"); if (!el || !DATA) return;
    var S = load(); S.rounds = S.rounds || {};
    var solved = DATA.rounds.filter(function (r) { return S.rounds[r.id]; }).length;
    el.textContent = solved ? solved + " of " + DATA.rounds.length + " solved" : DATA.rounds.length + " rounds · 4 short sessions";
    var bar = $("#vxHomeBar i"); if (bar) bar.style.width = (solved / DATA.rounds.length * 100) + "%";
  }

  /* open folded sections when jumping to an anchor inside them */
  function openHash() {
    if (!location.hash) return;
    var t; try { t = document.querySelector(location.hash); } catch (e) { return; }
    while (t) { if (t.tagName === "DETAILS") t.open = true; t = t.parentElement; }
  }
  addEventListener("hashchange", openHash);

  var booted = false;
  function boot() { if (booted) return; booted = true; drillsPage(); activities(); homeCard(); openHash(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
