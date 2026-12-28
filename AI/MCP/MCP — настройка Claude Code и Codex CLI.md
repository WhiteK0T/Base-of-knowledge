---
создал заметку: 2026-12-28T22:47:22
author: WhiteK0T
tags:
  - AI
  - MCP
  - Claude_Code
  - Codex
  - Настройка
Источник:
  - https://code.claude.com/docs/en/mcp
  - https://developers.openai.com/codex/mcp/
  - https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
  - https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
---

# MCP — настройка Claude Code и Codex CLI

Для подключения [MCP-сервера](MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20Model%20Context%20Protocol.md) нужны либо исполняемая команда с аргументами (**stdio**), либо URL работающего сервиса (**Streamable HTTP**). Сначала реши, кому будет доступна настройка. Одна и та же операция добавления сервера в двух CLI имеет разный охват.

| Где нужен сервер | [Claude Code](../Agents/Claude/Claude%20Code%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md) | [Codex CLI](../Agents/Codex/Codex%20CLI%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md) |
| --- | --- | --- |
| Только тебе в одном проекте | `--scope local` по умолчанию, запись проекта в `~/.claude.json` | Локальный `.codex/config.toml` в доверенном проекте. Оставь файл вне Git, если он личный |
| Всей команде | `--scope project`, файл `.mcp.json` в корне проекта | `.codex/config.toml` в репозитории. Codex читает его в доверенных проектах |
| Тебе во всех проектах | `--scope user`, файл `~/.claude.json` | `codex mcp add` пишет в пользовательский `~/.codex/config.toml` при стандартном `CODEX_HOME` |

В Claude Code при совпадении имён среди трёх областей действует порядок `local → project → user`. Победившая запись берётся целиком. Если после обновления общего файла остался старый адрес, проверь личную настройку. Организационные политики могут задавать серверы с более высоким приоритетом.

Файлы для примера есть в [практикуме по разработке сервера](MCP%20%E2%80%94%20%D1%81%D0%B2%D0%BE%D0%B9%20stdio-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BD%D0%B0%20%D1%88%D0%B5%D1%81%D1%82%D0%B8%20%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0%D1%85.md). Команды ниже используют вариант на Python.

## Локальный сервер

В примере сервер `glossary-lab` читает локальный словарь и предоставляет инструмент `lookup`. Нужен установленный Python 3. Открой Bash в каталоге, где лежат `server.py` и `book.json`. Выбери свой клиент или попробуй оба. Убедись, что тестовые имена `glossary-lab` и `docs-lab` свободны.

<details><summary>Claude Code · добавить сервер только для текущего проекта и проверить связь</summary>

```bash
set -eu
claude mcp add --transport stdio --scope local glossary-lab -- python3 "$PWD/server.py" "$PWD/book.json"
claude mcp get glossary-lab
claude mcp list
```

</details>

<details><summary>Codex CLI · добавить сервер в пользовательский конфиг и посмотреть запись</summary>

```bash
set -eu
codex mcp add glossary-lab -- python3 "$PWD/server.py" "$PWD/book.json"
codex mcp get glossary-lab
codex mcp list
```

</details>

Разделитель `--` отделяет ключи клиента от команды дочернего процесса. Bash раскрывает `"$PWD"` при регистрации. Благодаря абсолютным путям сервер найдёт словарь и при запуске из другого каталога. Если переместить файлы, пути придётся обновить.

**Проверка из диалога.** Открой новую сессию, проверь `/mcp` и попроси «Вызови lookup на сервере glossary-lab для термина stdio и верни определение дословно». В журнале должен появиться вызов `lookup` с аргументом `term`, а в ответе — «Обмен сообщениями через стандартные потоки процесса». Простое перечисление записей в конфиге подтверждает только сохранение настройки.

## HTTP и OAuth

Для демонстрации используется адрес на loopback. Укажи вместо него URL своего работающего MCP-сервиса. Для внешнего сервиса нужен доверенный адрес HTTPS. Убедись, что скопировал именно адрес MCP из документации поставщика. Суффикс `/mcp` распространён, но конкретный путь выбирает сервер.

<details><summary>Регистрация HTTP-сервиса в обоих клиентах</summary>

```bash
set -eu
endpoint=http://127.0.0.1:18765/mcp
claude mcp add --transport http --scope local docs-lab "$endpoint"
codex mcp add docs-lab --url "$endpoint"
```

</details>

Если сервис требует OAuth, в Claude Code открой `/mcp`, выбери сервер и пройди авторизацию. В Codex используй `codex mcp login docs-lab`. Проверь домен, учётную запись и запрашиваемые права. Для stdio учётные данные обычно передаются запущенному процессу через окружение. В [спецификации авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) описан поток для HTTP.

## Общая конфигурация проекта

Вместо регистрации через CLI можно добавить запись в файл проекта. Объедини её с существующими настройками. Удали одноимённую личную запись, если она перекрывает проектную. Пример рассчитан на команду, где у каждого участника сервис доступен на его машине по одинаковому адресу.

<details><summary>Claude Code · запись в .mcp.json</summary>

```json
{
  "mcpServers": {
    "docs-lab": {
      "type": "http",
      "url": "http://127.0.0.1:18765/mcp",
      "timeout": 30000
    }
  }
}
```

</details>

<details><summary>Codex CLI · запись в .codex/config.toml с разрешённым инструментом lookup</summary>

```toml
[mcp_servers.docs-lab]
url = "http://127.0.0.1:18765/mcp"
startup_timeout_sec = 10
tool_timeout_sec = 30
enabled_tools = ["lookup"]
```

</details>

- **Claude Code.** Для HTTP укажи `type`. Без него Claude Code ожидает stdio. Для URL и заголовков поддерживается подстановка переменных окружения вида `${VAR}`. Прежде чем одобрить проектный сервер, проверь команду, адрес и передаваемые переменные. Сбросить решения для проекта можно через `claude mcp reset-project-choices`.
- **Codex.** В `enabled_tools` перечисли разрешённые имена из `tools/list`. Исключения `disabled_tools` применяются после этого списка. Для Bearer-токена параметр `bearer_token_env_var` принимает имя переменной окружения. Сам токен храни вне репозитория.

## Если что-то пошло не так

| Симптом | Что проверить |
| --- | --- |
| stdio сразу закрывается | Запусти команду из записи вручную. Ожидание ввода нормально. Проверь путь к интерпретатору, доступ к файлам, stderr и отсутствие приветствий в stdout |
| Есть соединение, но нет инструмента | Сверь [версию протокола и ответ tools/list](MCP%20%E2%80%94%20%D0%B0%D1%80%D1%85%D0%B8%D1%82%D0%B5%D0%BA%D1%82%D1%83%D1%80%D0%B0%20%D0%B8%20%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%20JSON-RPC.md), разрешённые инструменты и доверие к проекту. В Claude Code переподключи сервер через `/mcp` |
| HTTP отвечает 401 или 403 | Сверь URL, срок действия токена, права и политику сервера. Для OAuth проверь, вошёл ли ты под нужной учётной записью |
| Долгий запуск или зависший вызов | В Claude Code запуск регулирует `MCP_TIMEOUT`, вызов — `MCP_TOOL_TIMEOUT` или приоритетное поле `timeout` у сервера. Единицы — миллисекунды. В Codex параметры `startup_timeout_sec` и `tool_timeout_sec` задаются в секундах |
| Claude Code вынес ответ в файл | Сузь запрос или включи пагинацию. `MAX_MCP_OUTPUT_TOKENS` влияет на лимит токенов, но есть и отдельный порог размера текста |
| Не видно шаблона промпта в Claude Code | Проверь `prompts/list`. В меню ищи `/сервер:промпт (MCP)`. Работает и форма `/mcp__сервер__промпт` |

## Удаление тестовых настроек

Выполни только строки для добавленных через CLI серверов. Проектные записи, внесённые вручную, убери из соответствующих файлов.

<details><summary>Удалить оба тестовых сервера из личных настроек</summary>

```bash
set -eu
claude mcp remove glossary-lab --scope local
codex mcp remove glossary-lab
claude mcp remove docs-lab --scope local
codex mcp remove docs-lab
```

</details>

Примеры проверены на Linux с Claude Code 2.1.358 и Codex CLI 0.180.0 во временных профилях. Для stdio проверены регистрация и получение каталога инструментов в обоих клиентах. Для HTTP проверены регистрация адреса и форматы конфигурации. Вход в сторонний сервис через OAuth не выполнялся.

## 🔗 Ссылки

- [Безопасность MCP — права, секреты и подтверждение действий](%D0%91%D0%B5%D0%B7%D0%BE%D0%BF%D0%B0%D1%81%D0%BD%D0%BE%D1%81%D1%82%D1%8C%20MCP%20%E2%80%94%20%D0%BF%D1%80%D0%B0%D0%B2%D0%B0%2C%20%D1%81%D0%B5%D0%BA%D1%80%D0%B5%D1%82%D1%8B%20%D0%B8%20%D0%BF%D0%BE%D0%B4%D1%82%D0%B2%D0%B5%D1%80%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%B4%D0%B5%D0%B9%D1%81%D1%82%D0%B2%D0%B8%D0%B9.md)
- [Docker MCP Gateway — подключение профиля через stdio](Docker%20MCP%20Gateway%20%E2%80%94%20%D0%BF%D1%80%D0%BE%D1%84%D0%B8%D0%BB%D0%B8%20%D0%B8%20%D0%B4%D0%BE%D1%81%D1%82%D1%83%D0%BF%20%D0%BA%20%D0%B8%D0%BD%D1%81%D1%82%D1%80%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%B0%D0%BC.md)
- [Настройка MCP в Claude Code](https://code.claude.com/docs/en/mcp) · [Настройка MCP в Codex](https://developers.openai.com/codex/mcp/) · [Безопасность MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Команды Claude Code](../Agents/Claude/Claude%20Code%20%E2%80%94%20%D1%88%D0%BF%D0%B0%D1%80%D0%B3%D0%B0%D0%BB%D0%BA%D0%B0%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4.md) · [Подключение трекеров](../../VCS/Trackers/%D0%A2%D1%80%D0%B5%D0%BA%D0%B5%D1%80%D1%8B%20%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%20%E2%80%94%20%D1%81%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5%20%28%D1%82%D0%B0%D1%80%D0%B8%D1%84%D1%8B%20%D0%BE%D0%BA%D1%82%D1%8F%D0%B1%D1%80%D1%8C%202026%2C%20MCP%20%D0%B4%D0%BB%D1%8F%20Claude%2C%20self-hosted%20%D0%BD%D0%B0%20Gentoo%2C%20Debian%2C%20Arch%29.md)

#AI #MCP #Claude_Code #Codex #Настройка
