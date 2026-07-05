# QA Automation Engineer Python — Test Task

Проект содержит решение тестового задания:

1. API autotests for ReqRes: `pytest + requests + Allure`
2. Python utility tasks: подсчёт статусов тестов и поиск дубликатов
3. Web UI autotests for SauceDemo: `pytest + Selenium + Page Object Model`
4. Mobile E2E autotests for Wikipedia Android: `pytest + Appium + Page Object Model`

## Структура проекта

```text
qa_automation_task/
├── src/
│   ├── api/              # API client and API assertions
│   ├── utils/            # Python task functions
│   ├── web/pages/        # Selenium Page Objects
│   └── mobile/           # Appium config and Page Objects
├── tests/
│   ├── api/              # ReqRes API tests
│   ├── unit/             # Unit tests for Python tasks
│   ├── web/              # SauceDemo UI tests
│   └── mobile/           # Wikipedia mobile tests
├── requirements.txt
├── pytest.ini
├── .gitlab-ci.yml
└── .env.example
```

## Установка

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Скопировать пример переменных окружения:

```bash
cp .env.example .env
```

## Запуск unit tests

```bash
pytest tests/unit -m unit
```

## Запуск API tests

```bash
pytest tests/api -m api --alluredir=allure-results
```

Важно: сейчас ReqRes может требовать `x-api-key`. Если API возвращает `401 Missing API key`, нужно получить бесплатный ключ и добавить его в `.env`:

```bash
REQRES_API_KEY=your_key_here
```

После этого повторить запуск.

## Запуск Selenium Web UI tests

По умолчанию используется Chrome.

```bash
pytest tests/web -m web --alluredir=allure-results
```

Headless-режим:

```bash
HEADLESS=true pytest tests/web -m web --alluredir=allure-results
```

Firefox:

```bash
BROWSER=firefox pytest tests/web -m web
```

## Запуск Appium Mobile tests Android

### Требования

- Android Studio
- Android Emulator или реальное Android-устройство
- Appium Server 2.x
- Appium UiAutomator2 driver
- Wikipedia APK

Установить Appium и driver:

```bash
npm install -g appium
appium driver install uiautomator2
appium
```

В `.env` указать путь к APK:

```bash
APPIUM_SERVER_URL=http://127.0.0.1:4723
ANDROID_APP_PATH=/absolute/path/to/wikipedia.apk
ANDROID_DEVICE_NAME=Android Emulator
```

Запуск:

```bash
pytest tests/mobile -m mobile --alluredir=allure-results
```

Если локаторы в Wikipedia изменились из-за версии приложения, их нужно обновить в `src/mobile/pages/`.

## Allure report

Сгенерировать и открыть отчёт:

```bash
allure serve allure-results
```

Если Allure CLI не установлен:

```bash
brew install allure
```

или установить по инструкции для вашей ОС.

## GitLab CI

В проект добавлен `.gitlab-ci.yml`.

В реальном пайплайне я бы разделил тесты по стадиям:

- `unit + api` запускать на каждый merge request;
- `web` запускать на merge request или nightly;
- `mobile` запускать отдельно на runner с Android emulator/device;
- Allure results сохранять как artifacts;
- secrets, например API key или JWT, хранить в GitLab CI/CD Variables, а не в коде.

## Ответы на дополнительные вопросы

### 1. Как организовать тесты в GitLab CI?

Я бы сделал отдельные job: `unit_tests`, `api_tests`, `web_tests`, `mobile_tests`. Unit и API запускал бы на каждый merge request. Web можно запускать в headless Chrome в Docker. Mobile запускал бы на отдельном GitLab Runner с Android emulator или real device. Allure results сохранял бы в artifacts.

### 2. Если API требует JWT, где хранить токен между тестами?

Токен лучше получать через session-scoped fixture. Сам секрет для логина хранить в `.env` локально и в GitLab CI/CD Variables на CI. Между тестами токен можно держать в памяти внутри pytest fixture/client session, но не сохранять в репозиторий.

### 3. Разница между GET /users и POST /users?

GET — read-only проверка: статус, структура ответа, данные, пагинация. Такой тест должен быть идемпотентным и не менять состояние системы. POST — write operation: нужно проверять payload, валидацию, создание ресурса, обязательные поля, ошибки на некорректные данные и возможную очистку тестовых данных после теста.

### 4. Как тестировать устойчивость к некорректным данным?

Я бы проверил пустой body, отсутствующие обязательные поля, null, неверные типы данных, слишком длинные строки, спецсимволы, SQL/HTML инъекции, emoji, пробелы вместо текста, некорректный Content-Type, битый JSON, лишние поля, отрицательные значения и очень большие числа.

## Что бы улучшил при наличии времени

Я бы добавил schema validation для API через `jsonschema` или `pydantic`, retry только для нестабильных внешних сервисов, автоматическое снятие screenshot/page source при падении UI и mobile тестов, Dockerfile для локального запуска, а также полноценную публикацию Allure Report в GitLab Pages.
