#!/usr/bin/env python3
"""
Generates src/02_hair.forma — Lindverne's hair, horns, gold band, ribbon.

The hair is built the way real stylised models do it:
  * an under-cap over the skull (loft dome, face opening cut out),
  * a front fringe of pointed strands (swept, flattened, tapering),
  * face-framing side locks,
  * a big wavy back mass with layered pointed ends,
  * an ahoge, plus the dragon-horn crown and its red ribbon.

Strands use `sweep(profile, bezier(...), scale_end=...)`: the profile is a
flattened ellipse so each strand reads as a ribbon of hair, and
scale_end ~0.05 gives the sharp anime tips.
"""
import math, os

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "02_hair.forma")

def f(v):
    s = f"{v:.5f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "", "-") else s

HAIR  = "(0.968, 0.972, 0.988)"
HAIR_D= "(0.862, 0.875, 0.928)"
HAIR_L= "(0.960, 0.965, 0.985)"
HORN  = "(0.115, 0.112, 0.135)"
GEM   = "(0.850, 0.140, 0.340)"
GOLD  = "(0.870, 0.720, 0.330)"
RIBBON= "(0.660, 0.160, 0.180)"

# head metrics (must match gen_head.py)
CX_Z, CX_RX, CX_RY = 1.596, 0.0780, 0.0782

def prof(w, t, n=10):
    """Flattened ellipse cross-section, width w (across) / thickness t."""
    return [(w * math.cos(2 * math.pi * i / n), t * math.sin(2 * math.pi * i / n)) for i in range(n)]

def pl(pts):
    return "[" + ", ".join(f"({f(x)}, {f(y)})" for x, y in pts) + "]"

def path(pts):
    return "bezier([" + ", ".join(f"({f(x)}, {f(y)}, {f(z)})" for x, y, z in pts) + "], segs=%d)" % (len(pts) * 5)


def pl2(poly):
    return "[" + ", ".join(f"({f(x)}, {f(z)})" for x, z in poly) + "]"

def ribbon(name, poly, thick, ang, rad, col=HAIR, rough=0.55, dz=0.0, dx=0.0):
    """Flat hair sheet: a 2D outline in the (x,z) plane, extruded thin,
    then rotated about the vertical axis so it wraps the head."""
    return (f"{name} = extrude2d({pl2(poly)}, 0.0, {f(thick)}) | rot(90, 0, 0) "
            f"| move({f(dx)}, {f(-rad)}, {f(dz)}) | rot(0, 0, {f(ang)}) "
            f"| smooth(120) | mat(\"{name}\", color={col}, roughness={f(rough)})")

def lock_poly(w, z_top, z_tip, points=3, tip_dx=0.0, curve=0.0, spike=0.030):
    """Outline of a lock: flat top edge, spiked bottom edge (hair reads as
    a bundle of points, not one cone). Vertices run clockwise."""
    left, right = -w / 2.0, w / 2.0
    poly = [(left, z_top), (right, z_top)]
    step = w / float(points)
    for k in range(points):
        xr = right - step * k
        frac = 0.5 + 0.16 * math.cos(k * 1.4 + curve)   # stays inside the cell
        xm = min(xr - step * 0.12, max(xr - step * 0.88, xr - step * frac + tip_dx))
        xl = xr - step
        sd = spike * (0.72 + 0.42 * math.sin(k * 1.9 + curve))
        if k == 0:
            poly.append((xr, z_tip + 0.004))
        poly.append((xm, z_tip - sd))
        poly.append((xl, z_tip + 0.004))
    return poly

def strand(name, pts, w, t, end=0.22, col=HAIR, rough=0.55, segs=12):
    # sweep twists strongly anisotropic profiles, so hair strands keep a
    # near-round section (slightly flattened) and taper to a point.
    t = max(t, w * 0.78)
    return (f"{name} = sweep({pl(prof(w, t, segs))}, {path(pts)}, scale_end={f(end)})"
            f" | smooth(170) | mat(\"{name}\", color={col}, roughness={f(rough)})")

# ---------------------------------------------------------------- under-cap
def darc(n, r, cy, a0, a1, squash=1.0):
    return [(r * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))),
             cy + r * squash * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1))))
            for i in range(n)]

def shell(name, secs, thick, col, rough):
    body = "loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pts)})" for z, pts in secs) + "\n], segs=%d)" % len(secs[0][1])
    th = "" if thick <= 0 else f" | solidify({f(thick)})"
    return (f"{name} = {body}{th} | smooth(170) "
            f"| mat(\"{name}\", color={col}, roughness={f(rough)})")

# Cap: a shell that wraps the back and sides of the skull, open at the
# face (a 64-degree gap at the front); the fringe covers that gap.
NCAP = 44
cap_secs = []
# full dome from just above the brow to the crown: covers the top and the
# sides of the skull; the fringe hangs from its edge.
for k in range(11):
    u = k / 10.0
    z = 1.618 + (1.752 - 1.618) * (u ** 0.86)
    rr = 0.0800 * math.sqrt(max(0.0, 1.0 - (u ** 2.60) * 0.995))
    pts = [(rr * math.cos(2 * math.pi * i / NCAP),
            0.004 + rr * 1.03 * math.sin(2 * math.pi * i / NCAP)) for i in range(NCAP)]
    cap_secs.append((z, pts))
parts = [shell("haircap", cap_secs, 0.0, HAIR, 0.55),
         f"crownfill = sphere(1.0) | scale(0.040, 0.042, 0.026) | move(0, 0.004, 1.744)"
         f" | smooth(170) | mat(\"crownfill\", color={HAIR}, roughness=0.55)"]

# ---------------------------------------------------------------- front fringe
# 11 pointed bangs across the forehead, tips between 1.605 and 1.640,
# rooted under the cap edge at z≈1.685 and pushed forward of the face.
# Fringe: five flat sheets fanned across the forehead, each with a
# spiked lower edge (this is how the concept's fringe is drawn).
FRINGE = [
    (-72, 0.023, 0.078, 1.700, 1.598),
    (-50, 0.026, 0.082, 1.712, 1.582),
    (-28, 0.028, 0.084, 1.716, 1.604),
    ( -6, 0.029, 0.085, 1.718, 1.578),
    ( 16, 0.029, 0.085, 1.716, 1.600),
    ( 38, 0.028, 0.084, 1.712, 1.580),
    ( 60, 0.026, 0.080, 1.702, 1.596),
]
for i, (ang, w, r, z_top, z_tip) in enumerate(FRINGE):
    poly = lock_poly(w, z_top, z_tip, 3, curve=i * 1.1)
    parts.append(ribbon(f"bang{i}", poly, 0.0075, ang, r, HAIR, 0.55))

# a couple of short inner wisps between the big bangs, for depth
for i, (rx, tz) in enumerate([(-0.038, 1.660), (0.010, 1.664), (0.040, 1.662)]):
    pts = [(rx, -0.060, 1.706), (rx * 1.04, -0.072, 1.690), (rx * 1.06, -0.078, tz)]
    parts.append(strand(f"wisp{i}", pts, 0.017, 0.008, end=0.06, col=HAIR_D))

# side locks framing the cheeks (in front of the ears, down to the jaw)
for sgn, tag in ((-1, "r"), (1, "l")):
    pts = [(sgn * 0.056, -0.040, 1.702), (sgn * 0.074, -0.056, 1.646),
           (sgn * 0.076, -0.058, 1.582), (sgn * 0.062, -0.054, 1.512)]
    parts.append(strand(f"fram{tag}", pts, 0.0235, 0.0195, end=0.22))
    pts2 = [(sgn * 0.070, -0.024, 1.696), (sgn * 0.090, -0.034, 1.620),
            (sgn * 0.094, -0.032, 1.540), (sgn * 0.084, -0.024, 1.462)]
    parts.append(strand(f"fram{tag}2", pts2, 0.0245, 0.0205, end=0.24, col=HAIR_D))

# ---------------------------------------------------------------- back mass
# Built from overlapping wavy locks (three layers), the way long hair is
# actually modelled: no flat slab, every silhouette edge is a lock.
def back_lock(name, x0, z0, z1, w, y0, bow, wob, col=HAIR, end=0.05):
    pts = [
        (x0 * 0.80, y0 - 0.030, z0),
        (x0 * 1.02 + wob * 0.6, y0 + bow * 0.30, z0 - (z0 - z1) * 0.28),
        (x0 * 1.10 - wob, y0 + bow, z0 - (z0 - z1) * 0.58),
        (x0 * 1.06 + wob * 0.8, y0 + bow * 0.55, z0 - (z0 - z1) * 0.82),
        (x0 * 1.04, y0 + bow * 0.20, z1),
    ]
    return strand(name, pts, w, w * 0.82, end=max(0.18, end), col=col)

# Long back hair: thick round locks distributed around the back of the
# head (angles 15..165 deg), each with an S-wave and a pointed tip. Their
# overlap builds the big soft mass without any flat sheet.
# Solid inner mass (a smooth curved sheet behind the body) fills the gaps
# between the individual locks so the hair reads as one volume.
NBK = 30
def bksection(z, r, cy, wave, ph):
    pts = []
    for i in range(NBK):
        ang = math.radians(34 + 112 * i / (NBK - 1))
        k = 1.0 + wave * math.cos(6 * ang + ph)
        pts.append((r * k * math.cos(ang), cy + r * k * math.sin(ang)))
    return (z, pts)

BK = [(1.700, 0.058, 0.012, 0.02), (1.640, 0.076, 0.014, 0.03),
      (1.560, 0.090, 0.020, 0.04), (1.450, 0.100, 0.026, 0.045),
      (1.330, 0.104, 0.032, 0.045), (1.210, 0.102, 0.038, 0.040),
      (1.100, 0.096, 0.042, 0.034), (1.020, 0.086, 0.044, 0.026)]
parts.append(shell("hair_back", [bksection(*b, ph=k * 0.6) for k, b in enumerate(BK)],
                   0.0, HAIR_D, 0.60))

import math as _m
import math as _m
NR = 9
for i in range(NR):
    ang = _m.radians(40 + 100 * i / (NR - 1))
    ca, sa = _m.cos(ang), _m.sin(ang)
    z1 = 1.060 - 0.15 * abs(_m.sin(ang * 2.3)) + (0.09 if i % 2 else -0.04)
    w = 0.030 + 0.006 * _m.cos(ang - _m.pi / 2)
    sway = 0.016 * (1 if i % 2 else -1)
    # radii per height: hugs the skull at the top, widens at the shoulders,
    # then draws back in toward the tips
    prof_r = [(1.700, 0.050), (1.560, 0.078), (1.330, 0.092),
              (1.120, 0.086), (z1, 0.080)]
    pts = []
    for k, (z, r) in enumerate(prof_r):
        sw = sway * (1 if k % 2 == 0 else -1)
        # locks drift backwards as they fall, so the coat stays visible
        back = 0.010 + 0.052 * abs(ca) * (k / 4.0)
        pts.append((r * ca + sw * ca, back + r * sa, z))
    parts.append(strand(f"bk{i}", pts, w, w * 0.95, end=0.20))
    pts2 = [(x * 0.96, y * 1.10 + 0.008, z + 0.05) for x, y, z in pts]
    parts.append(strand(f"bk{i}b", pts2, w * 0.70, w * 0.66, end=0.30, col=HAIR_D))

# front locks over the shoulders, framing the chest
for sgn, tag in ((-1, "r"), (1, "l")):
    for k, (dx, z1, w) in enumerate([(0.000, 1.170, 0.030), (0.026, 1.240, 0.028),
                                     (0.048, 1.310, 0.026)]):
        pts = [(sgn * (0.048 + dx * 0.6), 0.024, 1.692),
               (sgn * (0.096 + dx), 0.052, 1.556),
               (sgn * (0.112 + dx * 1.2), 0.062, (1.556 + z1) / 2),
               (sgn * (0.100 + dx * 1.35), 0.050, z1)]
        parts.append(strand(f"side{tag}{k}", pts, w, w * 0.92, end=0.24))

# ahoge (the single cowlick springing from the crown)
parts.append(strand("ahoge", [(0.004, 0.010, 1.774), (0.016, -0.010, 1.812),
                              (-0.006, -0.030, 1.836), (-0.030, -0.036, 1.842)],
                    0.0125, 0.0075, end=0.04))
parts.append(strand("ahoge2", [(0.010, 0.020, 1.772), (0.030, 0.014, 1.800),
                               (0.026, -0.004, 1.818), (0.010, -0.010, 1.824)],
                    0.0090, 0.0055, end=0.05, col=HAIR_D))

# ---------------------------------------------------------------- horn crown
# Two faceted black horns per side, sweeping up-out-back from a dark base
# plate, with red gems and a gold band across the hairline.
def blade(name, sgn, base_z, dx, dz, tip_x, tip_z, w0, w1, t0=0.0125, t1=0.004):
    """A flattened, faceted horn blade (profile wider than it is thick)."""
    pts = [(sgn * dx, 0.026, base_z),
           (sgn * (dx + 0.010), 0.036, base_z + dz * 0.42),
           (sgn * (dx + 0.024), 0.030, base_z + dz * 0.76),
           (sgn * tip_x, 0.012, tip_z)]
    return (f"{name} = sweep({pl(prof(w0, t0, 8))}, {path(pts)}, scale_end={f(w1 / w0)})"
            f" | smooth(50) | mat(\"{name}\", color={HORN}, metallic=0.85, roughness=0.22)")

for sgn, tag in ((-1, "r"), (1, "l")):
    # big forward blade
    parts.append(blade(f"horn{tag}a", sgn, 1.736, 0.036, 0.156, 0.072, 1.902, 0.0300, 0.0042))
    # middle blade, leaning back
    parts.append(blade(f"horn{tag}b", sgn, 1.734, 0.062, 0.128, 0.114, 1.860, 0.0260, 0.0038))
    # small rear prong
    parts.append(blade(f"horn{tag}c", sgn, 1.722, 0.048, 0.070, 0.074, 1.792, 0.0150, 0.0030))
    # dark base plate hugging the skull
    parts.append(f"plate{tag} = sphere(1.0) | scale(0.030, 0.034, 0.022) | rot(0, 0, {f(sgn * 16)}) "
                 f"| move({f(sgn * 0.058)}, 0.014, 1.736) | smooth(50) "
                 f"| mat(\"plate{tag}\", color={HORN}, metallic=0.8, roughness=0.26)")
    # red gems
    parts.append(f"gem{tag}1 = sphere(1.0) | scale(0.0078, 0.0078, 0.0056) | move({f(sgn * 0.050)}, -0.010, 1.744) "
                 f"| mat(\"gem{tag}1\", color={GEM}, metallic=0.3, roughness=0.14)")
    parts.append(f"gem{tag}2 = sphere(1.0) | scale(0.0054, 0.0054, 0.0042) | move({f(sgn * 0.074)}, -0.002, 1.756) "
                 f"| mat(\"gem{tag}2\", color={GEM}, metallic=0.3, roughness=0.14)")

# gold band across the hairline (an open arc, ends buried in the hair)
band = ("loft([\n"
        "  (1.700, " + pl([(0.0855 * math.cos(math.radians(-84 + 168 * i / 30)),
                           0.0870 * math.sin(math.radians(-84 + 168 * i / 30)) - 0.004) for i in range(31)]) + "),\n"
        "  (1.714, " + pl([(0.0880 * math.cos(math.radians(-84 + 168 * i / 30)),
                           0.0895 * math.sin(math.radians(-84 + 168 * i / 30)) - 0.004) for i in range(31)]) + "),\n"
        "  (1.724, " + pl([(0.0855 * math.cos(math.radians(-84 + 168 * i / 30)),
                           0.0870 * math.sin(math.radians(-84 + 168 * i / 30)) - 0.004) for i in range(31)]) + ")\n"
        "], segs=31) | solidify(0.004) | smooth(120) "
        f"| mat(\"gold_band\", color={GOLD}, metallic=0.9, roughness=0.28)")
parts.append(band)

# red ribbon behind her left horn: knot, two loops, two cut tails
parts.append(f"rib_knot = box(0.020, 0.014, 0.016) | bevel(all, 0.005, segs=1) | rot(0, 0, -14) "
             f"| move(0.070, 0.040, 1.726) | mat(\"rib_knot\", color={RIBBON}, roughness=0.72)")
parts.append(f"rib_loopA = sphere(1.0) | scale(0.020, 0.008, 0.026) | rot(0, 0, 26) | rot(20, 0, 0) "
             f"| move(0.098, 0.044, 1.744) | smooth(160) | mat(\"rib_loopA\", color={RIBBON}, roughness=0.72)")
parts.append(f"rib_loopB = sphere(1.0) | scale(0.018, 0.007, 0.022) | rot(0, 0, -18) | rot(20, 0, 0) "
             f"| move(0.044, 0.048, 1.748) | smooth(160) | mat(\"rib_loopB\", color={RIBBON}, roughness=0.72)")
parts.append(strand("rib_tailA", [(0.092, 0.048, 1.720), (0.110, 0.062, 1.690),
                                 (0.104, 0.070, 1.662), (0.088, 0.068, 1.646)],
                    0.0115, 0.0035, end=0.25, col=RIBBON, rough=0.72))
parts.append(strand("rib_tailB", [(0.058, 0.050, 1.716), (0.070, 0.066, 1.684),
                                 (0.058, 0.072, 1.656), (0.040, 0.068, 1.640)],
                    0.0100, 0.0035, end=0.25, col=RIBBON, rough=0.72))

src = f"""# ============================================================
#  Lindverne Sunbringer — 02 · Hair, horn crown, gold band, ribbon
#  GENERATED by tools/gen_hair.py — edit the generator, not this.
#  Silver-white hair: pointed fringe, face-framing locks, huge wavy
#  back mass to mid-thigh, ahoge; faceted black dragon horns.
# ============================================================

HAIR = {HAIR}
HAIR_D = {HAIR_D}

""" + "\n".join(parts) + "\n"

with open(OUT, "w") as fh:
    fh.write(src)
print("wrote", OUT, len(parts), "parts")
