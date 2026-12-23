# a74_a1_ramopakhyana_rakshavamsha — A74, пробел A1 (вторая половина): Rāmopākhyāna ↔ rakṣovaṃśa — воспроизводимый материал (H8691)

_Created: 29-11-2026 · Last updated: 29-11-2026 · Executor: GLM 5.4 (`account:zai-individual-coding-plan/GLM-5.4`, ZCode) · Handoff: [H8691](https://github.com/gasyoun/Uprava/blob/72464736c1ef8c511566a4ed268507bb3626d8e7/handoffs/H8691-GLM_CommentaryStrategies_a74-gap-a1-ramopakhyana-rakshavamsha_28.11.26.md)_

Вторая половина пробела A1 скелета A74 (`articles/A74_rakshasa_article_skeleton.md`, § 4):
сопоставление Rāmopākhyāna «Махабхараты» и rakṣovaṃśa «Рамаяны» как воспроизводимый
материал, а не статья. Единица H8691 — числовая: два места корпуса DCS на пине выписаны
по токенам с локусами, таблица соответствия имён и поколений собрана из словоформ, слово
rākṣasa- посчитано в обоих отрывках по лемме и по начертанию. Интерпретация сопоставления
и тезис (A2) — за автором; драфт M02 и его метадок эта единица не трогала. Руление
М. Г. 28-11-2026: пробел A1 делится на две половины — каталог компаундов и эпитетов
закрыт слоем H8641, сопоставление — отдельная единица (эта).

- Скрипт: [`a74_a1_ramopakhyana_rakshavamsha.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/a74_a1_ramopakhyana_rakshavamsha.py)
- JSON: [`a74_a1_ramopakhyana_rakshavamsha.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/a74_a1_ramopakhyana_rakshavamsha.json) — sha256 `482e39bdd48d35edb181b6b0febd7c575fe39c61390a326cc2fb751bcac22bef`
- Сверка этой заметки: [`a74_a1_ramopakhyana_rakshavamsha.check_readme.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/a74_a1_ramopakhyana_rakshavamsha.check_readme.py)

## Отрывки и правило пина

| Отрывок | Текст | Файлы-главы корпуса | Граница |
|---|---|---|---|
| Rāmopākhyāna | Mahābhārata, парван 3, главы 258–259 | `Mahābhārata-0555-MBh, 3, 258-2832.conllu`, `Mahābhārata-0556-MBh, 3, 259-2833.conllu` | рамка вопроса о рождении Рамы и Раваны (258) и родословная ракшасов (259) |
| rakṣovaṃśa | Rāmāyaṇa, Uttarakāṇḍa, сарги 2–9 | `Rāmāyaṇa-0507…0514-Rām, Utt, 2…9-*.conllu` (8 файлов) | от объявления родословной `Utt. 2.3a` до рождения четвёртого ребёнка Вишраваса и Кайкаши `Utt. 9.27b` |

Отрывок — целые файлы-главы: один файл корпуса = одна глава (сарга) по метке `## chapter`.
Начало и конец проверяются по опорным предложениям; глава, где опоры нет, — не та глава
(ненулевой выход). Локус — по разметке корпуса: глава · `sent_counter` · `sent_subcounter`
(a, b, c, d — сегмент стиха), рядом всегда `sent_id` корпуса.

Пин — как в `a74_c_branch_n1_n4.py` (H8579) и `a74_a_registers.py` (H8641): клон
`dcs-conllu` обязан стоять на `f6ec30f2fc0340189a39be8f47a792988f9f4784`; иначе ненулевой
выход, числа не пишутся. Блобы читаются с пина (`git ls-tree` + `cat-file --batch`),
`*_parsed` пропущены.

## Слово rākṣasa- в обоих отрывках

Метод — H8579, без изменений: по **начертанию** — FORM содержит `rākṣas` (бакет свипа);
по **лемме** — класс `token_class`: simple (лемма `rākṣasa` / `rākṣasī`), compound,
cross_morpheme. Сверх метода — два счётчика: `cpd_member` (токены семейства с `Case=Cpd`)
и выписка форм старой леммы `rakṣas`.

| | Rāmopākhyāna | rakṣovaṃśa |
|---|---|---|
| Предложений · токенов | 123 · 774 | 613 · 4327 |
| Семейство rākṣasa- по начертанию | 10 | 72 |
| то же на 10 000 токенов | 129.2 | 166.4 |
| по лемме: simple | 10 | 72 |
| из них сущ. (`rākṣasa`) · жен. р. (`rākṣasī`) · прил. | 9 · 1 · 0 | 67 · 3 · 2 |
| compound · cross_morpheme | 0 · 0 | 0 · 0 |
| первый член компаунда (`Case=Cpd`) | 6 | 25 |
| старая лемма `rakṣas` (в семейство не входит) | 3 | 10 |

Формы. Rāmopākhyāna: `rākṣasa` ×6 (все — первый член компаунда: `rākṣasendra`, `rākṣaseśvara`,
`rākṣasapuṃgava`, `rākṣasādhipa`), `rākṣasas` ×1, `rākṣasāt` ×1, `rākṣasāḥ` ×1, `rākṣasīḥ` ×1;
старая лемма: `rakṣas` ×2, `rakṣasā` ×1. rakṣovaṃśa — 14 форм, ведущие `rākṣasa` ×25,
`rākṣasā` ×9, `rākṣasaṃ` ×6, `rākṣasān` ×6, `rākṣasānāṃ` ×6, `rākṣasāḥ` ×5, `rākṣasaḥ` ×4;
анусвара в 14 формах, конечное `-m` в 2; старая лемма — 6 форм (`rakṣas` ×3, `rakṣasām` ×2,
`rakṣasāṃ` ×2, `rakṣasaḥ`, `rakṣaḥ`, `rakṣāṃsi`).

По главам / саргам (семейство по начертанию; старая лемма):

| Глава | Токенов | Предложений | rākṣasa- | `rakṣas` |
|---|---|---|---|---|
| MBh, 3, 258 | 217 | 35 | 1 | 2 |
| MBh, 3, 259 | 557 | 88 | 9 | 1 |
| Rām, Utt, 2 | 449 | 60 | 0 | 0 |
| Rām, Utt, 3 | 448 | 63 | 2 | 1 |
| Rām, Utt, 4 | 439 | 63 | 9 | 1 |
| Rām, Utt, 5 | 604 | 87 | 15 | 0 |
| Rām, Utt, 6 | 779 | 111 | 15 | 0 |
| Rām, Utt, 7 | 710 | 101 | 16 | 5 |
| Rām, Utt, 8 | 354 | 52 | 12 | 1 |
| Rām, Utt, 9 | 544 | 76 | 3 | 2 |

В Uttarakāṇḍa слово сосредоточено в саргах 4–8 (сотворение ракшасов, род Сукеша, война
с якшами); в сарге 9, где рождаются четверо, — три вхождения. В Rāmopākhyāna девять из
десяти приходятся на главу 259.

## Таблица соответствия имён и поколений

Словоформы и локусы — из JSON (`passages.<отрывок>.names`); роль — чтение опорных
высказываний (таблица в конце). «—» — имени нет в отрывке (0 токенов).

| Поколение · роль | Rāmopākhyāna (MBh 3.258–259) | rakṣovaṃśa (Utt. 2–9) |
|---|---|---|
| 0 · прародитель | **Праджапати** `prajāpatiḥ` (`3.258.11a`: «pitāmaho rāvaṇasya sākṣād devaḥ prajāpatiḥ»); **Брахма** `brahmā` ×4, `brahmāṇaṃ` ×1 | **Праджапати** `prajāpatiḥ` ×3, `prajāpati` ×2, `prajāpateḥ` ×1 (`Utt. 2.4a` «prajāpatisutaḥ»); **Брахма** `brahmā` ×4, `brahmāṇaṃ` ×1 |
| 1 · родоначальник | **Пуластья** `pulastyasya`, `pulastyo` — «pulastyo nāma tasyāsīn mānaso dayitaḥ sutaḥ» (`3.258.12a`) | **Пуластья** `pulastya` ×2, `pulastyasya` ×2, `pulastyam`, `pulastyo`; **пауластья** `paulastya`, `paulastyaṃ`, `paulastyā` — «ubhayor vaṃśakartāraṃ paulastya iti viśrutam» (`Utt. 2.26c`) |
| 2 · сыновья Пуластьи | **двое**: Вайшравана — «tasya vaiśravaṇo nāma gavi putro 'bhavat prabhuḥ» (`3.258.12b`); Вишравас `viśravā` ×2 — «sa jajñe viśravā nāma tasyātmārdhena vai dvijaḥ» (`3.258.14a`) | **один**: Вишравас `viśravā` ×6, `viśravasaṃ` ×2, `viśravas`, `viśravase`, `viśravaso` — «atha putraḥ pulastyasya viśravā munipuṃgavaḥ» (`Utt. 3.1a`); мать — дочь **Тринабинду** `tṛṇabindu`, `tṛṇabinduḥ`, `tṛṇabindoḥ`, `tṛṇabindur` |
| 3 · сын Вишраваса, владыка Ланки | **Вайшравана / Кубера** `vaiśravaṇasya` ×2, `vaiśravaṇo` ×2, `vaiśravaṇaṃ`, `vaiśravaṇam`, `kuberas` — сын Пуластьи, не Вишраваса; ему — **Налакубара** `nalakūbaram` (`3.258.16a`) | **Вайшравана** `vaiśravaṇaḥ` ×2, `vaiśravaṇaṃ` ×2, `vaiśravaṇa`, `vaiśravaṇo` — сын Вишраваса от **Деваварнини** `devavarṇinīm` (дочь **Бхарадваджи** `bharadvāja`, `bharadvājo`): «tasmād vaiśravaṇo nāma» (`Utt. 3.7b`) |
| 3 · сыновья и дочь Вишраваса | матери — три ракшаси-прислужницы Пуластья: «rākṣasīḥ pradadau tisraḥ pitur vai paricārikāḥ» (`3.259.3b`); **Пушпотката** `puṣpotkaṭā`, `puṣpotkaṭāyāṃ` → **Кумбхакарна** `kumbhakarṇo` ×2, `kumbhakarṇa`, `kumbhakarṇam` и **Равана / Дашагрива** (`3.259.7a`–`3.259.7b`); **Малини** `mālinī` ×2 → **Вибхишана** `vibhīṣaṇam` ×2, `vibhīṣaṇas` ×2, `vibhīṣaṇa`, `vibhīṣaṇaḥ` (`3.259.8a`); **Рака** `rākā`, `rākāyāṃ` → **Кхара** `kharaḥ` ×2, `kharo` и **Шурпанакха** `śūrpaṇakhā` ×3 (`3.259.8b`); Дашагрива — старший (`3.259.10a`) | мать — **Кайкаши** `kaikasī` ×3, `kaikasyāḥ`, `kaikasīṃ`: **Равана / Дашагрива** «daśagrīvo bhaviṣyati» (`Utt. 9.25b`), **Кумбхакарна** `kumbhakarṇaḥ`, `kumbhakarṇo`, `kumbhakarṇāt` (`Utt. 9.26a`), **Шурпанакха** `śūrpaṇakhā` (`Utt. 9.27a`), **Вибхишана** «kaikasyāḥ paścimaḥ sutaḥ» (`Utt. 9.27b`); Вайшравана — брат: «putra vaiśravaṇaṃ paśya bhrātaraṃ» (`Utt. 9.33a`) |
| то же имя, другая роль | **Пушпотката** и **Рака** — ракшаси, матери сыновей Вишраваса; Малини — ракшаси | **Пушпотката** `puṣpotkaṭā` и **Рака** `rākā` — дочери Сумали вместе с Кайкаши: «rākā puṣpotkaṭā caiva kaikasī ca» (`Utt. 5.36b`), «ity ete sumāleḥ prasavāḥ» (`Utt. 5.36c`); Малини — нет |
| вторая линия (только Uttarakāṇḍa) | — | «pulastyavaṃśād udbhūtā rākṣasā iti naḥ śrutam» и «idānīm anyataś cāpi saṃbhavaḥ» (`Utt. 4.4a`–`Utt. 4.4b`): **Хети** `hetī` ×2, `heti`, `hetir`, `hetiḥ` и **Прахети** `prahetiḥ`, `prahetir` (`Utt. 4.14a`); Хети + **Бхая** `bhayāṃ` → **Видьюткеша** `vidyutkeśo` ×2, `vidyutkeśād` ×2, `vidyutkeśa`, `vidyutkeśāya` (`Utt. 4.18a`); + **Сандхья** `saṃdhyā` ×2, `saṃdhyayā`, `saṃdhyāyāḥ` → **Сукеша** `sukeśa` ×8, `sukeśaṃ` ×3, `sukeśasya`, `sukeśaḥ`, `sukeśāya` (`Utt. 4.22a`); Сукеша + **Девавати** `devavatī` ×2, `devavatyāṃ` → **Мальяван** (леммы `mālyavant`, `mālyavanta`), **Сумали** (леммы `sumālin`, `sumāli`), **Мали** (лемма `mālin`) (`Utt. 5.5c`, `Utt. 5.7a`); Сумали + **Кетумати** `ketumatī`, `ketumatyāṃ` → потомство (`Utt. 5.33b`–`Utt. 5.34a`), в нём Кайкаши |

Число токенов имени в отрывке — `passages.<отрывок>.names.<IAST>.tokens`; исключённые
токены — `…names.<IAST>.excluded` и `…excluded` с причиной.

## Что видно из материала (наблюдения корпуса, не интерпретация)

1. **Сдвиг поколения.** В Rāmopākhyāna Вайшравана и Вишравас — два сына Пуластья
   (`3.258.12b`, `3.258.14a`), и Равана с братьями и сестрой — внуки Пуластья через
   Вишраваса. В Uttarakāṇḍa Вишравас — единственный сын Пуластья (`Utt. 3.1a`), и Вайшравана
   с Раваной — братья, оба сыновья Вишраваса от разных матерей (`Utt. 3.7b`, `Utt. 9.25b`,
   `Utt. 9.33a`): Равана — правнук Пуластья.
2. **Матери.** Rāmopākhyāna: три ракшаси-прислужницы Пуластья, по одной на пару детей
   (`3.259.3b`–`3.259.8b`). Uttarakāṇḍa: одна мать, Кайкаши; Пушпотката и Рака названы
   там её сёстрами, дочерьми Сумали (`Utt. 5.36b`–`Utt. 5.36c`); Малини в отрывке нет.
3. **Кхара.** В Rāmopākhyāna он рождён вместе с Шурпанакхой (`3.259.8b`); в Uttarakāṇḍa 2–9
   имени нет.
4. **Налакубара.** Сын Вайшраваны в Rāmopākhyāna (`3.258.16a`); в Uttarakāṇḍa 2–9 его нет.
5. **Вторая линия.** Uttarakāṇḍa сам заявляет два источника ракшасов (`Utt. 4.4a`–`Utt. 4.4b`)
   и ведёт линию Хети → Видьюткеша → Сукеша → три сына → Сумали → Кайкаши; в Rāmopākhyāna
   этой линии нет. Линии сходятся на Кайкаши и Вишраваса (`Utt. 9.8b`).
6. **Плотность слова.** 129.2 против 166.4 на 10 000 токенов — при том, что в
   Rāmopākhyāna слово почти целиком сидит в родословной (9 из 10 в главе 259), а в
   Uttarakāṇḍa — в саргах о сотворении и войне (4–8), не в родословной.

## Факты разметки DCS, которые влияют на чтение

- **Компаунды разрезаны на подтокены.** `rākṣaseśvaraḥ` = `rākṣasa` (Case=Cpd) + `īśvara`,
  у каждого своя лемма; поэтому класс compound по методу H8579 равен нулю, а `cpd_member`
  показывает первый член: 6 в Rāmopākhyāna, 25 в rakṣovaṃśa.
- **Имя Мали (Mālī) лемматизировано как `mālin`** (15 токенов в Utt. 5); Мальяван и Сумали
  — под двумя леммами каждый (`mālyavant` / `mālyavanta`, `sumālin` / `sumāli`); обе
  приведены в списке имён.
- **Лемма `khara` в Uttarakāṇḍa 2–9 — нарицательное** (`kharair` «ослами», `kharanisvanāḥ`
  «с резким звуком»): 2 токена исключены с причиной.
- **Лемма `brahman` смешивает бога и не-имена**: взяты только формы на `brahmā`
  (`brahmā`, `brahmāṇaṃ`); `brahma` и `brahman` («священное слово», «о брахман») — 8 токенов
  в `excluded` (7 в rakṣovaṃśa, 1 в Rāmopākhyāna).
- **Имя Grāmaṇī не дошло до строк токенов.** В `Utt. 5.1b` `# text` содержит
  «grāmaṇīr nāma gandharvo…», а токены начинаются с `nāma`; отец Девавати в слой по токенам
  не попадает.

## Квитанция L2

Sutherland Goldman, «Of Daddies and Demons…», Brill 2016 (D8 sec-02; скелет A74 § 5, строка
L2) — статус **оставлен `search-retrieval`**: исполнитель не открывал текст источника, ни одна
цитата не сверена; выводы статьи здесь не пересказываются и не используются. Поднятие
квитанции до сверки по источнику — отдельный шаг владельца.

**29-11-2026 — поднята до `fetch`.** М. Гасунс передал PDF сборника (Argument and Design,
ред. Vishwa Adluri и Joydeep Bagchee, Brill); глава прочитана целиком, выходные данные
сверены с колонкулума и совпали с D8 sec-02. Конспект по страницам и сверка утверждений
главы с таблицами этого слоя —
[квитанция](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/research/A74_L2_SUTHERLAND_GOLDMAN_2016_RECEIPT.md).
JSON слоя от этого не меняется: интерпретация статьи в него не входит.

## Как воспроизвести

```sh
cd "$(git -C ~/Documents/GitHub/dcs-conllu rev-parse --show-toplevel)" && git rev-parse HEAD   # f6ec30f2fc0340189a39be8f47a792988f9f4784
cd data/analysis
python3 a74_a1_ramopakhyana_rakshavamsha.py --selftest          # отрицательный тест пина + запись локуса
python3 a74_a1_ramopakhyana_rakshavamsha.py && shasum -a 256 a74_a1_ramopakhyana_rakshavamsha.json
python3 a74_a1_ramopakhyana_rakshavamsha.py && shasum -a 256 a74_a1_ramopakhyana_rakshavamsha.json   # тот же sha256
python3 a74_a1_ramopakhyana_rakshavamsha.check_readme.py       # 0 расхождений
python3 scripts/validate.py                                      # PASS (из корня репозитория)
```

Отрицательный тест пина без selftest — на самодостаточном репозитории с одним коммитом:

```sh
d=$(mktemp -d) && git -C "$d" init -q && echo one > "$d/README" && git -C "$d" add -A \
  && git -C "$d" -c user.name=t -c user.email=t@t.invalid commit -q -m one
python3 a74_a1_ramopakhyana_rakshavamsha.py --corpus "$d"; echo "rc=$?"   # [H8691-FAIL] клон не на пине…; rc=3
```

## Числовой журнал

Каждое печатное число — с ключом JSON; сверяет `a74_a1_ramopakhyana_rakshavamsha.check_readme.py`.

| № | Число | Ключ JSON | Что |
|---|---|---|---|
| 1 | 482e39bdd48d35edb181b6b0febd7c575fe39c61390a326cc2fb751bcac22bef | `sha256` | sha256 JSON |
| 2 | 10 | `corpus.files_read` | файлов-глав прочитано |
| 3 | 35 | `statements.count` | опорных высказываний |
| 4 | 47 | `len(crosscheck)` | сверок сумм, все истинны |
| 5 | 774 | `passages.Rāmopākhyāna.counters.tokens` | токенов, Rāmopākhyāna |
| 6 | 123 | `passages.Rāmopākhyāna.counters.sentences` | предложений, Rāmopākhyāna |
| 7 | 10 | `passages.Rāmopākhyāna.counters.form_family` | семейство по начертанию |
| 8 | 10 | `passages.Rāmopākhyāna.counters.simple` | по лемме: simple |
| 9 | 9 | `passages.Rāmopākhyāna.counters.simple_noun` | из них сущ. |
| 10 | 1 | `passages.Rāmopākhyāna.counters.simple_fem` | из них жен. р. |
| 11 | 0 | `passages.Rāmopākhyāna.counters.simple_adj` | из них прил. |
| 12 | 0 | `passages.Rāmopākhyāna.counters.compound` | compound |
| 13 | 6 | `passages.Rāmopākhyāna.counters.cpd_member` | первый член компаунда |
| 14 | 3 | `passages.Rāmopākhyāna.counters.old_rakshas_lemma` | старая лемма `rakṣas` |
| 15 | 129.2 | `passages.Rāmopākhyāna.density.form_family_per10k` | на 10 000 токенов |
| 16 | 9 | `passages.Rāmopākhyāna.by_lemma.rākṣasa` | лемма `rākṣasa` |
| 17 | 1 | `passages.Rāmopākhyāna.by_lemma.rākṣasī` | лемма `rākṣasī` |
| 18 | 6 | `passages.Rāmopākhyāna.by_form.rākṣasa` | форма `rākṣasa` |
| 19 | 1 | `passages.Rāmopākhyāna.by_chapter.MBh, 3, 258.form_family` | глава 258 |
| 20 | 9 | `passages.Rāmopākhyāna.by_chapter.MBh, 3, 259.form_family` | глава 259 |
| 21 | 13 | `len(passages.Rāmopākhyāna.kinship)` | предложений с именем и словом родства |
| 22 | 1 | `len(passages.Rāmopākhyāna.excluded)` | исключённые токены имён |
| 23 | 4327 | `passages.rakṣovaṃśa.counters.tokens` | токенов, rakṣovaṃśa |
| 24 | 613 | `passages.rakṣovaṃśa.counters.sentences` | предложений, rakṣovaṃśa |
| 25 | 72 | `passages.rakṣovaṃśa.counters.form_family` | семейство по начертанию |
| 26 | 72 | `passages.rakṣovaṃśa.counters.simple` | по лемме: simple |
| 27 | 67 | `passages.rakṣovaṃśa.counters.simple_noun` | из них сущ. |
| 28 | 3 | `passages.rakṣovaṃśa.counters.simple_fem` | из них жен. р. |
| 29 | 2 | `passages.rakṣovaṃśa.counters.simple_adj` | из них прил. |
| 30 | 0 | `passages.rakṣovaṃśa.counters.compound` | compound |
| 31 | 25 | `passages.rakṣovaṃśa.counters.cpd_member` | первый член компаунда |
| 32 | 10 | `passages.rakṣovaṃśa.counters.old_rakshas_lemma` | старая лемма `rakṣas` |
| 33 | 14 | `passages.rakṣovaṃśa.counters.form_anusvara` | форм с анусварой |
| 34 | 166.4 | `passages.rakṣovaṃśa.density.form_family_per10k` | на 10 000 токенов |
| 35 | 69 | `passages.rakṣovaṃśa.by_lemma.rākṣasa` | лемма `rākṣasa` |
| 36 | 3 | `passages.rakṣovaṃśa.by_lemma.rākṣasī` | лемма `rākṣasī` |
| 37 | 14 | `len(passages.rakṣovaṃśa.by_form)` | разных форм семейства |
| 38 | 25 | `passages.rakṣovaṃśa.by_form.rākṣasa` | форма `rākṣasa` |
| 39 | 3 | `passages.rakṣovaṃśa.by_chapter.Rām, Utt, 9.form_family` | сарга 9 |
| 40 | 38 | `len(passages.rakṣovaṃśa.kinship)` | предложений с именем и словом родства |
| 41 | 9 | `len(passages.rakṣovaṃśa.excluded)` | исключённые токены имён |
| 42 | 2 | `passages.Rāmopākhyāna.names.Viśravas.tokens` | Вишравас, Rāmopākhyāna |
| 43 | 11 | `passages.rakṣovaṃśa.names.Viśravas.tokens` | Вишравас, rakṣovaṃśa |
| 44 | 7 | `passages.Rāmopākhyāna.names.Vaiśravaṇa / Kubera.tokens` | Вайшравана / Кубера, Rāmopākhyāna |
| 45 | 6 | `passages.rakṣovaṃśa.names.Vaiśravaṇa / Kubera.tokens` | Вайшравана / Кубера, rakṣovaṃśa |
| 46 | 16 | `passages.Rāmopākhyāna.names.Rāvaṇa / Daśagrīva.tokens` | Равана / Дашагрива, Rāmopākhyāna |
| 47 | 10 | `passages.rakṣovaṃśa.names.Rāvaṇa / Daśagrīva.tokens` | Равана / Дашагрива, rakṣovaṃśa |
| 48 | 5 | `passages.rakṣovaṃśa.names.Kaikasī.tokens` | Кайкаши, rakṣovaṃśa |
| 49 | 0 | `passages.Rāmopākhyāna.names.Kaikasī.tokens` | Кайкаши, Rāmopākhyāna (нет) |
| 50 | 2 | `passages.Rāmopākhyāna.names.Puṣpotkaṭā.tokens` | Пушпотката, Rāmopākhyāna |
| 51 | 1 | `passages.rakṣovaṃśa.names.Puṣpotkaṭā.tokens` | Пушпотката, rakṣovaṃśa |
| 52 | 0 | `passages.rakṣovaṃśa.names.Mālinī.tokens` | Малини, rakṣovaṃśa (нет) |
| 53 | 3 | `passages.Rāmopākhyāna.names.Khara.tokens` | Кхара, Rāmopākhyāna |
| 54 | 0 | `passages.rakṣovaṃśa.names.Khara.tokens` | Кхара, rakṣovaṃśa (нет) |
| 55 | 1 | `passages.Rāmopākhyāna.names.Nalakūbara.tokens` | Налакубара, Rāmopākhyāna |
| 56 | 0 | `passages.rakṣovaṃśa.names.Nalakūbara.tokens` | Налакубара, rakṣovaṃśa (нет) |
| 57 | 15 | `passages.rakṣovaṃśa.names.Mālī.tokens` | Мали (лемма `mālin`), rakṣovaṃśa |
| 58 | 2 | `passages.rakṣovaṃśa.names.Khara.excluded` | `khara` — не имя, rakṣovaṃśa |
| 59 | 7 | `passages.rakṣovaṃśa.names.Brahmā.excluded` | `brahman` — не бог, rakṣovaṃśa |
| 60 | 1 | `passages.Rāmopākhyāna.names.Brahmā.excluded` | `brahman` — не бог, Rāmopākhyāna |
| 61 | 30 | `len(passages.Rāmopākhyāna.names)` | имён в списке NAMES |

## Опорные высказывания

Локус каждого высказывания найден скриптом в корпусе (`statements.found`); сверяется тем же
`check_readme.py`.

| Ключ | Локус | Текст корпуса (`# text`) |
|---|---|---|
| `mbh_pulastya_son_of_prajapati` | `3.258.12a` | pulastyo nāma tasyāsīn mānaso dayitaḥ sutaḥ |
| `mbh_vaiśravaṇa_born_of_cow` | `3.258.12b` | tasya vaiśravaṇo nāma gavi putro 'bhavat prabhuḥ |
| `mbh_viśravā_from_half_body` | `3.258.14a` | sa jajñe viśravā nāma tasyātmārdhena vai dvijaḥ |
| `mbh_three_attendants` | `3.259.3b` | rākṣasīḥ pradadau tisraḥ pitur vai paricārikāḥ |
| `mbh_three_named` | `3.259.5a` | puṣpotkaṭā ca rākā ca mālinī ca viśāṃ pate |
| `mbh_two_sons_of_puṣpotkaṭā` | `3.259.7a` | puṣpotkaṭāyāṃ jajñāte dvau putrau rākṣaseśvarau |
| `mbh_kumbhakarṇa_daśagrīva` | `3.259.7b` | kumbhakarṇadaśagrīvau balenāpratimau bhuvi |
| `mbh_vibhīṣaṇa_son_of_mālinī` | `3.259.8a` | mālinī janayāmāsa putram ekaṃ vibhīṣaṇam |
| `mbh_khara_śūrpaṇakhā_twins_of_rākā` | `3.259.8b` | rākāyāṃ mithunaṃ jajñe kharaḥ śūrpaṇakhā tathā |
| `mbh_daśagrīva_eldest` | `3.259.10a` | daśagrīvastu sarveṣāṃ jyeṣṭho rākṣasapuṃgavaḥ |
| `mbh_nalakūbara` | `3.258.16a` | īśānena tathā sakhyaṃ putraṃ ca nalakūbaram |
| `utt_genealogy_announced` | `Utt. 2.3a` | ahaṃ te rāvaṇasyedaṃ kulaṃ janma ca rāghava |
| `utt_pulastya_son_of_prajāpati` | `Utt. 2.4a` | purā kṛtayuge rāma prajāpatisutaḥ prabhuḥ |
| `utt_viśravas_founder_of_both_lines` | `Utt. 2.26c` | ubhayor vaṃśakartāraṃ paulastya iti viśrutam |
| `utt_viśravas_son_of_pulastya` | `Utt. 3.1a` | atha putraḥ pulastyasya viśravā munipuṃgavaḥ |
| `utt_devavarṇinī_given` | `Utt. 3.3b` | dadau viśravase bhāryāṃ svāṃ sutāṃ devavarṇinīm |
| `utt_vaiśravaṇa_named` | `Utt. 3.7b` | tasmād vaiśravaṇo nāma bhaviṣyatyeṣa viśrutaḥ |
| `utt_two_origins` | `Utt. 4.4a` | pulastyavaṃśād udbhūtā rākṣasā iti naḥ śrutam |
| `utt_second_origin_announced` | `Utt. 4.4b` | idānīm anyataścāpi saṃbhavaḥ kīrtitastvayā |
| `utt_heti_praheti_brothers` | `Utt. 4.14a` | tatra hetiḥ prahetiśca bhrātarau rākṣasarṣabhau |
| `utt_vidyutkeśa_son_of_heti` | `Utt. 4.18a` | vidyutkeśo hetiputraḥ pradīptāgnisamaprabhaḥ |
| `utt_sukeśa_born_of_saṃdhyā` | `Utt. 4.22a` | saṃdhyāyāstanayāṃ labdhvā vidyutkeśo niśācaraḥ |
| `utt_three_sons_of_sukeśa` | `Utt. 5.5c` | mālyavantaṃ sumāliṃ ca māliṃ ca balināṃ varam |
| `utt_three_sons_restated` | `Utt. 5.7a` | trayaḥ sukeśasya sutāstretāgnisamavarcasaḥ |
| `utt_sumālī_wife_ketumatī` | `Utt. 5.33b` | nāmnā ketumatī nāma prāṇebhyo 'pi garīyasī |
| `utt_sumālī_father` | `Utt. 5.34a` | sumālī janayāmāsa yad apatyaṃ niśācaraḥ |
| `utt_rākā_puṣpotkaṭā_kaikasī` | `Utt. 5.36b` | rākā puṣpotkaṭā caiva kaikasī ca śucismitā |
| `utt_sumāleḥ_prasavāḥ` | `Utt. 5.36c` | kumbhīnasī ca ityete sumāleḥ prasavāḥ smṛtāḥ |
| `utt_kaikasī_sent_to_viśravas` | `Utt. 9.8b` | gaccha viśravasaṃ putri paulastyaṃ varaya svayam |
| `utt_daśagrīva_born` | `Utt. 9.25b` | daśaśīrṣaḥ prasūto 'yaṃ daśagrīvo bhaviṣyati |
| `utt_kumbhakarṇa_born` | `Utt. 9.26a` | tasya tvanantaraṃ jātaḥ kumbhakarṇo mahābalaḥ |
| `utt_śūrpaṇakhā_born` | `Utt. 9.27a` | tataḥ śūrpaṇakhā nāma saṃjajñe vikṛtānanā |
| `utt_vibhīṣaṇa_last_son` | `Utt. 9.27b` | vibhīṣaṇaśca dharmātmā kaikasyāḥ paścimaḥ sutaḥ |
| `utt_vaiśravaṇa_brother` | `Utt. 9.33a` | putra vaiśravaṇaṃ paśya bhrātaraṃ tejasā vṛtam |
| `utt_grāmaṇī_text_line` | `Utt. 5.1b` | grāmaṇīr nāma gandharvo viśvāvasusamaprabhaḥ |

## Провенанс

- 29-11-2026: слой исполнен (GLM 5.4, ZCode; H8691). Клон `dcs-conllu` на Air отсутствовал
  и восстановлен с `gasyoun/dcs-conllu` (`main` = пин). Драфт M02, его метадок и скелет A74,
  кроме строки слоя D14, строки пробела A1 и этой записи провенанса, не тронуты.

_к.ф.н. М.Ю. Гасунс_
