# 英単語 読み上げ＆発音チェック単語帳

書籍や記事から抽出した英単語・フレーズを、ブラウザ上で**音声読み上げ（Web Speech API）**および**マイク発音チェック**できる静的Webアプリケーションです。

## ファイル構成

```text
.
├── index.html       # 単語帳アプリ本体（HTML / CSS / JS）
├── vocab.json       # 単語データおよび書籍メタ情報
├── merge_vocab.py   # 複数の単語JSONを統合・重複排除するPythonスクリプト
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

---

## 新しいページから単語JSONを出力するためのプロンプト例

次回以降、新しいページの画像をアップロードして `vocab.json` 用のデータを生成する際は、以下のプロンプトをそのままコピーして使用できます。

```text
アップロードした画像の黄色いハイライト部分の英単語・フレーズについて、以下の仕様でJSONファイルを生成してください。
改行（ハイフンによる単語の分割など）が含まれる場合は1つの単語に結合してください。

【出力形式】
- ファイル名: vocab_pXX.json（XXは画像のページ番号）
- 文字コード: UTF-8
- JSON構造:
{
  "meta": {
    "title": "How to Read a Book",
    "authors": [
      "Mortimer J. Adler",
      "Charles Van Doren"
    ],
    "url": "",
    "source_files": [
      "（アップロードした画像のファイル名）"
    ],
    "updated_at": "（今日の日付 YYYY-MM-DD）"
  },
  "words": [
    {
      "page": "p.XX",
      "word": "英単語またはフレーズ",
      "ipa": "/アメリカ英語の発音記号/",
      "meaning": "文脈に即した日本語訳",
      "context": "画像内の該当箇所を含む短い英文フレーズ"
    }
  ]
}
```
