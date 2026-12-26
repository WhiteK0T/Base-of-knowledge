---
создал заметку: 2026-06-16T14:10:00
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
---

# ⚡ Alacritty — GPU-терминал на OpenGL (минимализм)

**Alacritty** ([github.com/alacritty/alacritty](https://github.com/alacritty/alacritty)) — быстрый кроссплатформенный эмулятор терминала на **Rust** с **GPU-ускорением через OpenGL** (минимум — OpenGL ES 2.0). Философия — **«делать одно дело хорошо»**: это просто очень быстрый терминал с разумными дефолтами и гибким текстовым конфигом, без вкладок, сплитов и GUI-настроек. Двойная лицензия **Apache 2.0 / MIT**.

> [!info] Намеренный минимализм
> Вкладок и разделения окна **нет by design** — авторы считают, что это задача оконного менеджера или мультиплексора. Связка-классика: **Alacritty + [tmux](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md)** (или WM) даёт вкладки/сплиты, оставляя сам терминал тонким и быстрым. Нет и графического редактора настроек — только конфиг-файл.

## ✨ Что важно знать

- **GPU-рендеринг** (OpenGL) → высокая пропускная способность и плавность даже на потоке вывода.
- **Платформы:** Linux, BSD, macOS, Windows (на Windows нужен ConPTY — Win10 1809+).
- **Скроллбэк**, поиск, vi-режим, подсказки-хинты (hints) для URL/путей.
- **Горячая перезагрузка** конфига (`live_config_reload`).
- **Нет**: вкладок, сплитов, картинок (Sixel/Kitty), GUI-настроек — это сознательный выбор.

## 📦 Установка

Alacritty есть в штатных репозиториях основных дистрибутивов:

```bash
# Gentoo
emerge --ask x11-terms/alacritty

# Debian / Ubuntu
sudo apt install alacritty          # есть в universe; свежее — PPA aslatter/ppa

# Arch
sudo pacman -S alacritty
```

> [!danger] Не для роутера/Entware
> Это графическое X11/Wayland-приложение, требует GPU и дисплея. На ASUS RT-AX56U (Entware) **неприменимо** — ставится на десктоп, а к роутеру подключаешься по [SSH](../Network/SSH/SSH-%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md).

## ⚙️ Конфиг (`~/.config/alacritty/alacritty.toml`)

> [!warning] Формат TOML, а не YAML
> Со свежих версий (0.13+) Alacritty перешёл с `alacritty.yml` на **`alacritty.toml`**. Старые YAML-конфиги из интернета **не подойдут** — нужен TOML. Также `import` теперь живёт в таблице `[general]`.

Файл ищется по порядку: `$XDG_CONFIG_HOME/alacritty/alacritty.toml` → `$HOME/.config/alacritty/alacritty.toml` → `$HOME/.alacritty.toml` → `/etc/alacritty/alacritty.toml` (Windows: `%APPDATA%\alacritty\alacritty.toml`).

```toml
# ── Общее ──────────────────────────────────────────────
[general]
import = ["~/.config/alacritty/themes/dracula.toml"]   # модульные конфиги/темы
live_config_reload = true

# ── Окно ───────────────────────────────────────────────
[window]
padding = { x = 10, y = 10 }
opacity = 0.95
decorations = "Full"           # Full | None | Transparent | Buttonless
startup_mode = "Windowed"      # Windowed | Maximized | Fullscreen

# ── Прокрутка ──────────────────────────────────────────
[scrolling]
history = 10000                # строк в буфере (макс. 100000)
multiplier = 3

# ── Шрифт ──────────────────────────────────────────────
[font]
size = 12.0
normal = { family = "JetBrains Mono", style = "Regular" }
bold   = { style = "Bold" }    # family наследуется от normal

# ── Цвета (если не подключаешь тему через import) ──────
[colors.primary]
background = "#1e1e2e"
foreground = "#cdd6f4"

# ── Курсор ─────────────────────────────────────────────
[cursor]
style = { shape = "Block", blinking = "Off" }   # Block | Underline | Beam

# ── Оболочка ───────────────────────────────────────────
[terminal]
shell = { program = "/bin/bash", args = ["--login"] }

# ── Клавиши ────────────────────────────────────────────
[keyboard]
bindings = [
  { key = "V", mods = "Control|Shift", action = "Paste" },
  { key = "C", mods = "Control|Shift", action = "Copy"  },
  { key = "Equals", mods = "Control",  action = "IncreaseFontSize" },
  { key = "Minus",  mods = "Control",  action = "DecreaseFontSize" },
]
```

> [!tip] Темы через import
> Держи цветовые схемы отдельными `.toml` и подключай через `[general].import` — удобно переключать. Готовые темы есть в репозитории [alacritty/alacritty-theme](https://github.com/alacritty/alacritty-theme). Поскольку `live_config_reload = true`, правки применяются без перезапуска.

## ⌨️ Горячие клавиши по умолчанию

Вкладок/сплитов нет by design — клавиши только для текста/поиска/шрифта (Linux/Windows):

| Сочетание | Действие |
| :--- | :--- |
| `Ctrl+Shift+C` / `V` | копировать / вставить |
| `Ctrl+Shift+F` / `B` | поиск вперёд / назад |
| `Ctrl+Shift+Space` | переключить vi-режим |
| `Ctrl+=` / `Ctrl+-` / `Ctrl+0` | шрифт +/−/сброс |
| `Shift+PageUp` / `PageDown` | прокрутка на страницу |
| `Shift+Home` / `End` | в начало / конец буфера |
| `Ctrl+L` | очистить экран |

## ⚖️ Сравнение терминалов

| | [Rio](Rio%20%E2%80%94%20%D0%B1%D1%8B%D1%81%D1%82%D1%80%D1%8B%D0%B9%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20WebGPU%20%28Rust%29.md) | Alacritty | [kitty](kitty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20kittens%20%D0%B8%20%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%BE%D0%B9%20%28OpenGL%29.md) | [Konsole](Konsole%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20KDE%20%28%D0%BF%D1%80%D0%BE%D1%84%D0%B8%D0%BB%D0%B8%2C%20split-view%2C%20Qt%29.md) |
| :--- | :--- | :--- | :--- | :--- |
| Рендер | Vulkan (Linux), Metal (macOS), wgpu (Windows) | **OpenGL** | OpenGL | Qt (CPU) |
| Вкладки/сплиты | да | **нет** (tmux/WM) | да | да |
| Картинки | Kitty/iTerm2/Sixel | нет | свой протокол + Sixel | нет |
| Настройка | TOML-конфиг | TOML-конфиг | конфиг | GUI/профили |
| Скриптинг/расширения | — | — | kittens + remote | D-Bus / KPart |
| Windows | нативно | нативно | только WSL | нет |
| Язык / лицензия | Rust / MIT | Rust / Apache-MIT | Python+C+Go / GPL-3 | C++/Qt / GPL-2 |
| Вес | средний | **лёгкий** | средний | тяжелее |

## 💡 Когда выбирать

- Нужен **максимально быстрый и стабильный** терминал, а вкладки/сплиты ты и так держишь на [tmux](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md) или WM.
- Ценишь минимализм и предсказуемость, не нужен «комбайн».
- Если хочется вкладок/сплитов/картинок **внутри** терминала — смотри [Rio](Rio%20%E2%80%94%20%D0%B1%D1%8B%D1%81%D1%82%D1%80%D1%8B%D0%B9%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20WebGPU%20%28Rust%29.md).

## 🔗 Ссылки

- Репозиторий: [github.com/alacritty/alacritty](https://github.com/alacritty/alacritty) · сайт: [alacritty.org](https://alacritty.org) · темы: [alacritty/alacritty-theme](https://github.com/alacritty/alacritty-theme)
- Обзор: [habr.com/ru/articles/746730](https://habr.com/ru/articles/746730/)
- Связанные: [Rio — GPU-терминал на Rust](Rio%20%E2%80%94%20%D0%B1%D1%8B%D1%81%D1%82%D1%80%D1%8B%D0%B9%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D0%BD%D0%B0%20WebGPU%20%28Rust%29.md) · [kitty — kittens и графика](kitty%20%E2%80%94%20GPU-%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20%D1%81%20kittens%20%D0%B8%20%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%BE%D0%B9%20%28OpenGL%29.md) · [Konsole — терминал KDE](Konsole%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%20KDE%20%28%D0%BF%D1%80%D0%BE%D1%84%D0%B8%D0%BB%D0%B8%2C%20split-view%2C%20Qt%29.md) · [tmux — мультиплексор](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md) · [SSH — базовое руководство](../Network/SSH/SSH-%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md)

#Terminal #Alacritty #OpenGL #Rust #Linux
