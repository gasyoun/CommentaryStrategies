# W1a: изолированная проверка на синтетике

Это воспроизводимый тест, не новый протокол и не замена действующего
портала. В этом каталоге нет входов H1685, карточек, голосов или
текста перевода. Скрипты не включены в сборку, портал, скоринг или apply.
Не подавайте им настоящие карточки и решения.

`reviewer_view.py` показывает заранее перечисленные нейтральные ID
и экранированный текст в заданном порядке. HTML статичен и не отправляет
данные. Проверка относится к отсутствию служебных полей, а не к смыслу
текста: в настоящем запросе его независимо проверяет редактор.

`validate.py` принимает только искусственный маркер `fixture-check`.
Он сверяет SHA-256 точных байтов манифеста с отдельно закреплённым хешем,
затем проверяет ровно один маркер на каждый из 133 уникальных ID.
Хеш связывает данные с набором, но не удостоверяет рецензента.

## Запуск из корня репозитория

Следующий запуск копирует только четыре исходника теста во временную
папку. Все карточки и ответы создаются с нуля как фикстуры.

```sh
(
set -eu
src="$PWD/reports/repro/w1a-blind-proof"
tmp=$(mktemp -d)
cp "$src/"*.py "$tmp/"
cd "$tmp"
python3 -B test_view.py
pin=$(python3 -B - <<'PY'
import hashlib, json
from pathlib import Path
data = Path('manifest.json').read_bytes()
doc = json.loads(data)
digest = hashlib.sha256(data).hexdigest()
Path('fixture-response.json').write_text(json.dumps({
    'format': doc['format'],
    'manifest_sha256': digest,
    'responses': [{'review_id': rid, 'choice': 'fixture-check'}
                  for rid in doc['card_ids']],
}), encoding='utf-8')
print(digest)
PY
)
python3 -B validate.py manifest.json fixture-response.json --expected-manifest-sha256 "$pin"
python3 -B -m unittest -v test_validate
)
```

На Python 3.12.16 положительный прогон даёт 133 маркера. Сравнение
проверяет фиксированный порядок и экранирование, 12 отрицательных
сценариев вида и 24 отрицательных сценария валидатора. Манифест
`f92864ab5c8633f0da25817549cfe725357a09aa820eb2b3618373d8c0a3283e` и HTML
`2d6b06a8ec27b254546d0ee36f784248e65bfa56e6515259ce70c34e81ebe010`
проверены по SHA-256.

См. [ведомость и границу редакторского допуска](../../SUNDARA_EDITORIAL_EVIDENCE_SHEET_2026-12-18.md).
