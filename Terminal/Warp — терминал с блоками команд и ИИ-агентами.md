---
создал заметку: 2026-12-27T03:07:36
author: WhiteK0T
tags:
  - Terminal
  - Warp
  - Rust
  - Linux
  - SSH
  - AI
Источник:
  - https://www.warp.dev/
  - https://github.com/warpdotdev/warp
  - https://docs.warp.dev/getting-started/quickstart/installation-and-setup/
  - https://docs.warp.dev/terminal/blocks/
  - https://docs.warp.dev/terminal/settings/
  - https://docs.warp.dev/support-and-community/privacy-and-security/privacy/
---

# ⚡ Warp — терминал с блоками команд и ИИ-агентами

**[Warp](https://www.warp.dev/)** — графический терминал на Rust для Linux, macOS и Windows. В поддерживаемой оболочке Warp объединяет команду и её вывод в **блок**. Можно отфильтровать строки уже завершившейся сборки, скопировать только результат или вернуть команду в редактор и поправить аргументы.

В [исходниках клиента](https://github.com/warpdotdev/warp#licensing) для библиотек интерфейса `warpui` и `warpui_core` указана лицензия MIT, для остального кода репозитория — AGPL v3. Облачные функции Warp требуют подключения к сервису.

> [!info] Можно ли пользоваться без регистрации
> При первом запуске официальной сборки нужен интернет для начальной настройки. Вход в аккаунт можно пропустить. После этого [основные функции терминала работают офлайн](https://docs.warp.dev/support-and-community/troubleshooting-and-support/using-warp-offline/). Для облачных агентов и синхронизации Warp Drive потребуется сеть.

## 🧱 Как работать с блоками

Допустим, сборка завершилась с ошибкой и оставила несколько тысяч строк. Чтобы разобраться в них, можно обойтись без повторного запуска.

1. Выбери блок сборки мышью или перейди к нему через `Ctrl+↑` и `Ctrl+↓`.
2. Нажми значок фильтра в правом верхнем углу блока. Введи `error`, а в поле контекста укажи `2`, чтобы видеть соседние строки. Для поиска по нескольким шаблонам включи режим регулярных выражений.
3. Для часто нужного результата поставь закладку через `Ctrl+Shift+B`. К закладкам можно возвращаться через `Alt+↑` и `Alt+↓`.
4. Чтобы изменить аргументы и запустить команду ещё раз, нажми `Ctrl+Shift+I`. Команда вернётся в редактор ввода.

[Фильтр блока](https://docs.warp.dev/terminal/blocks/block-filtering/) меняет отображение уже полученного вывода. Если результат нужно передать следующей программе, используй обычный конвейер оболочки.

### Горячие клавиши в Linux

| Сочетание | Действие |
| :--- | :--- |
| `Ctrl+,` | Открыть настройки |
| `Ctrl+Shift+P` | Открыть палитру команд |
| `Ctrl+Shift+T` | Создать вкладку |
| `Ctrl+Shift+D` / `Ctrl+Shift+E` | Разделить панель вправо / вниз |
| `Ctrl+Alt` + стрелка | Переместить фокус между панелями |
| `Ctrl+Shift+W` | Закрыть активную панель |
| `Ctrl+Shift+F` | Поиск |
| `Ctrl+Shift+Alt+C` | Скопировать вывод выбранного блока |
| `Ctrl+Shift+I` | Вернуть выбранную команду в строку ввода |
| `Ctrl+Shift+B` | Добавить закладку на выбранный блок |

В разделе **Settings → Keyboard shortcuts** действия можно найти по названию и переназначить. При обычном выделении текста работают `Ctrl+Shift+C` и `Ctrl+Shift+V`. Для отдельного копирования команды или вывода удобно контекстное меню блока. См. [список привязок](https://docs.warp.dev/getting-started/keyboard-shortcuts/) и [управление панелями](https://docs.warp.dev/terminal/windows/split-panes/).

## 📦 Установка

На 27.12.2026 в [официальном APT-репозитории Warp для amd64](https://releases.warp.dev/linux/deb/dists/stable/main/binary-amd64/Packages) версия пакета `warp-terminal` — `0.2026.12.16.08.18.stable.00`. Пакет `oz-stable` предназначен для командной строки облачных агентов. Для графического терминала выбирай **Warp Terminal**.

Для Linux нужны архитектура x86-64 или ARM64, glibc 2.31+ и поддержка OpenGL ES 3.0+ либо Vulkan. Выбери нужную архитектуру на [странице загрузки](https://www.warp.dev/download). В командах ниже подставь фактическое имя скачанного файла.

| Система | Как установить |
| :--- | :--- |
| Debian / Ubuntu | Скачай `.deb` и выполни `sudo apt install ./warp-terminal.deb`. Пакет подключит репозиторий Warp и ключ для обновлений |
| Arch Linux | Установи официальный файл разработчика через `sudo pacman -U ./warp-terminal.pkg.tar.zst`. Есть также сторонний пакет [warp-terminal-bin в AUR](https://aur.archlinux.org/packages/warp-terminal-bin) |
| Gentoo с glibc | Скачай [AppImage x86-64](https://app.warp.dev/download?package=appimage) или [AppImage ARM64](https://app.warp.dev/download?package=appimage_arm64). Для файла `Warp.AppImage` выполни `chmod +x Warp.AppImage`, затем `./Warp.AppImage` |
| macOS / Windows | Используй установщик под свою архитектуру со [страницы загрузки](https://www.warp.dev/download) |

В Linux после установки пакета запускай `warp-terminal` или выбери Warp в меню рабочего стола. Для роутера с Entware достаточно обычного [SSH](../Network/SSH/SSH-%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md) с компьютера, на котором работает Warp.

### Выбор оболочки

На Linux и macOS [поддерживаются](https://docs.warp.dev/getting-started/supported-shells/) Bash, Zsh, fish и PowerShell (`pwsh`). Если оболочка входа не поддерживается, Warp по очереди ищет `zsh`, `bash` и `fish`. В **Settings → Features → Session → Startup shell for new sessions** можно задать оболочку для новых сеансов.

## ⚙️ Настройки и конфиденциальность

Открой **Settings → Open settings file**. В стабильной сборке Linux настройки лежат в `~/.config/warp-terminal/settings.toml`, в macOS — в `~/.warp/settings.toml`, в Windows — в `%LOCALAPPDATA%\warp\Warp\config\settings.toml`. Изменения в файле и в графической панели синхронизируются. При сохранении файла Warp перечитывает его.

Пример для работы с локальной оболочкой увеличивает шрифт, отключает встроенные функции ИИ, синхронизацию личных диалогов и отправку аналитики. Также он включает маскирование распознанных секретов звёздочками и отключает установку SSH-расширения. В существующем файле измени значения в соответствующих секциях, чтобы избежать повторных заголовков TOML.

<details open>
<summary>settings.toml для стабильной сборки от 16 декабря 2026 года</summary>

```toml
[appearance.text]
font_size = 14.0
line_height_ratio = 1.2

[agents]
cloud_conversation_storage_enabled = false

[agents.warp_agent]
is_any_ai_enabled = false

[privacy]
telemetry_enabled = false
crash_reporting_enabled = false

[privacy.secret_redaction]
enabled = true
hide_secrets_in_block_list = true
secret_display_mode_setting = "asterisks"

[warpify.ssh]
ssh_extension_install_mode = "never_install"
```

</details>

| Где проверить | На что влияет |
| :--- | :--- |
| **Settings → Agents → Warp Agent** | Встроенные функции ИИ в клиенте. Запущенные из оболочки сторонние CLI используют собственные настройки |
| **Settings → Privacy → Help improve Warp** | Продуктовая аналитика и сбор разрешённых данных для улучшения сервиса |
| **Send crash reports** | Отправка отчётов о сбоях |
| **Store AI conversations in the cloud** | Синхронизация личных диалогов терминала. Для облачных запусков агентов действуют отдельные правила хранения |
| **Settings → Warpify → Never install** | Подключение без установки дополнительного сервера Warp по SSH |

> [!warning] Перед публикацией блока
> Проверь текст команды, вывод и контекст вручную. Маскирование может пропустить токены, адреса и другие чувствительные значения. Отключение аналитики не очищает уже сохранённые данные. Подробности есть в [правилах обработки данных](https://docs.warp.dev/support-and-community/privacy-and-security/privacy/) и [описании Secret Redaction](https://docs.warp.dev/support-and-community/privacy-and-security/secret-redaction/).

## 🤖 Warp Drive и агенты

- **[Warp Drive](https://docs.warp.dev/knowledge-and-collaboration/warp-drive/)** хранит повторяемые команды с параметрами (Workflows), инструкции с исполняемыми примерами (Notebooks), промпты и переменные окружения. Например, в Workflow можно оставить имя сервиса параметром и каждый раз подставлять нужное значение.
- **Warp Agent** может работать с контекстом проекта и выбранным [блоком вывода](https://docs.warp.dev/agents/local-agents/agent-context/blocks-as-context/). Перед передачей лога проверь, какие строки попадут в запрос.
- **[Claude Code](../AI/Agents/Claude/Claude%20Code%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md) и [Codex CLI](../AI/Agents/Codex/Codex%20CLI%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md)** запускаются как отдельные программы из оболочки. Для них можно использовать разные панели. У каждого инструмента свои учётные данные и разрешения.

## 🔌 SSH и восстановление окон

При подключении по SSH Warp может предложить установить [расширение](https://docs.warp.dev/terminal/warpify/ssh/) в `~/.warp/remote-server` на удалённой машине. Оно работает от твоего пользователя и даёт доступ к дереву файлов, редактору и Git. Для обычного подключения выбери **Continue without installing**. Режим `never_install` в примере выше сохраняет этот выбор для следующих подключений.

Для расширения нужны клиент Warp на Linux или macOS, удалённый Linux с glibc 2.31+ либо macOS, Bash или Zsh и возможность скачать компонент по HTTPS. Клиент Windows пока не поддерживает это расширение.

[Session Restoration](https://docs.warp.dev/terminal/sessions/session-restoration/) возвращает окна, вкладки, панели и часть недавнего вывода. В Linux данные хранятся в `$XDG_STATE_HOME/warp-terminal/warp.sqlite`, обычно в `~/.local/state/warp-terminal/warp.sqlite`. Отключение **Restore windows, tabs, and panes on startup** останавливает запись нового вывода, но существующая база остаётся на диске.

Если сборка должна продолжиться после обрыва SSH, запускай её на сервере внутри [tmux](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md), [GNU Screen](screen%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20GNU%20Screen%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BE%D0%B1%D0%BB%D0%B0%D1%81%D1%82%D0%B8%29.md) или сессии [Rex](Rex%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20Superlogical.md). Восстановление окна Warp само по себе не сохраняет удалённый процесс.

## ⚖️ Сравнение терминалов

Для работы с результатом отдельной команды удобны блоки Warp. Если нужно открыть с другого устройства ту же работающую оболочку, пригодится серверная сессия Rex.

| Терминал | Организация работы | Настройка и управление | Когда пригодится |
| :--- | :--- | :--- | :--- |
| [Rio](Rio%20%E2%80%94%20%D0%B1%D1%8B%D1%81%D1%82%D1%80%D1%8B%D0%B9%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20WebGPU%20%28Rust%29.md) | Вкладки, сплиты, окно Quake | TOML, сочетания клавиш | Нативный Vulkan в Linux, изображения и работа с выводом через OSC 133 |
| [Alacritty](Alacritty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20OpenGL%20%28%D0%BC%D0%B8%D0%BD%D0%B8%D0%BC%D0%B0%D0%BB%D0%B8%D0%B7%D0%BC%29.md) | Отдельные окна в Linux, панели через tmux или оконный менеджер | TOML с 0.13, IPC в Unix | Минималистичный OpenGL-терминал, поиск и копирование в vi-режиме |
| [kitty](kitty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20kittens%20%D0%B8%20%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%BE%D0%B9%20%28OpenGL%29.md) | Вкладки и раскладки панелей | `kitty.conf`, kittens, удалённое управление | Изображения в терминале и автоматизация раскладок |
| [Konsole](Konsole%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20KDE%20%28%D0%BF%D1%80%D0%BE%D1%84%D0%B8%D0%BB%D0%B8%2C%20split-view%2C%20Qt%29.md) | Вкладки и разделение окна | Графические профили, D-Bus, KPart | Интеграция с KDE и настройка профилей без правки файлов |
| [Horizon](Horizon%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%C2%AB%D0%B1%D0%B5%D1%81%D0%BA%D0%BE%D0%BD%D0%B5%D1%87%D0%BD%D1%8B%D0%B9%20%D1%85%D0%BE%D0%BB%D1%81%D1%82%C2%BB%20%D0%BD%D0%B0%20GPU%20%28Rust%29.md) | Свободное размещение панелей на холсте | Рабочие пространства и визуальные раскладки | Обзор множества терминалов и агентов на одной доске |
| [Rex](Rex%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20Superlogical.md) | Сессии, вкладки и панели на сервере | `rex` CLI, Lua, API | Возврат к работающим процессам с другого устройства. В Linux доступны сервер и CLI, графический клиент ещё в разработке |
| **Warp** | Вкладки, панели и блоки команд | Панель настроек, `settings.toml`, Workflows | Фильтрация готового вывода, повтор команд и работа с агентами |

## 🔗 Ссылки

- [Сайт Warp](https://www.warp.dev/) · [Исходники клиента](https://github.com/warpdotdev/warp) · [Установка](https://docs.warp.dev/getting-started/quickstart/installation-and-setup/)
- [Блоки](https://docs.warp.dev/terminal/blocks/) · [Файл настроек](https://docs.warp.dev/terminal/settings/) · [Справочник параметров](https://docs.warp.dev/terminal/settings/all-settings/) · [Конфиденциальность](https://docs.warp.dev/support-and-community/privacy-and-security/privacy/)

#Terminal #Warp #Rust #Linux #SSH #AI
