"""Created SVG art for the Soma visual layer: anatomy plates and small module pictures.
Anatomy is drawn by hand as SVG so every structure is placed deliberately.
Conventions: lateral brain views face LEFT (front of the head on the left)."""

FONT = 'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif"'

# ---------------------------------------------------------------- brain, side view
# Lateral view, front of the head on the LEFT.
# Temporal pole begins behind the frontal pole. The lower front is frontal lobe.
BRAIN_OUTLINE = (
    "M38 124 "
    "C34 86 58 52 98 40 "
    "C140 26 196 26 236 42 "
    "C268 56 290 84 292 114 "
    "C294 136 284 152 268 160 "
    "C258 166 246 166 238 160 "
    "C232 176 214 186 196 180 "
    "C168 188 132 190 104 182 "
    "C70 172 42 152 38 124 Z"
)
CEREBELLUM = (
    "M214 168 "
    "C230 156 266 156 282 172 "
    "C296 186 292 210 272 220 "
    "C250 230 224 222 214 204 "
    "C208 192 208 178 214 168 Z"
)
STEM = (
    "M176 176 "
    "C174 198 172 222 170 246 "
    "L196 248 "
    "C196 224 198 204 204 186 "
    "C206 180 204 176 200 174 "
    "C192 172 184 172 176 176 Z"
)

def front_marker(x, y, flip=False):
    """Small neutral orientation mark. Arrow points toward the front of the head."""
    if not flip:
        arrow = f'M{x+26} {y} H{x+6} M{x+6} {y} l7 -4.5 M{x+6} {y} l7 4.5'
        tx = x + 32
    else:
        arrow = f'M{x} {y} H{x+20} M{x+20} {y} l-7 -4.5 M{x+20} {y} l-7 4.5'
        tx = x + 26
    return (
        f'<g class="vx-front" aria-hidden="true">'
        f'<path d="{arrow}" fill="none" stroke="#64748b" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<text x="{tx}" y="{y+4}" font-size="12" font-weight="700" fill="#64748b" {FONT}>Front</text>'
        f'</g>'
    )

def brain_side(interactive=True, labels=False, uid="br"):
    """Side view of the brain. Regions carry data-region when interactive."""
    def reg(name, d, fill):
        cls = "vx-region" if interactive else ""
        da = f' data-region="{name}" tabindex="0" role="button" aria-label="Brain area"' if interactive else ""
        return f'<path class="{cls}"{da} d="{d}" fill="{fill}" stroke="#ffffff" stroke-width="2.2" stroke-linejoin="round"/>'
    # Shared boundaries:
    # central sulcus runs from the top, a little behind the middle, down to the lateral sulcus.
    # lateral sulcus runs back and slightly up from above the temporal pole.
    # Lateral sulcus starts at the temporal pole, about a third of the way back,
    # and runs back and slightly up. Frontal lobe fills the front pole, including
    # the lower front, in front of and above the temporal pole.
    lobes = [
        ("frontal",
         "M38 124 C34 86 58 52 98 40 C124 32 150 29 172 30 "
         "C178 58 174 90 166 116 "
         "C154 124 142 136 130 148 "
         "C124 156 122 166 124 178 "
         "C122 184 114 186 104 182 "
         "C70 172 42 152 38 124 Z",
         "#A99BF5"),
        ("parietal",
         "M172 30 C198 30 224 36 246 48 C266 60 282 78 288 98 "
         "C276 110 266 122 258 136 "
         "C240 128 226 124 214 122 "
         "C200 110 184 110 166 116 "
         "C174 90 178 58 172 30 Z",
         "#4FC9BA"),
        ("occipital",
         "M288 98 C293 106 294 112 292 114 C294 136 284 152 268 160 "
         "C258 166 246 166 238 160 "
         "C236 148 242 140 258 136 "
         "C266 122 276 110 288 98 Z",
         "#F08CB8"),
        ("temporal",
         "M130 148 C142 136 154 124 166 116 "
         "C184 110 200 110 214 122 "
         "C226 124 240 128 258 136 "
         "C242 140 236 148 238 160 "
         "C232 176 214 186 196 180 "
         "C168 188 140 190 124 178 "
         "C122 166 124 156 130 148 Z",
         "#F4BE55"),
    ]
    s = [f'<svg class="vx-art vx-brain" viewBox="0 0 330 268" role="img" aria-label="Side view of a brain. A small marker shows the front of the head on the left." xmlns="http://www.w3.org/2000/svg">',
         '<defs>'
         f'<clipPath id="{uid}-clip"><path d="{BRAIN_OUTLINE}"/></clipPath>'
         f'<linearGradient id="{uid}-cb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7CC4F7"/><stop offset="1" stop-color="#4A97DC"/></linearGradient>'
         f'<linearGradient id="{uid}-st" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9BED6"/><stop offset="1" stop-color="#8E94B4"/></linearGradient>'
         '</defs>',
         '<ellipse cx="168" cy="262" rx="112" ry="6" fill="#0f172a" opacity=".06"/>',
         reg("stem", STEM, f"url(#{uid}-st)"),
         reg("cerebellum", CEREBELLUM, f"url(#{uid}-cb)"),
         f'<g clip-path="url(#{uid}-clip)">',
         f'<path d="{BRAIN_OUTLINE}" fill="#A99BF5"/>']
    for n, d, f in lobes:
        s.append(reg(n, d, f))
    gyri = [
        "M58 96 C72 84 86 94 98 80 C108 70 122 76 132 64",
        "M50 118 C66 108 80 120 96 108 C108 100 120 110 134 100",
        "M78 62 C92 54 104 64 118 54",
        "M58 146 C72 140 84 150 98 142",
        "M124 166 C140 158 154 168 170 160 C182 154 194 162 206 156",
        "M186 48 C200 58 214 48 228 58 C240 66 252 60 264 70",
        "M184 78 C198 70 212 82 226 74 C238 68 250 76 262 70",
        "M180 104 C194 96 208 108 222 100",
        "M250 108 C258 102 266 110 276 104",
        "M246 146 C256 140 264 148 276 142",
        "M168 156 C182 148 196 160 210 152 C222 146 232 154 242 150",
        "M112 88 C122 96 134 88 144 96",
        "M96 124 C108 118 120 128 134 120",
    ]
    s.append('<g fill="none" stroke="#ffffff" stroke-opacity=".62" stroke-width="3" stroke-linecap="round">')
    s += [f'<path d="{g}"/>' for g in gyri]
    s.append('</g><g fill="none" stroke="#3b3b55" stroke-opacity=".13" stroke-width="1.5" stroke-linecap="round" transform="translate(0,3)">')
    s += [f'<path d="{g}"/>' for g in gyri]
    s.append('</g></g>')
    s.append('<g fill="none" stroke="#ffffff" stroke-opacity=".7" stroke-width="1.8" stroke-linecap="round">'
             '<path d="M222 180 C240 172 264 172 278 182"/>'
             '<path d="M218 190 C238 182 266 184 284 194"/>'
             '<path d="M220 201 C238 195 264 197 280 205"/>'
             '<path d="M226 211 C242 207 262 208 274 214"/></g>')
    s.append('<g fill="none" stroke="#ffffff" stroke-opacity=".45" stroke-width="1.5">'
             '<path d="M176 200 L198 200"/><path d="M174 216 L197 216"/><path d="M172 232 L196 232"/></g>')
    s.append(f'<path d="{BRAIN_OUTLINE}" fill="none" stroke="#5b5680" stroke-opacity=".38" stroke-width="2"/>')
    s.append(f'<path d="{CEREBELLUM}" fill="none" stroke="#2f5f8f" stroke-opacity=".35" stroke-width="2"/>')
    s.append(front_marker(8, 18))
    if labels:
        lab = [("Frontal", 104, 100), ("Parietal", 214, 86), ("Occipital", 268, 132), ("Temporal", 150, 164)]
        for t, x, y in lab:
            s.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="13" font-weight="700" fill="#1d1d1f" {FONT} paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-opacity=".6">{t}</text>')
        s.append(f'<text x="250" y="200" text-anchor="middle" font-size="12" font-weight="700" fill="#0b2f52" {FONT}>Cerebellum</text>')
        s.append(f'<text x="158" y="226" text-anchor="end" font-size="12" font-weight="700" fill="#1d1d1f" {FONT}>Brainstem</text>')
        s.append('<path d="M161 222 L176 214" stroke="#1d1d1f" stroke-width="1.2"/>')
    s.append('</svg>')
    return "".join(s)

# ---------------------------------------------------------------- brainstem, side view
def brainstem_side(interactive=True, labels=False, uid="bs"):
    """Side view: thalamus on top, then midbrain, pons (bulge at the front), medulla, spinal cord below.
    Front of the head is on the left; the cerebellum sits behind (right)."""
    def reg(name, d, fill, stroke="#ffffff"):
        cls = "vx-region" if interactive else ""
        da = f' data-region="{name}" tabindex="0" role="button" aria-label="Brainstem part"' if interactive else ""
        return f'<path class="{cls}"{da} d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="2.4" stroke-linejoin="round"/>'
    thal = "M118 30 C118 16 150 10 172 16 C192 22 196 44 184 56 C170 66 130 66 120 54 C114 46 116 38 118 30 Z"
    mid = "M124 58 C140 66 168 66 182 57 C186 72 188 86 186 98 L122 98 C120 84 121 70 124 58 Z"
    pons = "M122 98 L186 98 C190 108 204 116 204 136 C204 156 190 164 184 170 L124 170 C110 166 96 156 96 136 C96 114 110 104 122 98 Z"
    med = "M124 170 L184 170 C182 190 176 206 172 222 L134 222 C130 206 126 190 124 170 Z"
    cord = "M134 222 L172 222 L170 262 L136 262 Z"
    cereb = "M196 92 C222 78 262 84 272 110 C282 136 268 164 240 170 C222 174 204 168 196 156 C206 146 206 124 196 112 C192 106 192 98 196 92 Z"
    s = [f'<svg class="vx-art vx-stem" viewBox="0 0 300 276" role="img" aria-label="Side view of the brainstem and nearby structures, front of the head on the left." xmlns="http://www.w3.org/2000/svg">',
         f'<defs><linearGradient id="{uid}-c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7CC4F7"/><stop offset="1" stop-color="#4A97DC"/></linearGradient></defs>',
         '<ellipse cx="170" cy="268" rx="90" ry="5" fill="#0f172a" opacity=".06"/>',
         reg("cerebellum", cereb, f"url(#{uid}-c)"),
         '<g fill="none" stroke="#ffffff" stroke-opacity=".65" stroke-width="2" stroke-linecap="round"><path d="M206 104 C226 94 252 98 264 112"/><path d="M204 120 C226 110 256 114 270 128"/><path d="M204 136 C226 128 256 132 270 144"/><path d="M202 152 C222 146 248 150 262 160"/></g>',
         reg("thalamus", thal, "#D9D3F7"),
         reg("midbrain", mid, "#F6B26B"),
         reg("pons", pons, "#F28B82"),
         reg("medulla", med, "#C58BE0"),
         reg("cord", cord, "#B9BED6"),
         front_marker(6, 22)]
    if labels:
        for t, x, y in [("Thalamus", 152, 42), ("Midbrain", 154, 84), ("Pons", 150, 138), ("Medulla", 153, 200), ("Spinal cord", 153, 247), ("Cerebellum", 236, 130)]:
            fill = "#0b2f52" if t == "Cerebellum" else "#1d1d1f"
            s.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{fill}" {FONT}>{t}</text>')
    s.append('</svg>')
    return "".join(s)

# ---------------------------------------------------------------- spinal cord cross-section with reflex arc
def cord_reflex(interactive=True, labels=False, uid="sc"):
    """Cross-section of the spinal cord seen from above: back (dorsal) at the top.
    Sensory root enters at the back, motor root leaves at the front. Skin on the left, muscle on the right."""
    def reg(name, d, fill, sw="2.2"):
        cls = "vx-region" if interactive else ""
        da = f' data-region="{name}" tabindex="0" role="button" aria-label="Part of the pathway"' if interactive else ""
        return f'<path class="{cls}"{da} d="{d}" fill="{fill}" stroke="#ffffff" stroke-width="{sw}" stroke-linejoin="round"/>'
    s = [f'<svg class="vx-art vx-cord" viewBox="0 0 380 304" role="img" aria-label="Cross-section of the spinal cord with a nerve pathway from the skin on the left to a muscle on the right." xmlns="http://www.w3.org/2000/svg">',
         '<defs><marker id="sc-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#0F766E"/></marker></defs>',
         # skin (left) and muscle (right)
         reg("skin", "M8 96 C8 88 16 84 24 86 L52 92 C58 94 58 102 58 110 L58 190 C58 200 52 206 44 206 L20 208 C12 208 8 202 8 194 Z", "#FBD5C0"),
         '<g stroke="#E8A98C" stroke-width="1.4" fill="none" opacity=".8"><path d="M14 110 q10 6 20 0 t20 0"/><path d="M14 140 q10 6 20 0 t20 0"/><path d="M14 170 q10 6 20 0 t20 0"/></g>',
         reg("muscle", "M326 92 C340 86 366 90 372 104 L372 196 C366 210 340 214 326 206 C320 200 320 100 326 92 Z", "#E9897E"),
         '<g stroke="#C9605A" stroke-width="1.4" fill="none" opacity=".7"><path d="M332 104 C340 130 340 170 332 196"/><path d="M346 100 C354 130 354 170 346 200"/><path d="M360 102 C366 130 366 170 360 198"/></g>',
         # cord cross-section
         '<ellipse cx="190" cy="150" rx="80" ry="66" fill="#F3F1E6" stroke="#B8B29A" stroke-width="2"/>',
         # grey butterfly: dorsal horns point up (back), ventral horns point down (front)
         '<path d="M186 150 C176 132 160 112 142 104 C136 118 146 136 160 146 C146 150 132 160 128 176 C134 192 156 190 170 176 C178 168 182 160 186 156 L194 156 C198 160 202 168 210 176 C224 190 246 192 252 176 C248 160 234 150 220 146 C234 136 244 118 238 104 C220 112 204 132 194 150 Z" fill="#C9C3DA" stroke="#8E86A8" stroke-width="1.6"/>',
         '<circle cx="190" cy="152" r="3" fill="#6B6486"/>',
         # dorsal roots (top) and ventral roots (bottom)
         reg("dorsal", "M150 92 C136 76 118 66 96 62 L92 76 C112 80 128 90 140 104 Z", "#7FB3E6"),
         reg("ventral", "M150 208 C136 224 118 234 96 238 L92 224 C112 220 128 210 140 196 Z", "#F2B36B"),
         # sensory neuron: skin -> dorsal root -> dorsal horn, cell body in dorsal root ganglion
         '<path d="M56 120 C90 112 110 96 128 84 C146 74 160 92 164 118" fill="none" stroke="#2563EB" stroke-width="3.2" stroke-linecap="round"/>',
         '<ellipse cx="121" cy="72" rx="11" ry="8" fill="#93C5FD" stroke="#2563EB" stroke-width="2"/>',
         # interneuron inside grey matter
         '<circle cx="170" cy="140" r="6" fill="#7C3AED" stroke="#fff" stroke-width="2"/>',
         '<path d="M165 124 C168 130 169 132 170 134" stroke="#7C3AED" stroke-width="2.4"/>',
         # motor neuron: ventral horn -> ventral root -> muscle
         '<circle cx="160" cy="172" r="7" fill="#EA580C" stroke="#fff" stroke-width="2"/>',
         '<path d="M156 178 C140 196 118 214 92 224 C76 230 66 214 58 190" fill="none" stroke="#EA580C" stroke-width="3.2" stroke-linecap="round" transform="translate(0,0)"/>',
         '<path d="M166 176 C190 200 250 214 300 190 C312 184 318 176 322 168" fill="none" stroke="#EA580C" stroke-width="3.2" stroke-linecap="round"/>',
         ]
    # fix: the stray left motor path above is wrong; cover by drawing nothing else. (removed below)
    s = [x for x in s if 'transform="translate(0,0)"' not in x]
    if labels:
        for t, x, y, anc in [("Skin", 33, 226, "middle"), ("Muscle", 348, 232, "middle"), ("Back", 190, 70, "middle"),
                             ("Sensory root", 118, 52, "middle"), ("Motor root", 112, 256, "middle"),
                             ("Sensory neuron", 62, 140, "start"), ("Motor neuron", 236, 236, "middle")]:
            s.append(f'<text x="{x}" y="{y}" text-anchor="{anc}" font-size="12" font-weight="700" fill="#1d1d1f" {FONT}>{t}</text>')
    else:
        # Front of the body is the bottom of this view. Keep the mark small and neutral.
        s.append('<g class="vx-front" aria-hidden="true"><path d="M28 268 V288 M28 288 l-4.5 -7 M28 288 l4.5 -7" fill="none" stroke="#64748b" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/><text x="38" y="292" font-size="12" font-weight="700" fill="#64748b" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif">Front</text></g>')
    s.append('</svg>')
    return "".join(s)

# ---------------------------------------------------------------- pathway strips (order tasks)
def _node_icon(kind, cx, cy):
    if kind == "skin":
        return (f'<rect x="{cx-22}" y="{cy-18}" width="44" height="36" rx="9" fill="#FBD5C0" stroke="#E8A98C" stroke-width="1.5"/>'
                f'<path d="M{cx-16} {cy-4} q8 5 16 0 t16 0 M{cx-16} {cy+7} q8 5 16 0 t16 0" stroke="#E8A98C" stroke-width="1.5" fill="none"/>'
                f'<path d="M{cx+4} {cy-26} l-3 10 l7 -2 l-3 10" stroke="#DC2626" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    if kind == "receptor":
        return (f'<circle cx="{cx}" cy="{cy}" r="19" fill="#DBEAFE" stroke="#2563EB" stroke-width="1.8"/>'
                f'<path d="M{cx-10} {cy+6} q5 -14 10 0 t10 0" stroke="#2563EB" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
                f'<circle cx="{cx}" cy="{cy-6}" r="3" fill="#2563EB"/>')
    if kind == "sensory":
        return (f'<circle cx="{cx-12}" cy="{cy}" r="8" fill="#2563EB"/>'
                f'<path d="M{cx-4} {cy} H{cx+20}" stroke="#2563EB" stroke-width="3.4" stroke-linecap="round"/>'
                f'<path d="M{cx+20} {cy} l-6 -4 M{cx+20} {cy} l-6 4" stroke="#2563EB" stroke-width="2.4" fill="none"/>'
                f'<circle cx="{cx-12}" cy="{cy-12}" r="4" fill="#93C5FD" stroke="#2563EB" stroke-width="1.4"/>')
    if kind == "cord":
        return (f'<ellipse cx="{cx}" cy="{cy}" rx="24" ry="19" fill="#F3F1E6" stroke="#B8B29A" stroke-width="1.6"/>'
                f'<path d="M{cx-2} {cy} C{cx-8} {cy-8} {cx-14} {cy-12} {cx-16} {cy-12} C{cx-16} {cy-4} {cx-10} {cy} {cx-8} {cy+2} C{cx-14} {cy+6} {cx-16} {cy+12} {cx-12} {cy+13} C{cx-6} {cy+12} {cx-3} {cy+6} {cx-2} {cy+2} Z" fill="#C9C3DA"/>'
                f'<path d="M{cx+2} {cy} C{cx+8} {cy-8} {cx+14} {cy-12} {cx+16} {cy-12} C{cx+16} {cy-4} {cx+10} {cy} {cx+8} {cy+2} C{cx+14} {cy+6} {cx+16} {cy+12} {cx+12} {cy+13} C{cx+6} {cy+12} {cx+3} {cy+6} {cx+2} {cy+2} Z" fill="#C9C3DA"/>')
    if kind == "motor":
        return (f'<path d="M{cx-20} {cy} l6 -4 M{cx-20} {cy} l6 4" stroke="#EA580C" stroke-width="2.4" fill="none"/>'
                f'<path d="M{cx-20} {cy} H{cx+6}" stroke="#EA580C" stroke-width="3.4" stroke-linecap="round"/>'
                f'<circle cx="{cx+13}" cy="{cy}" r="8" fill="#EA580C"/>')
    if kind == "muscle":
        return (f'<path d="M{cx-22} {cy-10} C{cx-10} {cy-20} {cx+12} {cy-20} {cx+22} {cy-8} C{cx+24} {cy+6} {cx+12} {cy+18} {cx-4} {cy+17} C{cx-18} {cy+16} {cx-24} {cy+2} {cx-22} {cy-10} Z" fill="#E9897E" stroke="#C9605A" stroke-width="1.5"/>'
                f'<path d="M{cx-14} {cy-6} C{cx-4} {cy-12} {cx+10} {cy-10} {cx+16} {cy-2} M{cx-14} {cy+6} C{cx-4} {cy+1} {cx+8} {cy+2} {cx+16} {cy+8}" stroke="#C9605A" stroke-width="1.5" fill="none"/>')
    if kind == "eye":
        return (f'<path d="M{cx-22} {cy} C{cx-12} {cy-14} {cx+12} {cy-14} {cx+22} {cy} C{cx+12} {cy+14} {cx-12} {cy+14} {cx-22} {cy} Z" fill="#fff" stroke="#0F766E" stroke-width="2"/>'
                f'<circle cx="{cx}" cy="{cy}" r="7" fill="#0F766E"/><circle cx="{cx+2}" cy="{cy-2}" r="2" fill="#fff"/>')
    if kind == "ear":
        return (f'<path d="M{cx-8} {cy+18} C{cx-8} {cy+8} {cx-16} {cy+6} {cx-16} {cy-4} C{cx-16} {cy-16} {cx-6} {cy-22} {cx+4} {cy-20} C{cx+14} {cy-18} {cx+18} {cy-8} {cx+14} {cy} C{cx+11} {cy+7} {cx+4} {cy+6} {cx+3} {cy+12} C{cx+2} {cy+18} {cx-2} {cy+20} {cx-8} {cy+18} Z" fill="#FDE7D6" stroke="#C2855F" stroke-width="1.8"/>'
                f'<path d="M{cx-8} {cy-4} C{cx-8} {cy-12} {cx+4} {cy-14} {cx+7} {cy-6} C{cx+9} {cy} {cx+2} {cy+2} {cx+1} {cy+7}" fill="none" stroke="#C2855F" stroke-width="1.6"/>')
    if kind == "hand":
        return (f'<path d="M{cx-12} {cy+18} L{cx-12} {cy-2} C{cx-12} {cy-8} {cx-6} {cy-8} {cx-6} {cy-2} L{cx-6} {cy-16} C{cx-6} {cy-22} {cx} {cy-22} {cx} {cy-16} L{cx} {cy-18} C{cx} {cy-24} {cx+6} {cy-24} {cx+6} {cy-18} L{cx+6} {cy-12} C{cx+6} {cy-18} {cx+12} {cy-18} {cx+12} {cy-12} L{cx+12} {cy+6} C{cx+12} {cy+16} {cx+4} {cy+20} {cx-2} {cy+20} Z" fill="#FBD5C0" stroke="#D69A7E" stroke-width="1.6"/>')
    if kind == "joint":
        return (f'<path d="M{cx-20} {cy+16} L{cx-4} {cy} L{cx+18} {cy-14}" stroke="#FBD5C0" stroke-width="11" stroke-linecap="round" fill="none"/>'
                f'<circle cx="{cx-4}" cy="{cy}" r="6" fill="#fff" stroke="#D69A7E" stroke-width="2"/>'
                f'<path d="M{cx+8} {cy+12} a14 14 0 0 1 12 -16" stroke="#0F766E" stroke-width="2" fill="none" stroke-dasharray="3 3"/>')
    if kind == "inner":
        return (f'<g fill="none" stroke="#7C3AED" stroke-width="3"><ellipse cx="{cx-6}" cy="{cy}" rx="7" ry="13"/><ellipse cx="{cx+1}" cy="{cy}" rx="7" ry="13"/><ellipse cx="{cx+8}" cy="{cy}" rx="7" ry="13"/></g>'
                f'<path d="M{cx-14} {cy+12} C{cx-10} {cy+20} {cx+10} {cy+20} {cx+18} {cy+10}" stroke="#7C3AED" stroke-width="3" fill="none"/>')
    if kind == "heart":
        return (f'<path d="M{cx} {cy+18} C{cx-22} {cy+2} {cx-18} {cy-16} {cx-6} {cy-14} C{cx-2} {cy-13} {cx} {cy-9} {cx} {cy-7} C{cx} {cy-9} {cx+2} {cy-13} {cx+6} {cy-14} C{cx+18} {cy-16} {cx+22} {cy+2} {cx} {cy+18} Z" fill="#F28B82" stroke="#C2410C" stroke-width="1.5"/>'
                f'<path d="M{cx-14} {cy} h6 l3 -6 l4 11 l3 -5 h8" stroke="#fff" stroke-width="2" fill="none" stroke-linejoin="round"/>')
    if kind == "brain":
        return (f'<path d="M{cx-22} {cy+4} C{cx-24} {cy-12} {cx-10} {cy-20} {cx+2} {cy-17} C{cx+14} {cy-20} {cx+24} {cy-10} {cx+22} {cy+2} C{cx+22} {cy+12} {cx+12} {cy+16} {cx+4} {cy+14} C{cx-6} {cy+18} {cx-20} {cy+14} {cx-22} {cy+4} Z" fill="#C4B5FD" stroke="#7C6CF0" stroke-width="1.6"/>'
                f'<path d="M{cx-12} {cy-4} q6 -6 12 0 M{cx-2} {cy+6} q6 -5 12 0 M{cx+4} {cy-10} q5 -3 10 1" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/>')
    if kind.startswith("foot-"):
        ph = kind[5:]
        g = [f'<path d="M{cx-24} {cy+16} H{cx+24}" stroke="#94A3B8" stroke-width="2.4" stroke-linecap="round"/>']
        def foot(x, y, rot, col="#0F766E"):
            return (f'<g transform="translate({x} {y}) rotate({rot})"><path d="M-12 3 C-13 -3 -8 -6 -2 -5 L8 -5 C14 -5 16 0 13 4 C10 7 -8 7 -12 3 Z" fill="{col}"/>'
                    f'<circle cx="15" cy="-1" r="1.8" fill="{col}"/></g>')
        def leg(hx, hy, kx, ky, fx, fy):
            return f'<path d="M{hx} {hy} L{kx} {ky} L{fx} {fy}" stroke="#334155" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        hip = (cx, cy-30)
        if ph == "land":
            g += [leg(*hip, cx-6, cy-12, cx-12, cy+8), foot(cx-12, cy+10, -18)]
        elif ph == "stance":
            g += [leg(*hip, cx, cy-12, cx, cy+8), foot(cx, cy+10, 0)]
        elif ph == "off":
            g += [leg(*hip, cx+8, cy-12, cx+12, cy+4), foot(cx+12, cy+8, 32)]
        elif ph == "swing":
            g += [leg(*hip, cx+4, cy-14, cx+8, cy-4), foot(cx+8, cy-2, -6)]
            g += [f'<path d="M{cx-16} {cy-6} q8 -6 16 -2" stroke="#0F766E" stroke-width="1.8" fill="none" stroke-dasharray="3 3"/>']
        return "".join(g)
    if kind.startswith("stem-"):
        part = kind[5:]
        g = ['<g opacity=".28">',
             f'<rect x="{cx-12}" y="{cy-30}" width="24" height="18" rx="5" fill="#F6B26B"/>',
             f'<path d="M{cx-12} {cy-10} h24 c4 4 8 8 8 13 c0 6 -4 9 -8 11 h-24 c-6 -2 -9 -5 -9 -11 c0 -6 3 -10 9 -13 Z" fill="#F28B82"/>',
             f'<path d="M{cx-12} {cy+12} h24 l-3 14 h-18 Z" fill="#C58BE0"/>', '</g>']
        if part == "mid":
            g.append(f'<rect x="{cx-12}" y="{cy-30}" width="24" height="18" rx="5" fill="#F6B26B" stroke="#C2410C" stroke-width="2"/>')
        elif part == "pons":
            g.append(f'<path d="M{cx-12} {cy-10} h24 c4 4 8 8 8 13 c0 6 -4 9 -8 11 h-24 c-6 -2 -9 -5 -9 -11 c0 -6 3 -10 9 -13 Z" fill="#F28B82" stroke="#B91C1C" stroke-width="2"/>')
        else:
            g.append(f'<path d="M{cx-12} {cy+12} h24 l-3 14 h-18 Z" fill="#C58BE0" stroke="#7E22CE" stroke-width="2"/>')
        return "".join(g)
    return ""


def icon_tile(kind, size=72):
    return (f'<svg class="vx-tile-ico" viewBox="0 0 72 72" width="{size}" height="{size}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
            f'<rect x="1" y="1" width="70" height="70" rx="18" fill="#F7F8FA" stroke="#E5E7EB"/>' + _node_icon(kind, 36, 37) + '</svg>')


# ---------------------------------------------------------------- home card thumbnails (no labels)
def thumb_body():
    """Polished module 01 card, in the same schematic style as the module diagram."""
    return """<svg class="vx-thumb-art" viewBox="0 0 320 180" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
<defs>
 <linearGradient id="t1-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7FCFB"/><stop offset="1" stop-color="#E4F3F0"/></linearGradient>
 <linearGradient id="t1-brain" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2DD4BF"/><stop offset="1" stop-color="#4F46E5"/></linearGradient>
</defs>
<rect width="320" height="180" fill="url(#t1-bg)"/>
<g fill="#E7EEF2" stroke="#C5D2D8" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">
 <circle cx="160" cy="36" r="22"/>
 <path d="M132 66 C146 60 174 60 188 66 L196 118 C196 126 188 130 180 128 L140 128 C132 130 124 126 124 118 Z"/>
 <path d="M132 70 C122 74 116 86 114 104 C113 112 108 116 104 112 C100 106 104 86 112 74 C118 66 126 66 132 70 Z"/>
 <path d="M188 70 C198 74 204 86 206 104 C207 112 212 116 216 112 C220 106 216 86 208 74 C202 66 194 66 188 70 Z"/>
 <path d="M142 128 C140 146 138 160 136 174 L150 174 C152 160 154 146 156 132 Z"/>
 <path d="M178 128 C180 146 182 160 184 174 L170 174 C168 160 166 146 164 132 Z"/>
</g>
<circle cx="160" cy="36" r="15" fill="url(#t1-brain)"/>
<path d="M160 24 V48 M153 30 C156 33 156 39 153 42 M167 30 C164 33 164 39 167 42" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="1.6" stroke-linecap="round"/>
<path d="M160 52 V124" fill="none" stroke="url(#t1-brain)" stroke-width="5" stroke-linecap="round"/>
<g fill="none" stroke="#14B8A6" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="5 4">
 <path d="M160 78 C146 84 132 92 122 106"/>
 <path d="M160 78 C174 84 188 92 198 106"/>
 <path d="M160 112 C152 132 148 150 146 168"/>
 <path d="M160 112 C168 132 172 150 174 168"/>
</g>
<g fill="none" stroke="#D97706" stroke-width="2" stroke-linecap="round">
 <path d="M152 70 V116"/>
 <path d="M168 70 V116"/>
</g>
<g fill="#D97706">
 <circle cx="152" cy="80" r="2.1"/><circle cx="152" cy="92" r="2.1"/><circle cx="152" cy="104" r="2.1"/>
 <circle cx="168" cy="80" r="2.1"/><circle cx="168" cy="92" r="2.1"/><circle cx="168" cy="104" r="2.1"/>
</g>
</svg>"""

def thumb_stem():
    return """<svg class="vx-thumb-art" viewBox="0 0 320 180" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
<rect width="320" height="180" fill="#FDECEE"/>
<ellipse cx="150" cy="28" rx="34" ry="18" fill="#D9D3F7"/>
<path d="M128 46 H172 C174 58 176 66 174 76 H126 C124 66 126 56 128 46 Z" fill="#F6B26B"/>
<path d="M126 78 H174 C182 86 196 94 196 112 C196 128 182 136 174 140 H126 C112 136 98 126 98 112 C98 94 112 84 126 78 Z" fill="#F28B82"/>
<path d="M128 142 H172 C170 154 166 164 164 172 H136 C134 164 130 154 128 142 Z" fill="#C58BE0"/>
<ellipse cx="214" cy="108" rx="36" ry="30" fill="#4A97DC"/>
<g fill="none" stroke="#ffffff" stroke-opacity=".7" stroke-width="3" stroke-linecap="round">
 <path d="M190 96 C206 90 228 92 240 102"/>
 <path d="M188 110 C206 104 230 106 242 116"/>
 <path d="M190 124 C206 118 228 120 238 128"/>
</g>
</svg>"""

def thumb_cord():
    return """<svg class="vx-thumb-art" viewBox="0 0 320 180" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
<rect width="320" height="180" fill="#EEF2FF"/>
<circle cx="160" cy="92" r="62" fill="#F4F1E4" stroke="#C9C2A8" stroke-width="4"/>
<path d="M160 58 C146 70 132 78 128 96 C126 112 140 124 160 118 C180 124 194 112 192 96 C188 78 174 70 160 58 Z" fill="#C7C3E8"/>
<path d="M160 70 V112" stroke="#8B86B8" stroke-width="3" stroke-linecap="round"/>
<path d="M118 52 C132 62 142 70 150 80" fill="none" stroke="#2563EB" stroke-width="7" stroke-linecap="round"/>
<circle cx="112" cy="46" r="9" fill="#93C5FD" stroke="#2563EB" stroke-width="3"/>
<path d="M150 122 C132 136 112 142 92 138" fill="none" stroke="#EA580C" stroke-width="7" stroke-linecap="round"/>
<rect x="28" y="70" width="36" height="52" rx="10" fill="#FBD5C0"/>
<rect x="256" y="70" width="36" height="52" rx="10" fill="#F4A6A0"/>
</svg>"""
