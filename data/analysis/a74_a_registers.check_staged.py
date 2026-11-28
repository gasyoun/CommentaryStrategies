#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a74_a_registers.check_staged — числовой журнал стейдж-добавления H8690.

Сверяет каждое печатное число и каждую клетку таблиц стейдж-файла
articles/intro_article_lp5_addon_guards_yuddha_staged.md с ключами JSON слоёв H8641
(a74_a_registers.json) и H8579 (a74_c_branch_n1_n4.json). Ничего не считает заново и
ничего не пишет. Выход 0 — все сверки сошлись; 1 — есть расхождения (список на экране);
2 — слой H8641 не тот (sha256) или пин корпуса разошёлся: журнал к нему не привязан.

    python data/analysis/a74_a_registers.check_staged.py [путь-к-стейдж-файлу]
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
STAGED = ROOT / "articles" / "intro_article_lp5_addon_guards_yuddha_staged.md"
N14_JSON = HERE / "a74_c_branch_n1_n4.json"
A_SHA256 = "042c7265e0559c46fc2629f15f9f8390eb38ae963d6f2b65e2bf3926b89530de"
PIN = "f6ec30f2fc0340189a39be8f47a792988f9f4784"

KANDA_DENSITIES = ("5", "3", "7", "1", "4", "2")      # порядок плотностей в тексте
# Титулы Раваны в блоке: печатная форма → деванагари начала словоформы в forms.compound_first.
RAVANA_TITLES = {
    "rākṣasendra-": "राक्षसेन्द्र",
    "rākṣasādhipa-": "राक्षसाधिप",
    "rākṣaseśvara-": "राक्षसेश्वर",
    "rākṣasa-rāja-": "राक्षसराज",
    "rākṣasādhama-": "राक्षसाधम",
}
# Имена стражиц: имя в JSON (латиница источника без диакритики) → IAST в таблице стейдж-файла.
IAST_NAME = {
    "Dhanyamalini": "Dhānyamālinī", "Ekajata": "Ekajaṭā", "Harijata": "Harijaṭā",
    "Praghasa": "Praghasā", "Vikata": "Vikaṭā", "Durmukhi": "Durmukhī", "Vinata": "Vinaṭā",
    "Chandodari": "Caṇḍodarī", "Ajamukhi": "Ajāmukhī", "Soorpanakha": "Śūrpaṇakhā",
    "Trijata": "Trijaṭā",
}
# Ростр записи «Ракшасы» в JSON → форма драфта M02 (§1.4.3: «Сурпанакха»).
ROSTER_SPELLING = {"Шурпанакха": "Сурпанакха"}
WORDS = {4: "четыре", 6: "шесть", 7: "семь", 8: "восемь", 9: "девять", 11: "одиннадцать",
         12: "двенадцать", 14: "четырнадцать"}
WORDS_GEN = {6: "шести", 8: "восьми", 12: "двенадцати", 14: "четырнадцати"}


def ru(value, nd=0):
    """Число в печатном виде текста: запятая в дроби, пробел в разрядах."""
    return f"{value:,.{nd}f}".replace(",", "\u00a0").replace(".", ",").replace("\u00a0", " ")


def md_table(flat, caption):
    """Строки таблицы |...|, первой идущей после подписи (без шапки и разделителя)."""
    i = flat.find(caption)
    if i < 0:
        raise SystemExit(f"[H8690-FAIL] таблица не найдена: {caption}")
    rest = flat[i:].split("\n")[1:]
    rows = []
    for ln in rest:
        if not ln.startswith("|"):
            if rows:
                break
            continue
        rows.append([c.strip() for c in ln.strip().strip("|").split("|")])
    return rows[2:]


def cells(row):
    return [c.strip("*") for c in row]


def main():
    staged_path = Path(sys.argv[1]) if len(sys.argv) > 1 else STAGED
    raw = (HERE / "a74_a_registers.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != A_SHA256:
        print(f"[H8690-FAIL] sha256 a74_a_registers.json {digest[:12]} ≠ {A_SHA256[:12]}: "
              "слой H8641 изменился — журнал стейдж-файла к нему не привязан")
        return 2
    a = json.loads(raw.decode("utf-8"))
    n14 = json.loads(N14_JSON.read_text(encoding="utf-8"))
    if a["corpus"]["pin"] != PIN or n14["corpus"]["pin"] != PIN:
        print("[H8690-FAIL] пин корпуса в JSON не совпал с " + PIN)
        return 2
    text = staged_path.read_text(encoding="utf-8")
    # Сам числовой журнал из поиска исключён: строка вида «101,92» есть и в нём, и без
    # этого исключения испорченное число в тексте сошлось бы с журналом, а не с JSON.
    cut = text.find("## Числовой журнал")
    if cut < 0:
        print("[H8690-FAIL] в стейдж-файле нет раздела «## Числовой журнал»")
        return 2
    # Переносы строк внутри абзаца не должны ломать поиск строки журнала.
    import re
    flat = re.sub(r"[ \t]*\n(?!\n|[|#])", " ", text[:cut])

    y = a["yuddha"]
    ys = {row["sarga"]: row for row in y["by_sarga"]}
    g = a["designations"]["guards_asoka_22_27"]
    gs = {row["sarga"]: row for row in g["by_sarga"]}
    e = a["designations"]["epithets_books_1_2"]
    dcs = a["designations"]["dcs_compounds_rāmāyaṇa"]
    mw = dcs["dcs_multiword_strings"]["by_lemma_parts"]
    sh = g["shares"]
    checks = []

    def need(label, *strings):
        missing = [s for s in strings if s not in flat]
        checks.append((label, " · ".join(strings), not missing, missing))

    def fact(label, detail, ok):
        checks.append((label, detail, bool(ok), []))

    # ---- юддха-срез
    t, s = y["totals"], y["summary"]
    need("юддха: сарги · токены · простой стем · плотность",
         f"{t['sargas']} сарг", f"{ru(t['tokens'])} токена", f"{t['simple']} вхождения",
         ru(s["simple_per_10k"], 2))
    for kanda in KANDA_DENSITIES:
        row = n14["n4"]["by_kanda"][kanda]
        need(f"плотность канда {kanda}", ru(row["simple"] / row["tokens"] * 10000, 2))
    whole = next(r for r in n14["n2"]["rank_by_simple_per"] if r["group"] == "Rāmāyaṇa")
    need("плотность всей «Рамаяны»", ru(whole["simple_per"], 2))
    v = y["vulgate_census_row"]
    need("вульгата, та же канда", ru(v["verses"]) + " шлок", f"{v['rākṣasa-family']} вхождений")
    need("неровность", f"Медиана — {ru(s['simple_median'])}", f"{s['sargas_zero_simple']} сарг",
         f"максимум — {s['simple_max']} (сарга {s['top_sargas_by_simple'][0]['sarga']})",
         f"{s['top12_simple_sum']} из {t['simple']} — {ru(s['top12_simple_pct'], 1)} %")
    k6 = [tk for tk in a["compounds"]["tokens"] if tk["kanda"] == 6]
    es6 = sum(1 for tk in k6 if tk["lemma"] == "rākṣaseśvara")
    need("цельные компаунды канды 6", f"— {t['compound']},", f"из них {es6} rākṣaseśvara-")
    fem_top = s["top_sargas_by_fem"]
    need("женский род юддхи",
         f"{t['simple_fem']} вхождений — {ru(s['female_share_pct'], 1)} %",
         f"в {len(s['sargas_with_fem'])} саргах",
         f"({fem_top[0]['simple_fem']} из {ys[fem_top[0]['sarga']]['simple']})",
         "По три вхождения дают сарги 82 и 101")
    fact("82 и 101 — по 3 женских", str([ys[k]["simple_fem"] for k in (82, 101)]),
         all(ys[k]["simple_fem"] == 3 for k in (82, 101)))
    sund = n14["n4"]["by_kanda"]["5"]
    need("женский род Сундары (DCS)",
         f"{sund['simple_fem']} из {sund['simple']} ({ru(sund['simple_fem'] / sund['simple'] * 100, 1)} %)")
    need("обозначения: цельные компаунды «Рамаяны»",
         f"Из {dcs['tokens']} цельных", f"{dcs['by_lemma']['rākṣaseśvara']} — rākṣaseśvara-",
         f"приходится {dcs['by_kanda']['6']}, на Уттару {dcs['by_kanda']['7']}, "
         f"на Сундару {dcs['by_kanda']['5']}")
    need("multiword-строки «Рамаяны»",
         f"{dcs['dcs_multiword_strings']['strings_total']} таких строк",
         f"из них {dcs['dcs_multiword_strings']['without_function_word_part']}",
         *(f"rākṣasa + {part} {mw['rākṣasa+' + part]['n']}"
           for part in ("indra", "adhipa", "puṃgava", "rāja")))
    need("сарга 47: формула шесть раз", "повторяется в сарге 47 шесть раз")
    c47 = [a["compounds"]["tokens"][n - 1] for n in ys[47]["compound_tokens"]]
    fact("сарга 47: 6 цельных компаундов, все «Rāvaṇa — владыка ракшасов»",
         str(len(c47)),
         len(c47) == 6 and all("rāvaṇ" in tk["text"] and tk["lemma"] == "rākṣaseśvara" for tk in c47))

    rows = md_table(flat, "**Таблица 5.**")
    top = s["top_sargas_by_simple"]
    bad = []
    for row, ref in zip(rows, top):
        r = ys[ref["sarga"]]
        want = [str(r["sarga"]), str(r["simple"]), str(r["simple_fem"]), str(r["compound"]),
                ru(r["simple_per_10k"], 2)]
        if cells(row[:5]) != want:
            bad.append((r["sarga"], cells(row[:5]), want))
    want_tot = [str(s["top12_simple_sum"]), str(sum(r["simple_fem"] for r in top)),
                str(sum(r["compound"] for r in top))]
    if len(rows) != len(top) + 1 or cells(rows[-1][1:4]) != want_tot \
            or ru(s["top12_simple_pct"], 1) not in rows[-1][5]:
        bad.append(("итог", cells(rows[-1][:6]) if rows else [], want_tot))
    fact("таблица 5 — все клетки", f"{len(top)} строк + итог" + (f"; {bad}" if bad else ""), not bad)

    # ---- каталог стражей
    gt = g["by_class"]
    pct = g["class_share_of_block_pct"]
    other = gt["stem_inflected"] + gt["compound_other"] + gt["irregular"]     # всё не женское и не титул: 11
    rest = gt["compound_other"] + gt["irregular"]                             # «прочее» класса: 3
    need("блок: стихи · вхождения · имена",
         f"{g['totals']['verses']} стиха", f"{g['totals']['tokens']} вхождений", "одиннадцать ракшаси")
    fact("имён в блоке — 11", str(len(g["named_rakshasi"])), len(g["named_rakshasi"]) == 11)
    fy = g["forms"]["fem_ya"]
    need("классы блока",
         f"{gt['fem_i']} — формы стема rākṣasī ({ru(pct['fem_i'], 1)} %)",
         f"rākṣasyaḥ ({fy['राक्षस्यः']})", f"rākṣasyo ({fy['राक्षस्यो']})",
         f"rākṣasyā ({fy['राक्षस्या']})", f"rākṣasyas tām ({fy['राक्षस्यस्तां']})",
         f"{gt['fem_ya']} — косвенные формы", f"— {ru(pct['fem_ya'], 1)} %",
         f"{gt['compound_first']} — компаунды", f"({ru(pct['compound_first'], 1)} %)",
         f"{gt['stem_inflected']} — формы склонения", f"({ru(pct['stem_inflected'], 1)} %)",
         f"{rest} — прочее", f"({ru(pct['compound_other'] + pct['irregular'], 1)} %)")
    need("женский род блока", f"{sh['block_female_i_plus_ya']} из {sh['block_tokens']}",
         f"то есть {ru(sh['female_i_plus_ya_share_of_block_pct'], 1)} %")
    need("«48 м./н.»", "«48 м./н.» таблицы 2",
         f"{gt['compound_first']} из них — компаунды с rākṣasa- первым членом, по большей части титулы, "
         f"{gt['fem_ya']} — косвенные формы женского рода, и только {other} — всё прочее")
    cf = g["forms"]["compound_first"]
    titles = {label: sum(n for form, n in cf.items() if form.startswith(dev))
              for label, dev in RAVANA_TITLES.items()}
    need("титулы Раваны в блоке",
         f"Из {gt['compound_first']} компаундов {sum(titles.values())} — титулы Раваны",
         *(f"{label} ({n})" for label, n in titles.items()))
    pg = sum(n for form, n in cf.items() if form.startswith("राक्षसपुङ्गव"))
    kn = sum(n for form, n in cf.items() if form.startswith("राक्षसकन्या"))
    need("прочие компаунды блока", "дважды rākṣasa-puṃgava-", "rākṣasakanyā- «девы ракшасов»")
    fact("rākṣasa-puṃgava- ×2 · rākṣasakanyā- ×1 · титулы + прочие = 24",
         f"{pg} · {kn} · {sum(titles.values()) + pg + kn}", pg == 2 and kn == 1 and sum(titles.values()) + pg + kn == 24)
    fact("сумма классов блока = 79", str(sum(gt.values())), sum(gt.values()) == 79)
    fact("сумма долей = 100 %", str(sum(pct.values())), abs(sum(pct.values()) - 100.0) < 0.05)

    rows = md_table(flat, "**Таблица 6.**")
    named = g["named_rakshasi"]
    bad = []
    for row, ref in zip(rows, named):
        if row[1] != IAST_NAME[ref["name"]] or row[2] != "; ".join(ref["verse_ids"]):
            bad.append((row[1:], ref["name"], ref["verse_ids"]))
    if len(rows) != len(named):
        bad.append(("строк", len(rows), len(named)))
    fact("таблица 6 — имена (IAST) и стихи", f"{len(named)} строк" + (f"; {bad}" if bad else ""), not bad)

    rows = md_table(flat, "**Таблица 7.**")
    bad = []
    for row, ref in zip(rows, g["by_sarga"]):
        want = [str(ref["sarga"]), str(ref["verses"]), str(ref["tokens"]), str(ref["fem_i"]),
                str(ref["fem_ya"]), str(ref["compound_first"]),
                str(ref["stem_inflected"] + ref["compound_other"] + ref["irregular"])]
        if cells(row[:7]) != want:
            bad.append((ref["sarga"], cells(row[:7]), want))
    tt = g["totals"]
    want_tot = ["Блок", str(tt["verses"]), str(tt["tokens"]), str(tt["fem_i"]), str(tt["fem_ya"]),
                str(tt["compound_first"]), str(tt["stem_inflected"] + tt["compound_other"] + tt["irregular"])]
    if len(rows) != len(g["by_sarga"]) + 1 or cells(rows[-1][:7]) != want_tot:
        bad.append(("итог", cells(rows[-1][:7]) if rows else [], want_tot))
    fact("таблица 7 — все клетки", f"{len(g['by_sarga'])} строк + итог" + (f"; {bad}" if bad else ""), not bad)

    def fem(sarga):
        return gs[sarga]["fem_i"] + gs[sarga]["fem_ya"]

    need("порядок сцен",
         f"{WORDS[gs[22]['compound_first']]} из {WORDS_GEN[gs[22]['tokens']]} вхождений — его титулы, "
         f"и лишь {WORDS[fem(22)]} — женские формы",
         f"(сарга 22: {gs[22]['compound_first']} из {gs[22]['tokens']})",
         f"сарга 23: {fem(23)} из {gs[23]['tokens']}", f"сарга 24: {fem(24)} из {gs[24]['tokens']}",
         f"сарга 25: {fem(25)} из {gs[25]['tokens']}")
    fact("сарга 25: единственное неженское — irregular", str(dict((k, gs[25][k]) for k in
                 ("fem_i", "fem_ya", "irregular", "tokens"))),
         gs[25]["irregular"] == 1 and fem(25) == gs[25]["tokens"] - 1)
    need("доля блока",
         f"{sh['block_tokens']} из {sh['kanda_tokens']} вхождений", f"({ru(sh['block_tokens_pct_of_kanda'], 1)} %)",
         f"{sh['block_verses']} из {ru(sh['kanda_verses'])} стихов", f"({ru(sh['block_verses_pct_of_kanda'], 1)} %)",
         f"{ru(sh['block_tokens_per_100_verses'], 1)} на сто стихов против {ru(sh['kanda_tokens_per_100_verses'], 1)}")
    need("женский род: блок и канда",
         f"— {sh['block_female_i_plus_ya']}, и по всей канде {sh['kanda_female_i_plus_ya']} вместо {sh['kanda_female_i']}",
         f"({ru(sh['block_female_i_pct_of_kanda_female_i'], 1)} → "
         f"{ru(sh['block_female_i_plus_ya_pct_of_kanda_female_i_plus_ya'], 1)} %)")

    # ---- лесный ростр и блок «Для автора»
    need("лесный ростр", f"{e['source_entry_count']} запись", f"{e['entries_selected']} записях",
         f"{WORDS[len(e['roster']) - 1]} мужчин и одна женщина")
    fact("ростр источника — 7 имён, все названы в тексте", ", ".join(e["roster"]),
         len(e["roster"]) == 7 and all(ROSTER_SPELLING.get(n, n) in flat for n in e["roster"]))
    third = [x["name"] for x in e["entries"] if x["class"] == "third_party"]
    need("вне носителя записи", f"в {WORDS_GEN[len(third)]} записях", *third)
    need("вне ростра — 6 записей", f"{e['by_class']['rakshasa_named']}", "Раване, Вибхишане, Субаху и ракшаси Симхике",
         "Тарака в источнике и «якшини», и «ракшаси»")
    kc = g["kanda_classes"]
    need("§1.4.5: rākṣasa- первым членом по канде", f"{kc['compound_first']} из {sum(kc.values())} вхождений")
    need("§1.4.5: основание", f"в «Рамаяне» {dcs['tokens']} цельных компаундов",
         f"({dcs['by_lemma']['rākṣaseśvara']} — rākṣaseśvara-)",
         f"rākṣasa + indra {mw['rākṣasa+indra']['n']}", f"rākṣasa + adhipa {mw['rākṣasa+adhipa']['n']}")
    need("блок «Для автора»: четыре пункта", "**1. §1.4.5 — готовая правка", "**2. §1.4.2:",
         "**3. Микрораздел", "**4. §1.4.4:")
    need("драфт не редактировался: цитата «сейчас» = первой фразе §1.4.5 драфта",
         "Эпитетных компаундов со стемом в «Рамаяне» всего два: 5.2.43 rākṣasa-rūpa")

    failed = [c for c in checks if not c[2]]
    for label, detail, ok, missing in checks:
        print(("[OK]   " if ok else "[FAIL] ") + label + " — " + detail[:170])
        for m in missing:
            print("        нет в тексте: " + m[:150])
    print(f"\nCHECKS {len(checks)} · FAIL {len(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
