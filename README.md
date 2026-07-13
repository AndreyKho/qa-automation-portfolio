# QA Automation Portfolio

Портфолио автотестов для практики. UI (Selenium + Playwright) и API (requests)
против локального стенда в Docker.

## Стек

- Python 3.12
- pytest, pytest-xdist, pytest-mock
- Selenium 4, Playwright
- requests
- allure-pytest
- ruff, pre-commit
- Docker Compose

## Тестовые приложения

| Сервис | URL | Назначение |
|--------|-----|------------|
| Kanboard | http://localhost:8080 | Полноценное приложение — UI + JSON-RPC API + auth |
| the-internet | http://localhost:7080 | Классические UI-паттерны (alerts, iframes, dynamic content) |

## Управление стендом
### Поднять в фоновом режиме

```bash
docker compose up -d
```

### Остановить

```bash
docker compose down
```

### Остановить с томами (стирает все данные приложения (юзеры, проекты, БД))

```bash
docker compose down -v
```

### Просмотр логов в реальном времени

```bash
docker compose logs -f
```

## Установка окружения

Требования: Python 3.12+, Docker Desktop.

```bash
git clone <твой url>
cd qa-automation-portfolio

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements-dev.txt
pre-commit install
playwright install chromium

cp .env.example .env
# отредактируй .env — вставь KANBOARD_TOKEN (см. раздел "Получить токен Kanboard")
```

## Получить токен Kanboard

1. Подними стенд: `docker compose up -d`.
2. Открой http://localhost:8080, логин `admin` / пароль `admin`.
3. Профиль → API → скопируй "API user token".
4. Вставь в `.env`.

## Запуск тестов

```bash
pytest                        # все тесты
pytest -m smoke               # только смоук
pytest -m api                 # только API-слой
pytest -m ui                  # только UI
pytest ui_tests/test_smoke.py::test_kanboard_ui_opens -v   # конкретный тест
```

## Известные проблемы
   - `the-internet` собран только под linux/amd64. На Apple Silicon работает через Rosetta-эмуляцию — возможны замедления.

## Структура проекта

```
qa-automation-portfolio/
├── api_tests/           # тесты API-слоя
├── ui_tests/            # тесты UI (Selenium/Playwright)
├── config/              # settings.py — читает .env
├── tests_data/          # тестовые данные (JSON, фикстуры)
├── docker-compose.yml   # локальный стенд
├── pytest.ini           # конфиг pytest
├── requirements.txt     # runtime-зависимости
├── requirements-dev.txt # dev-зависимости (линтеры, pre-commit)
└── .pre-commit-config.yaml
```

## Selenium vs Playwright

Проект использует **оба фреймворка параллельно** — Selenium в `ui_tests/`, Playwright в `playwright_tests/`.

| Аспект | Selenium | Playwright |
|--------|----------|-----------|
| Waits | Explicit (`WebDriverWait`) | Auto-wait встроен |
| Локаторы | `(By.X, "value")` кортежи | Строки CSS/XPath/text |
| Изоляция | Autouse `clean_state` fixture | `BrowserContext` из коробки |
| Скорость (2 UI-теста) | ~3с | ~2.5с |
| Cleanup код | Ручной | Не нужен |

Запуск: `pytest -m ui` (Selenium) / `pytest -m playwright` (Playwright).
