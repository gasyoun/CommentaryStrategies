#!/usr/bin/env python3
"""align_edition_kanda - verse-level alignment CE vs southern vulgate, any kanda.

Generalizes the method of scripts/compare_editions.py (Sundarakāṇḍa) to a kāṇḍa
whose two texts are available locally:
  critical = GRETIL Baroda critical edition (ram_0K_u.htm)
  southern = data/valmiki_shlokas/kanda_K_*/sarga_*.json (Gita Supersite text)

Output schema is the one consumed by data/analysis/ramayana_per_sarga_alignment.py:
summary + variants[{a_locus,b_locus,a_text,b_text,similarity}] +
a_only[{locus,text}] + b_only[{locus,text}] + per_sarga_aligned.

Usage:
  python scripts/align_edition_kanda.py --kanda 6 \
      --ce <ram_06_u.htm> --south-dir data/valmiki_shlokas/kanda_6_yuddhakanda \
      --out data/edition_comparison/gitasupersite_kandas/yuddha_vulgate_alignment_2026-12-09.json

The similarity buckets in the summary are this script's own (near >= .9,
minor .7-.9, major < .7) - the older alignment files document no thresholds.
"""

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "scripts"))
from sa_align import backend as _align_backend
from sa_align import canon as norm

VERSE_HALF = r"{k}\.(\d+)\.(\d+)([ac])\s+(.+)"
MAX_BLOCK = 250
WINDOW = 15


def load_critical(path: Path, kanda: int) -> list[tuple[int, int, str]]:
    txt = path.read_text(encoding="utf-8", errors="replace")
    txt = re.sub(r"<[^>]+>", " ", txt)
    halves: dict[tuple[int, int], dict[str, str]] = {}
    order: list[tuple[int, int]] = []
    for line in txt.splitlines():
        m = re.search(VERSE_HALF.format(k=kanda), line.strip())
        if not m:
            continue
        s, v, half, body = (
            int(m.group(1)),
            int(m.group(2)),
            m.group(3),
            m.group(4).strip(),
        )
        key = (s, v)
        if key not in halves:
            halves[key] = {"a": "", "c": ""}
            order.append(key)
        halves[key][half] = body
    return [
        (s, v, (halves[(s, v)]["a"] + " " + halves[(s, v)]["c"]).strip())
        for (s, v) in order
    ]


def load_southern(dir_: Path, kanda: int) -> list[tuple[int, int, str]]:
    verses = []
    for f in sorted(dir_.glob("sarga_*.json")):
        for row in json.loads(f.read_text(encoding="utf-8")):
            vid = row.get("verse_id") or ""
            parts = vid.split(".")
            if len(parts) != 3 or not all(p.isdigit() for p in parts):
                continue
            if int(parts[0]) != kanda:
                continue
            verses.append((int(parts[1]), int(parts[2]), row.get("sanskrit", "")))
    verses.sort(key=lambda x: (x[0], x[1]))
    return verses


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kanda", type=int, required=True)
    ap.add_argument("--ce", type=Path, required=True)
    ap.add_argument("--south-dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    k = args.kanda
    crit = load_critical(args.ce, k)
    south = load_southern(args.south_dir, k)
    if not crit or not south:
        raise SystemExit(f"empty side: critical {len(crit)}, southern {len(south)}")

    cn = [norm(t) for _, _, t in crit]
    sn = [norm(t) for _, _, t in south]
    sm = SequenceMatcher(a=cn, b=sn, autojunk=False)

    variants, a_only, b_only = [], [], []
    fast_blocks = []
    identical = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            identical += i2 - i1
        elif tag == "insert":
            b_only += [
                {"locus": f"{k}.{south[j][0]}.{south[j][1]}", "text": south[j][2]}
                for j in range(j1, j2)
            ]
        elif tag == "delete":
            a_only += [
                {"locus": f"{k}.{crit[i][0]}.{crit[i][1]}", "text": crit[i][2]}
                for i in range(i1, i2)
            ]
        elif tag == "replace":
            used = set()
            n_i, n_j = i2 - i1, j2 - j1
            if max(n_i, n_j) > MAX_BLOCK:
                # Oversized block: all-pairs best-match is quadratic and
                # unusable at Yuddha scale. Use exact canon anchors (spaces
                # removed) to interpolate the expected position, then search a
                # +-WINDOW around it monotonically. Pairs stay content-scored;
                # only the search is bounded. Recorded in the output meta.
                fast_blocks.append([n_i, n_j])
                acn = [cn[i].replace(" ", "") for i in range(i1, i2)]
                asn = [sn[j].replace(" ", "") for j in range(j1, j2)]
                pos: dict[str, list[int]] = {}
                for jj, s in enumerate(asn):
                    pos.setdefault(s, []).append(jj)
                anchors, last = [], -1
                for ii, s in enumerate(acn):
                    for jj in pos.get(s, []):
                        if jj > last:
                            anchors.append((ii, jj))
                            last = jj
                            break

                def expect(ii: int, anchors=anchors, j1=j1, n_j=n_j, n_i=n_i) -> float:
                    prev = [a for a in anchors if a[0] <= ii]
                    nxt = [a for a in anchors if a[0] > ii]
                    if prev and nxt:
                        (i0, j0), (i1_, j1_) = prev[-1], nxt[0]
                        return j0 + (ii - i0) * (j1_ - j0) / (i1_ - i0)
                    if prev:
                        return prev[-1][1] + (ii - prev[-1][0])
                    if nxt:
                        return nxt[0][1] - (nxt[0][0] - ii)
                    return j1 + (ii * n_j / max(1, n_i))

                used_local: set[int] = set()
                jlo = 0
                for ii in range(n_i):
                    target = round(expect(ii))
                    lo = max(jlo, target - WINDOW)
                    hi = min(n_j - 1, target + WINDOW)
                    best, bestr = None, 0.0
                    for jj in range(lo, hi + 1):
                        if jj in used_local:
                            continue
                        r = SequenceMatcher(
                            None, cn[i1 + ii], sn[j1 + jj], autojunk=False
                        ).ratio()
                        if r > bestr:
                            best, bestr = jj, r
                    if best is not None and bestr >= 0.6:
                        used_local.add(best)
                        jlo = best + 1
                        variants.append(
                            {
                                "a_locus": f"{k}.{crit[i1 + ii][0]}.{crit[i1 + ii][1]}",
                                "b_locus": f"{k}.{south[j1 + best][0]}.{south[j1 + best][1]}",
                                "a_text": crit[i1 + ii][2],
                                "b_text": south[j1 + best][2],
                                "similarity": round(bestr, 2),
                                "pairing": "anchored-window",
                            }
                        )
                    else:
                        a_only.append(
                            {
                                "locus": f"{k}.{crit[i1 + ii][0]}.{crit[i1 + ii][1]}",
                                "text": crit[i1 + ii][2],
                            }
                        )
                for jj in range(n_j):
                    if jj not in used_local:
                        b_only.append(
                            {
                                "locus": f"{k}.{south[j1 + jj][0]}.{south[j1 + jj][1]}",
                                "text": south[j1 + jj][2],
                            }
                        )
                continue
            sm2 = SequenceMatcher(autojunk=False)
            for i in range(i1, i2):
                sm2.set_seq2(cn[i])
                best, bestr = None, 0.0
                for j in range(j1, j2):
                    if j in used:
                        continue
                    sm2.set_seq1(sn[j])
                    floor = max(bestr, 0.6)
                    if sm2.real_quick_ratio() < floor or sm2.quick_ratio() < floor:
                        continue
                    r = sm2.ratio()
                    if r > bestr:
                        best, bestr = j, r
                if best is not None and bestr >= 0.6:
                    used.add(best)
                    variants.append(
                        {
                            "a_locus": f"{k}.{crit[i][0]}.{crit[i][1]}",
                            "b_locus": f"{k}.{south[best][0]}.{south[best][1]}",
                            "a_text": crit[i][2],
                            "b_text": south[best][2],
                            "similarity": round(bestr, 2),
                        }
                    )
                else:
                    a_only.append(
                        {"locus": f"{k}.{crit[i][0]}.{crit[i][1]}", "text": crit[i][2]}
                    )
            for j in range(j1, j2):
                if j not in used:
                    b_only.append(
                        {
                            "locus": f"{k}.{south[j][0]}.{south[j][1]}",
                            "text": south[j][2],
                        }
                    )

    # transpositions: a verse present on the other side is moved, not absent
    c_canons, s_canons = set(cn), set(sn)
    a_only = [r for r in a_only if norm(r["text"]) not in s_canons]
    b_only = [r for r in b_only if norm(r["text"]) not in c_canons]

    # fuzzy global assignment of the leftovers by canon token-set Jaccard
    co = [set(norm(r["text"]).split()) for r in a_only]
    so = [set(norm(r["text"]).split()) for r in b_only]
    used, keep = set(), []
    for i, a in enumerate(co):
        best, bestr = None, 0.0
        if a:
            for j, b in enumerate(so):
                if j in used or not b:
                    continue
                inter = len(a & b)
                if inter < 3:
                    continue
                jac = inter / len(a | b)
                if jac > bestr:
                    best, bestr = j, jac
        if best is not None and bestr >= 0.5:
            used.add(best)
            variants.append(
                {
                    "a_locus": a_only[i]["locus"],
                    "b_locus": b_only[best]["locus"],
                    "a_text": a_only[i]["text"],
                    "b_text": b_only[best]["text"],
                    "similarity": round(bestr, 2),
                }
            )
        else:
            keep.append(a_only[i])
    a_only = keep
    b_only = [r for j, r in enumerate(b_only) if j not in used]

    sims = [v["similarity"] for v in variants]
    summary = {
        "a_total": len(crit),
        "b_total": len(south),
        "identical": identical,
        "variant_pairs": len(variants),
        "near_identical": sum(1 for x in sims if x >= 0.9),
        "minor_edit": sum(1 for x in sims if 0.7 <= x < 0.9),
        "major_diff": sum(1 for x in sims if x < 0.7),
        "a_only": len(a_only),
        "b_only": len(b_only),
    }

    votes = defaultdict(Counter)
    for v in variants:
        cs = int(v["a_locus"].split(".")[1])
        ss = int(v["b_locus"].split(".")[1])
        votes[cs][ss] += 1
    crit_to_south = {cs: c.most_common(1)[0][0] for cs, c in votes.items()}
    a_sargas = Counter(s for s, _, _ in crit)
    b_sargas = Counter(s for s, _, _ in south)
    per_sarga = [
        {
            "critical_sarga": s,
            "critical_verses": a_sargas[s],
            "southern_sarga": crit_to_south.get(s),
            "southern_verses": (
                b_sargas.get(crit_to_south.get(s), 0) if crit_to_south.get(s) else 0
            ),
            "delta_southern_minus_critical": (
                b_sargas.get(crit_to_south.get(s), 0) if crit_to_south.get(s) else 0
            )
            - a_sargas[s],
        }
        for s in sorted(a_sargas)
    ]

    out = {
        "script": Path(__file__).name,
        "kanda": k,
        "_meta": {
            "critical": str(args.ce),
            "southern": str(args.south_dir),
            "method": "content alignment of canonicalized verses (difflib) + token-Jaccard fuzzy pairing",
            "canon_backend": _align_backend(),
            "similarity_buckets": "this script: near >= .9, minor .7-.9, major < .7",
            "fast_path_blocks": fast_blocks,
            "fast_path_note": f"replace blocks larger than {MAX_BLOCK} on a side were paired "
            f"monotonically inside a +-{WINDOW} window around an interpolated "
            "position from exact canon anchors",
        },
        "summary": summary,
        "variants": variants,
        "a_only": a_only,
        "b_only": b_only,
        "per_sarga_aligned": per_sarga,
        "southern_extra_sargas": sorted(set(b_sargas) - set(crit_to_south.values())),
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(
        json.dumps(
            {
                "kanda": k,
                **summary,
                "southern_extra_sargas": out["southern_extra_sargas"],
            },
            ensure_ascii=False,
            indent=1,
        )
    )
    print("[saved]", args.out)


if __name__ == "__main__":
    main()
