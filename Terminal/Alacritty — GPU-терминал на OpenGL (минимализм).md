---
создал заметку: 2026-06-16T14:10:00
обновлено: 2026-12-27
author: WhiteK0T
tags:
  - Terminal
  - Alacritty
  - OpenGL
  - Rust
  - Linux
Источник:
  - https://habr.com/ru/articles/746730/
  - https://github.com/alacritty/alacritty
  - https://alacritty.org
  - https://github.com/alacritty/alacritty/releases/tag/v0.17.0
  - https://alacritty.org/config-alacritty.html
  - https://alacritty.org/config-alacritty-bindings.html
---

# ⚡ Alacritty — GPU-терминал на OpenGL (минимализм)

**[Alacritty](https://alacritty.org)** — кроссплатформенный эмулятор терминала на Rust с отрисовкой через OpenGL. Работает в Linux, BSD, macOS и Windows. Для графики достаточно OpenGL ES 2.0, в Windows нужен ConPTY (Windows 10 версии 1809 или новее). Само [приложение](https://github.com/alacritty/alacritty/blob/v0.17.0/alacritty/Cargo.toml) распространяется под Apache 2.0.

В Linux Alacritty открывает отдельные окна. Для вкладок и разделения окна на панели удобно использовать [tmux](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md) или оконный менеджер. В macOS доступны системные вкладки (`Cmd+T`). Встроенного графического редактора настроек нет.

> [!tip] С чего начать
> Выполни `alacritty --version`. Для **0.11–0.12** нужен пример YAML, для **0.14 и новее** подойдёт основной пример TOML. Если установлена **0.13**, обрати внимание на расположение параметров `import` и `shell` в разделе о миграции.

## ✨ Возможности и последние изменения

Alacritty хранит историю прокрутки, ищет текст по регулярному выражению и позволяет выделять его с клавиатуры в vi-режиме. Подсказки (hints) помогают открывать ссылки без мыши. Большинство настроек можно менять при работающем терминале. Вывод изображений через Sixel и Kitty Graphics Protocol в 0.17.0 не поддерживается.

На 27.12.2026 последний стабильный релиз — **[0.17.0 от 6 апреля 2026 года](https://github.com/alacritty/alacritty/releases/tag/v0.17.0)**.

| Версия | Что полезно в работе |
| :--- | :--- |
| 0.17.0 | Действия на `WheelUp` и `WheelDown`, TOML 1.1, изменение размеров окна с шагом в одну ячейку (`window.resize_increments`) в Wayland. Добавлена справочная страница `man 7 alacritty-escapes` |
| 0.16.0–0.16.1 | Чтение действующих настроек через `alacritty msg get-config`, системный конфиг `/etc/alacritty/alacritty.toml`, Unicode 17, копирование до конца строки через `Y` в vi-режиме. В 0.16.1 исправлено падение на части GPU |
| 0.15.0–0.15.1 | Режим поверх других окон через `level = "AlwaysOnTop"` в `[window]`, исправления миграции конфигов с импортами и обработки клавиш в X11 |
| 0.14.0 | Относительные пути в `import`, секции `[general]` и `[terminal]`, запуск без начального окна через `alacritty --daemon` |
| 0.13.0 | Основным форматом стал TOML, появилась команда `alacritty migrate` |

Полный список изменений есть в [CHANGELOG](https://github.com/alacritty/alacritty/blob/v0.17.0/CHANGELOG.md).

## 📦 Установка

| Система | Команда | Версия в репозитории на 27.12.2026 |
| :--- | :--- | :--- |
| [Gentoo](https://packages.gentoo.org/packages/gui-terms/alacritty) | `emerge --ask gui-terms/alacritty` | На amd64 стабильная 0.16.1, в `~amd64` доступна 0.17.0 |
| [Arch Linux](https://archlinux.org/packages/extra/x86_64/alacritty/) | `sudo pacman -S alacritty` | 0.17.0-1 в Extra |
| [Debian 13 Trixie](https://packages.debian.org/trixie/alacritty) | `sudo apt install alacritty` | 0.15.1-3 |
| [Debian 12 Bookworm](https://packages.debian.org/bookworm/alacritty) | `sudo apt install alacritty` | 0.11.0-4, конфиг YAML |
| [Ubuntu 26.04 LTS](https://packages.ubuntu.com/en/resolute/x11/) | `sudo apt install alacritty` | 0.16.1-2ubuntu1 в Universe |
| [Ubuntu 24.04 LTS](https://packages.ubuntu.com/noble/alacritty) | `sudo apt install alacritty` | 0.12.2-2 в Universe, конфиг YAML |

В **Gentoo** нужен хотя бы один USE-флаг из `X` и `wayland`. Посмотреть выбранную версию и флаги до установки можно через `emerge -pv gui-terms/alacritty`. Для **macOS** и **Windows** есть готовые сборки в [GitHub Releases](https://github.com/alacritty/alacritty/releases).

Для работы с роутером на **Entware** установи Alacritty на компьютер и подключайся к роутеру по [SSH](../Network/SSH/SSH-%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md). Графическая сессия нужна только на компьютере.

## ⚙️ Конфиг (`~/.config/alacritty/alacritty.toml`)

Alacritty работает и без конфига. Чтобы изменить настройки, создай файл самостоятельно. В Linux и macOS обычно используют `~/.config/alacritty/alacritty.toml`. Если задан `XDG_CONFIG_HOME`, используй `$XDG_CONFIG_HOME/alacritty/alacritty.toml`. В Windows путь — `%APPDATA%\alacritty\alacritty.toml`.

Если непонятно, какой файл загрузился, запусти `alacritty -vv` из другого терминала. В выводе найди `Configuration files loaded from`. Проверить конкретный файл можно через `alacritty -vv --config-file ~/.config/alacritty/alacritty.toml`.

### Базовый TOML для Linux с 0.14

В примере 20 000 строк истории, отступы по 10 пикселей при масштабе 1, тёмный фон и две дополнительные комбинации клавиш. Шрифт и оболочку Alacritty выберет из системных настроек.

<details open>
<summary>alacritty.toml для 0.14 и новее</summary>

```toml
[general]
live_config_reload = true
# import = ["themes/dracula.toml"]

[window]
padding = { x = 10, y = 10 }
opacity = 0.95
decorations = "Full"
startup_mode = "Windowed"

[scrolling]
history = 20000
multiplier = 3

[font]
size = 12.0
# normal = { family = "JetBrains Mono", style = "Regular" }

[colors.primary]
background = "#1e1e2e"
foreground = "#cdd6f4"

[cursor]
style = { shape = "Block", blinking = "Off" }

[terminal]
# shell = { program = "/bin/bash", args = ["--login"] }

[keyboard]
bindings = [
  { key = "N", mods = "Control|Shift", action = "CreateNewWindow" },
  { key = "F11", action = "ToggleFullscreen" },
]
```

</details>

- **История.** Максимум `history` — 100 000 строк. Значение `0` отключает историю. `multiplier` задаёт скорость прокрутки.
- **Шрифт и оболочка.** Если установлен JetBrains Mono, раскомментируй `normal`. Если нужен именно Bash в режиме входа, раскомментируй `shell` в `[terminal]`.
- **Курсор.** Вместо `"Block"` можно указать `"Beam"` или `"Underline"`. При `blinking = "Off"` приложение в терминале может включить мигание. Значение `"Never"` запрещает его полностью.
- **Новые клавиши.** `Ctrl+Shift+N` создаёт окно, `F11` переключает полноэкранный режим. Эти привязки добавлены в примере. Если в конфиге уже есть `[keyboard]`, допиши элементы в текущий массив `bindings`.

### Темы и порядок загрузки

Скачай нужную схему из [alacritty-theme](https://github.com/alacritty/alacritty-theme/tree/master/themes) и положи её рядом с конфигом в подкаталог `themes/`. Для файла `themes/dracula.toml` раскомментируй `import` в `[general]`. Относительный путь отсчитывается от файла, в котором он указан.

Alacritty читает импорты по порядку, затем применяет основной файл. Чтобы фон и текст тоже взялись из темы, убери из примера секцию `[colors.primary]` вместе с двумя строками цветов. Если хочешь сохранить свои цвета поверх темы, оставь её.

### Масштаб шрифта через Ctrl и колесо мыши с 0.17

Добавь блок к основному конфигу. Если секция `[mouse]` уже есть, объедини привязки в один массив.

<details open>
<summary>Увеличение и уменьшение шрифта в Alacritty 0.17.0</summary>

```toml
[mouse]
bindings = [
  { mouse = "WheelUp", mods = "Control", action = "IncreaseFontSize" },
  { mouse = "WheelDown", mods = "Control", action = "DecreaseFontSize" },
]
```

</details>

Удерживай `Ctrl` и прокрути колесо. Обычная прокрутка без `Ctrl` продолжит листать историю. Вернуть размер из конфига можно через `Ctrl+0`.

## 🔄 Старые версии и миграция

### YAML для 0.11 и 0.12

В Debian 12 и Ubuntu 24.04 со штатным пакетом используй `~/.config/alacritty/alacritty.yml`. Здесь оболочка задана явно. Если хочешь оставить системную, убери блок `shell`.

<details>
<summary>Минимальный alacritty.yml для старых пакетов</summary>

```yaml
live_config_reload: true
window:
  padding: { x: 10, y: 10 }
scrolling:
  history: 20000
font:
  size: 12.0
shell:
  program: /bin/bash
  args: ["--login"]
```

</details>

### Переход на современный TOML

В **0.13** параметры `import`, `live_config_reload`, `working_directory`, `ipc_socket` и `shell` находились в корне TOML, до первой секции. С **0.14** первые четыре относятся к `[general]`, а `shell` — к `[terminal]`. Команда миграции с 0.14 умеет обновлять и ранний TOML.

1. После обновления Alacritty сохрани резервную копию конфига и подключаемых файлов. Миграция проходит по импортам и может изменить существующий TOML на месте.
2. Посмотри результат без записи через `alacritty migrate --dry-run -c ~/.config/alacritty/alacritty.yml`. Для перехода с 0.13 укажи путь к `alacritty.toml`.
3. Проверь секции и пути. Если всё верно, повтори команду без `--dry-run`. Для YAML рядом появится `alacritty.toml`. Если такой файл уже есть, сначала сохрани его отдельно.
4. Запусти `alacritty -vv --config-file ~/.config/alacritty/alacritty.toml` и проверь сообщения о загрузке.

> [!tip] Как обрабатывать импорты отдельно
> Добавь `--skip-imports` к команде предпросмотра и к команде записи. Затем перенеси подключённые файлы по отдельности и сверь пути в `[general]`. В выводе `--dry-run` есть служебные строки, поэтому перенаправлять весь вывод в `alacritty.toml` не стоит.

## 🪟 Управление работающим окном

В Unix команда `alacritty msg` связывается с работающим процессом через локальный сокет (IPC). По умолчанию `ipc_socket` включён. Запускай команды прямо в нужном окне Alacritty, где уже заданы `ALACRITTY_SOCKET` и `ALACRITTY_WINDOW_ID`.

| Задача | Команда |
| :--- | :--- |
| Посмотреть действующие настройки в JSON с 0.16 | `alacritty msg get-config` |
| Временно изменить размер шрифта в текущем окне | `alacritty msg config 'font.size=16.0'` |
| Сбросить все временные изменения, сделанные через IPC для окна | `alacritty msg config --reset` |
| Открыть ещё одно окно того же процесса в текущем каталоге | `alacritty msg create-window --working-directory "$PWD"` |

Так можно подобрать размер шрифта и затем записать его в `[font]`. Изменения через `msg config` сохраняются только в работающем процессе.

## ⌨️ Горячие клавиши по умолчанию

### Linux и Windows, Alacritty 0.17.0

| Сочетание | Действие |
| :--- | :--- |
| `Ctrl+Shift+C` / `Ctrl+Shift+V` | Скопировать выделение / вставить из буфера обмена |
| `Ctrl+Shift+F` / `Ctrl+Shift+B` | Искать вперёд / назад |
| `Enter` / `Shift+Enter` / `Esc` | В обычном поиске перейти к следующему или предыдущему совпадению либо выйти |
| `Ctrl+Shift+O` | Показать метки ссылок. Набери метку, чтобы открыть ссылку |
| `Ctrl+Shift+Space` | Войти в vi-режим или выйти из него |
| `Ctrl+=` / `Ctrl+-` / `Ctrl+0` | Увеличить, уменьшить или сбросить размер шрифта |
| `Shift+PageUp` / `Shift+PageDown` | Прокрутить историю на страницу |
| `Shift+Home` / `Shift+End` | Перейти в начало / конец истории |

`Ctrl+L` в обычном режиме убирает сообщение Alacritty и передаёт управляющий символ приложению. В Bash с Readline это обычно очищает экран. История прокрутки остаётся доступной.

### Как скопировать строку без мыши

1. Нажми `Ctrl+Shift+Space`. В vi-режиме перемещайся клавишами `h`, `j`, `k`, `l`.
2. Найди нужную строку через `/` и `Enter`. Перейти между совпадениями можно через `n` и `N`.
3. Нажми `Shift+V` для выделения строки, затем `y` для копирования. Для выделения по символам используй `v`, для прямоугольной области — `Ctrl+V`.
4. Вернись к вводу через `i`. С версии 0.16 клавиша `Shift+Y` копирует от курсора до конца строки без предварительного выделения.

Если приложение перехватывает мышь, удерживай `Shift` во время выделения. В полноэкранных программах, которые используют альтернативный экран, прокруткой часто управляет сама программа.

## 🔌 SSH, tmux и ошибка unknown terminal

После входа по SSH программы на сервере ориентируются на переменную `TERM`. Если локально есть описание `alacritty` в базе terminfo, Alacritty обычно задаёт `TERM=alacritty`. На удалённой машине такой записи может не оказаться. Тогда `clear`, `less` или редактор могут сообщить `unknown terminal` либо `Error opening terminal`.

1. В удалённой оболочке выполни `echo "$TERM"` и `infocmp "$TERM"`. Проверяй значение в том окружении, где возникла ошибка. Внутри мультиплексора оно может отличаться.
2. Если `infocmp` установлен, но запись отсутствует, установи на сервере описание терминала. В [инструкции Alacritty](https://github.com/alacritty/alacritty/blob/v0.17.0/INSTALL.md#terminfo) есть исходник и команда для `tic`. Для установки в домашний каталог можно указать `tic -x -o ~/.terminfo alacritty.info` из каталога с [файлом alacritty.info](https://github.com/alacritty/alacritty/blob/v0.17.0/extra/alacritty.info).
3. Если нужно подключиться сразу и сервер знает `xterm-256color`, для одного подключения из локальной оболочки подойдёт `TERM=xterm-256color ssh user@host`. Подставь имя пользователя и адрес сервера. Это временный режим совместимости.

Чтобы продолжить работу после разрыва соединения, запускай [tmux](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md) или [GNU Screen](screen%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20GNU%20Screen%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BE%D0%B1%D0%BB%D0%B0%D1%81%D1%82%D0%B8%29.md) на удалённой машине. Окно Alacritty можно закрыть, затем снова подключиться по SSH и вернуться в сессию.

## ⚖️ Сравнение терминалов

| Терминал | Организация работы | Настройка и управление | Когда пригодится |
| :--- | :--- | :--- | :--- |
| [Rio](Rio%20%E2%80%94%20%D0%B1%D1%8B%D1%81%D1%82%D1%80%D1%8B%D0%B9%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20WebGPU%20%28Rust%29.md) | Вкладки, сплиты, окно Quake | TOML, сочетания клавиш | Нативный Vulkan в Linux, изображения и работа с выводом через OSC 133 |
| **Alacritty** | Отдельные окна в Linux, панели через tmux или оконный менеджер | TOML с 0.13, IPC в Unix | Минималистичный OpenGL-терминал, поиск и копирование в vi-режиме |
| [kitty](kitty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20kittens%20%D0%B8%20%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%BE%D0%B9%20%28OpenGL%29.md) | Вкладки и раскладки панелей | `kitty.conf`, kittens, удалённое управление | Изображения в терминале и автоматизация раскладок |
| [Konsole](Konsole%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20KDE%20%28%D0%BF%D1%80%D0%BE%D1%84%D0%B8%D0%BB%D0%B8%2C%20split-view%2C%20Qt%29.md) | Вкладки и разделение окна | Графические профили, D-Bus, KPart | Интеграция с KDE и настройка профилей без правки файлов |
| [Horizon](Horizon%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%C2%AB%D0%B1%D0%B5%D1%81%D0%BA%D0%BE%D0%BD%D0%B5%D1%87%D0%BD%D1%8B%D0%B9%20%D1%85%D0%BE%D0%BB%D1%81%D1%82%C2%BB%20%D0%BD%D0%B0%20GPU%20%28Rust%29.md) | Свободное размещение панелей на холсте | Рабочие пространства и визуальные раскладки | Обзор множества терминалов и агентов на одной доске |
| [Rex](Rex%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20Superlogical.md) | Сессии, вкладки и панели на сервере | `rex` CLI, Lua, API | Возврат к работающим процессам с другого устройства. В Linux доступны сервер и CLI, графический клиент ещё в разработке |
| [Warp](Warp%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20%D0%B1%D0%BB%D0%BE%D0%BA%D0%B0%D0%BC%D0%B8%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%20%D0%B8%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%B0%D0%BC%D0%B8.md) | Вкладки, панели и блоки команд | Панель настроек, `settings.toml`, Workflows | Фильтрация готового вывода, повтор команд и работа с агентами |

## 🔗 Ссылки

- [Сайт Alacritty](https://alacritty.org) · [Репозиторий](https://github.com/alacritty/alacritty) · [Релизы](https://github.com/alacritty/alacritty/releases)
- [Настройки TOML](https://alacritty.org/config-alacritty.html) · [Горячие клавиши](https://alacritty.org/config-alacritty-bindings.html) · [Команды alacritty msg](https://github.com/alacritty/alacritty/blob/v0.17.0/extra/man/alacritty-msg.1.scd)
- [Старый пример YAML для 0.12.2](https://github.com/alacritty/alacritty/blob/v0.12.2/alacritty.yml) · [Темы](https://github.com/alacritty/alacritty-theme) · [Обзор на Хабре](https://habr.com/ru/articles/746730/)

#Terminal #Alacritty #OpenGL #Rust #Linux
