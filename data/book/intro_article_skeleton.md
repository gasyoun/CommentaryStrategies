# Вступительная статья к тому ЛП — скелет (H268 WS-D3)

_Created: 07-07-2026 · Last updated: 01-12-2026_

> **Что это.** Структурный скелет вступительной научной статьи («статья» в конвенции
> «Литературных памятников» — обычно в «Приложениях») к camera-ready тому Сундараканды.
> Каждый параграф указывает на уже существующий материал репозитория, из которого он
> собирается; писать с нуля почти ничего не нужно. Автор статьи — человек (М.Г. /
> Леонов / Костина); скелет — сборочная карта, не текст.

## Предлагаемая структура (по образцу статей ЛП-томов корпуса)

1. **Сундараканда в составе Рамаяны: сюжет, поэтика, место в традиции.**
   Материал: вводные разделы [docs/GEMINI.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/GEMINI.md);
   формульный слой — [data/ramayana_epithets.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/ramayana_epithets.json)
   (509 эпитетных статей). Писать: заново (сюжетно-поэтологическая часть). ~1 а.л.

2. **Русские переводы санскритского эпоса и их комментаторские стратегии.**
   Материал: ГОТОВ почти целиком —
   [docs/SIX_TRANSLATOR_SYNTHESIS.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/SIX_TRANSLATOR_SYNTHESIS.md),
   профили переводчиков ([index.html](https://github.com/gasyoun/CommentaryStrategies/blob/main/index.html);
   канонический состав корпуса — [docs/CORPUS_COMPOSITION_17863.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/CORPUS_COMPOSITION_17863.md)), таблица «что берём у каждого» —
   [docs/LP_APPARATUS_DESIGN.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/LP_APPARATUS_DESIGN.md) §4.

3. **Перевод Леонова: принципы, подстрочник, литературная редакция.**
   Материал: памятка [ramayana-leonov/Костина.txt](https://github.com/gasyoun/CommentaryStrategies/blob/main/ramayana-leonov/%D0%9A%D0%BE%D1%81%D1%82%D0%B8%D0%BD%D0%B0.txt)
   (созвон 12-03-2026); профиль Леонова/Костиной —
   [leonov_kostina_commentary_analysis.html](https://github.com/gasyoun/CommentaryStrategies/blob/main/leonov_kostina_commentary_analysis.html).
   Писать: авторский текст Леонова/Костиной (не агентский).

4. **Санскритская комментаторская традиция Рамаяны и аппарат тома.**
   Материал: ГОТОВ — иерархия цитирования (Тилака 25.8% / Широмани 8.5% / Бхушана 8.2%,
   контрастивный слой 10.2% — [data/analysis/leonov_commentator_stats.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/leonov_commentator_stats.json));
   принципы аппарата — [docs/COMMENTARY_ROADMAP.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/COMMENTARY_ROADMAP.md) §1–4
   (редполитика §3 — после ратификации); двухъярусная модель —
   [SUNDARA_COMMENTARY_RATIONALE.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/SUNDARA_COMMENTARY_RATIONALE.md).

5. **Издания и текстология: критическое (Барода) vs южная вульгата.**
   Материал: ГОТОВ — [data/edition_comparison/](https://github.com/gasyoun/CommentaryStrategies/tree/main/data/edition_comparison)
   (66 vs 68 сарг, +371 шлока, 307 истинных отсутствий); методика — 
   [docs/EDITION_ALIGNMENT_FOOTNOTES_PLAN.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/EDITION_ALIGNMENT_FOOTNOTES_PLAN.md).

6. **Как строился аппарат: метод (кратко, для читателя; полная версия — отдельная статья).**
   Материал: ГОТОВ — [docs/PHASE2_METHOD.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/PHASE2_METHOD.md),
   [docs/ACL_METHODS_ADOPTED.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/docs/ACL_METHODS_ADOPTED.md).
   NB: провенанс генеративного слоя и человеческие гейты назвать честно (двухъярусная модель,
   `review_required`, гейты М.Г./Леонова/Костиной) — это и научная добросовестность, и
   методологическая новизна тома.

## Открытое

- ~~Автор(ы) и объём статьи — @DECIDE~~ ✅ **РЕШЕНО 01-12-2026 (М.Г.):** соавторство **М. Ю. Гасунс, М. В. Леонов, Е. Костина**, целевой объём **~3–5 а.л.** (стандарт ЛП; черновик `articles/intro_article_lp5_draft.md` покрывает §§1–2, 4–6, §3 остаётся под текст Леонова/Костиной).
- Хард-рул №4 действует: имена традиционных комментаторов НЕ выносить в заглавие статьи.

_Dr. Mārcis Gasūns_
