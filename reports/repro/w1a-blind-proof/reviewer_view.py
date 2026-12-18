#!/usr/bin/env python3
"""Disposable proof only; no sorting, sampling, persistence, or export."""
import argparse
from html import escape
import json
from pathlib import Path
import re

FORMAT = "w1a-blind-proof/1"


def exact_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def decode(raw):
    return json.loads(raw.decode("utf-8"), object_pairs_hook=exact_object)


def render(manifest_bytes, records_bytes):
    manifest = decode(manifest_bytes)
    if not isinstance(manifest, dict) or set(manifest) != {"format", "card_ids"}:
        raise ValueError("manifest fields must be format and card_ids")
    if manifest["format"] != FORMAT:
        raise ValueError("unsupported manifest format")
    ids = manifest["card_ids"]
    if (not isinstance(ids, list) or len(ids) != 133
            or any(not isinstance(i, str) or not re.fullmatch(r"R[0-9]{3}", i) for i in ids)
            or len(set(ids)) != 133):
        raise ValueError("expected 133 unique neutral IDs")
    records = decode(records_bytes)
    if not isinstance(records, list) or len(records) != len(ids):
        raise ValueError("record count differs from manifest")
    parts = ['<!doctype html>', '<html lang="ru"><meta charset="utf-8">',
             '<title>Карточки для проверки</title>', '<main>']
    for expected, row in zip(ids, records):
        if not isinstance(row, dict) or set(row) != {"review_id", "text"}:
            raise ValueError("record fields must be review_id and text")
        if row["review_id"] != expected:
            raise ValueError("record IDs or order differ from manifest")
        if not isinstance(row["text"], str):
            raise ValueError("display text must be a string")
        # Refuse malformed scalar values rather than emit a partially valid document.
        row["text"].encode("utf-8")
        parts.append(f"<article><h2>{escape(expected)}</h2><pre>{escape(row['text'])}</pre></article>")
    return ("\n".join(parts + ["</main>", "</html>"]) + "\n").encode("utf-8")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("manifest", type=Path)
    p.add_argument("records", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    try:
        rendered = render(a.manifest.read_bytes(), a.records.read_bytes())
        with a.output.open("xb") as out:
            out.write(rendered)
    except (OSError, ValueError) as exc:
        # Never echo incoming field values, contents, or parser excerpts.
        p.exit(1, f"FAIL: {type(exc).__name__}; no review view accepted\n")


if __name__ == "__main__":
    main()
