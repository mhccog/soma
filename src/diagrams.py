"""Inline SVG diagrams and module icons for the Soma site."""

ICONS = {
 "01": '<circle cx="6" cy="6" r="2.4"/><circle cx="18" cy="7" r="2.4"/><circle cx="12" cy="18" r="2.4"/><path d="M8.2 6.4l7.6.4M7.2 8l3.6 8M16.9 9.2l-3.8 7"/>',
 "02": '<path d="M12 5v14"/><path d="M12 5a3.5 3.5 0 0 0-6.6 1.4A3.6 3.6 0 0 0 4 12a3.6 3.6 0 0 0 2 3.3A3.5 3.5 0 0 0 12 19"/><path d="M12 5a3.5 3.5 0 0 1 6.6 1.4A3.6 3.6 0 0 1 20 12a3.6 3.6 0 0 1-2 3.3A3.5 3.5 0 0 1 12 19"/>',
 "03": '<path d="M3 12h4l2.2-6 4 12 2.3-6H21"/>',
 "04": '<path d="M13 3L5 14h6l-1 7 8-11h-6z"/>',
 "05": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "06": '<path d="M12 3v18M3 12h18M12 3l-3 3M12 3l3 3M12 21l-3-3M12 21l3-3M3 12l3-3M3 12l3 3M21 12l-3-3M21 12l-3 3"/>',
 "07": '<circle cx="13.5" cy="4.5" r="1.8"/><path d="M9 21l3-7 3 3v4M12 14l-1-5 4-1 2 3M11 9l-3 3"/>',
 "08": '<path d="M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.7A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11z"/>',
 "09": '<circle cx="12" cy="12" r="9"/><path d="M8 14.2s1.5 2.3 4 2.3 4-2.3 4-2.3"/><circle cx="9" cy="10" r=".7"/><circle cx="15" cy="10" r=".7"/>',
 "10": '<circle cx="9" cy="12" r="6"/><circle cx="15" cy="12" r="6"/>',
 "11": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M12 8v5M12 16v.4"/>',
 "12": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r=".8"/>',
}

# (from, to) hues per module for gradients
HUES = {
 "01": (172, 230), "02": (265, 320), "03": (350, 20), "04": (45, 15), "05": (190, 240), "06": (130, 175),
 "07": (28, 340), "08": (330, 280), "09": (210, 270), "10": (160, 215), "11": (8, 45), "12": (90, 150),
}

def icon(num, size=24, cls="ico"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[num]}</svg>')

BRAIN = """
<figure class="diagram" aria-labelledby="dg-brain">
<svg viewBox="0 0 380 290" role="img" aria-label="Side view of the brain with the four lobes, cerebellum and brainstem labelled. The front of the brain is on the left.">
 <defs>
  <clipPath id="cer"><path d="M58 150C40 100 80 42 160 40C240 36 312 70 314 132C316 172 292 192 262 194L122 198C90 198 70 182 58 150Z"/></clipPath>
  <linearGradient id="gb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--c1)"/><stop offset="1" stop-color="var(--c2)"/></linearGradient>
 </defs>
 <g clip-path="url(#cer)">
  <rect x="0" y="0" width="380" height="290" fill="var(--lobe-f)"/>
  <path d="M172 20C178 70 172 120 180 170L264 170L264 20Z" fill="var(--lobe-p)"/>
  <path d="M264 20C270 80 264 140 268 200L380 200L380 20Z" fill="var(--lobe-o)"/>
  <path d="M148 196C142 184 144 170 156 164C176 154 196 148 214 146C236 148 252 156 268 166L268 198C236 200 190 202 156 198C150 198 148 197 148 196Z" fill="var(--lobe-t)"/>
 </g>
 <path d="M58 150C40 100 80 42 160 40C240 36 312 70 314 132C316 172 292 192 262 194L122 198C90 198 70 182 58 150Z" fill="none" stroke="var(--ink)" stroke-opacity=".55" stroke-width="2"/>
 <path class="fold" d="M120 70C140 90 128 108 150 120M200 60C210 80 232 84 236 108M95 130C112 138 118 124 136 132M250 96C262 108 280 104 290 122M180 150C190 160 212 160 224 150" fill="none" stroke="var(--ink)" stroke-opacity=".28" stroke-width="2" stroke-linecap="round"/>
 <path d="M196 196C198 222 206 244 214 266L238 266C236 244 240 218 242 194Z" fill="var(--lobe-s)" stroke="var(--ink)" stroke-opacity=".5" stroke-width="2"/>
 <ellipse cx="282" cy="214" rx="48" ry="27" fill="var(--lobe-c)" stroke="var(--ink)" stroke-opacity=".5" stroke-width="2"/>
 <path d="M246 214h72M250 206h64M254 222h60" stroke="var(--ink)" stroke-opacity=".25" stroke-width="2" stroke-linecap="round"/>
 <g class="lbl">
  <path d="M112 90H66"/><text x="4" y="86">Frontal</text><text x="4" y="102" class="sub">plan, act</text>
  <path d="M220 52V26H262"/><text x="266" y="30">Parietal</text><text x="266" y="46" class="sub">body map, space</text>
  <path d="M300 96H322"/><text x="322" y="118">Occipital</text><text x="322" y="134" class="sub">vision</text>
  <path d="M150 170L96 226"/><text x="6" y="244">Temporal</text><text x="6" y="260" class="sub">hearing, memory, faces</text>
  <path d="M300 238V252"/><text x="256" y="268" class="c">Cerebellum</text>
  <path d="M226 252H250"/><text x="186" y="280" class="c">Brainstem</text>
 </g>
</svg>
<figcaption id="dg-brain">Side view, front of the brain on the left. Regions work as <b>networks</b>, not single-purpose boxes: the labels are headlines, not job descriptions.</figcaption>
</figure>
"""

NERVOUS = """
<figure class="diagram" aria-labelledby="dg-ns">
<svg viewBox="0 0 380 440" role="img" aria-label="Body outline showing the brain and spinal cord (central nervous system), peripheral nerves, the sympathetic chain and the vagus nerve reaching the heart and gut.">
 <defs>
  <linearGradient id="gn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--c1)"/><stop offset="1" stop-color="var(--c2)"/></linearGradient>
  <filter id="glow"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 </defs>
 <g class="bodyg" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <ellipse class="bf" cx="190" cy="66" rx="36" ry="38"/>
  <path class="bf" d="M150 122Q190 108 230 122L242 246Q190 262 138 246Z" stroke-width="2"/>
  <path class="bs" d="M148 134L116 236M232 134L264 236" stroke-width="24"/>
  <path class="bs" d="M168 262L160 408M212 262L220 408" stroke-width="28"/>
 </g>
 <g class="pns" fill="none" stroke-linecap="round">
  <path class="pulse" d="M190 150C170 160 146 176 128 198C120 210 116 222 114 234"/>
  <path class="pulse d2" d="M190 150C210 160 234 176 252 198C260 210 264 222 266 234"/>
  <path class="pulse d3" d="M190 256C178 290 168 340 162 404"/>
  <path class="pulse d4" d="M190 256C202 290 212 340 218 404"/>
  <path d="M190 172C170 176 150 184 134 192M190 172C210 176 230 184 246 192M190 216C172 220 154 226 140 232M190 216C208 220 226 226 240 232" opacity=".45"/>
 </g>
 <g class="sym" fill="none" stroke-linecap="round">
  <path d="M178 124V250M202 124V250" />
  <g class="dots"><circle cx="178" cy="136" r="3"/><circle cx="178" cy="166" r="3"/><circle cx="178" cy="196" r="3"/><circle cx="178" cy="226" r="3"/><circle cx="202" cy="136" r="3"/><circle cx="202" cy="166" r="3"/><circle cx="202" cy="196" r="3"/><circle cx="202" cy="226" r="3"/></g>
 </g>
 <path class="vagus pulse" d="M184 96C150 130 150 160 172 176C186 186 190 196 190 206" fill="none" stroke-linecap="round"/>
 <path class="cns" d="M190 104V262" fill="none" stroke="url(#gn)" stroke-width="9" stroke-linecap="round" filter="url(#glow)"/>
 <ellipse class="brain" cx="190" cy="66" rx="29" ry="26" fill="url(#gn)" filter="url(#glow)"/>
 <path d="M190 44V88M176 54C182 58 182 66 176 72M204 54C198 58 198 66 204 72" stroke="#fff" stroke-opacity=".55" stroke-width="2" fill="none" stroke-linecap="round"/>
 <path class="heart" d="M206 156c-8-5-12-9-12-14a6 6 0 0 1 12-1 6 6 0 0 1 12 1c0 5-4 9-12 14z" />
 <path class="gut" d="M174 216c10-6 14 6 24 0s14-6 24 0M174 228c10-6 14 6 24 0s14-6 24 0" fill="none" stroke-linecap="round"/>
 <g class="lbl">
  <path d="M160 64H70"/><text x="4" y="60" class="c">Brain</text><text x="4" y="74" class="sub">central (CNS)</text>
  <path d="M190 200H80"/><text x="4" y="204" class="c">Spinal</text><text x="4" y="218" class="c">cord</text><text x="4" y="232" class="sub">central (CNS)</text>
  <path d="M262 220L300 262"/><text x="262" y="282" class="p">Nerves</text><text x="262" y="298" class="sub">peripheral (PNS)</text>
  <path d="M204 130H250"/><text x="254" y="126" class="a">Sympathetic</text><text x="254" y="140" class="sub">chain</text>
  <path d="M150 150H60"/><text x="4" y="146" class="t">Vagus</text><text x="4" y="160" class="sub">parasympathetic</text>
  <path d="M226 226H252"/><text x="256" y="222" class="g">Gut</text><text x="256" y="236" class="sub">enteric</text>
 </g>
</svg>
<figcaption id="dg-ns">A schematic, not an anatomy chart. Glowing = central nervous system. Moving pulses = signals along peripheral nerves.</figcaption>
</figure>
"""

BRAINSTEM = """
<figure class="diagram" aria-labelledby="dg-bs">
<svg viewBox="0 0 380 466" role="img" aria-label="Schematic side view of the brainstem in three parts, midbrain, pons and medulla, with markers for the superior colliculus, the periaqueductal grey, the reticular formation and the pre-Bötzinger complex. Below, two columns compare what the sympathetic and parasympathetic branches tend to do to pupils, heart, breathing, sweat, skin and digestion.">
 <defs>
  <linearGradient id="gbs1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="hsl(330 80% 58%)"/><stop offset="1" stop-color="hsl(10 85% 60%)"/></linearGradient>
  <linearGradient id="gbs2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="hsl(262 75% 62%)"/><stop offset="1" stop-color="hsl(290 70% 60%)"/></linearGradient>
  <linearGradient id="gbs3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="hsl(200 80% 55%)"/><stop offset="1" stop-color="hsl(180 70% 48%)"/></linearGradient>
 </defs>
 <text x="190" y="18" text-anchor="middle" class="hd">THE BRAINSTEM · side view, front to the left</text>
 <!-- brainstem segments -->
 <path d="M150 34C176 28 206 30 222 40C232 48 232 70 224 80L152 80C144 70 142 44 150 34Z" fill="url(#gbs1)" stroke="var(--ink)" stroke-opacity=".45" stroke-width="1.5"/>
 <path d="M150 84C130 92 126 122 146 132L226 132C240 122 238 92 224 84Z" fill="url(#gbs2)" stroke="var(--ink)" stroke-opacity=".45" stroke-width="1.5"/>
 <path d="M152 136L224 136C226 160 216 186 206 206L168 206C158 186 150 160 152 136Z" fill="url(#gbs3)" stroke="var(--ink)" stroke-opacity=".45" stroke-width="1.5"/>
 <path d="M172 206H204V232H172Z" fill="var(--lobe-s)" opacity=".8"/>
 <text x="188" y="60" text-anchor="middle" class="seg">Midbrain</text>
 <text x="186" y="112" text-anchor="middle" class="seg">Pons</text>
 <text x="187" y="172" text-anchor="middle" class="seg">Medulla</text>
 <!-- markers -->
 <circle cx="214" cy="46" r="5" fill="#fff" fill-opacity=".9"/>
 <circle cx="196" cy="52" r="5" fill="#ffe08a"/>
 <circle cx="222" cy="110" r="5" fill="#fff" fill-opacity=".9"/>
 <circle cx="190" cy="170" r="5" fill="#fff" fill-opacity=".9"/>
 <!-- labels left -->
 <g class="lbl">
  <path d="M196 52L118 46H96"/><text x="4" y="42">Periaqueductal grey</text><text x="4" y="56" class="sub">defensive responses, freezing</text>
  <path d="M214 46L262 40H284"/><text x="376" y="36" text-anchor="end">Superior colliculus</text><text x="376" y="50" text-anchor="end" class="sub">turns eyes and head</text>
  <path d="M222 110L262 104H284"/><text x="376" y="100" text-anchor="end">Reticular formation</text><text x="376" y="114" text-anchor="end" class="sub">arousal, wakefulness</text>
  <path d="M190 170L118 176H96"/><text x="4" y="172">Pre-Bötzinger complex</text><text x="4" y="186" class="sub">helps set breathing rhythm</text>
  <path d="M188 226H262"/><text x="266" y="230" class="c">Spinal cord</text>
 </g>
 <!-- autonomic columns -->
 <text x="190" y="262" text-anchor="middle" class="hd">TWO AUTONOMIC BRANCHES · partners, not a switch</text>
 <rect x="8" y="274" width="178" height="184" rx="16" fill="var(--a4)" fill-opacity=".10" stroke="var(--a4)" stroke-opacity=".6" stroke-width="1.5"/>
 <rect x="194" y="274" width="178" height="184" rx="16" fill="var(--a1)" fill-opacity=".10" stroke="var(--a1)" stroke-opacity=".6" stroke-width="1.5"/>
 <text x="97" y="298" text-anchor="middle" class="colh a">SYMPATHETIC</text>
 <text x="283" y="298" text-anchor="middle" class="colh t">PARASYMPATHETIC</text>
 <text x="97" y="314" text-anchor="middle" class="colsub">mobilise · effort</text>
 <text x="283" y="314" text-anchor="middle" class="colsub">settle · recover (vagus)</text>
 <g class="row">
  <text x="20" y="338">Pupils widen</text><text x="206" y="338">Pupils narrow</text>
  <text x="20" y="360">Heart speeds up</text><text x="206" y="360">Heart slows down</text>
  <text x="20" y="382">Breathing faster</text><text x="206" y="382">Breathing slower</text>
  <text x="20" y="404">Sweat on palms</text><text x="206" y="404">Saliva, digestion up</text>
  <text x="20" y="426">Blood to muscles</text><text x="206" y="426">Rest and repair</text>
 </g>
</svg>
<figcaption id="dg-bs">A schematic, not an anatomy chart. Marker positions are approximate. The two columns list <b>typical</b> effects. The branches can act together, or one can change while the other stays put.</figcaption>
</figure>"""


SPINAL = """
<figure class="diagram" aria-labelledby="dg-sp">
<svg viewBox="0 0 380 420" role="img" aria-label="Schematic cross-section of the spinal cord showing outer white matter tracts, inner grey matter butterfly, dorsal sensory root entering at the back, and ventral motor root leaving at the front, followed by a three-row comparison of reaction speeds: spinal reflex, brainstem startle, and conscious choice.">
 <defs>
  <linearGradient id="gsp1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="hsl(200 78% 54%)"/><stop offset="1" stop-color="hsl(172 72% 46%)"/></linearGradient>
  <linearGradient id="gsp2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="hsl(32 90% 56%)"/><stop offset="1" stop-color="hsl(12 85% 58%)"/></linearGradient>
 </defs>
 <text x="190" y="18" text-anchor="middle" class="hd">SPINAL CORD CROSS-SECTION · two-way traffic + local loop</text>
 <!-- white matter oval -->
 <ellipse cx="190" cy="116" rx="84" ry="60" fill="var(--a1)" fill-opacity=".14" stroke="var(--ink)" stroke-opacity=".45" stroke-width="1.5"/>
 <!-- grey matter butterfly -->
 <path d="M160 80C172 80 176 102 190 102C204 102 208 80 220 80C230 80 232 98 220 112C234 128 230 150 216 150C204 150 202 130 190 130C178 130 176 150 164 150C150 150 146 128 160 112C148 98 150 80 160 80Z" fill="url(#gsp1)" stroke="var(--ink)" stroke-opacity=".45" stroke-width="1.5"/>
 <!-- central canal -->
 <circle cx="190" cy="116" r="4" fill="#fff" fill-opacity=".9"/>
 <!-- reflex loop arc on right side -->
 <path d="M294 82C266 78 242 84 222 92" fill="none" stroke="hsl(32 90% 52%)" stroke-width="2.5" stroke-linecap="round"/>
 <path d="M222 140C244 148 268 154 294 148" fill="none" stroke="hsl(262 75% 58%)" stroke-width="2.5" stroke-linecap="round"/>
 <path d="M220 96C228 110 228 124 220 136" fill="none" stroke="hsl(340 80% 56%)" stroke-width="2.2" stroke-dasharray="3 3"/>
 <!-- labels -->
 <g class="lbl">
  <path d="M132 76H96"/><text x="4" y="72">White matter</text><text x="4" y="86" class="sub">tracts up &amp; down</text>
  <path d="M168 116H96"/><text x="4" y="114">Grey matter</text><text x="4" y="128" class="sub">local processing</text>
  <text x="376" y="76" text-anchor="end">Dorsal root (in)</text><text x="376" y="90" text-anchor="end" class="sub">touch, pain, position</text>
  <text x="376" y="146" text-anchor="end">Ventral root (out)</text><text x="376" y="160" text-anchor="end" class="sub">muscle commands</text>
 </g>
 <!-- speed comparison -->
 <text x="190" y="216" text-anchor="middle" class="hd">THREE SPEEDS OF REACTION · why fast loops beat words</text>
 <rect x="12" y="232" width="356" height="50" rx="12" fill="var(--a1)" fill-opacity=".12" stroke="var(--a1)" stroke-opacity=".55" stroke-width="1.3"/>
 <text x="26" y="253" class="colh t">1 · SPINAL REFLEX</text><text x="354" y="253" text-anchor="end" class="colh t">~30–80 ms</text>
 <text x="26" y="271" class="sub">Knee jerk, hand from heat. Cord acts before you consciously know.</text>

 <rect x="12" y="294" width="356" height="50" rx="12" fill="var(--a4)" fill-opacity=".12" stroke="var(--a4)" stroke-opacity=".55" stroke-width="1.3"/>
 <text x="26" y="315" class="colh a">2 · BRAINSTEM STARTLE</text><text x="354" y="315" text-anchor="end" class="colh a">~30–100 ms</text>
 <text x="26" y="333" class="sub">Blink, neck &amp; shoulder hunch. Fast protection shaped by posture &amp; mood.</text>

 <rect x="12" y="356" width="356" height="50" rx="12" fill="var(--ink)" fill-opacity=".06" stroke="var(--ink)" stroke-opacity=".30" stroke-width="1.3"/>
 <text x="26" y="377" class="colh">3 · CONSCIOUS CHOICE</text><text x="354" y="377" text-anchor="end" class="colh">~200+ ms</text>
 <text x="26" y="395" class="sub">Deliberate reply, polite smile, social editing. Arrives after the jolt.</text>
</svg>
<figcaption id="dg-sp">A schematic, not an anatomy chart. Timings are typical ranges in healthy adults and shift with posture, age and stimulus strength.</figcaption>
</figure>"""


SENSES = """
<figure class="diagram" aria-labelledby="dg-senses">
<svg class="f5" viewBox="0 0 380 470" role="img" aria-label="Three groups of senses feed into the brain: outer senses such as sight, hearing and touch; body position and balance; and inner body signals. The brain combines them with predictions to produce perception.">
 <style>
  .f5 text,.f6 text,.f7 text{font-family:var(--font);fill:#1d1d1f}
  .f5 .t,.f6 .t,.f7 .t{font-size:15px;font-weight:700}
  .f5 .s,.f6 .s,.f7 .s{font-size:12.5px;font-weight:500;fill:#45454a}
  .f5 .h,.f6 .h,.f7 .h{font-size:12px;font-weight:800;letter-spacing:.08em;fill:#0F766E}
 </style><defs><marker id="ar5" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#0F766E"/></marker></defs>
 <text x="190" y="20" text-anchor="middle" class="h">SIGNALS COMING IN</text>
 <rect x="8" y="34" width="114" height="154" rx="14" fill="#E6F4F1" stroke="#0F766E" stroke-width="1.3"/>
 <rect x="133" y="34" width="114" height="154" rx="14" fill="#EEF0FC" stroke="#4F46B8" stroke-width="1.3"/>
 <rect x="258" y="34" width="114" height="154" rx="14" fill="#FFF3E6" stroke="#B45309" stroke-width="1.3"/>
 <text x="65" y="59" text-anchor="middle" class="t">Around you</text>
 <text x="65" y="86" text-anchor="middle" class="s">Sight</text>
 <text x="65" y="107" text-anchor="middle" class="s">Hearing</text>
 <text x="65" y="128" text-anchor="middle" class="s">Touch</text>
 <text x="65" y="149" text-anchor="middle" class="s">Taste and smell</text>
 <text x="190" y="59" text-anchor="middle" class="t">Body in space</text>
 <text x="190" y="86" text-anchor="middle" class="s">Proprioception</text>
 <text x="190" y="102" text-anchor="middle" class="s">position, effort</text>
 <text x="190" y="130" text-anchor="middle" class="s">Vestibular sense</text>
 <text x="190" y="146" text-anchor="middle" class="s">head motion</text>
 <text x="315" y="59" text-anchor="middle" class="t">Inside body</text>
 <text x="315" y="86" text-anchor="middle" class="s">Interoception</text>
 <text x="315" y="107" text-anchor="middle" class="s">heart, breath</text>
 <text x="315" y="128" text-anchor="middle" class="s">gut, hunger</text>
 <text x="315" y="149" text-anchor="middle" class="s">temperature</text>
 <path d="M65 188V207H315V188M190 188V222M65 207H190" fill="none" stroke="#0F766E" stroke-width="1.8"/>
 <path d="M190 216V226" fill="none" stroke="#0F766E" stroke-width="1.8" marker-end="url(#ar5)"/>
 <rect x="45" y="230" width="290" height="92" rx="16" fill="#FFFFFF" stroke="#0F766E" stroke-width="2"/>
 <text x="190" y="256" text-anchor="middle" class="t">The brain combines and predicts</text>
 <text x="190" y="279" text-anchor="middle" class="s">Gives more weight to clearer signals</text>
 <text x="190" y="299" text-anchor="middle" class="s">Checks incoming signals against expectations</text>
 <path d="M190 322V351" fill="none" stroke="#0F766E" stroke-width="1.8" marker-end="url(#ar5)"/>
 <rect x="45" y="355" width="290" height="100" rx="16" fill="#E6F4F1" stroke="#0F766E" stroke-width="1.3"/>
 <text x="190" y="382" text-anchor="middle" class="t">What you perceive</text>
 <text x="190" y="405" text-anchor="middle" class="s">A useful best guess, not a recording</text>
 <text x="190" y="426" text-anchor="middle" class="s">Shaped by attention, context and expectation</text>
</svg>
<figcaption id="dg-senses">A simplified map. Some signals, such as pain and temperature, cross these groups, and the number of senses depends on how you define them.</figcaption>
</figure>"""

MOVEMENT = """
<figure class="diagram" aria-labelledby="dg-move">
<svg class="f6" viewBox="0 0 380 500" role="img" aria-label="Movement loop: the motor cortex plans and sends a command, supported by the basal ganglia and cerebellum. Commands travel through the brainstem and spinal cord to muscles. A forward model predicts the result, and sensory feedback reports errors.">
 <style>
  .f5 text,.f6 text,.f7 text{font-family:var(--font);fill:#1d1d1f}
  .f5 .t,.f6 .t,.f7 .t{font-size:15px;font-weight:700}
  .f5 .s,.f6 .s,.f7 .s{font-size:12.5px;font-weight:500;fill:#45454a}
  .f5 .h,.f6 .h,.f7 .h{font-size:12px;font-weight:800;letter-spacing:.08em;fill:#0F766E}
 </style><defs><marker id="ar6" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#0F766E"/></marker></defs>
 <text x="190" y="20" text-anchor="middle" class="h">FROM INTENTION TO ACTION, AND BACK</text>

 <rect x="8" y="38" width="174" height="78" rx="14" fill="#EEF0FC" stroke="#4F46B8" stroke-width="1.3"/>
 <text x="95" y="63" text-anchor="middle" class="t">Basal ganglia</text>
 <text x="95" y="84" text-anchor="middle" class="s">Select and start actions</text>
 <text x="95" y="102" text-anchor="middle" class="s">Support habits</text>

 <rect x="198" y="38" width="174" height="78" rx="14" fill="#FFF3E6" stroke="#B45309" stroke-width="1.3"/>
 <text x="285" y="63" text-anchor="middle" class="t">Cerebellum</text>
 <text x="285" y="84" text-anchor="middle" class="s">Timing and smoothness</text>
 <text x="285" y="102" text-anchor="middle" class="s">Help correct errors</text>

 <path d="M95 116V134H285V116" fill="none" stroke="#0F766E" stroke-width="1.8"/>
 <path d="M190 134V151" fill="none" stroke="#0F766E" stroke-width="1.8" marker-end="url(#ar6)"/>

 <rect x="45" y="155" width="290" height="62" rx="14" fill="#E6F4F1" stroke="#0F766E" stroke-width="2"/>
 <text x="190" y="180" text-anchor="middle" class="t">Motor and planning cortex</text>
 <text x="190" y="201" text-anchor="middle" class="s">Prepare the action and send commands</text>

 <path d="M110 217V250" fill="none" stroke="#0F766E" stroke-width="1.8" marker-end="url(#ar6)"/>
 <path d="M270 217V250" fill="none" stroke="#0F766E" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#ar6)"/>

 <rect x="8" y="254" width="196" height="80" rx="14" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.3"/>
 <text x="106" y="279" text-anchor="middle" class="t">Actual movement</text>
 <text x="106" y="300" text-anchor="middle" class="s">Brainstem and spinal cord</text>
 <text x="106" y="318" text-anchor="middle" class="s">Muscles move the body</text>

 <rect x="218" y="254" width="154" height="80" rx="14" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.3" stroke-dasharray="5 3"/>
 <text x="295" y="279" text-anchor="middle" class="t">Forward model</text>
 <text x="295" y="300" text-anchor="middle" class="s">Predicts how the</text>
 <text x="295" y="318" text-anchor="middle" class="s">movement should feel</text>

 <path d="M106 334V355H295V334" fill="none" stroke="#0F766E" stroke-width="1.8"/>
 <path d="M190 355V371" fill="none" stroke="#0F766E" stroke-width="1.8" marker-end="url(#ar6)"/>

 <rect x="45" y="375" width="290" height="110" rx="14" fill="#E6F4F1" stroke="#0F766E" stroke-width="1.3"/>
 <text x="190" y="401" text-anchor="middle" class="t">Compare and correct</text>
 <text x="190" y="424" text-anchor="middle" class="s">Sensory feedback meets prediction</text>
 <text x="190" y="444" text-anchor="middle" class="s">Any mismatch is a prediction error</text>
 <text x="190" y="464" text-anchor="middle" class="s">The brain adjusts the next movement</text>
</svg>
<figcaption id="dg-move">A simplified loop. In reality, these regions are linked by many two-way connections, and feedback arrives continuously while you move.</figcaption>
</figure>"""

GAIT = """
<figure class="diagram" aria-labelledby="dg-gait">
<svg class="f7" viewBox="0 0 380 440" role="img" aria-label="One gait cycle follows a single foot from landing through stance and swing until the same foot lands again. Double support occurs twice, when both feet touch the ground.">
 <style>
  .f5 text,.f6 text,.f7 text{font-family:var(--font);fill:#1d1d1f}
  .f5 .t,.f6 .t,.f7 .t{font-size:15px;font-weight:700}
  .f5 .s,.f6 .s,.f7 .s{font-size:12.5px;font-weight:500;fill:#45454a}
  .f5 .h,.f6 .h,.f7 .h{font-size:12px;font-weight:800;letter-spacing:.08em;fill:#0F766E}
 </style><defs><marker id="ar7" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#0F766E"/></marker></defs>
 <text x="190" y="20" text-anchor="middle" class="h">ONE GAIT CYCLE · FOLLOW THE LEFT FOOT</text>
 <g transform="translate(0,25)">
<g transform="translate(0,0)" fill="none" stroke="#0F766E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
 <circle cx="66" cy="32" r="10" fill="#E6F4F1"/>
 <path d="M65 43L62 91"/><path d="M62 91L77 119L88 145H99"/><path d="M62 91L48 120L34 145H44"/>
 <g stroke="#4F46B8" stroke-width="3.5"><path d="M64 57L50 76L40 88"/><path d="M64 57L78 75L91 78"/></g>
 <path d="M15 150H112" stroke="#C7C7CC" stroke-width="1.5"/>
 </g><g transform="translate(127,0)" fill="none" stroke="#0F766E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
 <circle cx="66" cy="32" r="10" fill="#E6F4F1"/>
 <path d="M65 43L62 91"/><path d="M62 91L62 119L60 145H71"/><path d="M62 91L66 116L76 132L85 130"/>
 <g stroke="#4F46B8" stroke-width="3.5"><path d="M64 57L62 78L64 95"/></g>
 <path d="M15 150H112" stroke="#C7C7CC" stroke-width="1.5"/>
 </g><g transform="translate(254,0)" fill="none" stroke="#0F766E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
 <circle cx="66" cy="32" r="10" fill="#E6F4F1"/>
 <path d="M65 43L62 91"/><path d="M62 91L77 119L88 145H99"/><path d="M62 91L48 120L34 145H44"/>
 <g stroke="#4F46B8" stroke-width="3.5"><path d="M64 57L50 76L40 88"/><path d="M64 57L78 75L91 78"/></g>
 <path d="M15 150H112" stroke="#C7C7CC" stroke-width="1.5"/>
 </g>
 </g>
 <text x="64" y="197" text-anchor="middle" class="t">Left lands</text>
 <text x="191" y="197" text-anchor="middle" class="t">Left supports</text>
 <text x="318" y="197" text-anchor="middle" class="t">Left lands again</text>
 <text x="64" y="216" text-anchor="middle" class="s">Cycle starts</text>
 <text x="191" y="216" text-anchor="middle" class="s">Body moves over it</text>
 <text x="318" y="216" text-anchor="middle" class="s">Next cycle starts</text>

 <text x="14" y="254" class="h">LEFT FOOT</text>
 <rect x="14" y="264" width="211" height="42" rx="10" fill="#DDEFEA" stroke="#0F766E" stroke-width="1.3"/>
 <rect x="225" y="264" width="141" height="42" rx="10" fill="#FFF3E6" stroke="#B45309" stroke-width="1.3"/>
 <text x="119" y="290" text-anchor="middle" class="t">Stance: on ground</text>
 <text x="295" y="290" text-anchor="middle" class="t">Swing: in air</text>

 <text x="14" y="330" class="h">RIGHT FOOT</text>
 <rect x="14" y="340" width="35" height="34" rx="0" fill="#DDEFEA" stroke="#0F766E" stroke-width="1.2"/>
 <rect x="49" y="340" width="141" height="34" fill="#FFF3E6" stroke="#B45309" stroke-width="1.2"/>
 <rect x="190" y="340" width="176" height="34" fill="#DDEFEA" stroke="#0F766E" stroke-width="1.2"/>
 <text x="119" y="362" text-anchor="middle" class="s">Swing</text>
 <text x="278" y="362" text-anchor="middle" class="s">Stance</text>

 <rect x="14" y="378" width="35" height="5" rx="2" fill="#4F46B8"/><rect x="190" y="378" width="35" height="5" rx="2" fill="#4F46B8"/><rect x="14" y="390" width="14" height="14" rx="3" fill="#4F46B8"/>
 <text x="36" y="400" class="s">Both feet touch at each change between legs:</text>
 <text x="36" y="419" class="s">this is double support, twice per walking cycle.</text>
</svg>
<figcaption id="dg-gait">A simplified walking cycle. At a comfortable walk, each foot spends a little more of its cycle in stance than in swing. The split changes with speed.</figcaption>
</figure>"""

DIAGRAMS = {"01": NERVOUS, "02": BRAIN, "03": BRAINSTEM, "04": SPINAL, "05": SENSES, "06": MOVEMENT, "07": GAIT}
