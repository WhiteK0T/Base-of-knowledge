---
создал заметку: 2026-10-27T20:30:00
author: WhiteK0T
tags:
  - AI
  - Агенты
  - Codex
  - OpenAI
  - CLI
Источник:
  - https://github.com/openai/codex
  - https://learn.chatgpt.com/docs/codex/cli
  - https://learn.chatgpt.com/docs/developer-commands?surface=cli
  - https://learn.chatgpt.com/docs/agent-approvals-security
  - https://learn.chatgpt.com/docs/config-file/config-reference
  - https://learn.chatgpt.com/docs/non-interactive-mode
  - https://learn.chatgpt.com/docs/pricing
  - https://github.com/openai/codex/releases/tag/rust-v0.180.0
  - https://learn.chatgpt.com/docs/changelog
  - https://developers.openai.com/api/docs/guides/model-selection
  - https://learn.chatgpt.com/docs/agent-configuration/speed
  - https://learn.chatgpt.com/docs/auth
  - https://learn.chatgpt.com/docs/build-skills
  - https://learn.chatgpt.com/docs/customization/memories
  - https://learn.chatgpt.com/docs/long-running-work
  - https://learn.chatgpt.com/docs/hooks
  - https://learn.chatgpt.com/docs/agent-configuration/subagents
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/config/mod.rs
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/config/managed_config_tests.rs
  - https://archlinux.org/packages/extra/x86_64/openai-codex/
  - https://gpo.zugaina.org/dev-util/codex-bin
  - https://gpo.zugaina.org/dev-util/codex
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/config.schema.json
  - https://learn.chatgpt.com/docs/sandboxing
---

# 🤖 Codex CLI (OpenAI) — терминальный агент для программирования

**Codex CLI** — терминальный агент OpenAI для работы с кодом. В локальном режиме он читает репозиторий, редактирует файлы и запускает команды на вашей машине. При использовании моделей OpenAI запросы и нужный для задачи контекст обрабатываются на стороне сервиса. Границы доступа к файлам, сеть для команд и порядок одобрений настраиваются отдельно.

CLI написан на Rust и распространяется под Apache-2.0. Войти можно через ChatGPT или по API-ключу.

Проверено **2 января 2027 года** по [релизу 0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0) от 23 декабря 2026 года, [журналу изменений OpenAI](https://learn.chatgpt.com/docs/changelog) и справке этой версии на Linux. На тот же релиз указывает метка `latest` у `@openai/codex` в npm.

> [!info] Коротко
>
> | Параметр | Значение |
> | :--- | :--- |
> | Репозиторий | [openai/codex](https://github.com/openai/codex) |
> | Версия | **0.180.0**. Локальную версию покажет `codex --version` |
> | Платформы | macOS, Linux x86-64 и ARM64, Windows (PowerShell или WSL2) |
> | Песочница Linux | `bubblewrap` и seccomp. Для изоляции нужны разрешённые ядром пространства имён |
> | Вход | ChatGPT с доступом к CLI или API-ключ с отдельной оплатой |
> | Модели | GPT-6.2 Sol, GPT-6.3 Astra и другие доступные в `/model`. Локальные провайдеры — Ollama и LM Studio |
> | Конфиг | `~/.codex/config.toml`, инструкции — `AGENTS.md` |

Как работать с Codex изо дня в день — в [гайде](Codex%20CLI%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md), быстрый справочник с постером для второго монитора — в [шпаргалке](Codex%20CLI%20%E2%80%94%20%D1%88%D0%BF%D0%B0%D1%80%D0%B3%D0%B0%D0%BB%D0%BA%D0%B0%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4.md).

## 🧭 Где CLI в семействе Codex

Выбор интерфейса и места выполнения задачи влияет на то, какие файлы, инструменты и учётные данные увидит агент.

| Продукт | Что это | Как открыть из CLI |
| :--- | :--- | :--- |
| **Codex CLI** | агент в терминале (эта заметка) | `codex` |
| **Расширение для IDE** | Делит с CLI настройки Codex на том же компьютере | `/ide` добавляет в контекст открытые файлы и выделение из подключённого редактора |
| **Десктоп-приложение ChatGPT** | Рабочая среда с графическим интерфейсом для macOS и Windows | `codex app`, в поддерживаемой сессии — `/app` |
| **Codex Cloud** | Задачи в облачном окружении. Для старта нужен доступ к нему | `codex --cloud` или `codex exec --cloud`. Сохранённое окружение выбирает `--env <ID>` |

В версии 0.180.0 облачный запуск задаётся флагом `--cloud`. Старых подкоманд `codex cloud` и `codex apply` в CLI этой версии нет. Перед запуском сверьте справку именно для выбранного режима — `codex --help` и `codex exec --help` различаются.

## 💻 Установка и обновление

Выберите один способ установки. Обновляйте CLI тем же способом, чтобы разные копии в `PATH` не перекрывали друг друга.

| Система | Как поставить |
| :--- | :--- |
| **Gentoo** | В оверлее `gentoo-zh` есть [dev-util/codex-bin](https://gpo.zugaina.org/dev-util/codex-bin) и [dev-util/codex](https://gpo.zugaina.org/dev-util/codex) версии 0.180.0 под `~amd64` и `~arm64`. Первый пакет ставит готовую сборку, второй собирается из исходников |
| **Debian / Ubuntu** | Установить `bubblewrap` через APT. Для CLI использовать [официальный установщик](https://learn.chatgpt.com/docs/codex/cli) или `npm i -g @openai/codex` с поддерживаемой версией Node.js |
| **Arch Linux** | В `extra` есть [openai-codex](https://archlinux.org/packages/extra/x86_64/openai-codex/) 0.180.0, `bubblewrap` входит в зависимости. Установка — `sudo pacman -S openai-codex`. Пакет `openai-codex-bin` в AUR поддерживается отдельно |
| **Entware** | В индексах `armv7sf` и `aarch64` пакет Codex CLI не найден. Для ARMv7 готовой сборки в релизе нет. Практичнее работать с копией проекта на ПК или сервере |
| **macOS / Windows** | [Инструкции OpenAI](https://learn.chatgpt.com/docs/codex/cli) для своей ОС. В macOS доступен Homebrew Cask `codex`. Для Linux-окружения на Windows используйте WSL2 |

<details><summary>Gentoo · установка готовой сборки через Portage</summary>

Выполняйте с правами администратора. Если оверлей уже подключён, достаточно синхронизировать его. Сначала посмотрите план установки.

```bash
eselect repository enable gentoo-zh
emaint sync -r gentoo-zh
emerge --pretend --verbose dev-util/codex-bin::gentoo-zh
```

Если Portage укажет на нестабильное ключевое слово, разрешите его адресно для `dev-util/codex-bin::gentoo-zh` в `/etc/portage/package.accept_keywords/`. Выберите `~amd64` или `~arm64` под свою архитектуру.

```bash
emerge --ask dev-util/codex-bin::gentoo-zh
codex --version
```

</details>

Для поддерживаемых установок доступна команда `codex update`. Если CLI установлен через npm, повторите `npm i -g @openai/codex`. Пакеты Portage, pacman и Homebrew обновляйте через свой менеджер пакетов.

Автодополнение для Bash подключается через `eval "$(codex completion bash)"`. Встроенный генератор поддерживает также Zsh, Fish, PowerShell и Elvish.

**Песочница на Linux.** Установите системный `bubblewrap`. При ошибке создания пространства имён проверьте ограничения ядра и контейнера. На Ubuntu 24.04 может потребоваться профиль AppArmor для `bwrap`. Подробности и диагностика — в [руководстве по песочнице](https://learn.chatgpt.com/docs/sandboxing).

## 🔑 Вход и тарифы

| Способ | Команда | Когда |
| :--- | :--- | :--- |
| Через ChatGPT | `codex login` — открывает браузер | обычный случай: расход идёт из лимитов подписки |
| Device code | `codex login --device-auth` | сервер без браузера (бета; включается в настройках безопасности ChatGPT) |
| Проброс порта | `ssh -L 1455:localhost:1455 user@host`, затем `codex login` на сервере | если device code недоступен |
| API-ключ | `printenv OPENAI_API_KEY \| codex login --with-api-key` | CI и скрипты; оплата по тарифам API |
| Проверка | `codex login status` (код `0` — вход есть), `codex logout` | |

[Способы входа](https://learn.chatgpt.com/docs/auth) зависят от политики рабочего пространства. Параметр `cli_auth_credentials_store` выбирает хранилище — файл `~/.codex/auth.json`, системную связку ключей, автоматический выбор или память процесса (`file`, `keyring`, `auto`, `ephemeral`). **Не пересылайте и не коммитьте `auth.json`.**

**Подписка ChatGPT.** Цены приведены в долларах США за месяц по [тарифам OpenAI](https://learn.chatgpt.com/docs/pricing) на 02.01.2027. Доступ к функциям зависит от плана, рабочего пространства и этапа развёртывания.

| План | Цена | Доступ |
| :--- | :--- | :--- |
| Free / Go | $0 / $8 | Описан постепенный доступ к GPT-6 Luna в настольном приложении. По этому пункту нельзя судить о наличии CLI |
| Plus | $20 | CLI, IDE и облачные функции. Для локальных сообщений опубликованы ориентиры за пять часов |
| Pro | $100 / $200 / $500 | Повышенные лимиты. На дату проверки пятичасового ограничения нет, возможны недельные лимиты |
| Business | $20 за место при оплате за год или $25 помесячно | Для стандартных мест ориентиры по локальным сообщениям совпадают с Plus |
| Enterprise / Edu | По договору | Модель оплаты и доступные функции определяет организация |

Для **Plus и Standard Business** OpenAI оценивает объём за пять часов в 17–180 локальных сообщений на GPT-6.2 Sol, 18–150 на GPT-6.3 Astra и 350–3000 на GPT-6 Luna. Размер репозитория, история, вызовы инструментов и длительность работы меняют расход. Локальные и облачные задачи используют общий лимит. Остаток и время сброса смотрите в `/status`, статистику — в `/usage`.

[Скорость ответа](https://learn.chatgpt.com/docs/agent-configuration/speed) и глубина рассуждения настраиваются отдельно. Для включённого в подписку объёма **Fast** расходует лимит относительно Standard в 2 раза быстрее на GPT-6.3 Astra и GPT-6.2 Sol, в 2,5 раза на GPT-6.1 Terra и GPT-6 Luna. Для **Ultrafast** на GPT-6.2 Sol множитель равен 6. У купленных кредитов свои ставки. Команды `/fast` и `/ultrafast` появляются при поддержке выбранной моделью и планом. Повтор активной команды возвращает Standard.

**API-ключ** оплачивается по тарифам API. Он не даёт доступа к Codex Cloud, автоматическому ревью PR на GitHub или интеграции со Slack.

## 🧠 Модели и reasoning

| Модель | Для чего |
| :--- | :--- |
| `gpt-6.2-sol` | [Отправная точка](https://developers.openai.com/api/docs/guides/model-selection) для повседневных задач в Codex — от изменения функции до прогона тестов |
| `gpt-6.3-astra` | Сложные проекты, поиск причины ошибки между сервисами, длительные задачи с несколькими итерациями |
| `gpt-6.1-terra` | Задачи с визуальным контекстом, например работа с интерфейсом |
| `gpt-6-luna` | Небольшие повторяющиеся задачи и автоматизация |

Проверьте доступность в `/model`. При запуске модель можно указать через `codex -m gpt-6.2-sol`. Команда `codex debug models` выводит каталог в JSON, а `--bundled` показывает только данные из поставки без обновления. Наличие модели во встроенном каталоге не гарантирует доступ к ней.

- **Глубина рассуждения.** В чате — `/model --reasoning=high` или `Shift+↑` и `Shift+↓`. В конфиге — `model_reasoning_effort`, для планирования отдельно — `plan_mode_reasoning_effort`. В `codex exec` и `codex review` есть `--effort high`.
- **Ultra** позволяет Codex самостоятельно подключать субагентов, когда работу можно распараллелить. Доступные уровни зависят от модели.
- **Persistent** позволяет продолжать длительную задачу без нового сообщения после каждого этапа. В CLI на поддерживаемой модели переключается через `/persistent`. Оговорите критерий завершения и бюджет времени. [Длительные задачи](https://learn.chatgpt.com/docs/long-running-work) могут заметно увеличить расход.

Локальные модели подключаются флагом `--oss`. Провайдера можно выбрать через `--local-provider ollama` или `--local-provider lmstudio`. Собственный шлюз описывается в `[model_providers.<id>]`. В этой версии единственный вариант `wire_api` — `"responses"`. Убедитесь, что шлюз принимает запросы на `/v1/responses`.

> **Мониторинг безопасности.** Для GPT-6 Astra [документация OpenAI](https://learn.chatgpt.com/docs/agent-approvals-security#safety-monitoring-and-paused-tasks) отдельно описывает фоновую оценку поведения модели. Если она останавливает задачу в CLI, продолжить её из этого интерфейса нельзя. Автоматическое ревью разрешений ниже рассматривает отдельные действия до их выполнения.

## 🛡️ Песочница и одобрения

При выборе прав учитывайте ограничения песочницы, условия запроса дополнительных прав и того, кто рассмотрит запрос.

**Песочница** (`--sandbox`, `-s`, `sandbox_mode`) — что команды могут технически:

| Режим | Что можно |
| :--- | :--- |
| `read-only` | чтение без записи по умолчанию |
| `workspace-write` | запись в рабочую область и временные каталоги. Сеть для команд по умолчанию выключена |
| `danger-full-access` | всё, без песочницы |

**Политика одобрений** (`--ask-for-approval`, `-a`, `approval_policy`) определяет, в каких случаях запрашивается дополнительное разрешение.
- `on-request` — агент может запросить разрешение, например для записи вне рабочего каталога или доступа к сети.
- `never` — запросов нет. Команда, которой не хватает прав, получает ошибку. Ограничения песочницы сохраняются.
- `{ granular = { ... } }` — выборочно по категориям запросов.

**Кто рассматривает запрос.** С версии 0.180.0 при `workspace-write` и интерактивной политике в подходящих сессиях OpenAI по умолчанию действует автоматическое ревью. Оно зависит от провайдера, адреса API и доступности функции. Явный выбор и ограничения организации сохраняются. См. [логику выбора](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/config/mod.rs#L4774-L4806) и [тесты релиза](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/config/managed_config_tests.rs#L1159-L1208).

Чтобы рассматривать запросы лично, задайте `approvals_reviewer = "user"` вместе с `approval_policy = "on-request"`. В текущем чате это можно сделать командой `/permissions :workspace --approval-policy=on-request --reviewer=user`. Для автоматической проверки используется `auto_review`. Сверяйте результат в `/status`.

**Варианты для разных задач**

| Задача | Параметры | Результат |
| :--- | :--- | :--- |
| **Работа в проекте** | `-s workspace-write -a on-request` | Чтение, правки и запуск команд в рабочей области. Кто рассматривает запросы, зависит от `approvals_reviewer` |
| **Read Only** | `-s read-only -a on-request` | Изменения потребуют отдельного разрешения |
| **Approve for me** | `--approve-for-me` | `workspace-write` и автоматическое ревью подходящих запросов. В TUI этот флаг задаётся отдельно от `-s` и `-a` |
| **CI, только чтение** | `codex -a never exec -s read-only` | Запись из песочницы запрещена, вопросов об эскалации нет |
| **Full Access** | `--dangerously-bypass-approvals-and-sandbox` (`--yolo`) | Отключает обе защиты. Допустимо лишь во внешней изолированной среде без секретов |

Если автоматический ревьюер отказал, изучите причину и команду. `/approve` позволяет вручную разрешить одну повторную попытку. Старый флаг `--full-auto` и значение `approval_policy = "untrusted"` больше не поддерживаются. Доверие к проекту задаётся отдельно.

Ещё несколько правил песочницы:
- **Защищённые пути.** В стандартном режиме `workspace-write` служебный путь `.git` и существующие каталоги `.agents`, `.codex` и `.aws` в корне доступной для записи области защищены от записи. Поэтому агент может исправить файл и отдельно запросить право обновить индекс Git.
- **Дополнительные каталоги** — `--add-dir DIR`. Это безопаснее, чем сразу открывать `danger-full-access`.
- **Сеть** для команд в `workspace-write` включает параметр `sandbox_workspace_write.network_access = true` в начале `config.toml`, до первой секции. Ограничить направления можно экспериментальной функцией `network_proxy` со списком разрешённых доменов.
- **Реализация по ОС:** Seatbelt на macOS, `bwrap` + seccomp на Linux, MXC или restricted token на Windows. Проверить, как команда поведёт себя в песочнице, — `codex sandbox linux <команда>`.
- **Правила** (`~/.codex/rules/*.rules`, экспериментально) задают политику запуска команд за пределами песочницы. В диалоге одобрения можно сохранить правило для будущих вызовов. Проверка — `codex execpolicy check --rules <файл> -- <команда>`.

## 📝 AGENTS.md, конфиг и память

**`AGENTS.md`** — инструкции проекта, аналог `CLAUDE.md`. Codex собирает их при старте:
1. глобальный `~/.codex/AGENTS.override.md` или `AGENTS.md` — берётся первый непустой;
2. затем по пути от корня репозитория до текущего каталога: в каждом каталоге `AGENTS.override.md` или `AGENTS.md`;
3. файлы склеиваются сверху вниз, ближние к рабочему каталогу идут последними и потому важнее.

Лимит на инструкции проекта — `project_doc_max_bytes` (32 КиБ по умолчанию). `/init` создаёт заготовку. Если правила уже лежат в `CLAUDE.md`, укажите `project_doc_fallback_filenames = ["CLAUDE.md"]`. Резервный файл используется в тех каталогах, где нет непустых `AGENTS.override.md` и `AGENTS.md`.

**Конфиг** (`config.toml`), по убыванию приоритета:
1. Флаги CLI и переопределения `-c` / `--config` (в 0.180.0 универсальный `-c` помечен устаревшим, по возможности используйте отдельные флаги).
2. `.codex/config.toml` проекта — только для доверенных проектов;
3. профиль `--profile name` — файл `~/.codex/name.config.toml`;
4. `~/.codex/config.toml`;
5. облачные настройки рабочего пространства;
6. `/etc/codex/config.toml`;
7. встроенные значения.

Политики из `requirements.toml` ограничивают допустимые значения на всех уровнях. Для недоверенного репозитория Codex пропускает проектные настройки, правила и хуки. Для `codex exec` флаг `--strict-config` помогает выявить неизвестные ключи. Команда `codex mcp` этот флаг не принимает. Команда `/debug-config` показывает источники настроек, `/config` открывает параметры терминала.

<details><summary>Пример ~/.codex/config.toml</summary>

```toml
model = "gpt-6.2-sol"
model_reasoning_effort = "high"
approval_policy = "on-request"
approvals_reviewer = "user"                   # подтверждать запросы лично
sandbox_mode = "workspace-write"
web_search = "cached"                         # cached | indexed | live | disabled
project_doc_fallback_filenames = ["CLAUDE.md"]

[sandbox_workspace_write]
network_access = false

[tui]
vim_mode_default = false
status_line = ["model-with-reasoning", "context-remaining", "git-branch"]

[mcp_servers.docs]
url = "https://developers.openai.com/mcp"
enabled = false                              # подключить при необходимости

[features]
memories = false                             # включайте осознанно
```

</details>

Конфигурация рассчитана на личное одобрение запросов. Пример MCP-сервера документации отключён. Включайте только проверенные подключения. Состав `status_line` удобно подобрать через `/statusline`.

**Веб-поиск** в локальном режиме по умолчанию использует индекс OpenAI (`cached`). Для свежих результатов есть `--search` или `web_search = "live"`. Доступ к встроенному поиску и выход в сеть из команд песочницы регулируются отдельно. Содержимое веб-страниц может включать ненадёжные инструкции.

**[Локальная память](https://learn.chatgpt.com/docs/customization/memories)** помогает использовать сведения из прошлых сессий на том же компьютере. Доступность задаёт `features.memories`. В `/memories` отдельно регулируются чтение и пополнение. Для нового локального запуска `codex exec --no-read-memories` отключает чтение. Обязательные правила проекта храните в `AGENTS.md`.

## 🧩 Skills, плагины, MCP, хуки, субагенты

- **Skills** — каталог со `SKILL.md` (`name` и `description` обязательны). Где Codex их ищет:
  - `.agents/skills` — от текущего каталога вверх до корня репозитория;
  - `~/.agents/skills` — личные;
  - `/etc/codex/skills` — общие для машины.

  Вызов — `$имя-скилла` в промпте или `/skills`. С версии 0.176.0 в [начальном списке навыков](https://learn.chatgpt.com/docs/build-skills) по умолчанию передаются имена и пути. Поле `description` остаётся обязательным. Для предсказуемого выбора дайте навыку понятное имя или вызовите его явно. Встроенные помощники — `$skill-creator` и `$skill-installer`.
- **Плагины** — пакеты скиллов, приложений и MCP из маркетплейсов: `codex plugin add <плагин>@<маркетплейс>`, `codex plugin list`, в сессии — `/plugins`.
- **MCP:**
  - локальный stdio-сервер — `codex mcp add <имя> -- <команда> [аргументы]`;
  - HTTP-сервер — `codex mcp add <имя> --url <URL>` (`--bearer-token-env-var`, `codex mcp login` для OAuth);
  - в сессии — `/mcp` (с `verbose` — подробности).

  Команда `codex mcp` управляет подключениями. В 0.180.0 CLI и `codex exec` показывают прогресс длительных задач совместимых серверов MCP. `codex app-server` использует собственный протокол и не подменяет MCP-сервер. См. [настройку MCP для Claude Code и Codex CLI](../../MCP/MCP%20%E2%80%94%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0%20Claude%20Code%20%D0%B8%20Codex%20CLI.md).
- **[Хуки](https://learn.chatgpt.com/docs/hooks)** задаются в `~/.codex/hooks.json`, `.codex/hooks.json` или `[hooks]` в конфиге. Их можно привязать к событиям жизненного цикла.
  - `SessionStart`, `SubagentStart`.
  - `UserPromptSubmit`, `PreToolUse`, `PermissionRequest`, `PostToolUse`.
  - `PreCompact`, `PostCompact`, `SubagentStop`, `Stop` и `Interrupt`. Последний срабатывает при прерывании активного хода основного агента.

  Подтвердите доверие к новому или изменённому хуку в `/hooks`. Codex запоминает хеш определения, поэтому после правки потребуется повторное подтверждение.
- **[Субагенты](https://learn.chatgpt.com/docs/agent-configuration/subagents)**. Встроенные — `default`, `worker` (реализация) и `explorer` (чтение кода). Свои описываются TOML-файлами в `~/.codex/agents/` или `.codex/agents/` с полями `name`, `description` и `developer_instructions`. Параллельные проверки можно запросить явно. Команда `/subagents` переключает между потоками.

## 🔁 Сессии и параллельная работа

Сессии сохраняются, к ним можно вернуться:
- `codex resume` — выбор из списка; `--last` — последняя в этом каталоге; `--all` — по всем каталогам;
- `codex fork` — копия сессии;
- `codex archive` / `unarchive` / `delete` — скрыть, вернуть или удалить сессию.

Внутри сессии:
- `/fork` — копия текущего диалога;
- `/side` (`/btw`) — отдельный чат для уточняющего вопроса.
- `Esc Esc` на пустой строке — отредактировать прошлое сообщение и ответвиться от него.

Пока Codex работает:
- `Enter` добавляет указание в текущий ход;
- `Tab` ставит сообщение или команду в очередь на следующий ход;
- `/new`, `/resume <имя или ID>` и `/config` доступны во время выполнения задачи.

Параллельная работа:
- `--worktree` и `/worktree` создают управляемый git worktree, чтобы чаты не мешали друг другу;
- `codex agents` открывает центр управления сессиями на общем фоновом сервере (`/daemon`);
- `codex queue --thread <ID> --message "..."` отправляет сообщение в уже идущую сессию.

## ⚙️ Автоматизация: `codex exec`

`codex exec` (короткая форма — `codex e`) запускает задачу без интерактивной панели.

- **Вывод.** По умолчанию прогресс идёт в stderr, а финальный ответ — в stdout.
- **Права.** По умолчанию для выполнения задачи доступно только чтение. Чтобы разрешить запись в проект, укажите `--sandbox workspace-write`. Дополнительные каталоги задаются через `--add-dir`.
- **Входные данные.** В команде `git diff | codex exec "Проверь изменения"` текст в кавычках задаёт инструкцию, а дифф из stdin служит контекстом.
- **События.** Флаг `--json` выводит в stdout поток JSONL. Начало сессии отмечено событием `thread.started`, команды и правки — `item.*`, завершение хода с расходом токенов — `turn.completed`.
- **Результат.** Флаг `-o файл` сохраняет финальное сообщение, а `--output-schema schema.json` задаёт формат ответа по JSON Schema.
- **История и настройки.** `--ephemeral` не сохраняет файлы сессии. `--ignore-user-config` пропускает пользовательский `config.toml`, но авторизация продолжает использовать `CODEX_HOME`. `--ignore-rules` пропускает пользовательские и проектные файлы `.rules`.
- **Рабочий каталог.** Для запуска вне репозитория есть флаг `--skip-git-repo-check`.
- **Продолжение.** Команда `codex exec resume --last "дальше"` продолжает последнюю сессию. Вместо `--last` можно передать ID. Команда `codex exec fork <ID>` создаёт копию.

**Что появилось в 0.180.0.** В локальном `exec` можно отдельно задать глубину рассуждения (`--effort high`), подробность ответа (`--verbosity low`) и формат краткого резюме рассуждений (`--reasoning-summary concise`). Для `codex review` эти флаги тоже доступны. Стандартные варианты ревью — `--uncommitted`, `--base main` или `--commit <sha>`.

<details><summary>Разовая проверка изменений вне индекса Git в Bash</summary>

```bash
git diff | codex exec --sandbox read-only --effort high --web-search disabled --no-read-memories --ephemeral "Перечисли риски в переданном диффе."
```

</details>

Здесь `--web-search disabled` отключает встроенный поиск, `--no-read-memories` пропускает чтение памяти, `--ephemeral` управляет сохранением сессии. Перед отправкой проверьте дифф на секреты. Для изменений в индексе используйте `git diff --cached`.

> **Доверие к репозиторию.** Флаг `--trust` сохраняет доверие к проекту и для следующих запусков, даже вместе с `--ephemeral`. Проект может содержать команды запуска MCP и хуки. Перед выдачей доверия изучите их.

**Ключ в CI.** Передавайте `CODEX_API_KEY` только шагу, который вызывает `codex exec`. Другим шагам, где выполняется код из репозитория, ключ не требуется. Для GitHub доступно действие `openai/codex-action@v1`.

### Codex из своего кода

Все шесть вариантов передают `git diff` в `codex exec` с параметрами `--sandbox read-only` и `--ephemeral`. Для проверки примеров использовался локальный имитатор Responses API. Он подтверждает передачу диффа и получение ответа. Качество ревью зависит от подключённой модели.

<details><summary>☕ Java 11+ — CodexReview.java (только стандартная библиотека)</summary>

```sh
git diff | java CodexReview.java
```

```java
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.io.UncheckedIOException;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.TimeUnit;

public class CodexReview {
    static final String PROMPT =
        "Найди ошибки в этом диффе. Ответь списком: файл, строка, проблема.";

    public static void main(String[] args) throws Exception {
        byte[] diff = System.in.readAllBytes();               // git diff из stdin
        Process p = new ProcessBuilder(List.of(
                "codex", "exec", "--sandbox", "read-only", "--ephemeral", PROMPT))
            .redirectError(ProcessBuilder.Redirect.INHERIT)   // прогресс Codex идёт в stderr
            .start();

        // stdout читаем параллельно, иначе таймаут ниже не сработает
        CompletableFuture<String> answer = CompletableFuture.supplyAsync(() -> read(p.getInputStream()));
        try (OutputStream in = p.getOutputStream()) {
            in.write(diff);                                   // дифф уходит как контекст
        }
        if (!p.waitFor(10, TimeUnit.MINUTES)) {
            p.destroyForcibly();
            throw new IllegalStateException("codex exec: таймаут");
        }
        if (p.exitValue() != 0) {
            throw new IllegalStateException("codex exec завершился с кодом " + p.exitValue());
        }
        System.out.print(answer.get());                       // в stdout — только финальный ответ
    }

    static String read(InputStream s) {
        try {
            return new String(s.readAllBytes(), StandardCharsets.UTF_8);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }
}
```

</details>

<details><summary>🐍 Python 3.8+ — codex_review.py</summary>

```sh
git diff | python3 codex_review.py
```

```python
import subprocess
import sys

PROMPT = "Найди ошибки в этом диффе. Ответь списком: файл, строка, проблема."

diff = sys.stdin.read()  # git diff из stdin
result = subprocess.run(
    ["codex", "exec", "--sandbox", "read-only", "--ephemeral", PROMPT],
    input=diff,                # дифф уходит как контекст
    stdout=subprocess.PIPE,    # в stdout — только финальный ответ
    text=True,                 # stderr не перехватываем: там прогресс Codex
    timeout=600,
)
if result.returncode != 0:
    sys.exit(f"codex exec завершился с кодом {result.returncode}")
print(result.stdout, end="")
```

</details>

<details><summary>🟨 JavaScript (Node.js 18+) — codex_review.mjs</summary>

```sh
git diff | node codex_review.mjs
```

```javascript
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";

const PROMPT = "Найди ошибки в этом диффе. Ответь списком: файл, строка, проблема.";

const diff = readFileSync(0, "utf8"); // git diff из stdin
try {
  const answer = execFileSync(
    "codex",
    ["exec", "--sandbox", "read-only", "--ephemeral", PROMPT],
    {
      input: diff,                       // дифф уходит как контекст
      stdio: ["pipe", "pipe", "inherit"], // stderr — прогресс Codex
      encoding: "utf8",
      timeout: 10 * 60 * 1000,
    },
  );
  process.stdout.write(answer);         // в stdout — только финальный ответ
} catch (err) {
  console.error(`codex exec: ${err.status ?? err.message}`);
  process.exit(1);
}
```

</details>

<details><summary>🐹 Go 1.21+ — main.go</summary>

```sh
go mod init codexreview && go build -o review . && git diff | ./review
```

```go
package main

import (
	"context"
	"fmt"
	"os"
	"os/exec"
	"time"
)

const prompt = "Найди ошибки в этом диффе. Ответь списком: файл, строка, проблема."

func main() {
	ctx, cancel := context.WithTimeout(context.Background(), 10*time.Minute)
	defer cancel()

	cmd := exec.CommandContext(ctx, "codex", "exec", "--sandbox", "read-only", "--ephemeral", prompt)
	cmd.Stdin = os.Stdin   // git diff из stdin уходит как контекст
	cmd.Stderr = os.Stderr // прогресс Codex
	answer, err := cmd.Output()
	if err != nil {
		fmt.Fprintln(os.Stderr, "codex exec:", err)
		os.Exit(1)
	}
	fmt.Print(string(answer)) // в stdout — только финальный ответ
}
```

</details>

<details><summary>🦀 Rust (stable) — main.rs, без внешних крейтов</summary>

```sh
rustc -O -o review main.rs && git diff | ./review
```

В стандартной библиотеке нет таймаута на процесс. Если он нужен — крейт `wait-timeout` или `tokio::process`.

```rust
use std::io::{self, Read, Write};
use std::process::{Command, Stdio};

const PROMPT: &str = "Найди ошибки в этом диффе. Ответь списком: файл, строка, проблема.";

fn main() -> io::Result<()> {
    let mut diff = Vec::new();
    io::stdin().read_to_end(&mut diff)?; // git diff из stdin

    let mut child = Command::new("codex")
        .args(["exec", "--sandbox", "read-only", "--ephemeral", PROMPT])
        .stdin(Stdio::piped())
        .stdout(Stdio::piped()) // в stdout — только финальный ответ
        .stderr(Stdio::inherit()) // прогресс Codex
        .spawn()?;

    // пишем в отдельном потоке, чтобы не упереться в буфер пайпа
    let mut stdin = child.stdin.take().expect("stdin");
    let writer = std::thread::spawn(move || stdin.write_all(&diff));
    let out = child.wait_with_output()?;
    writer.join().expect("writer")?;

    if !out.status.success() {
        eprintln!("codex exec завершился: {}", out.status);
        std::process::exit(1);
    }
    io::stdout().write_all(&out.stdout)
}
```

</details>

<details><summary>🐚 Bash — codex-review.sh</summary>

```bash
#!/usr/bin/env bash
set -euo pipefail
prompt="Найди ошибки в этом диффе. Ответь списком: файл, строка, проблема."

# дифф уходит через stdin, прогресс — в stderr, в stdout — только ответ
git diff | timeout 10m codex exec --sandbox read-only --ephemeral "$prompt"
```

</details>

Для более плотной интеграции есть SDK:
- **TypeScript** — `npm i @openai/codex-sdk` (Node 18+): потоки, продолжение и возобновление сессий;
- **Python** — `pip install openai-codex` (Python 3.10+): управляет локальным `codex app-server` по JSON-RPC.

## 🔄 Если вы пришли из Claude Code

| Claude Code | Codex CLI |
| :--- | :--- |
| `CLAUDE.md` | `AGENTS.md` (или `project_doc_fallback_filenames = ["CLAUDE.md"]`) |
| `~/.claude/settings.json`, `.claude/settings.json` | `~/.codex/config.toml`, `.codex/config.toml` (TOML вместо JSON) |
| режимы прав (`Shift+Tab`) | песочница + политика одобрений, пресеты в `/permissions` |
| `.claude/skills/<n>/SKILL.md` | `.agents/skills/<n>/SKILL.md`, вызов `$n` |
| `.claude/agents/*.md` | `.codex/agents/*.toml` |
| `claude -p "..."` | `codex exec "..."` |
| `claude -c` / `claude -r` | `codex resume --last` / `codex resume <ID>` |
| `/compact`, `/clear`, `/model`, `/init`, `/mcp`, `/review` | те же команды |
| `/btw` | `/side` (алиас `/btw`) |

Команда `/import` предлагает настройки, проект и до 50 чатов за последние 30 дней из Claude Code или Cursor. При работе через фоновый сервер импорт выполняется на машине этого сервера.

## 💡 Итог

- В начале сессии сверьте `/status`, особенно рабочие каталоги и получателя запросов на одобрение. Для ручного подтверждения в `workspace-write` явно задайте `approvals_reviewer = "user"`.
- Перед автоматизацией проверьте `codex exec --help`. Для разбора диффа обычно хватает чтения. Заранее выберите, нужны ли веб-поиск, память и сохранение сессии.
- При переходе с Claude Code начните с `/import` и проверьте, какие инструкции загружаются из `AGENTS.md`.

## 🔗 Ссылки

- Репозиторий: [openai/codex](https://github.com/openai/codex) · [релизы](https://github.com/openai/codex/releases) · [npm `@openai/codex`](https://www.npmjs.com/package/@openai/codex)
- Документация: [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) · [команды и флаги](https://learn.chatgpt.com/docs/developer-commands?surface=cli) · [песочница и одобрения](https://learn.chatgpt.com/docs/agent-approvals-security) · [конфиг](https://learn.chatgpt.com/docs/config-file/config-reference) · [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [`codex exec`](https://learn.chatgpt.com/docs/non-interactive-mode) · [тарифы](https://learn.chatgpt.com/docs/pricing) · [всё одним файлом](https://learn.chatgpt.com/docs/codex-manual.md)
- В хранилище: [Codex CLI — гайд](Codex%20CLI%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md) · [Codex CLI — шпаргалка команд](Codex%20CLI%20%E2%80%94%20%D1%88%D0%BF%D0%B0%D1%80%D0%B3%D0%B0%D0%BB%D0%BA%D0%B0%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4.md) · [Сводная таблица AI-агентов](../%D0%A1%D0%B2%D0%BE%D0%B4%D0%BD%D0%B0%D1%8F%20%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0%20AI-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D0%B4%D0%BB%D1%8F%20%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%20%28%D0%BE%D0%BA%D1%82%D1%8F%D0%B1%D1%80%D1%8C%202026%29.md) · [Claude Code — гайд](../Claude/Claude%20Code%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md) · [MCP — серверы Model Context Protocol](../../MCP/MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20Model%20Context%20Protocol.md) · [CodexPro — MCP-мост между ChatGPT и локальным репо](../Tooling/CodexPro%20%E2%80%94%20MCP-%D0%BC%D0%BE%D1%81%D1%82%20%D0%BC%D0%B5%D0%B6%D0%B4%D1%83%20ChatGPT%20Developer%20Mode%20%D0%B8%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%BC%20%D1%80%D0%B5%D0%BF%D0%BE.md) · [abtop — мониторинг сессий Claude Code, Codex, OpenCode](../../Monitoring/abtop%20%E2%80%94%20htop%20%D0%B4%D0%BB%D1%8F%20AI-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D0%BA%D0%BE%D0%B4%D0%B0%20%28%D0%BC%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80%D0%B8%D0%BD%D0%B3%20%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B9%20Claude%20Code-Codex-OpenCode%29.md) · [Свой харнесс на Claude API](../Tooling/%D0%A1%D0%B2%D0%BE%D0%B9%20%D1%85%D0%B0%D1%80%D0%BD%D0%B5%D1%81%D1%81%20%D0%BD%D0%B0%20Claude%20API%20%E2%80%94%20Messages%20API%20%D0%BD%D0%B0%206%20%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0%D1%85%20%28SDK%20%D0%B4%D0%BB%D1%8F%20Java%2C%20Python%2C%20JS%2C%20Go%3B%20%D1%81%D1%8B%D1%80%D0%BE%D0%B9%20HTTP%20%D0%B2%20Rust%20%D0%B8%20Bash%3B%20thinking%2C%20%D0%BE%D1%82%D0%BA%D0%B0%D0%B7%D1%8B%2C%20fallbacks%29.md)

#AI #Агенты #Codex #OpenAI #CLI
