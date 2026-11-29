#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a74_a_registers.check_draft — числовой журнал микроразделов и ж. рода драфта M02.

Сверяет каждое печатное число и каждую клетку таблиц микроразделов статьи M02
(articles/intro_article_lp5_draft.md: «Юддха-срез» к §1.4.2 и «Каталог стражей
Ашока-рощи» к §1.4.4 — внесены из стейдж-файла H8698; числа — слои H8641 и H8579),
суженное первое предложение §1.4.5 и его вывод (руление 29-11-2026), подпись
таблицы 2 и ж. род §1.4.2 (таблицы 1–2, «Женская доля» — пересчёт 29-11-2026,
fem_i + fem_ya по a74_feminine_recount_2026-11-29.json), с ключами JSON:
a74_a_registers.json, a74_c_branch_n1_n4.json и a74_feminine_recount_2026-11-29.json.
Ничего не считает заново и ничего не пишет.
Выход 0 — все сверки сошлись; 1 — есть расхождения (список на экране);
2 — слой H8641 не тот (sha256), пин разошёлся или разделы не найдены в драфте.

    python data/analysis/a74_a_registers.check_draft.py [путь-к-драфту]
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
DRAFT = ROOT / "articles" / "intro_article_lp5_draft.md"
N14_JSON = HERE / "a74_c_branch_n1_n4.json"
A_SHA256 = "042c7265e0559c46fc2629f15f9f8390eb38ae963d6f2b65e2bf3926b89530de"
PIN = "f6ec30f2fc0340189a39be8f47a792988f9f4784"

H1, H1_END = "#### Юддха-срез: слово внутри книги войны", "#### 1.4.3."
H2, H2_END = "#### Каталог стражей Ашока-рощи", "Судьба Вибхишаны показывает пределы"
H145 = "Материал его в эпосе скуп и потому драгоценен."
SENT_145_NEW = ("Эпитетных компаундов уподобления — «как ракшас» — со стемом в «Рамаяне» всего "
                "два: 5.2.43 rākṣasa-rūpa «в обличье ракшаса» и 6.38.15 rākṣasa-sama "
                "«подобный ракшасу»; титулы со стемом — rākṣasendra-, rākṣasādhipa- — иное "
                "дело, о них сказано выше.")
SENT_145_OLD = "Эпитетных компаундов со стемом в «Рамаяне» всего два"

KANDA_DENSITIES = ("5", "3", "7", "1", "4", "2")      # порядок плотностей в тексте
# Титулы Раваны в блоке: печатная форма → деванагари начала словоформы в forms.compound_first.
RAVANA_TITLES = {
    "rākṣasendra-": "राक्षसेन्द्र",
    "rākṣasādhipa-": "राक्षसाधिप",
    "rākṣaseśvara-": "राक्षसेश्वर",
    "rākṣasa-rāja-": "राक्षसराज",
    "rākṣasādhama-": "राक्षसाधम",
}
# Имена стражиц: имя в JSON (латиница источника без диакритики) → IAST в таблице драфта.
IAST_NAME = {
    "Dhanyamalini": "Dhānyamālinī", "Ekajata": "Ekajaṭā", "Harijata": "Harijaṭā",
    "Praghasa": "Praghasā", "Vikata": "Vikaṭā", "Durmukhi": "Durmukhī", "Vinata": "Vinaṭā",
    "Chandodari": "Caṇḍodarī", "Ajamukhi": "Ajāmukhī", "Soorpanakha": "Śūrpaṇakhā",
    "Trijata": "Trijaṭā",
}
# Ростр записи «Ракшасы» в JSON → форма драфта M02 (с 29-11-2026 драфт
# печатает «Шурпанакха» по переводу тома — совпадает с JSON, маппинг пуст).
ROSTER_SPELLING = {}
WORDS = {4: "четыре", 6: "шесть", 7: "семь", 8: "восемь", 9: "девять", 11: "одиннадцать"}
WORDS_GEN = {12: "двенадцати", 14: "четырнадцати"}


def ru(value, nd=0):
    """Число в печатном виде текста: запятая в дроби, пробел в разрядах."""
    return f"{value:,.{nd}f}".replace(",", "\u00a0").replace(".", ",").replace("\u00a0", " ")


def flatten(text):
    """Переносы строк внутри абзаца — пробелами: поиск не должен зависеть от упаковки строк."""
    return re.sub(r"[ \t]*\n(?!\n)", " ", text)


def between(lines, start, stop):
    """Строки от заголовка start (включительно) до строки, начинающейся с stop."""
    i = next((n for n, ln in enumerate(lines) if ln.startswith(start)), None)
    if i is None:
        return None
    j = next((n for n in range(i + 1, len(lines)) if lines[n].startswith(stop)), None)
    return None if j is None else lines[i:j]


def table_before(lines, caption):
    """Строки |...|, идущие непосредственно перед подписью (подпись под таблицей — стиль драфта)."""
    i = next((n for n, ln in enumerate(lines) if ln.startswith(caption)), None)
    if i is None:
        return None
    while i > 0 and not lines[i - 1].strip():          # пустая строка между таблицей и подписью
        i -= 1
    j = i
    while j > 0 and lines[j - 1].startswith("|"):
        j -= 1
    return lines[j:i] or None


def cells(row):
    return [c.strip("* ") for c in row.strip().strip("|").split("|")]


def compare(rows, wanted, totals=None):
    """wanted: список ожидаемых значений по строкам (каждый — список [index, value]);
    колонки с редакционным текстом (сцены) не сравниваются. Строка «шапка» и разделитель пропущены."""
    bad = []
    body = rows[2:] if rows else []
    if len(body) != len(wanted):
        bad.append(("row count", len(body), len(wanted)))
    for n, (row, want) in enumerate(zip(body, wanted)):
        got = cells(row)
        for idx, value in want:
            if idx >= len(got) or got[idx] != value:
                bad.append((n, idx, got[idx] if idx < len(got) else None, value))
    return bad


def main():
    draft_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DRAFT
    raw = (HERE / "a74_a_registers.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != A_SHA256:
        print(f"[H8698-FAIL] sha256 a74_a_registers.json {digest[:12]} ≠ {A_SHA256[:12]}: "
              "слой H8641 изменился — журнал к нему не привязан")
        return 2
    a = json.loads(raw.decode("utf-8"))
    n14 = json.loads(N14_JSON.read_text(encoding="utf-8"))
    if a["corpus"]["pin"] != PIN or n14["corpus"]["pin"] != PIN:
        print("[H8698-FAIL] пин корпуса в JSON не совпал с " + PIN)
        return 2
    lines = draft_path.read_text(encoding="utf-8").split("\n")
    s1, s2 = between(lines, H1, H1_END), between(lines, H2, H2_END)
    k = next((n for n, ln in enumerate(lines) if ln.startswith(H145)), None)
    if s1 is None or s2 is None or k is None:
        print("[H8698-FAIL] микроразделы или предложение §1.4.5 не найдены в драфте")
        return 2
    p145 = []
    for ln in lines[k:]:
        if not ln.strip():
            break
        p145.append(ln)
    # Строки журнала ищутся в сплющенном тексте трёх кусков; сами таблицы читаются из строк драфта.
    flat = flatten("\n\n".join(("\n".join(s1), "\n".join(s2), "\n".join(p145))))
    draft_flat = flatten("\n".join(lines))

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
    need("отсылка к таблице 3", "(таблица 3)")

    top = s["top_sargas_by_simple"]
    rows3 = table_before(s1, "Таблица 3.")
    bad = compare(rows3, [
        [(0, str(r["sarga"])), (1, str(ys[r["sarga"]]["simple"])), (2, str(ys[r["sarga"]]["simple_fem"])),
         (3, str(ys[r["sarga"]]["compound"])), (4, ru(ys[r["sarga"]]["simple_per_10k"], 2))]
        for r in top] + [[(0, "12 сарг"), (1, str(s["top12_simple_sum"])),
                          (2, str(sum(r["simple_fem"] for r in top))),
                          (3, str(sum(r["compound"] for r in top))), (4, "—"),
                          (5, f"{ru(s['top12_simple_pct'], 1)} % простого стема канды")]])
    fact("таблица 3 — все числовые клетки и итог", f"{len(top)} строк + итог" + (f"; {bad[:3]}" if bad else ""), not bad)

    # ---- каталог стражей
    gt = g["by_class"]
    pct = g["class_share_of_block_pct"]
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
    checks.append(("таблица 2: подпись пересчитана — «44 ж. + 35 м./н.» ×3, старой «31 ж. + 48 м./н.» нет",
                   f"count={draft_flat.count('44 ж. + 35 м./н.')}",
                   draft_flat.count("44 ж. + 35 м./н.") == 3
                   and "31 ж. + 48 м./н." not in draft_flat, []))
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
         f"{pg} · {kn} · {sum(titles.values()) + pg + kn}",
         pg == 2 and kn == 1 and sum(titles.values()) + pg + kn == 24)
    fact("сумма классов блока = 79", str(sum(gt.values())), sum(gt.values()) == 79)
    fact("сумма долей = 100 %", str(sum(pct.values())), abs(sum(pct.values()) - 100.0) < 0.05)

    named = g["named_rakshasi"]
    rows4 = table_before(s2, "Таблица 6.")
    bad = compare(rows4, [[(1, IAST_NAME[r["name"]]), (2, "; ".join(r["verse_ids"]))] for r in named])
    fact("таблица 6 — имена (IAST) и стихи", f"{len(named)} строк" + (f"; {bad[:3]}" if bad else ""), not bad)

    def other_forms(r):
        return str(r["stem_inflected"] + r["compound_other"] + r["irregular"])

    rows5 = table_before(s2, "Таблица 7.")
    bad = compare(rows5, [
        [(0, str(r["sarga"])), (1, str(r["verses"])), (2, str(r["tokens"])), (3, str(r["fem_i"])),
         (4, str(r["fem_ya"])), (5, str(r["compound_first"])), (6, other_forms(r))]
        for r in g["by_sarga"]] + [[
            (0, "Блок"), (1, str(g["totals"]["verses"])), (2, str(g["totals"]["tokens"])),
            (3, str(g["totals"]["fem_i"])), (4, str(g["totals"]["fem_ya"])),
            (5, str(g["totals"]["compound_first"])), (6, other_forms(g["totals"])), (7, "")]])
    fact("таблица 7 — все числовые клетки и итог", f"{len(g['by_sarga'])} строк + итог" + (f"; {bad[:3]}" if bad else ""), not bad)

    def fem(sarga):
        return gs[sarga]["fem_i"] + gs[sarga]["fem_ya"]

    need("порядок сцен",
         f"{WORDS[gs[22]['compound_first']]} из {WORDS_GEN[gs[22]['tokens']]} вхождений — его титулы, "
         f"и лишь {WORDS[fem(22)]} — женские формы",
         f"сарга 23: {fem(23)} из {gs[23]['tokens']}", f"сарга 24: {fem(24)} из {gs[24]['tokens']}",
         f"({fem(25)} из {gs[25]['tokens']})")
    fact("сарга 25: единственное неженское — irregular",
         str({k: gs[25][k] for k in ("fem_i", "fem_ya", "irregular", "tokens")}),
         gs[25]["irregular"] == 1 and fem(25) == gs[25]["tokens"] - 1)
    need("доля блока",
         f"{sh['block_tokens']} из {sh['kanda_tokens']} вхождений", f"({ru(sh['block_tokens_pct_of_kanda'], 1)} %)",
         f"{sh['block_verses']} из {ru(sh['kanda_verses'])}", f"({ru(sh['block_verses_pct_of_kanda'], 1)} %)",
         f"{ru(sh['block_tokens_per_100_verses'], 1)} на сто стихов против {ru(sh['kanda_tokens_per_100_verses'], 1)}")
    need("женский род: блок и канда",
         f"— {sh['block_female_i_plus_ya']}, и по всей канде {sh['kanda_female_i_plus_ya']} вместо {sh['kanda_female_i']}",
         f"({ru(sh['block_female_i_pct_of_kanda_female_i'], 1)} → "
         f"{ru(sh['block_female_i_plus_ya_pct_of_kanda_female_i_plus_ya'], 1)} %)")
    need("отсылка к таблице 6", "(таблица 6)")

    # ---- лесный ростр
    need("лесный ростр", f"{e['source_entry_count']} запись", f"{e['entries_selected']} записях",
         f"{WORDS[len(e['roster']) - 1]} мужчин и одна женщина")
    fact("ростр источника — 7 имён, все названы в тексте", ", ".join(e["roster"]),
         len(e["roster"]) == 7 and all(ROSTER_SPELLING.get(n, n) in flat for n in e["roster"]))
    third = [x["name"] for x in e["entries"] if x["class"] == "third_party"]
    need("вне носителя записи", *third)
    need("вне ростра — 6 записей", f"{e['by_class']['rakshasa_named']}", "Раване, Вибхишане, Субаху и ракшаси Симхике",
         "Тарака в источнике и «якшини», и «ракшаси»")

    # ---- §1.4.2: ж. род таблиц 1–2 и «Женской доли» (пересчёт 29-11-2026, fem_i + fem_ya)
    rec = json.loads((HERE / "a74_feminine_recount_2026-11-29.json").read_text(encoding="utf-8"))
    rk = {r["kanda"]: r for r in rec["by_kanda"]}

    def share(kanda):
        r = rk[kanda]
        return ru(round(100 * r["fem_total"] / r["family"], 1), 1)

    def row_micro(kanda):
        r = rk[kanda]
        return f"| {kanda} | {r['family']} | {r['fem_total']} | {r['masc_other']} | {share(kanda)} % |"

    checks.append(("§1.4.2: «— и по его владыке» внесено",
                   "война названа по своему противнику — и по его владыке",
                   "война названа по своему противнику — и по его владыке" in draft_flat, []))
    checks.append(("§1.4.2: ж. пассаж пересчитан (90 из 164, 44 из 90, 54,9 %)",
                   f"{rec['sundara']['fem_total']} из {rec['totals']['fem_total']}",
                   all(needle in draft_flat for needle in (
                       f"{rec['sundara']['fem_total']} из {rec['totals']['fem_total']} вхождений",
                       f"({ru(round(100 * rec['sundara']['fem_total'] / rec['totals']['fem_total'], 1), 1)} %)",
                       "(44 из 90)")), []))
    checks.append(("таблица 1: ж. колонка (Аранья/Сундара/Юддха/Всего)",
                   f"{rk['Аранья']['fem_total']}/{rk['Сундара']['fem_total']}/"
                   f"{rk['Юддха']['fem_total']}/{rec['totals']['fem_total']}",
                   all(needle in draft_flat for needle in (
                       f"| Аранья | 2 242 | 277 | {rk['Аранья']['fem_total']} | 21 | 12,4 |",
                       f"| Сундара | 2 536 | 326 | {rk['Сундара']['fem_total']} | 62 | 12,9 |",
                       f"| Юддха | 5 209 | 877 | {rk['Юддха']['fem_total']} | 98 | 16,8 |",
                       f"| **Всего** | **18 320** | **1 566** | **{rec['totals']['fem_total']}** | "
                       f"**193** | **8,5** |")), []))
    checks.append(("«Женская доля»: шапка и строки таблицы",
                   "ж. (rākṣasī + rākṣasy-)",
                   all(needle in draft_flat for needle in (
                       "| Книга | rākṣasa- всего | ж. (rākṣasī + rākṣasy-) | м./н. | ж. доля |",
                       row_micro("Бала"), row_micro("Аётья"), row_micro("Аранья"),
                       row_micro("Кишкиндха"), row_micro("Сундара"), row_micro("Юддха"),
                       f"| Всего | 1 566 | {rec['totals']['fem_total']} | "
                       f"{ru(rec['totals']['masc_other'])} | {ru(rec['totals']['fem_share_pct'], 1)} % |")), []))
    pf = rec["sundara"]["per_sarga_fem"]
    blk = sum(pf[str(s)] for s in range(22, 28))
    weep = sum(pf.get(str(s), 0) for s in range(14, 22))
    s2326 = sum(pf[str(s)] for s in range(23, 27))
    rest_karta = rec["sundara"]["fem_total"] - blk - weep - pf["58"] - pf["65"]
    checks.append(("«Женская доля»: карта 90 (блок/23–26/плач/58/65/россыпь)",
                   f"{blk}/{s2326}/{weep}/{pf['58']}/{pf['65']}/{rest_karta}",
                   all(needle in draft_flat for needle in (
                       f"Карта 90 ж. вхождений Сундары: стражи Ашока-рощи {blk} "
                       f"(сарги 23–26 несут {s2326})",
                       f"блок плача Ситы (сарги 14–21) — {weep}, пересказ Ханумана (58) — {pf['58']}",
                       f"возвращение (65) — {pf['65']}, остальное — {rest_karta} россыпью "
                       f"по саргам 1–59")), []))
    checks.append(("«Женская доля»: нормы и доли (8–10 %, Юддха, Сундара)",
                   f"Юддха {share('Юддха')} %, Сундара {ru(rec['sundara']['fem_share_pct'], 1)} %",
                   all(needle in draft_flat for needle in (
                       "норма — 8–10 % женских токенов",
                       f"({share('Юддха')} % — свыше 95 % токенов мужские)",
                       "почти втрое",
                       f"выше нормы ({ru(rec['sundara']['fem_share_pct'], 1)} %)")), []))

    # ---- §1.4.5: первое предложение сужено; второй шаг (вывод) внесён 29-11-2026, старого вывода нет
    need("§1.4.5: первое предложение сужено до класса", SENT_145_NEW)
    checks.append(("§1.4.5: старая формулировка «всего два» ушла из драфта", SENT_145_OLD,
                   SENT_145_OLD not in draft_flat, []))
    need("§1.4.5: второй шаг внесён — вывод сужен (руление 29-11-2026)",
         "чужого в «Рамаяне» не уподобляют ракшасу")
    checks.append(("§1.4.5: старый вывод «не служит похвалой» ушёл из драфта", "не служит похвалой",
                   "не служит похвалой" not in draft_flat, []))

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
