#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a74_a1_ramopakhyana_rakshavamsha.check_readme — числовой журнал заметки H8691.

Сверяет заметку a74_a1_ramopakhyana_rakshavamsha.README.md с JSON
a74_a1_ramopakhyana_rakshavamsha.json: каждое печатное число таблицы «Числовой журнал»
с ключом JSON, каждый локус заметки (`3.258.12a`, `Utt. 4.14a`) с множеством локусов
корпуса, каждую строку таблицы «Опорные высказывания» с statements.found, sha256 JSON —
с файлом. Ничего не считает заново и ничего не пишет.
Выход 0 — расхождений нет; 1 — есть расхождения (список на экране);
2 — JSON или заметка не прочитаны.

    python data/analysis/a74_a1_ramopakhyana_rakshavamsha.check_readme.py
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "a74_a1_ramopakhyana_rakshavamsha.json"
README_PATH = HERE / "a74_a1_ramopakhyana_rakshavamsha.README.md"

JOURNAL_ROW = re.compile(r"^\| *\d+ *\| *`?([0-9a-f]{64}|[0-9]+(?:\.[0-9]+)?)`? *\| *`([^`]+)` *\|")
# строка таблицы высказываний: первые две клетки — в обратных кавычках (ключ · локус)
STATEMENT_ROW = re.compile(r"^\| *`([^`]+)` *\| *`([^`]+)` *\|")
ALL_CITES = re.compile(r"(?<![\w.])(?:(?<!\d)(?:3\.\d+\.\d+[a-z]?)|(?:Utt\. \d+\.\d+[a-z]?))(?![\w])")


def lookup(doc, key):
    """Ключ вида a.b.c · len(a.b) · sha256. Ключ словаря может содержать пробелы и запятые."""
    key = key.strip()
    if key == "sha256":
        return hashlib.sha256(JSON_PATH.read_bytes()).hexdigest()
    m = re.fullmatch(r"len\((.+)\)", key)
    if m:
        return len(lookup(doc, m.group(1)))
    cur = doc
    for part in key.split("."):
        if not isinstance(cur, dict) or part not in cur:
            raise KeyError(key)
        cur = cur[part]
    return cur


def main():
    try:
        doc = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        readme = README_PATH.read_text(encoding="utf-8")
    except (OSError, ValueError) as exc:
        print(f"README check: не прочитано ({exc})")
        return 2
    bad, n_num, n_loc, n_stmt, seen_keys = [], 0, 0, 0, set()

    cites = {s["cite"] for p in doc["passages"].values() for s in p["sentences"]}
    for line in readme.splitlines():
        m = JOURNAL_ROW.match(line)
        if m:
            n_num += 1
            printed, key = m.group(1), m.group(2)
            try:
                value = lookup(doc, key)
            except KeyError:
                bad.append(f"число {printed}: ключа {key!r} нет в JSON")
                continue
            if isinstance(value, float):
                ok = float(printed) == value
            else:
                ok = printed == (str(value) if isinstance(value, int) else value)
            if not ok:
                bad.append(f"число {printed} ≠ JSON {value!r} ({key})")
            continue
        m = STATEMENT_ROW.match(line)
        if m:
            n_stmt += 1
            sk, cite = m.group(1), m.group(2)
            found = doc["statements"]["found"].get(sk)
            if not found:
                bad.append(f"высказывание {sk!r} нет в JSON")
                continue
            seen_keys.add(sk)
            if cite not in {h["cite"] for h in found}:
                bad.append(f"высказывание {sk!r}: локус {cite!r} ≠ JSON {[h['cite'] for h in found]}")
    # полнота: каждое высказывание JSON — в таблице заметки
    for sk in sorted(set(doc["statements"]["found"]) - seen_keys):
        bad.append(f"высказывание {sk!r} есть в JSON, нет в таблице заметки")
    # локусы: все вхождения в заметке (в обратных кавычках и без) — из корпуса
    for c in sorted(set(ALL_CITES.findall(readme))):
        n_loc += 1
        if c not in cites:
            bad.append(f"локус {c!r} — нет такого предложения в отрывках")
    if n_num == 0 or n_stmt == 0:
        bad.append("таблицы журнала/высказываний не найдены в заметке")
    print(f"README check: чисел {n_num} · локусов {n_loc} · высказываний {n_stmt} — "
          f"{len(bad)} расхождений")
    for b in bad:
        print("  РАСХОЖДЕНИЕ: " + b)
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
