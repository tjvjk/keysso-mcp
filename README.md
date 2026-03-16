# keysso-mcp

`keysso-mcp` это MCP-сервер для доступа к данным Keys.so API через AI-инструменты и автоматизации.

Сейчас проект покрывает organic- и context-отчеты как первый этап и будет расширяться до полного API.

## Быстрое подключение к Codex Desktop

1. Склонируйте репозиторий и задайте абсолютный путь к папке `keysso-mcp`:

```bash
PROJECT_DIR="/absolute/path/to/keysso-mcp"
```

2. Убедитесь, что `KEYSSO_API_KEY` задан в окружении:

```bash
export KEYSSO_API_KEY="your_api_key"
```

3. Добавьте MCP-сервер в Codex Desktop:

```bash
codex mcp remove keysso 2>/dev/null || true
codex mcp add keysso \
  --env KEYSSO_API_KEY="$KEYSSO_API_KEY" \
  -- uv run --project "$PROJECT_DIR" keysso-mcp
```

4. Проверьте подключение:

```bash
codex mcp get keysso
codex mcp list
```

Если сервер не появился в интерфейсе, перезапустите Codex Desktop.

Для технической документации (установка, запуск, тесты, переменные окружения и `KEYSSO_TEST_GROUP_RID`) см. [DEVELOPMENT.md](DEVELOPMENT.md).
