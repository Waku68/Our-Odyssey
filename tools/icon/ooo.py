import sys, math; sys.path.insert(0, '.')
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union
from shapely import affinity
from flat import rnd, ring_arc
def C(x, y, r): return Point(x, y).buffer(r, quad_segs=128)

def bar(L, t0, t1, dih=0):
    """the one line: centre thickness t0, tip thickness t1, tips raised by dih, round tips"""
    arms = []
    for s in (-1, 1):
        tx, ty = s*L, -dih
        arms.append(Polygon([(0, -t0/2), (tx, ty - t1/2), (tx, ty + t1/2), (0, t0/2)]))
        arms.append(C(tx, ty, t1/2))
    return unary_union(arms) | C(0, 0, t0/2) if t0 == t1 else unary_union(arms)

def ooo(L=430, t0=56, t1=None, dih=0, d=240, r=(100, 100, 100), y=(0, 0, 0), kinds=('ring',)*3,
        order=('front',)*3, hole=0.5, gap=16, fin=0, tilt=0, near=1.0, light=False, hole_off=(-0.05, -0.07)):
    """one line + three O's.  y = centre heights (screen, +down).  order per O:
    'front' (O in front, white gap in the line), 'behind' (line in front, cuts the O), 'merge'."""
    t1 = t0 if t1 is None else t1
    B = bar(L, t0, t1, dih)
    xs = [-d, 0, d]; rs = list(r)
    if near != 1.0:
        rs[0] *= near; xs[0] *= (1 + (near - 1)*0.6)
    shapes, discs = [], []
    for i in range(3):
        cx = xs[i]; cy = y[i] - dih*abs(cx)/L; rr = rs[i]
        D = C(cx, cy, rr)
        S = D - C(cx + hole_off[0]*rr, cy + hole_off[1]*rr, rr*hole) if kinds[i] == 'ring' else D
        if light:  # cut out the light: a thin groove on the upper-left of each O
            rad = rr*(1 + hole)/2 if kinds[i] == 'ring' else rr*0.74
            S = S - ring_arc(cx, cy, rad, rr*0.11, math.radians(196), math.radians(252))
        if i == 1 and fin:
            F = rnd(Polygon([(-24, cy - rr*0.4), (24, cy - rr*0.4), (11, cy - rr - fin), (-19, cy - rr - fin)]), 11)
            S = S | F; D = D | F
        shapes.append(S); discs.append(D)
    m = B
    for S, D, o in zip(shapes, discs, order):
        if o == 'front':  m = (m - D.buffer(gap)) | S
        elif o == 'behind': m = m | (S - B.buffer(gap))
        else: m = m | S
    if tilt: m = affinity.rotate(m, tilt, origin=(0, 0))
    return m

def fitc(m, target=760, cy=512):
    x0, y0, x1, y1 = m.bounds; k = target/max(x1-x0, y1-y0)
    m = affinity.translate(m, -(x0+x1)/2, -(y0+y1)/2); m = affinity.scale(m, k, k, origin=(0, 0))
    return affinity.translate(m, 512, cy)

def bleed(m_small, m_full, target=600, cy=512):
    """fit by m_small's bounds, but draw m_full (line runs off the icon edges)"""
    x0, y0, x1, y1 = m_small.bounds; k = target/max(x1-x0, y1-y0)
    m = affinity.translate(m_full, -(x0+x1)/2, -(y0+y1)/2); m = affinity.scale(m, k, k, origin=(0, 0))
    return affinity.translate(m, 512, cy) & box(-20, -20, 1044, 1044)
