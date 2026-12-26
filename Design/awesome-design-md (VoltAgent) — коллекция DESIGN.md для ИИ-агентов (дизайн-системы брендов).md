---
создал заметку: 2026-12-14T06:48:00
author: WhiteK0T
tags:
  - Дизайн
  - UI
  - AI
  - Agents
  - Frontend
  - OpenSource
Источник:
  - https://github.com/VoltAgent/awesome-design-md
  - https://getdesign.md/what-is-design-md
---

# 🎨 awesome-design-md (VoltAgent) — коллекция DESIGN.md для ИИ-агентов

**awesome-design-md** (`VoltAgent/awesome-design-md`, лицензия **MIT**, ~140k звёзд) — открытый каталог готовых файлов **`DESIGN.md`**, снятых с публичных сайтов известных компаний и сервисов (Stripe, Linear, Vercel, GitHub, Anthropic/Claude, OpenAI, Figma, Notion, Supabase, Raycast, Revolut и др. — всего более 130 систем в папке `design-md/`, коллекция регулярно пополняется).

Идея решает проблему шаблонного «ИИ-дизайна» (фиолетовые градиенты, однотипные карточки): вместо длинных промптов или скриншотов в корень проекта кладётся один текстовый Markdown-файл, описывающий визуальную систему — и агент генерирует интерфейс в едином стиле.

## 📄 Что такое формат `DESIGN.md`

Формат популяризировал **Google Labs** (под инструмент **Google Stitch**). По роли в репозитории он дополняет инструкции для кодинг-агентов:

| Файл | Кто читает | Что задаёт |
| :--- | :--- | :--- |
| **`AGENTS.md` / `CLAUDE.md`** | Кодинг-агенты | Как собирать, тестировать и писать код проекта |
| **`DESIGN.md`** | Дизайн- и кодинг-агенты, Google Stitch | Как интерфейс должен выглядеть и ощущаться |

Внутри одного `DESIGN.md` обычно совмещены **токены**, **правила** и **объяснение замысла** (чтобы агент понимал, как вести себя на новых компонентах):

- **Визуальная тема и атмосфера:** общий характер интерфейса (например, «плоский инженерный минимализм с границами 1px вместо теней»).
- **Палитра и роли цветов:** конкретные hex-коды и назначение каждого цвета (фон, поверхность, основной текст, акцент, статусы).
- **Типографика:** гарнитуры, шкала размеров, `line-height`, `letter-spacing`, иерархия заголовков и моноширинного текста.
- **Сетка, отступы и радиусы:** брейкпоинты, максимальная ширина контента, шкала отступов и скруглений.
- **Компоненты и состояния:** рецепты кнопок, карточек, инпутов, таблиц, hover/focus-состояний.
- **Do's & Don'ts:** короткие запреты, которые удерживают агента от возврата к дефолтному «ИИ-стилю».

Часть файлов дополнительно содержит **YAML-фронтматтер с токенами**, совместимый с официальным CLI `@google/design.md` (валидация и экспорт в CSS-переменные / Tailwind v4 `@theme`).

## 🗂 Что есть в коллекции

Файлы разложены по тематическим группам (по одной папке `design-md/<бренд>/DESIGN.md` на сайт):

- **AI & LLM Platforms:** Anthropic, Claude, OpenAI, DeepSeek, Gemini, Hugging Face, Midjourney, Mistral AI, Ollama, Perplexity, Replicate, Runway, v0, xAI и др.
- **Developer Tools & IDEs:** Cursor, GitHub, GitLab, Bitbucket, Lovable, Nuxt, Raycast, Replit, Retool, Storybook, Svelte, Tailwind CSS, Vercel, Vite, Warp.
- **Backend, Database & DevOps:** Algolia, ClickHouse, Databricks, Docker, HashiCorp, MongoDB, Netlify, PlanetScale, PostHog, Prisma, Sanity, Sentry, Snowflake, Supabase.
- **Productivity & SaaS:** Basecamp, Cal.com, GitBook, Intercom, Linear, Loom, Mintlify, Notion, Resend, Todoist, Zapier.
- **Design & Creative Tools:** Airtable, Clay, Dribbble, Figma, Framer, Miro, Sketch, Webflow.
- **Fintech & Crypto:** Binance, Chase, Coinbase, Kraken, Mastercard, Mercury, PayPal, Ramp, Revolut, Square, Stripe.

Для просмотра без клонирования репозитория есть веб-каталог [getdesign.md](https://getdesign.md/) с превью.

## 🚀 Как подключить в проект

Положи `DESIGN.md` в корень проекта. Если там уже есть такой файл, сохрани копию перед загрузкой.

### 1. Скачать файл

Скачать [пример для Linear](https://raw.githubusercontent.com/VoltAgent/awesome-design-md/main/design-md/linear.app/DESIGN.md) можно через `curl` без установки Node.js.

```bash
curl -fsSL https://raw.githubusercontent.com/VoltAgent/awesome-design-md/main/design-md/linear.app/DESIGN.md \
  -o DESIGN.md
```

Для загрузки через CLI `getdesign` понадобятся Node.js и npm.

```bash
# Установка Node.js, если нет:
# Gentoo: emerge --ask net-libs/nodejs
# Debian / Ubuntu: sudo apt install -y nodejs npm
# Arch: sudo pacman -S nodejs npm

npx getdesign@latest add linear
# или для конкретного бренда: npx getdesign@latest add stripe
```

### 2. Указать агенту читать `DESIGN.md`

Чтобы агент учитывал дизайн-систему при изменении интерфейса, добавь инструкцию в `CLAUDE.md` для Claude Code, в `AGENTS.md` для Codex CLI или в файл правил в каталоге `.cursor/rules/` для Cursor.

```markdown
Before any UI change, read `DESIGN.md` in the project root and strictly follow its colors, typography, spacing, and component rules.
```

### 3. Валидация и экспорт в CSS (опционально)

Если в `DESIGN.md` есть YAML-блок с токенами, проверь их через `@google/design.md`. Команда экспорта ниже перезапишет `src/theme.css`, если файл уже существует.

```bash
# Проверка токенов и контраста WCAG AA (4.5:1)
npx @google/design.md lint ./DESIGN.md

# Экспорт токенов в Tailwind v4 @theme / CSS-переменные
mkdir -p src
npx @google/design.md export ./DESIGN.md --format css-tailwind > src/theme.css
```

## ⚠️ Нюансы и ограничения

> [!WARNING]
> **Происхождение дизайн-систем**
>
> Файлы получены анализом публичных страниц, а не выпущены самими компаниями. Для обучения, прототипов и вдохновения это удобно, но **копировать узнаваемый визуальный стиль конкурента 1-в-1 в коммерческом продукте не стоит** (риски по товарным знакам и trade dress). Надёжный сценарий — взять подходящий `DESIGN.md` как шаблон и переделать палитру, шрифты и акценты под свой проект.

На что ещё обратить внимание перед использованием:

- **Шрифты и кириллица:** многие спецификации указывают платные или фирменные гарнитуры (`Graphik`, `Saans`, `Charlie Display`, `Reckless`, `GT Planar`, `Poppins`), которые нельзя свободно подключать или у которых нет кириллицы. Для русскоязычных интерфейсов сразу меняй стек на открытые шрифты с кириллицей (`Inter`, `Geist`, `IBM Plex Sans`, `IBM Plex Mono`, `PT Sans`).
- **Контрастность и линтер:** автоматическая проверка коллекции через `@google/design.md lint` находит предупреждения практически во всех файлах — неиспользуемые токены, расширенные ключи компонентов вне строгой схемы Google и фирменные кнопки с контрастом ниже WCAG AA 4.5:1 (например, белый текст на светло-фиолетовом hover у Linear или на терракотовом у Claude). Перед продом имеет смысл поправить проблемные пары.
- **Старые файлы без YAML:** небольшая часть ранних спецификаций в репозитории написана чистым текстом без YAML-блока — агенты их читают нормально, но `@google/design.md export` вернёт пустой `@theme {}`.
- **Платная обвязка:** сам GitHub-репозиторий полностью открыт под MIT, но сопутствующий сайт `getdesign.md` продвигает платный тариф **Design.md Pro** (500+ приватных дизайн-систем и генерация под заказ).

## 💡 Когда стоит использовать

- **Да**, если делаешь прототип, пет-проект или админку с ИИ-агентом и хочешь за минуту задать внятную визуальную систему вместо «дефолтного AI-лендинга».
- **Да**, как референс структуры для **собственного `DESIGN.md`** в рабочем репозитории — чтобы вся команда и все агенты держались одной палитры и типографики.
- Если нужен контроль именно над качеством композиции и анти-шаблонностью, а не конкретный бренд-стиль, комбинируй с [Taste Skill](../AI/Skills/Taste%20Skill%20%28Leonxlnx%29%20%E2%80%94%2013%20%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D0%BE%D0%B2%20%D0%BF%D1%80%D0%BE%D1%82%D0%B8%D0%B2%20%D0%98%D0%98-%D1%88%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD%D0%BD%D0%BE%D1%81%D1%82%D0%B8%20%D0%B2%D0%BE%20%D1%84%D1%80%D0%BE%D0%BD%D1%82%D0%B5%D0%BD%D0%B4%D0%B5%20%28%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%E2%80%94%2022k%20%D1%82%D0%BE%D0%BA%D0%B5%D0%BD%D0%BE%D0%B2%2C%20%D0%BA%D0%B8%D1%80%D0%B8%D0%BB%D0%BB%D0%B8%D1%86%D0%B0%2C%20%D0%B2%D1%8B%D0%B4%D1%83%D0%BC%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D1%81%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29.md) или [unslop-ui](../AI/Skills/unslop-ui.md).
- Чтобы увидеть, как палитра и типографика будут смотреться на ключевом экране, передай их вместе с описанием страницы в [Juice-1](../AI/Model/Juice-1%20%28MagicPath%29%20%E2%80%94%20%D0%B4%D0%B8%D0%B7%D0%B0%D0%B9%D0%BD%20%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%D0%BE%D0%B2%20%D0%BF%D0%BE%20%D0%BE%D0%BF%D0%B8%D1%81%D0%B0%D0%BD%D0%B8%D1%8E%20%D0%B8%20%D1%82%D0%B5%D1%81%D1%82%20Slop%20Off.md).
- Перед релизом проверь экраны и состояния компонентов по [чек-листам UI/UX от checklist.design](checklist.design%20%28George%20Hatzis%29%20%E2%80%94%20100%2B%20%D1%87%D0%B5%D0%BA-%D0%BB%D0%B8%D1%81%D1%82%D0%BE%D0%B2%20UI-UX%20%D0%B4%D0%BB%D1%8F%20%D1%80%D0%B5%D0%B2%D1%8C%D1%8E%20%D0%BF%D0%B5%D1%80%D0%B5%D0%B4%20%D1%80%D0%B5%D0%BB%D0%B8%D0%B7%D0%BE%D0%BC%20%28%D1%87%D1%82%D0%BE%20%D0%B2%D0%BD%D1%83%D1%82%D1%80%D0%B8%2C%20%D0%B1%D0%B5%D1%81%D0%BF%D0%BB%D0%B0%D1%82%D0%BD%D0%BE%20%D0%BB%D0%B8%2C%20%D0%B7%D0%B0%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B9%20%D0%B8%D1%81%D1%85%D0%BE%D0%B4%D0%BD%D0%B8%D0%BA%2C%20%D0%BE%D1%84%D0%BB%D0%B0%D0%B9%D0%BD-%D0%B4%D0%BE%D1%81%D1%82%D1%83%D0%BF%29.md).

## 🔗 Ссылки

- Репозиторий: [github.com/VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- Веб-каталог и описание формата: [getdesign.md](https://getdesign.md/) · [getdesign.md/what-is-design-md](https://getdesign.md/what-is-design-md)
- Связанные: [Open Design — скиллы и дизайн-системы](../AI/Open%20Design%20%E2%80%94%20%D0%BE%D0%BF%D0%B5%D0%BD%D1%81%D0%BE%D1%80%D1%81%D0%BD%D0%B0%D1%8F%20%D0%B0%D0%BB%D1%8C%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%82%D0%B8%D0%B2%D0%B0%20Claude%20Design%20%28%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D1%8B%20%2B%20%D0%B4%D0%B8%D0%B7%D0%B0%D0%B9%D0%BD-%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D1%8B%29.md) · [ai-design-skills](../AI/Skills/ai-design-skills%20%28elayadesign%29%20%E2%80%94%20%D0%B4%D0%B2%D0%B0%20%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D0%B0%20%D0%B4%D0%BB%D1%8F%20%D0%BB%D0%B5%D0%BD%D0%B4%D0%B8%D0%BD%D0%B3%D0%BE%D0%B2%20%D0%B8%20Figma%20%28%D0%B6%D1%91%D1%81%D1%82%D0%BA%D0%B0%D1%8F%20%D0%B2%D0%B8%D0%B7%D1%83%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F%20%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%2C%20%D0%B0%D0%BD%D0%B8%D0%BC%D0%B0%D1%86%D0%B8%D0%B8%20%D0%B8%D0%B7%20%D0%BC%D0%B0%D0%BA%D0%B5%D1%82%D0%BE%D0%B2%20%D0%B2%20%D1%80%D0%B5%D0%BF%D0%BE%D0%B7%D0%B8%D1%82%D0%BE%D1%80%D0%B8%D0%B8%20%D1%83%D0%B6%D0%B5%20%D0%BD%D0%B5%D1%82%29.md) · [apple-design (Emil Kowalski)](../AI/Skills/apple-design%20%28Emil%20Kowalski%29%20%E2%80%94%2017%20%D0%BF%D1%80%D0%B8%D0%BD%D1%86%D0%B8%D0%BF%D0%BE%D0%B2%20Apple-%D0%B4%D0%B8%D0%B7%D0%B0%D0%B9%D0%BD%D0%B0%20%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%D0%BE%D0%B2%20%D1%81%20%D0%BA%D0%BE%D0%B4%D0%BE%D0%BC%20%28WWDC%20Designing%20Fluid%20Interfaces%29.md) · [Taste Skill](../AI/Skills/Taste%20Skill%20%28Leonxlnx%29%20%E2%80%94%2013%20%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D0%BE%D0%B2%20%D0%BF%D1%80%D0%BE%D1%82%D0%B8%D0%B2%20%D0%98%D0%98-%D1%88%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD%D0%BD%D0%BE%D1%81%D1%82%D0%B8%20%D0%B2%D0%BE%20%D1%84%D1%80%D0%BE%D0%BD%D1%82%D0%B5%D0%BD%D0%B4%D0%B5%20%28%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%E2%80%94%2022k%20%D1%82%D0%BE%D0%BA%D0%B5%D0%BD%D0%BE%D0%B2%2C%20%D0%BA%D0%B8%D1%80%D0%B8%D0%BB%D0%BB%D0%B8%D1%86%D0%B0%2C%20%D0%B2%D1%8B%D0%B4%D1%83%D0%BC%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B8%D1%81%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29.md) · [unslop-ui](../AI/Skills/unslop-ui.md) · [epstein.md — антишаблоны в дизайне](../AI/Prompts/epstein.md%20%28Shipper%29%20%E2%80%94%20%D0%B3%D0%B8%D0%B3%D0%B0%D0%BD%D1%82%D1%81%D0%BA%D0%B8%D0%B9%20.md-%D1%84%D0%B0%D0%B9%D0%BB%20%D0%BF%D1%80%D0%BE%D1%82%D0%B8%D0%B2%20%C2%ABAI-%D1%81%D0%BB%D0%BE%D0%BF%D0%B0%C2%BB%20%D0%B2%20%D0%B4%D0%B8%D0%B7%D0%B0%D0%B9%D0%BD%D0%B5%20%28%D0%B3%D1%80%D0%B0%D0%B4%D0%B8%D0%B5%D0%BD%D1%82%D1%8B%2C%20%D1%82%D0%B5%D0%BD%D0%B8%2C%20%D1%8D%D0%BC%D0%BE%D0%B4%D0%B7%D0%B8%2C%20~350%20%D0%98%D0%98-%D1%81%D0%BB%D0%BE%D0%B2%29.md) · [Deft — каталог UI-скиллов и MCP-сервер](../AI/Skills/Deft%20%28usedeft.dev%29%20%E2%80%94%20%D0%BA%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3%20UI-%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D0%BE%D0%B2%20%D0%B4%D0%BB%D1%8F%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D0%B8%20read-only%20MCP-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80.md)

#Дизайн #UI #AI #Agents #Frontend #OpenSource
