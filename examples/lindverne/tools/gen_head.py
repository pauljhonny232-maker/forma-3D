#!/usr/bin/env python3
"""
Generates src/01_head.forma — Lindverne's head.

Rationale: Forma's DSL has no conditionals/loops-with-state, but it does
evaluate numeric literals happily. So all the organic face geometry is
computed here in Python (real measurements from the splash art) and
emitted as explicit point lists.

Face construction follows how real anime models are built:
  * skull = loft with a FLATTENED front plane (cheeks sit back),
  * eyes = flat almond prisms (extrude2d) laid on that plane,
    layered white -> iris -> pupil -> glints,
  * lash line = a tapered extruded band with an outer flick,
  * all decals are flat, never spheres.
"""
import math, os

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "01_head.forma")

# ---------------------------------------------------------------- helpers
def f(v):
    s = f"{v:.5f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "", "-") else s

def pts(lst):
    return "[" + ", ".join(f"({f(x)}, {f(y)})" for x, y in lst) + "]"

def rot2(p, a, cx=0.0, cy=0.0):
    x, y = p[0] - cx, p[1] - cy
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return (cx + x * c - y * s, cy + x * s + y * c)

# ---------------------------------------------------------------- face profile
#  chin 1.482 · mouth 1.522 · eye line 1.596 · brow 1.626 · crown 1.766
#  cheek width 0.152 (rx 0.076) · jaw 0.062 at 1.530 · chin 0.020
RINGS = [
    # (z, rx, ry, cy, front_flat)  front_flat 1 = flat mask plane
    (1.4780, 0.0190, 0.0210, -0.0050, 0.55),
    (1.4890, 0.0320, 0.0345, -0.0040, 0.72),
    (1.5020, 0.0440, 0.0462, -0.0030, 0.84),
    (1.5170, 0.0538, 0.0556, -0.0022, 0.92),
    (1.5330, 0.0606, 0.0618, -0.0014, 0.97),
    (1.5500, 0.0662, 0.0664, -0.0006, 1.00),
    (1.5680, 0.0692, 0.0695,  0.0000, 1.00),
    (1.5860, 0.0708, 0.0716,  0.0006, 1.00),
    (1.6040, 0.0714, 0.0728,  0.0012, 1.00),
    (1.6240, 0.0712, 0.0736,  0.0016, 1.00),
    (1.6460, 0.0700, 0.0742,  0.0020, 0.98),
    (1.6700, 0.0672, 0.0744,  0.0024, 0.90),
    (1.6920, 0.0620, 0.0730,  0.0028, 0.78),
    (1.7100, 0.0530, 0.0688,  0.0032, 0.62),
    (1.7220, 0.0400, 0.0600,  0.0036, 0.46),
    (1.7300, 0.0225, 0.0450,  0.0040, 0.32),
]
SEG = 48
PLATE_HALF = 0.047   # half-width of the flat facial plane

def ring(rx, ry, cy, flat, n=SEG):
    """Front half is a flat 'mask' plate (superellipse, exponent 10) so
    flat eye decals sit properly; the edges round back into the skull."""
    out = []
    for i in range(n):
        th = 2 * math.pi * i / n
        x = rx * math.cos(th)
        s = math.sin(th)
        if s >= 0:
            y = cy + ry * s
        else:
            u = min(1.0, abs(x) / rx)
            # flat front: stays at full depth out to |x| ~ 0.75 rx
            y_front = cy - ry * (1.0 - u ** 12.0) ** (1.0 / 12.0)
            y_ell = cy + ry * s
            y = y_front * flat + y_ell * (1.0 - flat)
        out.append((x, y))
    return out

head_secs = []
for z, rx, ry, cy, flat in RINGS:
    head_secs.append(f"  ({f(z)}, {pts(ring(rx, ry, cy, flat))})")
HEAD = "loft([\n" + ",\n".join(head_secs) + "\n], segs=%d)" % SEG

# ---------------------------------------------------------------- 2D decals
FACE_Y = RINGS[8][3] - RINGS[8][2]          # flat plate front

def decal(poly, depth, name, col, rough, lift, extra=""):
    """Flat polygon in the (x,z) face plane. rot(-90) turns the extrusion
    (+z) into +y, so the slab spans [y0, y0+depth]; we push it forward of
    the mask plate by `lift` so every layer stacks in front of the last."""
    p = [(x, z) for x, z in poly]
    y0 = FACE_Y - lift - depth
    return (f"{name} = extrude2d({pts(p)}, 0.0, {f(depth)}) | rot(90, 0, 0) "
            f"| move(0, {f(y0)}, 0) | mat(\"{name}\", color={col}, roughness={f(rough)}){extra}")

def almond(cx, cz, w, h_up, h_dn, tilt, n=34, p_up=0.72, p_dn=1.55):
    """Almond eye outline: sharp inner/outer corners, round lid."""
    top, bot = [], []
    for i in range(n + 1):
        s = i / n
        x = -w + 2 * w * s
        k = math.sqrt(max(0.0, 1 - (x / w) ** 2))
        top.append((x, h_up * (k ** p_up)))
        d = math.sqrt(max(0.0, 1 - (x / w) ** 2))
        bot.append((x, -h_dn * (d ** p_dn)))
    poly = top + bot[::-1][1:-1]
    poly = [rot2(p, tilt) for p in poly]
    return [(cx + p[0], cz + p[1]) for p in poly]

def arc_band(cx, cz, w, h, tilt, t_in, t_out, p=0.72, n=26, grow=0.0):
    """Tapered band hugging the upper lid — used for the lash line."""
    outer, inner = [], []
    for i in range(n + 1):
        s = i / n
        x = -w + 2 * w * s
        k = math.sqrt(max(0.0, 1 - (x / w) ** 2))
        y = h * (k ** p)
        thick = t_in + (t_out - t_in) * math.sin(math.pi * min(1.0, max(0.0, s)) ** 0.8)
        outer.append((x, y + thick))
        inner.append((x, y - thick * 0.18))
    poly = outer + inner[::-1]
    poly = [rot2(q, tilt) for q in poly]
    return [(cx + q[0], cz + q[1]) for q in poly]

def ellipse(cx, cz, rx, rz, n=30, tilt=0.0):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        p = (rx * math.cos(a), rz * math.sin(a))
        p = rot2(p, tilt)
        out.append((cx + p[0], cz + p[1]))
    return out

EX, EZ = 0.0372, 1.5520        # eye centres (measured IPD 0.0745)
SEG_COL = (0.0, 0.0, 0.0)

parts = []

# --- layer stack: every slab is 0.002 thick, ordering is by `lift`
D = 0.002
L_W, L_IR, L_GLOW, L_PUP, L_GLINT, L_LASH = 0.0006, 0.0012, 0.0016, 0.0020, 0.0024, 0.0009

parts.append(decal(almond(-EX, EZ, 0.0256, 0.0176, 0.0150, 22), D,
                   "eye_w_r", "(1.0, 0.995, 0.99)", 0.13, L_W))
parts.append(decal(almond(EX, EZ, 0.0256, 0.0176, 0.0150, -22), D,
                   "eye_w_l", "(1.0, 0.995, 0.99)", 0.13, L_W))

# iris: tall oval, slightly toward the inner corner
parts.append(decal(ellipse(-EX - 0.0014, EZ + 0.0004, 0.0140, 0.0150, 30, 22), D,
                   "iris_gold", "(0.98, 0.73, 0.09)", 0.10, L_IR))
parts.append(decal(ellipse(EX - 0.0014, EZ + 0.0004, 0.0140, 0.0150, 30, -22), D,
                   "iris_blue", "(0.38, 0.60, 0.86)", 0.10, L_IR))
# lighter glow at the bottom of the iris (anime "glass eye" look)
parts.append(decal(ellipse(-EX - 0.0014, EZ - 0.0082, 0.0112, 0.0064, 24, 22), D,
                   "iris_glow_r", "(1.0, 0.88, 0.42)", 0.25, L_GLOW))
parts.append(decal(ellipse(EX - 0.0014, EZ - 0.0082, 0.0112, 0.0064, 24, -22), D,
                   "iris_glow_l", "(0.70, 0.83, 0.97)", 0.25, L_GLOW))
# pupil
parts.append(decal(ellipse(-EX - 0.0010, EZ + 0.0018, 0.0054, 0.0072, 22, 22), D,
                   "pupil_r", "(0.09, 0.075, 0.105)", 0.20, L_PUP))
parts.append(decal(ellipse(EX - 0.0010, EZ + 0.0018, 0.0054, 0.0072, 22, -22), D,
                   "pupil_l", "(0.09, 0.075, 0.105)", 0.20, L_PUP))
# highlights: one big upper-left + one small lower-right per eye
parts.append(decal(ellipse(-EX - 0.0082, EZ + 0.0068, 0.0044, 0.0044, 18, 22), D,
                   "glint_r1", "(1.0, 1.0, 1.0)", 0.04, L_GLINT))
parts.append(decal(ellipse(EX - 0.0082, EZ + 0.0068, 0.0044, 0.0044, 18, -22), D,
                   "glint_l1", "(1.0, 1.0, 1.0)", 0.04, L_GLINT))
parts.append(decal(ellipse(-EX + 0.0072, EZ - 0.0064, 0.0023, 0.0023, 14, 22), D,
                   "glint_r2", "(1.0, 1.0, 1.0)", 0.04, L_GLINT))
parts.append(decal(ellipse(EX + 0.0072, EZ - 0.0064, 0.0023, 0.0023, 14, -22), D,
                   "glint_l2", "(1.0, 1.0, 1.0)", 0.04, L_GLINT))

# --- upper lash line
# --- eye whites
parts.append(decal(almond(-EX, EZ, 0.0264, 0.0226, 0.0196, 24), 0.0042,
                   "eye_w_r", "(1.0, 0.995, 0.99)", 0.13, 0.0004))
parts.append(decal(almond(EX, EZ, 0.0264, 0.0226, 0.0196, -24), 0.0042,
                   "eye_w_l", "(1.0, 0.995, 0.99)", 0.13, 0.0004))

# --- irises (tall ovals clipped by the lid in the art) + halo + pupil
parts.append(decal(ellipse(-EX - 0.0010, EZ + 0.0008, 0.0152, 0.0186, 30, 24), 0.0046,
                   "iris_gold", "(0.98, 0.73, 0.09)", 0.10, 0.0008))
parts.append(decal(ellipse(EX - 0.0010, EZ + 0.0008, 0.0152, 0.0186, 30, -24), 0.0046,
                   "iris_blue", "(0.38, 0.60, 0.86)", 0.10, 0.0008))
parts.append(decal(ellipse(-EX - 0.0010, EZ - 0.0130, 0.0140, 0.0072, 24, 24), 0.0048,
                   "iris_glow_r", "(1.0, 0.88, 0.35)", 0.25, 0.0032))
parts.append(decal(ellipse(EX - 0.0010, EZ - 0.0130, 0.0132, 0.0068, 24, -24), 0.0048,
                   "iris_glow_l", "(0.66, 0.80, 0.96)", 0.25, 0.0032))
parts.append(decal(ellipse(-EX - 0.0010, EZ + 0.0012, 0.0058, 0.0086, 22, 24), 0.0052,
                   "pupil_r", "(0.09, 0.075, 0.105)", 0.20, 0.0016))
parts.append(decal(ellipse(EX - 0.0010, EZ + 0.0012, 0.0058, 0.0086, 22, -24), 0.0052,
                   "pupil_l", "(0.09, 0.075, 0.105)", 0.20, 0.0016))

# --- highlights (big upper-left, small lower-right) as tiny discs
parts.append(decal(ellipse(-EX - 0.0088, EZ + 0.0092, 0.0052, 0.0060, 18, 24), 0.0056,
                   "glint_r1", "(1.0, 1.0, 1.0)", 0.04, 0.0020))
parts.append(decal(ellipse(EX - 0.0088, EZ + 0.0092, 0.0052, 0.0060, 18, -24), 0.0056,
                   "glint_l1", "(1.0, 1.0, 1.0)", 0.04, 0.0020))
parts.append(decal(ellipse(-EX + 0.0075, EZ - 0.0075, 0.0028, 0.0030, 14, 24), 0.0056,
                   "glint_r2", "(1.0, 1.0, 1.0)", 0.04, 0.0020))
parts.append(decal(ellipse(EX + 0.0075, EZ - 0.0075, 0.0028, 0.0030, 14, -24), 0.0056,
                   "glint_l2", "(1.0, 1.0, 1.0)", 0.04, 0.0020))

# --- upper lash line, thick with an outward flick
def lash(cx, sgn):
    """Simple non-self-intersecting band: lid curve, then the same curve
    raised by a thickness that peaks toward the outer corner."""
    n, w, h = 30, 0.0242, 0.0170
    top, bot = [], []
    for i in range(n + 1):
        t = i / n
        x = -w + 2 * w * t
        k = math.sqrt(max(0.0, 1 - (x / w) ** 2))
        y = h * (k ** 0.72)
        thick = 0.0020 + 0.0062 * (t ** 0.6)
        top.append((x, y + thick))
        bot.append((x, y - 0.0018))
    poly = top + bot[::-1]
    if sgn < 0:
        poly = [(-q[0], q[1]) for q in poly]
    return [(cx + q[0], EZ + q[1]) for q in poly]

def flickpoly(cx, sgn):
    """The little upward wing at the outer corner."""
    w, h = 0.0242, 0.0170
    poly = [(w - 0.0020, h * 0.62), (w + 0.0092, h * 0.55),
            (w + 0.0118, h * 0.30), (w + 0.0026, h * 0.30)]
    if sgn < 0:
        poly = [(-q[0], q[1]) for q in poly]
    return [(cx + q[0], EZ + q[1]) for q in poly]

parts.append(decal(lash(-EX, -1), D, "lash_r", "(0.095, 0.080, 0.105)", 0.30, L_LASH))
parts.append(decal(flickpoly(-EX, -1), D, "flick_r", "(0.095, 0.080, 0.105)", 0.30, L_LASH))
parts.append(decal(lash(EX, 1), D, "lash_l", "(0.095, 0.080, 0.105)", 0.30, L_LASH))
parts.append(decal(flickpoly(EX, 1), D, "flick_l", "(0.095, 0.080, 0.105)", 0.30, L_LASH))

# --- lower lid line (thin, broken)
def lower_lid(cx, sgn):
    n, w, h = 22, 0.0206, 0.0146
    outer, inner = [], []
    for i in range(n + 1):
        s = i / n
        x = -w + 2 * w * s
        k = math.sqrt(max(0.0, 1 - (x / w) ** 2))
        y = -h * (k ** 1.5)
        thick = 0.0010 + 0.0018 * math.sin(math.pi * s) ** 1.2
        outer.append((x, y - thick))
        inner.append((x, y + thick * 0.4))
    poly = outer + inner[::-1]
    if sgn < 0:
        poly = [rot2(q, 180) for q in poly]
    return [(cx + q[0], EZ + q[1]) for q in poly]

parts.append(decal(lower_lid(-EX, -1), 0.0026, "lid_r", "(0.70, 0.52, 0.50)", 0.5, 0.0016))
parts.append(decal(lower_lid(EX, 1), 0.0026, "lid_l", "(0.70, 0.52, 0.50)", 0.5, 0.0016))

# --- eyebrows: soft arcs tucked under the fringe
def brow(cx, sgn):
    n, w, h = 20, 0.0170, 0.0030
    outer, inner = [], []
    for i in range(n + 1):
        s = i / n
        x = -w + 2 * w * s
        k = math.sqrt(max(0.0, 1 - (x / w) ** 2))
        y = h * (k ** 0.9)
        t = 0.0022 * math.sin(math.pi * (0.15 + 0.85 * s)) ** 0.7
        outer.append((x, y + t))
        inner.append((x, y - t))
    poly = outer + inner[::-1]
    if sgn < 0:
        poly = [rot2(q, 180) for q in poly]
    return [(cx + q[0], EZ + 0.0244 + q[1]) for q in poly]

parts.append(decal(brow(-EX, -1), D, "brow_r", "(0.74, 0.765, 0.85)", 0.6, 0.0010))
parts.append(decal(brow(EX, 1), D, "brow_l", "(0.74, 0.765, 0.85)", 0.6, 0.0010))

# --- mouth: open grin (dark interior) + teeth + tongue + fang
MOUTH_Z = 1.5055
mouth_poly = almond(0.0, MOUTH_Z, 0.0098, 0.0068, 0.0082, 0, 26, 0.85, 1.05)
parts.append(decal(mouth_poly, D, "mouth", "(0.50, 0.20, 0.24)", 0.42, 0.0008))
parts.append(decal(almond(0.0, MOUTH_Z + 0.0042, 0.0088, 0.0030, 0.0022, 0, 20, 0.9, 0.9), 0.0032,
                   "teeth", "(0.99, 0.98, 0.96)", 0.30, 0.0028))
parts.append(decal(ellipse(0.0, MOUTH_Z - 0.0042, 0.0060, 0.0034, 20), 0.0032,
                   "tongue", "(0.90, 0.45, 0.47)", 0.45, 0.0028))
parts.append("fang = cone(0.0021, 0.0001, 0.0048) | rot(180, 0, 0) | move(-0.0054, "
             + f(0.0032) + ", " + f(MOUTH_Z + 0.0048)
             + ") | mat(\"fang\", color=(1.0, 0.99, 0.96), roughness=0.28)")

# --- nose: tiny soft shadow
parts.append(decal(ellipse(0.0, 1.5390, 0.0054, 0.0032, 18), D,
                   "nose", "(0.955, 0.820, 0.780)", 0.55, 0.0007))

# --- blush: soft horizontal dashes on the cheeks
for sgn, nm in ((-1, "blush_r"), (1, "blush_l")):
    parts.append(decal(ellipse(sgn * 0.0478, 1.5350, 0.0136, 0.0056, 22), 0.0022,
                       nm, "(0.995, 0.735, 0.720)", 0.75, 0.0012))

# --- ears
parts.append("ear_r = sphere(1.0) | scale(0.0078, 0.0125, 0.0182) | move(-0.0700, 0.0035, 1.5420) "
             "| smooth(180) | mat(\"ear_r\", color=SKIN, roughness=0.5)")
parts.append("ear_l = sphere(1.0) | scale(0.0078, 0.0125, 0.0182) | move( 0.0700, 0.0035, 1.5420) "
             "| smooth(180) | mat(\"ear_l\", color=SKIN, roughness=0.5)")
parts.append("earring_r = sphere(1.0) | scale(0.0056, 0.0056, 0.0094) | move(-0.0735, -0.0040, 1.5080) "
             "| smooth(180) | mat(\"earring_r\", color=(0.80, 0.13, 0.20), metallic=0.25, roughness=0.22)")
parts.append("earring_l = sphere(1.0) | scale(0.0056, 0.0056, 0.0094) | move( 0.0735, -0.0040, 1.5080) "
             "| smooth(180) | mat(\"earring_l\", color=(0.80, 0.13, 0.20), metallic=0.25, roughness=0.22)")

# ---------------------------------------------------------------- emit
SKIN = "(0.995, 0.885, 0.840)"
neck = ("loft([\n"
        "  (1.352, " + pts([(0.0332 * math.cos(2 * math.pi * i / 24) + 0.0015,
                            0.0330 * math.sin(2 * math.pi * i / 24) + 0.0030) for i in range(24)]) + "),\n"
        "  (1.402, " + pts([(0.0306 * math.cos(2 * math.pi * i / 24),
                            0.0304 * math.sin(2 * math.pi * i / 24) + 0.0025) for i in range(24)]) + "),\n"
        "  (1.4780, " + pts([(0.0330 * math.cos(2 * math.pi * i / 24),
                            0.0334 * math.sin(2 * math.pi * i / 24) + 0.0020) for i in range(24)]) + ")\n"
        "], segs=24) | smooth(180) | mat(\"skin_neck\", color=(0.972, 0.850, 0.810), roughness=0.52)")

src = f"""# ============================================================
#  Lindverne Sunbringer — 01 · Head & face
#  GENERATED by tools/gen_head.py — edit the generator, not this.
#  Measured from the official splash art (1.79 m to crown):
#    chin 1.482 · mouth 1.5225 · eye line 1.596 · brow 1.626
#    crown 1.766 · cheek width 0.157 · IPD 0.0776 · eye 0.053 x 0.042
# ============================================================

SKIN = {SKIN}

head = {HEAD} | smooth(180) | mat("skin", color=SKIN, roughness=0.50)

neck = {neck}

""" + "\n".join(parts) + "\n"

with open(OUT, "w") as fh:
    fh.write(src)
print("wrote", OUT, FACE_Y)
