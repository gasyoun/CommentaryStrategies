#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Пересчёт женского рода таблиц 1–2 и «Женской доли» M02 (руление М.Г. 29-11-2026,
YX3 п.3 «Пересчитать»): ж. = fem_i + fem_ya (косвенный алломорф rākṣasy-) по ВСЕМ
книгам, классификатор слоя H8641 (a74_a_registers.form_class). Корпус — тот же, что
у переписи rakshasa_census_vulgate_2026-11-01.py (data/valmiki_shlokas).

Кроссчеки (несовпадение = выход 2, JSON не пишется):
 1. сумма классов по канде = семейству переписи;
 2. fem_i по канде = rākṣasī переписи (подстрока राक्षसी);
 3. блок 22–27 = 31/13/44, канда Сундара = 65/25/90 (shares слоя H8641).

Usage: python3 a74_feminine_recount_2026-11-29.py
"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SHLOKAS = ROOT / "data" / "valmiki_shlokas"
sys.path.insert(0, str(HERE))
import a74_a_registers as reg  # noqa: E402 - классификатор слоя H8641 (метод)

KANDAS = [
    ("Бала", "kanda_1_balakanda"),
    ("Аётья", "kanda_2_ayodhyakanda"),
    ("Аранья", "kanda_3_aranyakanda"),
    ("Кишкиндха", "kanda_4_kishkindakanda"),
    ("Сундара", "kanda_5_sundarakanda"),
    ("Юддха", "kanda_6_yuddhakanda"),
]
BLOCK = (22, 27)
FEM = ("fem_i", "fem_ya")


def classify_kanda(label, dirname):
    """Классы всех вхождений стема по словоформам (run'ам деванагари)."""
    per_sarga, classes = {}, {k: 0 for k in reg.FORM_CLASSES}
    for f in sorted((SHLOKAS / dirname).glob("sarga_*.json")):
        sarga = int(f.stem.split("_")[1])
        for v in json.loads(f.read_text(encoding="utf-8")):
            txt = reg.clean(v.get("sanskrit", ""))
            for run in reg.DEV_RUN.findall(txt):
                for m in reg.STEM_AT.finditer(run):
                    c = reg.form_class(run, m.start())
                    classes[c] += 1
                    if label == "Сундара":
                        per_sarga.setdefault(sarga, {k: 0 for k in reg.FORM_CLASSES})
                        per_sarga[sarga][c] += 1
    return classes, per_sarga


def block_sums(per_sarga_all):
    """Суммы классов блока 22–27."""
    b = {k: 0 for k in reg.FORM_CLASSES}
    for s in range(BLOCK[0], BLOCK[1] + 1):
        for k, v in per_sarga_all[s].items():
            b[k] += v
    return b


def main():
    census = json.loads((HERE / "rakshasa_census_vulgate_2026-11-01.json").read_text(encoding="utf-8"))
    regj = json.loads((HERE / "a74_a_registers.json").read_text(encoding="utf-8"))
    by_kanda, per_sarga_all = [], {}
    for label, dirname in KANDAS:
        classes, per_sarga = classify_kanda(label, dirname)
        fem = sum(classes[k] for k in FEM)
        by_kanda.append({
            "kanda": label,
            "family": sum(classes.values()),
            "fem_i": classes["fem_i"],
            "fem_ya": classes["fem_ya"],
            "fem_total": fem,
            "masc_other": sum(classes.values()) - fem,
            "classes": classes,
        })
        per_sarga_all.update(per_sarga)

    census_rows = {r["kanda"]: r for r in census["census_by_kanda"]}
    alt = {"Кишкиндха": "Кишикиндха"}   # орфография переписи
    guards = regj["designations"]["guards_asoka_22_27"]
    checks = []
    for row in by_kanda:
        c = census_rows[alt.get(row["kanda"], row["kanda"])]
        checks.append(("сумма классов = семейству, " + row["kanda"],
                       "%d vs %d" % (row["family"], c["rākṣasa-family"]),
                       row["family"] == c["rākṣasa-family"]))
        checks.append(("fem_i = rākṣasī переписи, " + row["kanda"],
                       "%d vs %d" % (row["fem_i"], c["rākṣasī"]),
                       row["fem_i"] == c["rākṣasī"]))
    b = block_sums(per_sarga_all)
    checks.append(("блок fem_i", str(b["fem_i"]), b["fem_i"] == guards["by_class"]["fem_i"]))
    checks.append(("блок fem_ya", str(b["fem_ya"]), b["fem_ya"] == guards["by_class"]["fem_ya"]))
    checks.append(("блок ж. всего", str(b["fem_i"] + b["fem_ya"]),
                   b["fem_i"] + b["fem_ya"] == guards["shares"]["block_female_i_plus_ya"]))
    sun_ya = sum(r["fem_ya"] for r in by_kanda if r["kanda"] == "Сундара")
    checks.append(("Сундара: fem_ya канды", str(sun_ya),
                   sun_ya == guards["shares"]["kanda_female_i_plus_ya"] - guards["shares"]["kanda_female_i"]))
    failed = [c for c in checks if not c[2]]
    if failed:
        for label, detail, _ in failed:
            print("[FAIL] " + label + " - " + detail)
        print("CROSSCHECKS %d - FAIL %d - JSON не пишется" % (len(checks), len(failed)))
        return 2

    tot_f = sum(r["fem_total"] for r in by_kanda)
    tot_m = sum(r["masc_other"] for r in by_kanda)
    tot_tok = sum(r["family"] for r in by_kanda)
    sun = next(r for r in by_kanda if r["kanda"] == "Сундара")
    blk = block_sums(per_sarga_all)
    blk_tok = sum(blk.values())
    report = {
        "script": Path(__file__).name,
        "unit": "YX3 п.3 - руление М.Г. 29-11-2026 «Пересчитать»: ж. род таблиц 1-2 и "
                "«Женской доли» M02 как fem_i + fem_ya по всем книгам (метод H8641)",
        "method": "стихи переписи rakshasa_census_vulgate_2026-11-01.py; словоформа = "
                  "run деванагари; класс - form_class() слоя a74_a_registers (H8641)",
        "by_kanda": by_kanda,
        "totals": {"family": tot_tok, "fem_total": tot_f, "masc_other": tot_m,
                   "fem_share_pct": round(100 * tot_f / tot_tok, 1)},
        "sundara": {
            "tokens": sun["family"],
            "fem_total": sun["fem_total"],
            "masc_other": sun["masc_other"],
            "fem_share_pct": round(100 * sun["fem_total"] / sun["family"], 1),
            "block": {"sargas": "22-27", "tokens": blk_tok,
                      "fem_total": blk["fem_i"] + blk["fem_ya"],
                      "masc_other": blk_tok - blk["fem_i"] - blk["fem_ya"],
                      "fem_share_pct": round(100 * (blk["fem_i"] + blk["fem_ya"]) / blk_tok, 1)},
            "per_sarga_fem": {str(s): r["fem_i"] + r["fem_ya"] for s, r in sorted(per_sarga_all.items())},
            "per_sarga_fem_ya": {str(s): r["fem_ya"] for s, r in sorted(per_sarga_all.items())},
        },
        "crosschecks": "sum(class)=family per kanda; fem_i=census rakshasi per kanda; "
                       "block 31/13/44; sundara 65/25/90 (H8641 shares)",
    }
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in by_kanda:
        share = round(100 * r["fem_total"] / r["family"], 1)
        print("%s: family %d, fem_i %d, fem_ya %d, fem_total %d, masc %d, share %.1f%%"
              % (r["kanda"], r["family"], r["fem_i"], r["fem_ya"], r["fem_total"], r["masc_other"], share))
    print("TOTAL: %d, fem %d, masc %d, share %.1f%%" % (tot_tok, tot_f, tot_m, report["totals"]["fem_share_pct"]))
    print("[saved] " + str(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
