#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a74_census_verify - independent re-derivation of the DCS FORM-family headline.

Third-family verification pass for A74/M02 §1.4.2a: instead of trusting
a74_c_branch_n1_n4.json, recount the rākṣasa- FORM family straight from the
pinned dcs-conllu object database and compare with
rakshasa_dcs_form_sweep_2026-11-20.json.

The counting rule is deliberately the sweep's own rule, re-implemented:
  - path files/<group>/.../*.conllu, *_parsed twins skipped;
  - token lines only (integer ID in column 1);
  - family = "rākṣas" substring in FORM (column 2), rākṣasī = "rākṣasī" substring.
This is an equal-rule recount, so any mismatch is a real defect in one of the
two implementations or in the stored JSON - not a definitional difference.

Usage: python a74_census_verify_2026-12-09.py [--dcs PATH] [--pin SHA]
Output: a74_census_verify_2026-12-09.json beside the script; rc 1 on mismatch.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SWEEP = HERE / "rakshasa_dcs_form_sweep_2026-11-20.json"


def pin_from_sweep() -> tuple[str, str]:
    data = json.loads(SWEEP.read_text(encoding="utf-8"))
    pin = (data.get("corpus") or {}).get("pin") or data.get("pin")
    if not pin:
        raise SystemExit("no pin in %s" % SWEEP.name)
    return pin, "%s:corpus.pin" % SWEEP.name


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dcs", default=str(Path.home() / "Documents" / "GitHub" / "dcs-conllu"))
    ap.add_argument("--pin", default=None)
    args = ap.parse_args()
    dcs = Path(args.dcs).expanduser()
    if not (dcs / ".git").exists():
        raise SystemExit("dcs-conllu clone not found at %s" % dcs)
    if args.pin:
        pin, pin_source = args.pin, "--pin"
    else:
        pin, pin_source = pin_from_sweep()
    pin = subprocess.run(["git", "-C", str(dcs), "rev-parse", "--verify", pin + "^{commit}"],
                         capture_output=True, check=True).stdout.decode().strip()

    raw = subprocess.run(["git", "-C", str(dcs), "ls-tree", "-r", "-z", pin],
                         capture_output=True, check=True).stdout
    entries = []
    for entry in raw.split(b"\0"):
        if not entry:
            continue
        meta, path_b = entry.split(b"\t", 1)
        path = path_b.decode("utf-8", "replace")
        if path.count("/") < 2:
            continue
        name = path.rsplit("/", 1)[-1]
        if name.endswith("_parsed") or name.endswith("_parsed.conllu"):
            continue
        if not name.endswith(".conllu"):
            continue
        entries.append((meta.split()[2].decode(), path))

    proc = subprocess.Popen(["git", "-C", str(dcs), "cat-file", "--batch"],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def blob_text(sha: str) -> str:
        proc.stdin.write((sha + "\n").encode())
        proc.stdin.flush()
        header = proc.stdout.readline().decode()
        hp = header.split()
        if len(hp) != 3 or hp[1] != "blob":
            raise SystemExit("blob %s unavailable (%s)" % (sha, header.strip()[:60]))
        size = int(hp[2])
        return proc.stdout.read(size + 1)[:-1].decode("utf-8", "replace")

    groups: dict[str, dict] = {}
    for sha, path in entries:
        group = path.split("/")[1]
        g = groups.setdefault(group, {"files": 0, "family": 0, "rakshasi": 0})
        g["files"] += 1
        for line in blob_text(sha).splitlines():
            if not line or line.startswith("#"):
                continue
            cols = line.split("\t")
            if len(cols) < 2 or not cols[0].isdigit():
                continue
            form = cols[1]
            if "rākṣas" in form:
                g["family"] += 1
                if "rākṣasī" in form:
                    g["rakshasi"] += 1
    proc.stdin.close()
    proc.wait()

    sweep = json.loads(SWEEP.read_text(encoding="utf-8"))
    stored = sweep["groups"]
    total = sum(g["family"] for g in groups.values())
    total_rakshasi = sum(g["rakshasi"] for g in groups.values())
    mismatched = []
    for name in sorted(set(groups) | set(stored)):
        mine = groups.get(name, {}).get("family", 0)
        theirs = (stored.get(name) or {}).get("rākṣasa_family", 0)
        if mine != theirs:
            mismatched.append({"group": name, "recount": mine, "sweep": theirs})
    report = {
        "script": Path(__file__).name,
        "pin": pin,
        "pin_source": pin_source,
        "files": len(entries),
        "groups": len(groups),
        "totals": {"family": total, "rakshasi": total_rakshasi},
        "sweep_totals": sweep.get("totals"),
        "mismatched_groups": mismatched,
        "headline_compare": {
            name: {"recount": groups.get(name, {}).get("family", 0),
                   "sweep": (stored.get(name) or {}).get("rākṣasa_family", 0)}
            for name in ("Rāmāyaṇa", "Mahābhārata", "Kathāsaritsāgara", "Garuḍapurāṇa")
        },
        "verdict": "PASS" if not mismatched else "FAIL",
    }
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("pin", "files", "totals", "sweep_totals",
                                            "headline_compare", "verdict")},
                     ensure_ascii=False, indent=1))
    if mismatched:
        print("MISMATCHED:", mismatched[:20], file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
