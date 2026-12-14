"""Generate mandu face-sticker characters as SVG (4 types x 5 expressions)."""
import os

OUT = os.path.join(os.path.dirname(__file__), "svg")
os.makedirs(OUT, exist_ok=True)

INK = "#3B2A20"
BLUSH = "#FF9AA2"

# ---------- bodies ----------

def body_jjin(fill_top, fill_bot, stroke, specks=""):
    """Round steamed bun (front view), pleats gathered at top."""
    return f"""
  <defs>
    <radialGradient id="g" cx="45%" cy="40%" r="70%">
      <stop offset="0" stop-color="{fill_top}"/>
      <stop offset="1" stop-color="{fill_bot}"/>
    </radialGradient>
  </defs>
  <ellipse cx="256" cy="458" rx="170" ry="16" fill="#000" opacity="0.10"/>
  <path d="M64 350 C56 238 150 128 256 118 C362 128 456 238 448 350
           C446 420 380 452 256 452 C132 452 66 420 64 350 Z"
        fill="url(#g)" stroke="{stroke}" stroke-width="7"/>
  {specks}
  <g fill="none" stroke="{stroke}" stroke-width="6" stroke-linecap="round" opacity="0.85">
    <path d="M256 128 C226 160 186 190 150 214"/>
    <path d="M256 128 C238 170 220 200 204 226"/>
    <path d="M256 128 C256 170 256 200 256 230"/>
    <path d="M256 128 C274 170 292 200 308 226"/>
    <path d="M256 128 C286 160 326 190 362 214"/>
  </g>
  <path d="M232 128 C236 96 276 96 280 128 C270 140 242 140 232 128 Z"
        fill="{fill_top}" stroke="{stroke}" stroke-width="6"/>
  <ellipse cx="170" cy="250" rx="34" ry="18" fill="#fff" opacity="0.55" transform="rotate(-30 170 250)"/>
"""


def body_gun():
    """Pan-fried crescent dumpling: golden, crispy brown bottom, frilled ridge."""
    frill = []
    # scallops along the top ridge
    import math
    n = 11
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        def pt(t):
            x = 70 + t * 372
            y = 196 - math.sin(math.pi * t) * 92
            return x, y
        (x0, y0), (x1, y1) = pt(t0), pt(t1)
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - 26
        frill.append(f"M{x0:.1f} {y0:.1f} Q{mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}")
    frill_d = " ".join(frill)
    return f"""
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FCE3B4"/>
      <stop offset="0.62" stop-color="#F3C47E"/>
      <stop offset="0.80" stop-color="#D98B3A"/>
      <stop offset="1" stop-color="#A9601F"/>
    </linearGradient>
  </defs>
  <ellipse cx="256" cy="460" rx="190" ry="16" fill="#000" opacity="0.10"/>
  <path d="M40 360 C36 260 120 120 256 110 C392 120 476 260 472 360
           C470 430 400 454 256 454 C112 454 42 430 40 360 Z"
        fill="url(#g)" stroke="#9A5A22" stroke-width="7"/>
  <path d="{frill_d}" fill="none" stroke="#B97733" stroke-width="7" stroke-linecap="round"/>
  <g fill="#8A4A17" opacity="0.55">
    <circle cx="120" cy="420" r="5"/><circle cx="170" cy="436" r="4"/>
    <circle cx="300" cy="438" r="5"/><circle cx="380" cy="424" r="4"/>
    <circle cx="230" cy="444" r="3"/><circle cx="420" cy="400" r="3"/>
  </g>
  <ellipse cx="160" cy="210" rx="36" ry="16" fill="#fff" opacity="0.5" transform="rotate(-25 160 210)"/>
"""


def body_mul():
    """Small, glossy boiled dumpling with a water droplet."""
    return f"""
  <defs>
    <radialGradient id="g" cx="45%" cy="38%" r="70%">
      <stop offset="0" stop-color="#FFFFFF"/>
      <stop offset="1" stop-color="#E6EEF2"/>
    </radialGradient>
  </defs>
  <ellipse cx="256" cy="456" rx="160" ry="15" fill="#000" opacity="0.10"/>
  <path d="M84 340 C80 230 170 150 256 146 C342 150 432 230 428 340
           C426 412 362 450 256 450 C150 450 86 412 84 340 Z"
        fill="url(#g)" stroke="#B9C9D2" stroke-width="7"/>
  <g fill="none" stroke="#B9C9D2" stroke-width="6" stroke-linecap="round">
    <path d="M256 156 C232 180 204 200 178 214"/>
    <path d="M256 156 C256 184 256 204 256 222"/>
    <path d="M256 156 C280 180 308 200 334 214"/>
  </g>
  <ellipse cx="176" cy="242" rx="40" ry="20" fill="#fff" transform="rotate(-30 176 242)"/>
  <ellipse cx="206" cy="214" rx="10" ry="6" fill="#fff"/>
  <path d="M118 176 C130 194 136 204 136 214 A18 18 0 0 1 100 214 C100 204 106 194 118 176 Z"
        fill="#9FD8F5" stroke="#6FB8DE" stroke-width="4"/>
  <ellipse cx="112" cy="212" rx="4" ry="7" fill="#fff" opacity="0.8"/>
"""


def kimchi_specks():
    pts = [(150, 300, 9), (200, 400, 7), (330, 410, 10), (380, 300, 8), (120, 380, 6),
           (300, 250, 6), (400, 370, 7), (180, 250, 5), (260, 420, 6)]
    reds = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E8553C" opacity="0.45"/>' for x, y, r in pts)
    greens = "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="3" fill="#7BB661" opacity="0.5" transform="rotate(30 {x} {y})"/>'
                     for x, y in [(230, 260), (350, 350), (140, 340)])
    return reds + greens


BODIES = {
    "dad_gun":     (lambda: body_gun(),                                         340),
    "mom_jjin":    (lambda: body_jjin("#FFFDF7", "#F6E7CF", "#D9B98E"),         320),
    "kid_mul":     (lambda: body_mul(),                                         328),
    "grandma_kimchi": (lambda: body_jjin("#FFF7F0", "#F8DCCB", "#D9A58A", kimchi_specks()), 320),
}

# ---------- faces ----------

def eyes_dots(cy, gap=62, r=17):
    s = ""
    for dx in (-gap, gap):
        x = 256 + dx
        s += f'<ellipse cx="{x}" cy="{cy}" rx="{r-3}" ry="{r}" fill="{INK}"/>'
        s += f'<circle cx="{x-5}" cy="{cy-6}" r="5" fill="#fff"/>'
    return s


def blush(cy, gap=110):
    return "".join(f'<ellipse cx="{256+dx}" cy="{cy+30}" rx="26" ry="14" fill="{BLUSH}" opacity="0.7"/>'
                   for dx in (-gap, gap))


def brows(cy, kind, gap=62):
    s = ""
    for side in (-1, 1):
        x = 256 + side * gap
        if kind == "thick":     # stern dad brows, flat
            s += f'<path d="M{x-24} {cy-34} L{x+24} {cy-34}" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>'
        elif kind == "angry":
            inner, outer = x - side * 22, x + side * 24
            s += f'<path d="M{outer} {cy-44} L{inner} {cy-26}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
        elif kind == "worried":
            inner, outer = x - side * 22, x + side * 24
            s += f'<path d="M{outer} {cy-30} L{inner} {cy-44}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
    return s


def glasses(cy, gap=62):
    s = ""
    for dx in (-gap, gap):
        s += f'<circle cx="{256+dx}" cy="{cy}" r="38" fill="#fff" fill-opacity="0.25" stroke="#8B5E3C" stroke-width="6"/>'
    s += f'<path d="M{256-gap+38} {cy} Q256 {cy-12} {256+gap-38} {cy}" fill="none" stroke="#8B5E3C" stroke-width="6"/>'
    return s


def face(expr, cy, who):
    mouth_y = cy + 52
    s = ""
    stern = who == "dad_gun"
    if expr == "basic":
        s += eyes_dots(cy)
        if stern:
            s += brows(cy, "thick")
            s += f'<path d="M232 {mouth_y} L280 {mouth_y}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
        else:
            s += f'<path d="M226 {mouth_y-6} Q256 {mouth_y+22} 286 {mouth_y-6}" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
        s += blush(cy)
    elif expr == "happy":
        for dx in (-62, 62):
            x = 256 + dx
            s += f'<path d="M{x-20} {cy+6} Q{x} {cy-24} {x+20} {cy+6}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
        s += (f'<path d="M218 {mouth_y-12} Q256 {mouth_y-12} 294 {mouth_y-12} Q292 {mouth_y+40} 256 {mouth_y+40} '
              f'Q220 {mouth_y+40} 218 {mouth_y-12} Z" fill="#7A2E2E" stroke="{INK}" stroke-width="6"/>')
        s += f'<ellipse cx="256" cy="{mouth_y+26}" rx="20" ry="10" fill="#F47C84"/>'
        s += blush(cy)
    elif expr == "flustered":
        for dx in (-62, 62):
            x = 256 + dx
            s += f'<circle cx="{x}" cy="{cy}" r="22" fill="#fff" stroke="{INK}" stroke-width="6"/>'
            s += f'<circle cx="{x}" cy="{cy}" r="8" fill="{INK}"/>'
        s += brows(cy, "worried")
        s += (f'<path d="M222 {mouth_y} q8.5 -10 17 0 t17 0 t17 0 t17 0" fill="none" stroke="{INK}" '
              f'stroke-width="7" stroke-linecap="round"/>')
        s += ('<path d="M392 210 C404 232 410 244 410 256 A18 18 0 0 1 374 256 C374 244 380 232 392 210 Z" '
              'fill="#8FD0F2" stroke="#4FA3D1" stroke-width="4"/>')
        for dx in (-110, 110):
            x = 256 + dx
            s += "".join(f'<path d="M{x-16+i*12} {cy+22} l-6 16" stroke="#FF7F8C" stroke-width="5" stroke-linecap="round"/>'
                         for i in range(3))
    elif expr == "touched":
        for dx in (-62, 62):
            x = 256 + dx
            s += f'<ellipse cx="{x}" cy="{cy}" rx="20" ry="22" fill="{INK}"/>'
            s += f'<circle cx="{x-7}" cy="{cy-8}" r="7" fill="#fff"/>'
            s += f'<circle cx="{x+6}" cy="{cy+7}" r="3.5" fill="#fff"/>'
            s += (f'<path d="M{x-8} {cy+20} C{x-14} {cy+50} {x-6} {cy+70} {x} {cy+80} C{x+6} {cy+70} {x+12} {cy+50} {x+6} {cy+20} Z" '
                  f'fill="#9FD8F5" opacity="0.9"/>')
        s += brows(cy, "worried")
        s += (f'<path d="M230 {mouth_y+6} Q243 {mouth_y-8} 256 {mouth_y+6} Q269 {mouth_y-8} 282 {mouth_y+6}" '
              f'fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
        s += blush(cy)
        s += ('<path d="M120 170 l6 16 l16 6 l-16 6 l-6 16 l-6 -16 l-16 -6 l16 -6 Z" fill="#FFD66B"/>'
              '<path d="M400 150 l4 11 l11 4 l-11 4 l-4 11 l-4 -11 l-11 -4 l11 -4 Z" fill="#FFD66B"/>')
    elif expr == "angry":
        s += eyes_dots(cy, r=14)
        s += brows(cy, "angry")
        s += f'<path d="M226 {mouth_y+12} Q256 {mouth_y-14} 286 {mouth_y+12}" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
        # anger mark
        s += ('<g stroke="#E5383B" stroke-width="7" stroke-linecap="round" fill="none">'
              '<path d="M362 196 q10 10 0 20"/><path d="M386 196 q-10 10 0 20"/>'
              '<path d="M364 194 q10 -10 20 0"/><path d="M364 218 q10 10 20 0"/></g>')
        # steam puffs
        s += ('<g fill="#fff" stroke="#C9C9C9" stroke-width="4">'
              '<circle cx="190" cy="78" r="18"/><circle cx="214" cy="62" r="14"/>'
              '<circle cx="318" cy="72" r="18"/><circle cx="296" cy="56" r="13"/></g>')
    if who == "grandma_kimchi":
        s = glasses(cy) + s if expr in ("basic", "angry") else s + glasses(cy)
    if who == "dad_gun" and expr != "basic" and expr != "angry":
        s += brows(cy, "thick") if expr == "happy" else ""
    return s


EXPRS = ["basic", "happy", "flustered", "touched", "angry"]

for who, (body_fn, cy) in BODIES.items():
    for expr in EXPRS:
        b = body_fn().replace('id="g"', f'id="g_{who}"').replace('url(#g)', f'url(#g_{who})')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">'
               f'{b}<g>{face(expr, cy, who)}</g></svg>')
        with open(os.path.join(OUT, f"{who}_{expr}.svg"), "w") as f:
            f.write(svg)
print("ok", len(os.listdir(OUT)))
