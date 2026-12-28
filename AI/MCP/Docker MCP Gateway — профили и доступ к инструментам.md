---
создал заметку: 2026-12-28T23:22:14
author: WhiteK0T
tags:
  - AI
  - MCP
  - Docker
  - Контейнеры
Источник:
  - https://docs.docker.com/ai/mcp-catalog-and-toolkit/mcp-gateway/
  - https://docs.docker.com/ai/mcp-catalog-and-toolkit/profiles/
  - https://docs.docker.com/reference/cli/docker/mcp/gateway/run/
  - https://github.com/docker/mcp-gateway/releases/tag/v0.44.3
  - https://github.com/modelcontextprotocol/servers/tree/main/src/time
---

# Docker MCP Gateway — профили и доступ к инструментам

[Docker MCP Gateway](https://docs.docker.com/ai/mcp-catalog-and-toolkit/mcp-gateway/) даёт клиенту одну точку подключения к нескольким [MCP-серверам](MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20Model%20Context%20Protocol.md). Например, для работы с документацией можно собрать профиль с поиском и чтением файлов, а для выпуска версии — отдельный профиль с доступом к CI. Один и тот же профиль можно подключить к разным агентам.

| Компонент | За что отвечает |
| --- | --- |
| **Catalog** | Хранит описания серверов, образы, инструменты и параметры запуска |
| **Profile** | Определяет доступные серверы и набор инструментов для конкретной задачи |
| **Gateway** | Отвечает на `tools/list`, направляет `tools/call` нужному серверу и управляет запуском локальных контейнеров |
| **Toolkit** | Даёт интерфейс управления в Docker Desktop и команды `docker mcp` |

При подключении по stdio агент запускает процесс шлюза. Для контейнерного сервера шлюз обращается к Docker Engine, передаёт вызов и возвращает результат. Для удалённой интеграции данные по-прежнему уходят внешнему сервису.

## Что понадобится

- **Docker Desktop.** Проверь, включён ли MCP Toolkit. Профили можно создавать в интерфейсе. При таком варианте Desktop сам управляет шлюзом.
- **Docker Engine без Desktop.** [Скачай плагин](https://github.com/docker/mcp-gateway/releases) для своей ОС и архитектуры. На Linux с Docker CLI, в том числе Gentoo, Debian, Ubuntu и Arch, распакуй исполняемый файл в `~/.docker/cli-plugins/docker-mcp` и дай владельцу право на запуск. Сверь SHA-256 архива с данными релиза. Убедись, что `docker version` показывает клиент и сервер, а `docker mcp version` выводит версию плагина.

Тест ниже выполнен на Linux x86-64 с Docker Engine 29.10.0 и **плагином v0.44.3**. На GitHub этот выпуск помечен как предварительный. В нём на самостоятельном Engine поддержка профилей по умолчанию была выключена, а динамическое подключение серверов включено. В других выпусках проверь `docker mcp feature ls`.

## Практикум с сервером Time

Сервер [Time](https://github.com/modelcontextprotocol/servers/tree/main/src/time) умеет получать время и переводить его между часовыми поясами. Оставим только `get_current_time`. Проверим, что второй инструмент нельзя вызвать даже по известному имени.

### 1. Отделить тестовые настройки

Пример рассчитан на Linux с локальным Docker Engine через стандартный сокет и плагином в домашнем каталоге. Временный профиль не наследует выбранный через файлы Docker context и сохранённые в них настройки авторизации. Если Docker работает через удалённый контекст, сначала проверь, к какому Engine обратится CLI.

Сохрани три блока в отдельном каталоге. Открой там **новую оболочку Bash** и выполни `source ./env.sh`. Текущая оболочка получит временные `HOME` и `DOCKER_CONFIG`. Дальнейшие команды выполняй в ней. Не запускай здесь агент со своей основной конфигурацией.

<details><summary>env.sh · временный каталог для настроек Docker CLI и плагина</summary>

```bash
plugin="$HOME/.docker/cli-plugins/docker-mcp"
test -x "$plugin" || exit 1
lab=$(mktemp -d) || exit 1
export HOME="$lab"
export DOCKER_CONFIG="$HOME/.docker"
mkdir -p "$DOCKER_CONFIG/cli-plugins"
cp "$plugin" "$DOCKER_CONFIG/cli-plugins/docker-mcp"
docker version
```

</details>

### 2. Создать профиль и ограничить инструменты

Запусти `bash setup.sh`. Скрипт изменяет флаги плагина в активной конфигурации, поэтому сначала выполни шаг 1. Отключение `dynamic-tools` убирает встроенные средства поиска и добавления других серверов. Фильтр `time.convert_time` действует внутри профиля `time-lab`.

<details><summary>setup.sh · каталог Docker, профиль time-lab и проверка запуска</summary>

```bash
#!/usr/bin/env bash
set -eu
docker mcp version
docker mcp feature ls
docker mcp feature enable profiles
docker mcp feature disable dynamic-tools
docker mcp catalog pull mcp/docker-mcp-catalog
docker mcp profile create --name time-lab --id time-lab \
  --server catalog://mcp/docker-mcp-catalog/time
docker mcp profile tools time-lab --disable time.convert_time
docker mcp profile show time-lab
docker mcp gateway run --profile time-lab --dry-run
```

</details>

**У `--dry-run` есть побочные эффекты.** В тесте шлюз проверил и скачал образ, запустил контейнер для получения каталога и сообщил об одном инструменте. Затем завершился, не перейдя в режим ожидания подключений. Временный `HOME` отделяет конфигурацию, но образы хранятся в общем Docker Engine.

### 3. Подключить клиент

<details><summary>start.sh · входная точка stdio для тестового клиента</summary>

```bash
#!/usr/bin/env bash
exec docker mcp gateway run --profile time-lab
```

</details>

Временный клиент, запущенный в той же оболочке, может использовать `bash` с абсолютным путём к `start.sh`. При ручном запуске `bash start.sh` шлюз ждёт сообщения JSON-RPC в stdin. Для постоянной работы сначала создай проверенный профиль в обычной конфигурации, затем в [настройках клиента](MCP%20%E2%80%94%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0%20Claude%20Code%20%D0%B8%20Codex%20CLI.md) укажи команду `docker` и отдельные аргументы `mcp`, `gateway`, `run`, `--profile`, `time-lab`. У клиента должен быть доступ к тому же профилю и Engine.

| Проверка через stdio | Результат теста |
| --- | --- |
| `initialize` | Согласована редакция `2025-11-25` |
| `tools/list` | В списке только `get_current_time` |
| Вызов `get_current_time` с `timezone` равным `Etc/UTC` | Получены время, часовой пояс и признак летнего времени |
| Прямой вызов `convert_time` | Ошибка JSON-RPC `-32602`, инструмент неизвестен |

После отключения клиента выполни `docker mcp profile remove time-lab` во временной оболочке. Запомни путь из переменной `lab`, выйди из Bash и удали только созданный временный каталог, если он больше не нужен. Удаление профиля не очищает кэш образов Docker.

## Что проверить перед рабочим запуском

- Не соединяй в одном профиле чтение конфиденциальных данных и свободную отправку наружу без явной необходимости. При добавлении сервера проверь инструменты заново.
- В `profile show` сравни источник, digest образа, тома и необходимые секреты. После смены версии повтори отрицательный тест. Запрет одного имени не заблокирует новый инструмент с другим именем.
- Не передавай контейнеру с инструментом сокет Docker или весь домашний каталог. Изоляция [контейнера](../../Linux/Containers/%D0%92%D0%BD%D1%83%D1%82%D1%80%D0%B8%20%D1%8F%D0%B4%D1%80%D0%B0%20Docker%20%E2%80%94%20%D1%87%D1%82%D0%BE%20%D0%BF%D1%80%D0%BE%D0%B8%D1%81%D1%85%D0%BE%D0%B4%D0%B8%D1%82%20%D0%BF%D1%80%D0%B8%20%D0%B7%D0%B0%D0%BF%D1%83%D1%81%D0%BA%D0%B5%20%D0%BA%D0%BE%D0%BD%D1%82%D0%B5%D0%B9%D0%BD%D0%B5%D1%80%D0%B0%20%28namespaces%2C%20cgroups%2C%20OverlayFS%2C%20runc%29.md) зависит от выданных прав и подключённых ресурсов.
- Учитывай журналы вызовов. В проверенной версии включено сканирование аргументов и ответов на секреты. Оно не гарантирует обнаружения всех чувствительных данных. Для теста времени токены не требовались.

## 🔗 Ссылки

- [Безопасность MCP — права, секреты и подтверждение действий](%D0%91%D0%B5%D0%B7%D0%BE%D0%BF%D0%B0%D1%81%D0%BD%D0%BE%D1%81%D1%82%D1%8C%20MCP%20%E2%80%94%20%D0%BF%D1%80%D0%B0%D0%B2%D0%B0%2C%20%D1%81%D0%B5%D0%BA%D1%80%D0%B5%D1%82%D1%8B%20%D0%B8%20%D0%BF%D0%BE%D0%B4%D1%82%D0%B2%D0%B5%D1%80%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%B4%D0%B5%D0%B9%D1%81%D1%82%D0%B2%D0%B8%D0%B9.md)
- [Профили Docker MCP](https://docs.docker.com/ai/mcp-catalog-and-toolkit/profiles/) · [Параметры gateway run](https://docs.docker.com/reference/cli/docker/mcp/gateway/run/) · [Исходники плагина](https://github.com/docker/mcp-gateway)
- [Как работает обмен JSON-RPC](MCP%20%E2%80%94%20%D0%B0%D1%80%D1%85%D0%B8%D1%82%D0%B5%D0%BA%D1%82%D1%83%D1%80%D0%B0%20%D0%B8%20%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%20JSON-RPC.md) · [Что происходит при запуске контейнера](../../Linux/Containers/%D0%92%D0%BD%D1%83%D1%82%D1%80%D0%B8%20%D1%8F%D0%B4%D1%80%D0%B0%20Docker%20%E2%80%94%20%D1%87%D1%82%D0%BE%20%D0%BF%D1%80%D0%BE%D0%B8%D1%81%D1%85%D0%BE%D0%B4%D0%B8%D1%82%20%D0%BF%D1%80%D0%B8%20%D0%B7%D0%B0%D0%BF%D1%83%D1%81%D0%BA%D0%B5%20%D0%BA%D0%BE%D0%BD%D1%82%D0%B5%D0%B9%D0%BD%D0%B5%D1%80%D0%B0%20%28namespaces%2C%20cgroups%2C%20OverlayFS%2C%20runc%29.md)

#AI #MCP #Docker #Контейнеры
