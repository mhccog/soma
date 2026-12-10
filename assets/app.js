/* Soma · progress lives in localStorage ("soma.v1"). No accounts, no tracking. */
(function () {
  "use strict";
  var KEY = "soma.v1";
  var REVIEW_DAYS = [1, 3, 7, 21];
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || { m: {} }; } catch (e) { return { m: {} }; } }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }
  function mod(s, n) { return (s.m[n] = s.m[n] || { done: null, rev: {}, quiz: {} }); }
  function iso(d) { var z = new Date(d.getTime() - d.getTimezoneOffset() * 6e4); return z.toISOString().slice(0, 10); }
  function parse(i) { var p = i.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function addDays(i, n) { var d = parse(i); d.setDate(d.getDate() + n); return d; }
  function today() { return parse(iso(new Date())); }
  var fmt = new Intl.DateTimeFormat("en-GB", { weekday: "short", day: "numeric", month: "short" });

  /* theme */
  var root = document.documentElement;
  var tb = $("#themeBtn");
  if (tb) tb.addEventListener("click", function () {
    var dark = root.dataset.theme === "dark" || (root.dataset.theme === "auto" && matchMedia("(prefers-color-scheme: dark)").matches);
    var next = dark ? "light" : "dark";
    root.dataset.theme = next;
    try { localStorage.setItem("soma.theme", next); } catch (e) {}
  });

  /* reading progress bar */
  var bar = $(".progress-top i");
  function onScroll() {
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    if (bar) bar.style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + "%";
  }
  addEventListener("scroll", onScroll, { passive: true }); onScroll();

  /* reveal on scroll */
  var els = $$(".reveal-in");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    els.forEach(function (e) { io.observe(e); });
  } else els.forEach(function (e) { e.classList.add("in"); });

  function steps(m) { return (m.done ? 1 : 0) + REVIEW_DAYS.filter(function (d) { return m.rev[d]; }).length; }

  /* ---------- home ---------- */
  if (document.body.classList.contains("home")) {
    var s = load();
    var prompts = [
      "your own breathing. Fast or slow? High in the chest or low in the belly?",
      "one thing in the room you hadn't seen before.",
      "how your shoulders sit right now. Let them drop.",
      "the next voice you hear: pace, pitch, pauses.",
      "how you're standing. Weight even, or leaning on one leg?",
      "your hands. Still, busy, or tucked away?"
    ];
    var nf = $("#noticeFirst span");
    if (nf) nf.textContent = prompts[Math.floor(Date.now() / 864e5) % prompts.length];
    var totalReady = 0, doneReady = 0, sumSteps = 0, due = [];
    var t0 = today();
    $$(".card").forEach(function (c) {
      var n = c.dataset.num, m = mod(s, n), st = steps(m);
      var ready = c.classList.contains("written");
      var rp = $(".rp", c); if (rp) { rp.style.strokeDashoffset = String(100 - (ready ? st * 20 : 0)); rp.style.strokeOpacity = st ? 1 : 0; }
      if (ready) {
        totalReady++; sumSteps += st; if (m.done) doneReady++;
        if (m.done) REVIEW_DAYS.forEach(function (d) {
          if (!m.rev[d] && addDays(m.done, d) <= t0) due.push({ n: n, d: d, t: $("h3", c).textContent, when: addDays(m.done, d) });
        });
      }
    });
    var pct = totalReady ? Math.round(sumSteps / (totalReady * 5) * 100) : 0;
    if ($("#overall")) $("#overall").textContent = pct + "%";
    if ($("#doneCount")) $("#doneCount").textContent = doneReady;
    if (due.length) {
      $("#due").hidden = false;
      $("#dueList").innerHTML = due.map(function (x) {
        return '<li><a href="module-' + x.n + '.html#reviews"><span>Day ' + x.d + ' review · ' + x.n + ' ' + x.t.replace(/</g, "&lt;") + '</span><small>due ' + fmt.format(x.when) + "</small></a></li>";
      }).join("");
    }
    /* continue button: first unfinished ready module */
    var cont = $("#continueBtn");
    if (cont) {
      var cards = $$(".card.written");
      var any = cards.some(function (c) { return mod(s, c.dataset.num).done; });
      var next = cards.filter(function (c) { return !mod(s, c.dataset.num).done; })[0];
      if (any && next) { cont.textContent = "Continue · module " + next.dataset.num; cont.href = "module-" + next.dataset.num + ".html"; }
      else if (any && !next) { cont.textContent = "All ready modules done"; }
    }
  }

  /* ---------- module ---------- */
  var main = $("main.module");
  if (main) {
    var num = main.dataset.num, st0 = load(), m0 = mod(st0, num);
    /* quiz */
    var qs = $$(".q[data-q]");
    function score() {
      var had = qs.filter(function (q) { return q.classList.contains("had"); }).length;
      var seen = qs.filter(function (q) { return q.classList.contains("had") || q.classList.contains("missed"); }).length;
      var el = $(".quiz-score");
      if (el) el.textContent = seen ? "Score " + had + " / " + qs.length + (seen === qs.length ? (had === qs.length ? " · clean sweep" : " · re-read what you missed") : "") : "";
    }
    qs.forEach(function (q) {
      var n = q.dataset.q, btn = $(".reveal", q), ans = $(".ans", q);
      function mark(v) {
        q.classList.toggle("had", v === 1); q.classList.toggle("missed", v === 0);
      }
      if (m0.quiz[n] === 1 || m0.quiz[n] === 0) { mark(m0.quiz[n]); }
      btn.addEventListener("click", function () {
        var open = ans.hidden;
        ans.hidden = !open; btn.setAttribute("aria-expanded", String(open));
        btn.textContent = open ? "Hide answer" : "Tap to reveal answer";
      });
      $$(".self button", q).forEach(function (b) {
        b.addEventListener("click", function () {
          var v = +b.dataset.s; var s = load(); mod(s, num).quiz[n] = v; save(s); mark(v); score();
        });
      });
    });
    score();

    /* reviews */
    var fin = $("#finishBtn"), reset = $("#resetBtn"), rvs = $$(".rv");
    function paint() {
      var s = load(), m = mod(s, num), t = today();
      if (m.done) {
        fin.textContent = "Finished " + fmt.format(parse(m.done)); fin.disabled = true; fin.style.opacity = ".7"; reset.hidden = false;
      } else { fin.textContent = "I've finished this module"; fin.disabled = false; fin.style.opacity = ""; reset.hidden = true; }
      rvs.forEach(function (r) {
        var d = +r.dataset.day, dt = $(".rv-date", r);
        r.classList.toggle("done", !!m.rev[d]);
        if (!m.done) { dt.textContent = "day " + d + " after you finish"; r.classList.remove("due"); return; }
        var when = addDays(m.done, d);
        dt.textContent = (m.rev[d] ? "done · " : when < t ? "overdue · " : +when === +t ? "today · " : "") + fmt.format(when);
        r.classList.toggle("due", !m.rev[d] && when <= t);
      });
    }
    fin.addEventListener("click", function () { var s = load(); mod(s, num).done = iso(new Date()); save(s); paint(); });
    reset.addEventListener("click", function () { if (confirm("Reset progress for this module on this device?")) { var s = load(); delete s.m[num]; save(s); location.reload(); } });
    rvs.forEach(function (r) {
      $(".rv-check", r).addEventListener("click", function () {
        var s = load(), m = mod(s, num), d = +r.dataset.day;
        if (!m.done) { alert("Tap “I've finished this module” first so Soma can set your dates."); return; }
        m.rev[d] = !m.rev[d]; save(s); paint();
      });
    });
    paint();
  }

  if ("serviceWorker" in navigator && location.protocol.indexOf("http") === 0) {
    addEventListener("load", function () { navigator.serviceWorker.register("sw.js").catch(function () {}); });
  }
})();
