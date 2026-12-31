# 英単語 読み上げ＆発音チェック単語帳

書籍や記事から抽出した英単語・フレーズを、ブラウザ上で**音声読み上げ（Web Speech API）**および**マイク発音チェック**できる静的Webアプリケーションです。  
サーバーサイド処理が不要なため、**GitHub Pages** でそのまま無料で公開・利用できます。

## ファイル構成

```text
.
├── bin/merge_vocab.py   # 複数の単語JSONを統合・重複排除するPythonスクリプト
├── index.html       # 単語帳アプリ本体（HTML / CSS / JS）
├── vocab.json       # 単語データおよび書籍メタ情報
└── README.md        # 本ドキュメント
```

## `vocab.json` のデータ構造

`meta` オブジェクトに書籍・出典のメタ情報を、`words` 配列に各単語のデータを格納します。

```json
{
  "meta": {
    "title": "How to Read a Book",
    "authors": [
      "Mortimer J. Adler",
      "Charles Van Doren"
    ],
    "url": "https://example.com/",
    "source_files": [
      "page32.png",
      "page33.png"
    ],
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

## JSONマージスクリプト (`merge_vocab.py`) の使い方

新しいページや章の単語JSONを追加した際、`merge_vocab.py` を使うと重複を排除しながら既存の `vocab.json` に統合できます（Python 3.9以上・標準ライブラリのみで動作）。

### 基本的なマージ
```bash
python merge_vocab.py -o vocab.json vocab.json new_page34.json
```

### メタ情報を指定・追記しながらマージ（アルファベット順ソート付き）
```bash
python merge_vocab.py -o vocab.json vocab.json new_page34.json \
  --title "How to Read a Book" \
  --author "Mortimer J. Adler" \
  --url "https://example.com/" \
  --source-file "page34.png" \
  --sort
```
