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
