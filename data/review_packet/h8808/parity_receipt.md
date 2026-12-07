# H8808 — Sundara 1.1–1.20 · квитанция паритета Word ↔ портал ↔ манифест

_Created: 07-12-2026 · Last updated: 07-12-2026_

Сгенерировано `scripts/check_h8808_packet_parity.py --receipt`. Пакет — `scripts/build_h8808_sundara_review_packet.py`.

## Пины (Q75)

- канон `gasyoun/Sundara-commentaries`: `8c0808906d51e089783cca00b3c1bb7504cc377a` — файл `data/sundara1_pilot_c3_20.json` последним изменён в `ea84175570af145de56b416a99519ae960b57d49` (2026-09-16)
- вендорная копия `gasyoun/CommentaryStrategies`: `9953eb7a34dd8b7aefc810c089c4a9ede616ea58` (worktree head `f1b67124b2ae4b3e908c766ec5aff4b945b1cffc`)
- `data/sundara1_pilot_c3_20.json`: `61df5b08d87beed09eee58755d50b3ff23b443e6d2ab1ef304ef637a22fe49a0` (57783 Б), совпадает с каноном

Источники, вошедшие в пакет (sha256):

| файл | sha256 | байт |
|---|---|---|
| `data/sundara1_pilot_c3_20.json` | `61df5b08d87beed09eee58755d50b3ff23b443e6d2ab1ef304ef637a22fe49a0` | 57783 |
| `data/leonov_own_notes.json` | `c0e2f374e91ae5488f85dd168b28e7998cdc19413137c2849b57444379bf87f8` | 578497 |
| `data/apparatus/gate_ledger.json` | `af678956ca9ecbff78519cd5cc2c90c0b9cc8892091ff56fdd55bdc3d68d4ee1` | 37989 |
| `votes/decisions_sarga_1.json` | `1ca49e7de5b4811db4d678ec57e929afb61389b95560d65c0f6e102444a90316` | 119878 |
| `ramayana-leonov/C0_SPECIMENS_SUNDARA1.md` | `4c96ed078fe1f9aaa68b5b5f0e76e240b4802a78490905f809f46b2d0453445e` | 11789 |
| `docs/REVIEW_PORTAL_PROVENANCE_CONTRACT.md` | `6efdb69a10518b702cd8574bd9ba1e179c9db9ef74aab2aafaf4dec91239a14b` | 7065 |

## Паритет ID, текста и статуса (Q72)

- записей: **20**, полей на запись: **11**;
- в Word: 20, на портале: 20;
- дайджест полей (sha256 от всех записей манифеста): `7375b85b56425b3aa22944da2f8615d388952bc08fcedbcffe2b2659e8e4f23c`;
- расхождений: **0**; вердикт: **ПАРИТЕТ ТОЧНЫЙ**

Контрольные суммы доставленных видов: Word `0608940721c4e335ec6466e7a32f2b330f779ca71921c93970baab759d0bde74` · портал `1049ae99b949b1c36436a6562b85f88f7d560196fbb20867a573828cf9a50013`.

## Контроли

| контроль | результат |
|---|---|
| положительный контроль (закоммиченная пара) | PASS |
| подмена текста портала отклонена | PASS |
| подмена текста Word отклонена | PASS |
| подмена статуса в манифесте отклонена | PASS |

## Независимая выборка пинов

Канон перечитан из `gasyoun/Sundara-commentaries` `8c0808906d51e089783cca00b3c1bb7504cc377a`; sha256 блоба `61df5b08d87beed09eee58755d50b3ff23b443e6d2ab1ef304ef637a22fe49a0`.

| запись | санскрит = канон | ярус 2 = канон |
|---|---|---|
| `sundara1:5.1.1` | да | да |
| `sundara1:5.1.10` | да | да |
| `sundara1:5.1.20` | да | да |

Выборка детерминирована (первая, средняя и последняя записи пакета) — её можно перегнать в любой сессии.

## Классификация изменений (Q62)

| класс | записей |
|---|---|
| `approval_evidence` | 13 |
| `editorial_new` | 4 |
| `expected_gap` | 6 |
| `inherited` | 6 |
| `regenerated` | 14 |

Объём: 20 строф · ярус 2 у 14 · ожидаемых пробелов 6 · печатных глосс 10 (новые: 16, 18, 19, 20; унаследованные: 1, 3, 6, 7, 8, 10).

## Статусы рецензентов

- Леонов: решения записаны для 13 из 20 строф (126 решений по аппарату песни 1, все от 2026-07-11). Эти решения покрывают аппарат, а не строки пилота — в пакете они показаны как «принято выше по конвейеру», а сама строка остаётся предложенной (Q63).
- Костина: решений по примечаниям нет (0); есть замечания уровня страницы (`votes/sarga.md`, 19 пунктов, разбор `docs/SUNDARA_BALLOT_REVIEW_RESPONSE_SARGA01.md`). Позиция явно открыта (Q64, Q66).

## Гейты и что не входит

- Ревью: `human:leonov,kostina — C3 review (ROADMAP_2026H2 line 127)` — пилот не опубликован.
- Публикация: Q76–Q79 — rights + citation check before any public specimen — права и цитирование проверяются до любого публичного экземпляра; сейчас их нет.
- Полный том LP: full LP volume assembly has its own reviewer gate (Q64)
- Голдменовская сверка и редакторский проход по лексике остаются отдельными работами (votes/sarga.md, пункты 4 и 19), пакет их не подменяет.

## Воспроизведение

```bash
python scripts/build_h8808_sundara_review_packet.py --check
python scripts/check_h8808_packet_parity.py
python scripts/check_h8808_packet_parity.py --selftest
```

_Dr. Mārcis Gasūns_
