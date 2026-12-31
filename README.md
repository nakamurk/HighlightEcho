# HighlightEcho - 英単語 読み上げ＆発音チェック単語帳

書籍や記事のハイライト箇所から抽出した英単語・フレーズを、音声合成（Text-to-Speech）による読み上げと、Web Speech API によるマイク発音チェックで学習できるWeb単語帳アプリです。

## ファイル構成

* `index.html`: 単語帳アプリ本体（ブラウザで直接開いて動作）
* `vocab.json`: 書籍メタ情報および単語データ
* `merge_vocab.py`: 複数の単語JSONファイルを重複排除して1つの `vocab.json` に統合するPythonスクリプト
* `sample/`: プリセット用JSONファイルを格納するフォルダ
  * `sample/presets.json`: 右側プリセットメニューに一覧表示するための定義ファイル（任意）
  * `sample/vocab.json`, `sample/vocab_p34.json`, `sample/vocab_p35.json`, `sample/vocab_p36.json` など

## 主な機能と操作方法

* **常時表示ヘッダー & 見出し語インクリメンタル検索**:
  * ヘッダーは画面上部に常時固定表示され、書籍メタ情報とステータスバーはスクロール時に隠れます。
  * **検索窓（見出し語のみ対象）**: 文字を入力するごとに、**見出し語（`word`）のみ**を対象にリアルタイムで候補が絞り込まれます（日本語訳・例文・ページ番号は検索対象外です）。
  * **検索モード切替トグル（`前方` / `部分`）**:
    * **`前方`（デフォルト）**: 見出し語の先頭一致で絞り込みます。
    * **`部分`**: 見出し語の部分一致で絞り込みます。
* **左側 A-Z インデックスバー（`Shift` + `←` で開閉）**:
  * **文字クリック（A〜Z）**: 該当する頭文字から始まる最初の単語カードへスムーズにジャンプします。
  * **`Shift` + クリック（A〜Z）**: その頭文字で始まる単語のみにリストを絞り込み表示します（再クリックまたは「絞り込み解除」で全件表示に戻ります）。
  * **右端の単語数バッジクリック または `Alt` + クリック**: 左インデックス内にその頭文字の単語リストをネスト展開・収納します（展開された単語をクリックすると該当カードへ直接移動します）。
  * **`Shift` + `←`（左矢印キー）**: 左側の A-Z インデックスバー全体の開閉（トグル）を行います。
* **右側 プリセットメニュー（`Shift` + `→` で開閉）**:
  * `sample/` フォルダ内のJSONファイルをプリセット一覧として表示し、**「📥 ロードする」**ボタンから即座に単語帳へ読み込めます。
  * `sample/presets.json` を配置しておくと、プリセット一覧を自動で読み込みます。
  * ローカル環境（`file://`）で直接開いている場合は、メニュー下部の**「📁 sampleフォルダを選択して追加」**から `sample` フォルダを選択するとフォルダ内の全JSONをプリセット登録できます。
  * **`Shift` + `→`（右矢印キー）**: 右側のプリセットメニュー全体の開閉（トグル）を行います。
* **音声読み上げ & 発音チェック**:
  * **🔊 単語を聞く / 🔈 例文を聞く**: ブラウザの英語音声合成で発音を確認できます。
  * **🎤 発音チェック**: マイクに向かって単語または例文を発音すると、音声認識結果と正誤判定を表示します（Google Chrome / Microsoft Edge 推奨）。

## 今後の実装予定（Future Features）

* **正規表現検索（Regex Search）**: 検索窓で見出し語を正規表現パターン（例: `^a.*e$`, `ing$`）で柔軟にフィルタリングする機能

## `vocab.json` のデータ形式

```json
{
  "meta": {
    "title": "How to Read a Book",
    "authors": ["Mortimer J. Adler", "Charles Van Doren"],
    "url": "",
    "source_files": ["image_Ysa8XY.png"],
    "updated_at": "2026-12-31"
  },
  "words": [
    {
      "page": "p.32",
      "word": "simultaneously",
      "ipa": "/ˌsaɪməlˈteɪniəsli/",
      "meaning": "同時に",
      "context": "perform both steps simultaneously"
    }
  ]
}
```

## 複数JSONファイルのマージ方法（`merge_vocab.py`）

新しく抽出したページごとのJSONファイルを既存の `vocab.json` に統合するには、以下のコマンドを実行します（Python 3 標準ライブラリのみで動作）。

```bash
python merge_vocab.py vocab.json vocab_p36.json -o vocab.json
```

メタ情報を上書き・追加したい場合はオプションを指定できます。

```bash
python merge_vocab.py vocab.json vocab_p36.json -o vocab.json \
  --title "How to Read a Book" \
  --author "Mortimer J. Adler" \
  --author "Charles Van Doren" \
  --url "https://example.com/"
```

---

## 新しいページ画像から同じ形式のJSONを生成するためのプロンプト

次回以降、新しいページの画像をアップロードして単語JSONを生成する際は、以下のプロンプトをコピーして使用してください。

```text
添付した書籍ページの画像から、黄色くハイライトされた英単語・フレーズを上から順にすべて抽出し、以下の仕様でJSONファイルを出力してください。

【抽出・整形ルール】
1. 行末のハイフンによる改行分断（例: re-ferred → referred）は元の正しいスペルに結合すること。
2. 文脈（品詞や用法）に即したアメリカ英語のIPA発音記号（/ ... /）を付与すること。
3. 文脈に合った自然な日本語訳を付与すること。
4. 画像内の該当箇所から短い英文フレーズを抜き出して context に設定すること。
5. ページ番号を "p.XX" 形式で page に設定すること。

【出力JSONスキーマ】
{
  "meta": {
    "title": "How to Read a Book",
    "authors": ["Mortimer J. Adler", "Charles Van Doren"],
    "url": "",
    "source_files": ["アップロードした画像ファイル名"],
    "updated_at": "YYYY-MM-DD"
  },
  "words": [
    {
      "page": "p.XX",
      "word": "英単語またはフレーズ",
      "ipa": "/発音記号/",
      "meaning": "日本語訳",
      "context": "画像内の該当する短い英文フレーズ"
    }
  ]
}
```
