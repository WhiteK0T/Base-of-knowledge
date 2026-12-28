---
создал заметку: 2026-12-28T23:24:50
author: WhiteK0T
tags:
  - AI
  - MCP
  - Инструменты
  - Каталог
Источник:
  - https://github.com/modelcontextprotocol/servers
  - https://developers.openai.com/learn/docs-mcp
  - https://learn.microsoft.com/en-us/training/support/mcp
  - https://github.com/upstash/context7
  - https://github.com/github/github-mcp-server
  - https://docs.gitlab.com/user/model_context_protocol/mcp_server/
  - https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/
  - https://linear.app/docs/mcp
  - https://developers.notion.com/guides/mcp/get-started-with-mcp
  - https://mcp.sentry.dev/
  - https://github.com/microsoft/playwright-mcp
---

# MCP — каталог полезных серверов

Если хочется впервые попробовать [MCP](MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20Model%20Context%20Protocol.md), проще всего начать с **OpenAI Docs** для чтения документации или с **Time** для локального запуска. У обоих легко проверить результат независимо от ответа модели. Для работы с кодом выбери сервер своего Git-хостинга и ограничь его одним тестовым проектом.

В таблицах собраны 12 серверов. Название ведёт к инструкции владельца. Адрес в моноширинном шрифте предназначен для [настройки клиента](MCP%20%E2%80%94%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0%20Claude%20Code%20%D0%B8%20Codex%20CLI.md). Примеры первых запросов предполагают, что ты уже выбрал сервер и проверил права.

## Документация и примеры кода

| Сервер | Подключение | Что попробовать |
| --- | --- | --- |
| [OpenAI Docs](https://developers.openai.com/learn/docs-mcp) | `https://developers.openai.com/mcp`. Только чтение документации разработчика | Найди страницу о потоковых ответах Responses API и дай ссылку на нужный раздел |
| [Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp) | `https://learn.microsoft.com/api/mcp`. Поиск статей и примеров кода Microsoft | Найди документацию по сроку жизни сервисов в .NET DI и объясни разницу между scoped и singleton |
| [Context7](https://github.com/upstash/context7) | `https://mcp.context7.com/mcp`. Для ручной настройки проверь требования к ключу Upstash | Найди библиотеку по точному имени, уточни версию и покажи соответствующую сигнатуру метода |

Для сторонних библиотек полезно попросить источник и версию вместе с ответом. Не включай в поисковый запрос фрагменты приватного кода, если для поиска достаточно названия API.

## Репозитории и диагностика

| Сервер | Подключение | Что попробовать |
| --- | --- | --- |
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | `https://api.githubcopilot.com/mcp/` или локальный сервер. Можно ограничить группы инструментов | Перечисли три открытых pull request в тестовом репозитории и дай ссылки |
| [GitLab MCP Server](https://docs.gitlab.com/user/model_context_protocol/mcp_server/) | Путь `/api/v4/mcp` на своём экземпляре. Проверь доступность функции и OAuth у администратора | Покажи заголовок, состояние и автора указанного merge request |
| [Sentry MCP](https://mcp.sentry.dev/) | `https://mcp.sentry.dev/mcp` и OAuth. Для ограничения контекста можно добавить к пути идентификаторы организации и проекта | Сгруппируй ошибки тестового проекта за сутки. Верни идентификаторы и число событий без содержимого запросов |

Связанные заметки — [GitHub Issues и Projects](../../VCS/GitHub/GitHub%20Issues%20%2B%20Projects%20%E2%80%94%20%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%D0%B8%2C%20%D0%B4%D0%BE%D1%81%D0%BA%D0%B8%20%D0%B8%20%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D1%8B%20%D1%80%D1%8F%D0%B4%D0%BE%D0%BC%20%D1%81%20%D0%BA%D0%BE%D0%B4%D0%BE%D0%BC%20%28%D0%BF%D0%BE%D0%BB%D1%8F%2C%20%D0%B0%D0%B2%D1%82%D0%BE%D0%BC%D0%B0%D1%82%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%2C%20Actions%2C%20gh%2C%20MCP%29.md), [GitLab Issues и Boards](../../VCS/GitLab/GitLab%20Issues%20%2B%20Boards%20%E2%80%94%20%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%D0%B8%2C%20%D0%B4%D0%BE%D1%81%D0%BA%D0%B8%20%D0%BD%D0%B0%20%D0%BC%D0%B5%D1%82%D0%BA%D0%B0%D1%85%2C%20%D0%B2%D0%B5%D1%85%D0%B8%20%D0%B8%20%D1%8D%D0%BF%D0%B8%D0%BA%D0%B8%20%28Free%20%D0%B8%20Premium%2C%20quick%20actions%2C%20GitLab%20CE%20%D0%BD%D0%B0%20Gentoo%2C%20Debian%2C%20Arch%2C%20glab%2C%20MCP%29.md), [локальный индекс репозитория repowise](../Agents/Tooling/repowise%20%E2%80%94%20%D0%B8%D0%BD%D0%B4%D0%B5%D0%BA%D1%81%20%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%BE%D0%B9%20%D0%B1%D0%B0%D0%B7%D1%8B%20%D0%B4%D0%BB%D1%8F%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D1%87%D0%B5%D1%80%D0%B5%D0%B7%20MCP%20%28%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%C2%AB%E2%88%9296%25%20%D1%82%D0%BE%D0%BA%D0%B5%D0%BD%D0%BE%D0%B2%C2%BB%20%E2%80%94%20%D0%BD%D0%B0%20Claude%20Code%20%E2%88%9215%2C9%25%2C%20%D1%81%D0%B2%D0%BE%D0%B8%20%D0%B7%D0%B0%D0%BC%D0%B5%D1%80%D1%8B%2C%201%20%D0%93%D0%91%20%D0%B7%D0%B0%D0%B2%D0%B8%D1%81%D0%B8%D0%BC%D0%BE%D1%81%D1%82%D0%B5%D0%B9%29.md).

## Задачи и страницы команды

| Сервер | Подключение | Что попробовать |
| --- | --- | --- |
| [Atlassian MCP](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/) | `https://mcp.atlassian.com/v2/mcp`. Jira и Confluence в облаке, OAuth | По известному ключу задачи покажи статус и ссылки на связанные документы |
| [Linear](https://linear.app/docs/mcp) | `https://mcp.linear.app/mcp/readonly` открывает только чтение. Обычный адрес `https://mcp.linear.app/mcp` поддерживает и запись | Найди открытые задачи одного цикла и перечисли блокирующие связи |
| [Notion](https://developers.notion.com/guides/mcp/get-started-with-mcp) | `https://mcp.notion.com/mcp`. При входе проверь выбранное рабочее пространство | Найди тестовую страницу по заголовку и верни ссылку и список разделов |

Для сравнения интеграций см. [обзор трекеров](../../VCS/Trackers/%D0%A2%D1%80%D0%B5%D0%BA%D0%B5%D1%80%D1%8B%20%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%20%E2%80%94%20%D1%81%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5%20%28%D1%82%D0%B0%D1%80%D0%B8%D1%84%D1%8B%20%D0%BE%D0%BA%D1%82%D1%8F%D0%B1%D1%80%D1%8C%202026%2C%20MCP%20%D0%B4%D0%BB%D1%8F%20Claude%2C%20self-hosted%20%D0%BD%D0%B0%20Gentoo%2C%20Debian%2C%20Arch%29.md), [Claude Code с Jira](../../VCS/Trackers/Jira/06%20%E2%80%94%20Claude%20%2B%20Jira%20%E2%80%94%20MCP-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20Atlassian%2C%20acli%2C%20Claude%20Code%20%D0%B2%20CI%20%28%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%D0%B0%20%E2%86%92%20%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%20%E2%86%92%20PR%29.md) и [Linear](../../VCS/Trackers/Linear%20%E2%80%94%20%D0%B1%D1%8B%D1%81%D1%82%D1%80%D1%8B%D0%B9%20%D0%BE%D0%B1%D0%BB%D0%B0%D1%87%D0%BD%D1%8B%D0%B9%20%D1%82%D1%80%D0%B5%D0%BA%D0%B5%D1%80%20%D0%B4%D0%BB%D1%8F%20%D1%80%D0%B0%D0%B7%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B8%20%28%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D1%8B%2C%20%D1%86%D0%B8%D0%BA%D0%BB%D1%8B%2C%20%D0%BF%D1%80%D0%BE%D0%B5%D0%BA%D1%82%D1%8B%2C%20GitHub%20%D0%B8%20GitLab%2C%20%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D1%8B%2C%20%D0%BE%D1%84%D0%B8%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20MCP%20%D0%B4%D0%BB%D1%8F%20Claude%29.md). При первом подключении сверь результат с известной задачей в веб-интерфейсе. Одинаковые названия проектов встречаются в разных организациях.

## Локальные инструменты

| Сервер | Как ограничить доступ | Что попробовать |
| --- | --- | --- |
| [Time](https://github.com/modelcontextprotocol/servers/tree/main/src/time) | Запустить через [Docker MCP Gateway](Docker%20MCP%20Gateway%20%E2%80%94%20%D0%BF%D1%80%D0%BE%D1%84%D0%B8%D0%BB%D0%B8%20%D0%B8%20%D0%B4%D0%BE%D1%81%D1%82%D1%83%D0%BF%20%D0%BA%20%D0%B8%D0%BD%D1%81%D1%82%D1%80%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%B0%D0%BC.md) с одним `get_current_time` | Покажи текущее время в `Etc/UTC`. Сравни с системными часами |
| [Filesystem](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem) | Выделить тестовый каталог. Учитывать, что клиент с Roots может заменить исходный список доступных директорий. Для чтения дополнительно ограничить запись средствами ОС | Перечисли имена файлов в тестовой папке и прочитай один заранее созданный файл |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Использовать отдельный браузерный профиль. Флаг `--isolated` держит данные профиля в памяти. Для первого опыта выбери страницу без авторизации | Открой локальную тестовую страницу и верни заголовки и подписи кнопок |

Time и Filesystem входят в набор [эталонных реализаций MCP](https://github.com/modelcontextprotocol/servers). Авторы предназначают их для обучения и демонстрации SDK. Пример дальнейшей работы с браузером — [от Playwright MCP к воспроизводимому E2E-тесту](../../Education/Youtube/%D0%94%D0%B8%D0%B4%D0%B6%D0%B8%D1%82%D0%B0%D0%BB%D0%B8%D0%B7%D0%B8%D1%80%D1%83%D0%B9/E2E-%D1%82%D0%B5%D1%81%D1%82%D1%8B%20%D0%B1%D1%80%D0%B0%D1%83%D0%B7%D0%B5%D1%80%D0%B0%20%D1%81%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%BC%20Qwen3.6%20%D0%B8%20%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%BC%20pi%20%E2%80%94%20Playwright%20MCP%2C%20%D1%80%D1%83%D1%87%D0%BD%D0%BE%D0%B9%20%D0%BF%D1%80%D0%BE%D0%B3%D0%BE%D0%BD%20%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D1%8C%D1%8E%2C%20%D0%B7%D0%B0%D1%82%D0%B5%D0%BC%20%D0%B4%D0%B5%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D1%8B%D0%B9%20pytest.md).

## Как принять новый сервер

1. Сверь владельца, адрес или пакет, версию и способ входа по первоисточнику. Для облачного сервиса уточни, какие данные разрешено передавать.
2. Посмотри `tools/list` и оставь инструменты, необходимые для одной задачи. Выдай соответствующие права и в исходной системе.
3. Проверь один известный результат и один ожидаемый отказ на тестовых данных. Для закрытого проекта убедись, что в ответ не попали названия и фрагменты документов.
4. После обновления сравни перечень инструментов и разрешения. Если интеграция больше не нужна, удали подключение и отзови выданный доступ.

**Объём проверки на 28 декабря 2026 года.** Адреса и возможности сверены с документацией владельцев. В рамках подготовки каталога через Docker MCP Gateway запущен Time, проверены успешный запрос и отказ для отключённого инструмента. Остальные 11 серверов в этом обзоре не запускались. Внешние учётные записи не подключались.

## 🔗 Ссылки

- [Настройка Claude Code и Codex CLI](MCP%20%E2%80%94%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0%20Claude%20Code%20%D0%B8%20Codex%20CLI.md) · [Безопасность MCP](%D0%91%D0%B5%D0%B7%D0%BE%D0%BF%D0%B0%D1%81%D0%BD%D0%BE%D1%81%D1%82%D1%8C%20MCP%20%E2%80%94%20%D0%BF%D1%80%D0%B0%D0%B2%D0%B0%2C%20%D1%81%D0%B5%D0%BA%D1%80%D0%B5%D1%82%D1%8B%20%D0%B8%20%D0%BF%D0%BE%D0%B4%D1%82%D0%B2%D0%B5%D1%80%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%B4%D0%B5%D0%B9%D1%81%D1%82%D0%B2%D0%B8%D0%B9.md) · [Как читать ошибки JSON-RPC](MCP%20%E2%80%94%20%D0%B0%D1%80%D1%85%D0%B8%D1%82%D0%B5%D0%BA%D1%82%D1%83%D1%80%D0%B0%20%D0%B8%20%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%20JSON-RPC.md)

#AI #MCP #Инструменты #Каталог
