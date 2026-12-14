---
создал заметку: 2026-12-14T06:56:00
author: WhiteK0T
tags:
  - AI
  - Agents
  - Skills
  - MCP
  - Дизайн
  - UI
  - Frontend
Источник:
  - https://t.me/bugnotfeature/29402
  - https://usedeft.dev/
  - https://usedeft.dev/docs/mcp
---

# 🧩 Deft (`usedeft.dev`) — каталог UI-скиллов для ИИ-агентов и read-only MCP-сервер

**Deft** (`usedeft.dev`) — курируемый поисковый каталог агентских скиллов (`SKILL.md`), заточенный под **UI, фронтенд и design engineering**: анимации, вёрстку, доступность, типографику, аудит layout shift и борьбу с шаблонным «ИИ-дизайном». Каталог объединяет сотни скиллов от **146 авторов** (включая `vercel`, `anthropics`, `emilkowalski`, `mattpocock`, `addyosmani`, `shadcn-ui`, `google-gemini`, `ibelick`, `antfu`, `LottieFiles`) в **28 темах** и отдаёт их через бесплатный **MCP-сервер** без регистрации.

> [!NOTE]
> **Как различать домены**
>
> **`usedeft.dev`** — каталог UI-скиллов для ИИ-агентов. Похожий адрес `usedeft.com` — это другой продукт (Markdown/LaTeX-редактор).

## 🗂 Что есть в каталоге

Все скиллы сгруппированы по двум блокам (один скилл может входить в несколько тем):

- **Design engineering (17 тем):** Visual, Craft, Systems, Motion, Interaction, Tooling, Video, Accessibility, Performance, Taste, Typography, Color, 3D, Architecture, Testing, Code quality, Debugging.
- **Frameworks & libraries (11 тем):** Three.js, React, Remotion, Vue, Next.js, React Native, Expo, SwiftUI, shadcn/ui, Nuxt и др.

### Примеры скиллов из каталога

- `interrupt-ui` и `fix-layout-shift` (`emilkowalski`) — проверка прерываемости анимаций и устранение CLS с записью видео до/после.
- `improve-ui`, `create-design-md`, `extract-taste` (`ibelick`) — аудит существующего UI, генерация `DESIGN.md` и извлечение визуального стиля референса.
- `next-performance` (`vercel`) — диагностика медленных маршрутов и бандла в Next.js.
- `viewport-audit` (`jakubkrehel`) — проверка вёрстки на всех ширинах экрана со скриншотами.
- `browser-verification` и `anti-slop-review` (`markoblogo`) — верификация фронтенда в реальном браузере и ревью на визуальные дефекты.

Помимо ручного поиска (`⌘K`), на сайте есть встроенный ассистент [**Ask AI**](https://usedeft.dev/ask), который сам ищет по каталогу, читает `SKILL.md` и подбирает ссылки под задачу.

## 🔌 Как пользоваться (MCP, WebMCP и CLI)

Deft индексирует скиллы из GitHub-репозиториев авторов. Через [MCP](../Agents/Tooling/MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20Model%20Context%20Protocol.md) агент может найти подходящий скилл и прочитать его `SKILL.md` без установки. Для регулярного использования скилл можно установить в проект.

### 1. Подключить бесплатный MCP-сервер

Сервер **`https://usedeft.dev/mcp`** работает в режиме **read-only**, без аккаунта и API-ключей.

Поддерживаемые клиенты: Claude Code, Cursor, VS Code, Codex, Windsurf, Claude app и любой HTTP MCP-клиент.

Выбери один из двух вариантов подключения в Claude Code.

**Для текущего проекта**

```bash
claude mcp add --transport http deft https://usedeft.dev/mcp
```

**Для всех проектов пользователя**

```bash
claude mcp add --scope user --transport http deft https://usedeft.dev/mcp
```

Проверка подключения в Claude Code — команда `/mcp`.

Доступные инструменты MCP:

| Инструмент | Назначение |
| :--- | :--- |
| `search_skills` | Полнотекстовый поиск по названиям, описаниям, авторам, репозиториям и темам |
| `get_skill` | Чтение `SKILL.md` (или reference-файлов скилла) прямо из источника + команда установки |
| `list_topics` | Список всех тем каталога |
| `browse_topic` | Список скиллов в выбранной теме (сортировка по звёздам) |

**Пример запроса к агенту**

> Найди в Deft скилл для проверки доступности форм. Прочитай его и проверь по нему эту страницу.

### 2. WebMCP (в браузере)

Каждая страница `usedeft.dev` экспериментально регистрирует те же инструменты через **WebMCP** плюс три команды для управления текущей вкладкой (`get_current_page`, `open_skill`, `open_topic`). Браузеры без поддержки WebMCP просто игнорируют этот шаг.

### 3. Установить скилл в проект

Скопируй команду со страницы скилла или из ответа `get_skill`. Для запуска `npx` нужны Node.js и npm. Ниже приведён пример для [`interrupt-ui` Эмиля Ковальски](https://usedeft.dev/skills/emilkowalski/interrupt-ui).

```bash
# Установка Node.js, если нет:
# Gentoo: emerge --ask net-libs/nodejs
# Debian / Ubuntu: sudo apt install -y nodejs npm
# Arch: sudo pacman -S nodejs npm

npx skills add https://github.com/emilkowalski/skills --skill interrupt-ui
```

## 🛡️ Безопасность и лицензии

> [!WARNING]
> **Проверка сторонних скиллов перед установкой**
>
> Deft индексирует репозитории 146 разных авторов и не гарантирует аудит кода, зависимостей и лицензий. Скилл может содержать инструкции для выполнения shell-команд, скрипты или скрытые prompt-инъекции. Перед установкой в рабочий репозиторий просмотри `SKILL.md` (удобно через `get_skill`) и прогони пакет через [SkillSpector](../../Security/SkillSpector%20%28NVIDIA%29%20%E2%80%94%20%D1%81%D0%BA%D0%B0%D0%BD%D0%B5%D1%80%20%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D0%BE%D0%B2%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D0%B4%D0%BE%20%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B8%20%2871%20%D1%88%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD%2C%20%D0%BE%D1%86%D0%B5%D0%BD%D0%BA%D0%B0%200%E2%80%93100%3B%20LLM-%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%20%D0%BF%D0%BE%20%D1%83%D0%BC%D0%BE%D0%BB%D1%87%D0%B0%D0%BD%D0%B8%D1%8E%20%D1%88%D0%BB%D1%91%D1%82%20%D1%84%D0%B0%D0%B9%D0%BB%D1%8B%20%D0%BF%D1%80%D0%BE%D0%B2%D0%B0%D0%B9%D0%B4%D0%B5%D1%80%D1%83%29.md).

## 💡 Когда стоит использовать

- **Да**, если работаешь с фронтендом через Claude Code / Cursor / Codex и нужен быстрый способ подтягивать профильные UI-проверки (доступность, CLS, анимации, адаптивность, React/Next.js) точечно через MCP, не забивая контекст десятками постоянно установленных скиллов.
- **Удобная связка:** задать визуальную систему проекта через [awesome-design-md (`DESIGN.md`)](../../Design/awesome-design-md%20%28VoltAgent%29%20%E2%80%94%20%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20DESIGN.md%20%D0%B4%D0%BB%D1%8F%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%28%D0%B4%D0%B8%D0%B7%D0%B0%D0%B9%D0%BD-%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D1%8B%20%D0%B1%D1%80%D0%B5%D0%BD%D0%B4%D0%BE%D0%B2%29.md), а через Deft MCP подтягивать скиллы для точечного ревью (например, `fix-layout-shift` или `interrupt-ui`).

## 🔗 Ссылки

- Каталог: [usedeft.dev](https://usedeft.dev/) · Ask AI: [usedeft.dev/ask](https://usedeft.dev/ask)
- Документация MCP: [usedeft.dev/docs/mcp](https://usedeft.dev/docs/mcp)
- Источник новости: [@bugnotfeature/29402](https://t.me/bugnotfeature/29402)
- Связанные: [awesome-design-md — коллекция DESIGN.md](../../Design/awesome-design-md%20%28VoltAgent%29%20%E2%80%94%20%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%BA%D1%86%D0%B8%D1%8F%20DESIGN.md%20%D0%B4%D0%BB%D1%8F%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%28%D0%B4%D0%B8%D0%B7%D0%B0%D0%B9%D0%BD-%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D1%8B%20%D0%B1%D1%80%D0%B5%D0%BD%D0%B4%D0%BE%D0%B2%29.md) · [Open Design](../Open%20Design%20%E2%80%94%20%D0%BE%D0%BF%D0%B5%D0%BD%D1%81%D0%BE%D1%80%D1%81%D0%BD%D0%B0%D1%8F%20%D0%B0%D0%BB%D1%8C%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%82%D0%B8%D0%B2%D0%B0%20Claude%20Design%20%28%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D1%8B%20%2B%20%D0%B4%D0%B8%D0%B7%D0%B0%D0%B9%D0%BD-%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D1%8B%29.md) · [apple-design (Emil Kowalski)](./apple-design%20%28Emil%20Kowalski%29%20%E2%80%94%2017%20%D0%BF%D1%80%D0%B8%D0%BD%D1%86%D0%B8%D0%BF%D0%BE%D0%B2%20Apple-%D0%B4%D0%B8%D0%B7%D0%B0%D0%B9%D0%BD%D0%B0%20%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%D0%BE%D0%B2%20%D1%81%20%D0%BA%D0%BE%D0%B4%D0%BE%D0%BC%20%28WWDC%20Designing%20Fluid%20Interfaces%29.md) · [Taste Skill](./Taste%20Skill%20%28Leonxlnx%29%20%E2%80%94%2013%20%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D0%BE%D0%B2%20%D0%BF%D1%80%D0%BE%D1%82%D0%B8%D0%B2%20%D0%98%D0%98-%D1%88%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD%D0%BD%D0%BE%D1%81%D1%82%D0%B8%20%D0%B2%D0%BE%20%D1%84%D1%80%D0%BE%D0%BD%D1%82%D0%B5%D0%BD%D0%B4%D0%B5%20%28%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%E2%80%94%2022k%20%D1%82%D0%BE%D0%BA%D0%B5%D0%BD%D0%BE%D0%B2%2C%20%D0%BA%D0%B8%D1%80%D0%B8%D0%BB%D0%BB%D0%B8%D1%86%D0%B0%2C%20%D0%B2%D1%8B%D0%B4%D1%83%D0%BC%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D1%81%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29.md) · [unslop-ui](./unslop-ui.md) · [SkillSpector — сканер скиллов](../../Security/SkillSpector%20%28NVIDIA%29%20%E2%80%94%20%D1%81%D0%BA%D0%B0%D0%BD%D0%B5%D1%80%20%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D0%BE%D0%B2%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D0%B4%D0%BE%20%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B8%20%2871%20%D1%88%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD%2C%20%D0%BE%D1%86%D0%B5%D0%BD%D0%BA%D0%B0%200%E2%80%93100%3B%20LLM-%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%20%D0%BF%D0%BE%20%D1%83%D0%BC%D0%BE%D0%BB%D1%87%D0%B0%D0%BD%D0%B8%D1%8E%20%D1%88%D0%BB%D1%91%D1%82%20%D1%84%D0%B0%D0%B9%D0%BB%D1%8B%20%D0%BF%D1%80%D0%BE%D0%B2%D0%B0%D0%B9%D0%B4%D0%B5%D1%80%D1%83%29.md) · [agent-skills — реестр скиллов и CLI](agent-skills%20%E2%80%94%20%D1%80%D0%B5%D0%B5%D1%81%D1%82%D1%80%20%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%B5%D0%BD%D0%BD%D1%8B%D1%85%20%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D0%BE%D0%B2%20%D0%B4%D0%BB%D1%8F%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D0%BA%D0%BE%D0%B4%D0%B0%20%28CLI-%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B0%2C%20Claude%20Code-Cursor-Codex%29.md)

#AI #Agents #Skills #MCP #Дизайн #UI #Frontend
