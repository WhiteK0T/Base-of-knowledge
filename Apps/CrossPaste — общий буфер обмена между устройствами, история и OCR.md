---
создал заметку: 2027-01-02T02:01:28
author: WhiteK0T
tags:
  - Приложения
  - CrossPaste
  - Буфер_обмена
  - Синхронизация
  - OpenSource
  - Linux
  - OCR
  - MCP
Источник:
  - https://t.me/open_source_friend/5944
  - https://github.com/CrossPaste/crosspaste-desktop
  - https://github.com/CrossPaste/crosspaste-desktop/releases/tag/3.0.1.3231
  - https://crosspaste.com/en/download
  - https://crosspaste.com/en/tutorial/devices
  - https://crosspaste.com/en/tutorial/setting
  - https://crosspaste.com/en/tutorial/source-exclusion
  - https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/crates/crosspaste-app/src/config/schema.rs
  - https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/apps/linux/README.md
  - https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/doc/en/CLI.md
---

# CrossPaste — общий буфер обмена между устройствами, история и OCR

[CrossPaste](https://github.com/CrossPaste/crosspaste-desktop) позволяет скопировать ссылку на ноутбуке, вставить её на другом компьютере и позже найти в истории. Можно передать снимок экрана, текст с форматированием или файл. На одном устройстве приложение работает как менеджер буфера обмена с поиском, тегами и избранным.

В одной локальной сети устройства обмениваются данными напрямую. Для этого не нужны учётная запись, облачное хранилище и публичный IP. История остаётся [на самих устройствах](https://crosspaste.com/en/privacy-policy). Если в буфер попадают пароли или рабочие документы, сначала стоит настроить исключения и только потом подключать другие устройства.

На **2 января 2027 года** актуален [CrossPaste Desktop 3.0.1, сборка 3231](https://github.com/CrossPaste/crosspaste-desktop/releases/tag/3.0.1.3231) от 30 декабря 2026 года. Настольный клиент распространяется под [AGPL-3.0](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/docs/LICENSING.md). В [ветке 3.x](https://github.com/CrossPaste/crosspaste-desktop/releases/tag/3.0.0.3190) общее ядро написано на Rust. Для интерфейса в Linux разработчики выбрали GTK4, в Windows — WinUI 3, в macOS — SwiftUI и AppKit. Версия на Kotlin и Compose Desktop осталась в [ветке 2.x](https://github.com/CrossPaste/crosspaste-desktop/tree/archive/kotlin-v2).

## Что сохраняется и что отправляется

Одна операция копирования может дать сразу несколько представлений. Например, браузер помещает в буфер выделенный фрагмент страницы в виде HTML и обычного текста. CrossPaste [сохраняет разные представления](https://crosspaste.com/en/tutorial/pasteboard) и показывает карточку в истории. Поддерживаются текст, URL, HTML, RTF, цвет, изображение и файл.

В версии 3.0.1 у записи и передачи [раздельные настройки](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/crates/crosspaste-app/src/config/schema.rs#L201-L262).

| Задача | Что настроить |
| --- | --- |
| Хранить снимки экрана на компьютере, а между устройствами передавать только текст и ссылки | Оставить запись изображений в локальную историю. В автоматической синхронизации разрешить только текст и URL. |
| Исключить менеджер паролей | В разделе расширений открыть [управление источниками](https://crosspaste.com/en/tutorial/source-exclusion) и отключить захват из этого приложения. Проверить на вымышленной строке. Для паролей из браузерного расширения проверить, какое приложение определяется как источник. |
| Принимать данные на ноутбук без обратной отправки | На ноутбуке открыть свойства второго устройства, разрешить приём и отключить отправку. Для проверки скопировать на каждом компьютере свою тестовую строку. |
| На время остановить запись | Отключить мониторинг буфера (`Pasteboard Monitoring`). Ранее сохранённые записи останутся в истории. |

**Ручная отправка — отдельное действие.** В [3.0.1](https://github.com/CrossPaste/crosspaste-desktop/releases/tag/3.0.1.3231) фильтры типа и размера для автоматической синхронизации не блокируют ручную отправку. Перед отправкой нужно проверить получателя и содержимое карточки. Обычное повторное копирование из истории возвращает запись в местный буфер без автоматической рассылки.

## Как связать два компьютера

1. Установить [настольный клиент](https://crosspaste.com/en/download) на оба компьютера. Подключить их к одной доверенной сети и включить обнаружение устройств в сетевых настройках CrossPaste.
2. Открыть [Devices](https://crosspaste.com/en/tutorial/devices), в списке `Nearby Devices` выбрать второй компьютер и нажать `Add`. Сверить имя инициатора на принимающем устройстве и ввести показанный там шестизначный код на первом.
3. Открыть `My Devices → Device Details`. Задать для каждого устройства направления обмена. При необходимости дать устройствам понятные имена.
4. На первом компьютере скопировать уникальную тестовую строку. На втором открыть поиск CrossPaste и найти эту строку. Выбрать карточку и нажать `Enter` для вставки в редактор. Повторить в обратную сторону, если разрешена двусторонняя передача.

**Карточка появилась, но вставляется старый текст.** Проверить, когда пришла запись. После восстановления связи CrossPaste по умолчанию загружает пропущенные элементы в историю. Опция [автоматической записи этих элементов в системный буфер](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/apps/linux/src/ui/main_window/settings_pages/network.rs#L192-L223) по умолчанию выключена. В остальных случаях стоит проверить разрешения графической среды и сочетание клавиш вставки.

### Если соседнее устройство не видно

- [Автоматическое обнаружение](https://crosspaste.com/en/FAQ) использует DNS-SD через mDNS, UDP-порт `5353`. В гостевой сети Wi-Fi может работать изоляция клиентов. Между VLAN многоадресные объявления часто не проходят.
- Для самого обмена нужен доступ к TCP-порту приложения. По умолчанию это `13129`. Фактический порт виден в настройках сети. Если между устройствами есть маршрут, например через VPN, можно [указать адрес или имя узла вручную](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/doc/en/CLI.md#pairing-without-mdns-containers-vms-routed-networks-vpns).
- Серый адрес у провайдера не мешает обмену внутри одной сети. Для двух изолированных сетей ручной ввод адреса не создаёт маршрут. Публиковать порт буфера обмена в интернете не стоит.

## История и файлы

Окно поиска открывается по `Shift + Super + Space` в Linux, `Shift + Win + Space` в Windows и `Shift + ⌘ + Space` в macOS. Записи можно пометить тегами или добавить в избранное. [Избранное](https://crosspaste.com/en/tutorial/pasteboard) исключено из автоматической очистки.

[Сочетания клавиш в новом профиле 3.0.1](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/crates/crosspaste-app/src/shortcut_keys.rs#L274-L316) отличаются от некоторых примеров в [справке](https://crosspaste.com/en/tutorial/shortcut-keys). Для вставки последней записи с другого устройства и паузы мониторинга клавиши нужно назначить в `Shortcuts`.

У файлов есть два разных ограничения. Значения по умолчанию взяты из [настроек](https://crosspaste.com/en/tutorial/setting) и [кода 3.0.1](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/crates/crosspaste-app/src/config/schema.rs#L806-L816).

| Настройка | Что означает |
| --- | --- |
| `Maximum Backup File Size` — 32 МиБ | Для небольшого локального файла CrossPaste может сохранить собственную копию. Для крупного файла в истории может остаться только путь. После перемещения или удаления оригинала такой путь перестанет работать. |
| `Sync File Size Limit` — 512 МиБ | Ограничивает автоматическую передачу файлов. [Проверка размера](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/crates/crosspaste-app/src/config/schema.rs#L418-L443) отсеивает записи с файлами или изображениями, если размер соответствующих данных равен порогу или превышает его. |

Например, файл на 100 МиБ проходит стандартный фильтр размера для отправки, хотя он крупнее порога локального резервирования. Для постоянной синхронизации каталога лучше подойдёт [Mutagen](Mutagen/Mutagen.md).

## Установка и распознавание текста

На [странице загрузки](https://crosspaste.com/en/download) есть установщики Windows x64 и ARM64, универсальный образ для macOS и сборки Linux для x86-64 и ARM64. В Linux графический клиент поддерживает X11 и Wayland. [Распознавание текста](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/apps/linux/src/platform/ocr.rs#L1-L10) выполняет системный Tesseract с установленными языковыми данными.

| Система | Как получить CrossPaste | Что нужно для русского OCR |
| --- | --- | --- |
| Debian / Ubuntu | Установить локальный `.deb` через [APT](../Linux/Package-Manager/APT.md). Пакет из релиза добавляет источник обновлений `/etc/apt/sources.list.d/crosspaste.sources`. Если это нежелательно, есть AppImage и архив. | `tesseract-ocr` и `tesseract-ocr-rus` для [Debian](https://packages.debian.org/trixie/tesseract-ocr-rus) и [Ubuntu](https://packages.ubuntu.com/noble/tesseract-ocr-rus) |
| Arch Linux | AppImage или архив из релиза. В AUR есть [crosspaste-desktop-bin](https://aur.archlinux.org/packages/crosspaste-desktop-bin). Перед сборкой проверить PKGBUILD. | `tesseract` и [tesseract-data-rus](https://archlinux.org/packages/extra/any/tesseract-data-rus/) из официальных репозиториев через pacman |
| Gentoo | AppImage или архив из релиза. Графический клиент запускается в сеансе пользователя, отдельная служба OpenRC не требуется. | Через Portage установить [app-text/tesseract](https://packages.gentoo.org/packages/app-text/tesseract) и, например, [app-text/tessdata_fast](https://packages.gentoo.org/packages/app-text/tessdata_fast) с `l10n_ru` |

Для роутера с Entware отдельной сборки в релизе нет. Наличие сборки ARM64 для Linux не означает совместимость с прошивкой роутера.

**Как извлечь текст из снимка экрана**

1. В Linux открыть `Extensions → OCR`. Выбрать русский язык (`rus`), для смешанного текста добавить английский (`eng`). В [список языков GTK-клиента](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/apps/linux/src/ui/main_window/secondary_pages/extensions.rs#L719-L746) попадают и дополнительные модели, установленные в Tesseract.
2. Скопировать снимок в буфер, выбрать его карточку в CrossPaste и вызвать [Extract text](https://crosspaste.com/en/tutorial/ocr) из контекстного меню.
3. Вставить распознанный текст в редактор. Проверить цифры, имена файлов и знаки пунктуации. При включённой синхронизации могут передаваться и сам снимок, и распознанный текст.

**Wayland.** Для глобальных сочетаний клавиш CrossPaste использует портал `GlobalShortcuts`, для автоматической вставки — `RemoteDesktop`. Если портал автоматической вставки недоступен или пользователь отказал в разрешении, [клиент копирует первый выбранный элемент](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/apps/linux/README.md#L65-L80). Перейти в нужное окно и вставить его вручную. В macOS для автоматической вставки приложению нужен доступ в разделе `Privacy & Security → Accessibility`.

## Телефон и браузер

[Мобильные клиенты](https://crosspaste.com/en/mobile-tutorial/platform-comparison) распространяются отдельно, у них есть платные функции Pro. Поведение при копировании зависит от системы.

- **Android.** При наличии необходимых разрешений доступен автоматический захват. Для разовой передачи можно выбрать CrossPaste в меню «Поделиться».
- **iOS и iPadOS.** Фоновое чтение системного буфера ограничено. Для отправки доступны «Поделиться», клавиатура CrossPaste и «Быстрые команды».
- **HarmonyOS.** Автоматическая запись доступна, пока приложение на экране. Для передачи из другого приложения подходит «Поделиться».

Для обычного копирования из браузера на компьютере достаточно настольного клиента. [Расширение Chrome](https://chromewebstore.google.com/detail/crosspaste/aajpcfbdbnaidaaljamjpmmjcfebhmlh) добавляет боковую панель с историей. На дату проверки в магазине опубликована бета-версия `2.3.2.2845`. Разработчики [планируют обновить интеграцию расширения](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/README.md#L125-L132). Совместимость с десктопной веткой 3.x стоит проверить до внедрения.

## Приватность и доступ к истории

- **Передача.** Для соединения двух клиентов по [протоколу v4](https://github.com/CrossPaste/crosspaste-desktop/releases/tag/3.0.0.3190) предусмотрен TLS 1.3 с взаимной аутентификацией. Сохраняется совместимость со старым протоколом v3. Отдельная опция шифрования содержимого `Encrypted Sync` [по умолчанию выключена](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/crates/crosspaste-app/src/config/schema.rs#L636-L668). Включить её на обоих устройствах до передачи рабочих данных. В Linux она находится в [сетевых настройках](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/apps/linux/src/ui/main_window/settings_pages/network.rs#L124-L146).
- **Хранение.** Шифрование передачи не защищает от чтения истории на разблокированном компьютере. В разделе `Storage` установить срок хранения для изображений и файлов, ограничить занимаемое место. Если секрет уже попал в историю, проверить все получившие его устройства. Если секрет попал к постороннему, отозвать его или заменить.
- **ИИ-ассистенты.** Встроенный [сервер MCP](https://crosspaste.com/en/tutorial/mcp-server) по умолчанию выключен. Он слушает локальный адрес, отдельной аутентификации клиента нет. В версии 3.0.1 [инструменты MCP](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/crates/crosspaste-mcp/src/tools/mod.rs#L420-L440) позволяют искать, изменять и удалять записи, а также отправлять их на устройство. При подключении облачного помощника содержимое может выйти за пределы локальной сети. Для работы с ним стоит [ограничить права клиента](../AI/MCP/%D0%91%D0%B5%D0%B7%D0%BE%D0%BF%D0%B0%D1%81%D0%BD%D0%BE%D1%81%D1%82%D1%8C%20MCP%20%E2%80%94%20%D0%BF%D1%80%D0%B0%D0%B2%D0%B0%2C%20%D1%81%D0%B5%D0%BA%D1%80%D0%B5%D1%82%D1%8B%20%D0%B8%20%D0%BF%D0%BE%D0%B4%D1%82%D0%B2%D0%B5%D1%80%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%B4%D0%B5%D0%B9%D1%81%D1%82%D0%B2%D0%B8%D0%B9.md).

## Буфер обмена из терминала Linux

В комплект входит [консольный клиент](https://github.com/CrossPaste/crosspaste-desktop/blob/3.0.1.3231/doc/en/CLI.md). Он обращается к уже запущенному графическому приложению или к фоновому процессу без графической сессии. Во втором случае данные попадают в историю CrossPaste и могут синхронизироваться с другими устройствами. Системный буфер графического рабочего стола при этом не требуется.

Ниже — команды Bash для штатного CLI. Для пробы использовать отдельный профиль без личной истории и подключённых устройств. В пакетах DEB и RPM команда доступна как `/usr/bin/crosspaste`. При установке из архива добавить каталог с исполняемым файлом в `PATH`. Если графический клиент уже запущен, первый шаг пропустить.

<details><summary>В первом терминале запустить CrossPaste без графического интерфейса</summary>

```bash
crosspaste --headless
```

</details>

<details><summary>Во втором терминале записать тестовую строку, найти её в истории и прочитать по ID</summary>

```bash
crosspaste status &&
printf '%s' 'Заметка CrossPaste 5944' | crosspaste copy &&
id=$(crosspaste history 'CrossPaste 5944' --limit 1 --format id) &&
[ -n "$id" ] &&
crosspaste paste "$id" --raw
```

</details>

Ожидаемый результат в последней строке — `Заметка CrossPaste 5944`. Поиск нужен, чтобы получить именно тестовую запись, даже если после неё скопировали что-то ещё. Процесс в первом терминале можно остановить сочетанием `Ctrl + C`.

## 🔗 Связанные заметки и источники

- [AlterSend — передача отдельных файлов между разными сетями, NAT и CGNAT](AlterSend%20%E2%80%94%20%D0%BF%D0%B5%D1%80%D0%B5%D0%B4%D0%B0%D1%87%D0%B0%20%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%20%D0%B7%D0%B0%20NAT%20%D0%B8%20CGNAT%2C%20%D1%80%D0%B5%D1%82%D1%80%D0%B0%D0%BD%D1%81%D0%BB%D1%8F%D1%82%D0%BE%D1%80%D1%8B%20%D0%B8%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B5%20%D0%B0%D0%BD%D0%B0%D0%BB%D0%BE%D0%B3%D0%B8.md)
- [RustDesk — удалённый рабочий стол и права на обмен данными в сеансе](Remote-Access/RustDesk%20%E2%80%94%20self-hosted%20%D1%83%D0%B4%D0%B0%D0%BB%D1%91%D0%BD%D0%BD%D1%8B%D0%B9%20%D0%B4%D0%BE%D1%81%D1%82%D1%83%D0%BF%20%28%D0%BA%D0%BB%D0%B8%D0%B5%D0%BD%D1%82%20%2B%20%D1%81%D0%B2%D0%BE%D0%B9%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20hbbs-hbbr%2C%20%D1%81%D0%B1%D0%BE%D1%80%D0%BA%D0%B0%20%D0%B8%20%D0%B7%D0%B0%D0%BF%D1%83%D1%81%D0%BA%20%D0%BD%D0%B0%20Gentoo-Debian-Arch-Entware%29.md)
- [Пост Open Source Friend](https://t.me/open_source_friend/5944) · [Репозиторий CrossPaste](https://github.com/CrossPaste/crosspaste-desktop) · [Релиз 3.0.1.3231](https://github.com/CrossPaste/crosspaste-desktop/releases/tag/3.0.1.3231) · [Настройки](https://crosspaste.com/en/tutorial/setting)

**Что проверено.** Контрольная сумма SHA-256 пакета `crosspaste_3.0.1-3231_amd64.deb` совпала с `checksum.txt` из релиза. Состав пакета проверен без установки. В изолированной среде без выхода в интернет проверены команды выше. Два экземпляра CLI с разными профилями и включённым `Encrypted Sync` прошли сопряжение по коду и передали русский текст в обе стороны через виртуальную сеть. Графический интерфейс, OCR, браузерное расширение, мобильные клиенты и MCP описаны по исходникам и документации.

#Приложения #CrossPaste #Буфер_обмена #Синхронизация #OpenSource #Linux #OCR #MCP
