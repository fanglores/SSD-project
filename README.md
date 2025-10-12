
# secdev-seed-s06-s08

Готовый учебный мини-проект по безопасной разработке (S06–S08).
В S06 устранены преднамеренные уязвимости (SQLi/XSS), добавлена валидация, безопасные ошибки и security-заголовки; написаны и расширены автотесты.
В S08 настроен CI на Python 3.12 с выгрузкой отчётов в `EVIDENCE/S06/` и `EVIDENCE/S08/`. :contentReference[oaicite:0]{index=0}

## Стек
- Python 3.12+
- FastAPI + Uvicorn
- SQLite (в файле `app.db`)
- Jinja2 (шаблоны)
- pytest (+ httpx) для автотестов

## Pre-commit
Настроен прекоммит  для защиты ветки и чистоты кода
```bash
pre-commit install
pre-commit run --all-files
```

## Тесты
```bash
pytest -q
```

## Лицензия
MIT (только в учебных целях; уязвимости добавлены намеренно).


---

## S06
```bash
python -m venv .venv && . .venv/bin/activate \
&& pip install -r requirements.txt \
&& python scripts/init_db.py \
&& pytest -q --junitxml=EVIDENCE/S06/test-report.xml
```

## S07 — Containerization (болванка)
Быстрый старт:
```bash
docker build -t secdev-seed:latest .
docker run --rm -p 8000:8000 secdev-seed:latest
# или
docker compose up --build
```
TODO на S07:
- Убедиться, что ваш **one-liner** из S06 переносится в контейнерный сценарий (entrypoint/команда).
- Добавить настройки безопасности (user non-root, ограничение прав, healthcheck).

## S08 — CI Minimal (болванка)
В репозитории уже есть `.github/workflows/ci.yml` с шагами: checkout → python → cache pip → deps → init DB → pytest → upload artifacts.
TODO на S08:
- Довести тесты до зелёных (иначе CI красный — это нормально на старте).
- Проверить, что артефакты попадают в `EVIDENCE/S08/` и доступны в job artifacts.
- (Опционально) добавить публикацию HTML-отчётов, coverage и т. п.
