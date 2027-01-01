---
создал заметку: 2026-10-27T21:10:00
author: WhiteK0T
tags:
  - AI
  - Codex
  - CLI
  - Шпаргалка
Источник:
  - https://learn.chatgpt.com/docs/developer-commands?surface=cli
  - https://learn.chatgpt.com/docs/cli-customization
  - https://learn.chatgpt.com/docs/agent-approvals-security
  - https://learn.chatgpt.com/docs/config-file/config-reference
  - https://github.com/openai/codex
  - https://github.com/openai/codex/releases/tag/rust-v0.180.0
  - https://learn.chatgpt.com/docs/pricing
  - https://learn.chatgpt.com/docs/long-running-work
  - https://learn.chatgpt.com/docs/build-skills
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/config/managed_config_tests.rs
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/tui/src/keymap.rs
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/tui/src/slash_command.rs
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/exec/src/cli.rs
---

# ⌨️ Codex CLI — шпаргалка

Горячие клавиши, команды, режимы доступа и флаги [Codex CLI 0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0). Проверено 02.01.2027 по [справочнику OpenAI](https://learn.chatgpt.com/docs/developer-commands?surface=cli), исходникам релиза и выводу `--help` на Linux.

Полный разбор — в [гайде](Codex%20CLI%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md). Установка, тарифы и песочница — в [обзоре](Codex%20CLI%20%28OpenAI%29%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%20%D0%B4%D0%BB%D1%8F%20%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F.md). То же для Claude Code — [шпаргалка Claude Code](../Claude/Claude%20Code%20%E2%80%94%20%D1%88%D0%BF%D0%B0%D1%80%D0%B3%D0%B0%D0%BB%D0%BA%D0%B0%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4.md).

## 🖼️ Постер для второго монитора

![Codex CLI — шпаргалка, 2560x1440](../../../Cache/Codex-CLI/codex-cli-cheatsheet-2560x1440.png)

Постер **2560×1440 (2K/QHD)** обновлён 02.01.2027 для CLI 0.180.0. Файл — `Cache/Codex-CLI/codex-cli-cheatsheet-2560x1440.png`.

Оформление — как у [постера Claude Code](../Claude/Claude%20Code%20%E2%80%94%20%D1%88%D0%BF%D0%B0%D1%80%D0%B3%D0%B0%D0%BB%D0%BA%D0%B0%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4.md): цветные шапки блоков с иконками, светлая подложка того же оттенка, клавиши «кнопками», курсивные подзаголовки с линией, моноширинный жирный для команд. Шрифты — Inter и JetBrains Mono. Синий бейдж **EXP** отмечает экспериментальное или бету.

Собирается скриптом [`Tools/codex-cli-poster/poster.py`](../../../Tools/codex-cli-poster/README.md): после правок шпаргалки обновите в нём `BLOCKS` и перезапустите.

---

> [!tip] Как искать команду
> `/` в начале строки открывает список команд, дальше он фильтруется по мере набора. `?` на пустой строке — панель горячих клавиш. Пока Codex работает, команду можно набрать и нажать `Tab`: она выполнится после текущего хода.

---

## 🔥 Горячие клавиши

**Ход и сессия**

| Клавиши | Действие |
| :--- | :--- |
| `Esc` | Прервать текущий ход |
| `Esc` `Esc` | На пустой строке — отредактировать прошлое сообщение и ответвить чат с этой точки |
| `Enter` | Отправить; пока Codex работает — добавить указание в текущий ход |
| `Tab` | Пока Codex работает — поставить сообщение, команду или `!` в очередь на следующий ход |
| `Ctrl+C` | При активной работе может прервать ход. Для выхода из чата используйте `/exit` |
| `Ctrl+L` | Очистить экран, чат остаётся (в отличие от `/clear`) |
| `Shift+↑` / `Shift+↓` | Reasoning выше / ниже (также `Alt+.` / `Alt+,`) |
| `Shift+←` / `Alt+↑` | Вернуть сообщение из очереди для редактирования |
| `Ctrl+]` | Пропустить вопрос агента |

**Навигация и просмотр**

| Клавиши | Действие |
| :--- | :--- |
| `Ctrl+T` | Транскрипт; внутри `/` или `F3` — поиск, `q` — выход |
| `F3` | Поиск по транскрипту |
| `F4` | Перевести фокус на действия агента или вернуть его в поле ввода |
| `Ctrl+O` | Копировать ответ. Команда `/copy` в режиме прокрутки также позволяет выбрать его часть |
| `Ctrl+R` / `Ctrl+S` | Поиск по истории промптов назад / вперёд |
| `↑` / `↓` | История черновиков |
| `Ctrl+G` | Промпт во внешнем редакторе (`$VISUAL` или `$EDITOR`) |
| `Alt+R` | «Сырой» вывод для выделения мышью (как `/raw`) |
| `Ctrl+/` | Побочная беседа (как `/side`) |
| `F2` | Предупреждения (как `/warnings`) |
| `F8` / `F9` | Начать или закончить голосовой разговор / переключить микрофон, если голос доступен |

**Редактирование строки** (в стиле readline)

| Клавиши | Действие |
| :--- | :--- |
| `Ctrl+A` / `Ctrl+E` | В начало / в конец строки (также `Home` / `End`) |
| `Ctrl+K` / `Ctrl+U` | Удалить до конца / до начала строки |
| `Ctrl+W` / `Alt+Backspace` | Удалить слово назад |
| `Alt+D` | Удалить слово вперёд |
| `Ctrl+Y` | Вставить удалённое |
| `Alt+B` / `Alt+F` | На слово назад / вперёд |
| `Ctrl+J`, `Shift+Enter`, `Alt+Enter` | Новая строка |

Свои сочетания — `/keymap`, они сохраняются в `tui.keymap` конфига. Режим Vim в поле ввода — `/vim`.

**Спецсимволы ввода**

| Символ | Что делает |
| :--- | :--- |
| `@` | Поиск файла в рабочем каталоге, подставляет путь |
| `!` | Shell-команда **под текущими правами и песочницей** |
| `/` | Слэш-команда |
| `$` | Скилл или приложение: `$skill-creator`, `$app-slug` |

---

## ⚡ Слэш-команды

**Чат и сессия**

| Команда | Что делает |
| :--- | :--- |
| `/new [имя]` | Новый чат в той же сессии CLI |
| `/clear [имя]` | Очистить экран и начать новый чат |
| `/resume [имя или ID]` | Продолжить чат по имени, ID или через поиск. Доступно и во время работы |
| `/fork` | Копия текущего чата с новым ID |
| `/side [вопрос]` | Боковой чат. Алиас `/btw`. В полноэкранном режиме с `tui_workspace` и сохранением истории его можно открыть повторно |
| `/compact` | Заменить ранние ходы кратким пересказом |
| `/recap` | Резюме диалога без сжатия |
| `/persistent` | Включить или выключить [Persistent](https://learn.chatgpt.com/docs/long-running-work) для длительной работы. Нужна поддержка модели |
| `/goal <задача>` | При доступном Persistent включает его с заданием. В обычном режиме целей есть `edit`, `pause`, `resume`, `clear` |
| `/plan [задача]` | Plan-режим: сначала план, потом правки |
| `/rename` / `/archive` / `/delete` | Назвать / архивировать / удалить чат вместе с сохранёнными боковыми и дочерними сессиями |
| `/cd <путь>` / `/pwd` | Перенести чат в другой каталог / показать текущий (`/cwd`) |
| `/worktree` | Начать новый чат или продолжить текущий в отдельном рабочем дереве Git |
| `/export [файл]` | Экспортировать историю в Markdown. Перед публикацией проверьте содержимое |
| `/copy` | Скопировать последний ответ |
| `/exit` | Выйти; алиас `/quit` |

**Проект и память**

| Команда | Что делает |
| :--- | :--- |
| `/init` | Стартовый `AGENTS.md` |
| `/import` | Настройки, проект и до 50 чатов за 30 дней из Claude Code или Cursor |
| `/memories` | Управлять чтением и пополнением локальной памяти чата |
| `/mention <путь>` | Приложить файл к чату |
| `/ide` | Открытые в IDE файлы и выделение — в промпт |

**Модель и лимиты**

| Команда | Что делает |
| :--- | :--- |
| `/model` | Выбрать модель и уровень рассуждения. `/model --reasoning=high` сохраняет текущую модель |
| `/fast` / `/ultrafast` | Переключить скорость, если доступна. Повтор возвращает Standard. [Расход зависит от модели](https://learn.chatgpt.com/docs/pricing) |
| `/status` | Модель, права, рабочие каталоги, занятость контекста |
| `/usage` | Расход: `daily` / `weekly` / `cumulative`; использовать заработанный сброс лимита |
| `/experimental` | Доступные экспериментальные функции текущей сборки |
| `/config` / `/debug-config` | Изменить настройки терминала / посмотреть слои конфигурации и ограничения |

**Код и проверка**

| Команда | Что делает |
| :--- | :--- |
| `/diff` | Git-дифф, включая неотслеживаемые файлы |
| `/review` | Проверить изменения. Без интерфейса — `codex review --uncommitted --effort high` |
| `/ps` | Фоновые терминалы и их последние строки вывода |
| `/stop` | Остановить все фоновые терминалы; алиас `/clean` |

**Права и безопасность**

| Команда | Что делает |
| :--- | :--- |
| `/permissions` | Пресеты прав и свои профили |
| `/approve` | Один раз повторить действие, которое отклонил автоматический ревьюер |
| `/hooks` | Изучить команды хука, подтвердить доверие или выключить его |
| `/setup-default-sandbox` | Настроить усиленную песочницу (только Windows) |

**Агенты, плагины, MCP**

| Команда | Что делает |
| :--- | :--- |
| `/subagents` | Переключиться на поток субагента |
| `/agents` | Центр управления чатами на фоновом сервере |
| `/skills` | Выбрать скилл |
| `/plugins` | Плагины; `Space` включает и выключает установленный |
| `/apps` | Приложения (коннекторы) → `$app-slug` в промпт |
| `/mcp` | MCP-инструменты, `/mcp verbose` для подробностей, `/mcp login <имя>` для OAuth |
| `/presets` | `n` сохраняет запрос или слэш-команду. Цифра запускает сохранённый вариант |

**Интерфейс и аккаунт**

| Команда | Что делает |
| :--- | :--- |
| `/statusline` / `/title` | Что показывать в строке состояния / в заголовке окна |
| `/theme` | Подсветка синтаксиса; свои темы — `~/.codex/themes/*.tmTheme` |
| `/keymap` / `/vim` | Свои сочетания клавиш / Vim-режим поля ввода |
| `/raw` | Сырой вывод: `/raw on`, `/raw off` |
| `/tui` | Полный экран или обычная прокрутка со следующего запуска |
| `/pets` | Питомец в терминале; `/pets off` |
| `/warnings` | Накопленные предупреждения |
| `/daemon` | Управление фоновым сервером Codex |
| `/voice` | Начать или завершить разговор. `/voice settings` открывает настройки голоса |
| `/rc` | Управлять удалённым доступом к фоновому серверу, если функция доступна |
| `/app` | Продолжить чат в десктоп-приложении на поддерживаемой платформе |
| `/logout` / `/feedback` | Выйти из аккаунта / отправить логи разработчикам |

---

## 🔀 Права (`/permissions`)

| Режим | Как выбрать | Что разрешено |
| :--- | :--- | :--- |
| **Read Only** | `-s read-only -a on-request` | Чтение, выход за границы требует одобрения |
| **Рабочая область** | `-s workspace-write -a on-request` | Правки и команды в рабочей области. Получатель запросов зависит от настроек |
| **Approve for me** | `--approve-for-me` | `workspace-write` и автоматическое рассмотрение подходящих запросов |
| **CI, только чтение** | `codex -a never exec -s read-only` с заданием | Только чтение, запросов на расширение прав нет |
| **Full Access** | `--yolo` | Отключает обе защиты. Только для внешней изолированной среды без секретов |

**Подтверждать лично** — `/permissions :workspace --approval-policy=on-request --reviewer=user`. Для постоянной настройки в `config.toml` задайте `approvals_reviewer = "user"` вместе с `approval_policy = "on-request"`. В 0.180.0 для подходящих сессий OpenAI с `workspace-write` [авторевью может включаться по умолчанию](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/config/managed_config_tests.rs#L1159-L1208). Текущий режим показывает `/status`.

В стандартном `workspace-write` сеть для команд по умолчанию отключена. Защищены от записи `.git` и существующие каталоги `.agents`, `.codex` и `.aws` в корне рабочей области. `--full-auto` и `approval_policy = "untrusted"` больше не поддерживаются.

---

## 🐚 Shell-режим (`!`)

Префикс `!` выполняет команду **под текущими правами и песочницей**, а вывод попадает в контекст.

<details><summary>Пример ввода в интерактивном чате Codex</summary>

```text
! npm test
! git status
```

</details>

Пока идёт ход, `!`-команду можно поставить в очередь клавишей `Tab`.

---

## 📁 Конфиги и файлы

| Путь | Назначение |
| :--- | :--- |
| `~/.codex/config.toml` | Пользовательский конфиг (`$CODEX_HOME` меняет `~/.codex`) |
| `.codex/config.toml` | Конфиг проекта — только для доверенных проектов |
| `~/.codex/<имя>.config.toml` | Профиль, выбирается `-p <имя>` |
| `/etc/codex/config.toml` | Системный конфиг |
| `AGENTS.md` / `AGENTS.override.md` | Инструкции: глобальные в `~/.codex/`, проекта — от корня до текущего каталога |
| `~/.codex/auth.json` | Сохранённый вход — беречь как пароль |
| `~/.codex/rules/*.rules` | Правила для команд вне песочницы (экспериментально) |
| `~/.codex/hooks.json`, `.codex/hooks.json` | Хуки |
| `.agents/skills/<имя>/SKILL.md` | Скиллы проекта, личные — `~/.agents/skills/`. В начальном списке по умолчанию [видны имена и пути](https://learn.chatgpt.com/docs/build-skills) |
| `.codex/agents/<имя>.toml` | Свои субагенты проекта; личные — `~/.codex/agents/` |

> [!note] CLAUDE.md без дублирования
> `project_doc_fallback_filenames = ["CLAUDE.md"]` в конфиге — и Codex прочитает `CLAUDE.md` там, где нет `AGENTS.md`.

---

## 🚩 Флаги CLI

**Команды**

| Команда | Что делает |
| :--- | :--- |
| `codex` / `codex "q"` | Интерактивно / с готовым промптом |
| `codex exec "q"` (`codex e`) | Без интерфейса: прогресс в stderr, ответ в stdout |
| `codex review` | Ревью без TUI. Выберите один из вариантов — `--uncommitted`, `--base <ветка>`, `--commit <sha>` |
| `codex resume` | Выбор из списка, `--last`, `--all`, имя или ID |
| `codex fork` | Копия сохранённой сессии |
| `codex archive` / `unarchive` / `delete` | Управление сохранёнными сессиями |
| `codex login` | Браузер; `--device-auth`, `--with-api-key`, `status` |
| `codex logout` | Удалить сохранённый вход |
| `codex mcp add` | `<имя> -- <команда>` или `<имя> --url <URL>`; ещё `list`, `get`, `remove`, `login` |
| `codex plugin` | `add`, `list`, `remove`, `marketplace` |
| `codex --cloud` / `codex exec --cloud` | Запустить чат или задачу в облаке. Выбрать сохранённое окружение — `--env <ID>` |
| `codex sandbox linux -- <команда>` | Проверить запуск в песочнице на Linux. Есть также варианты `macos` и `windows` |
| `codex agents` / `codex queue` | Центр управления чатами / передать сообщение через `--thread <имя или ID> --message "текст"` |
| `codex doctor` / `codex update` | Диагностика / обновление |
| `codex completion <shell>` | Автодополнение для bash, zsh, fish, PowerShell |
| `codex features list` | Стадия и состояние функций в текущей конфигурации |
| `codex debug models` | Каталог моделей в JSON. `--bundled` показывает встроенный список без обновления |
| `codex app` | Открыть десктоп-приложение на macOS или Windows |

**Запуск**

| Флаг | Что делает |
| :--- | :--- |
| `-m`, `--model` | Модель |
| `-p`, `--profile` | Профиль `~/.codex/<имя>.config.toml` |
| `-C`, `--cd` | Рабочий каталог |
| `--add-dir` | Ещё каталог на запись |
| `-i`, `--image` | Картинки к первому промпту |
| `-c`, `--config key=value` | Устаревающий способ переопределить параметр. Предпочтительны отдельные флаги или `config.toml` |
| `--search` | Живой веб-поиск вместо кэша |
| `--oss`, `--local-provider` | Локальная модель через Ollama или LM Studio |
| `--worktree` | Сессия в новом git worktree |
| `--enable` / `--disable` | Включить / выключить функцию из `[features]` |
| `--no-alt-screen` | Без полноэкранного режима, с прокруткой терминала |
| `--strict-config` | Отклонить неизвестные ключи. Для `codex exec` поддерживается, для `codex mcp` нет |
| `--no-daemon` | Запустить TUI без общего фонового сервера |
| `--remote ws://…` | Подключить TUI к удалённому `codex app-server` |

**Права**

| Флаг | Что делает |
| :--- | :--- |
| `-s`, `--sandbox` | `read-only` / `workspace-write` / `danger-full-access` |
| `-a`, `--ask-for-approval` | `on-request` / `never` |
| `--approve-for-me` | В TUI задаётся отдельно от `-s` и `-a`. Направляет запросы авторевьюеру |
| `--dangerously-bypass-approvals-and-sandbox` | Без песочницы и вопросов; алиас `--yolo` |
| `--trust` у `exec` | Сохранить доверие к проекту для будущих запусков, в том числе с `--ephemeral`. Сначала проверьте конфигурацию проекта |

**Автоматизация (`codex exec`)**

| Флаг | Что делает |
| :--- | :--- |
| `--effort high` | Уровень рассуждения в `exec` и `review`. Набор значений зависит от модели |
| `--verbosity low` | Подробность ответа в локальных `exec` и `review`. Доступны `low`, `medium`, `high` |
| `--reasoning-summary concise` | Формат резюме в локальных запусках. Варианты — `auto`, `concise`, `detailed`, `none` |
| `--web-search disabled` | Встроенный поиск для локального `exec`. Также есть `cached`, `indexed`, `live` |
| `--approvals-reviewer user` | Кто рассматривает запросы локального `exec`. Автоматический вариант — `auto-review` |
| `--read-memories` / `--no-read-memories` | Использовать или пропустить чтение памяти при новом локальном запросе или ревью |
| `--service-tier <тариф>` | Запросить доступную скорость обработки, например `fast` |
| `--subagents` / `--no-subagents` | Настройка инструментов субагентов для нового локального чата. Эффект зависит от режима субагентов |
| `--json` | Поток событий JSONL в stdout |
| `-o`, `--output-last-message` | Финальный ответ ещё и в файл |
| `--output-schema <файл>` | Ограничить формат финального ответа по JSON Schema. Для `review` недоступно |
| `--ephemeral` | Не сохранять файлы сессии. Доверие к проекту и авторизация управляются отдельно |
| `--skip-git-repo-check` | Работать вне git-репозитория |
| `--ignore-user-config` / `--ignore-rules` | Пропустить пользовательский `config.toml` / файлы `.rules` пользователя и проекта |
| `--color` | Цвет вывода: `auto`, `always`, `never` |
| `exec resume --last` / `exec fork <ID>` | Продолжить / скопировать сессию без интерфейса |
| `CODEX_API_KEY=…` | Ключ API только для этого запуска |

---

## 📌 Про источник

В [справочнике](https://learn.chatgpt.com/docs/developer-commands?surface=cli) собраны команды для разных платформ. В этой шпаргалке сверены [слэш-команды](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/tui/src/slash_command.rs), [клавиши](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/tui/src/keymap.rs) и [параметры exec](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/exec/src/cli.rs) релиза 0.180.0. Актуальный для конкретной сессии список покажет `/` в начале строки.

В терминале проверьте `codex --version`, затем `codex exec --help` или `codex review --help`. Флаги подкоманд различаются. Для облака в этой версии используется `--cloud`.

## 🔗 Ссылки

- Документация: [команды и флаги](https://learn.chatgpt.com/docs/developer-commands?surface=cli) · [настройка интерфейса](https://learn.chatgpt.com/docs/cli-customization) · [песочница и одобрения](https://learn.chatgpt.com/docs/agent-approvals-security) · [справочник конфига](https://learn.chatgpt.com/docs/config-file/config-reference)
- Связанные: [Codex CLI — обзор](Codex%20CLI%20%28OpenAI%29%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%20%D0%B4%D0%BB%D1%8F%20%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F.md) · [Codex CLI — гайд](Codex%20CLI%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md) · [Claude Code — шпаргалка команд](../Claude/Claude%20Code%20%E2%80%94%20%D1%88%D0%BF%D0%B0%D1%80%D0%B3%D0%B0%D0%BB%D0%BA%D0%B0%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4.md) · [Сводная таблица AI-агентов](../%D0%A1%D0%B2%D0%BE%D0%B4%D0%BD%D0%B0%D1%8F%20%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0%20AI-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D0%B4%D0%BB%D1%8F%20%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%20%28%D0%BE%D0%BA%D1%82%D1%8F%D0%B1%D1%80%D1%8C%202026%29.md)

#AI #Codex #CLI #Шпаргалка
