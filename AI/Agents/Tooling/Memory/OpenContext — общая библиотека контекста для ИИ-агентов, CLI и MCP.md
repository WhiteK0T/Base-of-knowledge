---
создал заметку: 2027-01-02T03:05:53
author: WhiteK0T
tags:
  - AI
  - Агенты
  - Память
  - OpenContext
  - Markdown
  - MCP
  - Codex
Источник:
  - https://t.me/open_source_friend/5965
  - https://github.com/0xranx/OpenContext
  - https://0xranx.github.io/OpenContext/en/usage/
  - https://github.com/0xranx/OpenContext/releases/tag/desktop-v0.2.7
  - https://registry.npmjs.org/@aicontextlab/cli/0.2.2
  - https://developers.openai.com/codex/mcp/
---

# OpenContext — общая библиотека контекста для ИИ-агентов, CLI и MCP

[OpenContext](https://github.com/0xranx/OpenContext) хранит решения по проектам в локальной библиотеке Markdown. К ней можно обращаться из разных репозиториев и сессий через команду `oc` или MCP. Что именно сохранить, решает человек или агент. Чтобы воспользоваться решением в новом чате, агенту нужно найти и прочитать соответствующую заметку.

Например, при разработке сервиса заказов команда договорилась повторять запрос после тайм-аута с прежним `Idempotency-Key`. Спустя месяц агент пишет клиентскую библиотеку в другом репозитории. Если у него есть доступ к библиотеке, задачу можно сформулировать так.

> Найди в папке `orders` правило повтора запроса после тайм-аута. Покажи, как оно влияет на код клиента, и укажи ссылку на документ.

## Где лежат данные

По умолчанию библиотека общая для проектов одного пользователя. Переменная `OPENCONTEXT_ROOT` задаёт другой корневой каталог. Чтобы CLI и MCP видели одни и те же документы, оба процесса должны использовать одну библиотеку.

| Путь по умолчанию | Что там хранится |
| :--- | :--- |
| `~/.opencontext/contexts/` | Папки и файлы `.md`. Текст можно читать и править обычным редактором |
| `~/.opencontext/opencontext.db` | База SQLite с описаниями, путями и постоянными идентификаторами документов |
| `~/.opencontext/lancedb/` | Данные поискового индекса LanceDB |

У документа есть ссылка вида `oc://doc/<UUID>`. Если переименовать файл через `oc doc rename`, по прежнему идентификатору можно узнать новый путь. Для переноса библиотеки с сохранением таких ссылок важны и Markdown-файлы, и база с идентификаторами.

## Как начать

Настольное приложение и CLI выпускаются отдельно. На 2 января 2027 года доступны следующие версии.

- [Desktop 0.2.7](https://github.com/0xranx/OpenContext/releases/tag/desktop-v0.2.7) — графический редактор и поиск. Выпущены AppImage для Linux x86-64, универсальный DMG для macOS и установщики EXE/MSI для Windows x64. Приложение [запускает агентов](https://github.com/0xranx/OpenContext/blob/desktop-v0.2.7/src-tauri/src/commands/agent.rs#L544-L569) через CLI Codex, адаптер Claude Code или OpenCode. Для работы с моделью понадобится авторизация в выбранном агенте.
- [CLI 0.2.2](https://registry.npmjs.org/@aicontextlab/cli/0.2.2) — npm-пакет `@aicontextlab/cli`. В него входят команды для работы с библиотекой, локальный веб-интерфейс и MCP-сервер. Этого достаточно для примеров ниже.

Для CLI нужны Node.js, npm и подходящий [нативный модуль](https://registry.npmjs.org/@aicontextlab/core-native/0.2.1). В Gentoo, Debian/Ubuntu и Arch Linux на x86-64 с glibc можно использовать готовый модуль `linux-x64-gnu`. При установке оставь включёнными дополнительные зависимости npm (`optionalDependencies`). Для Linux на ARM, в том числе роутеров с Entware, готового модуля в этой версии нет.

<details>
<summary>Установить CLI через npm и проверить версию</summary>

```bash
npm install --global --ignore-scripts @aicontextlab/cli@0.2.2
npm list --global --depth=0 @aicontextlab/cli
oc --help
```

</details>

Установка с `--global` использует текущий префикс npm. Проверь, что его каталог с командами есть в `PATH` у терминала и у агента. Для просмотра и правки документов в браузере запусти `oc ui --no-open` и открой `http://127.0.0.1:4321/`. Если документы конфиденциальны, сначала проверь настройки индексации ниже.

## Первое решение без API-ключа

Пример создаёт отдельную библиотеку и записывает в неё правило для сервиса заказов. Затем файл получает новое имя, а команда `oc doc resolve` находит его по сохранённому ID. Команды выполняются в подоболочке Bash. После выхода настройки оболочки восстановятся. Временный каталог останется по пути из первой строки вывода.

<details>
<summary>Создать заметку, получить список документов и найти файл по прежнему ID</summary>

```bash
(
  set -eu
  demo=$(mktemp -d)
  printf 'Каталог примера — %s\n' "$demo"
  mkdir "$demo/project"
  cd "$demo/project"
  export OPENCONTEXT_ROOT="$demo/store"
  unset OPENCONTEXT_CONTEXTS_ROOT OPENCONTEXT_DB_PATH
  oc init --no-cursor --no-claude --no-codex
  oc folder create orders -d "Сервис заказов"
  oc doc create orders retries.md -d "Правило повтора запроса"
  printf '%s\n' 'После тайм-аута повторяем запрос с тем же Idempotency-Key.' \
    > "$OPENCONTEXT_ROOT/contexts/orders/retries.md"

  oc context manifest orders --limit 5 --llm
  cat "$OPENCONTEXT_ROOT/contexts/orders/retries.md"

  id=$(oc doc id orders/retries.md)
  oc doc rename orders/retries.md retry-policy.md
  oc doc resolve "$id"
)
```

</details>

В выводе `manifest` видны описание, пути и постоянная ссылка. Параметр `--llm` меняет формат списка. Само правило выводит `cat`. В конце команда `oc doc resolve` должна вернуть `rel_path` со значением `orders/retry-policy.md`.

В CLI 0.2.2 стоит явно задавать `--limit`. Без него [команда передаёт `null`](https://github.com/0xranx/OpenContext/blob/9c26c0ba35249b26b5325abcd9c79703a220536f/bin/oc.js#L513-L537) в нативный модуль. На Linux x86-64 с `core-native` 0.2.1 это привело к ошибке `ManifestOptions.limit`. С `--limit 5` команда отработала.

## Как подключить агента

**Сначала проверь рабочий каталог.** Команда `oc init` [обновляет инструкции](https://github.com/0xranx/OpenContext/blob/9c26c0ba35249b26b5325abcd9c79703a220536f/src/core/agents.js#L447-L483) в `AGENTS.md` текущего проекта и `agents/AGENTS.md` внутри библиотеки. Это происходит даже с тремя флагами `--no-…` из примера. В проектный файл попадает абсолютный путь к локальным инструкциям. Перед коммитом проверь изменения.

Параметр `--tools` позволяет выбрать, какие клиенты настроить. Доступны Cursor, Claude Code и Codex. Например, `oc init --tools codex` создаёт пять навыков для загрузки контекста, поиска, создания и обновления записей и справки. Для Cursor и Claude Code предусмотрены также команды с префиксом `/`.

### Codex CLI

В чистом профиле Codex CLI 0.180.0 после `oc init --tools codex` появился файл `~/.codex/mcp.json`, но список `codex mcp list` остался пустым. Если сервера `opencontext` в списке нет, его можно [зарегистрировать через Codex](https://developers.openai.com/codex/mcp/). Команда ниже меняет пользовательский `~/.codex/config.toml` и использует обычную библиотеку, если `OPENCONTEXT_ROOT` не задан.

<details>
<summary>Зарегистрировать сервер по stdio и проверить список MCP-серверов Codex</summary>

```bash
codex mcp add opencontext -- oc mcp
codex mcp list
```

</details>

В списке должна появиться строка `opencontext` с командой `oc`, аргументом `mcp` и статусом `enabled`. В Claude Code проверь список серверов в меню `/mcp`. Для ручной настройки см. [руководство Claude Code](https://code.claude.com/docs/en/mcp).

### Что получает агент через MCP

В [сервере CLI 0.2.2](https://github.com/0xranx/OpenContext/blob/9c26c0ba35249b26b5325abcd9c79703a220536f/src/mcp/server.js) десять инструментов. Вот как агент может воспользоваться правилом из примера, если подключён к той же библиотеке.

1. Через `oc_manifest` получить список документов папки `orders`. По умолчанию сервер вернёт до десяти записей. Если уже известен UUID, можно сразу вызвать `oc_resolve`.
2. Выбрать документ по описанию и прочитать файл по пути из поля `abs_path`. Инструменты `oc_manifest` и `oc_resolve` возвращают метаданные, поэтому для чтения полного текста агенту понадобится собственный инструмент доступа к файлам.
3. В ответе сослаться на документ через `oc://doc/<UUID>`. Если правило изменилось, согласовать правку с владельцем и обновить исходную запись.

Если агент видит список, но не может прочитать файл за пределами рабочей папки, проверь разрешения на нужный каталог. Для разовой задачи можно передать агенту только выбранную заметку. У сервера также есть операции записи, включая `oc_create_doc` и `oc_set_doc_desc`.

## Поиск и передача данных

Для небольшой библиотеки можно обойтись списком документов и локальным поиском по файлам. Встроенный `oc search` работает с индексом. Его создаёт `oc index build`, состояние показывает `oc index status`. При запуске веб-интерфейса приложение также [пытается запустить фоновую синхронизацию индекса](https://github.com/0xranx/OpenContext/blob/9c26c0ba35249b26b5325abcd9c79703a220536f/src/ui/server.js#L35-L44) с интервалом пять минут.

По [настройкам по умолчанию](https://github.com/0xranx/OpenContext/blob/desktop-v0.2.7/crates/opencontext-core/src/search/config.rs) для получения векторных представлений текста используется модель `text-embedding-3-small` через API OpenAI. Адрес сервиса, модель и ключ задают `EMBEDDING_API_BASE`, `EMBEDDING_MODEL` и `EMBEDDING_API_KEY`. Если отдельный ключ не указан, программа может взять `OPENAI_API_KEY` из окружения.

| Операция | Что получил сервис эмбеддингов при проверке |
| :--- | :--- |
| `oc index build` | Текст фрагмента тестовой заметки |
| `oc search Idempotency --mode keyword` | На готовом индексе запроса к сервису не было. Без настроенного ключа CLI завершился с ошибкой даже в этом режиме |
| `oc search Idempotency --mode vector` | Текст поискового запроса |
| `oc search Idempotency --mode hybrid` (по умолчанию) | Текст поискового запроса |

Режим `keyword` сам по себе не гарантирует, что содержимое файлов останется на компьютере. Перед индексацией проверь адрес сервиса и состав библиотеки. Для работы с закрытыми данными без внешнего API можно читать Markdown напрямую и искать по нему локально. Отдельно учитывай, какие фрагменты агент отправит своей модели.

Проверка проводилась на Linux x86-64 с Node.js 26.15.1 и npm 12.2.3. Для эмбеддингов использовалась локальная заглушка, которая регистрировала входящие запросы и возвращала тестовые векторы. Оценить качество смыслового поиска на таких векторах нельзя.

## 🔗 Связанные заметки

- [Obsidian Mind](Obsidian%20Mind%20%E2%80%94%20%D0%BF%D0%BE%D1%81%D1%82%D0%BE%D1%8F%D0%BD%D0%BD%D0%B0%D1%8F%20%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C%20%D0%B4%D0%BB%D1%8F%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D0%B2%20Obsidian-%D1%85%D1%80%D0%B0%D0%BD%D0%B8%D0%BB%D0%B8%D1%89%D0%B5.md) — как использовать хранилище Obsidian для памяти агента.
- [Memora](Memora%20%28agentic-box%29%20%E2%80%94%20%D0%BF%D0%BE%D1%81%D1%82%D0%BE%D1%8F%D0%BD%D0%BD%D0%B0%D1%8F%20%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C%20%D0%B4%D0%BB%D1%8F%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D1%87%D0%B5%D1%80%D0%B5%D0%B7%20MCP.md) — память через MCP с SQLite и графом связей.
- [Настройка MCP в Claude Code и Codex CLI](../../../MCP/MCP%20%E2%80%94%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0%20Claude%20Code%20%D0%B8%20Codex%20CLI.md) — где клиенты хранят настройки и как проверить подключение.
- [Безопасность MCP](../../../MCP/%D0%91%D0%B5%D0%B7%D0%BE%D0%BF%D0%B0%D1%81%D0%BD%D0%BE%D1%81%D1%82%D1%8C%20MCP%20%E2%80%94%20%D0%BF%D1%80%D0%B0%D0%B2%D0%B0%2C%20%D1%81%D0%B5%D0%BA%D1%80%D0%B5%D1%82%D1%8B%20%D0%B8%20%D0%BF%D0%BE%D0%B4%D1%82%D0%B2%D0%B5%D1%80%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%B4%D0%B5%D0%B9%D1%81%D1%82%D0%B2%D0%B8%D0%B9.md) — права на файлы, секреты и подтверждение действий.

## 🔗 Источники

- [Исходный пост @open_source_friend](https://t.me/open_source_friend/5965) · [репозиторий OpenContext](https://github.com/0xranx/OpenContext) · [руководство по работе с библиотекой](https://0xranx.github.io/OpenContext/en/usage/).
- У проекта расходятся сведения о лицензии. В [корневом файле LICENSE](https://github.com/0xranx/OpenContext/blob/desktop-v0.2.7/LICENSE) указана MIT, в [метаданных npm-пакета 0.2.2](https://registry.npmjs.org/@aicontextlab/cli/0.2.2) — Apache-2.0.

#AI #Агенты #Память #OpenContext #Markdown #MCP #Codex
