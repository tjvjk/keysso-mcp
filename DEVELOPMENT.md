# Руководство По Разработке

## Назначение

`keysso-mcp` — это FastMCP-сервер для Keys.so API.
Текущий этап покрывает organic- и context-отчеты и будет расширяться на другие разделы API.

## TODO По Покрытию `openapi.json`

На текущем этапе покрыт report-срез для `simple/group organic` и `simple/group context`.
Следующий разумный порядок расширения:

1. Добить оставшиеся `report/*` endpoint-ы
2. Добавить stateful-разделы с асинхронным жизненным циклом
3. После этого закрыть вспомогательные `tools/*` и сервисные разделы

Текущий backlog по разделам:

- `Групповые отчеты`: 4 endpoint-а
- `Дашборд`: 2 endpoint-а
- `Органическая выдача`: 1 endpoint (`/report/simple/ai-answers/state`)
- `Реклама`: 5 endpoint-ов
- `Ссылки`: 10 endpoint-ов
- `Сайты`: 5 report endpoint-ов и 14 `tools/*` endpoint-ов
- `Запросы`: 2 report endpoint-а и 14 `tools/*` endpoint-ов
- `Трекер ИИ`: 12 endpoint-ов
- `Мониторинг позиций`: 11 endpoint-ов
- `Онлайн парсер Wordstat`: 9 endpoint-ов
- `Онлайн парсер выдачи`: 7 endpoint-ов
- `Кластеризатор`: 7 endpoint-ов
- `Мои проекты`: 5 endpoint-ов
- `Дзен`: 4 endpoint-а
- `Анализ robots.txt`: 2 endpoint-а
- `Лимиты`: 1 endpoint

## Требования

- Python 3.12+
- `uv`
- API-ключ Keys.so

## Локальная настройка

```bash
cd keysso-mcp
cp .env.example .env
```

Укажите API-ключ в `.env`:

```env
KEYSSO_API_KEY=your_api_key
```

Установите зависимости:

```bash
uv sync
```

## Запуск сервера

```bash
uv run keysso-mcp
```

Сервер работает через транспорт stdio.

## Тесты

Базовый запуск тестов:

```bash
uv run --group dev pytest
```

В этом режиме live-тесты отключены по умолчанию.

Live-запуск против реального Keys.so API:

```bash
KEYSSO_RUN_LIVE_TESTS=1 uv run --group dev pytest
```

Live-тесты используют только реальные сетевые вызовы и не используют fake HTTP-сервер.

## Ruff: формат, проверка, импорты

Форматирование кода:

```bash
uv run --group dev ruff format .
```

Проверка с автофиксом (включая сортировку импортов):

```bash
uv run --group dev ruff check . --fix
```

Проверка без изменений файлов:

```bash
uv run --group dev ruff check .
```

## Тесты групповых отчетов и `KEYSSO_TEST_GROUP_RID`

`KEYSSO_TEST_GROUP_RID` — это идентификатор группового отчета (`rid`) для:

- `/report/group/organic/keywords/<rid>`
- `/report/group/organic/concurents/<rid>`
- `/report/group/organic/sitepages/<rid>`
- `/report/group/context/keywords/<rid>`
- `/report/group/context/concurents/<rid>`
- `/report/group/context/ads/<rid>`
- `/report/group/context/ads/links/<rid>`
- `/report/group/context/ads/facts/<rid>`

Без этого значения success-проверки групповых endpoint-ов будут пропущены.

Получить `rid` можно двумя способами.

Получить список существующих отчетов:

```bash
curl -sS 'https://api.keys.so/report/group/list?page=1&per_page=25' \
  -H "X-Keyso-TOKEN: $KEYSSO_API_KEY"
```

Создать новый групповой отчет:

```bash
curl -sS 'https://api.keys.so/report/group' \
  -H "X-Keyso-TOKEN: $KEYSSO_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"base":"msk","top":10,"domains":["wildberries.ru","ozon.ru"],"name":"test-group"}'
```

После этого экспортируйте значение для тестов:

```bash
export KEYSSO_TEST_GROUP_RID=your_rid
```

## Переменные окружения

Обязательная переменная для работы сервера:

- `KEYSSO_API_KEY`

Переменные только для тестов:

- `KEYSSO_RUN_LIVE_TESTS` (`1` включает live-тесты)
- `KEYSSO_TEST_DOMAIN` (по умолчанию: `wildberries.ru`)
- `KEYSSO_TEST_GROUP_RID` (нужен для group success-тестов)
