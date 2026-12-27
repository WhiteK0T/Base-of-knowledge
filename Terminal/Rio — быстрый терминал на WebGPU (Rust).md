---
создал заметку: 2026-06-16T14:00:00
обновлено: 2026-12-27
author: WhiteK0T
tags:
  - Terminal
  - Rio
  - WebGPU
  - Vulkan
  - Rust
  - Linux
Источник:
  - https://rioterm.com
  - https://rioterm.com/docs/config
  - https://rioterm.com/changelog
  - https://github.com/raphamorim/rio
  - https://github.com/raphamorim/rio/releases/tag/v0.6.0
  - https://github.com/raphamorim/rio/blob/v0.6.0/CHANGELOG.md
  - https://github.com/gentoo/guru/tree/master/x11-terms/rio
  - https://itshaman.ru/news/software/rio-bystryi-terminal-s-podderzhkoi-webgpu-dlya-linux
---

# 🌊 Rio — быстрый GPU-терминал на Rust

**[Rio](https://rioterm.com)** — кроссплатформенный эмулятор терминала на Rust с лицензией MIT. Автор — Raphael Amorim. В одном окне можно открыть несколько вкладок, разделить вкладку на панели и вызвать отдельный выпадающий терминал в режиме Quake. Настройки хранятся в текстовом файле `config.toml`.

> [!info] Какой пример конфига взять
> На 27.12.2026 в [GitHub Releases](https://github.com/raphamorim/rio/releases/tag/v0.6.0) уже есть **0.6.0** от 26 декабря. В [Arch Extra](https://archlinux.org/packages/extra/x86_64/rio/), [Gentoo GURU](https://github.com/gentoo/guru/tree/master/x11-terms/rio) и [Flathub](https://flathub.org/apps/com.rioterm.Rio) пока **0.5.32**. Посмотри версию через `rio --version`. Первый пример подходит обеим версиям, второй дополняет его для 0.6.0.

## ✨ Возможности

- **Вкладки и сплиты.** В одной панели можно запустить сборку, в другой читать логи. Вкладки объединяют панели по задачам.
- **Quake.** Действие `ToggleQuake` показывает и скрывает выпадающее окно с собственной оболочкой.
- **Интеграция с оболочкой.** Переход между приглашениями командной строки (`ScrollToPrevPrompt` и `ScrollToNextPrompt`), уведомления о завершении долгих команд и копирование их вывода.
- **Работа с текстом.** Поиск, vi-режим, палитра команд, лигатуры и настройка OpenType.
- **Графика.** Изображения в форматах Sixel, iTerm2 и Kitty Graphics Protocol, фоновое изображение, прозрачность и размытие.

## 🆕 Что изменилось в 0.6.0

| Возможность | Что изменилось на практике |
| :--- | :--- |
| Копирование вывода | `CopyLastCommandOutput` забирает вывод текущей или последней команды без приглашения и самой команды. Нужны метки OSC 133 |
| История прокрутки | После секунды простоя Rio сжимает строки за пределами видимой области. Лимит `scrollback-history-limit` по-прежнему измеряется в строках |
| Вставка текста | Rio запрашивает подтверждение перед вставкой многострочного текста в обычном режиме. Для режима bracketed paste есть отдельная настройка |
| Рабочий каталог | `working-dir` понимает `"home"`, `"~"`, пути вида `"~/src"` и `"inherit"`. Если каталог недоступен, Rio выдаст предупреждение и запустит оболочку в текущем каталоге |
| Вложенные панели | Исправлено перемещение разделителей с клавиатуры. При уменьшении окна панели сохраняют пропорции |
| Шрифты и курсор | Исправлено отображение вариативных шрифтов в Linux и Windows. Лигатура снова соединяется, когда курсор уходит с неё |

### Что уже есть в 0.5.32

- **0.5.28** — автоматическая интеграция с оболочкой и индикатор звонка во вкладке.
- **0.5.29–0.5.31** — анимация индикатора прогресса, поддержка запуска через `xdg-terminal-exec` и улучшения работы с гиперссылками OSC 8.
- **0.5.32** — уведомления о завершении команды через `[notify-on-command-finish]`. В Windows установщик MSI и переносимый ZIP включают современную версию ConPTY.

<details>
<summary>Что изменилось после 0.4.4 в ранних выпусках</summary>

| Версия | Изменение |
| :--- | :--- |
| 0.4.11 | Исправлен выбор шрифтов из коллекций `.ttc` и обработка сочетаний `Ctrl` с цифрами. Параметры `fonts.features` и привязки клавиш можно менять без перезапуска |
| 0.4.12 | Появились Quake и поддержка OSC 133. Восстановлено отображение Sixel и iTerm2 в истории прокрутки |
| 0.5.0 | Ядро терминала выделено в `rio-vt`, для встраивания появился `librio` с C ABI. Добавлены действия для вызова Quake и переходов по приглашениям |
| 0.5.3 | Ускорен разбор текста. [rio-vt-benchmark](https://github.com/raphamorim/rio-vt-benchmark) измеряет работу ядра без отрисовки окна |
| 0.5.5 | В Windows уменьшена задержка при вводе в консольных приложениях с синхронизированным выводом через ConPTY |

</details>

Подробности есть в [журнале изменений для тега v0.6.0](https://github.com/raphamorim/rio/blob/v0.6.0/CHANGELOG.md).

## 📦 Установка

| Система | Как установить |
| :--- | :--- |
| Arch Linux | `sudo pacman -S rio` из официального репозитория Extra |
| Gentoo | `emerge --ask x11-terms/rio` после подключения GURU |
| Debian / Ubuntu | Скачать `.deb` из [релиза](https://github.com/raphamorim/rio/releases/tag/v0.6.0) под свою архитектуру и графическую сессию |
| Flatpak | `flatpak install flathub com.rioterm.Rio`, запуск через `flatpak run com.rioterm.Rio` |
| macOS / Windows | В [релизах](https://github.com/raphamorim/rio/releases) доступны DMG для macOS, MSI и переносимый ZIP для Windows |

### Debian и Ubuntu

> [!warning] У пакета `rio` другое назначение
> В [Debian 13](https://packages.debian.org/trixie/sound/rio) и [Ubuntu Questing](https://packages.ubuntu.com/source/questing/sound/rio) пакет `rio` содержит утилиту управления MP3-плеером Diamond Rio. Пакет терминала в релизах называется **`rioterm`**, а команда запуска — **`rio`**.

1. Узнай архитектуру через `dpkg --print-architecture` и тип текущей сессии через `echo "$XDG_SESSION_TYPE"`.
2. Выбери сборку `amd64` или `arm64` с нужным суффиксом. Например, для X11 на amd64 подойдёт `rioterm_0.6.0_amd64_x11.deb`, для Wayland — `rioterm_0.6.0_amd64_wayland.deb`.
3. В каталоге загрузки выполни `sha256sum rioterm_0.6.0_amd64_x11.deb` и сверь результат с записью для этого файла в `checksums.txt` из релиза.
4. Установи выбранный файл через `sudo apt install ./rioterm_0.6.0_amd64_x11.deb`. Для другой сборки подставь её имя в обе команды.

### Gentoo и GURU

Если оверлей ещё не подключён, выполни от root `eselect repository enable guru`, затем `emaint sync -r guru`. У [ебилда 0.5.32](https://github.com/gentoo/guru/blob/master/x11-terms/rio/rio-0.5.32.ebuild) ключевое слово `~amd64`. На стабильной amd64 при необходимости разреши `x11-terms/rio ~amd64` в `/etc/portage/package.accept_keywords/`. Оставь включённым хотя бы один USE-флаг из `X` и `wayland`. По умолчанию включены оба.

### Роутеры и Entware

Rio требует графической сессии. Установи его на рабочую станцию и подключайся к роутеру по [SSH](../Network/SSH/SSH-%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md).

## 🧩 Рендеринг и WebGPU

В ранних описаниях Rio часто встречается **WebGPU**. В 0.6.0 стандартный графический бэкенд зависит от платформы. На Linux используется нативный **Vulkan**, на macOS — **Metal**, на Windows — **wgpu**. Для обычного запуска можно пропустить `backend` в `[renderer]`.

- **`strategy = "events"`** обновляет окно по событиям. Режим `"game"` перерисовывает его непрерывно и увеличивает нагрузку на GPU.
- **`use-cpu = true`** включает экспериментальный программный рендерер tiny-skia. Он пригодится для диагностики проблем с GPU. Изображения, GPU-фильтры и скругления в нём недоступны.
- **CRT-фильтры** через `renderer.filters` требуют сборки с поддержкой `wgpu`. Ебилд GURU 0.5.32 включает только выбранные оконные системы. В Linux-сборке 0.6.0 без `wgpu` явный выбор `backend = "Webgpu"` приведёт к переходу на CPU.

Допустимые имена бэкендов перечислены в [renderer.rs](https://github.com/raphamorim/rio/blob/v0.6.0/rio-backend/src/config/renderer.rs). Значений `Automatic`, `GL` и `Dx12` в этом списке нет. См. также [параметры сборки](https://github.com/raphamorim/rio/blob/v0.6.0/frontends/rioterm/Cargo.toml) и [выбор рендерера при запуске](https://github.com/raphamorim/rio/blob/v0.6.0/frontends/rioterm/src/screen/mod.rs#L193-L223).

## ⚙️ Конфиг (`config.toml`)

Команда `rio --write-config` создаёт заготовку со ссылкой на документацию и сохраняет существующий файл, если он уже есть. Открыть конфиг из Rio в Linux можно через `Ctrl+Shift+,`.

| Платформа | Путь по умолчанию |
| :--- | :--- |
| Linux | `$XDG_CONFIG_HOME/rio/config.toml`, обычно `~/.config/rio/config.toml` |
| macOS | `~/.config/rio/config.toml` |
| Windows | `%LOCALAPPDATA%\rio\config.toml` |

Переменная `RIO_CONFIG_HOME` задаёт каталог, в котором Rio ищет `config.toml`. Большинство изменений, включая привязки клавиш, подхватывается на лету. После смены графического бэкенда перезапусти Rio.

### Базовые настройки для 0.5.32 и 0.6.0

В примере окно размером 960 × 600, вкладки, сплиты и уведомления о долгих командах. Для запуска достаточно штатного шрифта. Если у тебя уже есть конфиг, перенеси нужные параметры в существующие секции. Повторное объявление одной секции вызовет ошибку TOML.

<details open>
<summary>config.toml для обеих версий</summary>

```toml
# Общие параметры идут перед первой секцией.
confirm-before-quit = true
copy-on-select = false
shell-integration = true
line-height = 1.0
margin = [10]
scrollback-history-limit = 10000

[window]
width = 960
height = 600
mode = "Windowed"
opacity = 1.0
decorations = "Enabled"
quake-width-percentage = 1.0
quake-height-percentage = 0.4

[renderer]
strategy = "events"
use-cpu = false

[fonts]
size = 14
# family = "JetBrains Mono"   # если шрифт установлен
# features = ["-calt", "-liga"]

[scroll]
multiplier = 3.0

[colors]
background = "#1e1e2e"
foreground = "#cdd6f4"
cursor = "#f5e0dc"

[cursor]
shape = "block"
blinking = false

[navigation]
mode = "Tab"
use-split = true
hide-if-single = true
unfocused-split-opacity = 0.7

[notify-on-command-finish]
when = "unfocused"
after = 10000
bell = false
notify = true

[bindings]
keys = [
  { key = "Left", with = "control | shift", action = "SelectPrevSplit" },
  { key = "Right", with = "control | shift", action = "SelectNextSplit" },
  { key = "F12", with = "control | shift", action = "ToggleQuake" },
  # Только для 0.6.0 и новее, убери знак комментария при необходимости.
  # { key = "y", with = "control | shift", action = "CopyLastCommandOutput" },
]
```

</details>

- **Отступы.** `margin = [10]` задаёт одинаковые внешние отступы со всех сторон. Для отступов внутри панелей есть `padding` в секции `[panel]`.
- **Quake.** Размеры задаются в долях экрана. При ширине `1.0` и высоте `0.4` окно занимает всю ширину и 40 % высоты. Значение `40` ограничивается единицей и даёт полную высоту.
- **Шрифты.** Если установлен JetBrains Mono, можно раскомментировать `family`. Строка `features = ["-calt", "-liga"]` отключает контекстные замены и стандартные лигатуры. В 0.6.0 параметр `cursor-shaping-break = false` в `[fonts]` сохраняет лигатуру и под курсором.
- **Курсор.** Вместо `"block"` можно выбрать `"beam"` или `"underline"`. В 0.6.0 удали строку `blinking = false`, если хочешь разрешить приложениям управлять миганием.

### Дополнение для 0.6.0

Вставь эти строки **перед первой секцией `[window]`**. В конце файла они попадут в `[bindings]` и не будут действовать как общие параметры.

<details open>
<summary>Рабочий каталог, сжатие истории и подтверждение вставки</summary>

```toml
working-dir = "inherit"
scrollback-compression = true
paste-protection = true
paste-bracketed-safe = false
```

</details>

`"inherit"` сохраняет текущий рабочий каталог при запуске оболочки. Чтобы всегда начинать с домашней директории, выбери `"home"`. Сжатие истории включено по умолчанию, его можно отключить через `scrollback-compression = false`.

**Зачем менять `paste-bracketed-safe`.** Приложения с поддержкой bracketed paste получают вставленный текст между специальными маркерами. По умолчанию Rio разрешает обычную многострочную вставку в этом режиме без вопроса. В примере `paste-bracketed-safe = false` включает подтверждение и для таких вставок. Защита `paste-protection` остаётся включённой.

## 🔔 Уведомления и копирование вывода

Rio узнаёт текущий каталог по последовательности **OSC 7**, а границы команды — по **OSC 133**. Метка `C` отмечает начало выполнения, `D` — завершение и код возврата. Поэтому вкладка может показывать правильный каталог, даже если уведомления о командах не работают.

- В **zsh** Rio автоматически подключает скрипт при `shell-integration = true`. **fish 4** отправляет метки самостоятельно.
- В **Bash** понадобится отдельно настроить отправку OSC 133. По **SSH** метки должна передавать удалённая оболочка. Подробности есть в [коде интеграции с оболочками](https://github.com/raphamorim/rio/blob/v0.6.0/frontends/rioterm/src/shell_integration/mod.rs).

### Как проверить на практике

1. **Уведомления с 0.5.32.** В zsh или fish 4 запусти `sleep 12` и переключись на другую вкладку. В примере `after = 10000` задаёт порог в миллисекундах. Когда команда закончится, Rio отправит уведомление, если исходная панель всё ещё не в фокусе. По умолчанию уведомления выключены.
2. **Копирование в 0.6.0.** В `[bindings]` раскомментируй строку с `CopyLastCommandOutput`. Выполни `echo rio-test` и нажми `Ctrl+Shift+Y`. Вставь результат в текстовый редактор. В буфере должен быть только `rio-test`. Действие работает на основном экране терминала. Для проверки выйди из полноэкранного редактора с альтернативным экраном.

## ⌨️ Горячие клавиши в Linux

### Стандартные сочетания

| Сочетание | Действие |
| :--- | :--- |
| `Ctrl+Shift+C` / `Ctrl+Shift+V` | Копировать / вставить |
| `Shift+Insert` | Вставить выделение |
| `Ctrl+Shift+T` / `Ctrl+Shift+N` | Новая вкладка / новое окно |
| `Ctrl+Tab` / `Ctrl+Shift+Tab` | Следующая / предыдущая вкладка |
| `Ctrl+Shift+R` / `Ctrl+Shift+D` | Разделить панель вправо / вниз |
| `Ctrl+Shift+Alt` + стрелка | Сдвинуть разделитель панелей |
| `Ctrl+Shift+W` | Закрыть текущую панель или вкладку, если панель одна |
| `Ctrl+=` / `Ctrl+-` / `Ctrl+0` | Увеличить, уменьшить или сбросить размер шрифта |
| `Ctrl+Shift+F` / `Ctrl+Shift+B` | Поиск вперёд / назад |
| `Ctrl+Shift+Space` | Переключить vi-режим |
| `Ctrl+Shift+P` / `Ctrl+Shift+,` | Палитра команд / конфиг |
| `Alt+Enter` | Полноэкранный режим |

В [стандартных привязках Linux](https://github.com/raphamorim/rio/blob/v0.6.0/frontends/rioterm/src/bindings/mod.rs#L1267-L1334) сочетания `Ctrl+Shift+[` и `Ctrl+Shift+]` встречаются и у вкладок, и у сплитов. В примере для панелей выделены отдельные клавиши. В macOS вкладки можно выбирать через `Cmd+1…9`. В Linux аналогичные сочетания с цифрами нужно назначать вручную.

### Сочетания из примера

| Сочетание | Действие |
| :--- | :--- |
| `Ctrl+Shift+←` / `Ctrl+Shift+→` | Предыдущая / следующая панель |
| `Ctrl+Shift+F12` | Показать или скрыть окно Quake |
| `Ctrl+Shift+Y` | Скопировать вывод команды после включения привязки в 0.6.0 |

В X11 Rio может зарегистрировать глобальную клавишу Quake. В нативной сессии Wayland вызов из другого приложения зависит от настроек композитора.

## ⚖️ Сравнение терминалов

| Терминал | Организация работы | Настройка и управление | Когда пригодится |
| :--- | :--- | :--- | :--- |
| **Rio** | Вкладки, сплиты, окно Quake | TOML, сочетания клавиш | Нативный Vulkan в Linux, изображения и работа с выводом через OSC 133 |
| [Alacritty](Alacritty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20OpenGL%20%28%D0%BC%D0%B8%D0%BD%D0%B8%D0%BC%D0%B0%D0%BB%D0%B8%D0%B7%D0%BC%29.md) | Отдельные окна в Linux, панели через tmux или оконный менеджер | TOML с 0.13, IPC в Unix | Минималистичный OpenGL-терминал, поиск и копирование в vi-режиме |
| [kitty](kitty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20kittens%20%D0%B8%20%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%BE%D0%B9%20%28OpenGL%29.md) | Вкладки и раскладки панелей | `kitty.conf`, kittens, удалённое управление | Изображения в терминале и автоматизация раскладок |
| [Konsole](Konsole%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20KDE%20%28%D0%BF%D1%80%D0%BE%D1%84%D0%B8%D0%BB%D0%B8%2C%20split-view%2C%20Qt%29.md) | Вкладки и разделение окна | Графические профили, D-Bus, KPart | Интеграция с KDE и настройка профилей без правки файлов |
| [Horizon](Horizon%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%C2%AB%D0%B1%D0%B5%D1%81%D0%BA%D0%BE%D0%BD%D0%B5%D1%87%D0%BD%D1%8B%D0%B9%20%D1%85%D0%BE%D0%BB%D1%81%D1%82%C2%BB%20%D0%BD%D0%B0%20GPU%20%28Rust%29.md) | Свободное размещение панелей на холсте | Рабочие пространства и визуальные раскладки | Обзор множества терминалов и агентов на одной доске |
| [Rex](Rex%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20Superlogical.md) | Сессии, вкладки и панели на сервере | `rex` CLI, Lua, API | Возврат к работающим процессам с другого устройства. В Linux доступны сервер и CLI, графический клиент ещё в разработке |
| [Warp](Warp%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20%D0%B1%D0%BB%D0%BE%D0%BA%D0%B0%D0%BC%D0%B8%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%20%D0%B8%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%B0%D0%BC%D0%B8.md) | Вкладки, панели и блоки команд | Панель настроек, `settings.toml`, Workflows | Фильтрация готового вывода, повтор команд и работа с агентами |

Чтобы вернуться к работе после обрыва SSH, запускай [tmux](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md) или [GNU Screen](screen%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20GNU%20Screen%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BE%D0%B1%D0%BB%D0%B0%D1%81%D1%82%D0%B8%29.md) **на сервере**. Мультиплексор сохранит сессию, даже если закрыть окно Rio.

## 🔗 Ссылки

- [Сайт Rio](https://rioterm.com) · [Настройки](https://rioterm.com/docs/config) · [Журнал изменений](https://rioterm.com/changelog)
- [Репозиторий](https://github.com/raphamorim/rio) · [Релиз 0.6.0](https://github.com/raphamorim/rio/releases/tag/v0.6.0) · [Релиз 0.5.32](https://github.com/raphamorim/rio/releases/tag/v0.5.32)
- [Обзор ранней версии на ITshaman](https://itshaman.ru/news/software/rio-bystryi-terminal-s-podderzhkoi-webgpu-dlya-linux)

#Terminal #Rio #WebGPU #Vulkan #Rust #Linux
