#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""a74_c_branch_n1_n4.check_draft — числовой журнал подраздела 1.4.2a драфта M02.

Сверяет каждое печатное число и каждую клетку таблиц подраздела 1.4.2a
статьи M02 (articles/intro_article_lp5_draft.md: «Слово rākṣasa- за пределами
«Рамаяны»: перепись по корпусу» — внесён из стейдж-файла H8579 по рулению
М.Г. 29-11-2026, H8716; таблицы 4–5 — по порядку появления в драфте) с ключами JSON
a74_c_branch_n1_n4.json (слой H8579, пин корпуса — тот же, что у свипа).
Ничего не считает заново и ничего не пишет.
Выход 0 — все сверки сошлись; 1 — есть расхождения (список на экране);
2 — слой H8579 не тот (sha256), пин разошёлся или подраздел не найден в драфте.

    python data/analysis/a74_c_branch_n1_n4.check_draft.py [путь-к-драфту]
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
N14_SHA256 = "f4571c5a6e0cd1b9c66b89b7390e438afd54f2297f172ea7b4cddd31bc470348"
PIN = "f6ec30f2fc0340189a39be8f47a792988f9f4784"

H1, H1_END = "#### 1.4.2a. Слово rākṣasa- за пределами «Рамаяны»", "#### 1.4.3."
H_PREV = "#### Юддха-срез: слово внутри книги войны"       # подраздел стоит после него
T_STRATA, T_KANDA = "Таблица 4.", "Таблица 5."    # по порядку появления в драфте (1–7)
T_VULGATE = "Таблица 1."                                    # вульгата — таблица самого драфта
DRAFT_CAPTIONS = [1, 2, 3, 4, 5, 6, 7]                      # подписи драфта по порядку появления

# Слои в порядке таблицы 6: русское имя в драфте → ключ JSON.
STRATA = (
    ("Архаический ведийский", "archaic_vedic"),
    ("Поздневедийская обрядовая проза", "late_vedic_ritual"),
    ("Дхарма", "dharma"),
    ("Медицина", "medicine"),
    ("Раса-шастра", "rasa"),
    ("Тантра", "tantra"),
    ("Эпосы («Рамаяна», «Махабхарата», Harivaṃśa)", "epic"),
    ("Прочее", "other"),
)
# Канды в порядке таблицы 7: № в JSON → имя в драфте (как в таблице 1 драфта).
KANDA = {1: "Бала", 2: "Аётья", 3: "Аранья", 4: "Кишкиндха", 5: "Сундара", 6: "Юддха", 7: "Uttara"}
# Плотности в тексте: группа → как она названа в абзаце «Эпос».
DENSITY = (
    ("Rāmāyaṇa", "— {} слова на 10 000 токенов"),
    ("Mahābhārata", "«Махабхарате» — {},"),
    ("Kathāsaritsāgara", "«Kathāsaritsāgara» — {},"),
    ("Bhāratamañjarī", "«Bhāratamañjarī» — {};"),
    ("Harivaṃśa", "Harivaṃśa ({})"),
    ("Matsyapurāṇa", "Matsyapurāṇa ({})"),
    ("Garuḍapurāṇa", "Garuḍa {}"),
    ("Viṣṇupurāṇa", "Viṣṇu {}"),
    ("Kūrmapurāṇa", "Kūrma {}"),
)
WORDS = {4: ("четыре", "четырежды")}      # число → («Ещё четыре», «лишь четырежды»)
VULGATE_SUNDARA_SARGAS = "68"             # вне JSON слоя: data/edition_comparison/book_summary.json
MINUS = "\u2212"                          # «−» в колонке «Разность»


def ru(value, nd=0):
    """Число в печатном виде текста: запятая в дроби, пробел в разрядах."""
    return f"{value:,.{nd}f}".replace(",", "\u00a0").replace(".", ",").replace("\u00a0", " ")


def dens(value, nd=2):
    """Плотность с `nd` знаками; ноль печатится как «0» (как в таблице 6)."""
    return "0" if value == 0 else ru(value, nd)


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


def compare(rows, wanted):
    """wanted: ожидаемые строки (каждая — список клеток); «шапка» и разделитель пропущены."""
    bad = []
    body = rows[2:] if rows else []
    if len(body) != len(wanted):
        bad.append(("row count", len(body), len(wanted)))
    for n, (row, want) in enumerate(zip(body, wanted)):
        got = cells(row)
        for idx, value in enumerate(want):
            if idx >= len(got) or got[idx] != value:
                bad.append((n, idx, got[idx] if idx < len(got) else None, value))
    return bad


def main():
    draft_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DRAFT
    raw = (HERE / "a74_c_branch_n1_n4.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != N14_SHA256:
        print(f"[H8716-FAIL] sha256 a74_c_branch_n1_n4.json {digest[:12]} ≠ {N14_SHA256[:12]}: "
              "слой H8579 изменился — журнал к нему не привязан")
        return 2
    d = json.loads(raw.decode("utf-8"))
    if d["corpus"]["pin"] != PIN:
        print("[H8716-FAIL] пин корпуса в JSON не совпал с " + PIN)
        return 2
    lines = draft_path.read_text(encoding="utf-8").split("\n")
    sec = between(lines, H1, H1_END)
    if sec is None:
        print("[H8716-FAIL] подраздел 1.4.2a (или §1.4.3 после него) не найден в драфте")
        return 2
    flat = flatten("\n".join(sec))
    n1, n2, n3, n4, au, gp = d["n1"], d["n2"], d["n3"], d["n4"], d["audit"], d["groups"]
    rank = {r["group"]: r["simple_per"] for r in n2["rank_by_simple_per"]}
    cmp_ = {r["kanda"]: r for r in n4["comparison"]}
    checks = []

    def need(label, *strings):
        missing = [s for s in strings if s not in flat]
        checks.append((label, " · ".join(strings), not missing, missing))

    def fact(label, detail, ok):
        checks.append((label, detail, bool(ok), []))

    # ---- размещение и подписи
    i1 = next(n for n, ln in enumerate(lines) if ln.startswith(H1))
    ip = next((n for n, ln in enumerate(lines) if ln.startswith(H_PREV)), None)
    fact("подраздел стоит после «Юддха-среза», в конце §1.4.2", f"lines {ip} < {i1}",
         ip is not None and ip < i1)
    checks.append(("в подразделе нет остатков стейдж-файла",
                   "«[Стейдж]», «Для автора», «Числовой журнал», «**Таблица»",
                   not any(s in flat for s in ("[Стейдж]", "Для автора", "Числовой журнал", "**Таблица")), []))
    for cap in (T_STRATA, T_KANDA):
        checks.append((f"подпись {cap} ровно один раз в драфте", f"count={sum(1 for ln in lines if ln.startswith(cap))}",
                       sum(1 for ln in lines if ln.startswith(cap)) == 1, []))
    captions = [int(m.group(1)) for ln in lines for m in [re.match(r"^Таблица (\d+)\.", ln)] if m]
    fact("подписи таблиц драфта идут по порядку появления", str(captions), captions == DRAFT_CAPTIONS)

    # ---- вступление и «Два стема»
    need("корпус: тексты · токены",
         f"{d['corpus']['groups_total']} текстов", f"{ru(d['corpus']['tokens_total'])} токенов")
    need("«Ригведа»: старый стем", f"его там {gp['Ṛgveda']['old_rakshas_lemma']}.")
    av = n1["strata"]["archaic_vedic"]
    need("архаический слой: тексты · старый стем · существительного нет · оба вхождения",
         f"{av['groups']} текстов", f"старый стем даёт {av['old_rakshas_lemma']} вхождений",
         "**ни одного существительного**", "Оба его вхождения в этом слое — прилагательное")
    fact("архаический слой: существительное 0, прилагательное 2 — и в аудите «качество» 2",
         f"noun={av['simple_noun']} adj={av['simple_adj']} quality={au['non_epic_senses']['archaic_vedic']['quality']}",
         av["simple_noun"] == 0 and av["simple_adj"] == 2
         and au["non_epic_senses"]["archaic_vedic"]["quality"] == 2)
    pre = au["pre_epic_being_noun"]
    fact("доэпическое существо-существительное — одно, Gopathabrāhmaṇa",
         "; ".join(f"{t['group']} {t['locus']}" for t in pre),
         len(pre) == 1 and pre[0]["group"] == "Gopathabrāhmaṇa")
    need("Gopathabrāhmaṇa 2.2.5 в тексте", "Gopathabrāhmaṇa (2.2.5)")

    # ---- «Прилагательное раньше существительного»
    lv, dm = au["non_epic_senses"]["late_vedic_ritual"], au["non_epic_senses"]["dharma"]
    marriage, rite, being = lv["marriage"] + dm["marriage"], lv["rite"] + dm["rite"], dm["being"]
    need("вид брака · класс обрядов · существо в дхарме",
         f"смрити {marriage} его вхождения — это вид брака",
         f"Ещё {WORDS[rite][0]} — класс обрядов",
         f"в дхарма-текстах лишь {WORDS[being][1]}")
    fact("числа согласуются со словами («четыре», «четырежды»)", f"rite={rite} being={being}",
         rite in WORDS and being in WORDS)

    # ---- «Эпос»
    es, tot = n1["epic_share"], n1["totals"]
    need("два эпоса: простой стем · счёт начертаний",
         f"{ru(es['two_epics_simple'])} из {ru(tot['simple'])} вхождений простого стема во всём корпусе — "
         f"{ru(es['two_epics_simple_pct'], 1)} %",
         f"{ru(es['two_epics_form_family'])} из {ru(tot['form_family'])}, то есть "
         f"{ru(es['two_epics_form_family_pct'], 1)} %")
    for group, pattern in DENSITY:
        need(f"плотность: {group}", pattern.format(ru(rank[group], 1)))
    ut = n4["by_kanda"]["7"]
    need("Uttarakāṇḍa", f"{ut['simple']} вхождений простого стема на {ut['files']} сарг")

    # ---- «Махабхарата»
    bp = n3["by_parvan"]
    need("«Махабхарата» по парвам",
         f"{n3['totals']['simple']} вхождений простого стема распределены",
         f"(Vana) даёт {bp['3']['simple']},",
         f"вместе {bp['7']['simple'] + bp['6']['simple']} (",
         f"ещё {bp['1']['simple']} приходится на")
    # Числа в скобках привязаны к названиям книг в том порядке, в котором они названы
    # (дефект стейдж-файла H8579, найден верификатором H8716: «Bhīṣma и Droṇa … (163 и 119)»).
    by_name = {row["parvan"]: row["simple"] for row in bp.values()}
    pair = re.search(r"([\w]+) и ([\w]+) — вместе (\d+) \((\d+) и (\d+)\)", flat)
    fact("боевые книги: каждое число — за своей книгой",
         pair.group(0) if pair else "фраза «X и Y — вместе N (n и m)» не найдена",
         bool(pair) and by_name.get(pair.group(1)) == int(pair.group(4))
         and by_name.get(pair.group(2)) == int(pair.group(5))
         and int(pair.group(4)) + int(pair.group(5)) == int(pair.group(3)))
    fact("Droṇa + Bhīṣma = 282; названия книг как в JSON",
         f"{bp['7']['parvan']} {bp['7']['simple']} + {bp['6']['parvan']} {bp['6']['simple']}; "
         f"{bp['3']['parvan']}; {bp['1']['parvan']}",
         bp["7"]["parvan"] == "Droṇa" and bp["6"]["parvan"] == "Bhīṣma" and bp["3"]["parvan"] == "Vana"
         and bp["1"]["parvan"] == "Ādi" and bp["7"]["simple"] + bp["6"]["simple"] == 282)

    # ---- «После эпоса» и «Технические смыслы»
    ot, so = n1["strata"]["other"], au["non_epic_senses"]["other"]
    need("после эпоса",
         f"{ot['simple']} вхождений в пуранах",
         f"— {ru(n2['strata_density']['other']['simple_per'], 1)} слова на 10 000 токенов против "
         f"{ru(n2['strata_density']['archaic_vedic']['simple_per'], 2)}",
         f"(Kathāsaritsāgara {ru(rank['Kathāsaritsāgara'], 1)}; "
         f"Bhāratamañjarī {ru(rank['Bhāratamañjarī'], 1)})",
         f"Из {ot['form_family']} форм семейства {so['being']}")
    me, md = au["non_epic_senses"]["medicine"], n1["strata"]["medicine"]
    need("технические смыслы",
         f"жизнь — {au['by_label']['technical']} вхождений",
         f"({me['being']} из {md['form_family']} вхождений)",
         f"(ещё {WORDS[me['label']][0]})")

    # ---- «Устойчивость»: DCS ↔ вульгата
    need("рамка сарг: всего · Сундара · вульгата",
         f"в DCS {n4['totals']['dcs']['files']} сарг, Сундара — {cmp_[5]['dcs_sargas']} сарг "
         f"(в вульгате — {VULGATE_SUNDARA_SARGAS})")
    need("разность с таблицей 1 на трёх книгах",
         "Yuddha ({} против {}), Araṇya ({} против {}), Sundara ({} против {})".format(
             ru(cmp_[6]["dcs_form_family"]), ru(cmp_[6]["vulgate_form_family"]),
             ru(cmp_[3]["dcs_form_family"]), ru(cmp_[3]["vulgate_form_family"]),
             ru(cmp_[5]["dcs_form_family"]), ru(cmp_[5]["vulgate_form_family"])))

    # ---- таблица 4: слои
    sd = n2["strata_density"]
    rows6 = table_before(sec, T_STRATA)
    bad = compare(rows6, [[
        name, str(n1["strata"][key]["groups"]), ru(n1["strata"][key]["simple_noun"]),
        ru(n1["strata"][key]["simple_adj"]), ru(n1["strata"][key]["simple_fem"]),
        ru(n1["strata"][key]["old_rakshas_lemma"]),
        f"{dens(sd[key]['simple_per'])} / {dens(sd[key]['old_per'])}"] for name, key in STRATA])
    fact("таблица 4 — все клетки по слоям", f"{len(STRATA)} строк" + (f"; {bad[:3]}" if bad else ""), not bad)

    # ---- таблица 5: канды; колонка «в вульгате» = таблица 1 самого драфта
    rows7 = table_before(sec, T_KANDA)
    bad = compare(rows7, [
        [KANDA[k], str(cmp_[k]["dcs_sargas"]), ru(cmp_[k]["dcs_form_family"]),
         ru(cmp_[k]["vulgate_form_family"]), f"{MINUS}{abs(cmp_[k]['delta_form_family_dcs_minus_vulgate'])}"]
        for k in range(1, 7)] + [[
        KANDA[7], str(ut["files"]), ru(ut["form_family"]),
        "— (в переписи вульгаты нет)", "—"]])
    fact("таблица 5 — все клетки по кандам", "6 строк + Uttara" + (f"; {bad[:3]}" if bad else ""), not bad)
    rows1 = table_before(lines, T_VULGATE)
    vulgate1 = {cells(r)[0]: cells(r)[2] for r in (rows1 or [])[2:]} if rows1 else {}
    fact("таблица 5 «в вульгате» = таблица 1 драфта (rākṣasa- по книгам)",
         "; ".join(f"{KANDA[k]}:{vulgate1.get(KANDA[k])}/{cmp_[k]['vulgate_form_family']}" for k in range(1, 7)),
         all(vulgate1.get(KANDA[k]) == str(cmp_[k]["vulgate_form_family"]) for k in range(1, 7)))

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
