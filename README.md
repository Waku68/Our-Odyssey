# Our Odyssey

ふたりの思い出と記念日をまとめるサイト。

- 見た目のコード：このリポジトリ（GitHub Pages で公開）
- 写真や文章：Supabase（ログインした2人だけが読み書きできる）

`js/config.js` の Supabase 欄が空のあいだは **お試しモード** で動きます。書いた内容はその端末のブラウザにだけ保存され、もう一人とは共有されません。

## できること

- 付き合った日からの日数（開くたびに自動で計算）、月ごとの記念日カウントダウン
- 記念日の日は、ホームの写真にテープ（記念日1つにつき1本）
- その日の日数を画像にして写真に保存（ホーム右上の SAVE。記念日はテープつき）
- 過ごした場所（地図つき）／好きなもの／行きたいところ／贈ったもの・もらったもの／嫌いなもの
- 行きたいところの「行った！」→ 過ごした場所へ移動
- 価値観：同じお題にふたりそれぞれの答えを並べる
- LIKES などのボード：カードを動かして並べられる。ボードごとの SIZE で横幅（画面の1〜3倍）と高さ（1〜8段・自動）、設定でコルクと画鋲・ホワイトボードと磁石をえらべる（その端末だけ）
- 記念日を足す、年表
- メンタルの記録（本人だけに見える）と折れ線グラフ
- 自分だけの写真（MORE > Secret）：載せた本人にしか見えないお気に入りの写真
- 見える範囲のしるし：🔒「自分だけ」（相手には見えない）と、点線の「この端末だけ」（ほかの端末や相手には残らない）。しるしのないものはふたりで共有。設定も「ふたりで共有／この端末だけ／アカウント」に分けて並べている
- 写真は載せたい項目にだけ（過ごした場所・行きたいところは何枚でも）。投稿への「ひとこと」
- 記念日の朝の通知（設定でオン・オフ）、バックアップの保存と、消えた記録の復元

## 本番にする手順

### 1. Supabase を用意する

1. https://supabase.com でアカウントを作り、新しいプロジェクトを作る（Region は Tokyo）。
2. SQL Editor に `supabase/schema.sql` をぜんぶ貼って実行する。（前に実行したデータベースに「自分だけの写真」を足すときは、`supabase/secret.sql` だけを実行する）
3. Authentication > Users > Add user で、2人分を作る（Auto Confirm User にチェック）。Email には `ログイン名@waku68.github.io`（例：`waku@waku68.github.io`）を入れる。サイトでは `waku` とパスワードだけでログインできる。
4. Authentication の設定で「Allow new users to sign up」をオフにする。**これをしないと、URLを知った他人が登録して中身を読めてしまいます。**
5. Project Settings > API にある Project URL と anon public key を `js/config.js` に入れる。

### 2. 通知を使えるようにする

1. 公開したサイトの `tools/vapid.html` を開いて鍵を作る。公開鍵を `js/config.js` の `VAPID_PUBLIC_KEY` に入れる。
2. Edge Functions で `notify` という名前の関数を作り、`supabase/functions/notify/index.ts` の中身を貼ってデプロイする。「Verify JWT」はオフにする。
3. Edge Functions > Secrets に次を入れる。
   - `VAPID_PUBLIC_KEY` / `VAPID_PRIVATE_KEY`：手順1で作った鍵
   - `VAPID_SUBJECT`：`mailto:自分のメールアドレス`
   - `CRON_SECRET`：自分で決めた長いランダムな文字列
   - `START_DATE`：`2023-01-28`
4. Database > Extensions で `pg_cron` と `pg_net` を有効にする。
5. `supabase/cron.sql` の `<プロジェクトID>` と `<CRON_SECRET>` を書きかえて SQL Editor で実行する。
6. それぞれのスマホでサイトを開き、設定 > 記念日の通知 をオンにする。iPhone は Safari の共有ボタンから「ホーム画面に追加」して、そのアイコンから開いてオンにする。

通知が届く日：月ごとの記念日、100日ごと、足した記念日の当日・◯年・100日ごと。時刻は朝8時ごろ。

### 3. Likes の曲をえらべるようにする

Likes の種類を「曲」にすると、「どの曲？」の欄でさがした曲を試聴してえらべる。えらんだ曲は記録といっしょに保存され、ふたりとも同じ曲を聴ける。

1. SQL Editor に `supabase/song.sql` を貼って実行する（えらんだ曲を覚えておく欄を足す）。**サイトを更新する前に**やっておくこと。やっていないと、曲をえらんで保存したときにエラーになる。
2. iPhone の Safari からは Apple Music の検索を直接読めない（ミュージックのアプリへ飛ばされる）ので、Supabase に代わりに呼んでもらう。Edge Functions で `songs` という名前の関数を作り、`supabase/functions/songs/index.ts` の中身を貼ってデプロイする。「Verify JWT」はオンのまま。Secrets はいらない。

これがないと、iPhone では予備の Deezer でさがすことになり、日本の曲はほとんど見つからない（同じ名前の知らない曲が出る）。

### 4. Values のお題を、ふたりどちらでもなおす・消せるようにする

SQL Editor に `supabase/values.sql` を貼って実行する。相手も答えたお題の RENAME（名前をなおす）と DELETE TOPIC（お題ごと消す）が使えるようになる。相手の答えは、お題の名前しか変えられない（答えの文はデータベースの側で守る）。やっていなくても壊れはせず、「書いた本人だけ」のエラーで止まって何も変わらない。

### 5. 場所に写真を何枚もつけられるようにする

SQL Editor に `supabase/photos.sql` を貼って実行する（ほかの写真を覚えておく欄を足す）。**サイトを更新する前に**やっておくこと。やっていないと、過ごした場所・行きたいところで「ほかの写真」を足して保存したときにエラーになる（足さなければ今までどおり保存できる）。

### 気をつけること

- Supabase の無料プランは、1週間使われないとプロジェクトが一時停止します。停止したら管理画面から再開できます。
- 秘密鍵（`VAPID_PRIVATE_KEY`）、`CRON_SECRET`、service role key はこのリポジトリに置かないこと。anon key と VAPID の公開鍵は置いて大丈夫です。
- `assets/` のチューリップの写真は仮のものです。自分たちで撮った写真か、利用が許可されている素材に差し替えてください。

## つくり

ビルドなしの静的サイト。`index.html` / `css/style.css` / `js/` / `sw.js`（通知の受け取りと、オフライン用の控え）。

ホーム画面のアイコン（`assets/icon-*.png` `apple-touch-icon.png`）は `tools/icon/` のスクリプトで作る。案の一覧と作りなおし方は `tools/icon/README.md`。

`js/` の中身：

| ファイル | 役割 |
|---|---|
| `app.js` | 入口。ページを登録して起動する |
| `shell.js` | 骨組み：読みこみ、タブと画面の切りかえ、相手の更新の取りこみ、オフラインの送信待ち、ログイン |
| `pages/` | 画面ごと：`home` `map` `mood` `more` `values` `anniv` `settings` |
| `entries.js` | 記録（場所・好きなもの・贈りもの など）の欄の決まり、カード、詳細、足す・なおす・消す |
| `forms.js` | ダイアログと入力フォーム（日付の帯、写真の欄など） |
| `places.js` `songs.js` `mood-chart.js` `photo-editor.js` `keepsake.js` | 地図と場所さがし／曲の試聴／気分のグラフ／写真の編集／日数の画像（SAVE）と記念日のテープ |
| `seen.js` `scope.js` | NEW! のしるし／見える範囲のしるし（自分だけ・この端末だけ） |
| `state.js` `store.js` | 読みこんだデータ／保存先（Supabase か、お試しモード） |
| `dom.js` `i18n.js` `dates.js` `cats.js` `photos.js` `theme.js` `ask.js` `config.js` | 小さな道具と設定 |

### 更新するとき（`?v=` の数字）

`index.html` と `js/` の中で `.js` `.css` についている `?v=73` は、スマホに新しいファイルを取りに行かせるための番号です。**全部同じ数字にそろえます**（一部だけちがうと、同じファイルが2回読みこまれて中身が食いちがいます）。何か変えたら、まとめて1つ上げます。

```sh
grep -rl '?v=' index.html js | xargs sed -i -E 's/\.(js|css)\?v=[0-9]+/.\1?v=74/g'
```

`js/` にファイルを足したときは、`index.html` の `modulepreload` の並びにも足します。

### 動作確認

`tests/` に、ヘッドレス Chrome で全画面と主な操作を流す確認用のスクリプトがあります（本物の Supabase にはつながりません）。使い方は `tests/README.md`。
