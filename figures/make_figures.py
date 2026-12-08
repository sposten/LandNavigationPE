"""Generate every SVG figure for The "Pro Enough" Guide to Land Navigation.

Run from the repo root:
    uv run --no-project --with numpy --with matplotlib python figures/make_figures.py

Pass --png to also write PNG previews (for checking layout only).
The fictional Larch Creek map and every number the guide quotes from it
(coordinates, bearings, distances, elevations) come from the terrain
function below, so the answers in Appendix D can be regenerated with
    python figures/make_figures.py --numbers
"""
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle, Wedge, Ellipse

OUT = Path(__file__).resolve().parent
BLUE, RED, GREEN, INK, GREY = "#2563eb", "#dc2626", "#16a34a", "#0f172a", "#94a3b8"
BROWN = "#a16207"
LIGHT_BROWN = "#d6b27a"
WATER = "#bfdbfe"
PNG = "--png" in sys.argv
PREVIEW = Path("/private/tmp/claude-501/s/285278346257/scratchpad/preview")

plt.rcParams.update({
    "svg.fonttype": "none",
    "font.size": 11,
    "font.family": "DejaVu Sans",
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "text.color": INK,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.bbox": "tight",
})


def save(fig, name):
    path = OUT / f"{name}.svg"
    fig.savefig(path)
    if PNG:
        fig.savefig(PREVIEW / f"{name}.png", dpi=80)
    plt.close(fig)
    svg = path.read_text().replace("font-family: 'DejaVu Sans'",
                                   "font-family: Helvetica, Arial, 'DejaVu Sans', sans-serif")
    path.write_text(svg)
    print("wrote", name)


# ---------------------------------------------------------------------------
# The fictional Larch Creek map area
# Local coordinates u, v in km; UTM easting = 497000 + 1000 u,
# northing = 5080000 + 1000 v. Elevations in feet. Zone 12T (fictional place).
# ---------------------------------------------------------------------------
E0, N0 = 497000, 5080000
W_KM, H_KM = 6.0, 5.5


def _gauss(u, v, cu, cv, su, sv, rot=0.0):
    c, s = math.cos(rot), math.sin(rot)
    du, dv = u - cu, v - cv
    a = (c * du + s * dv) / su
    b = (-s * du + c * dv) / sv
    return np.exp(-(a * a + b * b) / 2)


def creek_v(u):
    """Northing (km) of Larch Creek's centerline at easting u (km)."""
    return 2.55 - 0.28 * u + 0.12 * np.sin(1.3 * u)


def _seg(u, v, a, b, w):
    """Gaussian groove/bump profile around the segment a-b (km), width w."""
    (ax_, ay), (bx, by) = a, b
    dx, dy = bx - ax_, by - ay
    t = np.clip(((u - ax_) * dx + (v - ay) * dy) / (dx * dx + dy * dy), 0, 1)
    px, py = ax_ + t * dx, ay + t * dy
    r2 = (u - px) ** 2 + (v - py) ** 2
    return np.exp(-r2 / (2 * w * w))


LAKE_EL = 5770.0   # Bluebell Lake surface (ft)


def crest_v(u):
    return 3.85 - 0.03 * (u - 3)


def terrain(u, v):
    u = np.asarray(u, float)
    v = np.asarray(v, float)
    cv = creek_v(u)
    d = v - cv
    z = 5150 + 110 * (6 - u)                  # valley falls to the east
    z = z + 280 * np.clip(-d, 0, None)        # south valley wall
    H = 1050
    vc = crest_v(u)
    t = np.clip(d / (vc - cv), 0, 1) ** 1.25
    north = np.exp(-((v - vc) / 0.75) ** 2) * 0.55 + 0.45
    z = z + H * np.where(v < vc, t, north)
    # Point summit east of the saddle, Elk Knob west of it
    z = z + 650 * _gauss(u, v, 3.55, 3.80, 0.55, 0.42)
    z = z + 380 * _gauss(u, v, 1.15, 3.70, 0.42, 0.38)
    # the saddle dip
    z = z - 120 * _gauss(u, v, 2.25, 3.85, 0.30, 0.45)
    # Bluebell basin north of the ridge (lake sits in it)
    z = z - 380 * _gauss(u, v, 1.98, 4.55, 0.50, 0.32)
    # outlet stream valley: from the lake east to the map edge
    z = z - 150 * _seg(u, v, (2.2, 4.58), (6.2, 4.95), 0.12)
    # Saddle Draw: from below the saddle SSE down to the trail junction
    z = z - 130 * _seg(u, v, (2.32, 3.55), (2.80, 1.95), 0.10)
    # The wrong draw: from below the saddle SW toward the cliffs
    z = z - 120 * _seg(u, v, (2.12, 3.50), (1.40, 2.55), 0.10)
    # Larch Butte south of the creek
    z = z + 300 * _gauss(u, v, 4.30, 0.55, 0.50, 0.40)
    # carve the outlet stream so it runs steadily downhill from the lake
    uu = np.clip(u, 2.24, 6.5)
    sv = 4.58 + (uu - 2.2) * (0.37 / 4.0)
    dist = np.hypot(u - uu, v - sv)
    floor = LAKE_EL - 110 * (uu - 2.24) + 1800 * dist
    z = np.minimum(z, floor)
    # Bluebell Lake: a flat water surface; banks blend into the slopes
    r = np.hypot((u - 1.98) / 0.26, (v - 4.52) / 0.15)
    w = np.clip((r - 1.0) / 0.6, 0, 1)
    w = w * w * (3 - 2 * w)
    z = np.where(r <= 1.0, LAKE_EL, LAKE_EL + w * (z - LAKE_EL))
    return z


# Named points (u, v in km)
PTS = {
    "TH": (5.45, 1.08),     # Larch Creek Trailhead (parking)
    "J": (2.80, None),      # trail junction (on the trail)
    "S": (2.25, 3.80),      # saddle
    "L": (1.98, 4.52),      # Bluebell Lake (center)
    "P": (3.55, 3.80),      # Point 7412 summit
    "K": (1.15, 3.68),      # Elk Knob
    "W": (1.62, 2.85),      # where the group realizes it is in the wrong draw
    "B": (4.30, 0.55),      # Larch Butte
}

PTS["J"] = (2.80, float(creek_v(2.80)) + 0.10)
PTS["LO"] = (2.24, 4.58)   # lake outlet (where the stream leaves the lake)


def _stream_v(u):
    return 4.58 + (u - 2.2) * (0.37 / 4.0)


def _aim_point(aim_off_deg=10.0):
    """Where a straight line from the saddle on (bearing to outlet + aim-off) meets the stream."""
    b = math.radians(bearing("S", "LO") + aim_off_deg)
    su, sv = PTS["S"]
    t = np.linspace(0, 2, 20001)
    uu, vv = su + t * math.sin(b), sv + t * math.cos(b)
    i = int(np.argmin(np.abs(vv - _stream_v(uu))))
    return float(uu[i]), float(vv[i])
LAKE_LEVEL = None


def utm(pt):
    u, v = PTS[pt]
    return E0 + 1000 * u, N0 + 1000 * v


def bearing(a, b):
    (u1, v1), (u2, v2) = PTS[a], PTS[b]
    return math.degrees(math.atan2(u2 - u1, v2 - v1)) % 360


def dist_km(a, b):
    (u1, v1), (u2, v2) = PTS[a], PTS[b]
    return math.hypot(u2 - u1, v2 - v1)


def _init_aim():
    PTS["O"] = _aim_point(10.0)


def elev(pt):
    return float(terrain(*PTS[pt]))


def map_grid(n=500):
    u = np.linspace(0, W_KM, int(n * W_KM / H_KM))
    v = np.linspace(0, H_KM, n)
    U, V = np.meshgrid(u, v)
    return U, V, terrain(U, V)


def path_profile(a, b, n=200):
    (u1, v1), (u2, v2) = PTS[a], PTS[b]
    t = np.linspace(0, 1, n)
    return terrain(u1 + t * (u2 - u1), v1 + t * (v2 - v1))


def trail_line():
    # Trail on the north bank of Larch Creek from the trailhead west to the
    # junction and on up the valley.
    u = np.linspace(0.0, 5.45, 300)
    v = creek_v(u) + 0.10
    # bend to the trailhead
    mask = u > 5.0
    v[mask] = v[mask] + (PTS["TH"][1] - (creek_v(5.45) + 0.10)) * ((u[mask] - 5.0) / 0.45)
    return u, v


def print_numbers():
    print("=== Larch Creek numbers ===")
    for k in PTS:
        e, n = utm(k)
        print(f"{k}: E {e:.0f} N {n:.0f}  elev {elev(k):.0f} ft")
    print(f"bearing S->LO {bearing('S','LO'):.1f}; aim-off bearing {bearing('S','LO')+10:.1f}; O = {PTS['O']}")
    for a, b in [("S", "LO"), ("LO", "S"), ("TH", "J"), ("J", "S"), ("S", "L"), ("S", "O"), ("O", "L"), ("L", "S"), ("S", "J"),
                 ("W", "S"), ("W", "J"), ("P", "W"), ("K", "W"), ("J", "TH")]:
        prof = path_profile(a, b)
        gain = np.clip(np.diff(prof), 0, None).sum()
        loss = -np.clip(np.diff(prof), None, 0).sum()
        print(f"{a}->{b}: grid bearing {bearing(a, b):.1f}  dist {dist_km(a, b):.3f} km"
              f"  gain {gain:.0f} ft  loss {loss:.0f} ft  net {prof[-1] - prof[0]:.0f}")
    tu, tv = trail_line()
    keep = tu >= PTS["J"][0]
    seg = np.hypot(np.diff(tu[keep]), np.diff(tv[keep])).sum()
    tz = terrain(tu[keep], tv[keep])
    print(f"trail J->TH length {seg:.3f} km, elev J {tz[0]:.0f} TH {tz[-1]:.0f}")


# ---------------------------------------------------------------------------
# Figure: the Larch Creek map (with and without the planned route)
# ---------------------------------------------------------------------------
def fig_map(name, route=False):
    global LAKE_LEVEL
    U, V, Z = map_grid()
    fig, ax = plt.subplots(figsize=(7.0, 6.8))
    ax.set_aspect("equal")
    ax.set_xlim(0, W_KM)
    ax.set_ylim(0, H_KM)
    # woodland tint everywhere below treeline, open above
    ax.contourf(U, V, Z, levels=[0, 6900, 9000], colors=["#e8f5e9", "white"])
    ci = 40
    lv = np.arange(4800, 8000, ci)
    idx = [l for l in lv if l % 200 == 0]
    inter = [l for l in lv if l % 200 != 0]
    ax.contour(U, V, Z, levels=inter, colors=BROWN, linewidths=0.35)
    cs = ax.contour(U, V, Z, levels=idx, colors=BROWN, linewidths=1.0)
    ax.clabel(cs, fmt="%d", fontsize=7, inline=True, inline_spacing=2)
    # Larch Creek
    cu = np.linspace(0, W_KM, 200)
    ax.plot(cu, creek_v(cu), color=BLUE, lw=1.3)
    # outlet stream: lake east to the map edge, along its little valley
    ou = np.linspace(2.20, 6.0, 80)
    ov = _stream_v(ou)
    ax.plot(ou, ov, color=BLUE, lw=1.0)
    # Saddle Draw creeklet (intermittent: dashed)
    du = np.linspace(PTS["J"][0], 2.36, 30)
    dv = np.linspace(PTS["J"][1], 3.45, 30)
    ax.plot(du, dv, color=BLUE, lw=0.9, ls=(0, (4, 2)))
    # the lake, drawn over the contours
    ax.add_patch(Ellipse(PTS["L"], 0.52, 0.30, facecolor=WATER, edgecolor=BLUE, lw=1.0, zorder=3))
    # trail
    tu, tv = trail_line()
    ax.plot(tu, tv, color=INK, lw=1.1, ls=(0, (5, 3)))
    # road along the east edge to the trailhead
    ax.plot([5.45, 5.75, 6.0], [1.08, 0.95, 0.70], color=INK, lw=2.6)
    ax.plot([5.45, 5.75, 6.0], [1.08, 0.95, 0.70], color="white", lw=1.4)
    # cliff band above the creek, west of the junction (below the wrong draw)
    cx = np.linspace(1.00, 1.55, 10)
    cy = creek_v(cx) + 0.22
    ax.plot(cx, cy, color=INK, lw=1.6)
    for x, y in zip(cx, cy):
        ax.plot([x, x - 0.02], [y, y - 0.07], color=INK, lw=0.8)
    # grid
    for i in range(0, 7):
        ax.axvline(i, color=BLUE, lw=0.5, alpha=0.6)
    for j in range(0, 6):
        ax.axhline(j, color=BLUE, lw=0.5, alpha=0.6)
    ax.set_xticks(range(0, 7))
    ax.set_xticklabels([f"{497 + i}" for i in range(7)], fontsize=9)
    ax.set_yticks(range(0, 6))
    ax.set_yticklabels([f"50{80 + j}" for j in range(6)], fontsize=9)
    ax.tick_params(length=0)
    # labels
    def lab(x, y, s, **kw):
        ax.text(x, y, s, fontsize=kw.pop("fs", 9), **kw)
    ax.plot(*PTS["P"], marker="^", color=INK, ms=5)
    lab(PTS["P"][0] + 0.08, PTS["P"][1] + 0.05, f"Point {elev('P'):.0f}", fs=8.5)
    ax.plot(*PTS["K"], marker="^", color=INK, ms=5)
    lab(PTS["K"][0] - 0.35, PTS["K"][1] + 0.12, "Elk Knob", fs=8.5)
    ax.plot(*PTS["B"], marker="^", color=INK, ms=5)
    lab(PTS["B"][0] + 0.08, PTS["B"][1] + 0.05, "Larch Butte", fs=8.5)
    lab(0.55, 4.75, "Bluebell Lake\n(el. 5770)", color=BLUE, fs=8.5, style="italic")
    lab(0.15, 2.22, "Larch Creek", color=BLUE, fs=8.5, style="italic", rotation=-10)
    lab(3.9, 5.2, "outlet stream", color=BLUE, fs=8, style="italic", va="top")
    lab(4.25, 3.45, "COUGAR RIDGE", fs=8, color=INK, rotation=-4)
    lab(5.05, 1.25, "Trailhead", fs=8.5)
    ax.plot(*PTS["TH"], marker="s", color=INK, ms=6)
    ax.plot(*PTS["J"], marker="o", color=INK, ms=4)
    lab(PTS["J"][0] + 0.07, PTS["J"][1] - 0.2, "Jct", fs=8.5)
    lab(1.62, 2.56, "cliffs", fs=8, style="italic")
    lab(2.18, 3.6, "saddle", fs=7.5, style="italic", ha="center")
    if route:
        legs = [("J", "S"), ("S", "O"), ("O", "LO")]
        for a, b in legs:
            (x1, y1), (x2, y2) = PTS[a], PTS[b]
            ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                        arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.0))
        ax.plot(*zip(*[PTS["TH"]]), "o", color=RED, ms=0)
        tu2, tv2 = trail_line()
        keep = tu2 >= PTS["J"][0]
        ax.plot(tu2[keep], tv2[keep], color=RED, lw=2.0, alpha=0.8)
        for k, txt, dx, dy in [("J", "J", -0.22, 0.02), ("S", "S", 0.07, -0.05),
                               ("O", "O", 0.04, 0.06), ("LO", "L", -0.12, 0.08),
                               ("TH", "TH", 0.05, -0.2)]:
            ax.text(PTS[k][0] + dx, PTS[k][1] + dy, txt, color=RED, fontsize=10, fontweight="bold")
        ax.text(3.6, 1.95, "Leg 1 (trail)", color=RED, fontsize=8.5, rotation=-14)
        ax.text(2.75, 2.95, "Leg 2", color=RED, fontsize=8.5)
        ax.text(2.62, 4.18, "Leg 3", color=RED, fontsize=8.5)
        ax.plot(*PTS["W"], marker="x", color=RED, ms=8, mew=2)
        ax.text(PTS["W"][0] - 0.55, PTS["W"][1] + 0.08, "W?", color=RED, fontsize=10, fontweight="bold")
    # north arrow + scale
    ax.annotate("", xy=(5.7, 5.25), xytext=(5.7, 4.8),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.5))
    ax.text(5.7, 5.3, "N", ha="center", fontsize=10, fontweight="bold")
    ax.add_patch(Rectangle((0.1, 0.14), 1.4, 0.3, facecolor="white", edgecolor="none", zorder=4))
    ax.add_patch(Rectangle((0.2, 0.18), 1.0, 0.07, facecolor=INK, edgecolor=INK, zorder=5))
    ax.add_patch(Rectangle((0.2, 0.18), 0.5, 0.07, facecolor="white", edgecolor=INK, zorder=5))
    ax.text(0.2, 0.3, "0", fontsize=8, ha="center", zorder=6)
    ax.text(0.7, 0.3, "500", fontsize=8, ha="center", zorder=6)
    ax.text(1.2, 0.3, "1000 m", fontsize=8, ha="center", zorder=6)
    ax.text(0.2, 0.04, "Contour interval 40 ft; index contours every 200 ft. 1 km UTM grid, zone 12T.",
            fontsize=7.5, bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    ax.set_xlabel("UTM easting (thousands of meters, ...000m E)", fontsize=9)
    ax.set_ylabel("UTM northing (thousands of meters)", fontsize=9)
    save(fig, name)


# ---------------------------------------------------------------------------
# Figure: compass anatomy
# ---------------------------------------------------------------------------
def fig_compass():
    fig, ax = plt.subplots(figsize=(6.6, 6.2))
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-6.5, 6.8)
    ax.set_ylim(-6.8, 6.6)
    # baseplate
    ax.add_patch(FancyBboxPatch((-2.4, -5.6), 4.8, 10.6, boxstyle="round,pad=0.1,rounding_size=0.5",
                                facecolor="#eef2ff", edgecolor=INK, lw=1.3))
    # ruler ticks along left edge
    for i in range(0, 41):
        y = -5.4 + i * 0.25
        L = 0.35 if i % 4 == 0 else 0.18
        ax.plot([-2.4, -2.4 + L], [y, y], color=INK, lw=0.7)
    # romer scale bottom
    ax.add_patch(Rectangle((-1.6, -5.2), 1.2, 1.2, facecolor="none", edgecolor=INK, lw=0.8))
    for i in range(1, 5):
        ax.plot([-1.6 + 0.3 * i, -1.6 + 0.3 * i], [-4.0, -4.15], color=INK, lw=0.6)
        ax.plot([-0.4, -0.55], [-5.2 + 0.3 * i, -5.2 + 0.3 * i], color=INK, lw=0.6)
    # magnifier
    ax.add_patch(Circle((1.1, -4.4), 0.65, facecolor="#dbeafe", edgecolor=INK, lw=0.8))
    # direction of travel arrow
    ax.add_patch(Polygon([[0, 4.8], [-0.45, 3.8], [-0.15, 3.8], [-0.15, 2.9], [0.15, 2.9], [0.15, 3.8], [0.45, 3.8]],
                         closed=True, facecolor=RED, edgecolor=RED))
    ax.plot([0, 0], [2.9, 2.65], color=INK, lw=1)
    # rotating housing
    R = 2.0
    cy = 0.4
    ax.add_patch(Circle((0, cy), R + 0.35, facecolor="#e5e7eb", edgecolor=INK, lw=1.2))
    ax.add_patch(Circle((0, cy), R, facecolor="white", edgecolor=INK, lw=1.0))
    housing_rot = 40  # bezel turned so 040 at index line
    for deg in range(0, 360, 10):
        a = math.radians(90 - (deg - housing_rot))
        L = 0.28 if deg % 30 == 0 else 0.15
        ax.plot([(R + 0.35) * math.cos(a), (R + 0.35 - L) * math.cos(a)],
                [cy + (R + 0.35) * math.sin(a), cy + (R + 0.35 - L) * math.sin(a)], color=INK, lw=0.7)
    for deg, txt in [(0, "N"), (90, "E"), (180, "S"), (270, "W")]:
        a = math.radians(90 - (deg - housing_rot))
        ax.text(1.75 * math.cos(a), cy + 1.75 * math.sin(a), txt, ha="center", va="center",
                fontsize=10, fontweight="bold", rotation=-(deg - housing_rot))
    # orienting lines and orienting arrow (rotate with housing)
    ar = math.radians(housing_rot)
    def rot(x, y):
        return x * math.cos(ar) - y * math.sin(ar), y * math.cos(ar) + x * math.sin(ar)
    for off in (-1.0, -0.5, 0.5, 1.0):
        h = math.sqrt(R * R - off * off) - 0.15
        p1, p2 = rot(off, -h), rot(off, h)
        ax.plot([p1[0], p2[0]], [cy + p1[1], cy + p2[1]], color=RED, lw=0.6, alpha=0.7)
    arrow = [rot(0, 1.35), rot(-0.35, 0.5), rot(-0.12, 0.5), rot(-0.12, -1.3), rot(0.12, -1.3), rot(0.12, 0.5), rot(0.35, 0.5)]
    ax.add_patch(Polygon([[x, cy + y] for x, y in arrow], closed=True, facecolor="none", edgecolor=RED, lw=1.3))
    # needle (points to magnetic north, which here is "up-left" relative to the plate)
    na = math.radians(90 + housing_rot)
    nx, ny = math.cos(na), math.sin(na)
    px, py = -ny, nx
    ax.add_patch(Polygon([[1.45 * nx, cy + 1.45 * ny], [0.17 * px, cy + 0.17 * py], [-0.17 * px, cy - 0.17 * py]],
                         facecolor=RED, edgecolor=INK, lw=0.6))
    ax.add_patch(Polygon([[-1.45 * nx, cy - 1.45 * ny], [0.17 * px, cy + 0.17 * py], [-0.17 * px, cy - 0.17 * py]],
                         facecolor="white", edgecolor=INK, lw=0.6))
    ax.add_patch(Circle((0, cy), 0.08, facecolor=INK))
    # index line
    ax.plot([0, 0], [cy + R + 0.38, cy + R + 0.65], color=INK, lw=2.0)
    # declination scale marks inside housing near south
    for k in range(-3, 4):
        a = math.radians(-90 + k * 6 + housing_rot)  # centred on the rotated housing's S
        ax.plot([1.2 * math.cos(a), 1.35 * math.cos(a)], [cy + 1.2 * math.sin(a), cy + 1.35 * math.sin(a)], color=INK, lw=0.6)
    # lanyard hole
    ax.add_patch(Circle((0, -5.25), 0.18, facecolor="white", edgecolor=INK))

    def call(xy, xytext, txt, ha="left"):
        ax.annotate(txt, xy=xy, xytext=xytext, fontsize=10, ha=ha, va="center",
                    arrowprops=dict(arrowstyle="-", color=GREY, lw=0.9))
    call((0, 4.4), (2.9, 5.6), "1 Direction-of-travel arrow")
    call((0, cy + R + 0.55), (2.9, 4.3), "2 Index line (read bearings here)")
    call((1.6, cy + 1.6), (3.2, 3.0), "3 Rotating bezel (housing),\n   marked 0 to 360 degrees")
    call((0.55, cy + 0.25), (3.2, 1.2), "4 Orienting arrow (red outline,\n   turns with the bezel)")
    call((0.75, cy - 0.6), (3.2, -0.4), "5 Orienting lines")
    call((-0.9, cy + 1.0), (-2.9, 4.3), "6 Magnetic needle\n(red end points\nto magnetic north)", ha="right")
    call((1.27 * math.cos(math.radians(-50)), cy + 1.27 * math.sin(math.radians(-50))), (3.2, -1.3), "7 Declination scale")
    call((-2.2, 2.0), (-2.9, 2.0), "8 Ruler / map scale", ha="right")
    call((-1.0, -4.6), (-2.9, -4.4), "9 Romer (grid\nreference) scale", ha="right")
    call((1.1, -4.4), (3.2, -3.4), "10 Magnifier")
    call((0, -5.25), (3.2, -5.4), "11 Lanyard hole")
    call((2.3, -2.4), (3.2, -2.2), "12 Baseplate (clear)")
    save(fig, "fig01_compass_anatomy")


# ---------------------------------------------------------------------------
# Figure: contour lines vs side profile
# ---------------------------------------------------------------------------
def fig_contours_profile():
    x = np.linspace(0, 10, 400)
    y = np.linspace(-3, 3, 300)
    X, Y = np.meshgrid(x, y)
    # asymmetric hill: gentle west, steep east (cliffy), with a second bump
    def h(X, Y):
        west = np.exp(-((X - 6.2) / 2.6) ** 2 - (Y / 1.8) ** 2)
        east = np.exp(-((X - 6.2) / 0.9) ** 2 - (Y / 1.8) ** 2)
        hh = np.where(X < 6.2, west, east) * 100
        hh += 35 * np.exp(-((X - 2.2) / 0.8) ** 2 - ((Y - 0.2) / 0.8) ** 2)
        return hh
    Z = h(X, Y)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.6, 5.8), gridspec_kw={"height_ratios": [1.25, 1]}, sharex=True)
    levels = np.arange(10, 101, 10)
    cs = a1.contour(X, Y, Z, levels=levels, colors=BROWN, linewidths=[1.4 if l % 50 == 0 else 0.7 for l in levels])
    a1.clabel(cs, levels=[50, 100] if 100 in cs.levels else [50], fmt="%d m", fontsize=8)
    a1.axhline(0, color=RED, lw=1.2, ls="--")
    a1.text(0.1, 0.15, "A", color=RED, fontsize=12, fontweight="bold")
    a1.text(9.7, 0.15, "B", color=RED, fontsize=12, fontweight="bold")
    a1.text(2.6, -2.6, "lines far apart: gentle", fontsize=9.5, color=INK)
    a1.text(7.05, -2.6, "crowded: steep", fontsize=9.5, color=INK)
    a1.set_yticks([])
    a1.set_ylabel("map view", fontsize=10)
    prof = h(x, np.zeros_like(x))
    a2.fill_between(x, 0, prof, color="#f5e6cc")
    a2.plot(x, prof, color=INK, lw=1.5)
    for l in levels:
        crossings = np.where(np.diff(np.sign(prof - l)))[0]
        for c in crossings:
            a2.plot([x[c], x[c]], [l, 140], color=GREY, lw=0.5, ls=":")
            a2.plot(x[c], l, "o", color=BROWN, ms=3)
    a2.set_ylim(0, 140)
    a2.set_ylabel("elevation (m)", fontsize=10)
    a2.set_xlabel("distance along line A to B", fontsize=10)
    a2.set_xticks([])
    a2.text(0.1, 120, "side view (profile) along A to B", fontsize=9.5)
    fig.subplots_adjust(hspace=0.05)
    save(fig, "fig02_contours_profile")


# ---------------------------------------------------------------------------
# Figure: terrain features as contour patterns
# ---------------------------------------------------------------------------
def fig_terrain_features():
    x = np.linspace(-2, 2, 200)
    X, Y = np.meshgrid(x, x)
    g = lambda cx, cy, sx, sy: np.exp(-((X - cx) / sx) ** 2 - ((Y - cy) / sy) ** 2)
    feats = [
        ("Hill (summit)", 100 * g(0, 0, 1.2, 1.0), "Closed rings, highest\nin the middle"),
        ("Saddle", 100 * (g(-1.1, 0, 0.8, 1.2) + g(1.1, 0, 0.8, 1.2)), "Low point between\ntwo high points"),
        ("Valley", 30 * np.abs(X) ** 1.3 + 18 * (Y + 2), "U or V lines pointing\nupstream; stream in it"),
        ("Ridge", 100 - 25 * np.abs(X) ** 1.4 - 10 * (2 - Y), "Long line of high\nground falling off sides"),
        ("Spur", 18 * (Y + 2) + 40 * g(0, -0.6, 0.55, 2.0) * 0 - 35 * np.maximum(0, 1 - np.abs(X) / 1.1) * (Y < 2) * 0 + 30 * np.abs(X) - 60 * np.exp(-(X / 0.6) ** 2) * 0 + 50 * g(0, -1.2, 0.6, 1.6) * 0 + 25 * np.exp(-(X / 0.6) ** 2) * (2 - Y) * -1 + 0,
         "Short finger of high\nground; Us point downhill"),
        ("Draw", 18 * (Y + 2) + 22 * np.abs(X) ** 1.2 + 0 * X, "Small valley on a slope;\nVs point uphill"),
        ("Cliff", np.where(Y > 0.2, 80 + 10 * Y, 10 * (Y + 2)) + 0 * X, "Lines crowd together\nor merge (tick marks)"),
        ("Depression", 100 - 100 * g(0, 0, 1.2, 1.0), "Closed rings with\ntick marks inside"),
    ]
    fig, axes = plt.subplots(2, 4, figsize=(7.2, 4.6))
    for ax, (name, Z, note) in zip(axes.flat, feats):
        if name == "Spur":
            # contours on a slope rising to the north with a finger of high ground pointing south
            Z = 22 * (Y + 2) + 45 * np.exp(-(X / 0.55) ** 2) * (1 - (Y + 2) / 4.0)
        if name == "Ridge":
            Z = 100 * np.exp(-(X / 0.75) ** 2) * np.exp(-(Y / 2.3) ** 4) * (1 - 0.12 * np.exp(-(Y / 0.5) ** 2))
        if name == "Cliff":
            Z = 10 * (Y + 2) + 70 / (1 + np.exp(-(Y - 0.2) / 0.04))
        if name == "Depression":
            Z = 100 - 100 * g(0, 0, 1.2, 1.0)
        if name != "Depression":
            ax.contour(X, Y, Z, levels=12, colors=BROWN, linewidths=0.8)
        if name == "Valley" or name == "Draw":
            ax.plot([0, 0], [-2, 1.6 if name == "Valley" else 0.8], color=BLUE, lw=1.3,
                    ls="-" if name == "Valley" else (0, (3, 2)))
        if name == "Cliff":
            for xx in np.linspace(-1.8, 1.8, 14):
                ax.plot([xx, xx], [0.2, 0.02], color=INK, lw=0.8)
            ax.plot([-2, 2], [0.2, 0.2], color=INK, lw=1.6)
        if name == "Depression":
            ax.contour(X, Y, Z, levels=[25, 50, 75], colors=BROWN, linewidths=0.9)
            for r in (0.536, 0.833, 1.177):
                for t in np.linspace(0, 2 * np.pi, 14, endpoint=False):
                    x0, y0 = r * 1.2 * np.cos(t), r * np.sin(t)
                    ax.plot([x0, x0 * 0.86], [y0, y0 * 0.86], color=BROWN, lw=0.8)
        if name in ("Hill (summit)",):
            ax.plot(0, 0, "^", color=INK, ms=5)
        if name == "Saddle":
            ax.plot(0, 0, "x", color=RED, ms=7, mew=2)
        ax.set_title(name, fontsize=10.5, pad=3)
        ax.text(0, -2.35, note, ha="center", va="top", fontsize=8.5)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
    fig.subplots_adjust(hspace=0.75, wspace=0.1)
    save(fig, "fig03_terrain_features")


# ---------------------------------------------------------------------------
# Figure: declination diagram (three norths) and the east/west cases
# ---------------------------------------------------------------------------
def fig_declination():
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.9))
    for ax, dec, title in [(axes[0], 11, "East declination\n(western US, e.g. 11° E)"),
                           (axes[1], -13, "West declination\n(eastern US, e.g. 13° W)")]:
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.6, 1.6)
        ax.set_ylim(-0.3, 2.6)
        ax.plot([0, 0], [0, 2.0], color=INK, lw=1.6)
        ax.plot(0, 2.12, marker="*", color=INK, ms=12)
        ax.text(0.08, 2.25, "TN (true north)", fontsize=9)
        a = math.radians(dec)
        ax.annotate("", xy=(2.0 * math.sin(a), 2.0 * math.cos(a)), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6))
        ax.text(2.05 * math.sin(a) + (0.05 if dec > 0 else -0.05), 2.0 * math.cos(a) - 0.25,
                "MN", color=RED, fontsize=10, fontweight="bold", ha="left" if dec > 0 else "right")
        arc = np.linspace(0, a, 30)
        ax.plot(1.2 * np.sin(arc), 1.2 * np.cos(arc), color=RED, lw=1)
        ax.text(1.3 * math.sin(a / 2) + (0.05 if dec > 0 else -0.05), 1.3 * math.cos(a / 2),
                f"{abs(dec)}°", color=RED, fontsize=10, ha="left" if dec > 0 else "right")
        rule = ("compass = map − 11°" if dec > 0 else "compass = map + 13°")
        ax.text(0, -0.2, rule, ha="center", fontsize=10.5, fontweight="bold")
        ax.set_title(title, fontsize=9.5)
    save(fig, "fig04_declination")


def fig_declination_diagram():
    """A USGS-style map-margin declination diagram with grid north."""
    fig, ax = plt.subplots(figsize=(3.4, 3.4))
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.1, 1.3)
    ax.set_ylim(-0.2, 2.5)
    ax.plot([0, 0], [0, 2.0], color=INK, lw=1.4)
    ax.plot(0, 2.12, marker="*", color=INK, ms=11)
    g = math.radians(-0.1)
    ax.plot([0, 2.0 * math.sin(g)], [0, 2.0 * math.cos(g)], color=BLUE, lw=1.2)
    ax.text(2.0 * math.sin(g) - 0.08, 2.0 * math.cos(g) - 0.05, "GN", color=BLUE, fontsize=10, ha="right")
    m = math.radians(14.5)
    ax.annotate("", xy=(2.0 * math.sin(m), 2.0 * math.cos(m)), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.4, mutation_scale=8))
    ax.text(2.0 * math.sin(m) + 0.05, 2.0 * math.cos(m) - 0.15, "MN", color=RED, fontsize=10)
    ax.text(0.55, 0.9, "14.5°", color=RED, fontsize=9)
    ax.text(0.12, 2.2, "(star = true north)", fontsize=7.5)
    ax.text(-0.75, 0.9, "0.1°", color=BLUE, fontsize=9)
    ax.text(0.1, -0.15, "UTM GRID AND 2001 MAGNETIC NORTH\nDECLINATION AT CENTER OF SHEET",
            fontsize=7, ha="center", va="top")
    save(fig, "fig05_declination_diagram")


# ---------------------------------------------------------------------------
# Figure: the 1-in-60 rule (how far a small bearing error takes you)
# ---------------------------------------------------------------------------
def fig_one_in_sixty():
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    ax.plot([0, 1000], [0, 0], color=INK, lw=1.5)
    ax.plot(1000, 0, "o", color=GREEN, ms=8)
    ax.text(1005, -15, "target", fontsize=9.5, va="top")
    for deg, col in [(2, BLUE), (5, GREEN), (10, RED)]:
        off = 1000 * math.tan(math.radians(deg))
        ax.plot([0, 1000], [0, off], color=col, lw=1.3)
        ax.text(1015, off, f"{deg}° off: {off:.0f} m to the side", va="center", fontsize=9.5, color=col)
    ax.plot(0, 0, "s", color=INK)
    ax.text(0, -20, "start", fontsize=9.5, va="top")
    ax.set_xlim(-30, 1480)
    ax.set_ylim(-50, 200)
    ax.set_xlabel("meters traveled toward the target", fontsize=10)
    ax.set_yticks([])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    save(fig, "fig06_one_in_sixty")


# ---------------------------------------------------------------------------
# Figure: aiming off
# ---------------------------------------------------------------------------
def fig_aiming_off():
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.6), sharey=True)
    for ax, aim in zip(axes, [False, True]):
        ax.set_aspect("equal")
        ax.axis("off")
        sx = np.linspace(-2.2, 2.2, 100)
        ax.plot(sx, 3 + 0.08 * np.sin(2 * sx), color=BLUE, lw=2)
        ax.text(-2.2, 3.25, "stream (catching feature)", color=BLUE, fontsize=9)
        ax.plot(0, 3, "o", color=GREEN, ms=9)
        ax.text(0.1, 2.7, "bridge", fontsize=9, color=GREEN)
        ax.plot(0, 0, "s", color=INK)
        ax.text(-0.15, 0.05, "start", fontsize=9, ha="right")
        err = math.radians(6)
        if not aim:
            for s in (-1, 1):
                ax.plot([0, s * 3 * math.tan(err)], [0, 3], color=GREY, lw=1, ls="--")
            ax.annotate("", xy=(0, 2.95), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5))
            ax.text(0, -0.35, "Aim straight at it: you hit the\nstream somewhere in the gray cone,\nbut which way is the bridge?",
                    ha="center", va="top", fontsize=9)
        else:
            off = math.radians(-12)
            tx = 3 * math.tan(off)
            for s in (-1, 1):
                ax.plot([0, 3 * math.tan(off + s * err)], [0, 3], color=GREY, lw=1, ls="--")
            ax.annotate("", xy=(tx, 2.95), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5))
            ax.annotate("", xy=(-0.1, 3.0), xytext=(tx, 3.0), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5))
            ax.text(tx - 0.1, 3.45, "turn right", color=RED, fontsize=9, ha="center")
            ax.text(0, -0.35, "Aim off deliberately to the left:\nwhen you hit the stream, you know\nthe bridge is to your right.",
                    ha="center", va="top", fontsize=9)
        ax.set_xlim(-2.3, 2.3)
        ax.set_ylim(-1.6, 3.7)
    save(fig, "fig07_aiming_off")


# ---------------------------------------------------------------------------
# Figure: finding Polaris from the Big Dipper
# ---------------------------------------------------------------------------
def fig_polaris():
    fig, ax = plt.subplots(figsize=(5.6, 4.2))
    ax.set_facecolor("#0f172a")
    ax.set_aspect("equal")
    # schematic positions (not to exact scale)
    # as seen facing north with the Dipper below Polaris: handle to the left (west),
    # pointer stars Merak and Dubhe on the right end of the bowl
    dipper = {"Dubhe": (5.0, 2.6), "Merak": (4.85, 1.55), "Phecda": (3.65, 1.45), "Megrez": (3.55, 2.3),
              "Alioth": (2.5, 2.55), "Mizar": (1.6, 2.85), "Alkaid": (0.6, 2.6)}
    order = ["Dubhe", "Merak", "Phecda", "Megrez", "Dubhe", "Megrez", "Alioth", "Mizar", "Alkaid"]
    xs, ys = zip(*[dipper[k] for k in order])
    ax.plot(xs, ys, color="#64748b", lw=0.8)
    for k, (x, y) in dipper.items():
        ax.plot(x, y, "o", color="white", ms=5)
    ax.text(5.05, 1.35, "Merak", color="white", fontsize=9)
    ax.text(5.25, 2.6, "Dubhe", color="white", fontsize=9, va="center")
    ax.text(1.4, 1.6, "Big Dipper", color="#cbd5e1", fontsize=10)
    mx, my = dipper["Merak"]
    dx, dy = dipper["Dubhe"]
    vx, vy = dx - mx, dy - my
    px, py = dx + 5.0 * vx, dy + 5.0 * vy  # about 5 gaps past Dubhe
    ax.plot([dx, px], [dy, py], color="#facc15", lw=1, ls="--")
    ax.plot(px, py, "*", color="#facc15", ms=14)
    ax.text(px - 0.3, py, "Polaris", color="#facc15", fontsize=11, fontweight="bold", va="center", ha="right")
    ax.text(dx + 2.5 * vx - 0.2, dy + 2.5 * vy, "about 5 times the\nMerak–Dubhe gap", color="#facc15", fontsize=9, ha="right", va="center")
    ax.annotate("", xy=(px, -0.4), xytext=(px, py - 0.4), arrowprops=dict(arrowstyle="-|>", color="white", lw=1))
    ax.text(px - 0.12, -0.25, "straight down: true north\n(within about 1°)", color="white", fontsize=9, ha="right")
    ax.plot([-1, 8], [-0.5, -0.5], color="#475569", lw=2)
    ax.set_xlim(-0.5, 7.4)
    ax.set_ylim(-0.8, py + 0.8)
    ax.set_xticks([])
    ax.set_yticks([])
    save(fig, "fig08_polaris")


# ---------------------------------------------------------------------------
# Figure: resection (fixing your position with two bearings)
# ---------------------------------------------------------------------------
def fig_resection():
    fig, ax = plt.subplots(figsize=(5.6, 4.2))
    ax.set_aspect("equal")
    ax.axis("off")
    A = np.array([0.6, 4.2])
    B = np.array([5.2, 3.8])
    X = np.array([2.4, 0.9])
    for P, name in [(A, "Peak A"), (B, "Tower B")]:
        ax.plot(*P, "^", color=INK, ms=9)
        ax.text(P[0] + 0.15, P[1] + 0.1, name, fontsize=10)
    for P, col in [(A, BLUE), (B, GREEN)]:
        d = X - P
        Q = P + 1.35 * d
        ax.plot([P[0], Q[0]], [P[1], Q[1]], color=col, lw=1.4)
    ax.plot(*X, "o", color=RED, ms=9, mfc="none", mew=2)
    ax.text(X[0] + 0.2, X[1] - 0.25, "you are here", color=RED, fontsize=10)
    ba = math.degrees(math.atan2(*(A - X))) % 360
    bb = math.degrees(math.atan2(*(B - X))) % 360
    ax.text(0.0, 1.9, f"You measure {ba:.0f}° to A;\ndraw a line from A\nat {(ba + 180) % 360:.0f}° (back bearing)", color=BLUE, fontsize=9)
    ax.text(3.9, 1.6, f"You measure {bb:.0f}° to B;\ndraw a line from B\nat {(bb + 180) % 360:.0f}° (back bearing)", color=GREEN, fontsize=9)
    ax.set_xlim(-0.3, 6.6)
    ax.set_ylim(-0.4, 4.8)
    save(fig, "fig09_resection")


# ---------------------------------------------------------------------------
# Figure: taking a bearing from the map in three moves
# ---------------------------------------------------------------------------
def fig_map_bearing():
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 3.1))
    A = np.array([0.8, 0.8])
    B = np.array([3.0, 3.3])
    brg = math.degrees(math.atan2(*(B - A))) % 360
    for i, ax in enumerate(axes):
        ax.set_aspect("equal")
        ax.set_xlim(0, 4)
        ax.set_ylim(0, 4.3)
        ax.set_xticks([])
        ax.set_yticks([])
        for k in range(1, 4):
            ax.axvline(k, color=BLUE, lw=0.5, alpha=0.5)
            ax.axhline(k, color=BLUE, lw=0.5, alpha=0.5)
        ax.plot(*A, "o", color=INK)
        ax.plot(*B, "o", color=GREEN, ms=8)
        ax.text(A[0] - 0.1, A[1] - 0.4, "here", fontsize=9)
        ax.text(B[0] + 0.1, B[1] + 0.15, "there", fontsize=9)
        # compass baseplate along A->B
        d = (B - A) / np.linalg.norm(B - A)
        n = np.array([-d[1], d[0]])
        c1 = A - 0.25 * d - 0.0 * n
        corners = [c1, c1 + 3.6 * d, c1 + 3.6 * d + 0.9 * n * -1, c1 + 0.9 * n * -1]
        ax.add_patch(Polygon(corners, closed=True, facecolor="#eef2ff", edgecolor=INK, alpha=0.75))
        center = A + 1.3 * d - 0.45 * n
        ax.add_patch(Circle(center, 0.42, facecolor="white", edgecolor=INK))
        tip = A + 3.2 * d - 0.45 * n
        ax.annotate("", xy=tip, xytext=A + 2.2 * d - 0.45 * n, arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5))
        if i >= 1:
            # orienting lines point to map north
            for off in (-0.2, 0, 0.2):
                ax.plot([center[0] + off, center[0] + off], [center[1] - 0.35, center[1] + 0.35], color=RED, lw=0.8)
            ax.annotate("", xy=(center[0], center[1] + 0.38), xytext=(center[0], center[1]),
                        arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.2))
        else:
            ang = math.radians(35)
            for off in (-0.2, 0, 0.2):
                ax.plot([center[0] + off * math.cos(ang) - 0.35 * math.sin(ang), center[0] + off * math.cos(ang) + 0.35 * math.sin(ang)],
                        [center[1] - off * math.sin(ang) - 0.35 * math.cos(ang), center[1] - off * math.sin(ang) + 0.35 * math.cos(ang)],
                        color=RED, lw=0.8)
        titles = ["1. Edge of the plate on\nthe line, arrow toward\nwhere you're going",
                  "2. Turn the bezel until\norienting lines match\nthe map's north lines",
                  f"3. Read the bearing at the\nindex line: {brg:.0f}° (map).\nNow correct for declination"]
        ax.set_title(titles[i], fontsize=9)
    save(fig, "fig10_map_bearing")


# ---------------------------------------------------------------------------
# Figure: slope from contour spacing
# ---------------------------------------------------------------------------
def fig_slope():
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    run = np.array([0, 400])
    ax.plot([0, 400], [0, 100], color=INK, lw=2)
    ax.plot([0, 400], [0, 0], color=GREY, lw=1, ls="--")
    ax.plot([400, 400], [0, 100], color=GREY, lw=1, ls="--")
    ax.text(200, -14, "run: 400 ft measured on the map", ha="center", fontsize=10, va="top")
    ax.text(410, 50, "rise: 100 ft\n(contours crossed\n× interval)", fontsize=10, va="center")
    ax.text(0, 112, "slope = rise / run = 100 / 400 = 25%\nangle = arctan(0.25) ≈ 14°", fontsize=10.5, color=RED)
    ax.set_xlim(-10, 560)
    ax.set_ylim(-45, 150)
    ax.axis("off")
    save(fig, "fig11_slope")


_init_aim()

if __name__ == "__main__":
    if PNG:
        (PREVIEW).mkdir(exist_ok=True)
    if "--numbers" in sys.argv:
        print_numbers()
        sys.exit()
    fig_compass()
    fig_contours_profile()
    fig_terrain_features()
    fig_declination()
    fig_declination_diagram()
    fig_one_in_sixty()
    fig_aiming_off()
    fig_polaris()
    fig_resection()
    fig_map_bearing()
    fig_slope()
    fig_map("fig12_larch_creek_map", route=False)
    fig_map("fig13_larch_creek_route", route=True)
    print_numbers()
