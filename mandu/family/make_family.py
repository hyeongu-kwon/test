"""Redraw the family's 10 mandu stickers as vectors, each with 5 expressions.

Output: svg/<id>_<expr>.svg  (rendered + outlined later by render_family.js / outline.py)
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "svg")
os.makedirs(OUT, exist_ok=True)

INK = "#4A3426"
CREAM_HI, CREAM_LO = "#FFFCF4", "#F2E6CE"
FRILL, PLEAT = "#EFE2C6", "#D8C59F"
EXPRS = ["basic", "happy", "flustered", "touched", "angry"]
KID_EXTRA = ["sleepy", "eating", "wow", "crying", "love", "pout"]


def rot(x, y, cx, cy, deg):
    a = math.radians(deg)
    dx, dy = x - cx, y - cy
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)


def scalloped_ellipse(cx, cy, rx, ry, deg, a0, a1, n, bump):
    """Path: scalloped edge from angle a0..a1 (deg), smooth along the rest."""
    def p(t, k=1.0):
        th = math.radians(t)
        return rot(cx + rx * k * math.cos(th), cy + ry * k * math.sin(th), cx, cy, deg)
    d = []
    x, y = p(a0)
    d.append(f"M{x:.1f} {y:.1f}")
    step = (a1 - a0) / n
    for i in range(n):
        t0, t1 = a0 + i * step, a0 + (i + 1) * step
        mx, my = p((t0 + t1) / 2, 1 + bump)
        x1, y1 = p(t1)
        d.append(f"Q{mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}")
    # smooth return along the remaining arc
    rest = 360 - (a1 - a0)
    m = 24
    for i in range(1, m + 1):
        x1, y1 = p(a1 + rest * i / m)
        d.append(f"L{x1:.1f} {y1:.1f}")
    d.append("Z")
    pleats = []
    for i in range(n):
        t = a0 + (i + 0.5) * step
        xa, ya = p(t, 0.80)
        xb, yb = p(t, 0.97)
        pleats.append(f'<path d="M{xa:.1f} {ya:.1f} L{xb:.1f} {yb:.1f}" stroke="{PLEAT}" stroke-width="13" stroke-linecap="round" opacity="0.8"/>')
    return " ".join(d), "".join(pleats)


def grad(gid):
    return (f'<defs><radialGradient id="{gid}" cx="40%" cy="35%" r="75%">'
            f'<stop offset="0" stop-color="{CREAM_HI}"/><stop offset="1" stop-color="{CREAM_LO}"/>'
            f'</radialGradient></defs>')


# ---------- body types (canvas 640 x 540) ----------

def body_side(gid):
    """Side-lying crescent: frill top-left, belly lower-right. Face on the right."""
    fd, pleats = scalloped_ellipse(300, 260, 255, 180, -10, 150, 345, 9, 0.09)
    return (grad(gid) +
            f'<path d="{fd}" fill="{FRILL}"/>{pleats}'
            f'<ellipse cx="345" cy="300" rx="222" ry="155" transform="rotate(-10 345 300)" fill="url(#{gid})"/>'
            f'<ellipse cx="240" cy="215" rx="70" ry="15" transform="rotate(-28 240 215)" fill="#fff" opacity="0.75"/>'
            ), (392, 322), 85  # face center, top y


def body_tall(gid):
    """Front dome, taller. Face centered."""
    fd, pleats = scalloped_ellipse(320, 300, 238, 190, 0, 160, 380, 9, 0.08)
    return (grad(gid) +
            f'<path d="{fd}" fill="{FRILL}"/>{pleats}'
            f'<path d="M128 420 C118 300 200 115 320 105 C440 115 522 300 512 420 C502 468 138 468 128 420 Z" fill="url(#{gid})"/>'
            f'<ellipse cx="225" cy="215" rx="48" ry="13" transform="rotate(-50 225 215)" fill="#fff" opacity="0.75"/>'
            ), (320, 335), 105


def body_wide(gid):
    """Front dome, wider and flatter. Face centered."""
    fd, pleats = scalloped_ellipse(320, 305, 262, 170, 0, 165, 375, 10, 0.09)
    return (grad(gid) +
            f'<path d="{fd}" fill="{FRILL}"/>{pleats}'
            f'<path d="M100 412 C100 285 200 160 320 152 C440 160 540 285 540 412 C535 458 105 458 100 412 Z" fill="url(#{gid})"/>'
            f'<ellipse cx="200" cy="245" rx="50" ry="13" transform="rotate(-45 200 245)" fill="#fff" opacity="0.75"/>'
            ), (320, 340), 152


# ---------- accessories ----------

def glasses(cx, cy, color, gap=50, r=32):
    s = "".join(f'<circle cx="{cx+dx}" cy="{cy-6}" r="{r}" fill="none" stroke="{color}" stroke-width="5.5"/>' for dx in (-gap, gap))
    s += f'<path d="M{cx-gap+r} {cy-8} Q{cx} {cy-18} {cx+gap-r} {cy-8}" fill="none" stroke="{color}" stroke-width="5.5"/>'
    return s


def ribbon(tx, ty, left, right, knob, left_tip=None, right_tip=None, edge="#00000022"):
    def flap(side, color, tip):
        sx = side
        pts = [(tx - 6 * sx, ty + 6), (tx - 92 * sx, ty + 18), (tx - 76 * sx, ty + 108), (tx - 8 * sx, ty + 66)]
        d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z"
        s = f'<path d="{d}" fill="{color}" stroke="{color}" stroke-width="14" stroke-linejoin="round"/>'
        if tip:
            tp = [(tx - 82 * sx, ty + 84), (tx - 76 * sx, ty + 108), (tx - 8 * sx, ty + 66), (tx - 10 * sx, ty + 54)]
            d2 = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in tp) + " Z"
            s += f'<path d="{d2}" fill="{tip}" stroke="{tip}" stroke-width="10" stroke-linejoin="round"/>'
        # soft fold shading
        s += f'<path d="M{tx-10*sx} {ty+14} L{tx-60*sx} {ty+40}" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.35"/>'
        return s
    s = flap(1, left, left_tip) + flap(-1, right, right_tip)
    s += f'<circle cx="{tx}" cy="{ty}" r="22" fill="{knob[0]}" stroke="{knob[1]}" stroke-width="5"/>'
    s += f'<circle cx="{tx-7}" cy="{ty-7}" r="6" fill="#fff" opacity="0.6"/>'
    return s


def pompom(x, y, color, dark):
    n, r, b = 12, 34, 9
    pts = []
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        am = (a0 + a1) / 2
        pts.append((x + r * math.cos(a0), y + r * math.sin(a0), x + (r + b) * math.cos(am), y + (r + b) * math.sin(am),
                    x + r * math.cos(a1), y + r * math.sin(a1)))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f} " + " ".join(f"Q{p[2]:.1f} {p[3]:.1f} {p[4]:.1f} {p[5]:.1f}" for p in pts) + " Z"
    return (f'<path d="{d}" fill="{color}" stroke="{dark}" stroke-width="4"/>'
            f'<circle cx="{x-10}" cy="{y-10}" r="8" fill="#fff" opacity="0.45"/>')


def perm_hair():
    rows = [(78, [272, 320, 368]),
            (108, [218, 266, 314, 362, 410]),
            (142, [178, 224, 270, 316, 362, 408, 454]),
            (180, [158, 200, 440, 482])]
    s = ""
    for y, xs in rows:
        for x in xs:
            s += f'<circle cx="{x}" cy="{y}" r="30" fill="#6E4127" stroke="#5A321C" stroke-width="3"/>'
    for y, xs in rows:
        for x in xs:
            s += f'<path d="M{x-12} {y-6} Q{x} {y-18} {x+12} {y-6}" fill="none" stroke="#B07A52" stroke-width="4" stroke-linecap="round"/>'
    return s


def black_hair():
    # bowl cut over the side-lying body, scalloped fringe
    fringe = []
    xs = [150 + i * 40 for i in range(9)]
    y_of = lambda x: 178 - 0.00004 * (x - 330) ** 2 * 10  # gentle
    d = "M150 175 C150 70 300 35 400 52 C480 66 500 120 488 160"
    for i in range(len(xs) - 1, 0, -1):
        x0, x1 = xs[i], xs[i - 1]
        d += f" Q{(x0+x1)/2:.0f} {y_of((x0+x1)/2)+22:.0f} {x1} {y_of(x1):.0f}"
    d += " Z"
    s = f'<path d="{d}" fill="#232326" stroke="#151517" stroke-width="4" stroke-linejoin="round"/>'
    for a in ["M230 120 Q260 80 300 70", "M330 110 Q360 72 410 72", "M380 125 Q420 100 455 112"]:
        s += f'<path d="{a}" fill="none" stroke="#8E8E95" stroke-width="5" stroke-linecap="round"/>'
    return s


def cap():
    s = ('<path d="M168 172 C168 70 300 32 380 40 C450 48 478 110 476 168 Z" fill="#1F2024" stroke="#121214" stroke-width="4"/>'
         '<path d="M420 150 C480 132 572 140 590 166 C560 186 470 184 420 176 Z" fill="#16171A" stroke="#0E0E10" stroke-width="4"/>'
         '<path d="M330 44 C340 90 342 130 340 168" fill="none" stroke="#55565C" stroke-width="4"/>'
         '<rect x="232" y="112" width="52" height="18" rx="6" fill="#E9E9EC"/>'
         '<circle cx="332" cy="42" r="8" fill="#2A2B30"/>')
    return s


# ---------- faces (match original: plain dark dots, thin smile, round cheeks) ----------

def face(expr, cx, cy, cheek, glass_color=None):
    s = ""
    ex = (cx - 50, cx + 50)
    ey = cy - 6
    my = cy + 30

    def cheeks():
        return "".join(f'<ellipse cx="{x}" cy="{cy+28}" rx="25" ry="17" fill="{cheek}" opacity="0.85"/>' for x in (cx - 92, cx + 92))

    if expr == "basic":
        s += "".join(f'<ellipse cx="{x}" cy="{ey}" rx="12" ry="14" fill="{INK}"/>' for x in ex)
        s += f'<path d="M{cx-20} {my-6} Q{cx} {my+14} {cx+20} {my-6}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
        s += cheeks()
    elif expr == "happy":
        s += "".join(f'<path d="M{x-15} {ey+6} Q{x} {ey-16} {x+15} {ey+6}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>' for x in ex)
        s += (f'<path d="M{cx-26} {my-10} L{cx+26} {my-10} Q{cx+24} {my+26} {cx} {my+26} Q{cx-24} {my+26} {cx-26} {my-10} Z" '
              f'fill="#7A3B33" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
        s += f'<ellipse cx="{cx}" cy="{my+16}" rx="13" ry="7" fill="#F2848D"/>'
        s += cheeks()
    elif expr == "flustered":
        s += "".join(f'<circle cx="{x}" cy="{ey}" r="8" fill="{INK}"/>' for x in ex)
        s += f'<path d="M{ex[0]-14} {ey-22} L{ex[0]+12} {ey-32}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
        s += f'<path d="M{ex[1]+14} {ey-22} L{ex[1]-12} {ey-32}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
        s += (f'<path d="M{cx-24} {my} q6 -8 12 0 t12 0 t12 0 t12 0" fill="none" stroke="{INK}" '
              f'stroke-width="5" stroke-linecap="round"/>')
        for x in (cx - 92, cx + 92):
            s += "".join(f'<path d="M{x-14+i*11} {cy+18} l-5 16" stroke="#F58C98" stroke-width="5" stroke-linecap="round"/>' for i in range(3))
        sx, sy = cx + 88, cy - 62
        s += (f'<path d="M{sx} {sy} C{sx+11} {sy+20} {sx+17} {sy+30} {sx+17} {sy+40} A17 17 0 0 1 {sx-17} {sy+40} '
              f'C{sx-17} {sy+30} {sx-11} {sy+20} {sx} {sy} Z" fill="#9AD4F2" stroke="#5FA9D3" stroke-width="4"/>')
    elif expr == "touched":
        for x in ex:
            s += f'<ellipse cx="{x}" cy="{ey}" rx="15" ry="17" fill="{INK}"/>'
            s += f'<circle cx="{x-5}" cy="{ey-6}" r="5.5" fill="#fff"/><circle cx="{x+5}" cy="{ey+6}" r="3" fill="#fff"/>'
            s += (f'<path d="M{x-6} {ey+14} C{x-10} {ey+36} {x-4} {ey+50} {x} {ey+58} C{x+4} {ey+50} {x+10} {ey+36} {x+6} {ey+14} Z" '
                  f'fill="#9AD4F2" opacity="0.95"/>')
        s += (f'<path d="M{cx-20} {my+4} Q{cx-10} {my-8} {cx} {my+4} Q{cx+10} {my-8} {cx+20} {my+4}" '
              f'fill="none" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>')
        s += cheeks()
        s += (f'<path d="M{cx-120} {cy-70} l5 13 l13 5 l-13 5 l-5 13 l-5 -13 l-13 -5 l13 -5 Z" fill="#FFCF4D"/>'
              f'<path d="M{cx+112} {cy-58} l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 l10 -4 Z" fill="#FFCF4D"/>')
    elif expr == "angry":
        s += "".join(f'<ellipse cx="{x}" cy="{ey+2}" rx="10" ry="11" fill="{INK}"/>' for x in ex)
        s += f'<path d="M{ex[0]-20} {ey-30} L{ex[0]+16} {ey-18}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
        s += f'<path d="M{ex[1]+20} {ey-30} L{ex[1]-16} {ey-18}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
        s += f'<path d="M{cx-20} {my+10} Q{cx} {my-8} {cx+20} {my+10}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
        s += "".join(f'<ellipse cx="{x}" cy="{cy+28}" rx="25" ry="17" fill="#F47C7C" opacity="0.55"/>' for x in (cx - 92, cx + 92))
        ax, ay = cx + 100, cy - 70
        s += (f'<g stroke="#E5383B" stroke-width="6" stroke-linecap="round" fill="none">'
              f'<path d="M{ax-12} {ay-2} q9 9 0 18"/><path d="M{ax+12} {ay-2} q-9 9 0 18"/>'
              f'<path d="M{ax-10} {ay-4} q10 -9 20 0"/><path d="M{ax-10} {ay+18} q10 9 20 0"/></g>')
    elif expr == "sleepy":
        s += "".join(f'<path d="M{x-15} {ey} Q{x} {ey+12} {x+15} {ey}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>' for x in ex)
        s += f'<ellipse cx="{cx}" cy="{my+2}" rx="9" ry="11" fill="#7A3B33" stroke="{INK}" stroke-width="4"/>'
        s += cheeks()
        s += (f'<path d="M{cx+30} {my-2} C{cx+34} {my+12} {cx+30} {my+22} {cx+26} {my+26}" fill="none" stroke="#9AD4F2" stroke-width="5" stroke-linecap="round"/>')
        s += (f'<g font-family="DejaVu Sans" font-weight="bold" fill="#7C8FCB">'
              f'<text x="{cx+46}" y="{cy-62}" font-size="44">Z</text>'
              f'<text x="{cx+86}" y="{cy-92}" font-size="32">z</text></g>')
    elif expr == "eating":
        s += "".join(f'<path d="M{x-15} {ey+6} Q{x} {ey-16} {x+15} {ey+6}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>' for x in ex)
        s += "".join(f'<ellipse cx="{x}" cy="{cy+26}" rx="30" ry="22" fill="{cheek}" opacity="0.9"/>' for x in (cx - 90, cx + 90))
        s += (f'<path d="M{cx-22} {my} q11 12 22 0 q11 12 22 0" fill="none" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>')
        s += "".join(f'<circle cx="{cx+dx}" cy="{my+dy}" r="{r}" fill="#E7B66B"/>' for dx, dy, r in [(30, 16, 5), (40, 4, 4), (-34, 14, 4)])
        s += (f'<text x="{cx-150}" y="{cy-56}" font-family="DejaVu Sans" font-weight="bold" font-size="26" fill="#E58A3A" '
              f'transform="rotate(-12 {cx-150} {cy-56})">nom</text>')
    elif expr == "wow":
        for x in ex:
            s += f'<ellipse cx="{x}" cy="{ey}" rx="17" ry="20" fill="{INK}"/>'
            s += f'<circle cx="{x-6}" cy="{ey-8}" r="7" fill="#fff"/><circle cx="{x+6}" cy="{ey+7}" r="3.5" fill="#fff"/>'
        s += f'<ellipse cx="{cx}" cy="{my+6}" rx="15" ry="19" fill="#7A3B33" stroke="{INK}" stroke-width="5"/>'
        s += cheeks()
        s += "".join(f'<path d="M{cx+dx} {cy-78} l{lx} -22" stroke="#FFB13B" stroke-width="6" stroke-linecap="round"/>'
                     for dx, lx in [(-40, -10), (0, 0), (40, 10)])
    elif expr == "crying":
        s += f'<path d="M{ex[0]-14} {ey-10} L{ex[0]+12} {ey} L{ex[0]-14} {ey+10}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        s += f'<path d="M{ex[1]+14} {ey-10} L{ex[1]-12} {ey} L{ex[1]+14} {ey+10}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        s += (f'<path d="M{cx-30} {my-8} Q{cx} {my-18} {cx+30} {my-8} Q{cx+26} {my+30} {cx} {my+30} Q{cx-26} {my+30} {cx-30} {my-8} Z" '
              f'fill="#7A3B33" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
        s += f'<ellipse cx="{cx}" cy="{my+20}" rx="14" ry="7" fill="#F2848D"/>'
        for x, sx in ((ex[0], -1), (ex[1], 1)):
            s += (f'<path d="M{x+4*sx} {ey+10} C{x+20*sx} {ey+30} {x+40*sx} {ey+40} {x+56*sx} {ey+70}" fill="none" '
                  f'stroke="#8CCDF0" stroke-width="13" stroke-linecap="round" opacity="0.95"/>')
        s += "".join(f'<ellipse cx="{x}" cy="{cy+28}" rx="22" ry="14" fill="{cheek}" opacity="0.7"/>' for x in (cx - 96, cx + 96))
    elif expr == "love":
        def heart(x, y, k, col):
            return (f'<path transform="translate({x} {y}) scale({k})" d="M0 8 C-14 -6 -26 4 -18 16 L0 32 L18 16 C26 4 14 -6 0 8 Z" '
                    f'fill="{col}"/>')
        s += "".join(heart(x, ey - 18, 1.15, "#F0435E") for x in ex)
        s += f'<path d="M{cx-20} {my-6} Q{cx} {my+14} {cx+20} {my-6}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
        s += cheeks()
        s += heart(cx + 118, cy - 98, 0.8, "#FF8FA3") + heart(cx - 132, cy - 70, 0.6, "#FF8FA3")
    elif expr == "pout":
        s += "".join(f'<path d="M{x-14} {ey} L{x+14} {ey}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>' for x in ex)
        s += "".join(f'<circle cx="{x+8}" cy="{ey+6}" r="6" fill="{INK}"/>' for x in ex)
        s += f'<path d="M{ex[0]-16} {ey-22} L{ex[0]+14} {ey-14}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
        s += f'<path d="M{ex[1]+16} {ey-22} L{ex[1]-14} {ey-14}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
        s += "".join(f'<ellipse cx="{x}" cy="{cy+26}" rx="30" ry="22" fill="{cheek}" opacity="0.95"/>' for x in (cx - 90, cx + 90))
        s += (f'<path d="M{cx-6} {my-8} q14 2 6 9 q10 3 -6 10" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    if glass_color:
        s += glasses(cx, cy, glass_color)
    return s


# ---------- the family (in the order the user sent them) ----------
# id, body, outline color, cheek color, glasses color, accessory(top_y)->svg, accessory drawn behind body?
CHARS = [
    ("mandu_uncle",        body_side, "#5E7FB5", "#F7A9B1", "#4A3426", None),
    ("mandu_mom", body_tall, "#E9878F", "#F7A9B1", None,
        lambda: ribbon(320, 72, "#E0373F", "#2357B8", ("#F4C531", "#D7A118"))),
    ("mandu_kid",     body_wide, "#D9A430", "#F7B47C", None,
        lambda: pompom(320, 120, "#E0384A", "#B8243A")),
    ("mandu_grandpa",          body_side, "#D9544D", "#F7A9B1", None, black_hair),
    ("mandu_grandma", body_tall, "#A066D3", "#F7A9B1", "#6B4E8C",
        lambda: ribbon(320, 72, "#7A3FC0", "#7A3FC0", ("#9A5BD8", "#6E33A8"))),
    ("mandu_grandaunt",   body_tall, "#4FBFB8", "#F7A9B1", "#6B4E8C", perm_hair),
    ("mandu_dad",               body_side, "#6DB36E", "#F7A9B1", None, None),
    ("mandu_cousin", body_wide, "#3E9BDB", "#F7A9B1", "#4A3426",
        lambda: pompom(320, 120, "#EE5D9A", "#C93C7B")),
    ("mandu_auntsband",           body_side, "#34507E", "#F7A9B1", None, cap),
    ("mandu_aunt", body_tall, "#EE9A6A", "#F7A9B1", None,
        lambda: ribbon(320, 72, "#F28A33", "#35A85A", ("#F4C531", "#D7A118"), left_tip="#E0373F", right_tip="#2357B8")),
]

if __name__ == "__main__":
    import json
    meta = {}
    for cid, body_fn, outline, cheek, gcol, *acc in CHARS:
        acc = acc[0] if acc else None
        for expr in EXPRS + (KID_EXTRA if cid == "mandu_kid" else []):
            body, (fx, fy), _top = body_fn(f"g_{cid}")
            k = 1.22 if body_fn is body_side else 1.32
            f_svg = f'<g transform="translate({fx} {fy}) scale({k}) translate({-fx} {-fy})">{face(expr, fx, fy, cheek, gcol)}</g>'
            parts = body + (acc() if acc else "") + f_svg
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-20 0 680 540" width="680" height="540">{parts}</svg>'
            with open(os.path.join(OUT, f"{cid}_{expr}.svg"), "w") as f:
                f.write(svg)
        meta[cid] = outline
    with open(os.path.join(HERE, "outline_colors.json"), "w") as f:
        json.dump(meta, f, indent=1)
    print("svgs:", len(os.listdir(OUT)))
