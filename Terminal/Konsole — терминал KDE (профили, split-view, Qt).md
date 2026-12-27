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
---

# 🖥️ Konsole — терминал KDE (профили, split-view, Qt)

**Konsole** ([konsole.kde.org](https://konsole.kde.org)) — штатный эмулятор терминала **KDE**, часть KDE Applications, на **Qt / KDE Frameworks**. В отличие от GPU-терминалов ([Rio](Rio%20%E2%80%94%20%D0%B1%D1%8B%D1%81%D1%82%D1%80%D1%8B%D0%B9%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20WebGPU%20%28Rust%29.md), [Alacritty](Alacritty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20OpenGL%20%28%D0%BC%D0%B8%D0%BD%D0%B8%D0%BC%D0%B0%D0%BB%D0%B8%D0%B7%D0%BC%29.md), [kitty](kitty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20kittens%20%D0%B8%20%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%BE%D0%B9%20%28OpenGL%29.md)) делает ставку не на скорость рендера, а на **интеграцию с KDE и удобную настройку мышью**: профили, вкладки, разделение окна, D-Bus-скриптинг, встраивание в другие приложения KDE (терминал в Dolphin, Kate, Kdevelop — это Konsole как KPart).

> [!info] Не GPU-рендеринг — и это нормально
> Konsole рисует средствами Qt (CPU/обычная отрисовка), без OpenGL/WebGPU. Для повседневной работы это незаметно; гнаться за GPU-ускорением имеет смысл при экстремальном выводе (логи мегабайтами). Зато Konsole — самый «домашний» вариант на **KDE Plasma** и настраивается без правки конфигов руками.

## ✨ Возможности

- **Профили** — наборы настроек (шрифт, цвета, команда, поведение), переключаются на лету.
- **Вкладки и split-view** (разделение окна по горизонтали/вертикали).
- **Цветовые схемы**, прозрачность/размытие фона (на KWin), темы.
- **Закладки** каталогов/SSH, поиск по выводу, экспорт вывода.
- **D-Bus** — скриптование терминала из других программ (`qdbus org.kde.konsole ...`).
- **KPart** — встраивается как виджет-терминал в Dolphin/Kate/KDevelop.

## 📦 Установка

```bash
# Gentoo
emerge --ask kde-apps/konsole

# Debian / Ubuntu
sudo apt install konsole

# Arch
sudo pacman -S konsole
```

> [!note] Тянет зависимости KDE
> Вне KDE Plasma Konsole притащит часть KDE Frameworks/Qt. На GNOME/других DE работать будет, но «весит» больше, чем тонкий [Alacritty](Alacritty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20OpenGL%20%28%D0%BC%D0%B8%D0%BD%D0%B8%D0%BC%D0%B0%D0%BB%D0%B8%D0%B7%D0%BC%29.md). На Plasma всё это и так уже стоит.

> [!danger] Не для роутера/Entware
> Графическое Qt-приложение, нужен дисплей. На ASUS RT-AX56U (Entware) **неприменимо** — к роутеру по [SSH](../Network/SSH/SSH-%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md), долгие задачи в [tmux](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md).

## ⚙️ Настройка: GUI-профили (а не текстовый конфиг)

Главный путь — **меню**: «Настройки → Изменить текущий профиль» (шрифт, схема, прокрутка, поведение). Но всё это лежит и в файлах (INI), их можно править руками или переносить между машинами:

| Файл | Что хранит |
| :--- | :--- |
| `~/.config/konsolerc` | общие настройки приложения, профиль по умолчанию |
| `~/.local/share/konsole/<Имя>.profile` | профиль (шрифт, команда, прокрутка…) |
| `~/.local/share/konsole/<Имя>.colorscheme` | цветовая схема |

Пример профиля `~/.local/share/konsole/Coding.profile`:

```ini
[General]
Name=Coding
Command=/bin/bash
Parent=FALLBACK/

[Appearance]
ColorScheme=Breeze
Font=JetBrains Mono,12,-1,5,50,0,0,0,0,0

[Scrolling]
HistoryMode=2          ; 0=нет, 1=фиксированный, 2=безлимит
HistorySize=10000      ; для HistoryMode=1

[Cursor Options]
CursorShape=0          ; 0=Block, 1=IBeam, 2=Underline
BlinkingCursorEnabled=true

[Terminal Features]
BlinkingTextEnabled=true
```

Сделать профиль дефолтным — в `~/.config/konsolerc`:

```ini
[Desktop Entry]
DefaultProfile=Coding.profile
```

> [!tip] Строка Font — это формат Qt
> `Font=JetBrains Mono,12,...` — сериализованный `QFont`: семейство, размер, далее служебные поля. Проще выставить шрифт в GUI (профиль → «Внешний вид»), чем собирать строку вручную. Изменения профиля применяются сразу к новым сессиям.

## ⌨️ Горячие клавиши по умолчанию

| Сочетание | Действие |
| :--- | :--- |
| `Ctrl+Shift+C` / `V` | копировать / вставить |
| `Ctrl+Shift+T` | новая вкладка |
| `Ctrl+Shift+N` | новое окно |
| `Ctrl+Shift+W` | закрыть вкладку |
| `Ctrl+Shift+Q` | закрыть окно |
| `Shift+←` / `→` | предыдущая / следующая вкладка |
| `Ctrl+Alt+←` / `→` | переместить вкладку |
| `Ctrl+(` | сплит влево/вправо |
| `Ctrl+)` | сплит сверху/снизу |
| `Ctrl+Shift+[` / `]` | сжать / расширить панель |
| `Ctrl+Shift+H` | отсоединить панель (view) |
| `Ctrl+Shift+L` | отсоединить вкладку |
| `Ctrl+Shift+F` | поиск (`F3` / `Shift+F3` — далее / назад) |
| `Ctrl++` / `Ctrl+-` / `Ctrl+0` | шрифт +/−/сброс |
| `Ctrl+Shift+K` | очистить буфер и сбросить |
| `F11` | полноэкранный режим |

> [!note] Всё переназначается в GUI
> «Настройки → Комбинации клавиш» — полный редактор шорткатов Konsole; список выше — дефолты «из коробки».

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

## 💡 Когда выбирать

- Сидишь на **KDE Plasma** — Konsole самый родной, удобный и без бубна с конфигами.
- Нужна **настройка мышью**, профили под разные задачи, split-view и интеграция с Dolphin/Kate.
- Если важен **минимализм** — [Alacritty](Alacritty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20OpenGL%20%28%D0%BC%D0%B8%D0%BD%D0%B8%D0%BC%D0%B0%D0%BB%D0%B8%D0%B7%D0%BC%29.md); **картинки/kittens** — [kitty](kitty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20kittens%20%D0%B8%20%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%BE%D0%B9%20%28OpenGL%29.md); нативный **Vulkan** на Linux — [Rio](Rio%20%E2%80%94%20%D0%B1%D1%8B%D1%81%D1%82%D1%80%D1%8B%D0%B9%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20WebGPU%20%28Rust%29.md).

## 🔗 Ссылки

- Сайт: [konsole.kde.org](https://konsole.kde.org) · документация: [docs.kde.org → Konsole](https://docs.kde.org/?application=konsole)
- Связанные: [kitty](kitty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20kittens%20%D0%B8%20%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%BE%D0%B9%20%28OpenGL%29.md) · [Rio](Rio%20%E2%80%94%20%D0%B1%D1%8B%D1%81%D1%82%D1%80%D1%8B%D0%B9%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20WebGPU%20%28Rust%29.md) · [Alacritty](Alacritty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20OpenGL%20%28%D0%BC%D0%B8%D0%BD%D0%B8%D0%BC%D0%B0%D0%BB%D0%B8%D0%B7%D0%BC%29.md) · [tmux — мультиплексор](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md) · [SSH — базовое руководство](../Network/SSH/SSH-%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md)

#Terminal #Konsole #KDE #Qt #Linux
