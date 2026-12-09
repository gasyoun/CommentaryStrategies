#!/usr/bin/env python3
"""ramayana_per_sarga_alignment - per-sarga CE <-> southern-vulgate mapping.

The Sundarakāṇḍa has a per-sarga alignment in
data/edition_comparison/book_summary.json (66 rows). This script derives the
same idea for the other kāṇḍas from the committed verse-level alignment files
(gitasupersite_kandas/<kanda>_gitasupersite_alignment.json), which pair the
critical edition (a_locus) with the southern vulgate / Gita Supersite
(b_locus).

For every CE sarga it reports:
  - the southern sarga its matched verses point to (mode, with its share);
  - accounted CE verses = matched pairs + CE-only verses;
  - southern-only verses of the mapped southern sarga;
  - a confidence ratio pairs / (pairs + a_only).

Limits (stated, not smoothed): the alignment files carry only variant and
one-sided verses, not the identical pairs, so the counts are accounted
verses, not the full verse totals of the summary; the mode mapping is a
correspondence, not a proof that sargas are one-to-one.

Usage:
  python ramayana_per_sarga_alignment.py [bala ayodhya ... | all]
Output: <kanda>_per_sarga_2026-12-09.json beside the input files.
"""

import itertools
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
IN_DIR = HERE.parent.parent / "data" / "edition_comparison" / "gitasupersite_kandas"
DATE = "2026-12-09"
sys.path.insert(0, str(HERE.parent.parent / "scripts"))
from sa_align import canon as _canon


def _tokens(text: str) -> set:
    """Character 5-grams of the space-free canon: robust to unspaced southern text."""
    s = _canon(text or "").replace(" ", "")
    return {s[i : i + 5] for i in range(max(0, len(s) - 4))}


def sarga_of(locus: str | None) -> int | None:
    if not locus:
        return None
    parts = locus.split(".")
    if len(parts) < 2 or not parts[1].isdigit():
        return None
    return int(parts[1])


def one_kanda(name: str, fill: bool = False) -> dict:
    src = IN_DIR / f"{name}_gitasupersite_alignment.json"
    if not src.exists():
        alt = sorted(IN_DIR.glob(f"{name}_vulgate_alignment_*.json"))
        if not alt:
            raise SystemExit(f"no alignment file for {name}")
        src = alt[-1]
    data = json.loads(src.read_text(encoding="utf-8"))
    ce: dict[int, dict] = {}
    a_sets: dict[int, set] = {}
    b_sets: dict[int, set] = {}
    b_only_by_sarga: Counter = Counter()
    for pair in data.get("variants", []):
        a_s = sarga_of(pair.get("a_locus"))
        b_s = sarga_of(pair.get("b_locus"))
        if a_s is None:
            continue
        row = ce.setdefault(a_s, {"pairs": 0, "a_only": 0, "b": Counter()})
        row["pairs"] += 1
        if b_s is not None:
            row["b"][b_s] += 1
        a_sets.setdefault(a_s, set()).update(_tokens(pair.get("a_text")))
        if b_s is not None:
            b_sets.setdefault(b_s, set()).update(_tokens(pair.get("b_text")))
    for item in data.get("a_only", []):
        a_s = sarga_of(item.get("locus"))
        if a_s is not None:
            ce.setdefault(a_s, {"pairs": 0, "a_only": 0, "b": Counter()})["a_only"] += 1
            a_sets.setdefault(a_s, set()).update(_tokens(item.get("text")))
    for item in data.get("b_only", []):
        b_s = sarga_of(item.get("locus"))
        if b_s is not None:
            b_only_by_sarga[b_s] += 1
            b_sets.setdefault(b_s, set()).update(_tokens(item.get("text")))
    rows = []
    for a_s in sorted(ce):
        row = ce[a_s]
        mapped, share = None, 0.0
        if row["b"]:
            mapped, n = row["b"].most_common(1)[0]
            share = round(n / row["pairs"], 3)
        denom = row["pairs"] + row["a_only"]
        rows.append(
            {
                "critical_sarga": a_s,
                "critical_verses_accounted": denom,
                "matched_pairs": row["pairs"],
                "critical_only": row["a_only"],
                "mapped_southern_sarga": mapped,
                "mapped_share": share,
                "confidence_pairs_over_accounted": (
                    round(row["pairs"] / denom, 3) if denom else 0.0
                ),
                "southern_only_verses_of_mapped_sarga": b_only_by_sarga.get(mapped, 0),
            }
        )
    # optional: fill pair-less sargas by token Jaccard inside the monotone bounds
    for r in rows:
        r["mapped_by"] = "pair-mode" if r["mapped_southern_sarga"] else None
    if fill:
        max_b = max(b_sets) if b_sets else 0
        prev = 0
        for idx, r in enumerate(rows):
            if r["mapped_southern_sarga"]:
                prev = r["mapped_southern_sarga"]
                continue
            nxt = next(
                (
                    x["mapped_southern_sarga"]
                    for x in rows[idx + 1 :]
                    if x["mapped_southern_sarga"]
                ),
                max_b + 1,
            )
            a = a_sets.get(r["critical_sarga"], set())
            best, bestj = 0.0, None
            for j in range(prev + 1, nxt):
                b = b_sets.get(j, set())
                if not a or not b:
                    continue
                jac = len(a & b) / len(a | b)
                if jac > best:
                    best, bestj = jac, j
            if bestj is not None and best >= 0.05:
                r["mapped_southern_sarga"] = bestj
                r["mapped_share"] = round(best, 3)
                r["mapped_by"] = "token-jaccard-fill"
                r["southern_only_verses_of_mapped_sarga"] = b_only_by_sarga.get(
                    bestj, 0
                )
                prev = bestj
    # monotonicity of the mode mapping: how often the mapped southern sarga decreases
    seq = [r["mapped_southern_sarga"] for r in rows if r["mapped_southern_sarga"]]
    inversions = sum(1 for x, y in itertools.pairwise(seq) if y < x)
    unmapped = [r["critical_sarga"] for r in rows if not r["mapped_southern_sarga"]]
    return {
        "script": Path(__file__).name,
        "kanda": name,
        "date": DATE,
        "source": str(src.relative_to(HERE.parent.parent)).replace("\\", "/"),
        "summary_source": data.get("summary"),
        "critical_sargas_seen": len(rows),
        "critical_sargas_without_southern_match": unmapped,
        "mapping_inversions": inversions,
        "southern_sargas_with_only_verses": sorted(b_only_by_sarga),
        "per_sarga": rows,
        "limits": (
            "alignment files carry variant and one-sided verses only, not identical pairs; "
            "counts are accounted verses, not full totals; the mode mapping is a "
            "correspondence, not a one-to-one proof"
        ),
    }


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    fill = "--fill-unmapped" in sys.argv[1:]
    names = args or ["bala"]
    if names == ["all"]:
        names = sorted(
            p.name.split("_gitasupersite_alignment")[0]
            for p in IN_DIR.glob("*_gitasupersite_alignment.json")
        )
    for name in names:
        report = one_kanda(name, fill=fill)
        if fill:
            report["fill_note"] = (
                "mapped_by=token-jaccard-fill: no variant pair exists; the southern sarga "
                "was chosen by character 5-gram Jaccard (space-free canon) inside the monotone bounds of the "
                "pair-mapped neighbours, and mapped_share holds that Jaccard"
            )
        out = IN_DIR / f"{name}_per_sarga_{DATE}.json"
        out.write_text(
            json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8"
        )
        print(
            f"{name}: CE sargas {report['critical_sargas_seen']}, "
            f"unmapped {len(report['critical_sargas_without_southern_match'])}, "
            f"inversions {report['mapping_inversions']} -> {out.name}"
        )


if __name__ == "__main__":
    main()
