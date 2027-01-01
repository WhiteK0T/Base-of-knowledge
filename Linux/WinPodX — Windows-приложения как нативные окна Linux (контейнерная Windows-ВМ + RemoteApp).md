---
создал заметку: 2026-06-21T17:00:00
author: WhiteK0T
tags:
  - WinPodX
  - Linux
  - Windows
  - Podman
  - KVM
  - FreeRDP
Источник:
  - https://github.com/kernalix7/winpodx
  - https://t.me/open_source_friend/5707
  - https://t.me/open_source_friend/5935
  - https://github.com/kernalix7/winpodx/releases/tag/v0.13.0
  - https://github.com/kernalix7/winpodx/blob/v0.13.0/docs/INSTALL.md
  - https://github.com/kernalix7/winpodx/blob/v0.13.0/docs/USAGE.md
  - https://github.com/kernalix7/winpodx/blob/v0.13.0/docs/FEATURES.md
  - https://github.com/kernalix7/winpodx/blob/v0.13.0/src/winpodx/core/config.py
  - https://github.com/kernalix7/winpodx/blob/v0.13.0/src/winpodx/core/rdp.py
  - https://github.com/kernalix7/winpodx/blob/v0.13.0/src/winpodx/core/windows_exec.py
  - https://github.com/kernalix7/winpodx/blob/v0.13.0/src/winpodx/core/daemon.py
  - https://github.com/dockur/windows
  - https://github.com/winapps-org/winapps
  - https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access
---

# 🪟🐧 WinPodX — приложения Windows в отдельных окнах Linux

[**WinPodX**](https://github.com/kernalix7/winpodx) позволяет открывать приложения Windows из меню Linux. Например, в файловом менеджере можно выбрать для документа `.docx` пункт «Открыть с помощью → Word». Рядом с браузером и терминалом появится отдельное окно Word со своей иконкой на панели задач. Для этого Word должен быть установлен в гостевой Windows, а документ доступен ей через общую папку.

В локальном режиме Word выполняется в **полноценной виртуальной машине с Windows**. Podman или Docker запускает контейнер [dockur/windows](https://github.com/dockur/windows) с QEMU. Аппаратное ускорение обеспечивает KVM. Клиент FreeRDP выводит отдельные окна через RemoteApp (RAIL). Для работы понадобятся место под Windows и лицензии на неё и используемые программы.

Проверено **2 января 2027 года** по [релизу v0.13.0](https://github.com/kernalix7/winpodx/releases/tag/v0.13.0) от 19 декабря 2026 года. Проект в бета-тестировании. Язык — Python, лицензия WinPodX — [MIT](https://github.com/kernalix7/winpodx/blob/v0.13.0/LICENSE).

> [!warning] Что увидит Windows
> По умолчанию в обычном сеансе RDP гостю доступны **весь домашний каталог Linux** и папка со съёмными носителями. Если в домашнем каталоге есть секреты, ещё до установки выберите отдельную учётную запись Linux. До работы с документами проверьте параметры `pod.home_share` и `rdp.media_drive_enabled`. Ниже есть пример для одной папки.

## ✨ Возможности

- **Меню приложений.** При первой настройке WinPodX сканирует меню «Пуск», извлекает значки и создаёт файлы `.desktop`. После установки новой программы список можно обновить вручную.
- **Ассоциации файлов.** Windows-программы появляются в меню «Открыть с помощью» в Linux. Обратная функция, *reverse-open*, добавляет Linux-приложения в такое же меню Проводника Windows. Например, текстовый файл можно передать в Kate.
- **Обмен данными.** Буфер обмена работает в обе стороны. Стандартная команда FreeRDP включает воспроизведение звука Windows через ALSA и перенаправление принтеров Linux. Для ввода с микрофона нужна отдельная настройка.
- **Несколько окон.** Для независимых сеансов WinPodX устанавливает в управляемую Windows компонент `rdprrap`. Если его установка не удалась, гость может остаться в односессионном режиме. Состояние покажет `winpodx guest multi-session status`.
- **Полный рабочий стол.** Пригодится, чтобы установить программу, закончить её настройку или разобраться, почему не появляется отдельное окно.

### Если Windows уже установлена на другом компьютере

Режим [`manual`](https://github.com/kernalix7/winpodx/blob/v0.13.0/docs/USAGE.md#using-an-existing-windows-pc-manual-rdp-backend) позволяет подключиться к существующему ПК по RDP без локальной ВМ. Штатный сценарий — **полный рабочий стол**. Одного включения RDP в Windows недостаточно для отдельных окон, автоматического обнаружения приложений и обратных ассоциаций. Мастер WinPodX на такой машине гостевой агент не устанавливает.

Входящие RDP-подключения поддерживают [Windows Pro, Enterprise, Education и Windows Server](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access). В Windows Home штатного RDP-сервера нет. Оставьте включённой проверку подлинности на уровне сети (NLA) и ограничьте доступ доверенной сетью или VPN.

## 📦 Установка

### Что требуется для локальной ВМ

| Компонент | Требования и проверка |
| :--- | :--- |
| Процессор | На x86-64 включите Intel VT-x или AMD-V в UEFI. Для новой установки на AArch64 проект выбирает `dockur/windows-arm` с Windows on ARM. Совместимость конкретной программы проверьте отдельно |
| KVM | Ядро с поддержкой KVM и доступ пользователя на чтение и запись к `/dev/kvm`. После добавления в группу `kvm` заново войдите в сеанс Linux |
| Память и диск | Проект указывает от 8 ГБ ОЗУ на хосте, рекомендует 12 ГБ. Виртуальный диск по умолчанию — `64G`. Предусмотрите место для ISO, образа контейнера и роста диска |
| Контейнеры | Podman 4+ и `podman-compose` либо Docker с Compose v2. Для Podman без root нужны диапазоны пользователя в `/etc/subuid` и `/etc/subgid` |
| Клиент | FreeRDP 3+. Для установки из исходников нужен Python 3.10+, для графического интерфейса и значка в трее — PySide6 |

### Какой пакет выбрать

| Система | Вариант установки |
| :--- | :--- |
| **Gentoo** | Для x86-64 есть `winpodx-x86_64.AppImage` со встроенными Python, Qt и FreeRDP. На хосте по-прежнему нужны KVM и контейнерный движок. В Portage есть [app-containers/podman](https://packages.gentoo.org/packages/app-containers/podman) и [app-containers/podman-compose](https://packages.gentoo.org/packages/app-containers/podman-compose). Для системного клиента — [net-misc/freerdp](https://packages.gentoo.org/packages/net-misc/freerdp) |
| **Debian / Ubuntu** | Скачайте из релиза `.deb` для своей версии. Например, для Debian 13 — `sudo apt install ./winpodx_0.13.0_all_debian13.deb`. Проверьте версию FreeRDP отдельно. Зависимости этого пакета допускают и `freerdp2-x11` |
| **Arch Linux** | В AUR есть [winpodx](https://aur.archlinux.org/packages/winpodx) для релизов и [winpodx-git](https://aur.archlinux.org/packages/winpodx-git) для ветки разработки. Готовый пакет x86-64 из релиза устанавливается через `sudo pacman -U ./winpodx-0.13.0-1-x86_64.pkg.tar.zst`. Для варианта с Podman и графическим интерфейсом понадобятся также `podman`, `podman-compose` и `pyside6` |
| **Entware** | Роутер с Entware не подходит для такого рабочего стола и локальной Windows-ВМ. WinPodX устанавливают на Linux-компьютер с графическим сеансом |

Пакеты опубликованы в [GitHub Releases](https://github.com/kernalix7/winpodx/releases/tag/v0.13.0). Установка пакета и развёртывание Windows выполняются отдельно. Для AppImage дайте файлу право на выполнение и замените `winpodx` в командах ниже на `./winpodx-x86_64.AppImage`.

### Первый запуск и проверка

1. Выполните `winpodx doctor --quick`. Если не хватает прав на KVM или диапазонов UID/GID, изучите предложенные исправления. Мастер `winpodx setup-host` помогает подготовить хост.
2. Запустите **один** мастер — `winpodx gui` или `winpodx setup --customize`. Выберите Podman или Docker, ресурсы ВМ, каталог для диска и при необходимости локальный ISO. Даже с локальным ISO может понадобиться сеть для загрузки образа контейнера.
3. Дождитесь готовности гостевого агента. Настройте общую папку по примеру ниже. Затем откройте весь рабочий стол через `winpodx app run desktop` и установите нужное приложение внутри Windows.
4. Выполните `winpodx app refresh`, затем `winpodx app list`. Для запуска используйте имя из списка. Если Word зарегистрирован как `word`, команда `winpodx app run word ~/WinShare/test.docx` откроет доступный гостю документ.
5. Если окно не появилось, проверьте состояние ВМ через `winpodx pod status` и запустите полную диагностику `winpodx doctor`. Если рабочий стол открывается, проверьте обнаружение приложения и выбранный клиент FreeRDP.

### Wayland и X11

В [версии 0.13.0](https://github.com/kernalix7/winpodx/blob/v0.13.0/docs/INSTALL.md#wayland-and-x11-windows-remoteapp-windows) отдельные окна RemoteApp можно вывести прямо в Wayland. При `rdp.freerdp_source = "auto"` WinPodX ищет клиент **FreeRDP 3.33.1 или новее с SDL3 и поддержкой Wayland**. Нужен доступный сокет Wayland. При `rdp.multimon = "off"` этот вариант не выбирается.

Если подходящего клиента нет, для `xfreerdp` нужен X11 или XWayland. В сеансе Wayland без XWayland это объясняет, почему ВМ запускается, но окно не появляется. Выбор клиента для полного рабочего стола выполняется отдельно.

## 📁 Как ограничить доступ к файлам

Создайте в домашнем каталоге папку `WinShare` и положите туда копию тестового документа. Закройте приложения Windows. В `~/.config/winpodx/winpodx.toml` измените ключи в существующих секциях, сохранив остальные параметры. При заданном `XDG_CONFIG_HOME` каталог конфигурации находится в нём.

<details><summary>Пример winpodx.toml — папка WinShare, без съёмных носителей, пауза через 15 минут</summary>

```toml
[pod]
home_share = "~/WinShare"
idle_timeout = 900
idle_action = "pause"

[rdp]
media_drive_enabled = false
```

</details>

Перезапустите WinPodX вместе с приложением в трее и установите новое подключение. Откройте в Проводнике Windows `\\tsclient\home`. Там должно быть только содержимое `~/WinShare`. Файл `~/WinShare/test.docx` будет виден как `\\tsclient\home\test.docx`. Отдельное перенаправление `\\tsclient\media` должно исчезнуть. Проверьте результат на копии файла, прежде чем открывать рабочие документы.

> [!warning] Границы настройки
> Пустое значение `home_share` открывает весь домашний каталог. В 0.13.0 при [проверке пути](https://github.com/kernalix7/winpodx/blob/v0.13.0/src/winpodx/core/config.py#L1242-L1309) относительное имя `WinShare` без `~/` превращается в пустое значение. Используйте `~/WinShare` или абсолютный путь.
>
> Ограничение относится к [обычным сеансам FreeRDP](https://github.com/kernalix7/winpodx/blob/v0.13.0/src/winpodx/core/rdp.py#L719-L758). Отдельный [служебный запуск через FreeRDP](https://github.com/kernalix7/winpodx/blob/v0.13.0/src/winpodx/core/windows_exec.py#L263-L277) всё ещё использует `+home-drive`. Для работы с чувствительными данными лучше выделить WinPodX отдельную учётную запись Linux без личных файлов. Сам `winpodx.toml` может содержать пароль Windows, сохраните права `0600`.

## 💤 Что происходит при простое

По умолчанию **автопауза отключена** (`pod.idle_timeout = 0`). В примере выше тайм-аут равен 900 секундам. [Монитор в трее](https://github.com/kernalix7/winpodx/blob/v0.13.0/src/winpodx/desktop/tray.py#L1229-L1238) отслеживает активные сеансы примерно раз в 30 секунд. [Отсчёт начинается](https://github.com/kernalix7/winpodx/blob/v0.13.0/src/winpodx/core/daemon.py#L205-L297), когда сеансов больше нет и диск не обслуживается. Открытое окно Word без ввода с клавиатуры всё ещё считается активным сеансом.

| Значение `pod.idle_action` | После тайм-аута | Следующий запуск |
| :--- | :--- | :--- |
| `"pause"` | Контейнер приостанавливается, память ВМ остаётся занятой | Быстрое продолжение работы |
| `"stop"` | ВМ останавливается и освобождает память | Windows загружается заново |

## 💾 Как освободить место на диске

Если после удаления файлов в Windows образ на хосте остаётся большим, проверьте `winpodx install disk-usage`. Команда `winpodx install compact-disk` запрашивает у работающей Windows освобождение неиспользуемых блоков. Фактическая экономия места зависит от поддержки discard в гостевой системе, образе и файловой системе хоста. Логический размер диска сохраняется.

## 💡 Кому полезно

- **WinPodX** подходит, если приходится регулярно открывать документы в конкретном Windows-приложении, а основная работа идёт на Linux. Сначала проверьте на копии документа открытие, сохранение, печать и нужные дополнения.
- **Wine** стоит попробовать первым для простой программы, которая в нём корректно работает. Так можно обойтись без установки Windows и расхода памяти на её ВМ.
- **[WinApps](https://github.com/winapps-org/winapps)** использует похожую схему с FreeRDP. Помимо Docker и Podman, он поддерживает ВМ под управлением libvirt. Это полезно, если подходящая Windows уже настроена в virt-manager.

У WinPodX есть настройка представления виртуального оборудования. Для новой конфигурации 0.13.0 [значение по умолчанию](https://github.com/kernalix7/winpodx/blob/v0.13.0/src/winpodx/core/config.py#L513-L521) — `pod.disguise_level = "balanced"`. Для старых конфигураций учитывается прежний выбор. Совместимость с программами, которые ограничивают запуск в ВМ, не гарантируется.

**Что проверено.** На версии 0.13.0 прошли 328 тестов проекта из пяти наборов по конфигурации, контролю простоя, параметрам ВМ и FreeRDP. Для примера TOML проверены аргументы, которые Python-пакет из релиза передаёт FreeRDP. Запуск гостевой Windows и работу Word в реальном сеансе не проверяли.

## 🔗 Ссылки

- [Репозиторий WinPodX](https://github.com/kernalix7/winpodx) · [установка](https://github.com/kernalix7/winpodx/blob/v0.13.0/docs/INSTALL.md) · [работа и диагностика](https://github.com/kernalix7/winpodx/blob/v0.13.0/docs/USAGE.md) · [возможности](https://github.com/kernalix7/winpodx/blob/v0.13.0/docs/FEATURES.md) · [FreeRDP](https://www.freerdp.com/)
- Публикации «Чёрного треугольника» — [№5707](https://t.me/open_source_friend/5707) и [№5935](https://t.me/open_source_friend/5935).
- В базе — [QEMU и KVM](Virtualization/QEMU%20%E2%80%94%20%D1%8D%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80%20%D0%B8%20%D0%B3%D0%B8%D0%BF%D0%B5%D1%80%D0%B2%D0%B8%D0%B7%D0%BE%D1%80%20%28KVM%2C%20qemu-img%2C%20%D1%81%D0%B5%D1%82%D1%8C%2C%20UEFI%2C%20virtio%2C%20qemu-user%29%2C%20%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B0%20%D0%BD%D0%B0%20Gentoo%2C%20Debian%2C%20Arch.md) · [libvirt](Virtualization/libvirt%20%E2%80%94%20%D1%83%D0%BF%D1%80%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%92%D0%9C%20%28virsh%2C%20virt-install%2C%20virt-manager%2C%20%D1%81%D0%B5%D1%82%D0%B8%2C%20%D1%85%D1%80%D0%B0%D0%BD%D0%B8%D0%BB%D0%B8%D1%89%D0%B0%2C%20%D1%81%D0%BD%D0%B0%D0%BF%D1%88%D0%BE%D1%82%D1%8B%29%2C%20%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B0%20%D0%BD%D0%B0%20Gentoo%2C%20Debian%2C%20Arch.md) · [устройство контейнера Docker](Containers/%D0%92%D0%BD%D1%83%D1%82%D1%80%D0%B8%20%D1%8F%D0%B4%D1%80%D0%B0%20Docker%20%E2%80%94%20%D1%87%D1%82%D0%BE%20%D0%BF%D1%80%D0%BE%D0%B8%D1%81%D1%85%D0%BE%D0%B4%D0%B8%D1%82%20%D0%BF%D1%80%D0%B8%20%D0%B7%D0%B0%D0%BF%D1%83%D1%81%D0%BA%D0%B5%20%D0%BA%D0%BE%D0%BD%D1%82%D0%B5%D0%B9%D0%BD%D0%B5%D1%80%D0%B0%20%28namespaces%2C%20cgroups%2C%20OverlayFS%2C%20runc%29.md) · [Свежая Ubuntu 23/24 в WSL](../Windows/%D0%9A%D0%B0%D0%BA%20%D0%BD%D0%B0%20wsl%20%D1%85%D0%B8%D1%82%D1%80%D0%BE%20%D0%B2%D0%BA%D0%BE%D1%80%D1%8F%D1%87%D0%B8%D1%82%D1%8C%20%D1%81%D0%B2%D0%B5%D0%B6%D1%83%D1%8E%20%D0%B2%D0%B5%D1%80%D1%81%D0%B8%D1%8E%20ubuntu%2023%20%D0%B8%D0%BB%D0%B8%2024.md).

#WinPodX #Linux #Windows #Podman #KVM #FreeRDP
