_Created: 13-06-2026 · Last updated: 14-12-2026_

# Changelog

All notable changes to CommentaryStrategies are documented here.

Versioning follows [Semantic Versioning](https://semver.org): MINOR for new
additive layers/features, PATCH for fixes, MAJOR reserved for breaking schema
changes. Each released version is git-tagged (`vX.Y.Z`) with a matching
[GitHub release](https://github.com/gasyoun/CommentaryStrategies/releases).
Work not yet on `main` stays under **[Unreleased]**.

## [Unreleased]
<!-- entries land in changelog_queue/ -- appended via tools/changelog_queue_consume.py, consumed by cut_release.py at release-cut (H3355); direct bullets here are hook-blocked -->

## [1.28.11] - 2026-12-14

_Created: 12-12-2026 · Last updated: 12-12-2026_
### Build
- **[scripts/validate.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/validate.py)**,
  **[tests/test_claude_md_invariants.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/tests/test_claude_md_invariants.py)**
  (opt: read less): BOM check читает 3 байта вместо файла целиком
  (31.6 с → ~1 с в составе сьюта; файл invariants 53.7 с → 8.2 с);
  `validate.py` собирает список файлов через `git ls-files`, читает каждый
  файл один раз (HTML-структура переиспользует тот же текст) и считает
  номера строк бисекцией по офсетам переносов (32.5 с → 20.1 с на чистом
  дереве; на грязном parity-входе старая версия 119.5 с против 18.2 с
  новой). Поведение сохранено: те же правила, тот же формат вывода и
  exit-коды; parity старой/новой версий на грязном входе — байт-в-байт
  по строкам ошибок. Нюанс: паттерны оставлены отдельными проходами —
  комбинированный regex терял перекрывающееся совпадение (паттерн 4
  содержит текст паттерна 1). `.pytest_cache` добавлен в skip_dirs:
  pytest-артефакт с собственным `.gitignore`, старый обход его проверял,
  `git ls-files` — нет.
## [1.28.9] - 2026-11-29

_Created: 29-11-2026 · Last updated: 29-11-2026_
### Docs
- **articles/intro_article_lp5_draft.meta.md**,
  **[data/analysis/a74_c_branch_n1_n4.README.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/a74_c_branch_n1_n4.README.md)**,
  `.ai_state.md` (H8716, поправка по второму прогону верификатора): число сверок
  `a74_c_branch_n1_n4.check_draft.py` в описаниях — 34 (было 33: тридцать четвёртая
  добавлена в 1.28.8, описания за ней не последовали).
Executor: GLM 5.4 (account:zai-individual-coding-plan/GLM-5.4), ZCode. Handoff: H8716.
## [1.28.8] - 2026-11-29

_Created: 29-11-2026 · Last updated: 29-11-2026_
### Docs
- **[articles/intro_article_lp5_draft.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/intro_article_lp5_draft.md)**
  (H8716, поправка по верификатору): в §1.4.2a числа боевых книг «Махабхараты»
  привязаны к названиям в порядке имён — «Bhīṣma и Droṇa — вместе 282 (119 и 163)»;
  было «(163 и 119)» (дефект стейдж-файла H8579, перенесённый дословно).
- **articles/intro_article_lp5_draft.meta.md**: строка журнала переписи — порядок
  чисел и ключей исправлен, пометка о поправке.
### Data
- **[data/analysis/a74_c_branch_n1_n4.check_draft.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/a74_c_branch_n1_n4.check_draft.py)**:
  новая сверка — числа в скобках читаются вместе с названиями книг и сверяются
  с JSON по имени книги (34 сверки; прежний порядок отклоняется).
Executor: GLM 5.4 (account:zai-individual-coding-plan/GLM-5.4), ZCode. Handoff: H8716.
## [1.28.7] - 2026-11-29

_Created: 29-11-2026 · Last updated: 29-11-2026_
### Docs
- **[articles/intro_article_lp5_draft.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/intro_article_lp5_draft.md)**
  (H8716; руление М.Г. 29-11-2026 «Врезать в драфт сейчас»): в §1.4.2 новый
  подраздел 1.4.2a «Слово rākṣasa- за пределами «Рамаяны»: перепись по корпусу» —
  в конце §1.4.2, после микрораздела «Юддха-срез» (таблицы 4–5); таблицы каталога стражей в
  §1.4.4 сдвинуты на 6–7 (две подписи и одна отсылка) — номера идут по порядку
  появления. Текст перенесён
  из стейдж-файла переписи (H8579) дословно; стейдж-файл удалён.
- **articles/intro_article_lp5_draft.meta.md**: регистрация подраздела 1.4.2a,
  строки числового журнала переписи, один открытый пункт для автора (ракшасы в
  боевых книгах «Махабхараты»), список «Проверить при печати»; пункт о женском
  роде таблицы 1 закрыт рулением М.Г. 29-11-2026; ревью-поверхность — без
  стейдж-файлов.
- **articles/intro_article_lp5_addon_census_staged.md** — удалён (текст в драфте).
- **data/analysis/a74_a_registers.check_draft.py**: подписи и отсылка таблиц
  каталога — 6 и 7.
- **CHANGELOG.md**: ссылка записи 1.28.4 на удалённый стейдж-файл переприкреплена
  к коммиту релиза; текст записи не менялся.
### Data
- **[data/analysis/a74_c_branch_n1_n4.check_draft.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/a74_c_branch_n1_n4.check_draft.py)**:
  сверяет числа и таблицы подраздела 1.4.2a с ключами JSON слоя H8579 — 33 сверки,
  ничего не пишет.
Executor: GLM 5.4 (account:zai-individual-coding-plan/GLM-5.4), ZCode. Handoff: H8716.
## [1.28.6] - 2026-11-28

_Created: 28-11-2026 · Last updated: 28-11-2026_
### Docs
- **[articles/intro_article_lp5_draft.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/intro_article_lp5_draft.md)**
  (H8698; руление М.Г. 28-11-2026 «Врезать в драфт сейчас»): в §1.4.2 и §1.4.4 два новых
  микрораздела — «Юддха-срез: слово внутри книги войны» и «Каталог стражей Ашока-рощи»
  (таблицы 3–5); первое предложение §1.4.5 сужено до класса «подобный ракшасу» с оговоркой
  о титулах. Текст перенесён из второго стейдж-файла (H8690), стейдж-файл удалён.
- **articles/intro_article_lp5_draft.meta.md**: регистрация доборов в драфте, шесть строк
  числового журнала, четыре открытых пункта для автора; ревью-поверхность стейдж-блока —
  снова один стейдж-файл (переписи).
- **articles/A74_rakshasa_article_skeleton.md**: пробел A1 — проза доборов в драфте.
### Data
- **[data/analysis/a74_a_registers.check_draft.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/a74_a_registers.check_draft.py)**
  (переименован из `check_staged.py`): сверяет числа и таблицы микроразделов драфта и
  предложение §1.4.5 с ключами JSON слоёв H8641 и H8579 — 44 сверки, ничего не пишет.
Executor: GLM 5.4 (account:zai-individual-coding-plan/GLM-5.4), ZCode. Handoff: H8698.
## [1.28.5] - 2026-11-28
_Created: 28-11-2026 · Last updated: 28-11-2026_
### Docs
- **[reports/research/RAKSHASA_HYPERRESEARCH_M02_2026-11-20_receipts.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/research/RAKSHASA_HYPERRESEARCH_M02_2026-11-20_receipts.md)**
  уточнение после релиза 1.28.4 (H8640): в разделе D сказано правило подсчёта классов
  квитанций — класс позиции читается по метке в начале квитанции до пробела или косой
  черты, поэтому ved-08 (`print-only/database`) идёт в print-only, как и в подсчёте 20-11.
  Текст строки итога не менялся.
Executor: GLM 5.4 (account:zai-individual-coding-plan/GLM-5.4), ZCode. Handoff: H8640.
_Created: 28-11-2026 · Last updated: 28-11-2026_
### Docs
- **[articles/intro_article_lp5_addon_guards_yuddha_staged.md](https://github.com/gasyoun/CommentaryStrategies/blob/7c1828da88429856733f45b7782391d96fb7a21f/articles/intro_article_lp5_addon_guards_yuddha_staged.md)**
  (новый, H8690): второй стейдж-файл доборов §1 статьи M02 — «юддха-срез» (микрораздел
  к §1.4.2) и «каталог стражей Ашока-рощи» (микрораздел к §1.4.4): таблицы 5–7, блок
  «Для автора» с готовой правкой §1.4.5, числовой журнал, открытые места. В драфт входит
  только после вердиктов ревью; драфт не менялся.
- **articles/intro_article_lp5_draft.meta.md**: строка регистрации стейдж-блока; в ревью-поверхности
  стейдж-блока — два стейдж-файла, таблицы 3–7.
- **articles/A74_rakshasa_article_skeleton.md**: слой H8641 внесён в инвентарь §4 (D13); пробел A1
  разделён — каталог закрыт, Rāmopākhyāna ↔ rakṣovaṃśa вынесен в H8691.
### Data
- **[data/analysis/a74_a_registers.check_staged.py](https://github.com/gasyoun/CommentaryStrategies/blob/7c1828da88429856733f45b7782391d96fb7a21f/data/analysis/a74_a_registers.check_staged.py)**
  (новый): сверка числового журнала стейдж-файла с ключами JSON слоёв H8641 и H8579 —
  43 сверки (числа текста и все клетки таблиц); ничего не пишет.
Executor: GLM 5.4 (account:zai-individual-coding-plan/GLM-5.4), ZCode. Handoff: H8690.
## [1.28.4] - 2026-11-28

- **H8579 (follow-up) — staged census add-on: table captions 3–4 and the review surface of the staged block**
  **Fixed**
  - **[articles/intro_article_lp5_addon_census_staged.md](https://github.com/gasyoun/CommentaryStrategies/blob/5cfa89d23e9529df19dc399cba10255a1e50c3d0/articles/intro_article_lp5_addon_census_staged.md)** —
    таблицы стейдж-подраздела 1.4.2a перенумерованы: «Таблица 2/3» → «Таблица 3/4».
    В драфте §1.4.2 уже есть таблицы 1–2, а стейдж-блок встаёт сразу после него;
    подпись старого номера сталкивалась с таблицей 2 драфта. Исправлены обе подписи,
    строка числового журнала и пометка об условной нумерации. Числа не менялись.
  **Docs**
  - **[articles/intro_article_lp5_draft.meta.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/intro_article_lp5_draft.meta.md)** —
    записано, где ревьюируется стейдж-блок: в том же нативном Google Doc, регулярным
    синком, а не вставкой в Doc. Генератор ревью-копии (Uprava,
    `papers/M02/make_review_tex.py`) добавляет стейдж-файл отмеченным приложением к
    review .tex после «Литературы»; Doc обновляется очередным carry с Mac-лейна.
    Руление М.Г. 27-11-2026 (вопрос о ревью-поверхности стейдж-блока).
  Executor: GLM 5.4 (account:zai-individual-coding-plan/GLM-5.4), ZCode. Follow-up to handoff H8579 (closed 27-11-2026).
- **H8640 — A74, угол B (рецепция): корректура пяти открытых позиций библиографии, бриф по первоисточникам B1 и план добора**
  **Fixed**
  - **[reports/research/RAKSHASA_HYPERRESEARCH_M02_2026-11-20_biblio.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/research/RAKSHASA_HYPERRESEARCH_M02_2026-11-20_biblio.json)** —
    пять позиций, оставленных открытыми 20-11-2026, сверены с источниками, открытыми
    27–28-11-2026; квитанции переписаны по факту обращения, прочие 42 записи не тронуты.
    - rec-09 (de Koning): ISBN 978-3-643-91504-7 — страница издателя LIT; серия
      Nijmegen Buddhist and Asian Studies, Band 9; URL ведёт на издателя.
    - rus-01: автор статьи «Ракшасы» в «Мифах народов мира» — **П. А. Гринцер**
      (подпись в конце статьи в тексте энциклопедии), а не В. Н. Топоров; приведены
      выходные 2-го издания (1988, т. 2, 719 с.). Страница печатного тома не сверена —
      остаётся открытой, цифры из поисковых сводок не внесены.
    - rus-05: ответственный редактор тома 2006 г. — **Т. Я. Елизаренкова** (было
      «ред. В. Закревская»); полный импринт и ISBN 5-86218-454-6; URL — каталог серии
      «Литературные памятники» (libex.ru отдаёт HTTP 500).
    - rus-08: вместо open-candidate — вступительная статья т. 1 («Ригведа» — великое
      начало индийской литературы и культуры, 1989, с. 426–543) и три тома серии с ISBN
      (каталог BnF, каталог серии).
    - ved-08 (Lubotsky): остаётся print-only — живой публичной страницы словаря нет
      (проверены прежние адреса, Brill, Tower of Babel).
    Типы квитанций (47 позиций): 36 search-retrieval · 5 fetch · 5 print-only ·
    1 open-candidate → 34 · 8 · 5 · 0.
  **Docs**
  - **[reports/research/RAKSHASA_HYPERRESEARCH_M02_2026-11-20_receipts.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/research/RAKSHASA_HYPERRESEARCH_M02_2026-11-20_receipts.md)** —
    раздел D: таблица «до → после», список несверенного и журнал проб за два дня.
  - **[reports/research/RAKSHASA_RECEPTION_BRIEF_B1_2026-11-28.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/research/RAKSHASA_RECEPTION_BRIEF_B1_2026-11-28.md)** (новый) —
    доказательный бриф по первоисточникам рецепции (Вималасури, Равишена, Камбан,
    «Махавамса», Тулсидас и Рамлила, Пиллаи 1928, Перияр): язык, издание, переводы,
    читает ли дом из первых рук; вилка B3 по языкам. Из семи источников из первых рук
    без решения М.Г. читаются четыре.
  - **[reports/research/RAKSHASA_RECEPTION_ADDON_OUTLINE_2026-11-28.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/research/RAKSHASA_RECEPTION_ADDON_OUTLINE_2026-11-28.md)** (новый) —
    предлагаемый план добора «рецепция глубже» к §1.4.8: девять станций, на чём стоит
    каждая и что можно писать уже сейчас; одна страница A4.
  Драфт M02 и его метадок не тронуты; проза добора не писалась (руление М.Г. 20-11-2026).
  Executor: GLM 5.4 (account:zai-individual-coding-plan/GLM-5.4), ZCode. Handoff: H8640.
- **H8641 — A74, угол A: три регистра — воспроизводимые активы для доборов §1 статьи M02**
  **Added**
  - **[data/analysis/a74_a_registers.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/a74_a_registers.py) / [.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/a74_a_registers.json) / [.README.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/a74_a_registers.README.md)** —
    материал угла A (три регистра: лес · город · ярлык) для доборов §1 вступительной
    статьи M02 («каталог стражей», «юддха-срез»), без прозы статьи. Один прогон на пине
    FORM-свипа `f6ec30f2…` — один JSON, байт-идентичный при повторе; клон не на пине —
    выход 3, числа не пишутся. Три актива: каталог 91 компаунда с rākṣasa- / rākṣasī-
    (группа · локус · стих · предложение; сумма равна `n1.compound_lemmas` H8579);
    обозначения ракшасов «Рамаяны» (49 компаундов DCS и 660 multiword-строк; 23 записи
    эпитетов книг I–II со словом «ракшас») и стражи Ашока-рощи (Сундара 22–27 вульгаты:
    79 вхождений по классам словоформ, 11 имён ракшаси; перепись воспроизведена по всем
    68 саргам канды); юддха-срез канда 6 DCS по 116 саргам. Для автора отмечено: женский
    род блока 31 — нижняя граница (с формами rākṣasyaḥ — 44, по канде 90 вместо 65);
    DCS режет титулы Rāvaṇa на части (rākṣasendra 146, rākṣasādhipa 84), поэтому «два
    эпитетных компаунда» §1.4.5 верно только для класса «подобный ракшасу». Драфт M02
    и его метадок не тронуты.
  - **[data/analysis/a74_a_registers.ADDON_MAP.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/a74_a_registers.ADDON_MAP.md)** —
    заметка «актив → добор»: какой актив куда встраивается в добор §1 и чего в нём нет.
  Executor: GLM 5.4 (account:zai-individual-coding-plan/GLM-5.4), ZCode. Handoff: H8641.
## [1.28.3] - 2026-11-27

- **H8579: A74, угол C — пересчёт rākṣasa- по леммам и частям речи по всему корпусу DCS на пине свипа (N1–N4; бакет свипа воспроизведён: 2 939), аудит смысла всех 541 внеэпического вхождения и стейдж-добавление к вступительной статье M02.** Новый воспроизводимый слой `data/analysis/a74_c_branch_n1_n4.py` / `.json` / `.tokens.tsv` / `.audit.tsv` / `.README.md`: в 46 архаических ведийских группах существительных `rākṣasa-` 0 против 939 старого стема `rakṣas-`; единственное доэпическое существо — Gopathabrāhmaṇa 2.2.5; два эпоса держат 81,2 % простого стема; в грихья-сутрах и дхарме форма — вид брака и класс обрядов, в раса-шастре — технические названия. Русский подраздел переписи — `articles/intro_article_lp5_addon_census_staged.md` (предлагаемый §1.4.2a; тезис — разделение существительного и прилагательного; «этноним» только как цитируемое чтение §1.4.1): в драфт входит только после вердиктов ревью (руление М.Г. 20-11-2026). Драфт M02 не тронут. Для автора отмечены два места: колонка женского рода в таблице 1 считается подстрокой (по лемме 144 против 101); в боевых книгах «Махабхараты» ракшасы — воюющий отряд со своим владыкой. **Ещё не сделано:** вердикт верификатора другого семейства (бесплатные места отказали — H8579 остаётся INCONCLUSIVE). Руления М.Г. 27-11-2026: одна статья (M02), три угла — три хендоффа (H8579 · H8640 · H8641). [PR #307](https://github.com/gasyoun/CommentaryStrategies/pull/307), merge `e5b81b0`. Executor: GLM 5.4 (`account:zai-individual-coding-plan/GLM-5.4`), ZCode. Handoff: H8579.
## [1.28.2] - 2026-11-23

- **H8497: ракшаса hyperresearch-преп-пак для добора §1 статьи M02 (пять осей, 47 позиций, каждый URL с живой пробой) + fix-юниты харнесса H4506.**
  **Преп-пак.** Полный hyperresearch-прогон по рулению М.Г. от 20-11-2026: иконография (подбор обзора для открытой лит. № 28 — рекомендована пара Brockington 2022, Cracow Indological Studies XXIV.2, + Gillet 2007, Arts Asiatiques 62, с именными объектами: храм Хазара Рама, Гулер-«Сита в ашока-роще», Cleveland), рецепция за пределами сносок [^32]–[^39] (Kamban: Shulman 1979/1987 + Luminos-OA; Шри-Ланка: весь кластер South Asia 42.4/2019 + de Koning 2018/2022 — подъём лит. № 38 диссертации до книги LIT Verlag; «Манас»: Lutgendorf 1991, полный текст открыт), общая вторичка сверх 41 позиции (Pollock «Rākṣasas and Others», Indologica Taurinensia XIII — главный якорь; Sutherland Goldman 2016 Rakṣovaṃśa; rakṣasa-видяха в Modern Intellectual History 2021), русская традиция сверх слоя досье (Топоров МНМ; Булич ЭСБЭ; Елисеева/Мелетинский 1990; Тёмкин-Эрман 1965; Гринцер-2006 — собственный перевод Балаканды в той же серии ЛП), ведийский слой глубже §1.4.1 (Keith; Нирукта/ШБ-этимологическая цепочка; AV-таксономия; девять бāла-грах Сушруты; Smith 2006 — √gṛh-класс «схватывателей»; Lubotsky/Turner, включая сингальское rakus как мост к ланкийской оси). Проза добора НЕ писалась — рулено «только после вердиктов ревью».
  **Дисциплина H6453.** Отчёт `reports/research/RAKSHASA_HYPERRESEARCH_M02_2026-11-20.md` + машиночитаемая библиография `_biblio.json` (47 записей, каждая с осью/relation/receipt) + лог проб `_receipts.md` (fetch-пробы якорей + поисковые извлечения + журнал 12 запросов) + рабочий след `H8497_harvest_scratch.md`. Метод честно зафиксирован: CLI на этой машине не установлен (H4506 остаётся верен) — прогон в дисциплине V8 родными инструментами.
  **Fix-юниты (claude-config PR #1016).** Портативный `$HPR` (31 замена жёстко прописанного Windows-пути в 9 агентах + определение в bootstrap роутера — мёртвые `$HPR search`/`$HPR lint` теперь разрешимы) и регистрация 18 шаговых скиллов в opencode-каталоге (машино-рендер инсталлятором самого CLI из колеса 0.13.3, через одноразовый venv без 90-пакетной установки; CATALOG 367→385; `.gitattributes` linguist-generated).
  Executor: GLM 5.3 (glm-5.3), OpenCode session. Handoff: H8497 (paired with H8498/H8499 prep units).
_к.ф.н. М.Ю. Гасунс_
- **H8554: A74 — скелет самостоятельной статьи о ракшасах (readiness 2/5) с вилкой угла; собран из материалов преп-пака M02.**
  **Что заленжено.** `articles/A74_rakshasa_article_skeleton.md`: анти-salami-граница с M02 §1.4 (не переиздаёт — цитирует); три ветки вилки — **C** перепись rākṣasa- по всему DCS (данные D1–D3, D6; пробелы N1–N9) · **B** история рецепции (D8–D9, D11; пробелы B1–B4) · **A** три регистра (совпадает с руленным углом M02 по вердикту №3 от 01-11-2026 — не рекомендуется как есть); инвентарь данных D1–D12 с полными blob-URL на пинах; стаб литературной матрицы L1–L27 со статусом проверки каждой позиции; план устойчивости для ветки C; строки площадок. Прозы нет — по условию readiness-2.
  **Что видно по зафиксированным данным (уровень FORM-подстроки, не для печати).** По свипу H8498 (270 групп DCS): во всех ведийских группах семейство rākṣasa- равно нулю, кроме rākṣasī ×2 в Айтарея-брахмане; 80 % вхождений семейства — в «Рамаяне» и «Махабхарате» (2 364 из 2 939); 183 из 215 rākṣasī — в трёх повествовательных текстах. Ограничения свипа зафиксированы как пробел N1: межморфемное попадание `kuberākṣasya` (Rasārṇava), компаунды вроде `brahmarākṣasa-` в бакете семейства, разнобой `rākṣasam` / `rākṣasaṃ`.
  **Открыто.** Угол выбирает М.Г. (GTD-строка `MG @DECIDE` в Uprava тем же проходом; рекомендация исполнителя — C, это не решение). До вердикта A74 остаётся на 2/5. Реестр: строка A74 в Uprava/ARTICLES.md, маркер следующего свободного ID поднят до A75.
  Executor: GLM 5.4 (`account:zai-individual-coding-plan/GLM-5.4`), ZCode. Handoff: H8554.
_к.ф.н. М.Ю. Гасунс_
## [1.28.1] - 2026-11-12

_Created: 09-09-2026 · Last updated: 09-09-2026_
# H4256 — release-envelope-v1 adopted for v1.28.0 (portfolio-wide adoption, OxAlpha)
### Added
- **[`data/manifest/envelopes/v1.28.0.envelope.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/manifest/envelopes/v1.28.0.envelope.json)** —
  this repo's first `release-envelope-v1` object per Uprava
  [docs/SPEC_RELEASE_ENVELOPE_V6_PORTFOLIO_2026.md](https://github.com/gasyoun/Uprava/blob/main/docs/SPEC_RELEASE_ENVELOPE_V6_PORTFOLIO_2026.md)
  (kosha `data-v0.5.0` pilot, H4239, is the reference implementation). Pins the six
  gold-sample annotation files (`data/{erman,grintser,kalyanov,leonov,syrkin,vassilkov}_markup_50.json`,
  300 annotations total) by sha256 at the `v1.28.0` tag commit
  (`0ce386f79fbbfceebe2e0e1bc05bd9359044260f`), with source/output digests, code revision,
  licence (Apache-2.0), and the review provenance of `scripts/validate.py` (6159 files, PASS)
  and `scripts/derive_urn.py --check` (300/300 resolved, PASS), both rerun at authoring time.
- **[`scripts/envelope_check.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/envelope_check.py)** —
  the rerun-side checker, adapted from kosha's stdlib-only reference implementation. Unlike
  kosha (which pins upstream sibling repos), every `source_pins` entry here resolves against
  this same repo — the gold sample is hand-authored in-house, not derived from another repo —
  so CHK-4 re-derives against `REPO` directly instead of a sibling-clone map. **11/11 PASS**
  on real bytes; a tampered-digest negative control correctly exits 1 (verified, not shipped).
### Deviation from the handoff's release_kind hint
H4256's mission line suggested `release_kind=paper/manuscript`. This repo's own
[`CITATION.cff`](https://github.com/gasyoun/CommentaryStrategies/blob/main/CITATION.cff) and
[`.zenodo.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/.zenodo.json) both
declare `type`/`upload_type: dataset` for the `v1.28.0` release, so the envelope's
`release_kind` is set to `data` instead — matching the artifact actually being pinned rather
than the generic hint.
### Honest gaps recorded in the envelope, not glossed over
- **`citation.concept_doi` / `version_doi`: `null`.** No Zenodo DOI has been minted yet —
  [README.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/README.md) already
  states the deposit is pending manual action by the repo owner
  ([docs/ZENODO_DEPOSIT.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ZENODO_DEPOSIT.md)).
- **`publication_state.state: "draft"`, not `"published"`.** `v1.28.0` is a public git tag with
  matching `CITATION.cff`/`.zenodo.json` version fields, but `gh release view v1.28.0` returns
  "release not found" — no GitHub Release object exists for it yet.
### Additive only
Canonical stores untouched — `data/*_markup_50.json` are pinned by digest, not modified. One
release envelope, one repo, no batch adoption (H4239's cross-repo-adoption fence).
_Dr. Mārcis Gasūns_
- **H4368 — test harness wave 2: the eight re-runnable curated-file writers pinned, the rebuild invariant moved before the first write, and the gate mirror stops queueing behind a stale run** (Opus 5 `claude-opus-5`, 08-09-2026). Wave 1 ([H4351](https://github.com/gasyoun/CommentaryStrategies/blob/main/CHANGELOG.md), v1.28.0) covered the ten destructive appliers; this wave covers the eight writers that regenerate curated files on every run — `sync_grintser_pass_book.py`, `sync_grintser_pass_book_s1.py`, `fix_ch11_lexical_anchors.py`, `lexical_judge_merge.py`, `h1685_merge_ledger.py`, `build_sarga_apparatus.py`, `build_book_apparatus.py`, `sundara_ch2_68_pipeline.py` — each with the same three cases (idempotence · non-shrink of the curated record count · malformed/truncated input refused with no partial write) on the wave-1 harness: real subprocess in a sandbox, fixtures under [`tests/fixtures/appliers/`](https://github.com/gasyoun/CommentaryStrategies/tree/main/tests/fixtures/appliers) as miniature copies of the live column shapes, no test touching live `data/`. The suite grows 55 → 113 tests / 19 modules; [`tests/test_coverage_manifest.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/tests/test_coverage_manifest.py) now proves all eighteen writers are actually invoked. Five curated floors added to [`tests/curated_floors.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/tests/curated_floors.py) (ch11 3 cards · ch11.qa_removed 7 · ch17 9 · ch25 6 · `sundara_ch1_commentary_to_add.json` 30 notes), all green in the `corpus` job. [`scripts/rebuild_crosstext.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/rebuild_crosstext.py): the `accepted_total == merged_total` invariant now runs BEFORE the book is written — a ledger disagreeing with the note count used to abort only after `data/sundara_commentary_to_add.json` had been overwritten; a new test feeds exactly that ledger and asserts the book stays byte-identical. Gate fix (FINDINGS §727): the `oxalpha-review` mirror job in [`.github/workflows/oxalpha-gate.yml`](https://github.com/gasyoun/CommentaryStrategies/blob/main/.github/workflows/oxalpha-gate.yml) gets its own `cancel-in-progress` concurrency group (belt-and-braces — the workflow-level group queues rather than starts the new run, so the script half is what actually fires), and [`scripts/oxalpha_gate.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/oxalpha_gate.py) `wait` gains `--sha` and exits **SUPERSEDED** once the PR head moves past the SHA it was triggered for, re-arming `pending` on that old SHA first so exiting 0 never leaves a green check no verdict earned — previously a second push left the old mirror polling a dead SHA for its full 35-minute budget while the new head's run sat queued behind it, so a passed PR stayed BLOCKED until a human ran `gh run cancel`.
_Created: 08-09-2026 · Last updated: 08-09-2026_
# H4370 — три дефекта порядка записи и тихой потери исправлены (волна 3)
Волна 2 ([H4368](https://github.com/gasyoun/CommentaryStrategies/blob/main/.ai_state.md))
эти три дефекта только зафиксировала характеризационными тестами; здесь они исправлены в самих
скриптах, так что пол CI перестал быть единственной защитой.
### Fixed
- **`scripts/fix_ch11_lexical_anchors.py` — порядок записи.** Скрипт писал `ch11.json`,
  `ch11.qa_removed.json` и обе целевые главы переякоривания ДО того, как открывал книжный
  агрегат: сломанная книга оставляла наполовину мигрированный лексический слой на диске.
  Теперь `main()` читает все входы и считает все выходы до первого `dump()`.
- **`scripts/sundara_ch2_68_pipeline.py` — тихая потеря ~866 заметок.** `load_jsonl()` глотал
  любую ошибку чтения корпуса и лишь предупреждал в stderr, поэтому прогон без соседнего
  корпуса завершался кодом 0 и переписывал агрегат слоем гл. 1. Нечитаемый или пустой корпус —
  теперь громкий ненулевой отказ до любой записи.
- **`scripts/h1685_merge_ledger.py` — отсутствующий правиловый ярус.** Голый
  `FileNotFoundError` на живом прогоне заменён явным отказом, который называет производителя
  входа. Происхождение установлено: `ledger.json` и `packet_*.json` — намеренно gitignored
  выходы шага 3 (`scripts/h1685_adjudicate.py`), в живом `data/` их не было никогда
  (`git log --all --diff-filter=A` находит путь только как фикстуру H4368); сам правиловый
  ярус пережил слияние как 1 649 строк `tier == "rule"` внутри `ledger_final.json`.
### Tests
Ни один тест не удалён: каждый из трёх характеризационных заменён тестом НОВОЙ гарантии, и все
шесть новых тестов проверены как падающие против старых скриптов. Полный прогон — 118 тестов
зелены, `scripts/curated_floors_check.py` — 21 кураторский пол держится. Под живым `data/`
ничего не менялось.
### Open (решение человека, намеренно не тронуто)
`scripts/build_sarga_apparatus.py` глобит `data/lexical/ch*.json`, пропуская только
`.rejected`, поэтому пять живых `chNN.qa_removed.json` (ch11, ch20, ch22, ch23, ch27)
возвращают запаркованные карточки в бюллетень рецензента. Расширение пропуска до `.qa_removed`
изменит то, что видит рецензент, — это решение, а не молчаливая правка.
_Dr. Mārcis Gasūns_
_Created: 08-09-2026 · Last updated: 08-09-2026_
# H4371 — запаркованные карточки убраны из бюллетеня рецензента (решение MG 08-09-2026)
### Changed
- **`scripts/build_sarga_apparatus.py`** глобил `data/lexical/ch*.json`, пропуская только
  `.rejected`, поэтому пять живых `chNN.qa_removed.json` (ch11, ch20, ch22, ch23, ch27)
  возвращали **25** сознательно запаркованных карточек в бюллетень рецензента на каждой
  пересборке — чтобы он отклонял их вручную заново. Пропуск расширен до `.qa_removed`.
  Решение MG 08-09-2026: «перестать их подтягивать».
- Пересобраны затронутые `data/apparatus/sarga_{11,20,22,23,27}.{json,html}`, иначе правка
  генератора не была бы видна рецензенту.
**Ничего не удалено.** Карточки остаются в своих `chNN.qa_removed.json` вместе с записанной
причиной парковки, поэтому вернуть любую — сознательное действие, а не случайность.
### Proven, не заявлено
- Из бюллетеня ушли **ровно 25** карточек и **ровно те**: множество удалённых лемм совпадает
  с множеством запаркованных лемм на диске; добавлено 0; затронут только слой `lexical`.
- Ни одна удалённая карточка не несла вердикта рецензента: `data/apparatus/gate_ledger.json`
  содержит 126 записей, из них в этих пяти саргах — **ни одной** (то есть по этим саргам
  голосования ещё не было вовсе, терять было нечего).
- `python -m pytest` — 118 тестов зелены; `scripts/curated_floors_check.py` — 21 пол держится;
  `scripts/validate.py` — PASS на 6 160 файлах.
### Дефект, найденный независимым критиком, и его исправление
Первая версия правки пересобрала **не ту половину** бюллетеня. В `data/apparatus/` лежат
**136** файлов сарг, а не 68: `sarga_NN.json` — просмотровая копия, и `sarga_NN_kostina.json` —
тот самый бюллетень, который через `index.html` отдаётся Е. Костиной и по которому она
голосует. Пересобрана была только просмотровая половина, поэтому все 25 запаркованных карточек
остались живыми у единственного человека, который на них голосует, — то есть решение MG
фактически НЕ действовало. Ни один тест и ни один job CI этого не заметил.
Исправлено в том же PR: пересобраны `sarga_{11,20,22,23,27}_kostina.{json,html}`, портал
перештампован уже поверх настоящих новых бюллетеней. Проверено: на бюллетене рецензента
запаркованных карточек **0**, и обе половины совпадают карточка в карточку во всех пяти саргах.
**Чтобы это не повторилось**, в `scripts/build_apparatus_review_portal.py --check` добавлена
проверка чётности: для всех 68 сарг список идентификаторов карточек в бюллетене рецензента
должен совпадать с просмотровой копией, иначе — отказ с командой пересборки обеих половин.
Проверка доказана непустой: при откате просмотровой половины к состоянию `main` она падает с
кодом 1 (именно тот случай, который прошёл незамеченным), при целом состоянии — проходит.
Этот `--check` уже гоняется в CI-job'е «Review platform contracts».
### Прочие следствия, которые стоит знать
- **Сквозная нумерация «№ N» сдвинулась** у 26/32/32/11/49 уцелевших карточек в саргах
  11/20/22/23/27: поле `seq` — счётчик по сарге, а не идентификатор. Сохранённые решения
  привязаны к `id`, не к `seq`, поэтому ничего не испортилось, но прежняя переписка вида
  «карточка № 7 в сарге 11» теперь указывает на другую карточку.
- **Семь стихов остались без единой заметки** и потому исчезли из аппарата: 5.11.6, 5.11.21,
  5.11.35, 5.20.12, 5.23.4, 5.23.16, 5.27.28 — у них не было ничего, кроме запаркованных
  карточек.
- **Черновики в браузере на просмотровых страницах** этих пяти сарг станут недоступны:
  локальное хранилище ключуется `source_hash`'ем, который изменился. Ничего не удаляется,
  и долговременная запись — `gate_ledger.json` — не тронута. У бюллетеней Костиной до этой
  правки `source_hash` не менялся, теперь изменился вместе с содержимым.
### Tests
Характеризационный `test_a_qa_removed_card_is_re_ingested_by_the_ch_glob` не удалён, а заменён
на `test_a_qa_removed_card_is_not_ingested_by_the_ch_glob`, который проверяет и то, что
запаркованная карточка НЕ попадает в бюллетень, и то, что лексический слой при этом не опустел.
`test_non_shrink_every_source_card_reaches_the_ballot` обновлён: запаркованная карточка больше
не источник бюллетеня (5 → 4 лексических, 12 → 11 всего), с ссылкой на новый тест в сообщении
ассерта.
_Dr. Mārcis Gasūns_
- **H4709 — Appendix-7 DCS collocate profiles joined onto all 685 Sundarakaṇḍa lexical notes as sense-QA context (Census A3 leg 2)** (OxAlpha `zai-coding-plan/glm-5.3-flash`, 15-09-2026). New stdlib join [`scripts/appendix7_sense_qa.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/appendix7_sense_qa.py) reads every kept note in `data/lexical/ch*.json` (68 sargas, read-only) and attaches the DCS syntagmatic profile of its headword — total occurrences, co-occurrence volume, top-20 ranked collocates — from kosha dataset [`dcs-sintagmatic-appendix7`](https://github.com/gasyoun/kosha/blob/main/data/manifest/datasets.json) (CC BY-SA 4.0, VisualDCS Приложение 7), writing [`data/analysis/appendix7_sense_qa/sundara_sense_qa_context.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/appendix7_sense_qa/sundara_sense_qa_context.json) + [`coverage_stats.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/appendix7_sense_qa/coverage_stats.json). Matches are tier-labelled per note (exact 410 · folded 28 · annotation 10 · hyphen-join 1 · miss 236 — 65.5% covered, all 68 chapters, misses dominated by Epic hapax epithets, never silently fuzzy-matched). A 10-note stratified hand sample ([`reports/APPENDIX7_SUNDARA_SENSE_QA_2026-09-15.md`](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/APPENDIX7_SUNDARA_SENSE_QA_2026-09-15.md)) verifies 10/10 profiles corroborate the `note_ru` sense claims (fortification cluster for prākāra, akāla-mṛtyu idiom, lunar-wife cluster for rohiṇī), plus an honest NO-SIGNAL canary (aśoka, exact-tier, DCS n=2); DeepSeek paired-family verification landed — exact-tier redefined as raw-string identity (counts corrected, coverage unchanged) and two documented limitations: pan-DCS register (Buddhist collocates) and work-title lemma pollution. Notes themselves untouched; edge registered upstream (Uprava `interlinks_edges.tsv` + kosha consumers flip).
- **H4736 — Panini sutra layer joined onto the Nilakantha licence register: 56→59 terms mapped via kosha's 3,983-sutra coverage map, tiered SLP1 matching with a hand-checked sample** (OxAlpha `opencode/z-ai/glm-5.3-flash`, 15-09-2026). Sibling-census A2 deliverable: each `deviation_term_sa` grammar-operation term in [`commentary_licence_register_nilakantha.tsv`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/licence_register/commentary_licence_register_nilakantha.tsv) (59 unique terms over 151 register rows; the census counted 56, the live register has grown 3) is joined to sūtra numbers in kosha's [`sutra_coverage_map.tsv`](https://github.com/gasyoun/kosha/blob/main/data/concordance/sutra_coverage_map.tsv) (3,983 sutras, data-v0.3.0) through `scripts/build_nilakantha_sutra_layer.py` — IAST→SLP1 token extraction (hyphen-split, `-abhāva`/`-bhāva` suffixes match on X, English connectors dropped), then three recorded match tiers: `phrase` (whole term verbatim, space-normalised so sandhi-compounded texts like 7.1.39 `supAMsuluk...` still hit), `word` (token = sutra word with trailing visarga/anusvāra stripped), `substring` (weakest, flagged as possibly accidental). Output is purely additive: [`data/licence_register/nilakantha_sutra_layer.tsv`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/licence_register/nilakantha_sutra_layer.tsv) (120/151 rows matched: 3 phrase · 69 word · 48 substring) + dated report [`reports/NILAKANTHA_SUTRA_LAYER_2026-09-15.md`](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/NILAKANTHA_SUTRA_LAYER_2026-09-15.md) with a 10-term hand-checked sample (lopa→1.1.60 `adarSanaM lopaH`, mum-āgama→6.3.67, num→7.1.58 `idito num DAtoH`, laṭ→3.2.118 `law sme`, ru→8.3.1, supāṃ suluk→7.1.39, guṇa→1.1.2, pūrvasavarṇa→6.1.102, iṭ→7.2.41, taddhita→4.1.17 — all read verbatim in the map) and the honest unmatched residue (sandhi, vyatyaya-family, samāsānta, strītva… — commentary-tradition meta-terms absent from Aṣṭādhyāyī text; the AG-harvested 1.1.11 lacks `asandhi` in this map). Build is idempotent with a `--check` parity gate (CHECK PASS verified) and `--report` to regenerate the report; the register itself is never rewritten.
- **H4738 relabel — sentence metric re-measured by `anvaya_no` (1742), «92 sentences» retired as a labeled grouping artifact** (OxAlpha `opencode/z-ai/glm-5.3-flash`, 16-09-2026, MG ruling «а» on the 15-09 DeepSeek verifier DISAGREE). The ingest DoD said «sentence-count parity vs source», and the 15-09 parity report validated **92** — but `sentno` is a chapter-level constant, not a sentence id (44 of 62 chapters carry `sentno=1` on every row; the largest bucket holds 2864 words), so 92 = 62 chapter-buckets + 30 extra `sentno` buckets and the parity was self-referential. The source's own sentence identity is `anvaya_no` (`N.M` = sentence.word): [`scripts/ingest_samsaadhanii_sundara_treebank.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/ingest_samsaadhanii_sundara_treebank.py) now groups sentences by (book, chaptno, N), orders words by M, and gates parity on three non-vacuous cross-checks (word+unannotated == raw census 38126+5==38131; layer records == source anvaya sentences **1742**==1742; layer token sum == word rows 38126==38126). Verse stats re-derived as 2198 (chaptno × slokano) pairs / 576 distinct labels (the old «85 ślokas» counted one representative verse label per chapter-bucket). On top of [#248](https://github.com/gasyoun/CommentaryStrategies/pull/248)'s derived WX-`f` census (139/55/117) this adds two more derived counters — 119 literal `lafkAm` occurrences and 0 `laMk` spellings — so the whole gloss is script-computed. Every number reproduces the 15-09 verifier's independent re-derivation exactly. Selftest fixture now proves the anvaya/sentno split on its own data (3 anvaya sentences vs 4 sentno buckets). Aggregate-only: no row-level data committed (upstream carries no LICENSE).
- **H4738 — Samsaadhanii Sundarakāṇḍa gold kāraka treebank ingested as a VALIDATION-ONLY analysis layer (sibling census A5 pilot 1)** (OxAlpha `opencode/z-ai/glm-5.3-flash`, 15-09-2026). New [`scripts/ingest_samsaadhanii_sundara_treebank.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/ingest_samsaadhanii_sundara_treebank.py) reads Amba Kulkarni's SCL treebank (`samsaadhanii/datasets` → `Annotated-data/Sundarakanda.csv`, 14-column word-level WX annotation) and validates the ingest end-to-end: 38,126 word rows + 5 unannotated upstream quirk rows (punctuation/interpolation, `anvaya_no='-'`) == 38,131 raw line census; **92 sentences** (identity `(book, chaptno, sentno)`), 85 ślokas, 62 sargas; emitted layer recounts 92==92 — parity **PASS** ([report](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/samsaadhanii_sundara_treebank/H4738_PARITY_REPORT.md)). Upstream carries **no LICENSE**, so only aggregates are committed (script + counts-only manifest + parity report); the row-level layer is emitted solely behind `--emit-layer` with a refuse-if-inside-repo guard. `--selftest` canary: synthetic 4-sentence fixture, parity 4==4, WX rosette (sundarakāṇḍam/tataḥ/dhātu — pairs attested by SCL's own wx2slp.lex, per H4741), malformed-row abort. Residue documented: WX `f` doubles as pre-stop nasal in this dataset (`lafkAm`=laṅkām, 139×); two merged-verse `slokano` labels kept verbatim. Sibling pilots: H4740 (SanskritLexicography morph.cgi), H4741 (dhātupāṭha×mw_roots).
- **H4738 residue — WX-`f` rosette gloss made measurable (verifier `@DO` closed, 16-09-2026)** (OxAlpha `opencode/z-ai/glm-5.3-flash`, 16-09-2026). The 15-09 headless-Deepseek verification pass flagged the ingest report's risk gloss «139× `lafkAm`=laṅkām» as reproducible only as «rows carrying the substring `lafk` in any cell» — a set that includes `alafkArAm` (alaṅkāram, unrelated to Laṅkā). The gloss is now **computed by the script** instead of hardcoded prose: rows carrying substring `lafk` in any cell (139), exact word form `lafkAm` = **laṅkām** (55 rows, 119 literal occurrences), `lafkA`-bearing word cells (117), `laMk` spellings (0) — counted over all 38,131 data rows (annotated + quirk) and re-derived from a fresh `samsaadhanii/datasets` clone (sha256 `eed7e126b86b…` unchanged). [Parity report](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/samsaadhanii_sundara_treebank/H4738_PARITY_REPORT.md) regenerated — every prior count identical, counts-only manifest untouched; `--selftest` PASS. Semantic sentence-label adjudication (92 buckets vs 1742 `anvaya_no` sentences) stays with the open MG `@DECIDE` row — this PR does not touch it.
_Created: 15-09-2026 · Last updated: 15-09-2026_
# H4742 — upstream `helayo` binary trialled on Sundarakāṇḍa witnesses (first real run)
### Added
- **`scripts/trial_helayo_upstream.py`** — runs the REAL upstream `helayo`
  (chchch/sanskrit-alignment `dist/macOS-latest` binary, commit `ed643c3`) over a
  deterministic 30-verse critical↔southern sample (19 spike pairs of sargas 3/6 + 11
  seeded extras stratified by difflib similarity, seed 42), in both `-l aksara` and
  `-l character` modes, writing FASTT inputs, TEI alignment XML and
  `data/analysis/helayo_upstream_trial/trial_results.json`. The 12-07-2026 spike
  (`scripts/spike_helayo_align.py`) reimplemented the *method* and explicitly never ran
  the upstream binary — H4742 closes exactly that gap.
- **`docs/TRIAL_HELAYO_UPSTREAM_SUNDARA_2026.md`** — trial report: round-trip canary
  60/60 PASS (both witnesses, both modes), 108 word-level apparatus loci (aksara), the
  spike's showcase loci reproduce exactly from the untouched upstream tool
  (`supuṣṭabalasaṃguptāṃ|sampuṣṭāṃ`, `vaidūryatala|kṛta`, `ketumāla|kapimukhya`);
  known failure mode confined to reworded verses (sim ≲ 0.7, word-grouped readings
  fragment while columns stay correct); upstream default matrix weaker than the spike's
  near-equivalence matrix. Adopt decision unchanged → H776 (human); the "never actually
  ran it" risk is retired.
- Trial artifacts committed: `data/analysis/helayo_upstream_trial/` (30 FASTT + 60 TEI XML + results
  JSON = 91 data files). The foreign binary itself is NOT committed — re-fetch per upstream provenance.
### Unchanged
- Spike script/docs, `compare_editions.py`, `sa_align.py`, `build_edition_footnotes.py`,
  all apparatus data — nothing rewired; H776 owns the adopt call.
_Dr. Mārcis Gasūns_
- **H6055 — full-Mahābhāṣya Klammeranalyse scale pass v1: 89,327-candidate census, dual mechanical annotation (κ 0.9732, CI [0.9530, 0.9899]), H5312-shape human sheet; two verifier-found defects fixed in-PR** (GLM 5.3 `opencode/zai-coding-plan/glm-5.3`, 06-10-2026). Grill rulings [GRILL_RESEARCH_WIDENING §H](https://github.com/gasyoun/Uprava/blob/main/reports/GRILL_RESEARCH_WIDENING_04-10-2026.md) 04-10: H1 (first full pass = Patañjali's MBh), H2 (one full commentary), H11 (JSON schema), H12 (κ second-annotation gate). New [`scripts/mbh_klammer.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/mbh_klammer.py) (stdlib, deterministic, self-caching): parses both ashtadhyayi-com/data shapes (bhashya dict 3,983 sūtras + vartika list 921), tokenises Devanagari, banks every ≥9-code-point orthographic token (89,327 candidates: 88,170 bhāṣya + 1,157 vārttika), then segments each with two independent mechanical annotators over a corpus-induced vocabulary (greedy longest-match left-to-right vs right-to-left) — 9,129 dually segmented, 8,851 exact-agree, 278 disagreements. κ per the H5312/H5313 protocol shape: item-level Cohen's κ **0.9732** (n=300 layer-stratified, seed 20261006, 2,000-resample bootstrap CI [0.9530, 0.9899]) + boundary-level κ 0.9808 (3,153 decisions), house reference implementation mirrored from csl-observatory `compute_component_kappa.py`. Committed artifacts under [`data/panini_klammer/`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/panini_klammer/README.md): per-sūtra TSV (4,499 rows, keyed sūtra × layer), κ sample, disagreement bank, top-100 compounds, κ stats, and [`second_annotator_sheet.html`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/panini_klammer/second_annotator_sheet.html) (60 stratified disagreement rows, empty human column — the H5312 human lane). Source carries **no license** → mirror-only cache gitignored, only derived measurements committed (license-gated-ingest). **Independent verifier round (cou-2, deepseek/deepseek-v4.1-flash, distinct model) returned `disagree` on a first pass; both genuine defects fixed in the same PR**: (1) tokenizer regex swallowed daṇḍa/digits (U+0964–U+0970) inflating the census with punctuated duplicates — fixed + regression test, census 92,271 → 89,327; (2) κ chance-term summed over an unordered set (hash-randomization could flake `--check`) — fixed with `sorted(cats)`; plus bhashya key-parse hardening and a misleading test rename. Report [`reports/MBH_KLAMMER_V1_2026-10-06.md`](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/MBH_KLAMMER_V1_2026-10-06.md) states the honest limits: κ is machine–machine agreement (same vocabulary, same greedy family), NOT correctness — spot-checks show true compounds split right (दोषभाष्यम् → दोष | भाष्यम्) beside sandhi false positives (पुरुषस्येति = पुरुषस्य इति); precision stays INCONCLUSIVE until the human sheet lands; bracket-node labelling deferred to v2 (`tree: null`). `--check` parity gate: committed artifacts rebuild byte-identically (CHECK PASS); 10 hermetic tests in [`tests/test_mbh_klammer.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/tests/test_mbh_klammer.py) (no network, no live data). **CI repair (18-10-2026):** the generated second-annotator sheet emitted its own `<style>` shell and no design-system markup, so the repo's `Corpus integrity` gate (`scripts/validate.py` → every analytical HTML needs `css/commentary.css` and a `<main class="container">` wrapper) failed the PR. The generator template now emits both (link relative to `data/panini_klammer/` → `../../css/commentary.css`), the committed sheet is regenerated in the same shape, and `python3 scripts/validate.py` passes (`Checked 6191 files · [PASS]`).
_Created: 30-10-2026 · Last updated: 30-10-2026_
# H7517 — портал рецензента Леонова: флаг `--reviewer` и правило двух коммитов для provenance
### Added
- **`scripts/build_apparatus_review_portal.py --reviewer`** — портал 68-саргового
  рецензирования параметризован по рецензенту. Для Костиной сохраняются прежние
  одиночные имена (`index.html`, `reviewer_manifest.json`, `review.webmanifest`,
  `review-sw.js`), поэтому её сохранённое состояние PWA и старые ссылки не меняются;
  остальные рецензенты получают суффикс слага (`index_leonov.html`,
  `reviewer_manifest_leonov.json`, `review_leonov.webmanifest`,
  `review-sw-leonov.js`), выведенный из той же карты `REVIEWER_SLUG`, что и в
  `build_sarga_apparatus.py`. Кириллица рецензента остаётся в данных, имена файлов
  латинские.
- **68 бюллетеней Леонова** — `data/apparatus/sarga_01…68_leonov.{json,html}`,
  2 502 заметки, 1 302 голосуемых, `_meta.built_for_reviewer == "Леонов"` во всех;
  портал `index_leonov.html` + `reviewer_manifest_leonov.json` +
  `review_leonov.webmanifest` + `review-sw-leonov.js`. Проверка дрейфа H4371
  (бюллетень ↔ view-only двойник) расширена на каждый набор бюллетеней на диске и
  проходит для обоих слагов; 68 костинских бюллетеней побайтово не тронуты.
- **`docs/REVIEW_PORTAL_PROVENANCE_CONTRACT.md`** — контракт provenance и правило
  двух коммитов, с таблицей доказательств на живых деревьях (PR #273, #274, #275).
### Fixed
- **Самоссылающийся provenance ронял обязательный чек `Review platform contracts`**
  (DeepSeek Flash, `deepseek-flash`, 30-10-2026). `source_revision()` берёт
  `repo_revision`/`generated_at` из `git log -1` по путям генератора и review-JS, а
  они входят в `manifest_hash` и в имя кэша service worker'а, — поэтому сам коммит,
  добавляющий `--reviewer`, делает оба манифеста устаревшими: на голове 2c88bec оба
  прогона `--check` выходили 1, а хэш `7c60f9b6…`, записанный в H7517 как PASS,
  принадлежал дереву до коммита кода. Лечение — отдельный data-only коммит, который
  не трогает ни одного пути из списка `source_revision()`: меняются только
  `repo_revision`/`generated_at`/`manifest_hash`/имя SW-кэша, оба `--check` — 0.
  Тот же приём, что `5264bbd` (H4742) для `f1c40e2` (H4371). Внутри PR это второй
  коммит, но squash-merge переписывает SHA, поэтому код-меняющий PR всё равно
  оставляет `main` self-stale и требует отдельного data-only PR: после squash #274
  на 5f34d92 оба `--check` снова выходили 1, и хил #275 вернул их в 0
  (`ee775d1a…` для Костиной, `32816f91…` для Леонова).
_Created: 01-11-2026 · Last updated: 01-11-2026_
# H7597 — драфт вступительной статьи тома V ЛП (Сундараканда): §1 «Лес и город» + сборка §1–§6
### Added
- **[articles/intro_article_lp5_draft.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/intro_article_lp5_draft.md)** (+ sibling `.meta.md`) —
  полный драфт вступительной статьи тома «Рамаяна. Книга пятая. Сундараканда»
  (серия «Литературные памятники», пер. Леонова/Костиной) по скелету
  H268 WS-D3 и досье «Ракшасы» (Uprava/drafts, 01-11-2026): §1 (сюжет, поэтика,
  традиция + подраздел «Лес и город: два портрета ракшаса — и третий регистр»
  с ведийским прологом, двумя таблицами переписи, тремя регистрами,
  комментаторской вертикалью, приёмом + полный компаративный раздел
  «Античные параллели»), §2 (стратегии шести русских переводчиков),
  §3-стуб (авторский текст Леонова/Костиной), §4 (тика-аппарат), §5
  (критическое издание vs южная вульгата), §6 (метод). Вердикты М.Г. по §8
  библио-приложения от 01-11-2026 исполнены все шесть: смешанная транслитерация,
  титул «Лес и город», двойная таблица, развод зон §1.4/§2, все 4 целевых чека,
  античный раздел.
- **[data/analysis/rakshasa_census_vulgate_2026-11-01.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/rakshasa_census_vulgate_2026-11-01.py)** (+ `.json`) —
  воспроизводимая перепись ракшас-лексики по южной вульгате: текст стиха без
  словарных глосс (у досье счёт был смешанный: 437/2029; чистый: 326/1566,
  rākṣasī сходится точно — 65 из 120), плотности по кхандам (Аётья 0,1 — «книга
  без ракшасов»; Сундара 12,9; Юддха 16,8), знаменатель полного южного счёта
  (2 859 → 11,4), полный RV по DCS-conllu (rakṣas- ≈95 vs глагол rakṣ- ≈90),
  целевые чеки: контекст 5.2.43 (rākṣasa-rūpa — пороговый стих) и сплошной
  поиск «Хануман = rākṣasa» в 5.43–50 — **отрицательный результат**: ярлык в
  Сундаре однонаправлен (все вхождения — противники Ханумана или убитые им);
  тезис третьего регистра перестроен на однонаправленность.
_к.ф.н. М.Ю. Гасунс_
_Created: 10-11-2026 · Last updated: 10-11-2026_
# H7924 — Stage 1 rakshasa print-blocking fixes (PR #280)
### Fixed
- **[articles/intro_article_lp5_draft.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/intro_article_lp5_draft.md)** —
  дефект A-B: «почти все» → «почти половина» (31 из 65 в блоке стражей
  22–27); подпись и тело Table 2 state 79 mixed (31 f + 48 m/n); RV-проза
  точная: 94/90 (было ~95/~90). Princeton freeze: Pollock 1991 Vol III
  (ed. Goldman) [^11] + лит. 2; JAOS «Women at the Margins» 138.1:45–72
  [^12a] + лит. 5; Thompson & Payne, Monstrous Feminine, pp. 247–274 [^24]
  + лит. 6; осиротевшие сноски 3/4/6/7 занесены как [^22][^23][^24][^25].
  DH10: оговорка о метрике в S6 + substring-denominator caveats в
  микросекции.
- **[data/analysis/rakshasa_census_vulgate_2026-11-01.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/rakshasa_census_vulgate_2026-11-01.py)** —
  DH1: экспорт `sundara_tokens_by_sarga` (68) + `sundara_blocks`;
  DH2: пин DCS через `git rev-parse` (HEAD 450412c4), замороженный
  04e0778 отмечен.
### Added
- **[articles/intro_article_lp5_draft.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/intro_article_lp5_draft.md)** —
  микросекция о гендере (без номера, после 1.4.2): split-таблица и карта
  65 (31/9/5/4/16), тезис 19.9% против 2.7%, движок Sutherland-Goldman
  [^12a][^24]; DH4: точные 0.888/0.964/0.945 в S6 (+оговорка); DH5:
  дословная атрибуция Gita Supersite в [^14]; DH7: ~67% paraphrase pilot
  rate в S6; DH9: containment (frozen RV preserved, unverified chunks
  unprinted).
- **[articles/intro_article_lp5_draft.meta.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/intro_article_lp5_draft.meta.md)** —
  DH6: числовой журнал — каждое печатное число → источник (ключи
  `data/analysis/rakshasa_census_vulgate_2026-11-01.json`).
- **[data/analysis/README.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/README.md)** —
  DH3: README аналитического слоя.
### Verified
- Перепрогон (attempt 1): Table 2 == `sundara_blocks`, суммы 326/65/68.
- PR [#280](https://github.com/gasyoun/CommentaryStrategies/pull/280)
  merged 09-11-2026 (46d6bc9); строка кормит следующий `/cut-release`
  (residual закрытого H7924, GTD Y8I).
_к.ф.н. М.Ю. Гасунс_
_Created: 09-11-2026 · Last updated: 09-11-2026_
# H7925 — Stage 2 Goldman 11-item mapping + Sundara apparatus 73 rewrite
### Fixed
- **[data/apparatus/sarga_*_kostina.json](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/apparatus) (+ `sarga_*.json`, `sarga_*_leonov.json`, HTML, [data/book/sundarakanda_print_master.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/book/sundarakanda_print_master.md))** —
  73 авторских примечания (74 вхождения, pp. 101–521) переписаны с
  `Goldman 1984: NNN` (том I, 1984 — не тот том) на
  `Goldman & Sutherland-Goldman 1996: NNN` (том V, Princeton 1996, переизд.
  2016); номера страниц сохранены без изменений, сверены по аудиту
  `printed = PDF − 19` (docs/GOLDMAN_SARGA01_APPARATUS_DIVERGENCES_2026.md).
  Контроль: `grep -c "Goldman 1984"` в `data/apparatus/` = 0/444.
- **nāga 5.1.7 (H7925 Q10)** — подстрочник «слон» (Широмани) сохранён при
  большинстве «наг» у Голдменов (p. 302); оба примечания (tier1 + lexical)
  дополнены одной фразой о сознательном следовании Широмани, выбор
  зафиксирован в [scripts/sundara_ch1_finish_notes.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/sundara_ch1_finish_notes.py).
  Леонова `leonov_ru` не трогаем (принт-суверенитет LP, H7924 Q2).
### Added
- **[articles/intro_article_lp5_draft.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/intro_article_lp5_draft.md)** —
  карта 11-позиционного корпуса Голдменов поверх H7924: JOIB 48 «Sundare Kim Na Sundaram?»
  (1998/99, pp. 83–106) → §§1.1/1.3; «Re-siting Sītā» (Purāṇa XLV.2, 2003,
  pp. 115–135), «Nikumbhilā's Grove» (2012, pp. 255–275),
  «Vālmīki's Hanumān» (1994, pp. 31–54) → §1.4.4 как именованные двигатели;
  «Monstrous Feminine» — как косвенная аналогия (Бхаса) с оговоркой;
  «Sītā Speaks» (2001, pp. 223–238); Vol. V Intro §§6–8 с
  страницами (pp. 75–78, 79–86, 87–98; MUSE TOC); Preface/CSL — одной строкой
  каждое. Все сноски Голдменов получили Princeton-страницы; библиография
  1/4 дополнена, позиции 29–33 добавлены.
- **[Uprava H7930](https://github.com/gasyoun/Uprava/blob/main/handoffs/H7930-GLM_CommentaryStrategies_goldman-collate-33-sargas_09.11.26.md)** —
  follow-up для колляции оставшихся 33 сарг (03–64 без 01).
_к.ф.н. М.Ю. Гасунс_
_Created: 09-11-2026 · Last updated: 09-11-2026_
# H7926 — Stage 3 reception §1.4.8 + numbers ledger + §6 exact figures
### Added
- **[articles/intro_article_lp5_draft.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/intro_article_lp5_draft.md)** —
  §1.4.8 «Рецепция за пределами Вальмики: три направления переворота»:
  (a) шакта-флип «Адбхута-Рамаяны» (Сита=Махакали, Сахасра-Равана, сарга 23;
  1008 имён, сарги 25–26), (b) шри-ланкийская ветка (Кувени/Махавамса VII
  Geiger 1912, Ravana Balaya / Ahubudhu 1988 / Obeyesekere), (c)
  этнографический абзац Ṣaṣṭhī/bāla-graha — верифицированные источники,
  сноски [^32]–[^39] (перенумерованы +10 против доребейз-черновика, чтобы
  разойтись с Голдменовскими [^22]–[^31] H7924/H7925; каждая сверена
  веб-верификацией 09-11-2026, `[лит.]` = 0). §1.4 переформулирован (без
  «единой проблемы» → «сквозным филологическим срезом»). §6 дополнен
  блоком «Точные цифры переписи (H7926)» — все числа пересверены с
  census/commentator JSON в этом проходе. Литература 34–41 (+8: Тулсидас
  пер. Баранникова 1948, Adbhuta, Adhyatma, Kamban, Mahavamsa+Ravana-line,
  юго-восточные, Garuda-purāṇa, Katha Sarit Sāgara) + NB-примечание и
  футер-аддендум.
- **[articles/intro_article_lp5_draft.meta.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/intro_article_lp5_draft.meta.md)** —
  H7926-аддендум: статус рецепционного слоя досье, приёмка (`[лит.]` = 0,
  8 сносок со сверкой), 5 строк числового журнала (каждое печатное число →
  ключ JSON); таблица-леджер H7924 (DH #6) сохранена без изменений.
### Verified
- `scripts/validate.py` PASS (6341 files); ref/def parity 0 orphans; biblio 1–41 sequential; все `лит. №` ∈ 34–41.
- Независимый верификатор DeepSeek flash (другое семейство, headless 09-11-2026): все числа §6 пересчитаны из JSON, `[лит.]` = 0, 3 веб-claim проверены (Адбхута сарга 23/1008 имён; Махавамса VII Кувени/пулинды; Шаштхи-триада) — VERDICT: PASS.
- PR [#282](https://github.com/gasyoun/CommentaryStrategies/pull/282) merged 5f8e4fa; close Uprava 49408ba1bbe.
_к.ф.н. М.Ю. Гасунс_
_Created: 11-11-2026 · Last updated: 12-11-2026_
# H7941 — dual-run reconciliation: vision collate (лейн B) заменяет данные PR #285
### Changed
- **[data/goldman/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/goldman) — 66 JSON (33 `offset_sargaNN` + 33 `collate_sargaNN_aligned`)** —
  H7941 выполнен дважды независимо (dual-run-salvage): лейн A = [PR #285](https://github.com/gasyoun/CommentaryStrategies/pull/285) (MiMo-V2.6-Pro, Tesseract, слит 10-11-2026), лейн B = сессия OxAlpha (crouton-alpha-free, vision 300 dpi). Данные лейна B заменяют данные A: located-якоря **136 → 198** (+46 %), collate `anchor_count` **124 → 176** (+42 %), леммы 488 → 507 (уникально у A ≈ 474 — вход их-Sarga-3 засчитан дважды), леммы с IAST-символом 0/136 → **173/198**, строки `our_verse ≤ 0` 7 → **0**, пути аппаратa абсолютные Windows → относительные, разрез crit 3 по номеру шлоки (03/04 = 6/10 лемм против идентичных 14/14 у A). Самосогласованность: B 198/198, A 136/136. Критерий Fail (песня без якорей) чист у обоих лейнов.
- **[docs/GOLDMAN_REMAINING33_APPARATUS_DIVERGENCES_2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/GOLDMAN_REMAINING33_APPARATUS_DIVERGENCES_2026.md)** —
  документ лейна B заменяет версию PR #285; новый **§8 = compare-record dual-run**: лейны и канарейка A (PASS, 15/19 пар эталона), like-for-like метрики («124» у A = collate, «198» у B = located — не сравнивать напрямую), парный счёт **126 общих / 10 только у A / 72 только у B**, адджудикация всех 10 A-only пар чтением страниц (5 подтверждённых глифовых ошибок B + 1 неоднозначность → строка `YAO`, 1 sandhi → `YAP`, 1 вариант — не-матч B корректен, 2 ложных окна A: s36 +25 и s47 +21, немонотонны), нарушение монотонности s58 `(122→+22, 138→−20)` идентично в обоих лейнах = свойство данных, дефект их §1 folio-таблицы (ключёвка страниц по их-нумерации при наших подписях; страницы 14 сарг отсутствуют; противоречит их же §3), висячий `data/goldman/sarga_page_ranges.json` (не закоммичен), ДР-3 `wikatam` не понадобилась (токена нет в транскрипциях B), ДР-4 = артефакт двойного прогона их-Sarga-3, исполненный остаток A о слабых парах (19 → 28 located, ×1,6 — прогноз «1,5–2×» подтверждён), вердикт keep-best (B заменяет; 8 A-only пар без аналога задокументированы и закрыты остатками). Попутно в §2 исправлены печ. диапазоны песен 03/04: 332–340 → **332–337 / 337–341** (gdir-рендеры).
### Added
- **[changelog_queue/H7941-dual-run-reconciliation.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/changelog_queue/H7941-dual-run-reconciliation.md)** — эта запись: compare-record dual-run (продублирован в §8 дока и в комментарии к PR #285).
- **GTD-остатки dual-run ([Uprava GTD_NEXT_ACTIONS.md](https://github.com/gasyoun/Uprava/blob/main/GTD_NEXT_ACTIONS.md), 8 строк, 11-11-2026):** `YAI` @DECIDE ДР-1 (форма ссылок на их сарги), `YAJ` @DECIDE ДР-2 (порог «≥15 якорей» — формат «якоря/леммы» либо пересчёт), `YAK` @DECIDE ДР-5 (5.9.28 против Бароды), `YAL` @DECIDE флаг 15.4 (канон `leonov_ru`), `YAM` @DECIDE флаг 19.10 (Широмани против phase2), `YAN` @DO сверка источника перевода (775/791 фрагментов вне печатного мастера), `YAO` @DO вычитка глифов (локусы: `nirghoṣa` 03, `asitāpāṅgim` 18, `kīrtim` 20, `gitavādītra` 27, `gatāyuṣaḥ` 62, `-ṇī`/`-ṇu` 16, `muktaupuspa` 04, `cendre harvāhane` 09), `YAP` @DO sandhi-tolerant matcher (их 67 → наша 71).
### 12-11-2026 — вычитка `YAO` (глифы) и решения `YAI`–`YAM`
- **8 локусов вычитаны по рендерам страниц** (300/600 dpi, слой текста PDF + tesseract + попиксельный разбор стеблей/титлов/макронов) и исправлены в источниках транскрипции: `sāgaropamanirghoṣāṃ` (03), `muktāpuspa-` (их 3.20 = наша 4.4), `indre harvāhane` (их 7.7 — заголовок заметки читается `indre`; `cendre` остаётся только в теле обсуждения), `caturdaśasahasrāṇi` (16), `asitāpāṅgim` (18), `hiraṇyakaśipuḥ kīrtim` (20), `gitavādītra-` (27), `gatāyuṣaḥ` (62).
- **Метрики:** located **198 → 205** (+7), collate `anchor_count` **176 → 182**, леммы с IAST **173/198 → 180/205**; парный уровень §8.3 **126/10/72 → 133/3/72** (перешли в «общие» 03 g3→o3, 04 g20→o4, 16 g9→o9, 18 g28→o32, 20 g27→o28, 27 g22→o36, 62 g31→o32).
- **Дефект пайплайна устранён:** `LEMMA_LINE` (offset) и `NOTE_HEAD` (collate) принимали только ASCII-дефис в номере диапазона заметки (`3–7.`), поэтому леммы на строках с типографским тире молча выпадали; оба регулярных выражения расширены на `[-–—]` — без этого повторный прогон терял якоря вне целевых сарг.
- **Решения применены в том же проходе:** `YAI` — номер их сарги не дописывать; `YAJ` — принят формат отчёта «якоря/леммы» (19/88); `YAK` — примечание 5.9.28 уточнено («в Бароде — в составе 5.7.24–25, нумерация и текст расходятся»); `YAL` — канон `leonov_ru` = корпус SamudraManthanam, примечание 15.4 переписано под «подземных покоев» (Q10 «слон» сохранён); `YAM` — phase2-примечание 19.10 смягчено до «по Широмани иначе: …», перевод «пройдя через обряд» не менялся.
- **Открытыми остаются:** `YAN` (сверка источника перевода) и `YAP` (sandhi-tolerant matcher — их 67 → наша 71).
- **`/bughunt` on demand — 8 findings, 2 HIGH: a CI gate that cannot fail and a corpus artifact that cannot be reproduced** (DeepSeek Flash `deepseek-flash`, 27-10-2026; interactive day lane, rotation cursor 25/173). [BUGHUNT-FINDINGS-CommentaryStrategies-27.10.2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/BUGHUNT-FINDINGS-CommentaryStrategies-27.10.2026.md). **HIGH 1:** [`scripts/derive_urn.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/derive_urn.py#L122-L150) accumulates cross-check failures in `bad`, prints them, and exits 0 — so the `CTS-URN cross-check (book ↔ number)` step of the `corpus` job in [`.github/workflows/ci.yml`](https://github.com/gasyoun/CommentaryStrategies/blob/main/.github/workflows/ci.yml#L121-L122) is inert: a wrong leading book number or an unknown parva name on any of the 300 gold-sample URNs lands green (`probe: 2 bad addresses → exit 0`). **HIGH 2:** [`data/leonov_own_notes.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/leonov_own_notes.json) (1 058 notes, the Phase-2 dedup baseline) no longer matches the source HTML it names: regenerating it via [`scripts/extract_leonov_notes.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/extract_leonov_notes.py) reverts 11 records to pre-H2884 mixed-script text and makes `translit_hygiene.py --check` fail with 9 undeclared words (`нāга`, `cлово`, `cогласно`, `bahubhūmigṛhа`, `prāvaraṇа`, `ūthа`, `smа`, `pāpа`, `ofJanaka`). Git names the mechanism: H2884 (`a62b374`, 16-08-2026) repaired the derived artifact — `translit_hygiene.py` lists `data/leonov_own_notes.json` in `target_files()` — while `ramayana-leonov/Рамаяна. Книга 5. Сундараканда 2026.html` was last touched 30-04-2026, so the sweep fixed the shadow, not the object; the extractor is also absent from the reproducibility step, so the drift is invisible. Fixed-shadow/dirty-source is self-contradictory: the committed artifact can no longer be regenerated, and the regenerated artifact cannot pass the repo's own gate. **MEDIUM:** [`samskrtam_map.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/samskrtam_map.py#L69-L138)'s `ANCHOR_VERIFIED` never gates `status` (only stringified into provenance prose), so 73 of 244 `mapped` links (29.9 %) rest on an existence-only page check its docstring says does not count as proof; [`profile_translator.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/profile_translator.py#L51-L90) prints topic percentages labelled «доля примечаний» but computed per topic assignment, so the column sums to 128–172 % across the six gold files. **LOW:** `derive_urn.reorder()` lets the record's stale `urn` overwrite the fresh one (the write path is a structural no-op); the extractor joins ids to note texts by unverified position with `cur_id` dead code (always `None`, 1 058 = 1 058 today); the Uprava-vendored `pyfloor`/`_common`/`git_ops` point at `tools/audit_pyfloor.py` and `docs/DECISION_PYTHON_INTERPRETER_FLOOR_2026.md`, neither of which exists here, and `git_ops.exec(text=True)` silently drops `input_bytes`; `gate_reviewer_agreement.py` measures κ on actions but its worklist on actions-or-text (unexercised — the ledger holds 126 single-reviewer `accept` verdicts). **Green on the same pass:** 132 pytest, all nine `corpus` gates, all five selftests, `py_compile` over 167 modules, and both committed κ tables re-derived from their own confusion matrices to 4 dp. No credential or destructive-writer finding; no fix applied in this pass.
_Created: 02-10-2026 · Last updated: 02-10-2026_
# Grill 02-10-2026 — A19 verification fixes + sundara-gate rulings recorded (OxAlpha)
### Changed
- **[`articles/article1_vya.md`](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/article1_vya.md) — Казанский 2025 bibliography entry fixed against the live-resolved DOI** (grill 02-10 ruling «A19-фиксы сейчас», closing delta 3 of the 02-07 verification pass in [articles/SUBMISSION_READINESS_A19.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/SUBMISSION_READINESS_A19.md)). DOI `10.30842/ielcp2306901529049` resolves to **«Проблемы комментирования и сопоставления в русско-латинском параллельном корпусе» // Индоевропейское языкознание и классическая филология. 2025. Вып. 29. С. 857–873** — the previous entry named both a wrong venue («Известия РАН. Серия литературы и языка. Т. 84. № 6») and a wrong title. Pages and DOI verified correct, so in-text pinpoints (Казанский 2025: 860–862) stand.
### Added
- **[`articles/article1_vya_clean.md`](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/article1_vya_clean.md)** — the clean submission copy of the A19 manuscript (479 lines vs 494): the three dev comment blocks stripped (СТАТУС header, СТАТУС §6, ГОСТ bibliography note). Deliberately kept: Петров 1788 attribution bracket (archival @DO) and the unresolved item-F brackets («Гринцер 2014» year/status, «Леонов» access date) — content TODOs, not dev artefacts. Working draft keeps its comments per the edit-8 contract.
- **[`.ai_state.md`](https://github.com/gasyoun/CommentaryStrategies/blob/main/.ai_state.md) — «Grill 02-10-2026» section**: 12 MG rulings for the sundara gates — Костина deadline 15-10-2026 (escalation via Леонов, no decide-by-default, final assembly stays blocked on silence), 08-10 vote = blind spotcheck H1685 133 cards only (absorbs H159 batch-2), apply bar by consequences table (default 0.80), whole 1889 queue in one apply wave, flag_anchor 5.21.19 → v.18 confirmed, LP print deadline dead (MG re-checks with the publisher), review-API support frozen at zero live traffic. Cover-letter «Мāрцис» typo verified already fixed (no edit).
## [1.28.0] - 2026-09-08

- **H4351 — first test harness: the 10 destructive appliers pinned for idempotence, non-shrink and malformed-input refusal** (Fable 5.1 `claude-fable-5-1`, 08-09-2026). The repo had zero test files across 164 Python modules (rank 2 of Uprava [reports/TEST_GAP_CENSUS_ORGWIDE_08-09-2026.md](https://github.com/gasyoun/Uprava/blob/main/reports/TEST_GAP_CENSUS_ORGWIDE_08-09-2026.md)). New [`pytest.ini`](https://github.com/gasyoun/CommentaryStrategies/blob/main/pytest.ini) + [`tests/`](https://github.com/gasyoun/CommentaryStrategies/tree/main/tests) (55 tests, 11 modules): [`tests/conftest.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/tests/conftest.py) stages each applier into a throw-away tree and runs it as a real subprocess, so both path conventions (`__file__`-relative and cwd-relative) land in the sandbox; the two scripts that hard-code a Windows checkout (`backfill_grintser_crossrefs.py`, `merge_new_crosstext.py`) get exactly that one line rewritten, asserted present. Fixtures under [`tests/fixtures/appliers/`](https://github.com/gasyoun/CommentaryStrategies/tree/main/tests/fixtures/appliers) are miniature copies of the real column shapes (apparatus `sarga_NN.json`, gate ledger v2, lexical cards + style-pass patches, Phase-2 candidates/decisions, translit residue cards + sheet export, crosstext clusters, decision ledger, Grintser glossary/corpus JSONL); no test reads or writes the live `data/`. Curated floors frozen as literals in [`tests/curated_floors.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/tests/curated_floors.py) — a pytest-free module, because the `corpus` job installs no pytest (gate ledger 126 entries · ch1 58 cards · book 896 notes / 155 В / 170 cross_text · decision ledger 5507 · pilot 16). `test_coverage_manifest.py` fails if any listed applier is never actually invoked. Two real partial-write defects the suite caught and fixed by parsing every input before the first write: [`scripts/backfill_why_proposed.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/backfill_why_proposed.py) rewrote sarga 35 before parsing a truncated sarga 36; [`scripts/rebuild_crosstext.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/rebuild_crosstext.py) rewrote the book before opening a truncated decision ledger. New [`scripts/curated_floors_check.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/curated_floors_check.py) (job `corpus`) is where the floor literals meet `data/`: a live file below its pin reds CI; the pytest suite stays hermetic. Independent pre-merge review caught a mis-pinned kavya floor (stale `_meta.notes_count` 12 vs 18 live records) and two incomplete fixture key sets — fixed in the same PR. CI job `Pytest` in [`.github/workflows/ci.yml`](https://github.com/gasyoun/CommentaryStrategies/blob/main/.github/workflows/ci.yml) now runs the suite unconditionally on 3.10/3.11/3.12. Uncovered-module census (154 remaining, by class and why) recorded in [`.ai_state.md`](https://github.com/gasyoun/CommentaryStrategies/blob/main/.ai_state.md).
## [1.27.1] - 2026-09-05
### Added

- **H4087 — H3346 Type-D concordance merged into the confirmed store** (Sonnet 5 `claude-sonnet-5`, 04-09-2026). Vote `h3346_typed_store` (Uprava mega-sheet `uprava-drain-assumptions_04-09-26`, card 25) — MG ruling "approve (a)": the whole 258-row Type-D `commentary-citation` pilot (H3346) merges as a bulk policy decision, not a per-card vote on the review sheet. A `..._decisions.json` built from that ruling (258 approve, 0 reject) was applied via `scripts/build_typed_link_sundara_concordance.py --apply-decisions`, writing [`data/typed_link_sundara_concordance.confirmed.tsv`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/typed_link_sundara_concordance.confirmed.tsv) / [`.confirmed.jsonl`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/typed_link_sundara_concordance.confirmed.jsonl) (258 confirmed, 0 rejected, 0 root-overlap-vs-1058 promoted). New [`scripts/typed_link_sundara_store_selftest.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/typed_link_sundara_store_selftest.py) guards the promotion (13 checks: vote/row-count parity, TSV↔JSONL identical row set, linkid grammar shape, zero root-overlap rows promoted) — all green. Manifest counters updated in [`data/typed_link_sundara_concordance.README.md`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/typed_link_sundara_concordance.README.md); kosha manifest registration stays deferred to Q2.1 (§5 D2b), unchanged by this pass.

- **Gate mirror job — the required check now blocks until a session verdict (H3551)** (OxAlpha `zai-coding-plan/glm-5.3-flash`, 03-09-2026). Live dogfood on [PR #218](https://github.com/gasyoun/CommentaryStrategies/pull/218) proved the protection blocks merges while the gate is pending, but also exposed GitHub's binding of required checks to the Actions app: a bare commit status does not satisfy the policy. Fix: [scripts/oxalpha_gate.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/oxalpha_gate.py) gains `wait` (poll the authoritative `oxalpha-review` status; green only on a session pass verdict; fast-red on fail/neutral; timeout = blocked), and the workflow carries an Actions job named exactly `oxalpha-review` mirroring that status — it runs for every actor (skipped jobs count as success on GitHub, so dependabot PRs are deliberately not skipped) and can never fabricate a pass because the status it reads is writable only by `ensure`/`verdict`.

- **OxAlpha review gate REQUIRED on main — steps 3–4 flipped early by ruling (H3551)** (OxAlpha `zai-coding-plan/glm-5.3-flash`, 03-09-2026, MG «required now», wedge understood). New [scripts/oxalpha_gate.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/oxalpha_gate.py): `ensure` arms the required `oxalpha-review` status (in-scope → **pending**, docs/data-only → evidenced **success**), `verdict` is the session-only terminal writer (pass→success / fail→failure / neutral→**error**, `--evidence` mandatory, terminal immutable per SHA, new push re-arms), `sweep` re-arms all open PRs on a 30-min cron — covering dependabot PRs whose event token is read-only by GitHub design. [.github/workflows/oxalpha-gate.yml](https://github.com/gasyoun/CommentaryStrategies/blob/main/.github/workflows/oxalpha-gate.yml) reworked to arm+comment (request names in-scope files and the exact verdict command); shadow mode retired after a ~2-hour run. Branch protection (flipped after this PR merges): required context `oxalpha-review`, strict, `enforce_admins` — **`main` becomes PR-only** (direct pushes rejected: the required status never ran on them — this mechanically closes the H3551 process finding F9). §4 human approval adapted to the single-author constraint (self-approval impossible): gate binds admin merges, review requests flag security/production paths, the merge act is the recorded approval. Design doc rewritten to REQUIRED state (§3/§4/§6/§7).

- **OxAlpha review gate — shadow mode LIVE (H3551 activation ruling)** (OxAlpha `zai-coding-plan/glm-5.3-flash`, 03-09-2026, MG «flip on» on the [gate @DECIDE](https://github.com/gasyoun/Uprava/blob/main/GTD_NEXT_ACTIONS.md)). Design §6 rollout steps 1–2 executed: new stdlib scope matcher [`scripts/gate_needs_review.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/gate_needs_review.py) (include scripts/review-api/js/review-tests/workflows/css + Nilakantha `.py`, exclude data/docs/tei/pages/reports/votes/markdown; 17 classifier fixtures, `--selftest` in CI dispatch) and the report-only shadow workflow [`.github/workflows/oxalpha-gate.yml`](https://github.com/gasyoun/CommentaryStrategies/blob/main/.github/workflows/oxalpha-gate.yml) (`pull_request` + `workflow_dispatch`: computes scope via the API, posts/updates one `<!-- oxalpha-gate-shadow -->` comment naming exactly which files the gate would cover, never blocks, not a required check). Steps 3–4 — flipping `oxalpha-review` to required plus the §4 human-approval ruleset — remain a **dated, human-owned flip on 17-09-2026** (two-week shadow per design §6), gated on wiring the real OxAlpha verdict source first; until then a required `neutral` check would wedge merges. Design doc §6 status block updated.

## [1.27.0] - 2026-09-03
### Fixed

- **review-api draft saves are compare-and-set (H3551)** (OxAlpha `zai-coding-plan/glm-5.3-flash`, 03-09-2026). `putDraft()` in [review-api/src/drafts.js](https://github.com/gasyoun/CommentaryStrategies/blob/main/review-api/src/drafts.js) enforced its optimistic-versioning contract with a read-check-write across two awaited D1 statements, so two concurrent PUTs carrying the same expected version both read `version=N`, both wrote `version=N+1`, and both answered 200 — the first save was silently lost while the reviewer's UI reported success. The version check now lives inside the single write statement D1 executes atomically (expected-0 upsert guarded by `WHERE drafts.version=0`; expected>0 `UPDATE … WHERE version=?`), and 0 changed rows returns 409 with the current remote draft. Regression tests in [review-api/test/worker.test.js](https://github.com/gasyoun/CommentaryStrategies/blob/main/review-api/test/worker.test.js) reproduce the overlap (failed `200,200` before the fix) and cover the re-save-after-409 UPDATE path. Found by the H3551 OxAlpha 30-day retrospective review, slice #167.
### Added

- **OxAlpha 30-day retrospective code review — evidence report + future-gate design (H3551)** (OxAlpha `zai-coding-plan/glm-5.3-flash`, 03-09-2026). [reports/OXALPHA_30D_CODE_REVIEW_2026-08-26.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/OXALPHA_30D_CODE_REVIEW_2026-08-26.md): ten risk-ranked executable-code slices from the fixed 26-07..25-08-2026 window (#167 #170 #159 #183 #185 #178 #182 #175 #194 #181), each with independent Standards and Spec verdicts, exact base/head SHAs, exclusions, and a zero-unsupported-findings ledger — outcome: 0 P0, 1 P1 (review-api draft lost-update, fixed by [#214](https://github.com/gasyoun/CommentaryStrategies/pull/214)), 1 latent P2 (per-sarga submit vs 68-sarga server contract), 6 P3 hardening notes, 1 process finding (window work landed as direct `ai-wip` pushes to main). Canonical adapter bootstrap merged as [#213](https://github.com/gasyoun/CommentaryStrategies/pull/213). Wave 3 ships [docs/OXALPHA_STATUS_GATE_DESIGN_2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/OXALPHA_STATUS_GATE_DESIGN_2026.md) — executable-path matching, independent `oxalpha-review` status check (pass/evidence-backed-fail/neutral, never silent pass), extra human approval for security/production paths, rollout+rollback — **design only; no workflow, protection rule, or required check enabled**. Pointer stub at [docs/reviews/OXALPHA_RETROSPECTIVE_CODE_REVIEW_26-08-2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/reviews/OXALPHA_RETROSPECTIVE_CODE_REVIEW_26-08-2026.md).
- **Canonical GitHub issue-tracker adapter (H3551 Wave 0)** (OxAlpha `zai-coding-plan/glm-5.3-flash`, 03-09-2026): [docs/agents/issue-tracker.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/agents/issue-tracker.md) (gh-CLI conventions, PR intake OFF), [docs/agents/triage-labels.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/agents/triage-labels.md) (five-role vocabulary), [docs/agents/domain.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/agents/domain.md) (single-context domain-docs layout); Agent skills block added to [CLAUDE.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/CLAUDE.md); canonical labels `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human` created on GitHub (`wontfix` already existed).<!-- H3551 -->

## [1.26.3] - 2026-09-02
### Added

- **Drain H3778 — C3 pilot: 20-stanza born-structured JSON annotations for Sundara 1, model II** (Sonnet 5 `claude-sonnet-5`, 02-09-2026). [docs/ROADMAP_2026H2.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ROADMAP_2026H2.md) Workstream C, C3 — extends [C0.2](https://github.com/gasyoun/CommentaryStrategies/blob/main/ramayana-leonov/C0_SPECIMENS_SUNDARA1.md)'s 10-stanza specimen to 20 in the D2-decided model II (two-tier hybrid), assembled directly as JSON rather than retrofitted from prose: new [data/sundara1_pilot_c3_20.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/sundara1_pilot_c3_20.json), built by [`scripts/build_c3_sundara1_pilot.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_c3_sundara1_pilot.py), with the review packet at [ramayana-leonov/C3_PILOT_SUNDARA1_20.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/ramayana-leonov/C3_PILOT_SUNDARA1_20.md). Tier-1 print glosses reuse C0.2's already-calibrated wording verbatim for stanzas 1/3/6/7/8/10 and add four new ones (16/18/19/20) condensed from the same vetted tier-2 note (no new philological claim). Tier-2 digital notes are the existing Leonov/Kostina apparatus (`data/leonov_own_notes.json`, 14/20 stanzas already annotated). The C3 "parallel Govindarāja/Tilaka glosses" item reuses the existing prior-art segmenter [`scripts/extract_yellow_sargas.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/extract_yellow_sargas.py) (H268 WS-C2, pratīka + content-anchor verified, 0.887/0.931 precision) instead of a fresh hand-rolled parser — an earlier ad-hoc regex attempt in this same drain mis-segmented on real scan artifacts (duplicate/merged verse markers) and was discarded once the calibrated tool was found. Roadmap: two C3 checkboxes ticked; the third (Leonov/Kostina review) stays open with `{gate: human:leonov,kostina}`; the three data-gated Workstream-D/v1.0-carryover items (Gasparov-50, CLR contact, Averintsev/Losev) get explicit `{gate: data:…-not-acquired}` / `{gate: external:…}` annotations instead of silent open boxes; dated header bumped (was undated, tripping `roadmap_index_check`) and the `Uprava/ROADMAP_INDEX.md` Updated cell corrected from `—` to `02-09-2026` in a separate Uprava commit. Translation/interpretation of the Govindarāja/Tilaka layer into Russian is explicitly left to the C3 review step, not attempted mechanically.

## [1.26.2] - 2026-08-30
### Added

- **Drain A05 — B6 repo-side: tracked-binary census gate + rights triage for release assets** (OxAlpha `opencode/z-ai/glm-5.3-flash`, 29-08-2026, [PR #210](https://github.com/gasyoun/CommentaryStrategies/pull/210)). The «Большие `.docx/.pdf` — в релизы» checkbox's agent-executable half, done without inventing the rights act its own text routes to Дорожка C. The 29-08 census (magic-byte + extension detection, stdlib) confirms the 26-08 measurement: 8 tracked binaries, 20.9 MB, of which mechanically release-eligible today — **zero**; new stdlib tool [`scripts/release_binaries.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/release_binaries.py) classifies each (rights / timing / build-input in `VERDICTS`), snapshots the census to [data/binary_census.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/binary_census.json) (`--emit`, derive-don't-store), gates CI against silent regrowth (`--check`: a new tracked binary without a verdict reds the «Corpus integrity» job until it is classified and re-censused in one PR — the H2832/H3558 discipline becomes enforced rather than remembered), and provides a guarded `upload` path (dry-run by default, owner allowlist mandatory, the `rights` class never passes without `--rights-cleared`, i.e. a permission letter actually held by the owner). The full triage — both third-party scans (kazansky_1987.pdf 19.7 MB, 02_Lidova_31-66.pdf 0.4 MB) stay human decisions, the LP print master and three Tronsky article drafts await publication-timing/co-author consent, the two pandoc references are build inputs that stay in git — plus the owner's ~10-min-per-file upload прогон live in [docs/BINARY_RELEASES.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/BINARY_RELEASES.md). Verified: gate green on the clean tree and red (exit 1) on a probe tracked binary; upload dry-run plans correctly and hard-denies the rights class; `validate.py` 6049 files PASS. The publication decisions and the actual upload remain with the owner; the roadmap checkbox is ticked with that honest split note.

- **Radial + timeline panels of strategy evolution in `visualizations.html`** (OxAlpha `opencode/z-ai/glm-5.3-flash`, 29-08-2026, [PR #209](https://github.com/gasyoun/CommentaryStrategies/pull/209)). The §5.3 v1.0 carry-over «Radial / timeline визуализации эволюции стратегий» closes: panel 06 draws each corpus's publisher span on a 1940–2020 axis, panel 07 places the six corpora on chronologically ordered polar spokes with radius = IAST % (rings 25/50/75/100) and a dashed polyline joining the dated corpora in time order. Chronology is grounded only in what the corpus itself asserts — span ranges from [data/RIGHTS.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/RIGHTS.md) (Kalyanov 1950–1996, Vassilkov/Neveleva 1987–2005) and the handwritten essays' Ladomir subtitles (Grintser 2006, Erman 2009); Syrkin (no edition dates on file) and Leonov/Kostina (ongoing translation) render as dashed/hollow *undated* marks with a note, never with an invented year. Both panels live in the generator [`scripts/build_visualizations.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_visualizations.py) (constants `YEARS`; derive-don't-store, CI parity gate holds) and both react to the filter chips (`drawTimeline`/`drawRadial` in `sync()`; page note now says seven panels). Verified: rebuild byte-stable, `validate.py` 6044 files PASS, headless Playwright smoke on real Chart.js 4.4.1 — 6 span bars (2 flagged undated), 6 spokes + polyline + 2 «—» year labels, chip toggle cascades to both new panels, zero console errors.

- **Drain A05 — B6 repo-side: Zenodo release metadata parity + owner deposit runbook** (OxAlpha `opencode/z-ai/glm-5.3-flash`, 29-08-2026). The Zenodo checkbox's agent-executable half, done without inventing the human act of depositing: (1) `.zenodo.json` carried version `1.2.0` — the CFF version, not a release version — while `CITATION.cff` and the git tags lived at `v1.26.1`; fixed to `1.26.1` and its rights `notes` now also declare the Vālmīki layer (CC BY 4.0, Palaniappan grant per `data/valmiki_PERMISSION.md`), owed at deposit time. (2) New stdlib gate [`scripts/check_release_meta.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/check_release_meta.py) enforces `CITATION.cff` ↔ `.zenodo.json` version parity plus a structural minimum (title/license/version/creators-with-ORCID/date-released), wired into the CI corpus job; git-tag comparison degrades to a WARNING/SKIP where tags aren't fetched, so the gate never becomes a phantom in shallow checkouts and never false-fails the legal release-commit-before-tag interval. (3) New owner runbook [docs/ZENODO_DEPOSIT.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ZENODO_DEPOSIT.md): one-time GitHub–Zenodo integration, concept-DOI-vs-version-DOI citing rule, SemVer-mapped versioning, the three-layer license split, post-deposit DOI wiring, and the explicit do-not-deposit list (`kazansky_1987.pdf` stays a rights act, Дорожка C). The deposit itself (zenodo.org account, ~15 min via the runbook) and DOI backfill into `CITATION.cff`/README remain with the owner; the roadmap checkbox is ticked with that honest split note.
- **Drain — interactive translator filters in `visualizations.html`** (OxAlpha `opencode/z-ai/glm-5.3-flash`, 28-08-2026, [PR #207](https://github.com/gasyoun/CommentaryStrategies/pull/207)). The last §5.3 v1.0 carry-over closed: the page now carries a filter strip — one chip per translator plus a master «все» chip — acting on all five panels at once. Bubble/radar/scatter toggle via Chart.js `setDatasetVisibility`; the Kazansky stacked bar is type-indexed (datasets A/B/V/G, not translators), so its `labels`+`data` are rebuilt from the same `D` on every toggle (derive-don't-store, no duplicated copy); the SVG heatmap redraws with active columns only. The filters live in the generator [`scripts/build_visualizations.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_visualizations.py), not in hand-edited HTML — CI's `git diff --exit-code` parity gate holds. Verified: generator output's `__DATA__` payload byte-identical to the previous build, `validate.py` 6044 files PASS, and a headless Playwright smoke on real Chart.js 4.4.1 (chip hides the translator on all four Chart.js panels and the heatmap; master clears and restores everything; kaz data round-trips exactly from `D`; zero console errors). The same pass truth-pass-ticked two stale C2 checkboxes in [docs/ROADMAP_2026H2.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ROADMAP_2026H2.md) — «Привязать эпитеты к построфным CTS-URN» (half-done in PR #203, honest split note) and «Свести IAST-леммы с sources/leonov_notes.json» (done in PR #203; counts re-verified on disk before ticking: 45 lemmas → 15 entries, 24 attestations).

- **Drain B3 — TEI supplementary-data declaration in Article 3** (OxAlpha `opencode/z-ai/glm-5.3-flash`, 28-08-2026). [articles/article3_nilakantha.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/article3_nilakantha.md) gains a «Дополнительные материалы» section declaring the machine-readable corpus as supplementary data: [tei/leonov.xml](https://github.com/gasyoun/CommentaryStrategies/blob/main/tei/leonov.xml) named explicitly, plus the five edition exports (kalyanov, vassilkov, erman, grintser, syrkin), all CTS-URN-addressed, four-axis `@ana`-marked and RelaxNG-valid (TEI P5 4.12.0, H3558), with the rights line pointing at [data/RIGHTS.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/RIGHTS.md). Physical attachment to the submitted manuscript stays at submission time per the roadmap's own priority note; for Article 4 (JAOS, unwritten) the block's carry-over is recorded in `.ai_state.md`. [docs/ROADMAP_2026H2.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ROADMAP_2026H2.md) B3 checkbox ticked with the split note.

- **Drain A04 — B2: crosswalk from CTS-URNs to samskrtam.ru parallel-corpus IDs** (OxAlpha `opencode/z-ai/glm-5.3-flash`, 28-08-2026). The B2 checkbox's "data-gated — нужны их ID" premise dissolved on inspection: the corpus is the org's own [samskrtam.ru parallel corpus](https://samskrtam.ru/parallel-corpus/), and its anchor IDs are public in the page HTML. New [`scripts/samskrtam_map.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/samskrtam_map.py) (derive-don't-store, stdlib-only, `--emit`/`--check`) derives a mapping for every note URN → [`data/samskrtam_id_map.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/samskrtam_id_map.json): **300 notes → 244 mapped · 6 anchor-missing · 50 not-in-corpus** (Syrkin's upanishads are outside the corpus). Anchor schemes verified against real HTML, not assumed: Ramayana kanda V carries verse-level `id="<sarga>.<verse>"` (its page is live though unlinked from `index_ramayana.html`), Ramayana I–III and all 18 Mahabharata parvas carry chapter-level `id="chapter_<n>"`; the six `anchor-missing` rows are honest findings, not mapper failures — suspect sample addresses surfaced by the corpus acting as control (Rām. I sarga 80 vs CE's 77; Rām. V 31.44 absent from the live page; Mbh. VI adhy. 115/120 beyond the page's `chapter_111`; Mbh. XVIII adhy. 6 vs CE's 5). Two operational findings recorded in the artifact's provenance: samskrtam.ru soft-404s (a missing page serves the corpus landing page with HTTP 200, exactly 33 857 bytes — HEAD checks prove nothing on this server), and the corpus pages' chapter splits diverge from critical-edition numbering. `samskrtam_map.py --check` wired into the CI corpus job; optional `samskrtam_ref` / `samskrtam_url` fields documented in [`data/commentary_schema.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/commentary_schema.json); README corpus table + reproducibility section updated; [docs/ROADMAP_2026H2.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ROADMAP_2026H2.md) B2 ticked with the owner-side residual (address reconciliation against the printed editions).

- **Drain — Contribution guidelines for indologists** (OxAlpha `opencode/x-preview-f-free`, 28-08-2026). [`CONTRIBUTING.md`](https://github.com/gasyoun/CommentaryStrategies/blob/main/CONTRIBUTING.md) rewritten from the 9-line universal stub into the indologist onboarding doc: path A — how to add a new translator (seven steps: `data/<t>_full.json` → 50-note gold markup → `translator` enum extension in `data/commentary_schema.json` → `scripts/profile_translator.py` → `scripts/build_pages.py` → the handwritten HTML essay); path B — how to mark up one note per the four axes (all enum values plus the canonical traps: realia belong to axis 2 `V`, never `B`; axis-4 canon is `P/K/D` with no `C`, per [docs/AXIS4_KD_DECISION.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/AXIS4_KD_DECISION.md); CTS URN derived, not invented, via `scripts/derive_urn.py`); what `scripts/validate.py` checks locally and in CI; the rights rules (no full translation texts, no protected scans). Closes the last §5.2 carry-over of v1.0 in [docs/ROADMAP_2026H2.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ROADMAP_2026H2.md) («Перенесено живым»).

- **H3558 — Lane-A slice-5 residuals: real RelaxNG validation and the IAST crosswalk** (Opus 5 `claude-opus-5`, 26-08-2026). New [`scripts/validate_tei_rng.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/validate_tei_rng.py) runs `xmllint --relaxng` over `tei/*.xml` against a real tei_all (schema via `--schema` / `$TEI_ALL_RNG` / `schema/tei_all.rng`; SKIP + exit 0 when `xmllint` or the schema is absent, so it never turns into a phantom gate). The schema is deliberately **not** vendored — 1.1 MB of foreign RNG is the same ballast class as the web dumps below. The first real run against tei_all 4.12.0 found that every exported file was invalid: `listAnnotation` is reachable only through `model.standOffPart`, i.e. only inside `<standOff>`, never inside `<text>/<body>` — an error `ElementTree` cannot see in principle. New field `iast_crosswalk` on epithet entries of [`data/ramayana_epithets.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/ramayana_epithets.json), emitted by the generator (`load_crosswalk` / `attach_crosswalk` in [`scripts/parse_formulas.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/parse_formulas.py)), never by hand: 45 IAST lemmas harvested from Kostina's book-V notes in [`sources/leonov_notes.json`](https://github.com/gasyoun/CommentaryStrategies/blob/main/sources/leonov_notes.json), all 45 resolving to a valid CTS-URN through the same `derive_urn.derive()`, matched to books 1–2 epithets by normalised Russian gloss → **15 entries, 24 attestations**; `grep -c 'urn:cts' data/ramayana_epithets.json` 0 → 24. The link is **lemmatic, not referential** — `attested_urn` says where the Sanskrit lemma is attested in book V, not where the Russian article stands in books 1–2 (`dhīmān` is attested at 5.1.3 of Hanumān, while «мудрый» in books 1–2 stands with Bharata, Viśvāmitra, Kuśa and Manu); field names were chosen so the address cannot be misread as the article's own. Documented in [ramayana-leonov/EPITHET_LAYER.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/ramayana-leonov/EPITHET_LAYER.md).

- **H3551 (OxAlpha) — CommentaryStrategies 30-day risk-ranked code review and future independent review gate: execution-ready five-layer plan staged** (OxAlpha (x-preview-f-free), plan authored 26-08-2026 by Codex Sol (gpt-5.6-sol)). [Plan index](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/PLAN_COMMENTARYSTRATEGIES_OXALPHA_CODE_REVIEW_HARDENING_2026Q3.md) fixes the 30-day window, ten-slice risk cap, independent Standards/Spec passes, evidence-only P0/P1 repair contract, canonical GitHub adapter, and an inactive future status-gate design.

- **H3346 — Q4.1 Type-D pilot concordance on the linkid library** (OxAlpha `opencode/x-preview-f-free`, 26-08-2026). First Type-D `commentary-citation` dataset built end-to-end through [sanskrit-util](https://github.com/sanskrit-lexicon/sanskrit-util) v0.10.0's linkid builders/validator (H3341): [`scripts/build_typed_link_sundara_concordance.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_typed_link_sundara_concordance.py) harvests √root citations from the 68-file lexical layer, accepts a tail only if it already exists in the [WhitneyRoots mw_roots inventory](https://github.com/gasyoun/WhitneyRoots/blob/main/crosswalk/mw_roots.json) (reuse-don't-mint; 89 off-inventory citations skipped and counted, never minted), emits 258 rows as `root:<SLP1>` ↔ `commentary:sundara-lexical:V.<s>.<v>` ([TSV](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/typed_link_sundara_concordance.tsv) + [JSONL](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/typed_link_sundara_concordance.jsonl), all records 0-error on `linkid_validate_link_record`), dedups against Leonov/Kostina's own 1058 notes with word-boundary-aware citation matching (156 unique / 102 verse-overlap / 0 root-overlap — [report](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/typed_link_sundara/dedup_vs_1058_report.md)), and renders the human gate via the shared csl-pyutil emitter (sheet_id `commentarystrategies-sundarakanda-typed-link-q41`, V9 manifest + screening + V13 identity gate; [sheet](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/typed_link_sundara/commentarystrategies-sundarakanda-typed-link-q41_review.html)). **No store write has happened or can happen before the vote**: `--apply-decisions` refuses unvoted/partial decisions files and writes only the confirmed-tier TSV/JSONL; apparatus stores untouched. Resolution note: [data/typed_link_sundara_concordance.README.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/typed_link_sundara_concordance.README.md) (registered per-repo per TYPED_LINK_ID_GRAMMAR §5 D2b; kosha manifest deferred to Q2.1).

### Changed

- **H3558 — TEI notes moved to `<standOff>`; tracked web dumps unpinned from the index** (Opus 5 `claude-opus-5`, 26-08-2026). [`scripts/export_tei.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/export_tei.py) now emits `<TEI><teiHeader/><standOff><listAnnotation>` instead of `<text><body><listAnnotation>`; all six `tei/*.xml` regenerated (300 notes) and all six now validate green against TEI P5 4.12.0 tei_all, where before this pass none did. 31 tracked css/js/image files (≈ 1.8 MB) under `*_files/` were detached from the index (`git rm --cached`) and closed by a `*_files/` rule in `.gitignore`; the two parent saved `.html` pages **stay tracked** — `extract_leonov_notes.py` and `build_book_apparatus.py` read them, so a fresh clone renders them unstyled by design. History was **not** rewritten (`filter-repo` + force-push is a separate decision, not taken here), and the 20 MB `tronsky-XXX/sources/kazansky_1987.pdf` half of that roadmap item is re-classified as a rights act, not a mechanical move.

- **H3003 — v1.0 roadmap archived, v2.0 truth-passed** (Opus 5 `claude-opus-5`, 26-08-2026). `docs/ROADMAP.md` (v1.0, 2026-05-10, 14 open / 32 done) `git mv`→ [archive/ROADMAP.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/archive/ROADMAP.md) with a tombstone at the old path — two independent witnesses said it was superseded (`ROADMAP_2026H2.md` L3 «Заменяет», `README.md` «Прежний пятифазный план»), and six of its 14 open items were verified shipped-but-unticked against disk (`ci.yml` Corpus-integrity job, `validate.py`, `data/commentary_schema.json`, `build_visualizations.py`). [docs/ROADMAP_2026H2.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ROADMAP_2026H2.md) gains a dated header, the promised «Перенесено из v1.0» section (five live carry-overs: indology CONTRIBUTING, interactive filters + radial/timeline in `visualizations.html` — both proven absent — Аверинцев, Лосев), and a status section re-sorting all 12 open v2.0 items by **who can unblock them** (A agent-doable 4 · B waiting on an artefact 2 · C human act 3+3), each with a measurement. Recorded as a proven **negative**: the axis-4 hybrid gloss that `.ai_state.md` still reads as live was already retracted 02-07-2026 — probe run, no edit made. Five referrers repointed (README, `docs/GEMINI.md` ×2, `docs/CLR_INTERFACE_STUDY.md`, `tronsky-XXX/1_README.md`). No new five-doc `/ask` set: the 14-08 review-platform programme is Class 3 and untouched.

## [1.26.1] - 2026-08-25
### Fixed

- **H3498 — lemma typos fixed, H3492 texts propagated to the print layer** (Fable 5 `claude-fable-5`, 25-08-2026). `data/lexical/ch3.json` `lemma_iast` V.3.5 `bhujagācārita`→`bhujagācarita`, V.3.12 `vasvokaṣārā`→`vasvokasārā` (verse forms), same fix on their aggregate twins. H3492's rewrites had reached only `chN.json`: `build_sarga_apparatus.py` prefers the aggregate twins in `data/sundara_commentary_to_add.json`, so the apparatus still showed the old texts. New [`scripts/sync_grintser_pass_book.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/sync_grintser_pass_book.py) `--chapter N --handoff h3492` (generalised H2833 sarga-1 sync) landed 31 twins (12+7+6+6; ledgers `book_sN_audit.json`). Rebuilt `data/apparatus/sarga_02–05.{json,html}` and `data/book/sundarakanda_print_master.md` (also picks up the H2833 sarga-1 texts, unrebuilt since 16-08). Remaining `MW:` inline in the apparatus = the 7 `reject`/`park` cards only.

## [1.26.0] - 2026-08-25
### Changed

- **H3492 — Grintser lexical-note conventions applied to Sundara sargas 2–5** (Fable 5 `claude-fable-5`, 25-08-2026). The H2833 conventions ([docs/LEXICAL_NOTE_STYLE_GRINTSER_2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/LEXICAL_NOTE_STYLE_GRINTSER_2026.md)) reached sarga 1 only; sargas 2–5 audited 0 clean. 37 `note_ru` rewritten in `data/lexical/ch2.json`…`ch5.json` (every `keep`/`edit` card; `reject`/`park` untouched, lemma/shloka fields untouched). Audit `clean` 0→14/16, 0→10/13, 0→7/8, 0→6/7 — all 7 residuals are `reject`/`park`; sarga 1 unchanged at 58/51. Applier generalised: [`scripts/apply_grintser_pass.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/apply_grintser_pass.py) `--chapter N --handoff h3492`. Patches, before/after ledgers and the report: [data/lexical/style_pass_h3492/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/lexical/style_pass_h3492) ([REPORT.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/lexical/style_pass_h3492/REPORT.md)). Derived `data/apparatus/` not rebuilt in this PR.

## [1.25.0] - 2026-08-24


### Changed

- **H2820 — CLAUDE.md truth-pass** (Grok 4.6 `grok-4.6`, 16-08-2026). Dated
  header, what/run/don't (edit JSON not generated `tei/`/`pages/`; no
  checkbox review sheets), primer + DANGER_FACTS pointers. AGENTS.md twin
  regenerated.
## [1.24.0] — 2026-08-16

Corpus-truth reconciliation at source (H2872) plus the H2809 footnote
review-gate change, which was under [Unreleased] and ships in this tag.

### Changed

- **H2809 — edition-footnote generator no longer stamps `review_required` on mechanically checkable claims (Grok 4.6 `grok-4.6`).** [`scripts/build_edition_footnotes.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_edition_footnotes.py) used to set `review_required: true` on every candidate, which is why the H1685 sheet carried 839 variant-reading cards that a locate-both-readings check already decides. New cards take [`scripts/footnote_review_required.py`](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/footnote_review_required.py): default false, true only for `ASSEMBLY-GATE` (Leonov/Kostina edition-note overlap), `VAR-NO-TEXT` / `VAR-UNLOCATED`, `ABS-BORDERLINE`, or `ABS-NO-EVIDENCE`. The HTML builder skips the checkable ones rather than minting another sheet. Frozen H1685 sample (`data/analysis/h1685_adjudication/evidence.json`, 26-07-2026): **1013 → 61** `review_required` (−952, 94 %); of 839 variants, 793 `VAR-OK` + 5 `VAR-NULL` drop, 41 assembly-gate stay. Command: `python scripts/footnote_review_required.py --frozen-sample`. Existing book notes and the v1 sheet are not rewritten.
### Fixed

- **H2872 — corpus truth reconciled at source: the 17,863 composition, the 241 remainder, and every conflicting translator statistic (Fable 5 `claude-fable-5`).** Every published figure reproduced from the lowest committed source — the hash-pinned SamudraManthanam canonical JSONL (frozen 20-06-2026, state `0e3460b`) — with a lineage verdict per discrepancy: [docs/CORPUS_TRUTH_RECONCILIATION_17863.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/CORPUS_TRUTH_RECONCILIATION_17863.md) + machine table [data/analysis/corpus_truth_reconciliation.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/corpus_truth_reconciliation.json). Headline verdicts: Кальянов **7 424 confirmed exact**; В–Н **5 574 provably includes 1 685 notes of «XII(б). Мокшадхарма»** against its own canonical 9-book list (which yields 3 885 committed); Эрман 758 → committed 776; Гринцер 2 245 contradicts its own essay table (2 220) and the committed 2 157; Сыркин 1 621 vs committed 1 605 in 26 works; остаток **241 UNRESOLVED** with an evidence-bounded candidate composition 139 (XII-2017) + 82 (Rāmāyaṇa V online). The Erman book-VI imprint is **resolved as М.: Ладомир, 2009** from the committed digitization header (three conflicting variants — «М.: Наука, 1977», «СПб.: Наука, 2009», «М.: Ладомир» — collapsed to one; [articles/article1_vya.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/article1_vya.md) bibliography and both HTML pages corrected; Кальянов edition range 1950–1992 → 1950–1996 per committed anchors). The unresolvable March-2026 rubric contradictions (Васильков «текстология» 3,4 %/7,7 %; Эрман «термин» 40,2 %/27,8 %) stay on the pages as **explicitly dated snapshot values** with pointers to the reconciliation — never silently re-picked. Regression gate: [scripts/corpus_truth_census.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/corpus_truth_census.py) `--check` wired into CI (fails on census drift, on any surface re-asserting a retired value, and on live recount divergence when the sibling corpus is present).

## [1.23.0] — 2026-08-16

Goldman PDF extraction bake-off and the sarga-1 apparatus collation (H2832).
Both entries were first written into the `[1.22.0]` section, which was already
tagged and does not contain this work; they live here so tag and contents agree.

### Fixed

- **H2832 — the verse-number join to Goldman was wrong on every single row, and 73 authored notes name the wrong volume (Opus 5 `claude-opus-5`).** Goldman & Goldman translate the **Baroda critical edition**; our apparatus follows the southern vulgate, and the two series drift **+1 to +21 within sarga 1 alone**, never resynchronising — so `collate_sarga01.json`'s "83 matched verses" were coincidences of number, not of text. Rebuilt as a monotone step map over 19 lemma anchors, every row banded `measured` / `interpolated` / `carried` so a reader can tell a measurement from a carried-forward guess: [scripts/goldman_apparatus_collate_aligned.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/goldman_apparatus_collate_aligned.py). Separately, **73 authored notes citing `Goldman 1984`** give page numbers that belong to **Goldman & Goldman 1996, volume V** — verified against five printed pages (302, 303, 304, 309, 471), and the notes themselves say «Голдмены» in the plural while 1984 is Robert Goldman's solo volume I. That figure is now measured rather than asserted: [scripts/goldman_citation_census.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/goldman_citation_census.py) counts **736** raw occurrences repo-wide and **296** in [data/apparatus/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/apparatus) (148 JSON + 148 rendered HTML), collapsing to **73** distinct authored notes once the generated `sarga_NN.json` twins and the HTML render are discounted — the first draft of this entry said "445 occurrences / ≈222 notes", which was wrong on both the count and the locus. The year is left unchanged pending a human ruling on the citation form; the finding, the evidence and the two open decisions are in [docs/GOLDMAN_SARGA01_APPARATUS_DIVERGENCES_2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/GOLDMAN_SARGA01_APPARATUS_DIVERGENCES_2026.md).

### Added

- **H2832 — the Princeton Goldman PDFs measured instead of guessed at, and the sarga-1 collation repaired (Opus 5 `claude-opus-5`).** Inventory of the three Yandex.Disk shares (1907 / 27 / 7 objects; all seven Princeton volumes, md5-identical across two of them) → [data/goldman/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/goldman). The text-layer probe is the headline: volume V carries a **complete, instant, useless** layer — 1 657 294 characters, **0 IAST diacritics, 0 Devanagari**, produced by Acrobat Paper Capture, which re-encodes `ā ṇ ṣ ḥ` as punctuation debris (`svabhāvavihitaiḥ` → `svabhiivavihztaif!,`) and damages the surrounding ASCII too. Five engines on one fixed 10-page sample, gold on three: **Tesseract `-l eng`** wins among the cheap ones (CER 0,0283 · WER 0,1062 · 4,6 s/page) but returns zero diacritics; model vision is the only engine with IAST at all (201/201 recall) and its honest figure is not CER 0 (it *is* the gold) but **0,7–3,0 % folded-token disagreement** with Tesseract; `eng+san` adds 12 Devanagari characters to the whole sample and 25 % to the clock. Verdict, table and the "printed page = PDF page − 19" constant: [docs/GOLDMAN_PDF_EXTRACTION_BAKEOFF_2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/GOLDMAN_PDF_EXTRACTION_BAKEOFF_2026.md). No extracted page text or image enters the repo (© 1996 Princeton UP) — only inventories, metrics and the verse join; `.gitignore` hardened accordingly.

## [1.22.0] — 2026-08-16

### Fixed

- **H2883 — the published gating sheet stated pre-final numbers, and the generator's own labels disagreed with what it emitted (Opus 5 `claude-opus-5`).** [nilakantha_licence_46.html](https://gasyoun.github.io/vote/sheets/nilakantha_licence_46.html) — the page a human actually votes on — said `точность 92,1 % (152 из 165)` on all 14 reject cards, `152 строки` in the subtitle, and `100 % точности автотипизации (151 из 151)` on the sample cards, while the shipped register is **151 rows over 165 hits (91.5 %), 149 auto + 2 hand**; its filter labels read `(13)` and `(1)` for groups that hold 14 and 2. Fixed at the source rather than in the output: every count and percentage in [scripts/build_licence_register_review_sheet.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_licence_register_review_sheet.py) is now **derived from the loaded register/reject tables at render time** — button text, subtitle, filter labels and the agent-screened count alike — so the figures cannot outlive the data again. The docstring's "44 in all / 13 rejected / 1 kept / 151 auto-typed" is corrected to the 14 + 2 + 30 = 46 cards over 149 auto rows the run actually emits, and the sheet republished. The register itself is untouched: it is the verified artifact.
- **The build report's title contradicted its own body.** Line 1 read "152 tradition-attested Pāṇini deviations" while the body, the data, the changelog and the landing commit all say **151**.

### Added

- **H2883 §8.1 — the `pratīka` field of the H1324 row shape is measured *not* mechanically recoverable, and the shape claim is amended rather than left standing (Opus 5 `claude-opus-5`).** H1324 §2 specified `locus, pratika, commentator, defense_term, deviation_type, quote`; the shipped 15-column schema carries five of those six and has no `pratika` under any name, so *the form actually being defended* is recoverable only by reading the quote. Measured over all 151 rows: the pratīka marker `इति` occurs in **41 (27.2 %)**, 11 of those inside a citation formula (variant reading, sūtra, authority, gloss), leaving **30 (19.9 %)** as an upper bound; the tightest defensible rule recovers **11 (7.3 %)** and at least **3 of those 11 are wrong** — MBh 12.305.38 yields the *sūtra*, MBh 12.272.19 and MBh 9.1.1 yield the *verse's own opening pratīka* rather than the defended form. The structural reason: Nīlakaṇṭha's `इति` most often announces the verse he is commenting on, not the word he is licensing, and no rule separates the two jobs. Recorded as an open question with the two routes that would settle it (mūla-verse join, or a 151-row hand pass) rather than backfilled — guessing it is the named fail condition. Consumers join on `deviation_term_sa`.

## [1.21.0] — 2026-08-16

## [1.20.0] - 2026-08-16

### Added

- **H2833 — lexical-note conventions derived from Grintser's verbatim corpus and applied to all of sarga 1 (Fable 5 `claude-fable-5`).** Ten writing rules counted, not assigned, over 2,157 verbatim Grintser verse notes (Rām. I–III `comm*` segments) + his 462-entry glossary: zero lemma repetition in 1,534 IAST-bearing notes, «Букв.:»/«букв.:» case by position and always with a colon, compounds hyphenated in the citation form with **zero** «X + Y» morpheme sums, zero inline MW/Apte citations, all 270 cross-references concrete. Guide with the numbers and the answers to all six ballot-point-19 questions: [docs/LEXICAL_NOTE_STYLE_GRINTSER_2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/LEXICAL_NOTE_STYLE_GRINTSER_2026.md); profiler [scripts/profile_grintser_note_style.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/profile_grintser_note_style.py) + conformance audit [scripts/audit_lexical_grintser_conventions.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/audit_lexical_grintser_conventions.py). Applied as 116 source-JSON edits (56 ch1 cards + 55 book-aggregate twins + 5 base-note fixes) via idempotent [scripts/apply_grintser_pass_ch1.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/apply_grintser_pass_ch1.py) / [scripts/sync_grintser_pass_book_s1.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/sync_grintser_pass_book_s1.py); before/after page [data/analysis/grintser_pass_h2833_diff.html](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/grintser_pass_h2833_diff.html); sarga-1 ballots rebuilt. Independent DeepSeek Flash second reading of all 58 cards: 55 agree / 3 minor, all three accepted and fixed — [docs/LEXICAL_CH1_DEEPSEEK_COLLATION_2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/LEXICAL_CH1_DEEPSEEK_COLLATION_2026.md). Goldman collation deferred to H2832 (OCR not yet done), stated explicitly.

### Fixed

- **Five phantom or mis-aimed «см. примеч. к … (Гринцер)» references removed from the sarga-1 book aggregate (Fable 5 `claude-fable-5`).** Verified against the verbatim Grintser corpus: I.1.16, I.1.1, II.114.3 do not exist; I.1.8, I.1.25, I.1.28 discuss different subjects. Only III.48.10 (Amarāvatī), II.40.24 (Meru), I.45.18 (Mandara) survived verification and are now cited concretely.
- **H2860 — the Nīlakaṇṭha licence register is built: 151 tradition-attested Pāṇini deviations over all 24,694 ṭīkā-bearing shlokas (Opus 5 `claude-opus-5`).** Every row carries locus (human `MBh 12.284.141` + addressable `P12_U03_A284_S141`), commentator, `defense_term`, `deviation_type` and a quotation; 149 types derived mechanically from the grammatical noun Nīlakaṇṭha names beside the licence word, 2 assigned by hand, 14 further hits rejected as the *ārṣa* homonym with a written reason each. Precision **91.5 %**, hand-checked over **all 165 hits rather than a 30-row sample**. New: [data/licence_register/commentary_licence_register_nilakantha.tsv](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/licence_register/commentary_licence_register_nilakantha.tsv) + `.jsonl`, the per-parvan density census [nilakantha_parvan_density.tsv](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/licence_register/nilakantha_parvan_density.tsv), the audit trail [nilakantha_licence_rejected.tsv](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/licence_register/nilakantha_licence_rejected.tsv) + [nilakantha_hand_rulings.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/licence_register/nilakantha_hand_rulings.json), the 178-row combined table folding in the 27 Gītā probe rows with their multi-commentator agreement column, and the re-runnable [scripts/build_licence_register_nilakantha.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_licence_register_nilakantha.py). Report: [reports/COMMENTARY_LICENCE_REGISTER_NILAKANTHA_2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/COMMENTARY_LICENCE_REGISTER_NILAKANTHA_2026.md).

### Fixed

- **The Nīlakaṇṭha scraper was silently dead and would have written an empty corpus (Opus 5 `claude-opus-5`).** [sanatana.in](https://sanatana.in/mahabharata/) retired `listing/getParvaByPage/{parva}?page={N}`, but left it returning **HTTP 200 with a one-byte body** — and `scrape_parva()` reads an empty page as "end of parvan", so a re-run would have produced a valid, empty, successful-looking JSONL. [nilakantha_parser.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/mahabharata-nilakantha/nilakantha_parser.py) now scrapes through the live `listing/getUpaparvaWindow/{parva}?center={P##_U##}` JSON endpoint, enumerating upaparvan ids from `/mahabharata/Moola/` — 107 requests instead of ~1,700, and the restored scrape reproduces the 11-07-2026 census **exactly** (83,971 shlokas, 24,694 with ṭīkā, all 18 per-parvan pairs identical). The dead path is kept behind `--legacy-endpoint`, documented as dead.

## [1.19.2] - 2026-08-16
### Added

- **H2864 лист голосования по остатку смешанной письменности (Opus 5
  `claude-opus-5`)** — 90 неразрешённых мест из H2831 лежали markdown-отчётом, а
  против markdown-списка нечем проголосовать. Лист опубликован на хабе:
  <https://gasyoun.github.io/vote/sheets/h2864_translit_residue.html>. Форма
  вопроса переработана: 45 слов — это не 45 решений, поэтому впереди **три
  карточки-правила** (таблица русской практической транскрипции с 10 примерами ·
  две её спорные строки — слоговое ṛ и анусвара ṃ · объём: чинить ли служебные
  поля), и только за ними 21 карточка по слову. Скрининг снял ещё 5, из них две —
  находка о собственном сканере: реконструкции `*bʰruH-` и `*medъ` смешивают
  письменности **нормативно**. Генераторы:
  [build_translit_residue_cards.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_translit_residue_cards.py) ·
  [build_translit_residue_sheet.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_translit_residue_sheet.py).

### Fixed

- **CI «Review platform contracts» был красным на `main` с 15-08** и остался бы
  незамеченным: браузерные проверки сверялись с английскими подписями, которые
  H2830 перевёл на русский («1 из 127 решено» вместо «1/127 complete»,
  «офлайн (черновик)» вместо «offline»). Обе проверяют *состояние*, а не текст,
  поэтому теперь читают класс `status-offline` и число, а не литеральную копию.
- Манифест портала пересобран: он по построению записывает **предыдущую**
  ревизию (сам коммитится тем же коммитом), поэтому `--check` краснеет после
  каждого коммита в исходники. Разобрано в
  [issue #176](https://github.com/gasyoun/CommentaryStrategies/issues/176) —
  здесь только починка, не устранение ловушки.
- `validate.py` больше не проверяет gitignored-папку `review/`: листы общего
  эмиттера самодостаточны и не несут design-system-маркеров этого репозитория.

## [1.19.1] - 2026-08-16
### Added

- **H1324 feasibility probe — a register of tradition-attested Pāṇini deviations is a GO, and cheaper than the handoff assumed (Opus 5 `claude-opus-5`).** Probed the licence vocabulary (`ārṣa`/`आर्ष`, `chāndasa`/`छान्दस`, `pramāda`) against two sources: GRETIL's four-commentary Bhagavadgītā TEI (1.74 M chars, IAST) and this repo's own committed Nīlakaṇṭha ṭīkā on the Nalopākhyāna and Rāmopākhyāna (Devanāgarī). **31 of 31 hand-checked hits are genuine licence-claims — 100 % precision against a ~30 % NO-GO floor.** Three findings reshape the build: (1) `pramāda` scores **0 of 56** (it always carries the moral "heedlessness" sense), so the narrow vocabulary is not a precision/recall trade-off but simply correct; (2) the handoff's headline claim that Nīlakaṇṭha "exists ONLY as page scans" was **already false when written** — the 11-07-2026 scrape recorded in [NILAKANTHA_VULGATE_CENSUS.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/mahabharata-nilakantha/NILAKANTHA_VULGATE_CENSUS.md) covers 83,971 shlokas with 24,694 carrying ṭīkā, so the entire OCR fork dissolves; (3) locus alignment, feared as "where an unbudgeted project dies", costs **nothing**, because the ṭīkā is stored interleaved with its verse. Produced all 27 Gītā rows in the target shape rather than the single row the probe asked for, 8 of them independently attested by two or three commentators at the same verse. Report: [reports/COMMENTARY_LICENCE_REGISTER_FEASIBILITY_2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/COMMENTARY_LICENCE_REGISTER_FEASIBILITY_2026.md); dataset: [data/licence_register/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/licence_register); build handoff minted as H2860.

## [1.19.0] - 2026-08-15
### Changed

- **H2829/H2830 разбор бюллетеня песни 1 (Opus 5 `claude-opus-5`)** — 17 из 19
  замечаний Костиной/М.Г. из
  [votes/sarga.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/votes/sarga.md)
  закрыты. Ключевое: примечания яруса 1 больше не одна строка `raw_text` —
  проза переводчика, служебные пометки редактора (493) и машинные заготовки
  (114, из них 18 незаполненных) разведены в данных и по-разному показаны;
  легенда пяти слоёв ездит внутри бюллетеня; санскрит в прозе набирается
  курсивом по диакритике; у каждого примечания сквозной номер и якорь;
  «Источник» ведёт на Cologne (925 ссылок); шрифтовой стек выбран по покрытию
  IAST (Georgia не покрывала ретрофлексы). Ответ по пунктам:
  [docs/SUNDARA_BALLOT_REVIEW_RESPONSE_SARGA01.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/SUNDARA_BALLOT_REVIEW_RESPONSE_SARGA01.md).

### Fixed

- **H2831 гигиена транслитерации (Opus 5 `claude-opus-5`)** — один замеченный
  `saketakodDālakа` оказался классом: 643 места смешанной письменности по всему
  корпусу примечаний, 553 исправлено, 90 выписано в отчёт как требующие
  человеческого прочтения. Новый
  [scripts/translit_hygiene.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/translit_hygiene.py)
  (`--check` годится как гейт CI) чинит по транслитерационной, а не визуальной
  карте и разрешает спорные буквы по самому корпусу.
- Согласование числительных в сносках об изданиях: было «(2 шлок)» при любом
  числе, стало «(2 шлоки)» / «(5 шлок)».

## [1.18.0] - 2026-08-14
### Added

- **H2736 review platform (Codex GPT-5)** — официальный GitHub Pages-портал
  Костиной для всех 68 песней: общий прогресс, revision-scoped local/offline
  resume, единый JSON и явная финальная отправка. Общий vanilla-JS/CSS клиент
  заменяет 68 встроенных копий логики; manifest/build-check детерминирован.
- Free-only Cloudflare Worker/D1 слой: GitHub OAuth с state+PKCE, allow-list,
  HttpOnly session + CSRF, optimistic draft versions и GitHub App raw-submission
  PR. Ни браузер, ни Worker не могут писать schema-v2 ledger; отсутствие Free
  account/secrets закрывает hosted path, оставляя локальный экспорт рабочим.
- Строгий raw validator, транзакционный идемпотентный importer, компактная
  очередь разногласий с reject-veto и versioned policy gate (agent auto-apply
  только при preregistration и lower 95% bound ≥0.95). Playwright desktop/mobile,
  Worker failure matrix и обязательный CI закрепляют V1–V14.

## [1.17.1] - 2026-08-14
### Added

- **W1 Flash IAA on unlabeled Leonov/Kostina notes** (H2677, Grok 4.6
  `grok-4.6`) — the six IAA sources are already the gold 300 (0 unlabeled).
  Remainder: 1058 notes from
  [data/leonov_own_notes.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/leonov_own_notes.json)
  labelled with first-party `deepseek-v4-flash` (thinking off + `json_object`)
  into
  [data/iaa/flash_w1/leonov_own_flash.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/iaa/flash_w1/leonov_own_flash.json)
  (1058/1058 schema-valid, $0.559, 1/1059 API errors on the first smoke).
  Gold `*_full.json` / `*_markup_50.json` SHA-256 unchanged.
  Driver: `python scripts/run_blind_iaa_pass.py --remainder`. JSONL every call.
  Inventory:
  [data/iaa/H2677_UNLABELED_INVENTORY.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/iaa/H2677_UNLABELED_INVENTORY.md).
  Report:
  [data/iaa/flash_w1/H2677_W1_CS_REPORT.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/iaa/flash_w1/H2677_W1_CS_REPORT.md).

## [1.17.0] - 2026-08-11

### Fixed

- **Tier-2 assembly gate could not hold two reviewers** (H2574, Opus 5
  `claude-opus-5`) — ruling R1 gives the final book assembly TWO gatekeepers
  (Leonov **and** Kostina), but
  [data/apparatus/gate_ledger.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/apparatus/gate_ledger.json)
  kept one record per apparatus note with `reviewer` as a *field*, merged with
  `entries.update(...)`. Whoever voted second would have silently **erased** the
  first reviewer's verdict, and Cohen's κ between the two gatekeepers was not
  computable because only one verdict ever survived on disk. New schema **v2**
  ([scripts/gate_ledger.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/gate_ledger.py))
  nests one verdict per reviewer under `verdicts`; v1 upgrades losslessly (all
  126 Leonov verdicts of 2026-07-11 preserved verbatim, `ts` included).
  Registered as [#160](https://github.com/gasyoun/CommentaryStrategies/issues/160).
- **The second gatekeeper's ballot failed validation outright** — a dry-run of
  Kostina's votes on sarga 1 died with `decisions on non-votable (tier-1) notes`
  listing **126 ids, none of them tier-1**.
  [build_sarga_apparatus.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_sarga_apparatus.py)
  set `votable=False` on any gated note and
  [apply_apparatus_decisions.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/apply_apparatus_decisions.py)
  trusted that flag; the apply side now recomputes eligibility intrinsically
  (`layer != "tier1"`), and the builder suppresses the control only for the
  reviewer who already voted. On a rebuild of sarga 1 a second reviewer had
  **1 live card out of 127**; now 127.

### Added

- **Leonov-aware per-reviewer ballots** —
  `build_sarga_apparatus.py <N> --reviewer "Костина"` writes
  `sarga_NN_kostina.html/.json`: a colleague's recorded verdict is shown on the
  card (blue plaque, their `edited_note` as the text under discussion) while the
  control **stays live**, so the second gate is independent, not a rubber stamp.
  Reviewer-scoped `localStorage` key, `reviewer` stamped into the exported
  payload and download filename (attribution no longer rests on a `--reviewer`
  flag typed hours later). A build without `--reviewer` is explicitly read-only.
- **[scripts/gate_reviewer_agreement.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/gate_reviewer_agreement.py)**
  — inter-reviewer agreement on the assembly gate: overlap, raw agreement,
  Cohen's κ with bootstrap 95% CI, accept/edit/reject confusion, and every
  disagreeing note id grouped by layer as an editorial worklist. κ machinery is
  imported from
  [scripts/compute_iaa_kappa.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/compute_iaa_kappa.py)
  (H1469 — same estimator, 2 000 resamples, seed 20260724) so the two IAA
  surfaces cannot drift. With one reviewer on record it reports the gate as
  **incomplete** rather than inventing a κ.
- **[scripts/gate_ledger_selftest.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/gate_ledger_selftest.py)**
  — 30 checks over the v1→v2 upgrade, non-erasure of a colleague's verdict,
  legitimate own re-voting, conflict detection (`accept` vs `edit` counts as
  disagreement), colleague-vs-own control suppression, and unanimous-reject vs
  split-verdict handling. `--require-agreement` makes disagreement a hard error
  for callers that want the gate to stop; by default both verdicts are kept side
  by side and **never** auto-resolved — picking a winner is an editorial act.

## [1.16.1] - 2026-08-01
### Added

- **A07 / roadmap §4.2: study of Corpus Latino-Rossicum interface**
  (Sonnet 5 `claude-sonnet-5` + Grok 4.5) —
  [docs/CLR_INTERFACE_STUDY.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/CLR_INTERFACE_STUDY.md):
  search modes (word-form/lemma, Quodvis/Omnia), ILS RAS team, Kazansky typology
  cross-link, Next.js/TanStack Query stack, no public REST API; pair-pagination
  and search prototype remain contact-gated. Ticks
  [docs/ROADMAP.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ROADMAP.md)
  §4.2 first checkbox.

## [1.16.0] - 2026-07-28

### Added

- **H1761 (C1): редакционные правила примечаний Сундараканды + читательский
  контракт** (Fable 5 `claude-fable-5`) —
  [ramayana-leonov/COMMENTARY_GUIDELINES.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/ramayana-leonov/COMMENTARY_GUIDELINES.md):
  12 операционных правил модели II (длина двухрегистровая: глосса ≈ медиана
  Гринцера 86 зн. / контрастив до ≈ 310 зн. Леонова; IAST ≈ 12 %; «букв. …»;
  контраст-первое цитирование Тилака→Бхушана→Широмани→Таттвадипика; ссылки
  «см. примеч. к III.x.y» + «перевод не опубл.»; эпитет при первом вхождении;
  сноска «в критическом издании (Барода) отсутствует»; «ср. также …»; опущения
  единым маркером; «волевое решение переводчика»; шабда-аланкары опционально) —
  каждое с провенансом § 3 роадмапа и флагом [ратифицировать] до подписи
  Леонова/Костиной; чек-лист Костиной (11 пунктов); абзац читательского
  контракта для предисловия переводчика (§ 4). Плюс исправлена устаревшая
  строка D2 в [docs/ROADMAP_2026H2.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ROADMAP_2026H2.md)
  (⚠️ ОТКРЫТО → ✅ РЕШЕНО 01-07-2026: модель II), обе галочки C1 закрыты.

## [1.15.1] - 2026-07-28

### Fixed

- **Errata к v1.15.0 — две доли внутри H1685-шага 8 были посчитаны на глаз, а не
  из данных** (Opus 5 1M `claude-opus-5[1m]`). Исправлено по
  [repairs.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/h1685_adjudication/repairs.json):
  происхождение целей перепривязки **16 / 8**, а не 15 / 9 (±2-поиск / книжный
  поиск); причина отказа **18 / 6**, а не 17 / 7 (лемма только в других саргах /
  неоднозначна внутри сарги). Все итоги (29 починено, 58 отказано, 87 всего,
  24 + 5 по классам) были и остаются верны — разошлись только внутренние доли.
  Уточнено и утверждение о парковке WS-3b: карточек, живущих только в
  `ch{N}.qa_removed.json`, семь, но починка была ровно у одной
  (`V.11.12|rājīvanetri`), она и была бы молчаливым холостым ходом. Правка
  разнесена по §9 отчёта, changelog, `.ai_state.md`, комментарию в
  [issue #56](https://github.com/gasyoun/CommentaryStrategies/issues/56),
  [PR #120](https://github.com/gasyoun/CommentaryStrategies/pull/120), описанию
  релиза и строке GTD.

## [1.15.0] - 2026-07-28

### Added

- **H1685 шаг 8: ремонт механически исправимого остатка адъюдикации —
  предложение на 29 карточек из 87** (Opus 5 1M `claude-opus-5[1m]`).
  [scripts/h1685_repair.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/h1685_repair.py)
  → [data/analysis/h1685_adjudication/repairs.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/h1685_adjudication/repairs.json).
  Перепривязка 24 из 48 битых якорей (только внутри той же сарги: 16 целей от
  поиска ±2, 8 — единственное книжное попадание леммы в своей сарге) +
  раскле́ивание 5 текстовых порч (`viमāna`, `экувেṇī`, `марша&нīя`, `dolce`,
  `version`). Отказано 58: 18 якорей уводят в другую саргу (научное
  утверждение, не ремонт), 6 неоднозначны внутри сарги, 34 `edit` — правка
  ссылок/атрибуций/регистра, то есть редакторский акт. `--apply` не запускался:
  ворота §8 закрыты до голосования человека. Раздел §9 отчёта
  [docs/SUNDARAKANDA_QUEUE_ADJUDICATION_H1685_2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/SUNDARAKANDA_QUEUE_ADJUDICATION_H1685_2026.md).

## [1.14.0] - 2026-07-27

### Added

- **H1685 (ruling В2): агентная адъюдикация всех воротных очередей Сундараканды —
  1889/1889 вердиктов с процитированными доказательствами**
  ([H1685](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H1685-Opus_CommentaryStrategies_sundarakanda-queues-b2-adjudication_26.07.26.md),
  Opus 5 1M `claude-opus-5[1m]`). Отчёт:
  [docs/SUNDARAKANDA_QUEUE_ADJUDICATION_H1685_2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/SUNDARAKANDA_QUEUE_ADJUDICATION_H1685_2026.md).
  Восемь скриптов `scripts/h1685_*.py` + `build_h1685_spotcheck_sheet.py`; данные в
  [data/analysis/h1685_adjudication/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/analysis/h1685_adjudication).
  Итог: accept 1733 · edit 39 · reject 43 · park 26 · flag_anchor 48. Из 838 карточек,
  уже имевших вердикт Sonnet 5, адъюдикатор согласился с 825 и пересмотрел 13.
  **Порог отсутствий измерен, а не назначен:** восстановление известных пар
  конкорданса 600/600, разделение полное (306 из 307 заявленных отсутствий ниже p1
  распределения заведомо присутствующих) — тем самым выполнен шаг «нечёткое
  глобальное назначение», помеченный в `data/edition_comparison/README.md` как не
  сделанный. Найдено: 31 выдуманная этимология/атрибуция в лексике (пять
  перепроверены прямо по `dic_mw.jsonl`: `vimada` — значение перевёрнуто, `vāyasa`,
  `karṇikāra`, `koka`, `śātakumbha`), 48 битых якорей (для 10 названа конкретная
  целевая шлока), карточка на несуществующем стихе 5.41.34 и два молчаливых
  столкновения ключей, которые дали бы «accept» без записи.
- **Слепой стратифицированный лист проверки адъюдикатора** —
  `commentarystrategies-h1685-adjudication-spotcheck_review.html`: 133 карточки
  вместо 1889 (−93 %), 9 страт риска, размер выборки выведен из условия
  «нижняя граница Уилсона 95 % при чистой страте = n/(n+z²) ≥ 0.80» ⇒ n = 16.
  Вердикты адъюдикатора и прежнего судьи на карточках скрыты намеренно.

### Changed

- **`apply_phase2_decisions.py` больше не штампует чужие вердикты именем
  человека-рецензента.** Если файл решений несёт `gated_by`, стамп берётся оттуда
  (для H1685 — `агент-адъюдикатор Opus 5 1M …, Wilson-gated`); без ключа поведение
  прежнее. Ложный провенанс в постоянной гейт-записи — это тот самый
  «reconstructed-as-recovered» мислейбл, который запрещён org-правилами.

### Fixed

- **Реестр листов занижал человеческую очередь по сноскам в двадцать раз:** 51
  против фактических 1013 карточек (лист склеивает `candidates` 51 +
  `single_verse_absences` 123 + `variant_reading_candidates` 839). Лексический лист
  наоборот завышен: «611+7» дважды считает 7 припаркованных WS-3b, в листе 611.
  Строки [REVIEW_SHEETS_INDEX.md](https://github.com/gasyoun/Uprava/blob/main/REVIEW_SHEETS_INDEX.md)
  исправлены; занижение заведено отдельным integrity-issue.

## [1.13.2] - 2026-07-26

### Changed

- **A21+A22: P/K/D convergence reframed, Paribok-taxonomy mislabel stripped
  ([H1378](https://github.com/gasyoun/Uprava/blob/main/handoffs/archive/H1378-Fable_CommentaryStrategies_a21-a22-convergence-reframe-axis4-wording_20.07.26.md),
  Fable 5 `claude-fable-5`).** Both Nīlakaṇṭha manuscripts (RU v4 + EN translation v3, in
  lockstep) now carry the canonical `AXIS4_KD_DECISION.md` §2 provenance: the P/K/D scale
  is the project's operational note-depth scale, built on the model of Paribok's tripartite
  distinction of *terms* but not identical to it. The I–IV → P/K/D bridge is stated as a
  stipulative, definition-derived mapping; §4.1 discloses the Nīlakaṇṭha-side percentages
  as a re-expression of the type I–IV distribution (not independent coding); the abstract
  now leads with the selection-divergence result and demotes «Парибок описывает
  универсальные типы» to a hypothesis pending blind independent coding. Selection
  divergence / functional inversion untouched. Table 1/2 «Парибок» column headers renamed
  «Код P/K/D» / "P/K/D Code"; RU/EN table parity re-verified mechanically (30/30, 16/16).
  The defective «Парибок 2011» bibliography entry is deliberately NOT touched — it stays
  behind the §5 book-check gate. Readiness scores left at 4/5 (a human decides any move).

## [1.13.1] - 2026-07-24

### Changed

- **A19 manuscript: fold H1469 κ into §2.3 / §7.5** (agent follow-up). Measured human×LLM
  agreement (axis_2 κ=0.648, axis_4 κ=0.521, n=300) replaces the aspirational «≥85 %»
  validation sentence; §7.5 no longer claims IAA is unmeasured. Also: table captions
  renumbered 1→2→3 in document order; bibliography «Арааньяканда»→«Араньяканда»; cover
  letter «Мāрцис»→«Марцис»; §2.2 transliteration-convention sentence.

## [1.13.0] - 2026-07-24

### Added

- **H1469 — axis_2 / axis_4 blind second-annotator IAA (Cohen's κ) on the 300-note gold.**
  Pre-registered gate (`data/iaa/PRE_REGISTRATION_H1469.md`), Pass B = DeepSeek Chat
  (`deepseek-chat`) over all six `*_markup_50.json` samples via `annotate_batch.py`,
  stdlib scorer `scripts/compute_iaa_kappa.py` (bootstrap CI seed 20260724). Headline:
  axis_2 κ = **0.648** [0.571–0.719] agr 77.7 %; axis_4 κ = **0.521** [0.430–0.608]
  agr 77.0 %. Roadmap ≥0.7/≥85 % target not met — closed as honest finding (D2/H453);
  96–100 % of disagreements are protocol-ambiguity (V/G and P/K/D depth), not random
  coder error. Report: [`data/EVAL_RESULTS.md`](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/EVAL_RESULTS.md); A19 IRR @DO
  marked resolved in `articles/SUBMISSION_READINESS_A19.md`; B5 roadmap items ticked.

## [1.12.2] - 2026-07-21

### Fixed

- **One canonical 17 863 corpus-composition statement across the article series
  (H1377, C7 cross-paper numeric-drift repair).** The «17 863 примечаний» total was
  attributed to six translators in A19/A21/A22/A23 while A24 §1 correctly states five
  attributed sub-corpora (17 622) + 241 unattributed records, with Леонов (≈ 1 040)
  a separate ongoing source outside the total. Adopted A24 §1 as canonical in the new
  [docs/CORPUS_COMPOSITION_17863.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/CORPUS_COMPOSITION_17863.md)
  and repaired: A19 (RU abstract, EN Summary, §2.1 lead-in + table now summing to
  17 622 with Леонов below the total, §7 sample-vs-corpus sentence), A23 (§2.1, §2.3),
  A24's Приложение III caption (both the inline copy and the stale standalone
  [tronsky-XXX/Appendix_III.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/tronsky-XXX/Appendix_III.md),
  the latter also resynced to the post-Kostina-fold table values), the A21/A22 series
  footnote, M02's skeleton (now cites the canonical doc), and
  [articles/SUBMISSION_READINESS_A19.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/SUBMISSION_READINESS_A19.md)'s
  false "internally consistent" certification. The 241-record reconciliation itself
  stays an open data task; the 300-note sample remains correctly 50 × six translators.

## [1.12.1] - 2026-07-14

### Fixed

- **Aligner bugs found while regenerating the MBh apparatus with the akṣara-level
  aligner (H830, [PR #101](https://github.com/gasyoun/CommentaryStrategies/pull/101)).**
  Two real bugs in the H776-shared aligner/loader code, both regression-verified
  against the already-published Sundarakāṇḍa apparatus with zero regressions:
  - `collapse_loci_aksara` (`scripts/spike_helayo_align.py`) fragmented one locus
    into two duplicate-pointing loci whenever the critical and vulgate witnesses
    disagreed on word-boundary placement for sandhi-joined compounds. Fixed by
    merging consecutive loci that share an identical non-empty string on one side.
  - `iso15919_to_iast` (`scripts/compare_editions_mbh.py`) never implemented the
    vocalic-r/l normalization its own docstring already promised — ISO-15919's
    combining-ring-below spelling has no Unicode canonical-equivalence to IAST's
    precomposed dot-below forms, so every `r̥`/`l̥` in the BORI critical text
    silently mismatched the vulgate's `ṛ`/`ḷ` (~1000+ occurrences/parva).

### Changed

- **MBh apparatus (all 18 parvas) regenerated with the H776 akṣara-level aligner
  (H830, [PR #101](https://github.com/gasyoun/CommentaryStrategies/pull/101)),
  superseding the char-level version built at H784/H802/H804.** Book-level totals
  unchanged (regression-verified exact match). Total apparatus loci 142,283 →
  298,930 — a real ~2.1x increase not fully explained by the two fixes above;
  flagged as an open question for a human ruling in the H830 handoff, not shipped
  as fully understood.

## [1.12.0] - 2026-07-12

### Added

- **Akṣara-level Gotoh aligner + footnote wiring (H776, [PR #98](https://github.com/gasyoun/CommentaryStrategies/pull/98)).**
  ADOPT ruling given directly by MG. `scripts/spike_helayo_align.py` gained `syllabify()`
  (maximal-onset IAST akṣara segmentation), `gotoh_aksara()`, `collapse_loci_aksara()`,
  `align_aksara()` — reuses the existing char-level `sub_score`/`_NEARMAP` as a nested
  per-syllable scoring engine, so the near-equivalence matrix applies inside a syllable too.
  Verified fix for the spike's two named problem cases (5.3.11, 5.3.19 — spurious/garbled
  adjacency loci from insertion/deletion next to a substitution); byte-identical on cases
  already clean at char level. Book-wide: 865→839 clean-variant verses, 2106→**1664**
  apparatus loci (21% fewer/cleaner). `scripts/build_edition_footnotes.py` gained a new
  `variant_reading` candidate kind (839 candidates with real competing readings — this layer
  existed but never reached the footnote review gate before); review HTML updated to render
  it. `compare_editions.py`'s book-level bucketing regression-verified untouched (git diff
  empty). Scoped to the Rāmāyaṇa Sundarakāṇḍa footnote pipeline; the MBh apparatus (18
  parvas, char-level) was not regenerated with the new aligner — follow-on, not this pass.

## [1.11.0] - 2026-07-12

### Added

- **MBh edition-apparatus review-gate verified against BORI App. I (H810, [PR #96](https://github.com/gasyoun/CommentaryStrategies/pull/96)).**
  Independent verification of the H784/H802/H804 `structural_absence`/`vulgate_extra_adhyayas`
  flags against the BORI critical edition's own apparatus criticus (App. I star-passages,
  bombay.indology.info/mahabharata/apps/) — the actual print apparatus in electronic form, not
  a reconstruction. New `scripts/verify_mbh_apparatus_against_print.py`: 4-gram character
  Jaccard on despaced canon strings + inverted index (word-token Jaccard and plain
  `SequenceMatcher.ratio` both tried first and rejected — see script docstring). Results:
  2969/14581 (20.4%) structural_absence flags confirmed (9.8% ≥0.5, 4.7% ≥0.7, 3.2% ≥0.9);
  233/5552 (4.2%) extra-adhyaya verses confirmed. ~20% is the expected, meaningful outcome —
  see `data/edition_comparison_mbh/PRINT_VERIFICATION_REPORT.md` for full interpretation.

## [1.10.0] - 2026-07-12

### Added

- **MBh edition-apparatus rollout complete — all 18 parvas (H804, [PR #92](https://github.com/gasyoun/CommentaryStrategies/pull/92)).**
  Completes the rollout begun at H784 (Vanaparva pilot) and continued at H802 (Virataparva):
  ran the same `compare_editions_mbh.py` + `build_edition_apparatus.py` pipeline for the
  remaining 16 parvas via a new batch driver, `scripts/run_all_mbh_parvas.py`. All 16 ran with
  zero errors; every parva's vulgate verse count matched
  [NILAKANTHA_VULGATE_CENSUS.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/mahabharata-nilakantha/NILAKANTHA_VULGATE_CENSUS.md)
  exactly except anushasanaparva and shantiparva, both fully explained by the census's own
  documented "231 empty-mula records" filter (230+1=231, exact accounting). 119,552 new
  apparatus loci; **142,283 total apparatus loci across the complete 18-parva Mahābhārata
  rollout**. Data: `data/edition_comparison_mbh/<parva>/`. Rights posture (bulk verbatim text
  gitignored/local-only per parva; only aggregates + short excerpted apparatus loci
  committed) held for all 16.

## [1.9.1] - 2026-07-12

### Added

- **MBh edition-apparatus rollout — Virataparva (parva 4, H802, [PR #88](https://github.com/gasyoun/CommentaryStrategies/pull/88)).**
  Continuation of H784: same `compare_editions_mbh.py` + `build_edition_apparatus.py`
  pipeline, no script changes. 1824 critical vs 2270 vulgate verses (vulgate count matches
  the independent census exactly). 48 identical / 1652 variant / 124 critical-only. 570
  vulgate-only (464 true structural absence / 106 reworded). Variant apparatus: 1285 clean
  pairs → 4032 loci across 67 adhyayas. Data: `data/edition_comparison_mbh/virataparva/`.
  Rights posture (bulk verbatim text gitignored/local-only, only aggregates + short loci
  committed) confirmed standing for the rest of the 18-parva rollout.

## [1.9.0] - 2026-07-12

### Added

- `mahabharata-nilakantha/nilakantha_parser.py`: новая подкоманда **`scrape`** — полный
  скрейпер корпуса Нилакантха-вульгаты (Bhāratabhāvadīpa) с [sanatana.in/mahabharata](https://sanatana.in/mahabharata/)
  по всем 18 парванам (эндпоинт `getParvaByPage`, адресация P/U/A/S из `id` div.shloka,
  мула + ṭīkā в Devanagari+IAST → JSONL, дисковый кэш, вежливый rate-limit). Старые функции
  `parse_nilakantha_commentary`/`devanagari_to_iast` и LMS-режим (подкоманда `lms`) сохранены.
  Кэш и полный JSONL gitignored (права на сторонний текст — публикация гейтится
  `/publish-safety-check`). Разблокирует MBH fitted-index адъюдикатор для проверки цитат PWG/MW.

- **MBh edition-apparatus comparator + Ванапарва-пилот (H784, [PR #84](https://github.com/gasyoun/CommentaryStrategies/pull/84)).**
  Новый `scripts/compare_editions_mbh.py` — обобщение `compare_editions.py` (Рамаяна
  Сундараканда) на Махабхарату: BORI-critical loader (ISO-15919 `MBh{NN}.txt`) + Нилакантха-
  вульгата loader, id-схема `parva.adhyāya.śloka` (та же форма, что у Рамаяны — `verse_key()`
  в `build_edition_apparatus.py` не потребовал изменений). `build_edition_apparatus.py`
  обобщён CLI-флагами (`--input/--outdir/--title/--work-label/--other-key/--chapter-label`);
  дефолты воспроизводят исходный Сундара-прогон байт-в-байт (865/2106/66, перепроверено).
  Пилот Ванапарва (parva 3): 10316 крит. vs 11859 вульг. (вульгата сверена с census — совпадает);
  296 идентичных · 8520 вариантных · 1500 только-крит.; вариантный аппарат — 6442 чистых пары →
  **18699 loci** по 299 адхьяям. Данные: `data/edition_comparison_mbh/vanaparva/`. Bulk
  verbatim-текст (`critical_only_and_variants.json`, `significant_absences.json`) остаётся
  gitignored/local-only (права BORI); коммитятся только агрегаты + короткие loci аппарата.
  Остаток 17 парв — тот же скрипт, инженерия готова.

## [1.8.5] - 2026-07-11

### Fixed

- README: счёт книжного аппарата обновлён 788 → **897 нот яруса-2** (+ 1058 яруса-1) с as-of-датой
  11-07-2026 и ссылкой на kosha-манифест — число 788 стояло без даты с эпохи Фазы-1 и вводило в
  заблуждение. Найдено прогоном /artifact-propagate по аппарату; эпистемический осадок аппарата
  зарегистрирован тем же прогоном ([SanskritLexicography PR #328](https://github.com/gasyoun/SanskritLexicography/pull/328):
  GAPS §12 стихи 2/28 · ASSUMPTIONS §7 финальность редакции · DEAD_ENDS §8 OCR-маршрут H370).

## [1.8.4] - 2026-07-11

### Added

- [docs/MANUAL.meta.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/MANUAL.meta.md) —
  метадок операторского справочника: провенанс ([PR #55](https://github.com/gasyoun/CommentaryStrategies/pull/55)),
  таблица ревизий, бэклог живых разделов §5/§8 ([PR #69](https://github.com/gasyoun/CommentaryStrategies/pull/69)).

### Changed

- **Сквозная разводка тройки ролевых руководств** (Fable 5 `claude-fable-5`, PRs
  [#66](https://github.com/gasyoun/CommentaryStrategies/pull/66)–[#74](https://github.com/gasyoun/CommentaryStrategies/pull/74)):
  ссылки + правила синхронизации добавлены во все точки входа — MANUAL §1/§8, README,
  CLAUDE.md (sync-правило для агентов), GEMINI.md (Quick orientation),
  COMMENTARY_ROADMAP (у статуса «на ратификацию»), PHASE2_METHOD, PHASE2_SUNDARA_HANDOFF
  (с precedence-note) и четыре остальных книжных дока единым блоком-указателем;
  попутно двум докам добавлены отсутствовавшие датированные заголовки.
  Вне репозитория (для истории): FEATURES_INDEX J14 освежён
  ([SanskritLexicography PR #325](https://github.com/gasyoun/SanskritLexicography/pull/325)),
  аппарат зарегистрирован в kosha-манифесте ([kosha PR #43](https://github.com/gasyoun/kosha/pull/43)).

## [1.8.3] - 2026-07-10

### Added

**H533 — operator runbook guide for M. Gasuns** (Fable 5 `claude-fable-5`)
- [docs/GASUNS_SUNDARAKANDA_GUIDE.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/GASUNS_SUNDARAKANDA_GUIDE.md) —
  третье ролевое руководство, завершающее тройку (Леонов H497, Костина H517), в
  операторском регистре: критический путь до сдачи ~07-08-2026 (блокеры → шаги),
  порядок голосования четырех листов «от короткого к длинному», параллельный запуск
  рулингов §8 с действующими дефолтами, правило эскалации молчунам, календарная
  прикидка, карта делегирования «только МГ / агентная сессия». Не дублирует
  [docs/MANUAL.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/MANUAL.md)
  (справочник) и [issue №56](https://github.com/gasyoun/CommentaryStrategies/issues/56)
  (чек-лист) — только последовательность и логика решений. Метадок:
  [docs/GASUNS_SUNDARAKANDA_GUIDE.meta.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/GASUNS_SUNDARAKANDA_GUIDE.meta.md).

## [1.8.2] - 2026-07-10

### Added

**H517 — non-technical onboarding guide for E. Kostina** (Fable 5 `claude-fable-5`)
- [docs/KOSTINA_SUNDARAKANDA_GUIDE.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/KOSTINA_SUNDARAKANDA_GUIDE.md) —
  руководство-близнец леоновского под роль первого комментатора / литредактора:
  ее четыре задачи из [issue №57](https://github.com/gasyoun/CommentaryStrategies/issues/57)
  пошагово (ратификация редполитики §3 · судьба ~427 помет `***[Е. Костина]***`,
  блокирующих верстку · статус «Анатолий» · сборочный гейт с Леоновым), общие
  механические разделы параллельны леоновским. Метадок:
  [docs/KOSTINA_SUNDARAKANDA_GUIDE.meta.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/KOSTINA_SUNDARAKANDA_GUIDE.meta.md).

### Changed

- [docs/LEONOV_SUNDARAKANDA_GUIDE.meta.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/LEONOV_SUNDARAKANDA_GUIDE.meta.md):
  бэклог №3 (вычитка Костиной) отменен решением МГ 10-07-2026 в пользу
  собственного руководства Костиной; введено парное правило — общие разделы двух
  руководств редактируются одним коммитом.

## [1.8.1] - 2026-07-10

### Added

**H497 — non-technical onboarding guide for M. Leonov** (Fable 5 `claude-fable-5`)
- [docs/LEONOV_SUNDARAKANDA_GUIDE.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/LEONOV_SUNDARAKANDA_GUIDE.md) —
  большое русское руководство «что, почему и как» для переводчика без технической
  подготовки: два яруса аппарата и двойной гейт по-человечески, его четыре задачи из
  [issue №58](https://github.com/gasyoun/CommentaryStrategies/issues/58) пошагово,
  механика скачивания и локального открытия интерактивных страниц/листов голосования
  (включая `decisions.json` = «переслать письмом, не открывать»), GitHub с нуля,
  словарик, раздел «что в репозитории Вам НЕ нужно» (научный этаж отфильтрован).
  Метадок: [docs/LEONOV_SUNDARAKANDA_GUIDE.meta.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/LEONOV_SUNDARAKANDA_GUIDE.meta.md).

### Fixed

- Имя переводчика: Максим (М.) Леонов — исправлены «А. Леонов» в
  [docs/MANUAL.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/MANUAL.md)
  и «Михаил» в
  [ramayana-leonov/C0_COVER_LETTER.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/ramayana-leonov/C0_COVER_LETTER.md);
  тексты issues №57/58 поправлены на GitHub.

## [1.8.0] - 2026-07-07

### Added

**H276 (session 1) — lexical-layer judge pass, batch-3 quality residues, batch-aware gate apply** (Fable 5 `claude-fable-5` orchestration, Sonnet 5 `claude-sonnet-5` ×15 judge/draft agents ≤3-wide)
- **Lexical judge pass over the full print-bound layer** (611 notes, 67 chapters): §3.4 rubric with
  `contrastive_value` → `lexical_value` (etymology/term/hapax = 2, transparent gloss = 0) and a
  deterministic lemma-in-verse `anchor_precheck` (315 exact / 185 stem / 111 absent) —
  [scripts/lexical_judge_prep.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/lexical_judge_prep.py),
  [JUDGE_BRIEF.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/lexical_judge/JUDGE_BRIEF.md),
  [scripts/lexical_judge_merge.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/lexical_judge_merge.py).
  Verdicts: **keep 492 / flag_anchor 45 / reject 32 / edit 23 / park 19**; ranked interactive gate
  sheet [commentarystrategies-sundarakanda-lexical_all68_review.html](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/lexical_judge/commentarystrategies-sundarakanda-lexical_all68_review.html)
  ([scripts/build_lexical_review_html.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_lexical_review_html.py));
  the judge ranks, the human gates — every note keeps `review_required`.
- **Sarga-11 phantom anchors resolved** ([scripts/fix_ch11_lexical_anchors.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/fix_ch11_lexical_anchors.py)):
  9 hand-curated lexical notes described Sītā-in-the-grove scenes under sarga-11 (feast-hall)
  verse ids; lemma search across the vulgate corpus + GRETIL critical text found 2 honest
  re-anchors (**kṣāma → V.17.30, vivarṇa → V.25.8**, corpus-evidenced) and 7 with no valid target,
  parked to [data/lexical/ch11.qa_removed.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/lexical/ch11.qa_removed.json)
  with reasons (incl. rājīvanetri, contradicted by the text: Sītā is utpalapatrākṣī 13.16). Book
  aggregate now 896 notes; merged density ceiling 46.0%.
- **Sarga-12 re-drafted under the quote-or-drop protocol**
  ([SARGA12_REDRAFT_BRIEF.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/phase2_batch3/SARGA12_REDRAFT_BRIEF.md)):
  the original 3 notes fabricated attributions (cited commentators absent from the verse bundle,
  0/3 judge faithfulness); the re-draft requires a verbatim Devanagari `source_quote` per cited
  commentator and cited ⊆ present. Re-judged **keep 1 / edit 2 / reject 0**; batch-3 aggregate
  re-merged (227 candidates: keep 210 / edit 8 / reject 7 / park 1 / flag_anchor 1) and the gate
  sheet rebuilt.
- **Gate apply extended batch-aware** ([scripts/apply_phase2_decisions.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/apply_phase2_decisions.py)):
  `--batch pilot|batch2|batch3|auto` (auto-detects by candidate-set containment), judge fields
  survive the graft, judge-flagged notes (`reject`/`park`/`flag_anchor`) get an explicit
  resolution table, accepting an unfixed `flag_anchor` note (5.21.19) is a hard error without
  `--allow-flagged-anchor`, `--dry-run` supported. Applies stay queued until M.G.'s decisions.json
  files arrive (batch-2 38 · batch-3 227 · footnotes 51 · lexical 611).

## [1.7.0] - 2026-07-07

### Added

**H268 — ЛП camera-ready build: alignment, judge, contrastive scale-out, print master** (Fable 5 `claude-fable-5` orchestration, Sonnet 5 `claude-sonnet-5` drafting/judging)
- **Content-anchor alignment** ([scripts/sa_align.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/sa_align.py) `containment` +
  [scripts/extract_yellow_sargas.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/extract_yellow_sargas.py)):
  second independent ṭīkā→verse signal for pronominal/paraphrase chunks; verified precision
  (pratīka ∪ content) **0.964** on the 10 gated sargas / **0.949** book-wide (strict pratīka
  metric kept unchanged at 0.888 for honesty); Tattvadīpikā added as 4th segmented commentator
  (sargas 1–6); `--outdir` per-sarga split mode.
- **LLM-as-judge rubric** ([docs/PHASE2_METHOD.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/PHASE2_METHOD.md) §3.4,
  STEP 2b): pointwise refute-framed 5-axis scoring (faithfulness veto · non-triviality ·
  contrastive value · register · anchoring), drafter ≠ judge; review sheet displays verdicts.
  Method provenance: [docs/ACL_METHODS_ADOPTED.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ACL_METHODS_ADOPTED.md) (new).
- **Contrastive-first style contract** (§3.1 rewritten per H268 decision 3): preferred note form
  «в „Тилаке“ — X; в „Широмани“ — Y; перевод следует …»; single-commentator gloss demoted to fallback.
- **Batch-3 scale-out EXECUTED**: the remaining 58 sargas segmented
  ([data/analysis/phase2_batch3/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/analysis/phase2_batch3),
  2,734 verse bundles) and drafted by ≤3-wide Sonnet 5 agents under
  [DRAFTING_BRIEF.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/phase2_batch3/DRAFTING_BRIEF.md) /
  [JUDGE_BRIEF.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/phase2_batch3/JUDGE_BRIEF.md): **227 candidates
  from 2,734 verses (8.3% accept, 36 contrastive), judged keep 209 / edit 5 / park 1 / reject 11 /
  flag_anchor 1** (faithfulness veto caught real misattributions; one wrong-verse anchor caught);
  M.G. gate sheet
  [commentarystrategies-sundarakanda-commentaries_batch3_review.html](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/phase2_batch3/commentarystrategies-sundarakanda-commentaries_batch3_review.html);
  agent decision logs in [logs/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/analysis/phase2_batch3/logs); all notes `review_required`.
  Merged apparatus ceiling now **46.2%** of verses (target 37%); per-sarga apparatus pages rebuilt for all 68 sargas.
- **ЛП print master** ([scripts/build_book_apparatus.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_book_apparatus.py) →
  [data/book/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/book)): translation body (68 songs — complete, §8.3 answered) +
  merged status-slotted endnotes + Kostina editorial stratum (WS-E) + appendices skeleton, MD + DOCX;
  [BOOK_BUILD_REPORT.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/book/BOOK_BUILD_REPORT.md) + intro-article skeleton.
- **Density measurement** ([scripts/book_density_stats.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/book_density_stats.py)):
  Leonov reader tier-1 = 21.5% of verses (the ~36% benchmark conflated Kostina's 427 editorial-mark
  verses); merged tier-1∪tier-2 ceiling already **41.1%** vs the 37% target; residual gap 73 verses.

### Changed
- [docs/COMMENTARY_ROADMAP.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/COMMENTARY_ROADMAP.md) §6/§7/§9 —
  publisher resolved (**ЛП/Наука**), camera-ready target **~07-08-2026** (decision record:
  [docs/LP_APPARATUS_DESIGN.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/LP_APPARATUS_DESIGN.md), PR #51).

## [1.6.0] - 2026-07-04

### Added

**Agent decision logs preserved in-repo** (MG request 04-07-2026; Fable 5, `claude-fable-5`)
- [scripts/export_agent_logs.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/export_agent_logs.py) —
  copies each drafting agent's full Claude Code transcript (the verse-by-verse draft/reject
  reasoning) out of the ephemeral session cache into the repo, as raw `.jsonl` (harness
  `attachment` noise stripped) + a readable `*_reasoning.md` per sarga (assistant text +
  thinking + one-line tool summaries) + an orchestrator extract (assistant messages only —
  the raw main transcript embeds injected private context and is never committed).
- [data/analysis/phase2_batch2/logs/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/analysis/phase2_batch2/logs) —
  the H142 batch-2 logs: 7 Sonnet 5 (`claude-sonnet-5`) drafting transcripts (sargas
  22/24/26/30/34/39/51) + Fable 5 (`claude-fable-5`) orchestrator log + README.
  [docs/PHASE2_METHOD.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/PHASE2_METHOD.md) §8
  now mandates this export at every batch close-out.

## [1.5.0] - 2026-07-04

### Added

**H142 — Phase-2 pilot gate applied + scale to all 🟡 sargas** (orchestration Fable 5, `claude-fable-5`; drafting Sonnet 5, `claude-sonnet-5`)
- [scripts/apply_phase2_decisions.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/apply_phase2_decisions.py) —
  the PHASE2_METHOD §5 apply step: M.G.'s decisions.json (16/16 passed: 9 accept / 7 edit / 0 reject)
  grafted into [data/sundara_ch35/36/37_commentary_to_add.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/sundara_ch35_commentary_to_add.json)
  + book aggregate (903 notes) with `gate` stamps; reviewer edit-directives preserved in
  `gate.mg_comment`; stats rebuilt. `review_required` stays true until the Leonov/Kostina assembly gate.
- **Phase-2 batch 2** — sargas 22/24/26/30/34/39/51 drafted per ruling R2 (Sonnet agents, ≤3-wide):
  [data/analysis/phase2_batch2/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/analysis/phase2_batch2)
  38 candidates / 350 verses considered (10.9%), 312 per-verse rejects with reasons (§7 count
  reconciliation now exact), mandatory tier-1 dedup context in every prompt (41 rejects in the new
  `duplicate_of_tier1` bucket — the pilot's 9/16-collision defect fixed), MG-gate review page
  [review.html](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/phase2_batch2/review.html).
- Unified apparatus extended to all 10 🟡 sargas
  ([data/apparatus/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/apparatus)):
  phase2 layer shows MG gate status + `mg_comment`, gated notes are display-only; commentator-subtype
  notes excluded from the lexical layer (no double display).

### Changed

- [scripts/merge_phase2_pilot.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/merge_phase2_pilot.py) +
  [scripts/build_pilot_review_html.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_pilot_review_html.py)
  take a batch-dir argument (default `phase2_pilot`; per-batch localStorage keys, dynamic title).
- [scripts/sa_align.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/sa_align.py) `find_sibling()` —
  sibling repos (`sanskrit-util`, `SamudraManthanam`) located by walking up ancestors, fixing
  segmentation runs from nested git worktrees; pratīka precision 0.889 (981/1104) across 10 sargas.

## [1.4.0] - 2026-07-03

### Added

**H141 — unified per-sarga apparatus, pilot sargas 35/36/37** (Fable 5, `claude-fable-5`)
- [scripts/remap_archive_parallels.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/remap_archive_parallels.py) —
  deterministic critical (Baroda) → southern-vulgate remap of the 31 DCS archive parallels via the
  verse-level concordance ([data/edition_comparison/concordance.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/edition_comparison/concordance.json)):
  23 fully remapped, 1 partial, 7 kept with `edition:"critical"` (verses `critical_only` in the
  concordance — kept, never dropped). Output:
  [data/crosstext/archive_parallels_vulgate.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/crosstext/archive_parallels_vulgate.json).
- [scripts/build_sarga_apparatus.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/build_sarga_apparatus.py) —
  merges the FIVE note sources per verse (ярус 1 Leonov/Kostina · Фаза-1 lexical · Фаза-2 pilot ·
  edition footnotes · cross-text incl. remapped archive layer) into interactive per-sarga pages
  [data/apparatus/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/apparatus)`sarga_{NN}.html`
  + machine `sarga_{NN}.json`. Provenance + review-status badges, vote controls on non-tier-1 notes
  (localStorage, «Скачать decisions.json»), tier-1 collisions flagged; notes anchored inside merged
  verse bundles (e.g. `5.35.4347`) re-anchored, not dropped. Pilot totals: 71/34/38 notes for
  sargas 35/36/37; gate-pending layers marked «ожидает гейта М.Г.» until H142.

## [1.3.1] - 2026-07-02

### Changed

**Axis-4 semantics governance — [docs/AXIS4_KD_DECISION.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/AXIS4_KD_DECISION.md)** (Fable 5, `claude-fable-5`, delegated adjudication)
- Axis 4 is now documented as the project's **operational note-depth scale** (P gloss-identification /
  K system-placement / D discursive elaboration) — *derived from, but not identical to*, Paribok 2011,
  whose own П/К/Д (понятие / концепт / кодификатор) is a typology of **terms**, not notes. Data,
  letters, TEI and scripts are untouched; only attribution language changed.
- Divergent glosses aligned to the ruling: `CLAUDE.md`, `docs/ARCHITECTURE.md`, `docs/ROADMAP.md`,
  `docs/ROADMAP_2026H2.md`, `docs/TYPOLOGY_GREEK_SANSKRIT.md`, `prompts/classify_note.md`.

### Added

- **A21 hostile pre-send verdict (HOLD, 5/5→4/5)** appended to
  [articles/SUBMISSION_READINESS_A21.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/SUBMISSION_READINESS_A21.md):
  Indologica Taurinensia defunct (last issue 45, 2019); Scrinium out of scope; Paribok attribution +
  defective «Парибок 2011» bibliography entry (externally: Зографский сборник вып. 1, ред.
  Васильков/Пахомов, ЛЕМА 2011).
- **A19 verification pass** appended to
  [articles/SUBMISSION_READINESS_A19.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/articles/SUBMISSION_READINESS_A19.md):
  report + cover letter verified accurate against the manuscript; deltas listed (+3 line drift,
  §2.2↔§2.3 «кодификатор» collision, Казанский 2025 venue/DOI fix, cover-letter «Мāрцис» typo).

## [1.3.0] - 2026-07-01

### Added

**Scraped corpora (`data/`)**
- **Bhagavad Gītā** — `scripts/scrape_gita.py` → `data/gita/chapter_{NN}/verse_{NNN}.json`
  (700 verses × 27 fields: 13 Sanskrit commentators + 14 Hindi/English translators; 18,870 field-texts).
- **Brahmasūtra** — `scripts/scrape_brahmasutra.py` → `data/brahmasutra/adhyaya_{A}/pada_{P}/sutra_{NNN}.json`
  (571 sūtras, Śaṅkarācārya bhāṣya, 766,351 chars).
- **Yogasūtra** — `scripts/scrape_yogasutra.py` → `data/yogasutra/chapter_{N}_{name}/sutra_{NNN}.json`
  (195 sūtras, Vyāsa bhāṣya + Bhoja vṛtti; 95,345 + 95,952 chars).
- **Rāmcaritmānas** — `scripts/scrape_manas.py` → `data/ramcharitmanas/` (7 kāṇḍas, 1,074 blocks).

**PWG→EN translation memory pipeline**
- **Step 1** — `scripts/build_gita_tm.py` → `data/gita_tm.json`: 3,883 Sanskrit term → English gloss
  pairs from Gambirananda (Śaṅkara word-by-word) + Rāmānuja Adidevananda; 2,926 unique terms.
  Top entries: jñānam×23, karmani×16, ātmanam×15, buddhiḥ×13, tapas×10.
- **Step 2** — `scripts/crosswalk_gita_tm.py` → `data/gita_tm_slp1.json`: 2,173/2,926 terms (74 %)
  crosswalked to SLP1 MW headwords via simplified reverse index on `mw_en_tm.json` (187,506 entries).
- **Steps 3–4** — `scripts/build_sutra_tm.py` → `data/bs_term_map_slp1.json` (826 terms from BS sūtras)
  + `data/ys_term_map_slp1.json` (582 terms from YS sūtras). Devanagari→SLP1 via `indic_transliteration`
  + greedy compound segmentation. Top YS: pariṇāma×9, saṃyama×9, samādhi×8, viṣaya×7, pratyaya×6,
  kaivalya×5, kleśa×4. Top BS: vyapadeśa×21, darśana×21, śabda×19, bheda×14.

**Analysis scripts**
- `scripts/analyze_bg_divergence.py` → `data/analysis/bg_divergence.{json,html}`:
  13-commentator CV analysis for 13 core terms; karma CV=2.66 (most contested), bhakti CV=1.56 (least).
- `scripts/analyze_sundara_coverage.py` → `data/analysis/sundara_coverage.{json,html}`:
  68-sarga × 4-commentary coverage matrix + Leonov density; 🟢20 / 🟡14 / 🔴11 / ⚪23.

**Phase-2 Sundarakāṇḍa commentator-note pipeline**
- `scripts/sundara_phase2_segmenter.py` — deterministic segmenter for traditional commentary
  (Tilaka/Bhūṣaṇa/Śiromaṇi) pilot (sargas 35/36/37); pratīka precision 0.43→0.90 after
  fuzzy-assigner (`p.1a`) + iti-stemming (`p.1b`).
- `data/leonov_kostina_apparatus.json` — Leonov/Kostina's own 1,058 notes digitized as
  Phase-2 deduplication baseline.
- Interactive review page + motivation labels (`why_proposed`); interactive HTML footnote
  gate for edition-difference notes.

**Critical vs southern edition comparison (Sundarakāṇḍa)**
- `scripts/compare_editions.py` + `data/edition_comparison/` — GRETIL/Baroda critical text
  vs Leonov southern recension; absent ślokas identified and surfaced with IAST text in
  review-gated footnote draft (`scripts/generate_edition_footnotes.py`).

**Rights clearance**
- `data/valmiki_PERMISSION.md` — written permission from Gita Supersite editor
  (Sudalaimuthu Palaniappan) for CC BY 4.0 use of Vālmīki text, commentaries, and EN glosses.

### Fixed
- **`mw_to_simple()` SLP1 encoding bug** (`scripts/crosswalk_gita_tm.py`,
  `scripts/build_sutra_tm.py`): `mw_en_tm.json` uses **standard SLP1** where `R=ṇ` (retroflex
  nasal), not `N=ṇ` as previously documented. The bug caused `guṇa` to map to `gUna`
  ("voided as ordure") instead of `guRa` ("quality, attribute"). Fixed by adding
  `R→n`, `E→ai`, `O→au`, `W→th`, `Q→dh` to the simplification function. Gita TM match rate:
  69 % → 74 %.

### Notes
- The four TM files (`gita_tm_slp1.json`, `bs_term_map_slp1.json`, `ys_term_map_slp1.json`)
  are ready for integration into the PWG→EN harness (`gen_opt_harness2 --lang en`) as a
  śāstric enrichment layer for the Opus judge pass.
- Phase-2 commentator-note pipeline (sargas 35/36/37 pilot) is Sonnet-4.6-drafted; human
  review via the interactive HTML gate precedes any commit to the apparatus.
- 🟡 sargas 22, 24, 26, 30, 34–37, 39, 51: untapped commentator coverage, queued for
  `extract_yellow_sargas.py` (not yet written).

## [1.2.0] - 2026-06-29

### Added
- **Г историко-культурологический layer** — 11 background intro-articles
  (`data/hist_cultural/ch{N}.json`, `subtype:"hist_cultural"`, `type:"Г"`), completing the
  4th Kazansky commentary level. Mostly Grintser cross-references (≈1 % yield = Leonov's own
  profile); `trikūṭa` the one new-in-Book-V article. (PR #38.)
- **Grintser cross-reference backfill** — 26 corpus-derived «См. примеч. к I.X.Y (Гринцер)»
  injected into В-realia notes confirmed in Grintser's Books I–II glossary and located in the
  Books I–III text (`scripts/backfill_grintser_crossrefs.py`, idempotent). All
  `review_required`, flagged `cross_ref_method:"corpus_first_appearance"`. (PR #38.)

### Changed
- `data/sundara_commentary_to_add.json` → **788 notes** (А 617 · В 122 · Б 38 · Г 11).
- Normalized 18 stray Latin type-codes (A/B) to Cyrillic (А/Б).
- `scripts/validate.py` exempts the rule-definition doc `CLAUDE.md` from its forbidden-string
  scan; report gained the required `<main class="container">` wrapper. (PR #37.)

### Fixed
- Removed the forbidden fabricated «Наука 2022» Leonov imprint (CLAUDE.md hard rule #1) from
  `scripts/sundara_ch1_enrich.py`, `data/sundara_ch1_corpus_relevance.json`, and the report. (PR #37.)

### Notes
- Phase 2 (the ≈38 % Б commentator-dialogue layer, toward Leonov's own ~36 % density) is gated on
  a Gemini-Pro OCR of the five Sanskrit commentaries — not yet available.
- `leonov_sundara_corpus_enriched.html` still shows pre-expansion counts (166); refresh pending.

## [1.1.0] - 2026-06-29

### Added
- **Lexical layer (А)** — 611 etymological/lexical gloss notes across all 68 chapters
  (`data/lexical/ch{N}.json`), relaxed rule + adversarial gate (~70 % reject). Raised the
  apparatus from ~5 % to **Grintser-level ~24 % density** (`data/sundara_commentary_to_add.json`
  166 → 777). Documented in [SUNDARA_COMMENTARY_RATIONALE.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/SUNDARA_COMMENTARY_RATIONALE.md),
  Режим 3. (PR #33.)

### Notes
- All generated Sundara notes carry `review_required: true` (verse-level corpus evidence is soft).

## [1.0.0] - 2026-06-13

### Added
- Added this changelog so repository-level changes have a stable home.
- Recorded the current repository purpose: Аналитический репозиторий для сравнительного изучения комментаторских стратегий русских переводчиков санскритских текстов.

### Recent Git History
- 2026-06-13 fix: post-merge consolidation — restore dropped CI corpus job + .gitattributes
- 2026-06-13 build(deps): bump actions/setup-python from 5 to 6 (#2)
- 2026-06-13 Merge pull request #3 from gasyoun/dependabot/github_actions/actions/checkout-6
- 2026-06-13 Merge pull request #4 from gasyoun/dependabot/github_actions/github/codeql-action-4
- 2026-06-13 Merge pull request #9 from gasyoun/synthesis-crosswalk

_Dr. Mārcis Gasūns_
