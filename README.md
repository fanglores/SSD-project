
# secdev-seed-s06-s08

Готовый учебный мини-проект по безопасной разработке (S06–S08).
В S06 устранены преднамеренные уязвимости (SQLi/XSS), добавлена валидация, безопасные ошибки и security-заголовки; написаны и расширены автотесты.
В S08 настроен CI на Python 3.12 с выгрузкой отчётов в `EVIDENCE/S06/` и `EVIDENCE/S08/`.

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

## Запуск в контейнере (S07)
```bash
docker build -t secdev-seed:latest .
docker compose up --build --wait
```

## Тесты
```bash
pytest -q
```

## Лицензия
MIT (только в учебных целях; уязвимости добавлены намеренно).


---

## S06 (One-liner)
```bash
python -m venv .venv && . .venv/bin/activate \
&& pip install -r requirements.txt \
&& python scripts/init_db.py \
&& pytest -q --junitxml=EVIDENCE/S06/test-report.xml
```

## S07 — Containerization
Быстрый старт:
```bash
docker build -t secdev-seed:latest .
docker compose up --build --wait
```

## S08 — CI
**DV2 (секреты):** Secrets/Variables в GitHub Actions (например, `API_TOKEN`). В YAML нет хардкода; в логах секреты не печатаются.
**DV4 (артефакты/логи):**
- URL рана → `EVIDENCE/S08/ci-run.txt`
- JUnit → `EVIDENCE/S08/test-report.xml`
- Логи/порядок шагов → `EVIDENCE/S08/ci-log.txt`
- Индекс артефакта → `EVIDENCE/S08/artifacts.txt`
- Валидация JUnit → `EVIDENCE/S08/junit-validate.txt`
**DV5 (инструкции):** Отдельный Action для S08
