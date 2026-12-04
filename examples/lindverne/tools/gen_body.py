#!/usr/bin/env python3
"""
Generates src/03_body.forma — legs, boots, torso, knit sweater, belt,
plaid pleated skirt, camel coat, arms, hands, red scarf, bag, croissant.

Proportions come from the splash art, normalised to 1.79 m to the crown:
  sole 0.00 · ankle 0.10 · knee 0.47 · crotch 0.83 · hip 0.93
  waist 1.06 · bust 1.24 · shoulder 1.395 · chin 1.478 · crown 1.752
"""
import math, os

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "03_body.forma")

def f(v):
    s = f"{v:.5f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "", "-") else s

def pl(pts):
    return "[" + ", ".join(f"({f(x)}, {f(y)})" for x, y in pts) + "]"

def ell(n, rx, ry, cx=0.0, cy=0.0, ph=0.0):
    return [(cx + rx * math.cos(2 * math.pi * i / n + ph),
             cy + ry * math.sin(2 * math.pi * i / n + ph)) for i in range(n)]

def roll(n, rx, ry, folds, amp, ph, cx=0.0, cy=0.0):
    """Cross-section with `folds` ridges — ribs, pleats, knit texture."""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1.0 + amp * math.cos(folds * a + ph)
        out.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    return out

SKIN   = "(0.995, 0.885, 0.840)"
CREAM  = "(0.945, 0.925, 0.885)"
CREAM_D= "(0.905, 0.885, 0.845)"
CAMEL  = "(0.735, 0.610, 0.455)"
CAMEL_D= "(0.665, 0.540, 0.395)"
CAMEL_L= "(0.805, 0.685, 0.520)"
PLAID  = "(0.415, 0.310, 0.275)"
PLAID_D= "(0.285, 0.200, 0.175)"
PLAID_L= "(0.545, 0.440, 0.385)"
LEATH  = "(0.290, 0.222, 0.205)"
LEATH_D= "(0.215, 0.160, 0.150)"
FUR    = "(0.945, 0.930, 0.905)"
KNIT   = "(0.470, 0.410, 0.400)"
SILVER = "(0.760, 0.755, 0.760)"
RED    = "(0.690, 0.180, 0.205)"
RED_D  = "(0.605, 0.150, 0.180)"
GOLD   = "(0.860, 0.700, 0.320)"

P = []

def mat(name, col, rough=0.8, metal=0.0):
    return f"mat(\"{name}\", color={col}, roughness={f(rough)}, metallic={f(metal)})"

# ============================================================
#  LEGS
# ============================================================
def leg(tag, cx, cy0):
    secs = [
        (0.880, ell(24, 0.062, 0.058, cx, cy0)),
        (0.780, ell(24, 0.058, 0.056, cx, cy0 + 0.004)),
        (0.660, ell(24, 0.053, 0.052, cx, cy0 + 0.010)),
        (0.540, ell(24, 0.047, 0.047, cx, cy0 + 0.014)),
        (0.470, ell(24, 0.046, 0.046, cx, cy0 + 0.016)),
        (0.400, ell(24, 0.048, 0.049, cx, cy0 + 0.014)),
        (0.320, ell(24, 0.050, 0.052, cx, cy0 + 0.008)),
        (0.240, ell(24, 0.040, 0.042, cx, cy0 + 0.004)),
        (0.160, ell(24, 0.031, 0.033, cx, cy0 + 0.000)),
        (0.095, ell(24, 0.026, 0.029, cx, cy0 - 0.002)),
    ]
    body = "loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in secs) + "\n], segs=24)"
    return f"leg{tag} = {body} | smooth(175) | {mat('skin_leg_' + tag, SKIN, 0.55)}"

P.append(leg("r", -0.058, 0.004))
P.append(leg("l",  0.058, 0.004))

# ============================================================
#  BOOTS — slouchy dark leather, shearling band, knit cuff,
#  silver block heel + silver toe rim
# ============================================================
def boot(tag, cx, cy0):
    out = []
    shaft = [
        (0.360, roll(30, 0.049, 0.051, 7, 0.036, 0.0, cx, cy0 + 0.014)),
        (0.320, roll(30, 0.052, 0.054, 7, 0.042, 0.4, cx, cy0 + 0.012)),
        (0.280, roll(30, 0.053, 0.056, 7, 0.046, 0.8, cx, cy0 + 0.010)),
        (0.235, roll(30, 0.052, 0.055, 7, 0.042, 1.2, cx, cy0 + 0.008)),
        (0.190, roll(30, 0.049, 0.052, 7, 0.034, 1.6, cx, cy0 + 0.006)),
        (0.150, roll(30, 0.045, 0.048, 7, 0.028, 2.0, cx, cy0 + 0.004)),
        (0.110, roll(30, 0.040, 0.044, 7, 0.022, 2.4, cx, cy0)),
        (0.078, ell(30, 0.038, 0.044, cx, cy0 - 0.004)),
    ]
    out.append(f"boot{tag}_shaft = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in shaft)
               + f"\n], segs=30) | smooth(170) | {mat('boot_' + tag, LEATH, 0.62)}")
    # foot: toe box pushed forward (-y)
    foot = [
        (0.070, ell(26, 0.038, 0.046, cx, cy0 - 0.006)),
        (0.045, ell(26, 0.040, 0.060, cx, cy0 - 0.020)),
        (0.026, ell(26, 0.041, 0.070, cx, cy0 - 0.030)),
        (0.012, ell(26, 0.038, 0.066, cx, cy0 - 0.032)),
    ]
    out.append(f"boot{tag}_foot = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in foot)
               + f"\n], segs=26) | smooth(170) | {mat('bootfoot_' + tag, LEATH_D, 0.6)}")
    # sole
    sole = [
        (0.000, ell(26, 0.036, 0.064, cx, cy0 - 0.030)),
        (0.014, ell(26, 0.040, 0.068, cx, cy0 - 0.030)),
        (0.024, ell(26, 0.040, 0.068, cx, cy0 - 0.030)),
    ]
    out.append(f"boot{tag}_sole = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in sole)
               + f"\n], segs=26) | {mat('sole_' + tag, LEATH_D, 0.7)}")
    # silver block heel
    heel = [
        (0.000, ell(16, 0.026, 0.020, cx, cy0 + 0.020)),
        (0.028, ell(16, 0.028, 0.022, cx, cy0 + 0.020)),
        (0.048, ell(16, 0.030, 0.024, cx, cy0 + 0.018)),
    ]
    out.append(f"boot{tag}_heel = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in heel)
               + f"\n], segs=16) | {mat('heel_' + tag, SILVER, 0.3, 0.85)}")
    # silver toe rim
    out.append(f"boot{tag}_toe = torus(1.0, 0.0018) | scale(0.036, 0.062, 1.0) | "
               f"move({f(cx)}, {f(cy0 - 0.030)}, 0.016) | {mat('toe_' + tag, SILVER, 0.32, 0.85)}")
    # white shearling band
    fur = [
        (0.352, roll(30, 0.054, 0.056, 9, 0.055, 0.3, cx, cy0 + 0.014)),
        (0.382, roll(30, 0.058, 0.060, 9, 0.062, 0.7, cx, cy0 + 0.014)),
        (0.412, roll(30, 0.056, 0.058, 9, 0.058, 1.1, cx, cy0 + 0.014)),
    ]
    out.append(f"boot{tag}_fur = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in fur)
               + f"\n], segs=30) | smooth(150) | {mat('fur_' + tag, FUR, 0.95)}")
    # ribbed knit cuff folded over the boot top
    cuff = [
        (0.408, roll(28, 0.054, 0.056, 12, 0.060, 0.0, cx, cy0 + 0.014)),
        (0.445, roll(28, 0.056, 0.058, 12, 0.064, 0.5, cx, cy0 + 0.014)),
        (0.482, roll(28, 0.053, 0.055, 12, 0.058, 1.0, cx, cy0 + 0.014)),
    ]
    out.append(f"boot{tag}_cuff = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in cuff)
               + f"\n], segs=28) | smooth(150) | {mat('cuff_' + tag, KNIT, 0.95)}")
    return out

P += boot("r", -0.058, 0.004)
P += boot("l",  0.058, 0.004)

# ============================================================
#  TORSO (skin under the clothes)
# ============================================================
TORSO = [
    (0.860, 0.108, 0.074),
    (0.930, 0.112, 0.076),
    (0.990, 0.104, 0.072),
    (1.050, 0.090, 0.064),
    (1.100, 0.088, 0.063),
    (1.160, 0.094, 0.068),
    (1.220, 0.100, 0.074),
    (1.280, 0.104, 0.074),
    (1.330, 0.108, 0.070),
    (1.370, 0.108, 0.064),
    (1.400, 0.096, 0.058),
]
P.append("torso = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(ell(32, rx, ry))})" for z, rx, ry in TORSO)
         + f"\n], segs=32) | smooth(175) | {mat('skin_torso', SKIN, 0.55)}")

# ============================================================
#  CREAM RIBBED SWEATER
# ============================================================
SW = [
    (0.995, 0.096, 0.068),
    (1.030, 0.094, 0.067),
    (1.070, 0.092, 0.066),
    (1.110, 0.096, 0.070),
    (1.160, 0.102, 0.075),
    (1.210, 0.107, 0.080),
    (1.260, 0.110, 0.081),
    (1.310, 0.112, 0.078),
    (1.360, 0.108, 0.070),
    (1.400, 0.086, 0.058),
    (1.424, 0.062, 0.048),
]
P.append("sweater = loft([\n" + ",\n".join(
    f"  ({f(z)}, {pl(roll(40, rx, ry, 18, 0.020, k * 0.42))})" for k, (z, rx, ry) in enumerate(SW))
    + f"\n], segs=40) | smooth(160) | {mat('sweater', CREAM, 0.9)}")
# rolled neck
P.append(f"sweater_neck = torus(1.0, 0.0016) | scale(0.058, 0.046, 1.0) | move(0, 0.002, 1.426) "
         f"| {mat('sweater_neck', CREAM_D, 0.9)}")
# hem ribbing
P.append(f"sweater_hem = torus(1.0, 0.0018) | scale(0.096, 0.068, 1.0) | move(0, 0, 1.000) "
         f"| {mat('sweater_hem', CREAM_D, 0.9)}")

# ============================================================
#  PLAID PLEATED SKIRT  (waist 1.02 -> hem 0.735)
# ============================================================
SK = [
    (0.790, 0.136, 0.110),
    (0.812, 0.130, 0.105),
    (0.845, 0.122, 0.099),
    (0.885, 0.112, 0.091),
    (0.925, 0.103, 0.084),
    (0.965, 0.097, 0.079),
    (1.000, 0.094, 0.076),
    (1.022, 0.092, 0.074),
]
P.append("skirt = loft([\n" + ",\n".join(
    f"  ({f(z)}, {pl(roll(72, rx, ry, 16, 0.055, k * 0.5))})" for k, (z, rx, ry) in enumerate(SK))
    + f"\n], segs=72) | smooth(150) | {mat('skirt', PLAID, 0.86)}")
# darker under-layer peeking at the hem
P.append("skirt_under = loft([\n" + ",\n".join(
    f"  ({f(z)}, {pl(roll(64, rx * 1.012, ry * 1.012, 20, 0.030, k * 0.7))})"
    for k, (z, rx, ry) in enumerate([(0.768, 0.138, 0.112), (0.782, 0.137, 0.111), (0.796, 0.136, 0.110)]))
    + f"\n], segs=64) | smooth(150) | {mat('skirt_under', PLAID_D, 0.9)}")
# tartan bands (horizontal) — thin, so they read as a woven pattern
for k, (z, rx, ry) in enumerate([(0.818, 0.1285, 0.1040), (0.852, 0.1210, 0.0980),
                                 (0.888, 0.1115, 0.0908), (0.924, 0.1035, 0.0845),
                                 (0.960, 0.0985, 0.0800), (0.996, 0.0950, 0.0770)]):
    col = PLAID_D if k % 2 == 0 else PLAID_L
    P.append(f"tartan{k} = torus(1.0, 0.0014) | scale({f(rx)}, {f(ry)}, 1.0) | move(0, 0, {f(z)}) "
             f"| {mat('tartan' + str(k), col, 0.9)}")
# vertical tartan lines: thin strips that follow the skirt's taper
def vs(x, tag, col):
    secs = []
    for z, rx, ry in [(0.800, 0.1345, 0.1085), (0.850, 0.1215, 0.0985),
                      (0.906, 0.1085, 0.0885), (0.969, 0.0965, 0.0785), (1.020, 0.0925, 0.0745)]:
        secs.append((z, [(x * rx / 0.1345 + 0.0016 * math.cos(2 * math.pi * i / 8),
                          -ry * 0.985 + 0.0010 * math.sin(2 * math.pi * i / 8)) for i in range(8)]))
    return (f"vstripe{tag} = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in secs)
            + f"\n], segs=8) | smooth(150) | {mat('vstripe' + tag, col, 0.9)}")
for k, x in enumerate([-0.062, -0.020, 0.024, 0.066]):
    P.append(vs(x, str(k), PLAID_D if k % 2 == 0 else PLAID_L))

# belt: black leather + silver buckle
P.append(f"belt = torus(1.0, 0.0060) | scale(0.095, 0.077, 1.0) | move(0, 0, 1.016) "
         f"| {mat('belt', (0.115, 0.105, 0.105), 0.5)}")
P.append(f"buckle = box(0.026, 0.010, 0.018) | bevel(all, 0.003, segs=1) | move(0, -0.080, 1.016) "
         f"| {mat('buckle', SILVER, 0.28, 0.9)}")

# ============================================================
#  CAMEL COAT — open front, notched lapels, sleeves to the elbow
# ============================================================
CO = [
    (0.905, 0.124, 0.099),
    (0.940, 0.122, 0.097),
    (0.980, 0.118, 0.095),
    (1.040, 0.113, 0.091),
    (1.100, 0.110, 0.089),
    (1.160, 0.114, 0.091),
    (1.230, 0.120, 0.093),
    (1.300, 0.132, 0.092),
    (1.355, 0.138, 0.088),
    (1.398, 0.120, 0.076),
]
P.append("coat = loft([\n" + ",\n".join(
    f"  ({f(z)}, {pl(roll(44, rx, ry, 6, 0.022, k * 0.4))})" for k, (z, rx, ry) in enumerate(CO))
    + f"\n], segs=44) | cut(_coatcut) | smooth(160) | {mat('coat', CAMEL, 0.88)}")

# front plackets (rolled edges of the open coat)
def placket(x, tag):
    secs = []
    for z, rx, ry in [(0.850, 0.012, 0.012), (1.000, 0.013, 0.013),
                      (1.160, 0.013, 0.013), (1.300, 0.012, 0.012), (1.390, 0.010, 0.010)]:
        secs.append((z, ell(10, rx, ry, x, -0.090, 0.0)))
    return (f"placket{tag} = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in secs)
            + f"\n], segs=10) | smooth(160) | {mat('placket' + tag, CAMEL_L, 0.9)}")
P.append(placket(-0.052, "r"))
P.append(placket( 0.052, "l"))

# notched lapels folded back over the chest
def lapel(sgn, tag):
    secs = []
    for z, dx, rx, ry in [(1.110, 0.000, 0.016, 0.013), (1.200, 0.030, 0.019, 0.014),
                          (1.295, 0.052, 0.019, 0.013), (1.372, 0.058, 0.014, 0.010)]:
        secs.append((z, ell(12, rx, ry, sgn * (0.056 + dx), -0.086, 0.0)))
    return (f"lapel{tag} = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in secs)
            + f"\n], segs=12) | smooth(160) | {mat('lapel' + tag, CAMEL_L, 0.9)}")
P.append(lapel(-1, "r"))
P.append(lapel( 1, "l"))

# standing collar behind the neck
def collar_sec(z, rx, ry, cy):
    return (z, [(rx * math.cos(math.radians(16 + 148 * i / 25)),
                 cy + ry * math.sin(math.radians(16 + 148 * i / 25))) for i in range(26)])

_collar = [collar_sec(1.396, 0.070, 0.060, 0.012),
           collar_sec(1.428, 0.074, 0.064, 0.012),
           collar_sec(1.452, 0.068, 0.058, 0.012)]
P.append("coat_collar = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in _collar)
         + f"\n], segs=26) | smooth(160) | {mat('coat_collar', CAMEL_D, 0.88)}")

# ============================================================
#  ARMS + HANDS
# ============================================================
def limb(name, pts, r0, r1, col, rough=0.55, segs=14):
    path = "bezier([" + ", ".join(f"({f(x)}, {f(y)}, {f(z)})" for x, y, z in pts) + "], segs=18)"
    return (f"{name} = sweep({pl(ell(segs, r0, r0))}, {path}, scale_end={f(r1 / r0)})"
            f" | smooth(170) | {mat(name, col, rough)}")

# right arm raised, hand at the temple
P.append(limb("arm_r_upper", [(-0.128, 0.000, 1.372), (-0.156, -0.006, 1.336),
                              (-0.166, -0.010, 1.286), (-0.168, -0.014, 1.246)], 0.043, 0.033, SKIN))
P.append(limb("arm_r_fore", [(-0.168, -0.014, 1.248), (-0.166, -0.028, 1.320),
                             (-0.140, -0.050, 1.400), (-0.116, -0.058, 1.462)], 0.031, 0.023, SKIN))
P.append("hand_r = " + f"sphere(1.0) | scale(0.021, 0.017, 0.028) | rot(0, 0, 18) | "
         f"move(-0.112, -0.062, 1.486) | smooth(170) | {mat('hand_r', SKIN, 0.55)}")
for k, (dx, dz) in enumerate([(-0.010, 0.028), (-0.004, 0.030), (0.003, 0.027), (0.009, 0.022)]):
    P.append(limb(f"finger{k}_r", [(-0.112 + dx, -0.066, 1.500),
                                   (-0.110 + dx * 1.4, -0.066, 1.515),
                                   (-0.108 + dx * 1.8, -0.064, 1.530 + dz * 0.2)],
                  0.0062, 0.0048, SKIN))
P.append(limb("thumb_r", [(-0.100, -0.056, 1.478), (-0.094, -0.058, 1.492),
                          (-0.090, -0.060, 1.506)], 0.0068, 0.0050, SKIN))

# left arm down-forward, holding the paper bag at the waist
P.append(limb("arm_l_upper", [(0.128, 0.000, 1.372), (0.150, -0.004, 1.320),
                              (0.156, -0.008, 1.256), (0.150, -0.014, 1.206)], 0.043, 0.033, SKIN))
P.append(limb("arm_l_fore", [(0.150, -0.014, 1.208), (0.146, -0.038, 1.186),
                             (0.128, -0.076, 1.176), (0.104, -0.096, 1.180)], 0.031, 0.023, SKIN))
P.append("hand_l = " + f"sphere(1.0) | scale(0.022, 0.019, 0.024) | rot(0, 0, -12) | "
         f"move(0.094, -0.104, 1.182) | smooth(170) | {mat('hand_l', SKIN, 0.55)}")
for k, (dy, dz) in enumerate([(0.006, -0.004), (0.004, -0.011), (0.000, -0.014)]):
    P.append(limb(f"finger{k}_l", [(0.086 - k * 0.004, -0.112 + dy, 1.180),
                                   (0.082 - k * 0.004, -0.126 + dy, 1.176),
                                   (0.080 - k * 0.004, -0.136 + dy, 1.170)], 0.0058, 0.0044, SKIN))

# coat sleeves, pushed up just below the elbow
def sleeve(tag, cx, cz, path, r0, r1):
    p = "bezier([" + ", ".join(f"({f(x)}, {f(y)}, {f(z)})" for x, y, z in path) + "], segs=16)"
    return (f"sleeve{tag} = sweep({pl(ell(20, r0, r0))}, {p}, scale_end={f(r1 / r0)})"
            f" | smooth(160) | {mat('sleeve' + tag, CAMEL, 0.9)}")

P.append(sleeve("_r", -0.14, 1.30, [(-0.100, 0.002, 1.392), (-0.146, -0.004, 1.340),
                                    (-0.162, -0.010, 1.292), (-0.166, -0.016, 1.252)], 0.046, 0.036))
P.append(sleeve("_l", 0.14, 1.30, [(0.100, 0.002, 1.392), (0.142, -0.004, 1.336),
                                    (0.152, -0.010, 1.272), (0.150, -0.016, 1.216)], 0.046, 0.036))
# folded sleeve cuffs
for tag, cx, cy, cz in [("_r", -0.166, -0.016, 1.258), ("_l", 0.152, -0.016, 1.222)]:
    P.append(f"sleevecuff{tag} = loft([\n  ({f(cz - 0.014)}, {pl(ell(22, 0.040, 0.040, cx, cy))}),\n"
             f"  ({f(cz)}, {pl(ell(22, 0.044, 0.044, cx, cy))}),\n"
             f"  ({f(cz + 0.012)}, {pl(ell(22, 0.039, 0.039, cx, cy))})\n"
             f"], segs=22) | smooth(160) | {mat('sleevecuff' + tag, CAMEL_D, 0.9)}")

# ============================================================
#  RED KNIT SCARF — wrap + big bow + hanging tails
# ============================================================
SC = [(1.368, 0.056, 0.048), (1.392, 0.062, 0.053), (1.416, 0.064, 0.055),
      (1.440, 0.060, 0.051), (1.462, 0.052, 0.044)]
P.append("scarf = loft([\n" + ",\n".join(
    f"  ({f(z)}, {pl(roll(36, rx, ry, 14, 0.030, k * 0.5, 0.0, 0.004))})" for k, (z, rx, ry) in enumerate(SC))
    + f"\n], segs=36) | smooth(155) | {mat('scarf', RED, 0.9)}")
P.append(f"scarf_knot = sphere(1.0) | scale(0.020, 0.018, 0.017) | move(0, -0.062, 1.400) "
         f"| smooth(160) | {mat('scarf_knot', RED_D, 0.9)}")
P.append(f"scarf_bow_l = sphere(1.0) | scale(0.026, 0.014, 0.018) | rot(0, 24, 0) | rot(0, 0, -18) "
         f"| move(-0.036, -0.054, 1.406) | smooth(160) | {mat('scarf_bow_l', RED, 0.9)}")
P.append(f"scarf_bow_r = sphere(1.0) | scale(0.026, 0.014, 0.018) | rot(0, -24, 0) | rot(0, 0, 18) "
         f"| move( 0.036, -0.054, 1.406) | smooth(160) | {mat('scarf_bow_r', RED, 0.9)}")
# tails: two wide knitted strips hanging down the front
for tag, x0, z1 in [("l", 0.052, 1.180), ("r", -0.046, 1.130)]:
    body = []
    for z, dx, w in [(1.388, 0.0, 0.019), (1.310, 0.004, 0.021), (1.230, 0.008, 0.019), (z1, 0.012, 0.016)]:
        body.append((z, [(dx * (1.360 - z) * 0.8 + x0 + w * math.cos(2 * math.pi * i / 10),
                         -0.088 + 0.008 * math.sin(2 * math.pi * i / 10)) for i in range(10)]))
    P.append(f"scarf_tail_{tag} = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in body)
             + f"\n], segs=10) | smooth(160) | {mat('scarf_tail_' + tag, RED_D if tag == 'r' else RED, 0.9)}")

# thin gold necklace + small cross pendant
P.append(f"necklace = torus(1.0, 0.0013) | scale(0.048, 0.040, 1.0) | rot(12, 0, 0) | "
         f"move(0, -0.052, 1.352) | {mat('necklace', GOLD, 0.3, 0.9)}")
P.append(f"pendant = box(0.010, 0.003, 0.014) | move(0, -0.080, 1.316) | {mat('pendant', GOLD, 0.3, 0.9)}")

# ============================================================
#  SHOULDER BAG (dark leather, gold clasp) on her right
# ============================================================
P.append(f"bag = box(0.090, 0.042, 0.076) | bevel(all, 0.014, segs=1) | move(-0.148, -0.004, 1.052) "
         f"| {mat('bag', (0.335, 0.245, 0.215), 0.55)}")
P.append(f"bag_flap = box(0.092, 0.028, 0.040) | bevel(all, 0.008, segs=1) | move(-0.148, -0.020, 1.082) "
         f"| {mat('bag_flap', (0.275, 0.195, 0.170), 0.55)}")
P.append(f"bag_clasp = box(0.012, 0.009, 0.010) | bevel(all, 0.002, segs=1) | move(-0.148, -0.036, 1.066) "
         f"| {mat('bag_clasp', GOLD, 0.25, 0.9)}")
P.append("bag_strap = sweep(" + pl(ell(8, 0.0040, 0.0040)) +
         ", bezier([(-0.148, -0.002, 1.088), (-0.150, 0.018, 1.180), (-0.120, 0.010, 1.320), (-0.070, 0.004, 1.400)], segs=18)"
         f", scale_end=1.0) | smooth(160) | {mat('bag_strap', (0.310, 0.220, 0.195), 0.55)}")

# ============================================================
#  PAPER PASTRY BAG + CROISSANT in her left hand
# ============================================================
_pb = []
for k, z in enumerate([1.086, 1.110, 1.150, 1.186, 1.206]):
    rx = 0.042 * (1.0 - k * 0.08)
    _pb.append((z, ell(12, rx, 0.030, 0.086, -0.116)))
P.append("paper_bag = loft([\n" + ",\n".join(f"  ({f(z)}, {pl(pt)})" for z, pt in _pb)
         + f"\n], segs=12) | smooth(150) | {mat('paper_bag', (0.975, 0.968, 0.945), 0.92)}")
P.append("croissant = arc_tube(center=(0.092, -0.108, 1.214), rx=0.036, rz=0.022, start=-10, end=190, r=0.013) "
         f"| smooth(150) | {mat('croissant', (0.800, 0.545, 0.235), 0.7)}")

# ============================================================
src = """# ============================================================
#  Lindverne Sunbringer — 03 · Body, clothes, props
#  GENERATED by tools/gen_body.py — edit the generator, not this.
#  Landmarks (m): sole 0.00 · ankle 0.10 · knee 0.47 · crotch 0.83
#  hip 0.93 · waist 1.06 · bust 1.24 · shoulder 1.395 · chin 1.478
# ============================================================

""" + """# cutter for the open coat front (declared first: helpers before use)
_coatcut = box(0.125, 0.40, 0.90) | move(0, -0.185, 1.100)

""" + "\n".join(p for p in P if not p.startswith("_coatcut =")) + "\n"

with open(OUT, "w") as fh:
    fh.write(src)
print("wrote", OUT, len(P), "parts")
