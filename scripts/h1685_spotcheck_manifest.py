#!/usr/bin/env python3
"""H9008 — verify the H1685 blind draw from its seed and record the gate state.

The draw of the 133-card spot-check is seeded (1685) and must be re-derivable
from the committed ledger at any time, without touching the sheet: this script
re-runs the sampling of build_h1685_spotcheck_sheet.py in memory and compares
the result, in order, with the ids of the committed standardized sheet
(csl-pyutil emitter, H3730). It never writes the sheet — the bare builder
still carries its pre-H3730 inline template and would overwrite the
standardized render (H9008: sheet e76ea72e… -> b34d4e06… in a dry run).

The gate is NOT this script's to open. It only reports, per stratum, how many
reviewer verdicts are on record and what the canon's scorer would make of them
(scripts/h1685_score_spotcheck.py, Wilson 95 % lower bound vs --bar). With no
votes on record every stratum reads 0.000 — that is a missing measurement, not
a failed one, and the apply wave stays closed either way.

Usage:
  python scripts/h1685_spotcheck_manifest.py [<decisions.json>] [--bar 0.8]

<decisions.json> is optional. Only the scorer's own input shape is scored
(`reviewer_decisions`: {card_id: {action, ...}}); the standardized sheet's
approve/reject/defer export is counted but not scored — its mapping onto the
adjudicator's five verdicts is a protocol ruling, not a script default.
"""
import argparse
import json
import os
import random
import re
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_h1685_spotcheck_sheet as sheet  # noqa: E402  (SEED, STRATA, derived_n)
from h1685_score_spotcheck import wilson_lb  # noqa: E402  (the number that gates)

REPO = os.path.dirname(HERE)
AD = os.path.join(REPO, "data", "analysis", "h1685_adjudication")
SHEET = os.path.join(AD, "commentarystrategies-h1685-adjudication-spotcheck_review.html")
OUT = os.path.join(AD, "spotcheck_manifest.json")
GENERATOR = os.path.join(HERE, "build_h1685_spotcheck_sheet.py")
BAR_SOURCE = ("grill 02-10-2026 verdict 6 — Wilson 95 % lower bound per stratum, "
              "default 0.80 (Uprava docs/GRILL_SUNDARA_GATES_KOSTINA_DEADLINE_02-10-2026.md)")


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def redraw(ledger):
    """The builder's sampling, step for step, minus everything that writes."""
    buckets = defaultdict(list)
    for r in ledger:
        for sid, _title, pred in sheet.STRATA:
            if pred(r):
                buckets[sid].append(r)
                break
    rng = random.Random(sheet.SEED)
    picked, populations = {}, {}
    for sid, _title, _pred in sheet.STRATA:
        pop = buckets.get(sid, [])
        n = sheet.derived_n(len(pop))
        pick = pop if n >= len(pop) else rng.sample(pop, n)
        picked[sid] = [r["card_id"] for r in pick]
        populations[sid] = len(pop)
    order = [cid for sid, _t, _p in sheet.STRATA for cid in picked[sid]]
    rng.shuffle(order)          # strata interleaved: no positional tell
    return picked, order, populations


def sheet_ids(path):
    text = open(path, encoding="utf-8").read()
    return json.loads(re.search(r"  var ids = (\[.*?\]);\n", text, re.S).group(1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("decisions", nargs="?")
    ap.add_argument("--bar", type=float, default=0.80)
    args = ap.parse_args()

    ledger = load(os.path.join(AD, "ledger_final.json"))["verdicts"]
    verdict_of = {r["card_id"]: r["verdict"] for r in ledger}
    picked, order, populations = redraw(ledger)
    committed = sheet_ids(SHEET)
    reproduced = committed == order

    # vote census — what is on record, in either export shape
    votes, counted_only = {}, 0
    if args.decisions:
        doc = load(args.decisions)
        if isinstance(doc.get("reviewer_decisions"), dict):
            votes = doc["reviewer_decisions"]
        if isinstance(doc.get("items"), list):
            counted_only = sum(1 for it in doc["items"] if it.get("decision"))

    strata, open_, left_to_human = [], [], 0
    for sid, title, _pred in sheet.STRATA:
        ids = picked[sid]
        on_record = {cid: v for cid, v in votes.items() if cid in ids}
        correct = sum(1 for cid, v in on_record.items()
                      if v.get("action") == verdict_of.get(cid))
        n, k = len(on_record), correct
        lb = wilson_lb(k, n)
        gate = n > 0 and lb >= args.bar
        population = populations[sid]
        if gate:
            open_.append(sid)
        else:
            left_to_human += population
        strata.append({"stratum": sid, "title": title, "population": population,
                       "sampled": len(ids), "censused": len(ids) == population,
                       "wilson_lb_if_clean": sheet.wilson_lb_clean(len(ids)),
                       "votes_on_record": n, "correct": k,
                       "wilson_lower_bound": lb, "bar": args.bar, "gate_open": gate,
                       "card_ids": ids})

    total_votes = sum(s["votes_on_record"] for s in strata)
    bar_met = len(open_) == len(strata) and reproduced
    status = ("BAR MET" if bar_met else
              "INCONCLUSIVE — no reviewer verdicts on record" if not total_votes
              else "BAR NOT MET")
    out = {"_meta": {"handoff": "H9008",
                     "sheet_id": "commentarystrategies-h1685-adjudication-spotcheck_review",
                     "seed": sheet.SEED, "blind": True, "total": len(order),
                     "population": len(ledger), "bar": args.bar, "bar_source": BAR_SOURCE,
                     "draw_logic": "scripts/build_h1685_spotcheck_sheet.py (SEED, STRATA, derived_n)",
                     "draw_reproduced_from_seed": reproduced,
                     "votes_on_record": total_votes,
                     "votes_counted_not_scored": counted_only,
                     "scorer": "scripts/h1685_score_spotcheck.py (wilson_lb)",
                     "status": status, "bar_met": bar_met, "strata_open": open_,
                     "cards_left_to_human": left_to_human},
           "draw_order": order, "strata": strata}
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write("\n")

    print(f"draw: {len(order)} cards of {len(ledger)}, seed {sheet.SEED} — "
          f"{'REPRODUCED' if reproduced else 'DRIFT: committed sheet != redraw'}")
    print(f"votes on record: {total_votes}"
          + (f" (+{counted_only} in a shape the scorer does not read)" if counted_only else ""))
    print(f"{'str':<4}{'n':>4}{'верно':>7}{'Wilson LB':>11}{'ворота':>9}{'население':>11}")
    for s in strata:
        print(f"{s['stratum']:<4}{s['votes_on_record']:>4}{s['correct']:>7}"
              f"{s['wilson_lower_bound']:>11}"
              f"{'ОТКРЫТЫ' if s['gate_open'] else 'ЗАКРЫТЫ':>9}{s['population']:>11}")
    print(f"bar {args.bar}: {status}; strata open {len(open_)}/{len(strata)}; "
          f"cards left to the human from closed strata: {left_to_human}")
    print(f"wrote {OUT}")
    return 0 if reproduced else 1


if __name__ == "__main__":
    sys.exit(main())
