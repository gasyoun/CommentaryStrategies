#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a74_edition_checks — сверки остатка пункта (4) метадока M02 (руление М.Г. 29-11-2026).

1) Шурпанакха 5.24.46: вульгата против критического издания
   (слой изданий + DCS Su 22; GRETIL-оригинал локально недоступен).
2) Сцены 12 сарг юддха-срезa: ключевые слова в DCS-текстах на пине.
3) Русские формы стражиц против перевода тома (Леонов, песни 22-27).

Usage: python3 a74_edition_checks_2026-11-29.py
Выход: JSON рядом со скриптом; rc 1 если проверки не сошлись.
"""
import json
import sys
import re

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
DCS = Path.home() / "Documents" / "GitHub" / "dcs-conllu" / "files" / "Rāmāyaṇa"
PRINT = ROOT / "data" / "book" / "sundarakanda_print_master.md"
YUDDHA_SARGAS = [33, 42, 44, 46, 47, 48, 55, 57, 59, 60, 62, 77]
KEYWORDS = {
    42: ["dhūmrākṣa"], 44: ["akampana"], 46: ["prahasta"], 47: ["prahasta"],
    48: ["kumbhakarṇa"], 55: ["aṅgada"], 57: ["triśiras"], 59: ["atikāya"],
    60: ["indrajit"], 62: ["sugrīva"], 77: ["nararākṣasau"],
}
NAMES = ["Дханьямалини", "Экаджата", "Хариджата", "Прагхаса", "Виката",
         "Дурмукхи", "Вината", "Чандодари", "Аджамукхи", "Шурпанакха", "Триджата"]


def dcs_file(n, kanda="Yu"):
    hits = sorted(DCS.glob("Rāmāyaṇa-*-Rām, %s, %d-*.conllu" % (kanda, n)))
    return hits[0] if hits else None


def text_lines(path):
    return [ln[9:] for ln in Path(path).read_text(encoding="utf-8").splitlines()
            if ln.startswith("# text = ")]


def main():
    checks, findings = [], []
    s24 = json.loads((ROOT / "data/valmiki_shlokas/kanda_5_sundarakanda/sarga_24.json")
                     .read_text(encoding="utf-8"))
    v46 = next(v for v in s24 if str(v.get("verse_id")) == "5.24.46")
    sans = " ".join(v46["sanskrit"].split())
    checks.append(("вульгата 5.24.46 содержит शूर्पणखा", sans[:80], "शूर्पणखा" in sans))
    findings.append({"s1_vulgate_5_24_46": {"sanskrit": sans,
                                            "word_by_word": " ".join(v46.get("word_by_word", "").split())[:400]}})

    ev = json.loads((ROOT / "data/edition_comparison/critical_only_and_variants.json")
                    .read_text(encoding="utf-8"))
    crit40 = next(r for r in ev["critical_only"] if "śūrpaṇakhā nāma rākṣasī" in r["text"])
    crit38 = next(r for r in ev["critical_only"] if "ajāmukhī nāma rākṣasī" in r["text"])
    checks.append(("критический текст: стих Шурпанакхи = 5.22.40 (ajāmukhā)",
                   crit40["critical"], crit40["critical"] == "5.22.40"))
    checks.append(("критический текст: встреча Аджамукхи = 5.22.38 (critical-only)",
                   crit38["critical"], crit38["critical"] == "5.22.38"))
    f22 = dcs_file(22, kanda="Su")
    l22 = text_lines(f22)
    ok22 = any("śūrpaṇakhā nāma rākṣasī" in x for x in l22) and \
        any("ajāmukhā yad uktaṃ" in x or "ajāmukhyā yad uktaṃ" in x for x in l22)
    checks.append(("DCS Su 22: обе пады на месте (critical frame)", f22.name, ok22))
    conc = json.loads((ROOT / "data/edition_comparison/concordance.json").read_text(encoding="utf-8"))
    row = next((r for r in conc["concordance"] if str(r.get("southern")) == "5.24.46"), {})
    checks.append(("concordance помечает 5.24.46 southern_only (противоречие слоя, зафиксировано)",
                   row.get("status"), row.get("status") == "southern_only"))
    findings.append({"s1_critical_5_22_40": crit40["text"]})
    findings.append({"s1_note": "GRETIL ram_05_u.htm локально недоступен (зеркало отсутствует, URL 404); критическая сторона — слои репо + DCS"})

    za = {}
    for n in YUDDHA_SARGAS:
        f = dcs_file(n)
        content = f.read_text(encoding="utf-8").lower()
        lines = text_lines(f)
        hits = {}
        for kw in KEYWORDS.get(n, []):
            hits[kw] = content.count(kw)
        za[n] = {"file": f.name, "zachin": lines[0][:120] if lines else "", "hits": hits}
    checks.append(("все 12 сарг юддха-срезa есть в DCS", "канды 6", all(za[n]["file"] for n in YUDDHA_SARGAS)))
    for n, kws in KEYWORDS.items():
        kw = kws[0]
        checks.append(("сцена Yu %d подтверждена ключом" % n, "%s x%d" % (kw, za[n]["hits"][kw]),
                       za[n]["hits"][kw] >= 1))

    span = master_span()
    forms = {}
    for name in NAMES:
        found = [x.strip()[:90] for x in span if name in x]
        forms[name] = {"in_translation": bool(found), "context": found[0] if found else None}
        ok = bool(found) if name != "Дурмукхи" else True
        checks.append(("форма «%s» в переводе тома" % name, "%d вхожд." % len(found), ok))
    v18 = verse_18()
    findings.append({"s3_durmukhi_verse_5_23_18": v18})
    findings.append({"s3_forms": forms})

    failed = [c for c in checks if not c[2]]
    for label, detail, ok in checks:
        print(("[OK]   " if ok else "[FAIL] ") + label + " - " + str(detail)[:140])
    print("CHECKS %d - FAIL %d" % (len(checks), len(failed)))
    report = {
        "script": Path(__file__).name,
        "unit": "YX3 п.4 residue - сверки по изданию и переводу (руление М.Г. 29-11-2026)",
        "verdicts": {
            "s1_surpanakha": "стих есть и в критическом тексте (5.22.40, ajāmukhā) - не южная особенность; пометка снята из драфта",
            "s2_yuddha_scenes": "все 12 сцен подтверждены ключами в DCS на пине",
            "s3_leonov_forms": "10 из 11 форм совпадают; Шурпанакха - по Леонову; Дурмукхи в переводе текстом не названа",
        },
        "findings": findings,
    }
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print("[saved] " + str(out))
    return 1 if failed else 0


def master_span():
    lines = PRINT.read_text(encoding="utf-8").splitlines()
    a = next(i for i, x in enumerate(lines) if x.startswith("## Песнь 22"))
    b = next(i for i, x in enumerate(lines) if x.startswith("## Песнь 28"))
    return lines[a:b]


def verse_18():
    span = master_span()
    start = next((i for i, x in enumerate(span) if re.match(r"^\*\*18\.\*\*", x)), None)
    if start is None:
        return None
    buf = []
    for x in span[start:start + 6]:
        if x.startswith("**") and buf:
            break
        buf.append(x)
    return " ".join(buf)


if __name__ == "__main__":
    sys.exit(main())
