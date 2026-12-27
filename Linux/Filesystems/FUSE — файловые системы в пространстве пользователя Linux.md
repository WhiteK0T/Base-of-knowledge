---
создал заметку: 2026-12-27T13:56:38
author: WhiteK0T
tags:
  - Linux
  - Файловая_Система
  - FUSE
  - Диагностика
Источник:
  - https://docs.kernel.org/filesystems/fuse/fuse.html
  - https://docs.kernel.org/filesystems/fuse/fuse-io.html
  - https://github.com/libfuse/libfuse
  - https://manpages.debian.org/trixie/fuse3/mount.fuse3.8.en.html
  - https://manpages.debian.org/trixie/fuse3/fusermount3.1.en.html
  - https://bindfs.org/docs/bindfs.1.html
  - https://docs.appimage.org/user-guide/troubleshooting/fuse.html
---

# FUSE — файловые системы в пространстве пользователя Linux

**FUSE (Filesystem in Userspace)** позволяет обычному процессу реализовать файловую систему. Для программы, которая открывает файл, это привычный путь. Откуда взять список каталогов, размер файла и сами данные, решает процесс, обслуживающий монтирование.

Например, когда редактор открывает файл через [SSHFS](../../Network/SSH/SSH-%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md), данные приходят по SFTP. Через [bindfs](https://bindfs.org/) тот же редактор может увидеть локальную папку в режиме «только чтение». А [mcpfs](../../AI/Agents/Tooling/mcpfs%20%28OpenAI%29%20%E2%80%94%20MCP-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20%D0%BA%D0%B0%D0%BA%20%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F%20%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%20Linux%20%28FUSE%2C%20virtio-fs%29.md) показывает в виде файлов ресурсы MCP-сервера и команды для вызова инструментов.

## Как проходит запрос

1. При `open()` виртуальная файловая система ядра (VFS) определяет по пути, к какому монтированию относится файл. Для `read()` приложение использует уже открытый дескриптор.
2. Если кэш не даёт готового ответа, драйвер FUSE в ядре передаёт запрос обслуживающему процессу. В обычной схеме связь идёт через открытый дескриптор `/dev/fuse`.
3. Процесс, часто с помощью [libfuse](https://github.com/libfuse/libfuse), выполняет операцию и возвращает данные или код ошибки. Для SSHFS на этом шаге может потребоваться сетевой запрос.
4. Ядро отдаёт результат приложению. Если обслуживающий процесс завис, чтение из этого каталога тоже может зависнуть.

Поддержку FUSE в ядре задаёт [`CONFIG_FUSE_FS`](https://github.com/torvalds/linux/blob/master/fs/fuse/Kconfig). Её можно встроить в ядро или собрать модулем `fuse`. `libfuse` — библиотека для разработчиков файловых систем. `fusermount3` помогает обычному пользователю монтировать и отключать их. Конкретную файловую систему запускает её программа, например `bindfs`. Общую службу `fuse` для этого запускать не требуется.

## Пакеты и совместимость

Для опыта ниже нужны Bash, `bindfs`, `fusermount3`, `findmnt` из util-linux и базовые утилиты GNU. Установи недостающие пакеты через менеджер своего дистрибутива.

| Система | Пакеты и особенности |
| :--- | :--- |
| Gentoo, `emerge` | [`sys-fs/fuse:3`](https://packages.gentoo.org/packages/sys-fs/fuse) и [`sys-fs/bindfs`](https://packages.gentoo.org/packages/sys-fs/bindfs). При сборке своего ядра проверь `CONFIG_FUSE_FS`. У `fuse:3` флаг USE `suid` отвечает за setuid у `fusermount3` |
| Debian 13 / Ubuntu 24.04, `apt` | `fuse3` и `bindfs`. В [Debian](https://packages.debian.org/trixie/bindfs) и [Ubuntu](https://packages.ubuntu.com/noble/bindfs) эта сборка `bindfs` использует `libfuse2t64`. Пакет `fuse3` в [Debian](https://packages.debian.org/trixie/amd64/fuse3/filelist) и [Ubuntu](https://packages.ubuntu.com/noble/amd64/fuse3/filelist) содержит обе команды, `fusermount` и `fusermount3` |
| Arch Linux | [`fuse3`](https://archlinux.org/packages/extra/x86_64/fuse3/) из официального репозитория Extra через `pacman`. [`bindfs`](https://aur.archlinux.org/packages/bindfs) — из AUR, перед сборкой просмотри `PKGBUILD` |
| Entware, `opkg` | В индексах [ARMv7](https://bin.entware.net/armv7sf-k3.2/Packages) и [AArch64](https://bin.entware.net/aarch64-k3.10/Packages) есть `fuse3-utils`, `libfuse3`, `bindfs` и `sshfs`. Проверь свои [источники пакетов](../Package-Manager/OPKG.md). Поддержка FUSE в ядре и доступность `/dev/fuse` зависят от прошивки |

### Почему AppImage запрашивает libfuse.so.2

Число в имени `libfuse.so.2` обозначает версию интерфейса библиотеки. Установленный `fusermount3` ещё не означает, что загрузчик найдёт эту библиотеку. Для [AppImage с такой зависимостью](https://docs.appimage.org/user-guide/troubleshooting/fuse.html) можно установить библиотеку второй версии рядом с третьей.

- Gentoo — `sys-fs/fuse:0` (ветка 2.x), Arch — [`fuse2`](https://archlinux.org/packages/extra/x86_64/fuse2/).
- [Debian 12](https://packages.debian.org/bookworm/libfuse2) и Ubuntu 22.04 — `libfuse2`. [Debian 13](https://packages.debian.org/trixie/libfuse2t64) и Ubuntu 24.04 — `libfuse2t64`.

Не заменяй `fuse3` пакетом `fuse` ради одного AppImage. Перед установкой проверь, какие пакеты менеджер предлагает удалить. См. также [запуск LM Studio](../../AI/Local-LLM/LM%20Studio%20%E2%80%94%20%D0%B4%D0%B5%D1%81%D0%BA%D1%82%D0%BE%D0%BF-GUI%20%D0%B4%D0%BB%D1%8F%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM.md).

## Практика с bindfs без sudo

Задача — открыть второй путь к каталогу и запретить запись через него. Исходная папка останется доступна для записи своему владельцу.

<details open>
<summary>Проверить поддержку FUSE и наличие утилит</summary>

```bash
grep -w fuse /proc/filesystems
ls -l /dev/fuse
test -r /dev/fuse && test -w /dev/fuse && echo 'Есть права на чтение и запись'
fusermount3 -V
bindfs --version
```

</details>

Если `fuse` уже есть в `/proc/filesystems`, ядро зарегистрировало драйвер. Пустой вывод возможен и при ещё не загруженном модуле. Наличие прав на файл устройства само по себе не гарантирует, что контейнер или песочница разрешит монтирование.

<details open>
<summary>Создать временный каталог, подключить его только для чтения и проверить изменения</summary>

```bash
(
  set -eu
  work=$(mktemp -d)
  src="$work/source"
  view="$work/view"
  mkdir "$src" "$view"
  printf 'Каталог опыта — %s\n' "$work"
  printf 'Первая строка\n' > "$src/demo.txt"

  bindfs --no-allow-other -r "$src" "$view"
  trap 'fusermount3 -u -- "$view"' EXIT
  findmnt --mountpoint "$view" -o TARGET,SOURCE,FSTYPE,OPTIONS
  cat "$view/demo.txt"

  if touch "$view/new.txt"; then
    echo 'Неожиданно удалось создать файл' >&2
    exit 1
  fi
  printf 'Вторая строка\n' >> "$src/demo.txt"
  echo "Чтение через view сразу после изменения исходника"
  cat "$view/demo.txt"
  sleep 2
  echo "Повторное открытие через две секунды"
  cat "$view/demo.txt"
  fusermount3 -u -- "$view"
  trap - EXIT
  rmdir "$view"
  echo "Исходник после размонтирования"
  cat "$src/demo.txt"
  unlink "$src/demo.txt"
  rmdir "$src" "$work"
)
```

</details>

Запускай блок целиком. В выводе [findmnt](https://man7.org/linux/man-pages/man8/findmnt.8.html) ищи `ro` в параметрах и `fuse.bindfs` или `fuse` в типе файловой системы. **Ошибка `Read-only file system` от `touch` ожидаема.** Запись через `source` проходит, а после размонтирования обе строки остаются в исходном файле. В конце скрипт убирает созданные им файл и каталоги.

Режим `-r` действует только на путь через `view`. Если процесс может писать в `source` напрямую, такой способ монтирования не защитит исходные данные от изменений.

### Почему размер файла обновился с задержкой

Результаты одного и того же опыта на Linux с `fusermount3` 3.18.3. Для второго варианта использованы пакеты Debian 13 на том же ядре.

| Сборка | Сразу после добавления второй строки через `source` | Через две секунды |
| :--- | :--- | :--- |
| `bindfs` 1.18.4 с libfuse 3 | Видны обе строки | Обе строки |
| `bindfs` 1.14.7 с libfuse 2.9.9 | Видна только первая | Обе строки |
| Та же 1.14.7 с дополнительным `-o attr_timeout=0` | Видны обе строки | Обе строки |

Это наблюдение для двух конкретных сборок. [`attr_timeout`](https://libfuse.github.io/doxygen/structfuse__config.html) задаёт срок хранения атрибутов, включая размер. Время кэширования результатов поиска имён задаёт `entry_timeout`. Уменьшение этих значений помогает быстрее заметить внешнее изменение, но увеличивает число запросов к процессу.

У содержимого файла есть отдельный [кэш страниц ядра](https://docs.kernel.org/filesystems/fuse/fuse-io.html). В режиме `direct_io` чтение и запись обходят его. При `writeback_cache` запись может вернуться в приложение до передачи данных процессу FUSE. Для удалённых файлов особенно важно учитывать, что ещё может менять данные на сервере.

## Кто может читать файлы

По умолчанию FUSE ограничивает доступ к монтированию пользователем, который его создал. Отдельные программы меняют это поведение. Например, [bindfs](https://bindfs.org/docs/bindfs.1.html) сам добавляет `allow_other`, поэтому в опыте указан `--no-allow-other`.

| Параметр | Действие |
| :--- | :--- |
| `allow_other` | Разрешает другим пользователям обращаться к файловой системе. Дальше действуют проверки прав |
| `allow_root` | Оставляет доступ владельцу монтирования и root. Несовместим с `allow_other` |
| `user_allow_other` в `/etc/fuse.conf` | Позволяет обычным пользователям указывать эти параметры. Уже подключённые каталоги от этого общими не становятся |
| `default_permissions` | Ядро дополнительно проверяет владельца, группу и биты доступа, которые сообщает файловая система |
| `ro`, `nosuid`, `nodev`, `noexec` | Соответственно запрещают запись, действие setuid/setgid, использование файлов устройств и прямой запуск программ через это монтирование |

> [!warning] Общий доступ к удалённым данным
> Если SSHFS подключён с твоими учётными данными, второй локальный пользователь может обращаться к серверу от твоего имени. Прежде чем включать `allow_other`, проверь, какие UID, GID и режимы доступа видит ядро. Авторы [libfuse](https://github.com/libfuse/libfuse#security-implications) предупреждают о повторном использовании результатов проверки прав из кэша при `allow_other` без `default_permissions`.

## Размонтирование и диагностика

Обычное отключение выполняет `fusermount3 -u` с путём к точке монтирования. В старых системах команда называется `fusermount -u`. Проверяй именно точку через `findmnt --mountpoint`. Вариант `findmnt --target` может показать родительскую файловую систему, даже если FUSE уже отключён.

| Симптом | Что проверить |
| :--- | :--- |
| `/dev/fuse` отсутствует | Поддержку в ядре, загрузку модуля и видимость устройства в текущем окружении. Установка одной библиотеки устройство не создаёт |
| `Permission denied` или `Operation not permitted` | Доступ к устройству, права на каталог, ограничения песочницы и способ установки `fusermount3`. Для проверки возьми пустой каталог в своей домашней папке |
| `Device or resource busy` | Выйди из каталога во всех терминалах, закрой открытые файлы. Найти удерживающие их процессы поможет [lsof](../Commands/lsof.md) |
| `Transport endpoint is not connected` | Проверь, жив ли процесс файловой системы. После его сбоя отключи оставшееся монтирование и заново запусти клиент |
| Чтение зависает | Проверь обслуживающий процесс и сеть. Если смонтирована `fusectl`, в `/sys/fs/fuse/connections/<ID>/waiting` видно число запросов в очереди и обработке. Если нагрузка прекратилась, а счётчик долго не падает до нуля, возможна блокировка |

[`fusermount3 -uz`](https://manpages.debian.org/trixie/fuse3/fusermount3.1.en.html) отсоединяет точку от дерева каталогов сразу. [Соединение может сохраняться](https://docs.kernel.org/filesystems/fuse/fuse.html) до освобождения последней ссылки. Такое отключение само по себе не подтверждает, что запись на удалённый сервер завершилась.

#Linux #Файловая_Система #FUSE #Диагностика
