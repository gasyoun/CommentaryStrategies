_Created: 25-12-2026 · Last updated: 25-12-2026_

### Added

- **Манифест слепой выборки H1685 и сверка её с seed** (H9008). Новый
  **[scripts/h1685_spotcheck_manifest.py](https://github.com/gasyoun/CommentaryStrategies/blob/main/scripts/h1685_spotcheck_manifest.py)**
  перезапускает в памяти выборку `build_h1685_spotcheck_sheet.py` (seed 1685, страты A–I) и сверяет её по порядку
  с id коммитного стандартизованного листа; лист не пишет. Считает вердикты рецензента на записи и считает по каждой
  страте нижнюю границу Уилсона против планки (`wilson_lb` из `h1685_score_spotcheck.py`). Результат —
  [data/analysis/h1685_adjudication/spotcheck_manifest.json](https://github.com/gasyoun/CommentaryStrategies/blob/main/data/analysis/h1685_adjudication/spotcheck_manifest.json):
  133 из 1889 воспроизведены, вердиктов 0/133, ворота apply закрыты. CI (job «Review platform contracts») запускает
  его как постоянный страж: расхождение листа с пересчитанной выборкой роняет job.
- **[reports/SUNDARA_PACKET_SPOTCHECK_H9008_25-12-2026.md](https://github.com/gasyoun/CommentaryStrategies/blob/main/reports/SUNDARA_PACKET_SPOTCHECK_H9008_25-12-2026.md)** —
  отчёт волны W1a: квитанции пакета PR #339 на текущем `main` (паритет PASS, пересборка побайтно), числовой вердикт
  spotcheck против планки 0.80, молчание Костиной как поименованный внешний вход.

### Fixed

- **Word-пакет воспроизводим побайтно только внутри одной ОС** (H9008). `zipfile.ZipInfo` ставит байт хоста
  («version made by») в 0 на Windows и 3 на остальных системах, поэтому пересборка на macOS/Linux отличалась от
  коммитного docx ровно 17 байтами при идентичных членах архива, а контроль детерминизма на одной машине этого не видел.
  `normalize_docx()` в `scripts/build_sundara_pilot_packet.py` теперь пинит `create_system = 0`, а `--selftest` получил
  платформонезависимый `control host byte (zip create_system)`. Коммитные артефакты не менялись.

Executor: GLM 5.4 (zai-coding-plan/glm-5.4), opencode. Handoff: H9008.
