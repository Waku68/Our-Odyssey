# アプリのアイコン（ホーム画面）

2026年12月に帆船から置きかえたアイコンと、そのとき検討した案の作り方。
**どのセッションでも同じものが作れる**ように、形はすべてここのスクリプトから作る（手で描いたものはない）。

- `designs/*.svg` … 各案の完成形（角丸つきの見本）。これ自体が正解の図。
- `designs/sheet.png` … 全案の一覧（角丸・60px・29px）。
- `designs.py` … 案の一覧（名前・色・組み合わせ）。**新しい案はここに足す。**
- `lib.py` `flat.py` `ooo.py` `heart.py` `vwing.py` … 形の部品（円・線・翼などを shapely で足し引き）。

## 使い方

Python の `shapely` と `Pillow`、Node の `playwright`（Chromium）を使う。

```sh
pip install shapely pillow        # 入っていなければ
cd tools/icon
python3 make.py list              # 案の一覧
python3 make.py svg               # designs/*.svg を作りなおす
python3 make.py sheet             # designs/sheet.png を作りなおす
python3 make.py icons E-dusk-frame-over   # この案で assets のアイコン3枚を書きかえる
```

`icons` のあとは、`index.html` と `manifest.webmanifest` にあるアイコンの `?v=` を1つ上げる（`.png?v=5` → `6`）。
`.js` `.css` の `?v=` とは別の番号。

## 案の名前

| 名前 | 中身 |
|---|---|
| `ooo` | 一本線 + o●o（エンジン・胴体・エンジン）、白地に紺。**いま assets に入っている** |
| `heart` / `heart-thicker` | エンジンをハートにしたもの（縁の太さちがい） |
| `E` / `F` | 正面の飛行機 / バンクした飛行機（V の翼 + 胴体 + 尾翼）。一番大きく、翼の先がはみ出す |
| `E-pink-navy` `E-navy-white` `E-navy-pink` | E の色ちがい（地 × 飛行機） |
| `E-sky` | 紺→ピンクの空のグラデに白い飛行機 |
| `E-dusk` | ピンク→水色のグラデに紺の飛行機 |
| `E-dusk-outline` | E-dusk + 飛行機に白い縁 |
| `E-dusk-frame` / `-frame-over` / `-frame-outline` | E-dusk + アイコン全体に白い枠（翼が枠の下 / 上 / 飛行機の縁つき） |

## 決まっていること

- 色：紺 `#16204F`、ピンク `#F2C4CE`、水色 `#BFDDF5`、濃いピンク `#F74D7E`。
- assets に書き出すときは四角のまま（角は iPhone・Android が丸める）。見本だけ角丸（半径 22.5%）。
- 確認は 29px でも形が読めるか。細い線やすき間は小さいとつぶれる。
