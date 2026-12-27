---
создал заметку: 2026-06-19T19:25:00
обновлено: 2026-12-27
author: WhiteK0T
tags:
  - Terminal
  - Horizon
  - GPU
  - Rust
  - Мультиплексор
  - Linux
Источник:
  - https://t.me/open_source_friend/5669
  - https://github.com/peters/horizon
  - https://github.com/peters/horizon/releases/tag/v0.2.7
  - https://github.com/peters/horizon/blob/v0.2.7/README.md
---

# 🪟 Horizon — терминальный «бесконечный холст» на GPU (Rust)

**[Horizon](https://github.com/peters/horizon)** — графический терминал, где панели размещаются на общем двумерном холсте. Для каждого проекта можно создать рабочую область, открыть рядом оболочку, изменения Git и панель агента. Уменьши масштаб, чтобы видеть сразу несколько проектов, или разверни одну панель на весь экран.

Horizon написан на Rust и распространяется под MIT. Интерфейс построен на `egui` и `eframe`, отрисовка идёт через `wgpu`. За эмуляцию терминала отвечает `alacritty_terminal` из проекта [Alacritty](Alacritty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20OpenGL%20%28%D0%BC%D0%B8%D0%BD%D0%B8%D0%BC%D0%B0%D0%BB%D0%B8%D0%B7%D0%BC%29.md).

> [!info] Стабильная версия и ветка разработки
> На 27.12.2026 последний опубликованный релиз — **[v0.2.7 от 2 августа 2026 года](https://github.com/peters/horizon/releases/tag/v0.2.7)**. Ниже описана эта версия. В [README ветки main](https://github.com/peters/horizon#get-horizon) уже показаны синхронизация между устройствами, браузерные панели, список машин и трансляция экрана. В готовой сборке 0.2.7 этих функций нет.

## ✨ Возможности

- **Бесконечный холст.** Панели можно перемещать, менять их размер, группировать в рабочие области и открывать в отдельных окнах. Кнопки `Rows`, `Cols` и `Grid` раскладывают панели по строкам, столбцам или сетке.
- **Миникарта и Quick Nav.** В 0.2.7 щелчок по рабочей области на миникарте переводит туда фокус, двойной щелчок подбирает масштаб.
- **Git и Markdown.** Панель Git Changes показывает изменённые файлы и различия в коде. В редакторе Markdown можно держать исходник и предпросмотр рядом.
- **Удалённые хосты.** Панель Remote Hosts находит хосты из конфигурации [SSH](../Network/SSH/SSH-%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md) и Tailscale. Для отключённой SSH-панели предусмотрено повторное подключение.
- **ИИ-агенты.** Есть панели для [Claude Code](../AI/Agents/Claude/Claude%20Code%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md), [Codex CLI](../AI/Agents/Codex/Codex%20CLI%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md), OpenCode, Gemini CLI, KiloCode и Pi. Соответствующий CLI нужно установить и настроить отдельно. Возврат к прежнему диалогу зависит от возможностей агента.
- **Голосовой ввод.** В 0.2.7 локальная диктовка доступна при сборке из исходников с возможностью `speech`. Для неё потребуются модель и микрофон.

## 📦 Установка

На [странице релиза](https://github.com/peters/horizon/releases/tag/v0.2.7) опубликованы архивы и установщики для Linux x86-64, macOS Intel и Apple Silicon, а также Windows x64. Для Windows важно различать готовый выпуск и дальнейшую разработку. В [текущем списке поддерживаемых платформ](https://github.com/peters/horizon/blob/main/docs/platform-support.md) остались Linux и macOS.

### Готовая сборка для Linux x86-64

1. Проверь архитектуру через `uname -m` и версию glibc через `getconf GNU_LIBC_VERSION`. Для файла из релиза 0.2.7 нужна **glibc 2.39 или новее**.
2. Скачай в пустой каталог [horizon-linux-x64.tar.gz](https://github.com/peters/horizon/releases/download/v0.2.7/horizon-linux-x64.tar.gz) и [SHA256SUMS.txt](https://github.com/peters/horizon/releases/download/v0.2.7/SHA256SUMS.txt).
3. Выполни `sha256sum -c SHA256SUMS.txt --ignore-missing`. Убедись, что проверка прошла именно для `horizon-linux-x64.tar.gz`.
4. Распакуй архив командой `tar -xzf horizon-linux-x64.tar.gz`. Внутри лежит исполняемый файл `horizon`. Для пробного запуска достаточно `./horizon`.
5. Для установки в домашний каталог используй `install -Dm755 horizon ~/.local/bin/horizon`. Если `~/.local/bin` входит в `PATH`, дальше запускай `horizon`.

| Система | Какой вариант выбрать |
| :--- | :--- |
| Gentoo | На amd64 с подходящей glibc используй архив. Для сборки из исходников выбери тег `v0.2.7` и проверь зависимости ниже |
| Debian / Ubuntu | Если glibc подходит, используй архив. Для Snap в [манифесте 0.2.7](https://github.com/peters/horizon/blob/v0.2.7/snap/snapcraft.yaml) указаны имя `horizon-ui` и режим `classic`. Перед установкой проверь публикацию и версию через `snap info horizon-ui` |
| Arch Linux | Доступны архив и сторонний пакет [horizon-terminal-bin в AUR](https://aur.archlinux.org/packages/horizon-terminal-bin). На дату проверки в AUR была версия 0.2.6-1 |
| macOS / Linux x64 с Homebrew | `brew install peters/horizon/horizon` из [репозитория автора](https://github.com/peters/homebrew-horizon/blob/main/Formula/horizon.rb) |
| Роутеры с Entware | Открой SSH-панель на рабочей станции и подключись к роутеру из неё |

Для сборки **0.2.7** нужен Git LFS для ресурсов. В [Cargo.toml релиза](https://github.com/peters/horizon/blob/v0.2.7/Cargo.toml) указан минимум Rust 1.88. Склонируй репозиторий командой `git clone --branch v0.2.7 https://github.com/peters/horizon.git`. В каталоге `horizon` выполни `git lfs pull` и `cargo run --release --locked`. У ветки `main` свои [зависимости сборки](https://github.com/peters/horizon/blob/main/AGENTS.md#prerequisites).

> [!warning] Что создаётся при первом запуске
> Версия 0.2.7 автоматически [синхронизирует файлы интеграции с агентами](https://github.com/peters/horizon/blob/v0.2.7/crates/horizon-ui/src/plugin_install.rs). Помимо `~/.horizon/`, проверь `~/.codex/skills/horizon-notify/`, `~/.agents/skills/horizon-notify/` и `~/.kilocode/skills/horizon-notify/`. Если в них уже есть собственный `SKILL.md` с таким именем, сохрани копию до запуска. Содержимое отличающегося файла может быть заменено.

## 🚀 Первое рабочее пространство

1. Удерживая `Ctrl`, дважды щёлкни по свободному месту холста. Появится рабочая область.
2. Дважды щёлкни с `Ctrl` уже внутри неё, чтобы добавить терминал. Повтори для второй панели и выбери `Cols` в заголовке области.
3. Открой одну панель на весь экран через `F11`. Нажми `Esc`, чтобы вернуться к холсту.
4. Перемещай холст средней кнопкой мыши, меняй масштаб через `Ctrl` и колесо. Если потерял панели за пределами экрана, нажми `Ctrl+Shift+9`.

## ⚙️ Конфиг и запуск сессии

Основной файл — `~/.horizon/config.yaml`. Встроенный редактор открывается через `Ctrl+Shift+,`. Чтобы попробовать отдельную раскладку, сохрани пример как `demo.yaml`, замени `~/projects/demo` на существующий Git-репозиторий и выполни `horizon --config demo.yaml --new-session`.

<details open>
<summary>demo.yaml — две рабочие области, две оболочки и Git Changes</summary>

```yaml
version: 8

appearance:
  theme: dark

workspaces:
  - name: Project
    cwd: "~/projects/demo"
    terminals:
      - name: Shell
        kind: shell
      - name: Changes
        kind: git_changes
  - name: Logs
    cwd: "/tmp"
    terminals:
      - name: Inspect
        kind: shell

shortcuts:
  new_terminal: Ctrl+Shift+N
  fit_active_workspace: Ctrl+Shift+9
  toggle_minimap: Ctrl+Shift+M
```

</details>

В области **Project** появятся оболочка и список изменений Git. В **Logs** откроется отдельная оболочка в `/tmp`. Для каждого элемента `terminals` укажи `name`.

> [!tip] Если появился пустой холст
> В примере README релиза указан ключ `panels`. В [структуре WorkspaceConfig версии 0.2.7](https://github.com/peters/horizon/blob/v0.2.7/crates/horizon-core/src/config.rs) список называется **`terminals`**. С ключом `panels` программа может принять файл без ошибки и открыть пустой холст. После исправления проверь шаблон через `--new-session`.

| Параметр запуска | Результат |
| :--- | :--- |
| `--config demo.yaml` | Использовать выбранный файл настроек |
| `--new-session` | Создать новую сохраняемую сессию из шаблона рабочих областей |
| `--blank` | Начать с пустого холста |
| `--ephemeral` | Открыть временную сессию без сохранения её раскладки. Синхронизация файлов интеграции при запуске остаётся активной |

## ⌨️ Горячие клавиши в Linux

| Сочетание | Действие |
| :--- | :--- |
| `Ctrl+Shift+N` | Добавить панель терминала |
| `Ctrl+Shift+K` / `Ctrl+Shift+J` | Перейти к рабочей области / выбрать сессию |
| `Ctrl+Shift+W` / `Ctrl+Shift+9` | Перейти к активной области с текущим масштабом / вписать её в окно |
| `Ctrl+Shift+M` / `Ctrl+Shift+B` | Показать или скрыть миникарту / боковую панель |
| `Ctrl+Shift+H` / `Ctrl+Shift+R` | Открыть список хостов / переподключить отключённую SSH-панель |
| `Ctrl+Shift+F` | Поиск в терминале |
| `Ctrl+Shift+C` / `Ctrl+Shift+V` | Скопировать выделение / вставить |
| `Ctrl+0` / `Ctrl++` / `Ctrl+-` | Вернуть масштаб холста к 100 % / увеличить / уменьшить |
| `F11` / `Esc` | Развернуть панель / выйти из этого режима |
| `Ctrl+Shift+F11` | Переключить полноэкранный режим всего окна |

## 💾 Что сохраняется после закрытия

Список сессий хранится в `~/.horizon/sessions/index.yaml`. В каталоге каждой сессии лежат `meta.yaml` и `runtime.yaml` с состоянием холста. Каталог `transcripts/` может содержать вывод терминалов. Учитывай это при переносе настроек на другую машину.

При открытии сохранённой сессии Horizon восстанавливает рабочие области, расположение панелей и записанный вывод. В Linux с версии 0.2.7 также восстанавливается рабочий каталог оболочки. Для задания, которое должно продолжаться после разрыва SSH, запусти [tmux](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md) или [GNU Screen](screen%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20GNU%20Screen%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BE%D0%B1%D0%BB%D0%B0%D1%81%D1%82%D0%B8%29.md) на удалённом хосте. Если сессию нужно открывать с разных устройств, посмотри [Rex](Rex%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20Superlogical.md).

## ⚖️ Сравнение терминалов

| Терминал | Организация работы | Настройка и управление | Когда пригодится |
| :--- | :--- | :--- | :--- |
| [Rio](Rio%20%E2%80%94%20%D0%B1%D1%8B%D1%81%D1%82%D1%80%D1%8B%D0%B9%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20WebGPU%20%28Rust%29.md) | Вкладки, сплиты, окно Quake | TOML, сочетания клавиш | Нативный Vulkan в Linux, изображения и работа с выводом через OSC 133 |
| [Alacritty](Alacritty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20OpenGL%20%28%D0%BC%D0%B8%D0%BD%D0%B8%D0%BC%D0%B0%D0%BB%D0%B8%D0%B7%D0%BC%29.md) | Отдельные окна в Linux, панели через tmux или оконный менеджер | TOML с 0.13, IPC в Unix | Минималистичный OpenGL-терминал, поиск и копирование в vi-режиме |
| [kitty](kitty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20kittens%20%D0%B8%20%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%BE%D0%B9%20%28OpenGL%29.md) | Вкладки и раскладки панелей | `kitty.conf`, kittens, удалённое управление | Изображения в терминале и автоматизация раскладок |
| [Konsole](Konsole%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20KDE%20%28%D0%BF%D1%80%D0%BE%D1%84%D0%B8%D0%BB%D0%B8%2C%20split-view%2C%20Qt%29.md) | Вкладки и разделение окна | Графические профили, D-Bus, KPart | Интеграция с KDE и настройка профилей без правки файлов |
| **Horizon** | Свободное размещение панелей на холсте | Рабочие пространства и визуальные раскладки | Обзор множества терминалов и агентов на одной доске |
| [Rex](Rex%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20Superlogical.md) | Сессии, вкладки и панели на сервере | `rex` CLI, Lua, API | Возврат к работающим процессам с другого устройства. В Linux доступны сервер и CLI, графический клиент ещё в разработке |
| [Warp](Warp%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20%D0%B1%D0%BB%D0%BE%D0%BA%D0%B0%D0%BC%D0%B8%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%20%D0%B8%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%B0%D0%BC%D0%B8.md) | Вкладки, панели и блоки команд | Панель настроек, `settings.toml`, Workflows | Фильтрация готового вывода, повтор команд и работа с агентами |

## 🔗 Ссылки

- [Репозиторий](https://github.com/peters/horizon) · [Релиз 0.2.7](https://github.com/peters/horizon/releases/tag/v0.2.7) · [README версии 0.2.7](https://github.com/peters/horizon/blob/v0.2.7/README.md)
- [Параметры запуска](https://github.com/peters/horizon/blob/v0.2.7/crates/horizon-ui/src/main.rs) · [Горячие клавиши](https://github.com/peters/horizon/blob/v0.2.7/crates/horizon-core/src/shortcuts.rs) · [Файлы сессий](https://github.com/peters/horizon/blob/v0.2.7/crates/horizon-core/src/horizon_home.rs)
- Источник новости — [@open_source_friend](https://t.me/open_source_friend/5669)

#Terminal #Horizon #GPU #Rust #Мультиплексор #Linux
