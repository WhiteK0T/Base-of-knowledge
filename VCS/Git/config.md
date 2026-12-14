---
создал заметку: 2026-06-14T01:00:00
author: WhiteK0T
tags:
  - Git
  - VCS
  - config
  - Версионирование
Источник:
  - https://git-scm.com/docs/git-config
  - https://git-scm.com/docs/gitignore
  - https://git-scm.com/docs/gitattributes
  - https://git-scm.com/book/ru/v2
---

# 🌿 git config — настройки Git

`git config` читает и меняет настройки Git. Для быстрой проверки запусти команду в нужном репозитории. Она покажет, какой email выбрал Git, на каком уровне он задан и из какого файла взят.

```bash
git config get --show-scope --show-origin user.email
```

> [!info] Синтаксис команд
> Начиная с [Git 2.46](https://git-scm.com/docs/git-config/2.46.0) доступны подкоманды `get`, `set`, `list`, `unset` и `edit`. В более ранних версиях для чтения используй `git config user.email`, для записи — `git config --global user.email "you@example.com"`. Остальным подкомандам соответствуют флаги `--list`, `--unset` и `--edit`. Узнать версию можно через `git --version`.

## 🧬 Уровни настроек

Git читает настройки в порядке от общего к частному. Для параметра с одним значением побеждает последняя запись. У некоторых ключей, например `remote.origin.fetch`, значений может быть несколько.

| Уровень | Как задать | Где хранится и на что влияет |
| :--- | :--- | :--- |
| `system` | `--system` | Обычно `/etc/gitconfig`, для всех пользователей |
| `global` | `--global` | `~/.config/git/config` и `~/.gitconfig`, для всех репозиториев пользователя |
| `local` | `--local` | Обычно `.git/config`, для текущего репозитория |
| `worktree` | `--worktree` | `$GIT_DIR/config.worktree`, для одного рабочего дерева при включённом `extensions.worktreeConfig`. Иначе действует как `--local` |
| `command` | `git -c ключ=значение команда` | На один запуск, без записи в файл |

**Без флага уровня** Git читает все доступные настройки, а записывает в локальный конфиг репозитория. При чтении с `--global` ты увидишь только глобальные настройки.

Если существуют оба глобальных файла, Git сначала читает `$XDG_CONFIG_HOME/git/config`, затем `~/.gitconfig`. Если переменная `XDG_CONFIG_HOME` пустая или не задана, Git использует `~/.config`. При записи с `--global` Git выбирает `~/.gitconfig`. Если этого файла нет, а `~/.config/git/config` уже существует, Git пишет в существующий файл с учётом `XDG_CONFIG_HOME`.

## 📝 Чтение и изменение

```bash
git config list --show-scope --show-origin        # все записи, включая переопределённые
git config get --all --show-origin user.email     # все значения одного ключа
git config get user.email                         # итоговое значение
git config set --local user.email "work@example.com"
git config unset --local user.email               # снять локальное переопределение
git config edit --global                          # открыть глобальный файл в редакторе
git -c color.ui=false status                      # один раз вывести статус без цвета
```

`--show-origin` показывает источник, а `--show-scope` — уровень. Если ключ не задан, `get` завершится с кодом `1` без вывода. При этом у самого Git может быть встроенное значение по умолчанию.

## 👤 Имя и почта автора

```bash
git config set --global user.name "WhiteK0T"
git config set --global user.email "you@example.com"
git var GIT_AUTHOR_IDENT
```

Git записывает имя и почту в новые коммиты. `git var GIT_AUTHOR_IDENT` показывает данные автора с учётом переменных окружения. Если Git пытается угадать имя или адрес по данным системы, это можно отключить через `git config set --global user.useConfigOnly true`.

### Отдельная почта для рабочих проектов

Для одного проекта достаточно `git config set --local user.email "work@example.com"`. Если рабочие репозитории лежат в `~/work/`, можно настроить их сразу через `includeIf`.

В конце `~/.gitconfig`, после основных настроек пользователя, добавь блок подключения.

```ini
[includeIf "gitdir:~/work/"]
    path = ~/.gitconfig-work
```

В `~/.gitconfig-work` укажи рабочий адрес.

```ini
[user]
    email = work@example.com
```

Git проверяет путь к служебному каталогу репозитория (обычно `.git`). Завершающий `/` в `gitdir:~/work/` распространяет условие на подкаталоги. Зайди в нужный проект и проверь `git config get --show-origin user.email`. Локальная настройка проекта по-прежнему имеет приоритет.

## 🙈 Глобальный игнор

По умолчанию Git ищет личные правила в `$XDG_CONFIG_HOME/git/ignore`. Если переменная пустая или не задана, Git читает `~/.config/git/ignore`.

| Файл | Содержимое |
| :--- | :--- |
| `~/.config/git/config` или `~/.gitconfig` | Секции и параметры Git, например `[user]` и `email` |
| `~/.config/git/ignore` | Шаблоны путей по одному на строку |
| `~/.gitignore_global` | Файл шаблонов с произвольным именем. Git прочитает его, если указать этот путь в `core.excludesFile` |

Пример содержимого `~/.config/git/ignore` для IDE и Claude Code.

```gitignore
**/.claude/settings.local.json
**/.idea/
```

`.idea/` и `**/.idea/` эквивалентны. Для `.claude/settings.local.json` префикс `**/` нужен, чтобы правило охватывало и вложенные проекты.

```bash
git config get --show-origin --type=path core.excludesFile
git check-ignore -v -- .idea/workspace.xml
```

Первая команда покажет явно заданный путь. При стандартной настройке вывод будет пустым. Вторая команда покажет, какое правило сработало для файла.

Чтобы использовать другой файл, выполни `git config set --global core.excludesFile ~/.gitignore_global`. Он **заменит** стандартный источник правил. Отменить эту настройку можно через `git config unset --global core.excludesFile`. Подробности — в [заметке про .gitignore](gitignore.md).

## ⚙️ Полезные параметры

Выбери нужные строки. Для настройки одного проекта замени `--global` на `--local`.

```bash
# Вывод и редактор
git config set --global core.editor nvim            # редактор сообщений коммитов
git config set --global core.quotePath false        # показывать кириллицу в путях без восьмеричных кодов
git config set --global color.ui auto               # цветной вывод в терминале
git config set --global commit.verbose true         # показать diff в редакторе сообщения коммита

# Ветки и синхронизация
git config set --global init.defaultBranch main     # первая ветка в новых репозиториях
git config set --global branch.sort -committerdate  # сначала ветки с более свежими коммитами
git config set --global fetch.prune true            # при fetch убирать устаревшие ссылки вида origin/feature
git config set --global push.autoSetupRemote true   # настроить upstream при первом обычном push

# Конфликты и интерактивный rebase
git config set --global merge.conflictStyle zdiff3  # показать общий исходный текст внутри конфликта
git config set --global rebase.autoSquash true      # при rebase -i группировать fixup! и squash! с целевыми коммитами
git config set --global rebase.autoStash true       # временно сохранить правки и вернуть после rebase
```

- **`push.autoSetupRemote`** срабатывает при `git push` без явного указания ветки, если у неё ещё нет upstream и `push.default` равен `simple`, `current` или `upstream`.
- **`merge.conflictStyle zdiff3`** показывает обе версии и их общего предка. Совпадающие строки по краям Git выносит за пределы конфликта.
- **`rebase.autoStash`** удобен при незакоммиченных изменениях. При возврате правок возможны конфликты.

### Как настроить `git pull`

| Желаемое поведение | Команда для репозитория |
| :--- | :--- |
| Разрешать только fast-forward, при расхождении веток остановиться | `git config set --local pull.ff only` |
| Переносить локальные коммиты поверх полученных | `git config set --local pull.rebase true` |
| При расхождении веток выполнять слияние | `git config set --local pull.rebase false` при отсутствии `pull.ff=only` |

`pull.ff=only` блокирует интеграцию разошедшихся веток даже при настроенном `pull.rebase=true`. Перед сменой режима проверь оба ключа и их источники.

```bash
git config get --show-origin pull.ff
git config get --show-origin pull.rebase
```

### Окончания строк

Сначала проверь `.gitattributes` проекта. В нём можно закрепить общее правило для всех участников, например `*.sh text eol=lf`. Для текстовых файлов без явных правил `core.autocrlf=input` нормализует CRLF в LF при добавлении в индекс и сохраняет LF в рабочем каталоге при извлечении из Git. Значение `true` дополнительно преобразует LF в CRLF в рабочем каталоге.

## 🔗 Алиасы — сокращения команд

Значение `alias.<имя>` — команда с аргументами без начального `git`. Дополнительные параметры можно передавать при вызове.

```bash
git config set --global alias.st status
git config set --global alias.sb "status --short --branch"
git config set --global alias.co checkout
git config set --global alias.sw switch
git config set --global alias.br branch
git config set --global alias.bv "branch -vv"
git config set --global alias.lg "log --oneline --graph --decorate --all"
git config set --global alias.last "log -1 HEAD --stat"
git config set --global alias.staged "diff --staged"
git config set --global alias.unstage "restore --staged"
git config set --global alias.why "check-ignore -v"
git config set --global alias.ignored "status --short --ignored"
```

| Вызов | Результат |
| :--- | :--- |
| `git sb` | Короткий статус с веткой и информацией об upstream |
| `git sw -c feature/docs` | Создать ветку и переключиться на неё |
| `git bv` | Посмотреть локальные ветки и их связь с удалёнными |
| `git lg -15` | Ограничить граф истории 15 коммитами |
| `git staged -- README.md` | Посмотреть, что подготовлено к коммиту в файле |
| `git unstage -- README.md` | Убрать изменения файла из индекса, сохранив их на диске |
| `git why .idea/workspace.xml` | Найти правило игнора и номер строки |

Для просмотра алиасов и их источников используй `git config get`.

```bash
git config get --all --show-names --regexp '^alias\.'
git config get --show-origin alias.lg
```

Чтобы удалить один алиас, укажи уровень, на котором он задан. Например, `git config unset --global alias.why` удалит глобальный `git why`.

> [!note] Алиасы с `!`
> Значение, начинающееся с `!`, Git передаёт оболочке. Например, `git config set --global alias.root '!pwd'` создаёт команду `git root`. Даже при вызове из подкаталога она покажет корень рабочего дерева, потому что Git запускает такую команду из корня.

## 🔧 Формат файла

Те же настройки можно записать через `git config edit --global`. Ключу `user.name` соответствует параметр `name` в секции `[user]`, а ключу `remote.origin.url` — параметр `url` в секции `[remote "origin"]`.

```ini
[user]
    name = WhiteK0T
    email = you@example.com
[init]
    defaultBranch = main
[alias]
    sb = status --short --branch
    lg = log --oneline --graph --decorate --all
    why = check-ignore -v
```

## 🔗 Ссылки

- [Справочник git config](https://git-scm.com/docs/git-config) · [Правила для текстовых файлов](https://git-scm.com/docs/gitattributes) · [Pro Git на русском](https://git-scm.com/book/ru/v2)
- [git init — defaultBranch](init.md) · [git pull — pull.rebase](pull.md) · [.gitignore — core.excludesFile](gitignore.md) · [git log — алиас lg](log.md)

#Git #VCS #config #Версионирование
