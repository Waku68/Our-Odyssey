"""アイコン案を作りなおす。
  python3 make.py list                 案の一覧
  python3 make.py svg  [名前...]       designs/<名前>.svg を書く（名前なし＝全部）
  python3 make.py sheet                designs/sheet.png に全案の見本（角丸・60px・29px）を並べる
  python3 make.py icons <名前>         assets/icon-512.png・icon-192.png・apple-touch-icon.png を書きかえる
"""
import sys, os, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from designs import DESIGNS
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))

def shot(html, out, w, h):
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(html); p = f.name
    subprocess.run(['node', os.path.join(HERE, 'render.js'), p, out, str(w), str(h)], check=True)
    os.unlink(p)

def sized(svg, s): return svg.replace('width="1024" height="1024"', f'width="{s}" height="{s}"', 1)

def main(a):
    cmd = a[0] if a else 'list'
    if cmd == 'list':
        for k, (d, _) in DESIGNS.items(): print(f'{k:24} {d}')
    elif cmd == 'svg':
        for k in (a[1:] or DESIGNS):
            open(os.path.join(HERE, 'designs', f'{k}.svg'), 'w').write(DESIGNS[k][1](True)); print('designs/' + k + '.svg')
    elif cmd == 'sheet':
        cells = ''.join(f'<div><b>{k}</b><br>{sized(f(True), 220)}<div class=r>{sized(f(True), 60)}{sized(f(True), 29)}</div></div>'
                        for k, (d, f) in DESIGNS.items())
        n = len(DESIGNS); rows = (n + 3)//4
        shot('<!doctype html><meta charset=utf-8><style>body{margin:0;padding:20px;background:#EDEAE8;font:700 15px system-ui;color:#16204F}'
             '.g{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}.r{display:flex;gap:8px;align-items:flex-end;margin-top:6px}svg{display:block}</style>'
             f'<div class=g>{cells}</div>', os.path.join(HERE, 'designs', 'sheet.png'), 1040, 40 + rows*350)
        print('designs/sheet.png')
    elif cmd == 'icons':
        from PIL import Image
        svg = DESIGNS[a[1]][1](False)
        for name, s in [('icon-512', 512), ('icon-192', 192), ('apple-touch-icon', 180)]:
            out = os.path.join(ROOT, 'assets', name + '.png')
            shot('<!doctype html><style>body{margin:0}svg{display:block}</style>' + sized(svg, s), out, s, s)
            Image.open(out).convert('RGB').save(out, optimize=True); print('assets/' + name + '.png')
        print('index.html と manifest.webmanifest のアイコンの ?v= を1つ上げること')
    else:
        print(__doc__)

if __name__ == '__main__': main(sys.argv[1:])
