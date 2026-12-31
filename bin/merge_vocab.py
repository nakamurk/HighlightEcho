#!/usr/bin/env python3
"""
複数の単語JSONファイルを重複排除しながら1つの vocab.json にマージするスクリプト。

使い方:
  python merge_vocab.py -o vocab.json part1.json part2.json
  python merge_vocab.py -o vocab.json data/*.json --title "How to Read a Book" --author "Mortimer J. Adler"
"""

import argparse
import json
from datetime import date
from pathlib import Path


def load_vocab_file(filepath: Path) -> tuple[dict, list[dict]]:
    with filepath.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list):
        return {}, data
    if isinstance(data, dict) and isinstance(data.get("words"), list):
        return data.get("meta", {}), data["words"]

    raise ValueError(f"Unsupported JSON structure in: {filepath}")


def merge_list_unique(base: list, incoming: list) -> list:
    result = list(base)
    for item in incoming:
        if item and item not in result:
            result.append(item)
    return result


def main():
    parser = argparse.ArgumentParser(description="Merge multiple vocabulary JSON files.")
    parser.add_argument("inputs", nargs="+", help="Input JSON file paths")
    parser.add_argument("-o", "--output", default="vocab.json", help="Output JSON file path (default: vocab.json)")
    parser.add_argument("--title", help="Override meta.title")
    parser.add_argument("--author", action="append", help="Add/override meta.authors (can be specified multiple times)")
    parser.add_argument("--url", help="Override meta.url")
    parser.add_argument("--source-file", action="append", help="Add to meta.source_files")
    parser.add_argument("--sort", action="store_true", help="Sort merged words alphabetically")
    args = parser.parse_args()

    merged_meta = {
        "title": "",
        "authors": [],
        "url": "",
        "source_files": [],
        "updated_at": date.today().isoformat(),
    }

    words_by_key: dict[tuple[str, str], dict] = {}
    ordered_keys: list[tuple[str, str]] = []

    for input_str in args.inputs:
        path = Path(input_str)
        if not path.exists():
            print(f"[WARN] File not found, skipping: {path}")
            continue

        meta, words = load_vocab_file(path)

        if meta.get("title") and not merged_meta["title"]:
            merged_meta["title"] = meta["title"]
        if meta.get("url") and not merged_meta["url"]:
            merged_meta["url"] = meta["url"]
        if isinstance(meta.get("authors"), list):
            merged_meta["authors"] = merge_list_unique(merged_meta["authors"], meta["authors"])
        if isinstance(meta.get("source_files"), list):
            merged_meta["source_files"] = merge_list_unique(merged_meta["source_files"], meta["source_files"])

        for w in words:
            word_text = str(w.get("word", "")).strip()
            if not word_text:
                continue
            page_text = str(w.get("page", "")).strip()
            key = (word_text.lower(), page_text.lower())

            if key not in words_by_key:
                words_by_key[key] = dict(w)
                ordered_keys.append(key)
            else:
                # 既存エントリを新しいデータで補完・更新
                for field, val in w.items():
                    if val:
                        words_by_key[key][field] = val

    if args.title is not None:
        merged_meta["title"] = args.title
    if args.author:
        merged_meta["authors"] = merge_list_unique(merged_meta["authors"], args.author)
    if args.url is not None:
        merged_meta["url"] = args.url
    if args.source_file:
        merged_meta["source_files"] = merge_list_unique(merged_meta["source_files"], args.source_file)

    merged_words = [words_by_key[k] for k in ordered_keys]
    if args.sort:
        merged_words.sort(key=lambda x: str(x.get("word", "")).lower())

    output_data = {
        "meta": merged_meta,
        "words": merged_words,
    }

    out_path = Path(args.output)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)

    print(f"Merged {len(merged_words)} words into {out_path}")


if __name__ == "__main__":
    main()
