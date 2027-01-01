---
создал заметку: 2027-01-02T00:00:09+03:00
author: WhiteK0T
tags:
  - AI
  - Мониторинг
  - ClaudeCode
  - Codex
  - MCP
  - macOS
  - OpenSource
Источник:
  - https://t.me/open_source_friend/5928
  - https://github.com/sylearn/AIUsage
  - https://github.com/sylearn/AIUsage/releases/tag/v0.21.7
  - https://github.com/sylearn/AIUsage/blob/v0.21.7/README.md
  - https://github.com/sylearn/AIUsage/blob/v0.21.7/LICENSE
  - https://github.com/sylearn/AIUsage/blob/v0.21.7/docs/USAGE_AND_BILLING.md
  - https://github.com/sylearn/AIUsage/blob/v0.21.7/docs/CALL_ANALYTICS_DESIGN.md
  - https://github.com/sylearn/AIUsage/blob/v0.21.7/docs/AGENT_TOOL_LIBRARY.md
  - https://github.com/sylearn/AIUsage/blob/v0.21.7/docs/CLIPROXYAPI_INTEGRATION_DESIGN.md
  - https://github.com/sylearn/AIUsage/blob/v0.21.7/docs/PROXY_ARCHITECTURE.md
  - https://github.com/sylearn/AIUsage/blob/v0.21.7/THIRD_PARTY_NOTICES.md
  - https://github.com/sylearn/homebrew-tap/blob/main/Casks/aiusage.rb
  - https://github.com/router-for-me/CLIProxyAPI
  - https://support.apple.com/en-us/102445
  - https://github.com/sylearn/AIUsage/blob/v0.21.7/QuotaBackend/Sources/QuotaBackend/Utilities/QuotaPace.swift
  - https://github.com/sylearn/AIUsage/blob/v0.21.7/QuotaBackend/Sources/QuotaBackend/CallAnalytics/CodexCallEventSource.swift
  - https://github.com/sylearn/AIUsage/blob/v0.21.7/AIUsage/Views/CallAnalyticsView.swift
---

# 📊 AIUsage — квоты, токены и расходы Claude Code и Codex на macOS

[AIUsage](https://github.com/sylearn/AIUsage) — приложение для строки меню macOS. Оно показывает, сколько квоты осталось на каждом аккаунте, когда обновится лимит и на какие модели ушли токены. В той же панели можно найти старую сессию, посмотреть статистику вызовов MCP и переключить провайдера для клиента.

Например, ты работаешь в Codex по подписке, а часть задач отправляешь через платный API. В таком случае полезно отдельно проверить, хватит ли квоты до её обновления и сколько стоили запросы к API. Остаток квоты виден в Subscriptions, расходы по дням — в Usage.

## Хватит ли квоты до сброса

В **Subscriptions** собраны аккаунты Codex, Claude, GitHub Copilot и других сервисов. Нужные можно закрепить в строке меню. Полоса показывает долю оставшейся квоты, а отметка на ней — долю времени до сброса. Если полоса заканчивается левее отметки, квота расходуется быстрее, чем проходит время.

**Пример.** Лимит действует с 10:00 до 15:00. В 12:30 осталось 25 % квоты и 50 % времени. За 150 минут израсходовано 75 % лимита. При том же темпе оставшейся четверти хватит ещё на 50 минут, примерно до **13:20**. До обновления лимита останется 1 час 40 минут.

[Алгоритм прогноза](https://github.com/sylearn/AIUsage/blob/v0.21.7/QuotaBackend/Sources/QuotaBackend/Utilities/QuotaPace.swift) опирается на средний расход с начала периода. В первые 5 % периода приложение ещё не прогнозирует время исчерпания. Длинная задача или перерыв изменят оценку. В настройках можно включить уведомления о низком остатке и превышении дневного порога расходов.

## Какие расходы попадают в отчёт

На экране **Usage** данные сгруппированы по дням, клиентам и моделям. Для Claude Code и Codex есть [три представления](https://github.com/sylearn/AIUsage/blob/v0.21.7/docs/USAGE_AND_BILLING.md).

| Режим | Какие данные попадают в отчёт | Что означает сумма |
| :--- | :--- | :--- |
| `Proxy` | Запросы, прошедшие через прокси AIUsage | Расчёт по ценам модели на момент запроса |
| `Non-Proxy` | Токены из локальной истории за вычетом учтённых через прокси | Денежная оценка скрыта. Сюда попадают подписки, а у Codex также прямые обращения к сторонним API |
| `Combined` | Токены из обоих источников | Сумма относится только к части `Proxy` |

**Пример за день.** У Codex 120 000 токенов в `Non-Proxy` и 80 000 в `Proxy`. Допустим, для второй группы AIUsage показал 0,40 USD. В `Combined` получится **200 000 токенов и 0,40 USD**. Плата за подписку и возможный счёт за прямой вызов стороннего API в эти 0,40 USD не входят.

При расхождении со счётом провайдера сначала проверь источник запросов и наличие цены модели. Входные и выходные токены, а также чтение из кэша могут стоить по-разному. В статистике Codex приложение вычитает кэшированные токены из общего числа входных и считает их отдельно. Новая цена не меняет уже рассчитанную стоимость старых запросов.

У других клиентов свои источники. Например, для Pi, OpenClaw и Hermes приложение берёт сумму из записей клиента, а при отсутствии цены оценивает расходы по [ценам из каталога models.dev](https://github.com/sylearn/AIUsage/blob/v0.21.7/docs/USAGE_AND_BILLING.md#L139-L160). У Hermes расходы по дням могут быть приблизительными, поскольку он хранит накопленные значения по сессии и модели.

## Какие инструменты действительно используются

**Call analytics** показывает частоту вызовов инструментов, ошибки и длительность там, где она доступна. Панель выделяет навыки и MCP-серверы [без зарегистрированных вызовов за 60 дней](https://github.com/sylearn/AIUsage/blob/v0.21.7/AIUsage/Views/CallAnalyticsView.swift#L385-L405).

У [клиентов разные журналы](https://github.com/sylearn/AIUsage/blob/v0.21.7/docs/CALL_ANALYTICS_DESIGN.md). В Claude Code фиксируется вызов инструмента `Skill`. Для [Codex](https://github.com/sylearn/AIUsage/blob/v0.21.7/QuotaBackend/Sources/QuotaBackend/CallAnalytics/CodexCallEventSource.swift#L137-L161) AIUsage ищет в записях команд пути вида `skills/<имя>/SKILL.md`. Чтение файла при ревью тоже может попасть в статистику, а повторное применение уже прочитанной инструкции может остаться незамеченным.

Перед удалением проверь, какие клиенты используют каталог. Например, `~/.agents/skills` может быть общим для Codex и OpenCode. В [Tool library](https://github.com/sylearn/AIUsage/blob/v0.21.7/docs/AGENT_TOOL_LIBRARY.md) видны затронутые клиенты и будущие изменения. При отключении инструмента приложение сохраняет копию для восстановления.

## Аккаунты, прокси и CPA Gateway

В интерфейсе **аккаунт** соответствует входу по подписке, а **узел** описывает подключение к API с адресом, ключом и моделями. Если несколько клиентов используют одного провайдера, изменение его настроек затронет все связанные подключения.

| Задача | Что понадобится |
| :--- | :--- |
| Видеть остаток квоты и разбирать историю | Подключить нужный аккаунт и использовать локальные журналы. Для этого достаточно самого AIUsage |
| Менять модель в уже открытой сессии | [Global proxy](https://github.com/sylearn/AIUsage/blob/v0.21.7/docs/PROXY_ARCHITECTURE.md) даёт клиенту постоянный локальный адрес. Пока клиент использует этот адрес, AIUsage должен работать |
| Дать нескольким клиентам общий API | [CPA Gateway](https://github.com/sylearn/AIUsage/blob/v0.21.7/docs/CLIPROXYAPI_INTEGRATION_DESIGN.md) запускает [CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI) отдельным процессом. Компонент [обновляется отдельно](https://github.com/sylearn/AIUsage/blob/v0.21.7/THIRD_PARTY_NOTICES.md). По умолчанию шлюз доступен только на этом Mac |

Для личного мониторинга начни без прокси. Если решишь менять маршрутизацию, сохрани копии конфигураций клиентов. Проверь, куда будут передаваться запросы и разрешено ли использовать рабочую подписку с выбранным посредником.

## Первый запуск и локальные данные

> **Доступ к данным.** Автор указывает, что приложение не прошло [нотаризацию Apple](https://support.apple.com/en-us/102445). Оно может читать историю диалогов и менять конфигурации клиентов. По [описанию проекта](https://github.com/sylearn/AIUsage/blob/v0.21.7/README.md#L258-L276), учётные данные хранятся на Mac в зашифрованном виде, а ключ — в Keychain. Перед подключением рабочих аккаунтов оцени, допустим ли такой доступ. После очистки журнала запросов накопленная статистика остаётся в отдельном архиве.

1. Выбери [официальный релиз](https://github.com/sylearn/AIUsage/releases/tag/v0.21.7) или [Homebrew Cask автора](https://github.com/sylearn/homebrew-tap/blob/main/Casks/aiusage.rb). Для версии 0.21.7 требуется **macOS 14 Sonoma или новее**. Универсальная сборка работает на Mac с Apple Silicon и Intel. В релизе нет версий для Linux и Windows.
2. В **Subscriptions → Add Account** подключи один аккаунт и закрепи его в строке меню. Сравни остаток и время сброса с тем, что показывает сам сервис.
3. Открой **Usage** и проверь один день с известной нагрузкой. Если используешь прокси, сравни `Proxy` и `Non-Proxy`. Так проще заметить запросы без цены или расходы, которые прошли мимо прокси.
4. В **Sessions** попробуй поиск по названию проекта. [Полнотекстовый поиск](https://github.com/sylearn/AIUsage/blob/v0.21.7/README.md#L82-L98) по ответам и вызовам инструментов изначально выключен. Его индекс хранится в `~/Library/Caches/AIUsage` и удаляется при отключении функции.

**Если пользуешься Hermes и AIUsage 0.21.6**, перед изменением узлов обнови приложение. В [примечаниях к 0.21.7](https://github.com/sylearn/AIUsage/releases/tag/v0.21.7) автор описал исправление ошибки, из-за которой отключение узла могло удалить адрес API и ключ из раздела `model` в `config.yaml`.

## 🔗 Связанные заметки

- [abtop](abtop%20%E2%80%94%20htop%20%D0%B4%D0%BB%D1%8F%20AI-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D0%BA%D0%BE%D0%B4%D0%B0%20%28%D0%BC%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80%D0%B8%D0%BD%D0%B3%20%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B9%20Claude%20Code-Codex-OpenCode%29.md) — какие сессии Claude Code, Codex и OpenCode активны прямо сейчас. Работает в терминале, в том числе на Linux.
- [Claude Code Karma](Claude%20Code%20Karma%20%E2%80%94%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%B2%D0%B5%D0%B1-%D0%B4%D0%B0%D1%88%D0%B1%D0%BE%D1%80%D0%B4%20%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B9%20Claude%20Code%20%28%D0%B8%D1%81%D1%82%D0%BE%D1%80%D0%B8%D1%8F%2C%20%D1%81%D1%82%D0%BE%D0%B8%D0%BC%D0%BE%D1%81%D1%82%D1%8C%2C%20%D0%B6%D0%B8%D0%B2%D1%8B%D0%B5%20%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%20%D1%87%D0%B5%D1%80%D0%B5%D0%B7%20%D1%85%D1%83%D0%BA%D0%B8%29%2C%20%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B0%20%D0%B8%20%D0%BD%D1%8E%D0%B0%D0%BD%D1%81%D1%8B.md) — история сессий Claude Code и разбор отдельных шагов в браузере.
- [LiteLLM](../ProxyLLM/LiteLLM%20%E2%80%94%20%D0%B5%D0%B4%D0%B8%D0%BD%D1%8B%D0%B9%20%D1%88%D0%BB%D1%8E%D0%B7%20%28proxy%29%20%D0%BA%20100%2B%20LLM.md) — общий шлюз к моделям, виртуальные ключи и бюджеты команды.
- [Claudexor](../Agents/Tooling/Claudexor%20%28razzant%29%20%E2%80%94%20local-first%20%D0%BF%D1%83%D0%BB%D1%8C%D1%82%20%D0%BD%D0%B0%D0%B4%20%D0%BA%D0%BE%D0%B4%D0%B8%D0%BD%D0%B3-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%B0%D0%BC%D0%B8%20%28%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8-%D0%B0%D0%BA%D0%BA%D0%B0%D1%83%D0%BD%D1%82%2C%20%D1%80%D0%BE%D1%82%D0%B0%D1%86%D0%B8%D1%8F%20%D0%BA%D0%B2%D0%BE%D1%82%2C%20best-of-N%20%D1%81%20%D0%B0%D1%80%D0%B1%D0%B8%D1%82%D1%80%D0%BE%D0%BC%29%2C%20%D1%84%D0%B0%D0%BA%D1%82%D1%8B%20%D0%BF%D1%80%D0%BE%D1%82%D0%B8%D0%B2%20%D1%85%D0%B0%D0%B9%D0%BF%D0%B0.md) — управление несколькими агентами и профилями.

## Источники и границы проверки

Тема из [поста канала «Open Source»](https://t.me/open_source_friend/5928). Исходный код на Swift доступен под [Apache-2.0](https://github.com/sylearn/AIUsage/blob/v0.21.7/LICENSE). 2 января 2027 года проверены [релиз v0.21.7 от 30 декабря 2026 года](https://github.com/sylearn/AIUsage/releases/tag/v0.21.7), документация и исходные файлы этой версии.

Контрольная сумма SHA-256 архива `AIUsage-0.21.7-macOS.zip` совпала со значениями GitHub и Homebrew. Версия приложения и требования к macOS сверены по `Info.plist`, архитектуры — по исполняемому файлу Mach-O. Проверка проведена без запуска программы на Mac, подключения аккаунтов и прокси.

#AI #Мониторинг #ClaudeCode #Codex #MCP #macOS #OpenSource
