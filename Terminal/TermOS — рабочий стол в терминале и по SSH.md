---
создал заметку: 2026-12-27T15:30:35
author: WhiteK0T
tags:
  - Terminal
  - TermOS
  - TUI
  - Rust
  - Linux
  - SSH
Источник:
  - https://t.me/bugnotfeature/29600
  - https://github.com/wolferd-wolf/termos
  - https://github.com/wolferd-wolf/termos/releases/tag/v0.4.7
  - https://github.com/wolferd-wolf/termos/tree/v0.4.7/src
---

# 🖥️ TermOS — рабочий стол в терминале и по SSH

**[TermOS](https://github.com/wolferd-wolf/termos)** — текстовая рабочая среда на Rust под лицензией Apache-2.0. В одном окне терминала можно разложить рядом оболочку и монитор ресурсов, на втором рабочем столе открыть Git, а на третьем — файлы и редактор. Всего столов четыре. Окна можно перетаскивать мышью, менять их размер и раскладывать плиткой.

Для работы по [SSH](../Network/SSH/SSH-%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md) установи и запусти `termos` на сервере. Тогда Git покажет удалённый репозиторий, а монитор — нагрузку на сервер. Достаточно обычного интерактивного SSH-подключения с псевдотерминалом. Графический сервер и проброс X11 не нужны.

## 🚀 Первый запуск в Linux

В [релизе 0.4.7](https://github.com/wolferd-wolf/termos/releases/tag/v0.4.7) от 13 декабря 2026 года выбери архив `termos-v0.4.7-linux-x86_64.tar.gz` или `termos-v0.4.7-linux-aarch64.tar.gz` по выводу `uname -m` на целевой машине. Скачай рядом одноимённый файл с суффиксом `.sha256`. Обе сборки используют glibc и требуют символы вплоть до `GLIBC_2.34`.

<details open>
<summary>Bash — проверить архив и запустить диагностику из временного каталога</summary>

```bash
(
  set -eu
  archive="termos-v0.4.7-linux-$(uname -m).tar.gz"
  sha256sum -c "$archive.sha256"
  dir=$(mktemp -d)
  tar -xzf "$archive" -C "$dir" termos
  "$dir/termos" --version
  "$dir/termos" doctor
  printf 'Для запуска выполни: %q\n' "$dir/termos"
)
```

</details>

Запусти выведенную команду. Нажми `Alt+T`, затем `Alt+M` и `Alt+G`. Оболочка и монитор займут по половине стола. Перейди на второй стол через `Alt+2` и открой Git сочетанием `Alt+I`. Для просмотра изменений запускай TermOS из каталога репозитория.

- **Gentoo с glibc, Debian, Ubuntu и Arch Linux.** Для постоянной установки скопируй проверенный файл `termos` в `~/.local/bin/` и проверь, что каталог входит в `PATH`. Служба OpenRC или systemd не требуется. Если готовый бинарник несовместим с системой, см. [сборку из исходников через Cargo](https://github.com/wolferd-wolf/termos/tree/v0.4.7#option-2-build-from-source-linux-macos--windows).
- **Arch Linux.** На 27.12.2026 пакеты AUR [termos](https://aur.archlinux.org/packages/termos) и [termos-bin](https://aur.archlinux.org/packages/termos-bin) указывают на другой проект — [GermanEmpire/termos](https://github.com/GermanEmpire/termos). Для описанной здесь среды нужен `wolferd-wolf/termos`.
- **Entware.** В проверенных индексах ARMv7 и AArch64 пакета TermOS не нашлось. Для ARMv7 в релизе нет готовой сборки. На AArch64 проверь совместимость загрузчика и glibc. Для работы с роутером можно запустить TermOS на Linux-машине и из окна Terminal подключиться к роутеру по SSH.

## ⌨️ Окна и приложения

| Клавиши | Действие |
| --- | --- |
| `Ctrl+K` / `Ctrl+P` / `Alt+H` | Найти команду / открыть список приложений / посмотреть подсказку |
| `Alt+1` … `Alt+4` | Перейти на рабочий стол. С `Shift` — перенести туда активное окно |
| `Alt+G` / `Alt+←` / `Alt+→` | Разложить окна плиткой / занять левую или правую половину |
| `Alt+Z` | Развернуть окно на весь экран или вернуть прежний размер |
| `Alt+T` | Открыть Terminal. Кнопки `+` и `Split` создают вкладку и разделяют панель |
| `Alt+I` | Открыть Git Workbench с изменениями, графом коммитов, ветками и stash |
| `Alt+M` | Открыть монитор. `Tab` переключает графики, `/` ищет процесс |
| `Alt+F` / `Alt+C` | Открыть файлы в Yazi / запустить редактор |
| `Alt+S` / `Alt+,` | Открыть каталог Dev & AI Store / настройки |
| `Alt+B` | Сменить обои. Свои PNG, JPEG и WebP положи в `~/.config/termos/wallpapers/` |
| `Ctrl+Q` | Сохранить расположение окон и выйти из TermOS |

Работа с Git требует установленного `git`. Для **Files** нужен `yazi`, для **Code** — один из редакторов Helix (`hx`), Neovim (`nvim`) или Micro (`micro`). Переключить редактор можно через `Alt+Shift+C`. При работе по SSH эти программы должны быть доступны на сервере.

В [Dev & AI Store](https://github.com/wolferd-wolf/termos/blob/v0.4.7/src/store.rs) есть инструменты разработки и ИИ-агенты. Часть установщиков загружает скрипт и сразу передаёт его оболочке. На сервере проверяй источник и по возможности ставь зависимости через системный менеджер пакетов.

## 🗂️ Своя раскладка для проекта

`termos init` создаёт пользовательские настройки в `~/.config/termos/config.toml`, а `termos init-project` записывает `.termos.toml` в текущий каталог. В стартовом шаблоне на первом столе открываются Files и Code, на втором — Terminal.

Чтобы обойтись без Yazi и редактора, сохрани следующий вариант в `.termos.toml` и выполни `termos` из этого же каталога. На первом столе рядом откроются монитор и оболочка, на втором — Git.

<details open>
<summary>TOML — два рабочих стола для репозитория</summary>

```toml
name = "dev"
active_ws = 1
tile = true

[[windows]]
workspace = 1
app = "Monitor"

[[windows]]
workspace = 1
app = "Terminal"

[[windows]]
workspace = 2
app = "Git"
```

</details>

Можно разложить окна мышью и выбрать `Ctrl+K` → **Save Project Layout**. Команда перезапишет `.termos.toml` с координатами и размерами окон. В приведённом выше варианте `tile = true` оставляет расчёт размеров самой программе.

При обычном запуске TermOS сначала читает [раскладку проекта](https://github.com/wolferd-wolf/termos/blob/v0.4.7/src/app.rs) из текущего каталога. Если подходящего файла нет, загружает последнюю [сохранённую сессию](https://github.com/wolferd-wolf/termos/blob/v0.4.7/src/session.rs) из `~/.local/share/termos/session.toml`. Для старта с пустым столом выполни `termos start --fresh`. При выходе через `Ctrl+Q` новая раскладка тоже сохранится.

## 🔌 Как продолжить работу после отключения SSH

**TermOS восстанавливает окна, но запускает оболочку заново.** Чтобы оставить сборку или другую долгую команду работать, запусти TermOS внутри мультиплексора на сервере.

1. В каталоге проекта выполни `screen -S desk termos`.
2. Нажми `Alt+T` и запусти нужную команду.
3. Для отключения нажми `Ctrl+A`, отпусти и нажми `d`. Теперь можно закрыть SSH-соединение.
4. После повторного входа на тот же сервер выполни `screen -r desk`.

При проверке TermOS 0.4.7 на Linux x86_64 после `Ctrl+Q` и повторного запуска окна вернулись на свои места, а PID оболочки изменился. При отключении и подключении через GNU Screen 4.9.1 PID остался прежним.

## 🔗 Ссылки

- [Пост «Не баг, а фича»](https://t.me/bugnotfeature/29600) · [TermOS — описание и снимки интерфейса](https://github.com/wolferd-wolf/termos/tree/v0.4.7#readme)
- [GNU Screen — сессии, окна и области](screen%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20GNU%20Screen%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BE%D0%B1%D0%BB%D0%B0%D1%81%D1%82%D0%B8%29.md) · [tmux — сессии, окна и панели](tmux%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8%29.md)

#Terminal #TermOS #TUI #Rust #Linux #SSH
