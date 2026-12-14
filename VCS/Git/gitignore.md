---
создал заметку: 2026-06-14T00:30:00
author: WhiteK0T
tags:
  - Git
  - VCS
  - gitignore
  - Версионирование
Источник:
  - https://git-scm.com/docs/gitignore
  - https://git-scm.com/docs/git-check-ignore
  - https://git-scm.com/docs/git-config
  - https://github.com/github/gitignore
  - https://www.toptal.com/developers/gitignore
---

# 🌿 .gitignore — игнорирование файлов

В `.gitignore` записывают шаблоны для **неотслеживаемых** файлов и каталогов. По умолчанию [`git status`](status.md) скрывает совпавшие пути, а [`git add .`](add.md) пропускает их. Так в коммит случайно не попадут зависимости, логи и локальные настройки.

> [!warning] Если файл уже в индексе
> Git продолжит отслеживать его изменения даже после добавления правила. Проверить содержимое индекса можно через `git ls-files -- имя_файла`.

```text
# пример .gitignore
node_modules/
*.log
.env
/build/
```

## 🗂️ Куда записать правило

| Файл | Для кого действует | Пример |
| :--- | :--- | :--- |
| `.gitignore` в корне или подкаталоге | Для всей команды после коммита | `node_modules/`, `/build/` |
| `.git/info/exclude` | Только для тебя в этом репозитории | `/notes.local.md` |
| `~/.config/git/ignore` по умолчанию | Для тебя во всех репозиториях | `.idea/`, `*.swp`, `.DS_Store` |

**Приоритет от высокого к низкому** — параметры командной строки у команд, которые их поддерживают, затем `.gitignore`, `.git/info/exclude` и глобальный файл. Вложенный `.gitignore` уточняет правила родительского для своего поддерева. В одном файле побеждает **последнее совпавшее правило**.

### Глобальный игнор для IDE и Claude Code

По умолчанию Git читает `$XDG_CONFIG_HOME/git/ignore`. Если переменная пустая или не задана, путь будет `~/.config/git/ignore`. Достаточно создать файл и записать в него шаблоны. Отдельная настройка Git не нужна.

```gitignore
**/.claude/settings.local.json
**/.idea/
```

| Шаблон | Где сработает в глобальном файле |
| :--- | :--- |
| `.idea/` или `**/.idea/` | В корне и на любой глубине, включая `app/.idea/` |
| `/.idea/` | Только в корне каждого репозитория |
| `.claude/settings.local.json` | Только по этому пути от корня |
| `**/.claude/settings.local.json` | В корне и во вложенных проектах, например `app/.claude/settings.local.json` |

У `.idea/` единственный слеш стоит в конце и ограничивает совпадение каталогами. У `.claude/settings.local.json` есть слеш **внутри** пути, поэтому для поиска на любой глубине нужен префикс `**/`.

Если правило для Claude Code уже есть, строку для IDE можно дописать из Bash. Сначала проверь, задан ли свой путь к файлу.

```bash
git config get --show-origin --type=path core.excludesFile
```

В Git до 2.46 используй `git config --show-origin --path core.excludesFile`. Если ключ не задан, команда ничего не выведет. Тогда для стандартного пути подойдут команды ниже.

```bash
ignore_dir="${XDG_CONFIG_HOME:-$HOME/.config}/git"
mkdir -p "$ignore_dir"
printf '\n%s\n' '**/.idea/' >> "$ignore_dir/ignore"
```

> [!note] Когда нужен `~/.gitignore_global`
> Это произвольное имя. Команда `git config set --global core.excludesFile ~/.gitignore_global` переключает Git на этот файл **вместо** стандартного. Если в `~/.config/git/ignore` уже есть правила, проще продолжать редактировать его. Подробнее о путях и приоритетах — в [git config](config.md).

## 📝 Синтаксис шаблонов

В `.gitignore` пути отсчитываются от каталога, где он лежит. Например, `/build/` в `app/.gitignore` исключит `app/build/`. Для глобального файла и `.git/info/exclude` точка отсчёта — корень репозитория.

| Шаблон | Значение |
| :--- | :--- |
| `file.log` | Файл или каталог с таким именем на любой глубине |
| `*.log` | Любое имя с окончанием `.log` |
| `build/` | Только каталоги `build` на любой глубине |
| `/build` | Файл или каталог `build` на уровне этого `.gitignore` |
| `doc/*.txt` | Файлы `.txt` прямо в `doc/`. Звёздочка не пересекает `/` |
| `doc/**/*.txt` | Файлы `.txt` в `doc/` и на любой глубине внутри |
| `temp?` | Один символ после `temp`, например `temp1` |
| `[abc].o` | `a.o`, `b.o` или `c.o` |
| `# комментарий` | Комментарий с начала строки. Для буквального `#` в начале имени пиши `\#` |
| `!keep.log` | Отменить совпавшее ранее правило для `keep.log` |

### Как оставить один файл через `!`

Пиши комментарии на отдельных строках. В записи `*.log # логи` Git считает пробел и текст после него частью шаблона.

```gitignore
# Игнорировать логи, кроме keep.log
*.log
!keep.log
```

Git пропускает содержимое исключённого каталога. Чтобы сохранить `logs/important.log`, исключи содержимое `logs/` и оставь сам каталог доступным для обхода.

```gitignore
logs/*
!logs/important.log
```

После этого файл можно добавить через `git add logs/important.log`. Само правило `!` ничего в индекс не добавляет.

## 🔍 Как узнать, какое правило сработало

```bash
git status --short --ignored
git check-ignore -v -- .idea/workspace.xml app/.claude/settings.local.json
git ls-files -- .idea/
git check-ignore -v --no-index -- .idea/workspace.xml
```

- В коротком статусе `!!` означает игнорируемый путь, `??` — неотслеживаемый путь без игнора.
- `git check-ignore -v` показывает файл правил, номер строки, шаблон и проверяемый путь. Шаблон с `!` означает, что путь **разрешён**.
- `git ls-files` показывает пути в индексе. По умолчанию `check-ignore` их пропускает. С `--no-index` можно проверить, что сработало бы без учёта индекса.
- Чтобы разово добавить игнорируемый файл, используй `git add -f -- путь/к/файлу`. После этого Git будет отслеживать его изменения.

## 🧹 Как перестать отслеживать файл

Если `debug.log` уже в индексе, добавь правило в `.gitignore` и убери файл из индекса через [`git rm --cached`](rm.md). Локальная копия останется на диске.

```bash
printf '\n%s\n' '/debug.log' >> .gitignore
git add .gitignore
git rm --cached -- debug.log
git diff --cached --stat
git commit -m "Исключить debug.log из репозитория"
```

Для каталога используй `git rm -r --cached -- node_modules/`. Если файлы были в предыдущем коммите, предупреди команду. Когда коллеги получат коммит с удалением, Git уберёт из их рабочих каталогов неизменённые копии этих файлов.

> [!danger] Если в коммит попал секрет
> Сначала отзови или замени ключ, токен или пароль. Старые коммиты по-прежнему содержат секрет. При необходимости согласуй с командой [очистку истории](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

## 🌐 Готовые шаблоны

При создании репозитория на GitHub можно выбрать шаблон `.gitignore`. Для существующего проекта возьми за основу [github/gitignore](https://github.com/github/gitignore) или собери правила под свой стек в [gitignore.io](https://www.toptal.com/developers/gitignore).

> [!tip] Как сохранить пустой каталог
> Git отслеживает файлы. Добавь в каталог файл-заглушку `.gitkeep`. Это условное имя без специального значения для Git.

## 🔗 Ссылки

- [Синтаксис и приоритет правил](https://git-scm.com/docs/gitignore) · [Диагностика через git check-ignore](https://git-scm.com/docs/git-check-ignore)
- [Глобальные настройки](config.md) · [git add — индексация](add.md) · [git status --ignored](status.md) · [git init — старт репозитория](init.md) · [git-crypt — шифрование файлов](git-crypt%20%E2%80%94%20%D0%BF%D1%80%D0%BE%D0%B7%D1%80%D0%B0%D1%87%D0%BD%D0%BE%D0%B5%20%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%20%D0%B2%20%D1%80%D0%B5%D0%BF%D0%BE%D0%B7%D0%B8%D1%82%D0%BE%D1%80%D0%B8%D0%B8.md)

#Git #VCS #gitignore #Версионирование
