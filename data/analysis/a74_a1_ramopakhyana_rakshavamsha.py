#!/usr/bin/env python3
"""A74, пробел A1 (вторая половина): Rāmopākhyāna ↔ rakṣovaṃśa — воспроизводимый материал (H8691).

Числовая единица без прозы статьи: два места корпуса DCS на пине выписаны по
токенам, таблица соответствия имён и поколений собрана из словоформ, слово
rākṣasa- в обоих отрывках посчитано по лемме и по начертанию — тем же методом,
что a74_c_branch_n1_n4.py (H8579) и a74_a_registers.py (H8641). Один прогон —
один JSON; интерпретация сопоставления и тезис (A2) — за автором, здесь их нет.

  Rāmopākhyāna  Mahābhārata, парван 3, главы 258–259: рамка вопроса о рождении
                Рамы и Раваны (258) и родословная ракшасов (259).
  rakṣovaṃśa    Rāmāyaṇa, Uttarakāṇḍa, сарги 2–9: от объявления родословной
                («ahaṃ te rāvaṇasyedaṃ kulaṃ janma», Utt. 2) до рождения четырёх
                детей Вишраваса и Кайкаши (Utt. 9).

Границы отрывков — целые файлы-главы корпуса (один файл = одна глава / сарга по
метке «## chapter»); номера глав заданы ниже явно, начало и конец отрывка
проверяются по опорным предложениям.

Пин — как в a74_c_branch_n1_n4.py: клон корпуса обязан стоять на пине свипа
f6ec30f2…; иначе ненулевой выход, числа НЕ пишутся. Каждая сумма сверяется
(итог = сумма по главам = сумма по леммам = сумма по словоформам = число
выписанных токенов); расхождение — тоже ненулевой выход. Повторный прогон на том
же пине — байт-идентичный JSON (таймстампов нет).

Usage: python3 a74_a1_ramopakhyana_rakshavamsha.py [--corpus DIR] [--selftest]
  --selftest   отрицательный тест пина на самодостаточном репозитории с одним
               коммитом (во временной папке): ненулевой выход, JSON не пишется;
               плюс проверка записи локуса.
Выход: a74_a1_ramopakhyana_rakshavamsha.json рядом со скриптом; в stdout — сводка.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
OUT = HERE / "a74_a1_ramopakhyana_rakshavamsha.json"
N14_JSON = HERE / "a74_c_branch_n1_n4.json"

sys.path.insert(0, str(HERE))
import a74_c_branch_n1_n4 as n14  # noqa: E402 — метод H8579: классы, счётчики, семья
import a74_a_registers as areg  # noqa: E402 — метод H8641: чтение с пина, desc/asc

PIN = areg.PIN
EXIT_NO_JSON = 3     # клон не на пине / корпус не читается — числа не пишутся
EXIT_MISMATCH = 4    # суммы не сошлись — числа не пишутся

MBH, RAM = "Rāmopākhyāna", "rakṣovaṃśa"
PARVAN = 3
KANDA = "Utt"
# Отрывки: целые главы. Начало и конец проверяются по опорным предложениям
# (подстрока в # text): глава, где опоры нет, — не та глава.
PASSAGES = {
    MBH: {
        "group": "Mahābhārata",
        "chapters": [258, 259],
        "file_re": re.compile(r"^Mahābhārata-\d+-MBh, 3, (\d+)-\d+\.conllu$"),
        "chapter_re": re.compile(r"^MBh, 3, (\d+)$"),
        "cite": "Mahābhārata, парван 3, главы 258–259",
        "ru": "родословная ракшасов в Rāmopākhyāna (Mahābhārata, парван 3)",
        "anchors": {258: "rāvaṇasyāpi te janma", 259: "pulastyasya tu yaḥ krodhād"},
    },
    RAM: {
        "group": "Rāmāyaṇa",
        "chapters": list(range(2, 10)),
        "file_re": re.compile(r"^Rāmāyaṇa-\d+-Rām, Utt, (\d+)-\d+\.conllu$"),
        "chapter_re": re.compile(r"^Rām, Utt, (\d+)$"),
        "cite": "Rāmāyaṇa, Uttarakāṇḍa, сарги 2–9",
        "ru": "rakṣovaṃśa (Rāmāyaṇa, Uttarakāṇḍa)",
        "anchors": {2: "ahaṃ te rāvaṇasyedaṃ kulaṃ janma",
                    9: "kaikasyāḥ paścimaḥ sutaḥ"},
    },
}
# Имена: русская подпись · IAST · [(лемма корпуса, фильтр FORM или None)] · строка роли
# (рукописно; факты — формы и локусы — из корпуса) · отрывки, где лемма — не имя.
# Псевдонимы (одно имя под двумя леммами DCS) — две записи в одном списке. Токен,
# не прошедший фильтр или попавший в «не имя», не выбрасывается молча: он попадает
# в excluded отрывка с причиной.
NAMES = [
    ("Праджапати", "Prajāpati", [("prajāpati", None)],
     "прародитель, от которого идёт род", ()),
    ("Брахма", "Brahmā", [("brahman", r"^brahmā")],
     "бог-праджапати; из леммы brahman взяты только формы на brahmā (м. р.: brahmā, "
     "brahmāṇaṃ) — формы brahma «священное слово / брахман-», brahman «о брахман» "
     "остались в excluded", ()),
    ("Пуластья", "Pulastya", [("pulastya", None)], "сын Праджапати; родоначальник", ()),
    ("пауластья", "Paulastya", [("paulastya", None)], "«из рода Пуластьи»", ()),
    ("Вишравас", "Viśravas", [("viśravas", None)], "сын Пуластьи", ()),
    ("Тринабинду", "Tṛṇabindu", [("tṛṇabindu", None)], "царь; его дочь — мать Вишраваса", ()),
    ("Деваварнини", "Devavarṇinī", [("devavarṇinī", None)],
     "дочь Бхарадваджи, мать Вайшраваны", ()),
    ("Бхарадваджа", "Bharadvāja", [("bharadvāja", None)], "отец Деваварнини", ()),
    ("Вайшравана / Кубера", "Vaiśravaṇa / Kubera", [("vaiśravaṇa", None), ("kubera", None)],
     "сын Вишраваса; владыка Ланки до Раваны", ()),
    ("Налакубара", "Nalakūbara", [("nalakūbara", None)], "сын Вайшраваны", ()),
    ("Пушпотката", "Puṣpotkaṭā", [("puṣpotkaṭā", None)],
     "Rāmopākhyāna: ракшаси, мать Кумбхакарны и Дашагривы; Uttarakāṇḍa: дочь Сумали, "
     "сестра Кайкаши", ()),
    ("Малини", "Mālinī", [("mālinī", None)], "ракшаси, мать Вибхишаны", ()),
    ("Рака", "Rākā", [("rākā", None)],
     "Rāmopākhyāna: ракшаси, мать Кхары и Шурпанакхи; Uttarakāṇḍa: дочь Сумали, "
     "сестра Кайкаши", ()),
    ("Кайкаши", "Kaikasī", [("kaikasī", None)],
     "дочь Сумали и Кетумати, мать четверых детей Вишраваса", ()),
    ("Кетумати", "Ketumatī", [("ketumatī", None)], "супруга Сумали", ()),
    ("Равана / Дашагрива", "Rāvaṇa / Daśagrīva",
     [("rāvaṇa", None), ("daśagrīva", None), ("daśānana", None)],
     "сын Вишраваса; одно имя под тремя леммами", ()),
    ("Кумбхакарна", "Kumbhakarṇa", [("kumbhakarṇa", None)], "брат Раваны", ()),
    ("Вибхишана", "Vibhīṣaṇa", [("vibhīṣaṇa", None)], "брат Раваны", ()),
    ("Шурпанакха", "Śūrpaṇakhā", [("śūrpaṇakhā", None)], "сестра Раваны", ()),
    ("Кхара", "Khara", [("khara", None)],
     "брат Шурпанакхи; в Uttarakāṇḍa 2–9 лемма khara — нарицательное (ослы; "
     "kharanisvanāḥ «с резким звуком»), в имя не взято", (RAM,)),
    ("Хети", "Heti", [("heti", None)], "ракшас; отец Видьюткеши", ()),
    ("Прахети", "Praheti", [("praheti", None)], "брат Хети", ()),
    ("Бхая", "Bhayā", [("bhayā", None)], "супруга Хети, мать Видьюткеши", ()),
    ("Видьюткеша", "Vidyutkeśin", [("vidyutkeśin", None)], "сын Хети; отец Сукеши", ()),
    ("Сандхья", "Saṃdhyā", [("saṃdhyā", None)], "супруга Видьюткеши, мать Сукеши", ()),
    ("Девавати", "Devavatī", [("devavatī", None)],
     "мать троих сыновей Сукеши; отец её — гандхарв Grāmaṇī, чьё имя в Utt. 5.2a "
     "есть в # text, но не дошло до строк токенов DCS (в слой по токенам не попадает)", ()),
    ("Сукеша", "Sukeśa", [("sukeśa", None)], "сын Видьюткеши; отец трёх", ()),
    ("Мальяван", "Mālyavān", [("mālyavant", None), ("mālyavanta", None)],
     "сын Сукеши (две леммы DCS)", ()),
    ("Сумали", "Sumālī", [("sumālin", None), ("sumāli", None)],
     "сын Сукеши; отец Кайкаши (две леммы DCS)", ()),
    ("Мали", "Mālī", [("mālin", None)], "сын Сукеши; DCS лемматизирует имя как mālin", ()),
]
NAME_BY_LEMMA = {}
for _ru, _ia, _pairs, _role, _skip in NAMES:
    for _lemma, _rx in _pairs:
        NAME_BY_LEMMA.setdefault(_lemma, []).append((_ia, re.compile(_rx) if _rx else None, _skip))
# Слова родства: предложение с именем и словом родства — свидетельство о поколении.
KINSHIP = {"putra", "suta", "duhitṛ", "pitṛ", "mātṛ", "pitāmaha", "bhātr̥", "patnī",
           "pati", "janman", "apatya", "vaṃśa", "kula", "jan", "ātmaja", "tanaya",
           "prasū", "kanyā", "mātula"}
# Опорные высказывания о родстве (подстрока # text): скрипт сам находит каждое в
# корпусе и записывает локус — в заметке локусы не пишутся «по памяти».
# Высказывание, которого нет ни в одном отрывке, — опечатка (ненулевой выход).
STATEMENTS = {
    "mbh_pulastya_son_of_prajapati": "pulastyo nāma tasyāsīn mānaso dayitaḥ sutaḥ",
    "mbh_vaiśravaṇa_born_of_cow": "tasya vaiśravaṇo nāma gavi putro",
    "mbh_viśravā_from_half_body": "sa jajñe viśravā nāma tasyātmārdhena vai dvijaḥ",
    "mbh_three_attendants": "rākṣasīḥ pradadau tisraḥ pitur vai paricārikāḥ",
    "mbh_three_named": "puṣpotkaṭā ca rākā ca mālinī ca viśāṃ pate",
    "mbh_two_sons_of_puṣpotkaṭā": "puṣpotkaṭāyāṃ jajñāte dvau putrau rākṣaseśvarau",
    "mbh_kumbhakarṇa_daśagrīva": "kumbhakarṇadaśagrīvau balenāpratimau bhuvi",
    "mbh_vibhīṣaṇa_son_of_mālinī": "mālinī janayāmāsa putram ekaṃ vibhīṣaṇam",
    "mbh_khara_śūrpaṇakhā_twins_of_rākā": "rākāyāṃ mithunaṃ jajñe kharaḥ śūrpaṇakhā tathā",
    "mbh_daśagrīva_eldest": "daśagrīvastu sarveṣāṃ jyeṣṭho rākṣasapuṃgavaḥ",
    "mbh_nalakūbara": "īśānena tathā sakhyaṃ putraṃ ca nalakūbaram",
    "utt_genealogy_announced": "ahaṃ te rāvaṇasyedaṃ kulaṃ janma ca rāghava",
    "utt_pulastya_son_of_prajāpati": "purā kṛtayuge rāma prajāpatisutaḥ prabhuḥ",
    "utt_viśravas_founder_of_both_lines": "ubhayor vaṃśakartāraṃ paulastya iti viśrutam",
    "utt_viśravas_son_of_pulastya": "atha putraḥ pulastyasya viśravā munipuṃgavaḥ",
    "utt_devavarṇinī_given": "dadau viśravase bhāryāṃ svāṃ sutāṃ devavarṇinīm",
    "utt_vaiśravaṇa_named": "tasmād vaiśravaṇo nāma bhaviṣyatyeṣa viśrutaḥ",
    "utt_two_origins": "pulastyavaṃśād udbhūtā rākṣasā iti naḥ śrutam",
    "utt_second_origin_announced": "idānīm anyataścāpi saṃbhavaḥ kīrtitastvayā",
    "utt_heti_praheti_brothers": "tatra hetiḥ prahetiśca bhrātarau rākṣasarṣabhau",
    "utt_vidyutkeśa_son_of_heti": "vidyutkeśo hetiputraḥ pradīptāgnisamaprabhaḥ",
    "utt_sukeśa_born_of_saṃdhyā": "saṃdhyāyāstanayāṃ labdhvā vidyutkeśo niśācaraḥ",
    "utt_three_sons_of_sukeśa": "mālyavantaṃ sumāliṃ ca māliṃ ca balināṃ varam",
    "utt_three_sons_restated": "trayaḥ sukeśasya sutāstretāgnisamavarcasaḥ",
    "utt_sumālī_wife_ketumatī": "nāmnā ketumatī nāma prāṇebhyo 'pi garīyasī",
    "utt_sumālī_father": "sumālī janayāmāsa yad apatyaṃ niśācaraḥ",
    "utt_rākā_puṣpotkaṭā_kaikasī": "rākā puṣpotkaṭā caiva kaikasī ca śucismitā",
    "utt_sumāleḥ_prasavāḥ": "kumbhīnasī ca ityete sumāleḥ prasavāḥ smṛtāḥ",
    "utt_kaikasī_sent_to_viśravas": "gaccha viśravasaṃ putri paulastyaṃ varaya svayam",
    "utt_daśagrīva_born": "daśaśīrṣaḥ prasūto 'yaṃ daśagrīvo bhaviṣyati",
    "utt_kumbhakarṇa_born": "tasya tvanantaraṃ jātaḥ kumbhakarṇo mahābalaḥ",
    "utt_śūrpaṇakhā_born": "tataḥ śūrpaṇakhā nāma saṃjajñe vikṛtānanā",
    "utt_vibhīṣaṇa_last_son": "vibhīṣaṇaśca dharmātmā kaikasyāḥ paścimaḥ sutaḥ",
    "utt_vaiśravaṇa_brother": "putra vaiśravaṇaṃ paśya bhrātaraṃ tejasā vṛtam",
    # строка # text, у которой в строках токенов нет первого слова (Grāmaṇī):
    "utt_grāmaṇī_text_line": "grāmaṇīr nāma gandharvo",
}

CHAPTER_RE = re.compile(r"^## chapter: (.+)$")
CHAPTER_ID_RE = re.compile(r"^## chapter_id: (.+)$")
META_RE = re.compile(r"^# (text|sent_id|sent_counter|sent_subcounter) = (.*)$")
LETTERS = {1: "a", 2: "b", 3: "c", 4: "d"}


def fail(msg, code=EXIT_NO_JSON):
    print(f"[H8691-FAIL] {msg}", file=sys.stderr)
    sys.exit(code)


def segment_letter(n):
    return LETTERS.get(n, str(n))


def citation(chapter_no, counter, sub, passage):
    """Локус по разметке корпуса: глава · sent_counter · sent_subcounter.
    «MBh, 3, 258», 26, 1 → «3.258.26a»; «Rām, Utt, 2», 5, 2 → «Utt. 2.5b»."""
    if passage == MBH:
        return f"{PARVAN}.{chapter_no}.{counter}{segment_letter(sub)}"
    return f"{KANDA}. {chapter_no}.{counter}{segment_letter(sub)}"


def read_chapter(text):
    """Один файл-глава CoNLL-U → (метка главы, id главы, предложения).
    Предложение: sent_id · counter · sub · text · токены (строки с целым ID)."""
    chapter, chapter_id = "", ""
    sents, cur = [], None
    for line in text.split("\n"):
        m = CHAPTER_RE.match(line)
        if m:
            chapter = m.group(1).strip()
            continue
        m = CHAPTER_ID_RE.match(line)
        if m:
            chapter_id = m.group(1).strip()
            continue
        m = META_RE.match(line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if key == "text":
                cur = {"text": val, "sent_id": "", "counter": 0, "sub": 0, "tokens": []}
                sents.append(cur)
            elif cur is not None:
                cur[{"sent_id": "sent_id", "sent_counter": "counter",
                     "sent_subcounter": "sub"}[key]] = (
                    val if key == "sent_id" else int(val))
            continue
        if not line or line[0] == "#":
            continue
        cols = line.split("\t")
        if len(cols) < 8 or not cols[0].isdigit():
            continue  # multiword-строки («1-2») и пустые строки — не токены
        cur["tokens"].append([cols[0], cols[1], cols[2], cols[3], cols[5], cols[6], cols[7]])
    return chapter, chapter_id, sents


def new_counters():
    c = n14.counter_bucket()
    # сверх метода H8579: cpd_member — токены семейства с Case=Cpd (DCS режет
    # компаунды на подтокены: rākṣaseśvaraḥ = rākṣasa + īśvara, у обоих своя лемма).
    c.update(sentences=0, form_anusvara=0, form_final_m=0, cpd_member=0)
    return c


def count_token(counters, form, lemma, upos, feats):
    """Метод H8579 (a74_c_branch_n1_n4.py), без изменений; cpd_member — сверх него."""
    counters["tokens"] += 1
    if lemma == n14.OLD_STEM_LEMMA:
        counters["old_rakshas_lemma"] += 1
    if not n14.IAST_FAMILY.search(form):
        return None
    counters["form_family"] += 1
    if "ṃ" in form:
        counters["form_anusvara"] += 1
    if form.endswith("m"):
        counters["form_final_m"] += 1
    if "Case=Cpd" in feats:
        counters["cpd_member"] += 1
    cls = n14.token_class(lemma)
    if cls == "compound":
        counters["compound"] += 1
    elif cls == "cross_morpheme":
        counters["cross_morpheme"] += 1
    else:
        counters["simple"] += 1
        counters["simple_" + n14.pos_class(lemma, upos)] += 1
    return cls


def read_passage(corpus, pin, key, spec):
    """Один отрывок: файлы-главы с пина → счётчики, словоформы, имена, родство."""
    entries, _skipped = areg.corpus_entries(corpus, pin)
    wanted = {str(n) for n in spec["chapters"]}
    files = []
    for sha, path in entries:
        name = path.rsplit("/", 1)[-1]
        if path.split("/")[1] != spec["group"]:
            continue
        m = spec["file_re"].match(name)
        if m and m.group(1) in wanted:
            files.append((sha, path, int(m.group(1))))
    files.sort(key=lambda f: f[2])
    if [f[2] for f in files] != list(spec["chapters"]):
        fail(f"{key}: файлы глав {spec['chapters']} не найдены целиком на пине "
             f"(есть: {[f[2] for f in files]})")
    proc = subprocess.Popen(["git", "-C", str(corpus), "cat-file", "--batch"],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def blob_text(sha):
        proc.stdin.write((sha + "\n").encode())
        proc.stdin.flush()
        header = proc.stdout.readline().decode()
        hp = header.split()
        if len(hp) != 3 or hp[1] != "blob":
            fail(f"блоб {sha} недоступен ({header.strip()[:60]})")
        size = int(hp[2])
        data = proc.stdout.read(size + 1)
        return data[:-1].decode("utf-8", "replace")

    total = new_counters()
    by_chapter, by_lemma, by_form, old_forms = {}, {}, {}, {}
    occurrences, name_hits, kinship, excluded, sent_out = [], [], [], [], []
    file_names = []
    for sha, path, ch in files:
        text = blob_text(sha)
        chapter, chapter_id, sents = read_chapter(text)
        m = spec["chapter_re"].match(chapter)
        if not m or int(m.group(1)) != ch:
            fail(f"{key}: метка «## chapter: {chapter}» ≠ имени файла {path.rsplit('/', 1)[-1]}")
        texts = " ".join(s["text"] for s in sents)
        anchor = spec["anchors"].get(ch)
        if anchor and anchor not in texts:
            fail(f"{key}: опорного предложения «{anchor}» нет в главе {chapter} — не та глава")
        c = new_counters()
        for s in sents:
            s["chapter"] = chapter
            s["cite"] = citation(ch, s["counter"], s["sub"], key)
            s["chapter_no"] = ch
            c["sentences"] += 1
            names_in, kin_in = [], False
            for tid, form, lemma, upos, feats, head, deprel in s["tokens"]:
                cls = count_token(c, form, lemma, upos, feats)
                if lemma == n14.OLD_STEM_LEMMA:
                    old_forms[form] = old_forms.get(form, 0) + 1
                if cls is not None:
                    by_lemma[lemma] = by_lemma.get(lemma, 0) + 1
                    by_form[form] = by_form.get(form, 0) + 1
                    occ = {"cite": s["cite"], "sent_id": s["sent_id"], "chapter": chapter,
                           "chapter_id": chapter_id, "token": int(tid), "form": form,
                           "lemma": lemma, "upos": upos, "feats": feats, "class": cls,
                           "text": s["text"]}
                    occurrences.append(occ)
                for ia, rx, skip in NAME_BY_LEMMA.get(lemma, ()):
                    hit = {"name": ia, "cite": s["cite"], "sent_id": s["sent_id"],
                           "token": int(tid), "form": form, "lemma": lemma,
                           "upos": upos, "feats": feats, "text": s["text"]}
                    if key in skip:
                        hit["why"] = "лемма в этом отрывке — не имя"
                        excluded.append(hit)
                    elif rx is not None and not rx.match(form):
                        hit["why"] = "форма не прошла фильтр имени"
                        excluded.append(hit)
                    else:
                        names_in.append(hit)
                if lemma in KINSHIP:
                    kin_in = True
            name_hits.extend(names_in)
            if names_in and kin_in:
                kinship.append({"cite": s["cite"], "sent_id": s["sent_id"], "text": s["text"],
                                "names": sorted({h["name"] for h in names_in})})
            # выписка по токенам: каждое предложение отрывка — с локусом и токенами
            sent_out.append({"cite": s["cite"], "sent_id": s["sent_id"], "chapter": chapter,
                             "counter": s["counter"], "sub": s["sub"], "text": s["text"],
                             "tokens": [[t[0], t[1], t[2], t[3], t[4]] for t in s["tokens"]]})
        for k in total:
            total[k] += c[k]
        by_chapter[chapter] = c
        file_names.append(path.rsplit("/", 1)[-1])
    proc.stdin.close()
    proc.wait()

    names = {}
    for ru, ia, pairs, role, _skip in NAMES:
        hits = [h for h in name_hits if h["name"] == ia]
        forms = {}
        for h in hits:
            forms[h["form"]] = forms.get(h["form"], 0) + 1
        loci = [{"cite": h["cite"], "sent_id": h["sent_id"], "token": h["token"],
                 "form": h["form"], "lemma": h["lemma"], "upos": h["upos"],
                 "feats": h["feats"], "text": h["text"]} for h in hits]
        names[ia] = {"ru": ru, "lemmas": [l for l, _rx in pairs], "role": role,
                     "tokens": len(hits), "by_form": areg.desc(forms), "loci": loci,
                     "excluded": sum(1 for e in excluded if e["name"] == ia)}
    return {
        "label": spec["ru"], "cite": spec["cite"], "group": spec["group"],
        "chapters": [f"{'MBh, 3,' if key == MBH else 'Rām, Utt,'} {n}" for n in spec["chapters"]],
        "files": file_names,
        "counters": total, "by_chapter": by_chapter,
        "density": {
            "form_family_per10k": n14.per10k(total["form_family"], total["tokens"]),
            "simple_per10k": n14.per10k(total["simple"], total["tokens"]),
            "old_rakshas_lemma_per10k": n14.per10k(total["old_rakshas_lemma"], total["tokens"]),
        },
        "by_lemma": areg.desc(by_lemma), "by_form": areg.desc(by_form),
        "old_lemma_forms": areg.desc(old_forms),
        "sentences": sent_out,
        "occurrences": occurrences, "names": names, "kinship": kinship,
        "excluded": excluded,
    }


def crosscheck(report):
    """Итог = суммы по главам / леммам / словоформам / числу токенов; иначе пусто."""
    checks = {}
    for key, p in report["passages"].items():
        c = p["counters"]
        for k in n14.counter_bucket():
            checks[f"{key}:sum_by_chapter:{k}"] = (
                sum(ch[k] for ch in p["by_chapter"].values()) == c[k])
        checks[f"{key}:sum_by_lemma"] = sum(p["by_lemma"].values()) == c["form_family"]
        checks[f"{key}:sum_by_form"] = sum(p["by_form"].values()) == c["form_family"]
        checks[f"{key}:occurrences"] = len(p["occurrences"]) == c["form_family"]
        checks[f"{key}:simple_split"] = (
            c["simple_noun"] + c["simple_adj"] + c["simple_fem"] + c["simple_other_pos"]
            == c["simple"])
        checks[f"{key}:class_split"] = (
            c["simple"] + c["compound"] + c["cross_morpheme"] == c["form_family"])
        checks[f"{key}:name_loci"] = all(
            n["tokens"] == len(n["loci"]) for n in p["names"].values())
        checks[f"{key}:sentences"] = sum(
            ch["sentences"] for ch in p["by_chapter"].values()) == c["sentences"]
        checks[f"{key}:sentence_rows"] = len(p["sentences"]) == c["sentences"]
        checks[f"{key}:sentence_tokens"] = (
            sum(len(s["tokens"]) for s in p["sentences"]) == c["tokens"])
    both_zero = [ia for _ru, ia, _pairs, _role, _skip in NAMES
                 if all(report["passages"][k]["names"][ia]["tokens"] == 0 for k in report["passages"])]
    checks["names:every_name_seen_in_at_least_one_passage"] = not both_zero
    for key, p in report["passages"].items():
        checks[f"{key}:excluded_listed"] = all(
            n["excluded"] == sum(1 for e in p["excluded"] if e["name"] == ia)
            for ia, n in p["names"].items())
        checks[f"{key}:cpd_le_family"] = p["counters"]["cpd_member"] <= p["counters"]["form_family"]
        checks[f"{key}:old_lemma_forms"] = (
            sum(p["old_lemma_forms"].values()) == p["counters"]["old_rakshas_lemma"])
        # токен — либо имя, либо исключён; одновременно — никогда
        loci_keys = {(l["cite"], l["token"]) for n in p["names"].values() for l in n["loci"]}
        exc_keys = {(e["cite"], e["token"]) for e in p["excluded"]}
        checks[f"{key}:excluded_disjoint_from_names"] = not (loci_keys & exc_keys)
    return checks, both_zero


def build(corpus, corpus_label):
    head = areg.git_bytes(corpus, "rev-parse", "HEAD").decode().strip()
    if head != PIN:
        fail(f"клон не на пине: HEAD {head[:12]} ≠ {PIN[:12]}; числа не пишутся")
    passages = {key: read_passage(corpus, PIN, key, spec) for key, spec in PASSAGES.items()}
    files_read = sum(len(p["files"]) for p in passages.values())
    # опорные высказывания — с локусом из корпуса; ненайденное = опечатка
    statements = {}
    for sk, sub in STATEMENTS.items():
        hits = [{"passage": key, "cite": s["cite"], "sent_id": s["sent_id"], "text": s["text"]}
                for key, p in passages.items() for s in p["sentences"] if sub in s["text"]]
        if not hits:
            fail(f"опорное высказывание «{sub}» не найдено ни в одном отрывке — "
                 f"опечатка в STATEMENTS ({sk})", EXIT_MISMATCH)
        statements[sk] = hits
    report = {
        "script": Path(__file__).name,
        "unit": "H8691 — A74, пробел A1 (вторая половина): Rāmopākhyāna ↔ rakṣovaṃśa — "
                "воспроизводимый материал; интерпретация и тезис (A2) за автором",
        "corpus": {
            "clone_label": corpus_label,
            "pin": PIN,
            "pin_rule": "клон обязан стоять на пине свипа = пину H8579/H8641; иначе ненулевой "
                        "выход, числа не пишутся",
            "files_read": files_read,
            "n14_crosscheck_pin": json.loads(N14_JSON.read_text(encoding="utf-8"))["corpus"]["pin"],
        },
        "method": {
            "reading": "блобы с пина (git ls-tree + cat-file --batch), как a74_a_registers.py; "
                       "*_parsed пропущены",
            "token_line": "CoNLL-U: только строки-токены (ID — целое)",
            "family": "по начертанию — FORM содержит «rākṣas» (IAST_FAMILY H8579); "
                      "по лемме — класс n14.token_class: simple / compound / cross_morpheme",
            "passage": "целые файлы-главы; границы — метка «## chapter» + опорные предложения",
            "locus": "cite = глава · sent_counter · sent_subcounter (a, b, c, d — сегмент стиха "
                     "по разметке корпуса); sent_id — id предложения корпуса",
            "names": "леммы DCS, объявленные в списке NAMES (с фильтром FORM и списком "
                     "отрывков, где лемма — не имя); имя без единого токена в обоих "
                     "отрывках — опечатка в списке (ненулевой выход); токен, не взятый "
                     "в имя, перечислен в excluded с причиной",
            "cpd_member": "сверх метода H8579: токены семейства с Case=Cpd — первый член "
                          "компаунда, который DCS режет на подтокены (rākṣaseśvaraḥ → "
                          "rākṣasa + īśvara); в классе simple, потому что метод считает "
                          "класс по лемме",
            "kinship": "предложение, где есть имя из NAMES и слово родства (KINSHIP) — "
                       "свидетельство о поколении; список — материал таблицы, не её вывод",
            "statements": "STATEMENTS — подстроки # text, найденные скриптом в отрывках; "
                          "локусы заметки берутся только из statements.found",
        },
        "passages": passages,
        "statements": {"count": len(STATEMENTS), "found": statements},
    }
    checks, both_zero = crosscheck(report)
    report["crosscheck"] = checks
    bad = [k for k, ok in checks.items() if not ok]
    if bad:
        fail("суммы не сошлись: " + "; ".join(bad), EXIT_MISMATCH)
    if report["corpus"]["n14_crosscheck_pin"] != PIN:
        fail("пин разошёлся с a74_c_branch_n1_n4.json", EXIT_MISMATCH)
    return report


def write(report, out=OUT):
    # newline="\n" явно: байт-идентичность не зависит от платформы.
    with out.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(report, ensure_ascii=False, indent=1) + "\n")


def summary(report):
    out = {"corpus": report["corpus"], "crosscheck_false": [
        k for k, ok in report["crosscheck"].items() if not ok]}
    out["statements"] = {k: [(h["passage"][:3], h["cite"]) for h in v]
                         for k, v in report["statements"]["found"].items()}
    for key, p in report["passages"].items():
        out[key] = {"counters": p["counters"], "lemmas": len(p["by_lemma"]),
                    "forms": len(p["by_form"]), "kinship_sentences": len(p["kinship"]),
                    "names_present": sorted(ia for ia, n in p["names"].items() if n["tokens"]),
                    "by_chapter": {ch: {"tokens": c["tokens"], "form_family": c["form_family"],
                                        "simple": c["simple"], "compound": c["compound"]}
                                   for ch, c in p["by_chapter"].items()}}
    return out


def selftest():
    """Отрицательный тест пина + запись локуса. Ничего рядом со скриптом не пишет."""
    checks = []

    def check(name, ok):
        checks.append((name, bool(ok)))

    check("cite: MBh 3.258.26a", citation(258, 26, 1, MBH) == "3.258.26a")
    check("cite: Utt. 2.5b", citation(2, 5, 2, RAM) == "Utt. 2.5b")
    check("cite: сегмент 5 без буквы", citation(9, 1, 5, RAM) == "Utt. 9.15")
    with tempfile.TemporaryDirectory() as td:
        repo, out = Path(td) / "one-commit", Path(td) / "out.json"
        (repo / "files").mkdir(parents=True)
        env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t.invalid",
                   GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t.invalid")

        def g(*args):
            return subprocess.run(["git", "-C", str(repo), *args], env=env,
                                  capture_output=True, encoding="utf-8", timeout=60)
        g("init", "-q")
        (repo / "files" / "README.md").write_text("one commit\n", encoding="utf-8")
        g("add", "-A")
        r = g("commit", "-q", "-m", "one")
        check("fixture: репозиторий с одним коммитом собран", r.returncode == 0)
        head = g("rev-parse", "HEAD").stdout.strip()
        check("fixture: HEAD ≠ пин", head and head != PIN)
        code = 0
        try:
            build(repo, "selftest-one-commit")
        except SystemExit as e:
            code = e.code
        check("отрицательный тест пина: ненулевой выход", code == EXIT_NO_JSON)
        check("отрицательный тест пина: JSON не написан", not out.exists())
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("PASS " if ok else "FAIL ") + n)
    print(f"selftest: {'PASS' if not bad else 'FAIL'} ({len(checks) - len(bad)}/{len(checks)})")
    return 1 if bad else 0


def main():
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    override = None
    if "--corpus" in sys.argv:
        try:
            override = sys.argv[sys.argv.index("--corpus") + 1]
        except IndexError:
            fail("--corpus требует значение: путь к клону корпуса")
    corpus, corpus_label = areg.find_corpus(override)
    report = build(corpus, corpus_label)
    write(report)
    print(json.dumps(summary(report), ensure_ascii=False, indent=1))
    print(f"\n[saved] {OUT}")


if __name__ == "__main__":
    main()
