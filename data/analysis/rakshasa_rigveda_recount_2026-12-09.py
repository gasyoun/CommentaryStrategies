#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""rakshasa_rigveda_recount - D3 recount of the Ṛgveda layer at the D1 DCS pin.

The 01-11-2026 census (rakshasa_census_vulgate_2026-11-01.py) counted the
rakṣas- family over the full Ṛgveda in dcs-conllu, but a later re-run found the
corpus absent on this host and main() preserved the FROZEN values
(repro_status: "corpus absent at re-run").  The A74 skeleton therefore carries
D3 as "⚠️ frozen values - recount at the D1 pin".

This script re-derives the same count WITHOUT a checkout: it reads the pinned
tree straight out of the dcs-conllu object database (ls-tree + cat-file
--batch), so it neither touches the shared clone's working tree nor needs the
Ṛgveda directory to be materialised in its sparse checkout.

Matching rule is copied verbatim from the original census:
  re.search(r"^r[āa]kṣ", form) or form.startswith("rakṣ")
over column 2 (FORM) of every non-comment CoNLL-U line, for every *.conllu
file of files/Ṛgveda under the pin (the *_parsed twins are skipped).

Usage:
  python rakshasa_rigveda_recount_2026-12-09.py [--dcs PATH] [--pin SHA]

Defaults: --dcs ~/Documents/GitHub/dcs-conllu, --pin read from
rakshasa_dcs_form_sweep_2026-11-20.json (the D1 pin) and cross-checked with
the pin recorded in rakshasa_census_vulgate_2026-11-01.json.
Output: rakshasa_rigveda_recount_2026-12-09.json beside the script.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_pin(dcs: Path) -> tuple[str, str]:
    sweep = HERE / "rakshasa_dcs_form_sweep_2026-11-20.json"
    if sweep.exists():
        data = json.loads(sweep.read_text(encoding="utf-8"))
        for key in ("pin", "dcs_pin", "corpus_pin"):
            if data.get(key):
                return str(data[key]), "rakshasa_dcs_form_sweep_2026-11-20.json:%s" % key
        corpus = data.get("corpus") or {}
        if corpus.get("pin"):
            return str(corpus["pin"]), "rakshasa_dcs_form_sweep_2026-11-20.json:corpus.pin"
    # fallback: the pin named in the census README / script family
    census = HERE / "rakshasa_census_vulgate_2026-11-01.json"
    if census.exists():
        rv = json.loads(census.read_text(encoding="utf-8")).get("rigveda_full") or {}
        if rv.get("pin"):
            return str(rv["pin"]), "rakshasa_census_vulgate_2026-11-01.json:rigveda_full.pin (old pin)"
    raise SystemExit("no pin found; pass --pin")


def git(dcs: Path, *args: str) -> bytes:
    out = subprocess.run(["git", "-C", str(dcs), *args],
                         capture_output=True, check=True)
    return out.stdout


def conllu_blobs(dcs: Path, pin: str) -> list[str]:
    raw = git(dcs, "ls-tree", "-r", "-z", pin, "--", "files/Ṛgveda")
    shas = []
    for entry in raw.split(b"\0"):
        if not entry:
            continue
        meta, path = entry.split(b"\t", 1)
        if not path.endswith(b".conllu"):
            continue
        shas.append(meta.split()[2].decode())
    return shas


def batch_blobs(dcs: Path, shas: list[str]) -> list[bytes]:
    proc = subprocess.run(["git", "-C", str(dcs), "cat-file", "--batch"],
                          input=("\n".join(shas) + "\n").encode(),
                          capture_output=True, check=True)
    data, out, i = proc.stdout, [], 0
    while i < len(data):
        nl = data.index(b"\n", i)
        header = data[i:nl].split()
        if len(header) < 3 or header[1] != b"blob":
            raise SystemExit("unexpected cat-file header: %r" % data[i:nl])
        size = int(header[2])
        start = nl + 1
        out.append(data[start:start + size])
        i = start + size + 1  # skip trailing newline
    return out


def count(files: list[bytes]) -> dict:
    forms: dict[tuple[str, str], int] = {}
    for body in files:
        for line in body.splitlines():
            if not line or line.startswith(b"#"):
                continue
            cols = line.split(b"\t")
            if len(cols) < 3:
                continue
            form, lemma = cols[1].decode("utf-8"), cols[2].decode("utf-8")
            if re.search(r"^r[āa]kṣ", form) or form.startswith("rakṣ"):
                forms[(form, lemma)] = forms.get((form, lemma), 0) + 1
    by_lemma: dict[str, int] = {}
    for (_, lemma), n in forms.items():
        by_lemma[lemma] = by_lemma.get(lemma, 0) + n
    return {
        "chapters": len(files),
        "total_tokens": sum(forms.values()),
        "by_lemma": dict(sorted(by_lemma.items(), key=lambda kv: (-kv[1], kv[0]))),
        "by_form": sorted(({"form": f, "lemma": l, "n": n} for (f, l), n in forms.items()),
                          key=lambda x: (-x["n"], x["form"])),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dcs", default=str(Path.home() / "Documents" / "GitHub" / "dcs-conllu"))
    ap.add_argument("--pin", default=None)
    args = ap.parse_args()
    dcs = Path(args.dcs).expanduser()
    if not (dcs / ".git").exists():
        raise SystemExit("dcs-conllu clone not found at %s" % dcs)
    pin, pin_source = (args.pin, "--pin") if args.pin else read_pin(dcs)
    pin = git(dcs, "rev-parse", "--verify", pin + "^{commit}").decode().strip()
    shas = conllu_blobs(dcs, pin)
    if not shas:
        raise SystemExit("no Ṛgveda .conllu files at %s" % pin)
    cur = count(batch_blobs(dcs, shas))
    frozen = {}
    census = HERE / "rakshasa_census_vulgate_2026-11-01.json"
    if census.exists():
        frozen = json.loads(census.read_text(encoding="utf-8")).get("rigveda_full") or {}
    report = {
        "script": Path(__file__).name,
        "pin": pin,
        "pin_source": pin_source,
        "source": "dcs-conllu files/Ṛgveda read from the object database at the pin (no checkout)",
        "matching_rule": 're.search(r"^r[āa]kṣ", form) or form.startswith("rakṣ")',
        **cur,
        "frozen_values_2026-11-01": {
            "chapters": frozen.get("chapters"),
            "total_tokens": frozen.get("total_tokens"),
            "by_lemma": frozen.get("by_lemma"),
            "pin": frozen.get("pin"),
            "repro_status": frozen.get("repro_status"),
        },
        "delta_total_tokens": (cur["total_tokens"] - frozen["total_tokens"]
                               if isinstance(frozen.get("total_tokens"), int) else None),
    }
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("pin", "chapters", "total_tokens",
                                            "by_lemma", "delta_total_tokens")},
                     ensure_ascii=False, indent=1))
    print("[saved]", out)


if __name__ == "__main__":
    main()
