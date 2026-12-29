/* Soma · Listen. Reads any page aloud with the browser's built-in speech (Web Speech API).
   On-device voices only: no account, no paid service, works offline once the page is cached.
   Voice, speed and quiz setting are remembered in localStorage "soma.listen.v1". */
(function () {
  "use strict";
  var SS = window.speechSynthesis;
  var HAS = !!(SS && window.SpeechSynthesisUtterance);
  var KEY = "soma.listen.v1";
  var RATES = [0.75, 1, 1.25, 1.5, 1.75, 2];
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(ST)); } catch (e) {} }
  var ST = Object.assign({ voice: "", rate: 1, quizPause: true, follow: true }, load());
  if (RATES.indexOf(+ST.rate) < 0) ST.rate = 1;

  /* ------------------------------------------------------------------ sections */
  var pageName = (document.title || "Soma").replace(/\s*·\s*Soma\s*$/, "");
  function clean0(s) { return String(s || "").replace(/\s+/g, " ").trim(); }
  /* heading text with spaces between child elements (e.g. the number badge and the title) */
  function htext(h) {
    if (!h) return "";
    var out = [];
    (function walk(n) { Array.prototype.forEach.call(n.childNodes, function (c) {
      if (c.nodeType === 3) out.push(c.nodeValue);
      else if (c.nodeType === 1 && !c.classList.contains("lsn-here")) { out.push(" "); walk(c); out.push(" "); }
    }); })(h);
    return clean0(out.join("")).replace(/^[?↻§]\s*/, "").replace(/^Aa\s+/, "");
  }
  function splitByHeadings(container, prefix) {
    if (!prefix) { var h1 = $("h1", container); prefix = h1 ? htext(h1) : "Introduction"; }
    var out = [], cur = null, intro = { title: prefix || "Introduction", nodes: [] };
    Array.prototype.forEach.call(container.childNodes, function (n) {
      if (n.nodeType === 1 && /^H[12]$/.test(n.tagName)) {
        cur = { title: htext(n), nodes: [n] }; out.push(cur);
      } else if (n.nodeType === 1 && n.tagName === "DETAILS" && n.classList.contains("vx-fold")) {
        cur = { title: titleOf(n), nodes: [n] }; out.push(cur); cur = null;
      } else if (n.nodeType === 1 && n.tagName === "HR") {
        /* skip rules */
      } else (cur || intro).nodes.push(n);
    });
    if (intro.nodes.some(function (n) { return clean0(n.textContent); })) out.unshift(intro);
    return out;
  }
  function titleOf(el) {
    var h = $("h1, h2", el);
    var t = h ? htext(h) : "";
    if (!t && el.tagName === "FIGURE") t = clean0(($("figcaption", el) || {}).textContent) || "Diagram";
    if (!t && el.tagName === "DETAILS") t = clean0(($("summary", el) || {}).textContent) || "More";
    return t || "Section";
  }
  var SECS = [];
  function collect() {
    var main = $("main"); if (!main) return [];
    var out = [];
    if (document.body.classList.contains("module") && $("main.module")) {
      var hero = $(".mhero", main); if (hero) out.push({ title: titleOf(hero), nodes: [hero] });
      var wrap = $(".prose", main) || main;
      Array.prototype.forEach.call(wrap.children, function (ch) {
        if (ch.matches("section, figure.diagram, details.connects, .outline")) out.push({ title: titleOf(ch), nodes: [ch] });
      });
    } else if ($("main.guide") || document.body.classList.contains("soonp")) {
      var outline = $(".outline", main);
      if (outline && !$("main.guide")) {
        var hero2 = $(".mhero", main); if (hero2) out.push({ title: titleOf(hero2), nodes: [hero2] });
        out = out.concat(splitByHeadings(outline, "What's planned"));
        var pg = $(".pager", main); if (pg) out.push({ title: "Next and previous", nodes: [pg] });
      } else out = splitByHeadings(main, $("main.guide") ? "Guide" : "");
    } else {
      Array.prototype.forEach.call(main.children, function (ch) {
        if (ch.matches("section") && !ch.hidden) out.push({ title: titleOf(ch), nodes: [ch] });
      });
      if (main.classList.contains("vx-drills")) {
        /* drills page: read the drill list and photo credits, never the round itself (its options would give answers away) */
        var app = $("#vxApp", main);
        if (app && $(".vx-dhero", app)) {
          out.push({ title: "Visual drills", nodes: [$(".vx-dhero", app)] });
          if ($(".vx-sessions", app)) out.push({ title: "Sessions", nodes: [$(".vx-sessions", app)] });
          if ($(".vx-credits", app)) out.push({ title: "Photo credits", nodes: [$(".vx-credits", app)] });
        }
      }
    }
    out.forEach(function (s, i) {
      s.i = i;
      var host = s.nodes.filter(function (n) { return n.nodeType === 1 && n.tagName !== "HR"; })[0];
      s.el = host && host.parentElement && s.nodes.length > 1 ? null : host;
      s.anchor = $("h1, h2", host || document.createElement("div")) || host;
      if (!s.id) s.id = "lsn-s" + i;
    });
    out = out.filter(function (s) { return /[A-Za-z0-9]/.test(textFromNodes(s.nodes)); });
    out.forEach(function (s, i) { s.i = i; });
    return out;
  }

  /* ------------------------------------------------------------------ text for speech */
  var DROP = "svg,script,style,noscript,button,.vx-hint,.vx-slots,.vx-order-actions,.vx-next,.vx-top,.vx-bar,.vx-kind,.lsn-here,.chunknav,a.cite,.self,.quiz-score,.rv-date,.src-n,.mark,.hero-bg,canvas,input,select";
  var BLOCK = "p,li,div,h1,h2,h3,h4,h5,h6,summary,dt,dd,section,article,ul,ol,figcaption,blockquote,aside,tr,figure,details,table";
  var EMOJI = /[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{2300}-\u{23FF}\u{2190}-\u{21FF}\u{25A0}-\u{25FF}\u{2700}-\u{27BF}\u{3030}\u{FE0F}\u{200D}\u{20E3}]/gu;

  function clean(s) {
    return String(s || "")
      .replace(EMOJI, "")
      .replace(/\[\d{1,2}\]\s*[–-]\s*\[\d{1,2}\]/g, "")
    .replace(/\[\d{1,2}\](\s*\[\d{1,2}\])*/g, "")
      .replace(/§\s*(\d+)/g, "section $1")
    .replace(/https?:\/\/\S+/g, "")
    .replace(/\/(?=\w)/g, " / ")
    .replace(/\s+\/\s+/g, ", ")
    .replace(/\s=\s/g, " is ")
    .replace(/\s\/\s/g, ", ")
      .replace(/→|›|»|←/g, ", ").replace(/≠/g, " is not ").replace(/[·•|]/g, ", ").replace(/&/g, " and ")
      .replace(/(\d)\s*[–-]\s*(\d)/g, "$1 to $2").replace(/\s[–—]\s/g, ", ")
      .replace(/(\d+(?:\.\d+)?)\s*×/g, "$1 times").replace(/×/g, " times ")
      .replace(/(\d)\s*%/g, "$1 percent").replace(/≈/g, "about ").replace(/\+/g, " plus ")
      .replace(/\bbn\b/g, "billion")
      .replace(/_{2,}/g, " ")
      .replace(/[ \t]+/g, " ")
      .replace(/[ \t]+([.,;:!?])/g, "$1");
  }
  function endStop(s) { return /[.!?:;…]["'”’)]?$/.test(s) ? s : s + "."; }
  function prep(c) {
    /* labels that should be spoken as their own short line */
    $$(".tk-tag", c).forEach(function (x) { x.textContent = "What this means when reading someone."; });
    $$(".flag-tag", c).forEach(function (x) { x.textContent = "Flag, " + clean0(x.textContent) + "."; });
    $$(".sib-tag", c).forEach(function (x) { x.textContent = "Say it better."; });
    $$(".sib-l", c).forEach(function (x) { x.appendChild(document.createTextNode(": ")); });
    $$(".cn", c).forEach(function (x) { if (/^\d+$/.test(clean0(x.textContent))) x.appendChild(document.createTextNode(". ")); else x.textContent = ""; });
    $$(".wd-s i", c).forEach(function (x) { x.textContent = "You could say:"; });
    $$(".eyebrow", c).forEach(function (x) { x.remove(); });
    $$(".pill", c).forEach(function (x) { x.remove(); });
    /* tables: header cells become labels */
    $$("table", c).forEach(function (t) {
      var heads = $$("thead th", t).map(function (h) { return clean0(h.textContent); });
      $$("tbody tr", t).forEach(function (tr) {
        $$("td, th", tr).forEach(function (td, k) {
          if (heads[k] && k > 0) td.insertBefore(document.createTextNode(heads[k] + ": "), td.firstChild);
          td.appendChild(document.createTextNode(". "));
        });
      });
      var th = $("thead", t); if (th) th.remove();
    });
    /* quiz */
    $$(".q", c).forEach(function (q) {
      var n = $(".q-n", q); if (n) n.textContent = "Question " + clean0(n.textContent) + ".";
      var ans = $(".ans", q);
      if (ans && !ans.hidden) {
        var t = $(".ans-t", ans); if (t) t.insertBefore(document.createTextNode("Answer: "), t.firstChild);
      } else if (ans) {
        ans.remove();
        if (ST.quizPause) q.appendChild(document.createTextNode(" Pause, and answer in your head."));
      }
    });
    /* reviews */
    $$(".rv", c).forEach(function (r) { var b = $(".rv-b b", r); if (b) b.appendChild(document.createTextNode(".")); });
    /* sources */
    $$("li.src", c).forEach(function (li) {
      var b = $(".badge", li), note = $(".src-note", li);
      if (b) { var nt = note ? clean0(note.textContent) : ""; b.textContent = "Rated " + clean0(b.textContent) + (nt ? (/^[(,]/.test(nt) ? " " : ", ") : "."); }
      var u = $(".src-u b", li); if (u) u.textContent = "Used for:";
    });
    $$("details:not([open]):not(.connects):not(.vx-fold) > *:not(summary)", c).forEach(function (x) { x.remove(); });
    $$(".mnum > span:first-of-type", c).forEach(function (x) { x.appendChild(document.createTextNode(".")); });
    $$(".wd-s", c).forEach(function (x) { x.insertBefore(document.createTextNode(" "), x.firstChild); });
    $$(".wd-t", c).forEach(function (x) { x.appendChild(document.createTextNode(". ")); });
    $$(".notice-first b", c).forEach(function (x) { x.appendChild(document.createTextNode(": ")); });
    $$(".cta a, .stats li", c).forEach(function (x) { x.appendChild(document.createTextNode(". ")); });
    $$(".keygrid .badge, .rate .badge", c).forEach(function (x) { x.appendChild(document.createTextNode(". ")); });
    $$(".cnum", c).forEach(function (x) { var pill = $(".pill", x); if (pill) pill.remove(); x.appendChild(document.createTextNode(". ")); });
    $$(".pager a", c).forEach(function (x) { var sm = $("small", x); if (sm) sm.appendChild(document.createTextNode(": ")); x.appendChild(document.createTextNode(". ")); });
    $$("a.src-link", c).forEach(function (x) { x.remove(); });
  }
  function textFromNodes(nodes) {
    var box = document.createElement("div");
    nodes.forEach(function (n) { box.appendChild(n.cloneNode(true)); });
    prep(box);
    $$(DROP, box).forEach(function (x) { x.remove(); });
    $$("[hidden]", box).forEach(function (x) { x.remove(); });
    $$(BLOCK, box).forEach(function (x) { x.appendChild(document.createTextNode("\n")); });
    $$("br", box).forEach(function (x) { x.replaceWith(document.createTextNode("\n")); });
    $$("td, th", box).forEach(function (x) { x.appendChild(document.createTextNode(" ")); });
    var lines = clean(box.textContent).split("\n").map(function (s) { return s.trim().replace(/^[,.;:]\s*/, ""); })
      .filter(function (s) { return s && /[A-Za-z0-9]/.test(s); });
    return lines.map(endStop).join(" ").replace(/\.\s*\./g, ".").replace(/,\s*\./g, ".").replace(/\s+/g, " ").trim();
  }

  /* sentence chunks: short utterances avoid the cutoff some mobile browsers apply to long speech */
  var MAX = 200;
  function sentences(text) {
    var parts = [], re = /[^.!?…]+(?:[.!?…]+["'”’)]*|$)/g, m;
    while ((m = re.exec(text))) { var s = m[0].trim(); if (s) parts.push(s); }
    var out = [];
    parts.forEach(function (s) {
      while (s.length > MAX) {
        var cut = -1, r2 = /[,;:]\s/g, mm;
        while ((mm = r2.exec(s))) { if (mm.index + 1 <= MAX) cut = mm.index + 1; else break; }
        if (cut < 40) { cut = s.lastIndexOf(" ", MAX); if (cut < 40) cut = MAX; }
        out.push(s.slice(0, cut).trim()); s = s.slice(cut).trim();
      }
      if (s) out.push(s);
    });
    /* merge tiny bits into the previous chunk */
    var merged = [];
    out.forEach(function (s) {
      if (merged.length && (s.length < 18 || merged[merged.length - 1].length < 12) && !/^(Say it better|Flag|Question|Answer|Pause|What this means)/.test(s) && !/^(Say it better|Flag,)/.test(merged[merged.length - 1]) && (merged[merged.length - 1].length + s.length) < MAX)
        merged[merged.length - 1] += " " + s;
      else merged.push(s);
    });
    return merged;
  }

  /* ------------------------------------------------------------------ voices */
  var voices = [];
  function langRank(v) {
    var l = (v.lang || "").replace("_", "-").toLowerCase();
    if (l === "en-gb") return 0;
    if (l.indexOf("en") === 0) return 1;
    return 2;
  }
  function refreshVoices() {
    if (!HAS) return;
    try { voices = SS.getVoices() || []; } catch (e) { voices = []; }
    voices = voices.slice().sort(function (a, b) {
      return langRank(a) - langRank(b) || String(a.lang).localeCompare(String(b.lang)) || String(a.name).localeCompare(String(b.name));
    });
    fillVoiceSelect();
  }
  function pickVoice() {
    if (!voices.length) return null;
    var v = voices.filter(function (x) { return x.voiceURI === ST.voice; })[0];
    if (v) return v;
    return voices.filter(function (x) { return langRank(x) === 0; })[0] ||
      voices.filter(function (x) { return langRank(x) < 2 && x.default; })[0] ||
      voices.filter(function (x) { return langRank(x) < 2; })[0] || voices[0];
  }
  if (HAS) {
    refreshVoices();
    try { SS.addEventListener("voiceschanged", refreshVoices); } catch (e) { SS.onvoiceschanged = refreshVoices; }
    var tries = 0, poll = setInterval(function () { refreshVoices(); if (voices.length || ++tries > 20) clearInterval(poll); }, 300);
  }

  /* ------------------------------------------------------------------ player state */
  var cur = -1, chunks = [], ci = 0, playing = false, token = 0, intro = true;
  var keepers = []; /* hold utterance refs: some browsers garbage-collect them mid-speech */

  /* keep-alive: a near-silent looping sound plus lock-screen controls, where the browser allows it */
  var silent = null;
  function silentURL() {
    var sr = 8000, n = sr, buf = new ArrayBuffer(44 + n * 2), dv = new DataView(buf);
    function w(o, s) { for (var i = 0; i < s.length; i++) dv.setUint8(o + i, s.charCodeAt(i)); }
    w(0, "RIFF"); dv.setUint32(4, 36 + n * 2, true); w(8, "WAVE"); w(12, "fmt "); dv.setUint32(16, 16, true);
    dv.setUint16(20, 1, true); dv.setUint16(22, 1, true); dv.setUint32(24, sr, true); dv.setUint32(28, sr * 2, true);
    dv.setUint16(32, 2, true); dv.setUint16(34, 16, true); w(36, "data"); dv.setUint32(40, n * 2, true);
    for (var i = 0; i < n; i++) dv.setInt16(44 + i * 2, i % 2 ? 1 : -1, true);
    var bytes = new Uint8Array(buf), bin = "";
    for (var j = 0; j < bytes.length; j++) bin += String.fromCharCode(bytes[j]);
    return "data:audio/wav;base64," + btoa(bin);
  }
  function keepAlive(on) {
    try {
      if (on) {
        if (!silent) { silent = new Audio(silentURL()); silent.loop = true; silent.volume = 0.02; silent.setAttribute("playsinline", ""); }
        var p = silent.play(); if (p && p.catch) p.catch(function () {});
      } else if (silent) silent.pause();
    } catch (e) {}
    try { if (navigator.mediaSession) navigator.mediaSession.playbackState = on ? "playing" : "paused"; } catch (e) {}
  }
  if (navigator.mediaSession) {
    var ms = function (a, f) { try { navigator.mediaSession.setActionHandler(a, f); } catch (e) {} };
    ms("play", function () { if (cur >= 0) resume(); else startAt(0); });
    ms("pause", function () { pause(); });
    ms("stop", function () { stop(); });
    ms("nexttrack", function () { nextSec(); });
    ms("previoustrack", function () { prevSec(); });
  }
  function meta() {
    try {
      if (navigator.mediaSession && window.MediaMetadata && cur >= 0)
        navigator.mediaSession.metadata = new MediaMetadata({ title: SECS[cur].title, artist: pageName, album: "Soma" });
    } catch (e) {}
  }

  function cancelSpeech() { try { if (HAS) SS.cancel(); } catch (e) {} }

  function speakChunk() {
    var my = ++token;
    keepAlive(true);
    if (!HAS) { showMsg("This browser has no built-in speech. Try Safari or Chrome."); return; }
    var text = chunks[ci] || "";
    var u = new SpeechSynthesisUtterance(text);
    var v = pickVoice(); if (v) { u.voice = v; u.lang = v.lang; } else u.lang = "en-GB";
    u.rate = +ST.rate;
    var began = false;
    u.onstart = function () { began = true; };
    u.onend = function () { began = true; if (my === token && playing) afterChunk(); };
    u.onerror = function (e) {
      if (my !== token || !playing) return;
      var er = e && e.error;
      if (er === "interrupted" || er === "canceled") return;
      if (er === "not-allowed") { pause(); showMsg("Tap play to start the voice."); return; }
      setTimeout(function () { if (my === token && playing) afterChunk(); }, 200);
    };
    keepers.push(u); if (keepers.length > 6) keepers.shift();
    var go = function () { if (my !== token || !playing) return; try { if (SS.paused) SS.resume(); SS.speak(u); } catch (e) {} };
    var busy = false; try { busy = SS.speaking || SS.pending || SS.paused; } catch (e) {}
    /* some browsers (iPhone especially) drop a speak() that comes straight after cancel() */
    if (busy) { cancelSpeech(); setTimeout(go, 120); } else go();
    setTimeout(function () {
      if (my !== token || !playing || began || SS.speaking) return;
      cancelSpeech();
      setTimeout(function () { if (my === token && playing) { try { SS.speak(u); } catch (e) {} } }, 150);
      setTimeout(function () {
        if (my === token && playing && !began && !SS.speaking) { pause(); showMsg("No sound? Check the volume and the silent switch, then tap play."); }
      }, 4000);
    }, 3000);
  }
  function afterChunk() {
    if (ci + 1 < chunks.length) {
      ci++;
      var gap = /^Pause, and answer/.test(chunks[ci - 1]) ? 2200 : (/^Answer:/.test(chunks[ci]) ? 900 : 60);
      var my = token;
      setTimeout(function () { if (my === token && playing) speakChunk(); }, gap / Math.max(1, ST.rate * 0.8));
    } else if (cur + 1 < SECS.length) {
      loadSection(cur + 1, true);
    } else finish();
  }

  function loadSection(i, scroll) {
    cur = Math.max(0, Math.min(i, SECS.length - 1));
    var s = SECS[cur];
    var body = textFromNodes(s.nodes);
    var t = clean(s.title).trim();
    if (t && body.toLowerCase().indexOf(t.toLowerCase().replace(/\.$/, "")) !== 0) body = endStop(t) + " " + body;
    if (cur === 0 && intro) { intro = false; body = endStop(clean(pageName)) + " " + body; }
    chunks = sentences(body); ci = 0;
    ST.pos = ST.pos || {}; ST.pos[PAGE] = cur; save();
    highlight(scroll);
    paint(); meta();
    if (playing) speakChunk();
  }
  var PAGE = location.pathname.split("/").pop() || "index.html";
  function startAt(i) {
    if (!SECS.length) return;
    showBar(true); playing = true;
    keepAlive(true);
    loadSection(i, true);
  }
  function pause() { playing = false; token++; cancelSpeech(); keepAlive(false); paint(); }
  function resume() {
    if (cur < 0) return startAt(0);
    playing = true; paint();
    if (!chunks.length) loadSection(cur, false); else speakChunk();
  }
  function toggle() { if (playing) pause(); else resume(); }
  function nextSec() { if (cur < 0) return; if (cur + 1 < SECS.length) { var was = playing; playing = was; loadSection(cur + 1, true); if (!was) { token++; cancelSpeech(); } } else finish(); }
  function prevSec() {
    if (cur < 0) return;
    var was = playing;
    loadSection(Math.max(0, cur - 1), true);
    if (!was) { token++; cancelSpeech(); }
  }
  function finish() {
    playing = false; token++; cancelSpeech(); keepAlive(false); clearHL();
    showMsg("Finished: " + pageName);
    cur = -1; paint();
    try { if (navigator.mediaSession) navigator.mediaSession.playbackState = "none"; } catch (e) {}
  }
  function stop() { finish(); showBar(false); }

  /* restart current chunk when voice or speed changes mid-play */
  function restartChunk() { if (playing && cur >= 0) { speakChunk(); } }

  /* ------------------------------------------------------------------ highlight + scroll */
  function clearHL() { $$(".lsn-now").forEach(function (x) { x.classList.remove("lsn-now"); }); }
  function targets(s) {
    return s.nodes.filter(function (n) { return n.nodeType === 1 && n.tagName !== "HR"; });
  }
  function highlight(scroll) {
    clearHL(); if (cur < 0) return;
    var s = SECS[cur], els = targets(s);
    els.forEach(function (e) {
      if (/^(P|UL|OL|H1|H2|H3|TABLE|BLOCKQUOTE|ASIDE|DIV|DETAILS|FIGURE|SECTION)$/.test(e.tagName)) e.classList.add("lsn-now");
      else if (e.parentElement) e.parentElement.classList.add("lsn-now");
    });
    $$(".lsn-here").forEach(function (b) { b.classList.toggle("on", +b.dataset.sec === cur && playing); });
    if (scroll && ST.follow) {
      var a = els[0]; if (!a) return;
      var d = a; while ((d = d.parentElement)) { if (d.tagName === "DETAILS" && !d.open) d.open = true; }
      var topEl = (s.anchor && s.anchor.getBoundingClientRect) ? s.anchor : a;
      var r = topEl.getBoundingClientRect();
      var y = window.scrollY + r.top - ($(".chunknav") ? 122 : 72);
      try { window.scrollTo({ top: Math.max(0, y), behavior: "smooth" }); } catch (e) { window.scrollTo(0, Math.max(0, y)); }
    }
  }

  /* ------------------------------------------------------------------ UI */
  var ICON = {
    play: '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg>',
    pause: '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><rect x="6.5" y="5.5" width="4" height="13" rx="1"/><rect x="13.5" y="5.5" width="4" height="13" rx="1"/></svg>',
    prev: '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M7 6h2v12H7zM19 6.5v11L10.5 12z"/></svg>',
    next: '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M15 6h2v12h-2zM5 6.5v11l8.5-5.5z"/></svg>',
    close: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
    sliders: '<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/></svg>'
  };
  var bar = document.createElement("div");
  bar.id = "lsnBar"; bar.className = "lsn-bar"; bar.hidden = true;
  bar.setAttribute("role", "region"); bar.setAttribute("aria-label", "Listen player");
  bar.innerHTML = '<div class="lsn-prog" aria-hidden="true"><i></i></div>' +
    '<button type="button" class="lsn-where" data-a="where" aria-label="Jump to the section being read"><small class="lsn-pos"></small><b class="lsn-title">Listen</b></button>' +
    '<div class="lsn-ctrls">' +
    '<button type="button" class="lsn-c" data-a="prev" aria-label="Previous section">' + ICON.prev + '</button>' +
    '<button type="button" class="lsn-c lsn-pp" data-a="toggle" aria-label="Play">' + ICON.play + '</button>' +
    '<button type="button" class="lsn-c" data-a="next" aria-label="Next section">' + ICON.next + '</button>' +
    '<button type="button" class="lsn-c lsn-rate" data-a="settings" aria-label="Speed and voice">1×</button>' +
    '<button type="button" class="lsn-c lsn-set" data-a="settings" aria-label="Voice and speed settings">' + ICON.sliders + '</button>' +
    '<button type="button" class="lsn-c lsn-x" data-a="close" aria-label="Close player">' + ICON.close + '</button>' +
    '</div>' +
    '<div class="lsn-msg" role="status" aria-live="polite" hidden></div>';
  document.body.appendChild(bar);

  var sheet = document.createElement("div");
  sheet.id = "lsnSheet"; sheet.className = "lsn-sheet"; sheet.hidden = true;
  sheet.setAttribute("role", "dialog"); sheet.setAttribute("aria-label", "Voice and speed");
  sheet.innerHTML = '<div class="lsn-sh-h"><b>Voice &amp; speed</b><button type="button" class="lsn-c" data-a="sheetclose" aria-label="Close settings">' + ICON.close + '</button></div>' +
    '<label class="lsn-lab" for="lsnVoice">Voice</label><select id="lsnVoice" class="lsn-sel"></select>' +
    '<div class="lsn-lab">Speed</div><div class="lsn-rates" role="group" aria-label="Speed">' +
    RATES.map(function (r) { return '<button type="button" class="lsn-rb" data-rate="' + r + '">' + r + '×</button>'; }).join("") + '</div>' +
    '<label class="lsn-tog"><input type="checkbox" id="lsnQuiz"> <span>Quiz: give me a moment to answer before moving on</span></label>' +
    '<label class="lsn-tog"><input type="checkbox" id="lsnFollow"> <span>Scroll along with the voice</span></label>' +
    '<p class="lsn-note">Voices come from your phone or computer, so the list depends on your device. Nothing is sent anywhere.</p>';
  document.body.appendChild(sheet);

  function fillVoiceSelect() {
    var sel = $("#lsnVoice"); if (!sel) return;
    var html = "", group = "";
    if (!voices.length) html = '<option value="">Default voice</option>';
    voices.forEach(function (v) {
      var g = langRank(v) < 2 ? "English" : "Other languages";
      if (g !== group) { if (group) html += "</optgroup>"; html += '<optgroup label="' + g + '">'; group = g; }
      var nm = String(v.name).replace(/[<>&"]/g, "");
      html += '<option value="' + String(v.voiceURI).replace(/"/g, "&quot;") + '">' + nm + " · " + v.lang + "</option>";
    });
    if (group) html += "</optgroup>";
    sel.innerHTML = html;
    var pv = pickVoice(); if (pv) sel.value = pv.voiceURI;
  }
  var msgT;
  function showMsg(t) {
    var m = $(".lsn-msg", bar); m.textContent = t; m.hidden = false; showBar(true);
    clearTimeout(msgT); msgT = setTimeout(function () { m.hidden = true; }, 4500);
  }
  function showBar(on) { bar.hidden = !on; document.body.classList.toggle("lsn-active", on); if (!on) sheet.hidden = true; }
  function fmtRate(r) { return String(r).replace(/\.0$/, "") + "×"; }
  function paint() {
    var pp = $(".lsn-pp", bar);
    pp.innerHTML = playing ? ICON.pause : ICON.play;
    pp.setAttribute("aria-label", playing ? "Pause" : "Play");
    $(".lsn-rate", bar).textContent = fmtRate(ST.rate);
    var t = $(".lsn-title", bar), p = $(".lsn-pos", bar);
    if (cur >= 0) { t.textContent = SECS[cur].title; p.textContent = "Section " + (cur + 1) + " of " + SECS.length + (playing ? "" : " · paused"); }
    else { t.textContent = "Listen to this page"; p.textContent = SECS.length + " sections"; }
    var pr = $(".lsn-prog i", bar);
    pr.style.width = (cur >= 0 && SECS.length ? ((cur + (chunks.length ? ci / chunks.length : 0)) / SECS.length) * 100 : 0) + "%";
    $$(".lsn-rb", sheet).forEach(function (b) { b.classList.toggle("on", +b.dataset.rate === +ST.rate); });
    $("#lsnQuiz").checked = !!ST.quizPause; $("#lsnFollow").checked = !!ST.follow;
    $$(".lsn-here").forEach(function (b) { b.classList.toggle("on", +b.dataset.sec === cur && playing); });
    var lb = $("#listenBtn"); if (lb) lb.classList.toggle("on", playing);
  }

  function openSheet(on) { sheet.hidden = !on; if (on) { refreshVoices(); paint(); showBar(true); } }

  bar.addEventListener("click", function (e) {
    var b = e.target.closest("[data-a]"); if (!b) return;
    var a = b.dataset.a;
    if (a === "toggle") { if (cur < 0) startAt(0); else toggle(); }
    else if (a === "next") { if (cur < 0) startAt(0); else nextSec(); }
    else if (a === "prev") { if (cur < 0) startAt(0); else prevSec(); }
    else if (a === "settings") openSheet(sheet.hidden);
    else if (a === "close") stop();
    else if (a === "where") highlight(true);
  });
  sheet.addEventListener("click", function (e) {
    var b = e.target.closest("[data-a]");
    if (b && b.dataset.a === "sheetclose") openSheet(false);
    var rb = e.target.closest(".lsn-rb");
    if (rb) { ST.rate = +rb.dataset.rate; save(); paint(); restartChunk(); }
  });
  $("#lsnVoice").addEventListener("change", function () { ST.voice = this.value; save(); restartChunk(); });
  $("#lsnQuiz").addEventListener("change", function () { ST.quizPause = this.checked; save(); });
  $("#lsnFollow").addEventListener("change", function () { ST.follow = this.checked; save(); });

  var lb = $("#listenBtn");
  if (lb) lb.addEventListener("click", function () {
    if ($("main.vx-drills") && cur < 0) { SECS = collect(); SECS.forEach(function (s, i) { s.i = i; }); }
    if (bar.hidden) { showBar(true); paint(); if (cur < 0) startAt(visibleSection()); else resume(); }
    else if (playing) pause();
    else resume();
  });
  $$("[data-lsn-start]").forEach(function (b) { b.addEventListener("click", function () { startAt(0); }); });

  function visibleSection() {
    var saved = ST.pos && ST.pos[PAGE];
    if (window.scrollY < 40 && saved > 0 && saved < SECS.length) return saved;
    for (var i = 0; i < SECS.length; i++) {
      var els = targets(SECS[i]); if (!els.length) continue;
      var last = els[els.length - 1].getBoundingClientRect();
      if (last.bottom > 90) return i;
    }
    return 0;
  }

  /* "listen from here" on each section heading */
  function addHereButtons() {
    SECS.forEach(function (s, i) {
      var h = s.anchor && /^H[12]$/.test(s.anchor.tagName) ? s.anchor : (s.anchor && $("h1,h2", s.anchor));
      if (!h || $(".lsn-here", h)) return;
      var b = document.createElement("button");
      b.type = "button"; b.className = "lsn-here"; b.dataset.sec = String(i);
      b.setAttribute("aria-label", "Listen from here: " + s.title);
      b.title = "Listen from here";
      b.innerHTML = '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/></svg>';
      h.appendChild(b);
    });
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest(".lsn-here"); if (!b) return;
    e.preventDefault();
    var i = +b.dataset.sec;
    if (cur === i && playing) { pause(); return; }
    startAt(i);
  });

  /* re-read a quiz answer if it gets revealed while that quiz is being read: not needed, answers are read on the next pass */

  addEventListener("pagehide", function () { if (playing) { /* leaving the page stops speech anyway */ cancelSpeech(); keepAlive(false); } });

  SECS = collect();
  SECS.forEach(function (s, i) { s.i = i; });
  /* map buttons by position: dataset uses index in SECS */
  addHereButtons();
  fillVoiceSelect();
  paint();

  window.SOMA_LISTEN = {
    sections: function () { return SECS.map(function (s) { return s.title; }); },
    text: function (i) { return textFromNodes(SECS[i].nodes); },
    chunks: function (i) { var body = textFromNodes(SECS[i].nodes); return sentences(body); },
    state: function () { return { cur: cur, ci: ci, n: chunks.length, playing: playing, rate: ST.rate, voice: ST.voice, voices: voices.length, chunk: chunks[ci] }; },
    startAt: startAt
  };
})();
