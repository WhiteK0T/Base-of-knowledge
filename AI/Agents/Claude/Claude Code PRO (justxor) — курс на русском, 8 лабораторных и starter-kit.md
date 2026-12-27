---
создал заметку: 2026-12-27T14:26:06
author: WhiteK0T
tags:
  - AI
  - Claude_Code
  - Обучение
  - Курсы
  - Skills
  - MCP
  - GitHub
Источник:
  - https://github.com/justxor/claude-code-pro-course
  - https://github.com/justxor/claude-code-pro-course/tree/685e438e33bf64760448e796a5fe6bc8dcf465fd
  - https://code.claude.com/docs/en/memory
  - https://code.claude.com/docs/en/sub-agents
  - https://code.claude.com/docs/en/hooks
  - https://code.claude.com/docs/en/cli-reference
  - https://code.claude.com/docs/en/plugins-reference
---

# Claude Code PRO (justxor) — курс на русском и практикум по настройке проекта

[Claude Code PRO](https://github.com/justxor/claude-code-pro-course) — авторский курс justxor под лицензией [MIT](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/LICENSE). В нём **12 модулей, 8 лабораторных работ** и набор шаблонов для проекта. [Лабораторные](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/labs/README.md) можно проходить на своём коде. Автор оценивает их суммарно в **4 часа 10 минут** без учёта чтения теории и подготовки окружения.

Если [базовый цикл работы с Claude Code](Claude%20Code%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md) уже знаком, начни с третьей лабораторной. Она даёт конкретный способ проверить качество работы агента. Сначала зафиксируй тестами ожидаемое поведение, потом попроси реализовать функцию, сохранив тесты неизменными.

## Практикум на одном проекте

В репозитории есть задание на создание учебного `todo-api` с Express, TypeScript и Vitest. Само приложение нужно подготовить отдельно. Для работы с субагентами полезно оставить в нём пару известных ошибок валидации и посмотреть, какие из них найдёт ревьюер.

| Лабораторная | Что сделать | Как проверить результат |
| :--- | :--- | :--- |
| [1. Знакомство с проектом](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/labs/lab-01-onboarding.md) | Уточнить архитектуру и команды в `CLAUDE.md` | В новой сессии агент может запустить один нужный тест |
| [2. Разрешения](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/labs/lab-02-permissions.md) | Разделить автоматическое выполнение, запрос подтверждения и запрет | Сверить правила в `/permissions`. Для проверки чтения `.env` взять файл с вымышленными данными |
| [3. Разработка через тесты](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/labs/lab-03-tdd-feature.md) | Добавить в список задач фильтры по статусу и сроку, затем пагинацию | Сначала тесты падают из-за отсутствующей функции, затем проходят на тех же входных данных |
| [4. Собственный скилл](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/labs/lab-04-skill.md) | Вынести повторяющийся запрос в `SKILL.md` | Сравнить три запуска и проверить, выбирает ли агент скилл по обычной просьбе |
| [5. Субагенты](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/labs/lab-05-subagents.md) | Отдать изменения отдельному ревьюеру | Сопоставить найденные ошибки с результатом самопроверки основной сессии |
| [6. Хуки](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/labs/lab-06-hooks.md) | Подключить форматирование и ограничения на редактирование | Проверить изменения файла и коды возврата хука на разрешённом и защищённом путях |
| [7. MCP](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/labs/lab-07-mcp.md) | Подключить браузер и работу с GitHub | Для задания со скриншотом понадобится страница с интерфейсом. У одного REST API её может не быть |
| [8. Автоматизация](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/labs/lab-08-automation.md) | Запустить Claude Code без интерактивного диалога и настроить ревью PR | Продолжить сессию по `session_id`, затем проверить комментарии на учебном PR |

К упражнениям прилагаются [промпты по 13 темам](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/recipes/prompts.md), [шпаргалка](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/course/cheatsheet.md) и [ответы на частые вопросы](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/course/faq.md). Модуль [09](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/course/09-plugins.md) посвящён упаковке настроек в плагин, [11](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/course/11-pro-tips.md) — параллельной работе в Git worktree, расходу контекста и настройке строки состояния.

## Что переносит starter-kit

В [стартовом наборе](https://github.com/justxor/claude-code-pro-course/tree/685e438e33bf64760448e796a5fe6bc8dcf465fd/starter-kit/.claude) есть **8 скиллов, 5 субагентов, 4 хука и 3 файла правил**. Для начала удобно взять один скилл, например [`/onboard`](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/starter-kit/.claude/skills/onboard/SKILL.md) для знакомства с кодом или [`/pr-description`](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/starter-kit/.claude/skills/pr-description/SKILL.md) для описания PR. После просмотра файлов скопируй каталог выбранного скилла целиком в `.claude/skills/` проекта. У второго рядом с инструкцией лежит отдельный шаблон.

Перед установкой всего набора сравни [шаблон `CLAUDE.md`](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/starter-kit/CLAUDE.md) со своим проектом. В нём уже заданы TypeScript, `pnpm`, структура каталогов и Conventional Commits. В [`.mcp.json`](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/starter-kit/.mcp.json) описаны GitHub с переменной `GITHUB_TOKEN` и Playwright с загрузкой `@playwright/mcp@latest` через `npx`. Оставь только нужные серверы и проверь версии перед подключением.

### Поведение установщика

Проверено на [ревизии `685e438`](https://github.com/justxor/claude-code-pro-course/tree/685e438e33bf64760448e796a5fe6bc8dcf465fd) в пустом каталоге и на проекте с существующими настройками. Путь к проекту передаётся [`install.sh`](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/install.sh) как аргумент. Целевой каталог должен существовать.

| Режим | Что произошло |
| :--- | :--- |
| Установка в пустой проект | Появилось 27 файлов. Из них 24 внутри `.claude/`, остальные — `CLAUDE.md`, `.mcp.json` и `.gitignore` |
| Повторный запуск | Существующие файлы пропускаются. Содержимое `settings.json` не объединяется. Скрипт проверяет две записи в `.gitignore` и выставляет право исполнения для всех `.claude/hooks/*.sh`, включая ранее созданные |
| `--force` | Старое содержимое попадает в соседний файл с суффиксом `.bak`. При следующей перезаписи эта копия заменяется |
| `--user` | В отдельном домашнем каталоге появилось 15 файлов под `~/.claude/`. Переносятся скиллы, субагенты и стили ответа. Проектные хуки и MCP остаются в исходном наборе |

> [!important] Если в проекте уже есть настройки
> После обычной установки скрипты могут оказаться на диске без регистрации событий. Сравни секции `hooks` и `statusLine` в [образце настроек](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/starter-kit/.claude/settings.json) со своими. Перед коммитом проверь также неотслеживаемые файлы, особенно резервные копии `.bak`. Установщик дописывает в `.gitignore` только `.claude/settings.local.json` и `CLAUDE.local.md`.

## Как проверить хук без обращения к модели

В корне скачанного курса можно запустить [валидатор автора](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/scripts/validate.py) и отдельно передать тестовые пути [хуку защиты файлов](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/starter-kit/.claude/hooks/protect-files.sh). Понадобятся Bash, Python 3 с PyYAML и `jq`. Устанавливать starter-kit и создавать настоящие файлы с секретами для этого не нужно.

<details open>
<summary>Проверить структуру курса и три решения хука PreToolUse</summary>

```bash
(
  set -eu
  python3 scripts/validate.py
  hook=starter-kit/.claude/hooks/protect-files.sh
  for path in src/app.ts .env.example package-lock.json; do
    code=0
    jq -nc --arg path "$path" '{tool_input:{file_path:$path}}' |
      bash "$hook" || code=$?
    printf '%s → %s\n' "$path" "$code"
  done
)
```

</details>

В проверенном запуске валидатор завершился успешно. Для `src/app.ts` хук вернул `0`, для `.env.example` и `package-lock.json` — `2`. В [`PreToolUse`](https://code.claude.com/docs/en/hooks) код `2` блокирует вызов. Здесь скрипт ищет подстроку в пути, поэтому правило для `.env` задевает и пример конфигурации. В настройках хук привязан к `Edit` и `Write`. На команды Bash эта проверка не распространяется.

У [хука форматирования](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/starter-kit/.claude/hooks/format-on-edit.sh) другая особенность. В тесте заглушка форматтера завершилась с кодом `1`, а хук вернул `0`. Поэтому для лабораторной № 6 проверь результат по содержимому файла или отдельной проверкой форматирования в CI.

## Что учесть при прохождении

- **Память проекта.** В первом задании предлагается сохранять правило через `#`. Этот способ [удалён из Claude Code](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md). Открой [`/memory`](https://code.claude.com/docs/en/memory) и отредактируй нужный файл. Правило команды положи в `CLAUDE.md`, личное предпочтение — в `CLAUDE.local.md`.
- **Права ревьюера.** У [`architect`](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/starter-kit/.claude/agents/architect.md) и [`code-reviewer`](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/starter-kit/.claude/agents/code-reviewer.md) в `tools` есть `Bash`. Если ревьюеру достаточно чтения и поиска, оставь `Read`, `Grep` и `Glob`. Для анализа изменений можно передать ему готовый diff. Подробнее о [правах субагентов](https://code.claude.com/docs/en/sub-agents).
- **Плагин.** Claude Code 2.1.358 при проверке [`plugin-example`](https://github.com/justxor/claude-code-pro-course/tree/685e438e33bf64760448e796a5fe6bc8dcf465fd/plugin-example) предупредил о пути без кавычек в [`hooks.json`](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/plugin-example/hooks/hooks.json). В каталоге с пробелом запуск команды через Bash действительно завершился ошибкой. Заключи весь путь к `block-dangerous.sh` вместе с переменной каталога плагина в двойные кавычки и повтори [валидацию](https://code.claude.com/docs/en/plugins-reference).
- **GitHub Actions.** [Сценарий ревью](https://github.com/justxor/claude-code-pro-course/blob/685e438e33bf64760448e796a5fe6bc8dcf465fd/.github/workflows/claude-review.yml) проверяет точность материалов самого курса. Замени критерии на требования проекта. В [CLI](https://code.claude.com/docs/en/cli-reference) параметр `--allowedTools` даёт предварительное разрешение на вызовы. Чтобы ограничить набор доступных встроенных инструментов, используй `--tools`. Установщик не копирует каталог `.github/workflows/`.

## 🔗 Связанные материалы

- [Другие курсы justxor по ИИ-агентам, Linux и программированию](../../../Education/justxor%20%E2%80%94%20%D0%BA%D1%83%D1%80%D1%81%D1%8B%2C%20%D1%88%D0%BF%D0%B0%D1%80%D0%B3%D0%B0%D0%BB%D0%BA%D0%B8%20%D0%B8%20%D0%BF%D1%80%D0%B0%D0%BA%D1%82%D0%B8%D0%BA%D1%83%D0%BC%D1%8B%20%D0%BD%D0%B0%20GitHub%20%28Linux%2C%20DevOps%2C%20%D0%98%D0%98%2C%20%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29.md)
- [Claude Code — шпаргалка команд](Claude%20Code%20%E2%80%94%20%D1%88%D0%BF%D0%B0%D1%80%D0%B3%D0%B0%D0%BB%D0%BA%D0%B0%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4.md)
- [MCP — серверы Model Context Protocol](../Tooling/MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20Model%20Context%20Protocol.md)
- [Claude Academy — учебные материалы Anthropic](../../../Education/Claude%20Academy%20%28Anthropic%29%20%E2%80%94%20%D0%B1%D0%B5%D1%81%D0%BF%D0%BB%D0%B0%D1%82%D0%BD%D0%B0%D1%8F%20%D0%B0%D0%BA%D0%B0%D0%B4%D0%B5%D0%BC%D0%B8%D1%8F%20%D0%BF%D0%BE%20Claude%20%2824%20%D0%BA%D1%83%D1%80%D1%81%D0%B0%20%D0%B8%20293%20%D0%BC%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B0%2C%20%D0%BD%D0%BE%20%D1%83%D1%80%D0%BE%D0%B2%D0%BD%D0%B5%D0%B9%20%D1%82%D1%80%D0%B8%2C%20%D0%B0%20%D0%BD%D0%B5%20%D1%88%D0%B5%D1%81%D1%82%D1%8C%3B%20%D1%81%D0%B5%D1%80%D1%82%D0%B8%D1%84%D0%B8%D0%BA%D0%B0%D1%82%D0%BE%D0%B2%20%D0%BF%D1%8F%D1%82%D1%8C%29.md)

#AI #Claude_Code #Обучение #Курсы #Skills #MCP #GitHub
