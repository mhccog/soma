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
  <path d="M158 0C158 60 150 110 168 130L200 130L200 0Z M0 0" fill="none"/>
  <path d="M150 20C170 60 168 110 176 138L300 138L300 0Z" fill="var(--lobe-p)"/>
  <path d="M250 20C258 70 250 120 270 150L380 150L380 0L250 0Z" fill="var(--lobe-o)"/>
  <path d="M0 150C60 130 120 138 176 138C200 140 240 150 270 150L270 290L0 290Z" fill="var(--lobe-t)"/>
 </g>
 <path d="M58 150C40 100 80 42 160 40C240 36 312 70 314 132C316 172 292 192 262 194L122 198C90 198 70 182 58 150Z" fill="none" stroke="var(--ink)" stroke-opacity=".55" stroke-width="2"/>
 <path class="fold" d="M120 70C140 90 128 108 150 120M200 60C210 80 232 84 236 108M95 130C112 138 118 124 136 132M250 96C262 108 280 104 290 122M180 150C190 160 212 160 224 150" fill="none" stroke="var(--ink)" stroke-opacity=".28" stroke-width="2" stroke-linecap="round"/>
 <path d="M196 196C198 222 206 244 214 266L238 266C236 244 240 218 242 194Z" fill="var(--lobe-s)" stroke="var(--ink)" stroke-opacity=".5" stroke-width="2"/>
 <ellipse cx="282" cy="214" rx="48" ry="27" fill="var(--lobe-c)" stroke="var(--ink)" stroke-opacity=".5" stroke-width="2"/>
 <path d="M246 214h72M250 206h64M254 222h60" stroke="var(--ink)" stroke-opacity=".25" stroke-width="2" stroke-linecap="round"/>
 <g class="lbl">
  <path d="M110 80H40"/><text x="4" y="76">Frontal</text><text x="4" y="92" class="sub">plan, decide</text>
  <path d="M230 62V30H290"/><text x="294" y="34">Parietal</text><text x="294" y="50" class="sub">body map, space</text>
  <path d="M296 112H330"/><text x="300" y="104" dx="32">Occipital</text><text x="332" y="126" class="sub">vision</text>
  <path d="M150 170L90 224"/><text x="20" y="244">Temporal</text><text x="20" y="260" class="sub">hearing, memory, faces</text>
  <path d="M320 220H356"/><text x="318" y="262" class="c">Cerebellum</text>
  <path d="M236 250H270"/><text x="252" y="282" class="c">Brainstem</text>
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

DIAGRAMS = {"01": NERVOUS, "02": BRAIN}
