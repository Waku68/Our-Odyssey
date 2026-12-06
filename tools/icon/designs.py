"""アイコン案の一覧。どれも 1024×1024 の SVG 文字列を返す。
rounded=True は角丸つき（見本用）、False は四角（assets に書き出す用。角は OS が丸める）。"""
import sys, os, itertools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import box
from lib import path_d
from ooo import ooo, bleed
from heart import mark as heart_mark
from vwing import vwing3, fitc

NAVY, PINK, WHITE, ACCENT = '#16204F', '#F2C4CE', '#FFFFFF', '#F74D7E'
SKY, BLUE = '#BFDDF5', '#2F5BD8'
_n = itertools.count()

def page(paths, bg=WHITE, grad=None, rounded=True, frame=0, frame_front=False):
    """paths: [(geometry, color)] を下から順に。grad=(上の色, 下の色)。frame=白い外枠の太さ。"""
    k = next(_n); rx = 230 if rounded else 0
    defs = f'<clipPath id="c{k}"><rect width="1024" height="1024" rx="{rx}"/></clipPath>'
    fill = bg
    if grad:
        defs += (f'<linearGradient id="g{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{grad[0]}"/>'
                 f'<stop offset="1" stop-color="{grad[1]}"/></linearGradient>')
        fill = f'url(#g{k})'
    body = ''.join(f'<path d="{path_d(g)}" fill="{c}" fill-rule="evenodd"/>' for g, c in paths)
    fr = (f'<rect x="{frame/2}" y="{frame/2}" width="{1024-frame}" height="{1024-frame}" rx="{230-frame/2}" '
          f'fill="none" stroke="#fff" stroke-width="{frame}"/>') if frame else ''
    body = fr + body if frame_front else body + fr
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">'
            f'<defs>{defs}</defs><g clip-path="url(#c{k})"><rect width="1024" height="1024" fill="{fill}"/>{body}</g></svg>')

CLIP = box(-20, -20, 1044, 1044)

# ---- 1. 一本線 + o●o（2026-12 に採用して assets に入っているもの）
def g_ooo(rm=118, kinds=('ring', 'dot', 'ring'), order=('front', 'merge', 'front'), hole=0.5, rs=118, t0=70, target=930):
    d = rs + rm + 52
    p = dict(t0=t0, d=d, r=(rs, rm, rs), kinds=kinds, order=order, hole=hole)
    return bleed(ooo(**{**p, 'L': d + rs}), ooo(**{**p, 'L': 3000}), target=target)

# ---- 2. ハートのエンジン（「bigger still」の縁を太くして、真ん中に寄せたもの）
def g_heart(w=0.58, sp=-10):
    return heart_mark(hR=2.15, w=w, sp=sp, k=0.814)

# ---- 3. 正面の飛行機 E / バンク F（V の翼 + 胴体 + 尾翼）。target=1180 は「一番でかい」= 翼の先がはみ出す
_base = dict(span=440, rise=250, t0=100, t1=36, f=0.48, r=100, drop=1.06, hole=0.52, gap=14)
_sh = dict(_base, rise=130, fus=92, fin=150, f=0.5, drop=1.0)
def g_E(target=1180): return fitc(vwing3(**_sh), target=target) & CLIP
def g_F(target=1180): return fitc(vwing3(**{**_sh, 'tilt': -14, 'near': 1.25}), target=target) & CLIP
def outline(g, w): return g.buffer(w, quad_segs=32) & CLIP

DESIGNS = {
    # 名前: (説明, 作る関数(rounded) -> SVG)
    'ooo':              ('一本線 + o●o、白地に紺（いま assets に入っている）', lambda r: page([(g_ooo(), NAVY)], rounded=r)),
    'heart':            ('ハートのエンジン（even thicker・closer）', lambda r: page([(g_heart(), NAVY)], rounded=r)),
    'heart-thicker':    ('ハートのエンジン（thicker・closer）', lambda r: page([(g_heart(w=0.46), NAVY)], rounded=r)),
    'E':                ('正面の飛行機・一番でかい、白地に紺', lambda r: page([(g_E(), NAVY)], rounded=r)),
    'F':                ('バンクの飛行機・一番でかい、白地に紺', lambda r: page([(g_F(), NAVY)], rounded=r)),
    'E-pink-navy':      ('E ピンク地に紺', lambda r: page([(g_E(), NAVY)], bg=PINK, rounded=r)),
    'E-navy-white':     ('E 紺地に白', lambda r: page([(g_E(), WHITE)], bg=NAVY, rounded=r)),
    'E-navy-pink':      ('E 紺地にピンク', lambda r: page([(g_E(), PINK)], bg=NAVY, rounded=r)),
    'E-sky':            ('E 空のグラデ（紺→ピンク）に白', lambda r: page([(g_E(), WHITE)], grad=(NAVY, PINK), rounded=r)),
    'E-dusk':           ('E ピンク→水色のグラデに紺（色違い表の右下）', lambda r: page([(g_E(), NAVY)], grad=(PINK, SKY), rounded=r)),
    'E-dusk-outline':   ('E-dusk + 飛行機に白い縁（medium）', lambda r: page([(outline(g_E(), 22), WHITE), (g_E(), NAVY)], grad=(PINK, SKY), rounded=r)),
    'E-dusk-frame':     ('E-dusk + アイコン全体に白い枠（medium）', lambda r: page([(g_E(), NAVY)], grad=(PINK, SKY), rounded=r, frame=34)),
    'E-dusk-frame-over':('E-dusk + 白い枠（medium）、翼が枠の上を通る', lambda r: page([(g_E(), NAVY)], grad=(PINK, SKY), rounded=r, frame=34, frame_front=True)),
    'E-dusk-frame-outline': ('E-dusk + 白い枠（medium）+ 飛行機の白い縁', lambda r: page([(outline(g_E(), 22), WHITE), (g_E(), NAVY)], grad=(PINK, SKY), rounded=r, frame=34)),
}
