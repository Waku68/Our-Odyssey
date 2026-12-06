import sys, math; sys.path.insert(0, '.')
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union
from shapely import affinity
from ooo import C, bar, bleed
def heart(cx, cy, R, rot=0, tip_r=0):
    """square rotated 45° + two circles on its upper edges; R ~ half-width. visual centre at (cx,cy)"""
    s = R*2/(1 + 1/math.sqrt(2)) / math.sqrt(2)   # square side so total width = 2R
    h = s/math.sqrt(2)
    sq = Polygon([(0, -h), (h, 0), (0, h), (-h, 0)])
    c1 = Point(h/2, -h/2).buffer(s/2, quad_segs=128); c2 = Point(-h/2, -h/2).buffer(s/2, quad_segs=128)
    g = unary_union([sq, c1, c2])
    if tip_r: g = g.buffer(-tip_r, join_style=1).buffer(tip_r, join_style=1)
    x0, y0, x1, y1 = g.bounds
    g = affinity.translate(g, -(x0+x1)/2, -(y0+y1)/2 - (y1-y0)*0.04)
    g = affinity.rotate(g, rot, origin=(0, 0))
    return affinity.translate(g, cx, cy)

def mark(rs=118, rm=118, t0=70, gap=16, kind='ring', w=0.28, rot=0, tip_r=0, hR=1.34, target=930, mid='dot', k=None, sp=56):
    d = rs*hR*0.98 + rm + sp
    def build(L):
        B = bar(L, t0, t0)
        M = C(0, 0, rm); m = B | M
        if mid == 'ring': m = (B - M.buffer(gap)) | (M - C(0, 0, rm*0.5))
        for s in (-1, 1):
            if kind == 'inlet':  # round engine, heart-shaped hole
                D = C(s*d, 0, rs); S = D - heart(s*d, rs*0.02, rs*0.64, s*rot, tip_r)
            else:
                D = heart(s*d, 0, rs*hR, s*rot, tip_r)
                S = D if kind == 'solid' else D - D.buffer(-rs*w, join_style=1)
            m = (m - D.buffer(gap)) | S
        return m
    if k:
        m = affinity.translate(affinity.scale(build(3000), k, k, origin=(0, 0)), 512, 512)
        return m & box(-20, -20, 1044, 1044)
    return bleed(build(d + rs), build(3000), target=target)
