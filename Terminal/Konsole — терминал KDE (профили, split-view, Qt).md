---
создал заметку: 2026-06-16T15:30:00
обновлено: 2026-12-27
author: WhiteK0T
tags:
  - Terminal
  - Konsole
  - KDE
  - Qt
  - Linux
Источник:
  - https://konsole.kde.org
  - https://docs.kde.org/?application=konsole
  - https://apps.kde.org/system/konsole/
  - https://kde.org/announcements/changelogs/gear/26.12.0/#konsole
  - https://invent.kde.org/utilities/konsole/-/tree/v26.12.0
---

# 🖥️ Konsole — терминал KDE (профили, split-view, Qt)

**[Konsole](https://konsole.kde.org/)** — штатный эмулятор терминала KDE на Qt и KDE Frameworks. В нём можно настроить отдельные профили для разработки и администрирования, разделить вкладку на несколько панелей и сохранить раскладку в JSON. В Dolphin, Kate и KDevelop встроенный терминал работает через компонент Konsole KPart.

> [!info] Версии на 27.12.2026
> Текущий выпуск — **[Konsole 26.12.0](https://download.kde.org/stable/release-service/26.12.0/src/)** из KDE Gear. В [журнале изменений](https://kde.org/announcements/changelogs/gear/26.12.0/#konsole) отмечены исправления обновления поиска после очистки истории, прокрутки на HiDPI-тачпадах и видимости полос прокрутки в тёмных темах Breeze. Примеры профиля и раскладки ниже подходят также для **26.08.3**.

## ✨ Возможности

- **Профили.** Для каждой задачи можно выбрать команду запуска, рабочий каталог, шрифт, цвета, вид курсора и глубину истории.
- **Вкладки и панели.** В одной вкладке можно открыть несколько независимых оболочек, переключаться между ними с клавиатуры и временно разворачивать активную панель.
- **Работа с выводом.** Поиск по истории, выделение с клавиатуры, сохранение вывода в файл, уведомления об активности, тишине или завершении процесса.
- **Интеграция с KDE.** Закладки каталогов и SSH-подключений, открытие файлового менеджера, управление сессиями через D-Bus. В Dolphin клавиша `F4` показывает встроенный терминал.

## 📦 Установка

| Система | Команда | Версия в репозитории на 27.12.2026 |
| :--- | :--- | :--- |
| [Gentoo](https://packages.gentoo.org/packages/kde-apps/konsole) | `emerge --ask kde-apps/konsole` | Стабильная amd64 — 26.08.3, в `~amd64` доступна 26.12.0 |
| [Arch Linux](https://archlinux.org/packages/extra/x86_64/konsole/) | `sudo pacman -S konsole` | 26.12.0-1 в Extra |
| [Debian 13 Trixie](https://packages.debian.org/trixie/konsole) | `sudo apt install konsole` | `4:25.04.2-1` |
| [Ubuntu 26.04 LTS](https://packages.ubuntu.com/en/resolute/kde/konsole) | `sudo apt install konsole` | `4:25.12.3-0ubuntu1` в Universe |

Проверить установленную версию можно через `konsole --version`. Вне Plasma менеджер пакетов установит необходимые библиотеки Qt и KDE Frameworks. Для Windows и macOS на [странице KDE](https://apps.kde.org/system/konsole/) есть тестовые ночные сборки.

Для работы с роутером под Entware достаточно установить Konsole на рабочую станцию и подключаться по [SSH](../Network/SSH/SSH-%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md). Чтобы продолжить работу после разрыва соединения, запускай [tmux](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md) или [GNU Screen](screen%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20GNU%20Screen%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BE%D0%B1%D0%BB%D0%B0%D1%81%D1%82%D0%B8%29.md) на удалённом хосте.

## ⚙️ Профили

Открой **Настройки → Управление профилями**. Создай профиль `Coding` и выбери его настройки. Для изменения существующего профиля есть пункт **Настройки → Настроить профиль**. Шрифт удобнее выбирать на вкладке «Внешний вид», где результат сразу виден и Qt сам формирует строку `Font`.

### Где лежат настройки в Linux

| Файл при стандартных путях XDG | Назначение |
| :--- | :--- |
| `~/.config/konsolerc` | Общие настройки отдельного приложения Konsole и профиль по умолчанию |
| `~/.local/share/konsole/Coding.profile` | Параметры пользовательского профиля Coding |
| `~/.local/share/konsole/<имя>.colorscheme` | Пользовательская цветовая схема |

При переносе на другую машину скопируй профиль и его пользовательскую цветовую схему. Шрифты установи отдельно. Если меняешь файлы вручную, закрой окна Konsole, чтобы при выходе программа не перезаписала изменения.

### Пример профиля Coding

Профиль запускает Bash, использует схему Breeze и сохраняет последние 20 000 строк истории. Курсор — мигающая вертикальная черта. Если нужна системная оболочка, убери строку `Command=/bin/bash`.

<details open>
<summary>~/.local/share/konsole/Coding.profile</summary>

```ini
[General]
Name=Coding
Command=/bin/bash
Parent=FALLBACK/

[Appearance]
ColorScheme=Breeze

[Scrolling]
HistoryMode=1
HistorySize=20000

[Cursor Options]
CursorShape=1

[Terminal Features]
BlinkingCursorEnabled=true
```

</details>

| Параметр | Значения |
| :--- | :--- |
| `Parent=FALLBACK/` | Наследовать остальные настройки встроенного профиля |
| `HistoryMode` | `0` — отключить историю, `1` — ограничить числом строк, `2` — хранить без фиксированного лимита в течение сеанса |
| `HistorySize` | Лимит строк при `HistoryMode=1`. Для режима `2` этот параметр не задаёт верхнюю границу |
| `CursorShape` | `0` — блок, `1` — вертикальная черта, `2` — подчёркивание |
| `BlinkingCursorEnabled` | Мигание курсора. Параметр относится к `[Terminal Features]`. За мигание самого текста отвечает `BlinkingTextEnabled` |

Для длинных логов учитывай, что неограниченная история может занимать место на диске. Числовые значения в файле записывай без пояснений после них. Секции и названия параметров приведены в [Profile.cpp](https://github.com/KDE/konsole/blob/v26.12.0/src/profile/Profile.cpp), значения режимов — в [Enumeration.h](https://github.com/KDE/konsole/blob/v26.12.0/src/Enumeration.h).

### Как выбрать профиль по умолчанию

Сначала проверь, что `konsole --list-profiles` показывает `Coding`. Открой пробное окно через `konsole --separate --profile Coding --workdir /tmp`. Если настройки подходят, назначь профиль основным через управление профилями или измени ключ в существующей секции `[Desktop Entry]`.

<details>
<summary>Фрагмент ~/.config/konsolerc</summary>

```ini
[Desktop Entry]
DefaultProfile=Coding.profile
```

</details>

В `DefaultProfile` указывается имя файла с расширением. Для встроенного терминала приложение, например Dolphin, может задать собственный профиль. Порядок выбора описан в [ProfileManager.cpp](https://github.com/KDE/konsole/blob/v26.12.0/src/profile/ProfileManager.cpp).

## 🪟 Две вкладки или две панели

### Открыть каталоги в разных вкладках

Сохрани пример под именем `tabs.txt` и запусти `konsole --separate --tabs-from-file tabs.txt`. Для каждой строки нужен хотя бы один параметр `profile` или `command`. Поля разделяются парой символов `;;`.

<details open>
<summary>tabs.txt — две вкладки с профилем Coding</summary>

```text
title: Project;; profile: Coding;; workdir: /tmp
title: Logs;; profile: Coding;; workdir: /var/log
```

</details>

В версиях 26.08.3 и 26.12.0 откроются **три вкладки**. Первые две будут в `/tmp` и `/var/log`, последнюю Konsole создаст обычным способом с профилем по умолчанию. Это предусмотрено в [обработчике параметров запуска](https://github.com/KDE/konsole/blob/v26.12.0/src/Application.cpp).

### Открыть те же каталоги рядом в одной вкладке

Для разового разделения окна выбери **Вид → Разделить окно**. Готовую раскладку можно сохранить через **Вид → Сохранить макет вкладки** (`Save Tab Layout`), затем загрузить через **Загрузить макет вкладки** или командой `konsole --separate --layout split.json`.

<details open>
<summary>split.json — две панели слева и справа</summary>

```json
{
  "Orientation": "Horizontal",
  "Widgets": [
    { "SessionRestoreId": 0, "WorkingDirectory": "/tmp" },
    { "SessionRestoreId": 0, "WorkingDirectory": "/var/log" }
  ]
}
```

</details>

При `Horizontal` панели расположены рядом, при `Vertical` — одна над другой. В этом примере создаются две новые оболочки с заданными рабочими каталогами. Раскладка не сохраняет запущенные процессы. Перед загрузкой чужого JSON проверь поле `Command`, поскольку [Konsole умеет выполнять команды из раскладки](https://github.com/KDE/konsole/blob/v26.12.0/src/ViewManager.cpp).

## ⌨️ Горячие клавиши в Linux

| Сочетание | Действие |
| :--- | :--- |
| `Ctrl+Shift+C` / `Ctrl+Shift+V` | Копировать / вставить |
| `Ctrl+Shift+T` / `Ctrl+Shift+N` | Новая вкладка / новое окно |
| `Ctrl+Shift+W` / `Ctrl+Shift+Q` | Закрыть текущую сессию / закрыть окно |
| `Shift+←` / `Shift+→` | Предыдущая / следующая вкладка |
| `Ctrl+PageUp` / `Ctrl+PageDown` | Предыдущая / следующая вкладка |
| `Ctrl+Alt+←` / `Ctrl+Alt+→` | Переместить вкладку влево / вправо |
| `Ctrl+(` / `Ctrl+)` | Разделить окно слева и справа / сверху и снизу |
| `Ctrl+*` | Автоматически выбрать направление разделения |
| `Ctrl+Shift` + стрелка | Переместить фокус на соседнюю панель |
| `Ctrl+Shift+[` / `Ctrl+Shift+]` | Уменьшить / увеличить активную панель |
| `Ctrl+Shift+E` | Развернуть активную панель или вернуть прежнюю раскладку |
| `Ctrl+Shift+H` | Отсоединить активную панель в отдельное окно |
| `Ctrl+Shift+F` | Поиск по выводу, `F3` / `Shift+F3` — следующее / предыдущее совпадение |
| `Ctrl+Shift+D` | Включить или выключить выделение текста с клавиатуры |
| `Ctrl+=` / `Ctrl+-` / `Ctrl+Alt+0` | Увеличить, уменьшить или сбросить размер шрифта |
| `Ctrl+Shift+K` | Очистить историю прокрутки и сбросить состояние терминала |
| `Ctrl+Shift+M` / `F11` | Показать или скрыть меню / переключить полноэкранный режим |

На стандартной американской раскладке `Ctrl+(` набирается как `Ctrl+Shift+9`, а `Ctrl+)` — как `Ctrl+Shift+0`. Чтобы отделить всю вкладку, выбери **Вид → Отделить текущую вкладку**. Назначить собственное сочетание можно в **Настройки → Комбинации клавиш**.

**Как скопировать строку без мыши.** Нажми `Ctrl+Shift+D`, перейди к нужной строке стрелками или клавишами `h`, `j`, `k`, `l`. Начни построчное выделение через `Shift+V`, скопируй его через `Ctrl+Shift+C` и выйди из режима через `Esc`.

## 🛠️ Командная строка и D-Bus

| Задача | Команда |
| :--- | :--- |
| Показать доступные свойства профиля | `konsole --list-profile-properties` |
| Открыть окно со встроенным профилем для диагностики | `konsole --separate --builtin-profile` |
| Выполнить команду и оставить результат на экране | `konsole --hold -e uname -a` |
| Запустить в фоне и вызывать окно по `Ctrl+Shift+F12` | `konsole --background-mode` |
| Узнать лимит истории активной сессии из её оболочки | `qdbus6 "$KONSOLE_DBUS_SERVICE" "$KONSOLE_DBUS_SESSION" org.kde.konsole.Session.historySize` |

Параметр `-e` ставь последним из параметров Konsole, всё после него передаётся запускаемой команде. Для `--new-tab` в версиях 26.x проверь настройку запуска всех окон Konsole в одном процессе.

Команду D-Bus запускай в локальной оболочке самой Konsole. В зависимости от дистрибутива утилита Qt 6 может называться `qdbus6` или `qdbus`. Для профиля Coding ожидается ответ `20000`. Значение `0` означает отключённую историю, `-1` — неограниченную. Переменные окружения указывают на нужный экземпляр приложения и сеанс, поэтому не приходится угадывать номер окна или PID.

## ⚖️ Сравнение терминалов

| Терминал | Организация работы | Настройка и управление | Когда пригодится |
| :--- | :--- | :--- | :--- |
| [Rio](Rio%20%E2%80%94%20%D0%B1%D1%8B%D1%81%D1%82%D1%80%D1%8B%D0%B9%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20WebGPU%20%28Rust%29.md) | Вкладки, сплиты, окно Quake | TOML, сочетания клавиш | Нативный Vulkan в Linux, изображения и работа с выводом через OSC 133 |
| [Alacritty](Alacritty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20OpenGL%20%28%D0%BC%D0%B8%D0%BD%D0%B8%D0%BC%D0%B0%D0%BB%D0%B8%D0%B7%D0%BC%29.md) | Отдельные окна в Linux, панели через tmux или оконный менеджер | TOML с 0.13, IPC в Unix | Минималистичный OpenGL-терминал, поиск и копирование в vi-режиме |
| [kitty](kitty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20kittens%20%D0%B8%20%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%BE%D0%B9%20%28OpenGL%29.md) | Вкладки и раскладки панелей | `kitty.conf`, kittens, удалённое управление | Изображения в терминале и автоматизация раскладок |
| **Konsole** | Вкладки и разделение окна | Графические профили, D-Bus, KPart | Интеграция с KDE и настройка профилей без правки файлов |
| [Horizon](Horizon%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%C2%AB%D0%B1%D0%B5%D1%81%D0%BA%D0%BE%D0%BD%D0%B5%D1%87%D0%BD%D1%8B%D0%B9%20%D1%85%D0%BE%D0%BB%D1%81%D1%82%C2%BB%20%D0%BD%D0%B0%20GPU%20%28Rust%29.md) | Свободное размещение панелей на холсте | Рабочие пространства и визуальные раскладки | Обзор множества терминалов и агентов на одной доске |
| [Rex](Rex%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20Superlogical.md) | Сессии, вкладки и панели на сервере | `rex` CLI, Lua, API | Возврат к работающим процессам с другого устройства. В Linux доступны сервер и CLI, графический клиент ещё в разработке |
| [Warp](Warp%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20%D0%B1%D0%BB%D0%BE%D0%BA%D0%B0%D0%BC%D0%B8%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%20%D0%B8%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%B0%D0%BC%D0%B8.md) | Вкладки, панели и блоки команд | Панель настроек, `settings.toml`, Workflows | Фильтрация готового вывода, повтор команд и работа с агентами |

<details>
<summary>Платформы, графика и лицензии</summary>

| Терминал | Графическая часть | Поддержка Windows | Лицензия или условия |
| :--- | :--- | :--- | :--- |
| Rio | Rust, Vulkan в Linux, Metal в macOS, wgpu в Windows | Нативная сборка | MIT |
| Alacritty | Rust, OpenGL | Нативная сборка с ConPTY | Apache 2.0 |
| kitty | OpenGL, протокол Kitty Graphics, `kitten icat` | Нативной сборки нет | GPL v3 |
| Konsole | C++ и Qt, интеграция с KDE | [Доступны ночные сборки KDE](https://apps.kde.org/system/konsole/) | [GPL v2 или новее](https://github.com/KDE/konsole/blob/master/src/main.cpp) для основной программы |
| Horizon | Rust, wgpu, двумерный холст | [Сборка x64 для v0.2.7](https://github.com/peters/horizon/releases/tag/v0.2.7) | MIT |
| Rex | Клиент на базе libghostty, отдельный сервер | Сервер доступен, графический клиент в бете | [Бесплатное использование](https://www.superlogical.com/rex/download) |
| Warp | Rust, в Linux нужен OpenGL ES 3.0+ или Vulkan | Нативная сборка | [AGPL v3 для клиента, MIT для библиотек интерфейса](https://github.com/warpdotdev/warp#licensing) |

</details>

## 🔗 Ссылки

- [Сайт Konsole](https://konsole.kde.org/) · [Руководство KDE](https://docs.kde.org/?application=konsole) · [Исходники 26.12.0](https://invent.kde.org/utilities/konsole/-/tree/v26.12.0)
- [Вкладки и панели](https://github.com/KDE/konsole/blob/v26.12.0/src/ViewManager.cpp) · [Сочетания клавиш сессии](https://github.com/KDE/konsole/blob/v26.12.0/src/session/SessionController.cpp) · [Интерфейс сессии D-Bus](https://github.com/KDE/konsole/blob/v26.12.0/src/session/Session.h)

#Terminal #Konsole #KDE #Qt #Linux
