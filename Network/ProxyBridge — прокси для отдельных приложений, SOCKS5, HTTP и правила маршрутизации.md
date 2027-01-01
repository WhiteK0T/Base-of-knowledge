---
создал заметку: 2027-01-01T19:20:00
author: WhiteK0T
tags:
  - Network
  - ProxyBridge
  - Proxy
  - SOCKS5
  - HTTP
  - TCP
  - UDP
  - Linux
  - OpenSource
Источник:
  - https://t.me/open_source_friend/5921
  - https://github.com/InterceptSuite/ProxyBridge
  - https://proxybridge.interceptsuite.com/download/
  - https://proxybridge.interceptsuite.com/docs/
  - https://github.com/InterceptSuite/ProxyBridge/releases/tag/v4.4.1_Windows
  - https://github.com/InterceptSuite/ProxyBridge/releases/tag/v4.4.0_Macos
  - https://github.com/InterceptSuite/ProxyBridge/releases/tag/v4.2.1_Linux
  - https://github.com/InterceptSuite/ProxyBridge/releases/tag/v1.0.0_Android
  - https://github.com/InterceptSuite/ProxyBridge/releases/tag/v1.0.0_iOS
  - https://proxybridge.interceptsuite.com/docs/android-rules/
  - https://proxybridge.interceptsuite.com/docs/ios-rules/
  - https://proxybridge.interceptsuite.com/docs/installation-linux/
  - https://proxybridge.interceptsuite.com/docs/configuration-linux/
  - https://proxybridge.interceptsuite.com/docs/linux-rules/
  - https://proxybridge.interceptsuite.com/docs/linux-proxy-servers/
  - https://proxybridge.interceptsuite.com/docs/linux-troubleshooting/
  - https://proxybridge.interceptsuite.com/docs/linux-profiles/
  - https://proxybridge.interceptsuite.com/docs/linux-cli/
  - https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/README.md
  - https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/setup.sh
  - https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/src/ProxyBridge.c
  - https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/src/tests/rules_test.c
  - https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/src/tests/dns_test.c
  - https://proxybridge.interceptsuite.com/docs/windows-rules/
  - https://www.rfc-editor.org/rfc/rfc1928.html
  - https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/profile/pb_profile.c
  - https://aur.archlinux.org/rpc/v5/search/proxybridge?by=name
---

# ProxyBridge — прокси для отдельных приложений, SOCKS5, HTTP и правила маршрутизации

[ProxyBridge](https://github.com/InterceptSuite/ProxyBridge) — бесплатный клиент с открытым исходным кодом под лицензией MIT. На компьютере он позволяет направить соединения выбранной программы через SOCKS5 или HTTP-прокси, оставить их прямыми либо заблокировать. Настройка работает и для программ, в которых нет поля «Прокси».

Например, клиент отчётности должен обращаться к внутреннему серверу напрямую, а к внешнему API — через корпоративный прокси. На компьютере можно задать оба правила для одного исполняемого файла. Остальные программы продолжат работать как раньше, если для них нет отдельных правил.

**Для пересылки трафика нужен доступ к прокси-серверу.** ProxyBridge выбирает маршрут. Поддержка TCP и UDP зависит от типа сервера. В частности, успешная проверка HTTPS поверх TCP через HTTP-прокси ничего не говорит о маршруте HTTP/3, который использует UDP.

## Платформы и версии

В [посте Open Source Friend от 27 августа 2026 года](https://t.me/open_source_friend/5921) перечислены три настольные ОС. **1 января 2027 года** проект опубликовал и первые мобильные версии. У каждой платформы своя нумерация выпусков.

| Платформа | Версия на 01.01.2027 | Как работает |
| :--- | :--- | :--- |
| Windows 10/11 x64, Windows Server 2016+ x64 | [4.4.1](https://github.com/InterceptSuite/ProxyBridge/releases/tag/v4.4.1_Windows) | Драйвер WinDivert. Правила по процессу, адресу, порту и протоколу |
| macOS 15+, Intel и Apple silicon | [4.4.0](https://github.com/InterceptSuite/ProxyBridge/releases/tag/v4.4.0_Macos) | Network Extension. С версии 4.4.0 для UDP учитывается и начальный адрес назначения. Для macOS 13 и 14 авторы рекомендуют остаться на 4.3.0 |
| Linux x86-64 и ARM64 | [4.2.1](https://github.com/InterceptSuite/ProxyBridge/releases/tag/v4.2.1_Linux) | eBPF и локальный процесс пересылки. Есть графический интерфейс GTK 3 и командная строка |
| Android 10+ | [1.0.0](https://github.com/InterceptSuite/ProxyBridge/releases/tag/v1.0.0_Android) | Через VpnService. В [разделе Apps](https://proxybridge.interceptsuite.com/docs/android-rules/) выбирают приложения, попадающие в туннель. Затем для них действуют общие правила по назначению |
| iOS и iPadOS 16+ | [1.0.0](https://github.com/InterceptSuite/ProxyBridge/releases/tag/v1.0.0_iOS) | Системный VPN-туннель. В [правиле](https://proxybridge.interceptsuite.com/docs/ios-rules/) можно указать назначение, порт и протокол. Выбора процесса в обычном клиенте нет |

На дату проверки Android-версия доступна в виде APK и через закрытое тестирование Google Play, для iPhone и iPad авторы предлагают TestFlight. Ссылки на сборки собраны на [официальной странице загрузки](https://proxybridge.interceptsuite.com/download/).

## Когда трафик действительно идёт через прокси

| Вариант | TCP | UDP |
| :--- | :--- | :--- |
| Один SOCKS5-сервер | Да, через `CONNECT` | Нужна поддержка [UDP ASSOCIATE](https://www.rfc-editor.org/rfc/rfc1928.html) на сервере и доступность его UDP-порта |
| HTTP-прокси | Да, через HTTP `CONNECT` | В Linux трафик UDP идёт напрямую |
| Цепочка прокси в настольном клиенте Linux | Да | Трафик UDP идёт напрямую |

**Важный случай.** В [ProxyBridge 4.2.1 для Linux](https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/src/ProxyBridge.c) правило `BOTH` с HTTP-прокси направит TCP на прокси, а UDP пропустит напрямую. Если прямой UDP для программы недопустим, поставь отдельное правило `Block` для UDP выше общего правила `BOTH` либо выбери совместимый SOCKS5-сервер. Блокировка UDP может нарушить работу приложения, которое не умеет переключаться на TCP.

У локального SOCKS-прокси, созданного динамической переадресацией SSH (`ssh -D`), тоже [нет поддержки UDP ASSOCIATE](https://proxybridge.interceptsuite.com/docs/linux-troubleshooting/). Он подходит для TCP. Для QUIC и HTTP/3 придётся выбрать другой вариант.

## Пример правил в Linux

В [Linux-версии](https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/README.md) eBPF обрабатывает обращения программы к сетевым сокетам. При выборе прокси соединение принимает локальный процесс ProxyBridge и передаёт его заданному серверу. Решение принимается при создании TCP-соединения или UDP-потока.

[Правила](https://proxybridge.interceptsuite.com/docs/linux-rules/) читаются сверху вниз до первого совпадения. Учитываются одновременно имя или путь к исполняемому файлу, назначение, порт и протокол. Если совпадений нет, соединение идёт напрямую. Для части служебного трафика есть системные исключения, в том числе для локального DNS-резолвера.

Для примера возьмём вымышленную программу `report-client`. Адрес `192.0.2.10` условно обозначает внутренний сервер. `Office` — имя уже добавленного прокси.

| Порядок | Процесс | Назначение | Порт | Протокол | Действие |
| ---: | :--- | :--- | ---: | :--- | :--- |
| 1 | `report-client` | `192.0.2.10` | 443 | TCP | `Direct` |
| 2 | `report-client` | `*` | 443 | TCP | `Office` |
| 3 | `report-client` | `*` | 443 | UDP | `Block` |

Для `192.0.2.10:443` по TCP срабатывает первая строка. Запрос к другому серверу, например `198.51.100.20:443`, по TCP пойдёт через `Office`, а по UDP будет заблокирован. TCP/80 под правила не попадает и остаётся прямым.

Если поднять вторую строку выше первой, запрос к внутреннему серверу тоже уйдёт через `Office`. Поэтому узкие исключения ставят выше общих правил.

**Как выбрать процесс для скрипта.** Посмотри имя процесса в журнале. Соединение может открывать интерпретатор, например `python3` или `node`. Правило с таким именем затронет и другие скрипты, которые запускаются тем же интерпретатором.

## DNS и правила по доменам

В Linux ProxyBridge узнаёт доменные имена из доступных ему DNS-ответов. Для сопоставления имён в версии 4.2.1 используются записи A и CNAME. Если приложение само выполняет запросы по DoH или DoT, имя может остаться неизвестным. Для IPv6 в этой версии укажи адрес или подсеть явно. Правило по доменному имени для IPv6 не сработает.

- **Маска домена.** В Linux маска `*.example.org` подходит для `api.example.org`. Сам домен `example.org` под неё не попадает. Чтобы охватить оба варианта, добавь в правило и корневое имя, и маску. В [Windows](https://proxybridge.interceptsuite.com/docs/windows-rules/) та же маска охватывает оба.
- **DNS via proxy.** В [настройках отдельного прокси](https://proxybridge.interceptsuite.com/docs/linux-proxy-servers/) этот флажок определяет, получит ли сервер имя хоста или IP-адрес при установке TCP-соединения. Если имя неизвестно, клиент передаст IP-адрес. Маршрут самого DNS-запроса определяется отдельно. Один флажок не гарантирует, что локальных запросов DNS не будет.

## Как проверить маршрут программы

1. В [графическом клиенте Linux](https://proxybridge.interceptsuite.com/docs/configuration-linux/) открой **Proxy → Proxy Settings → Add**. Укажи тип сервера, адрес, порт и, если нужно, учётные данные. Сохрани запись.
2. Выбери сервер и нажми **Start Test**. Тест проверяет связь с сервером напрямую из ProxyBridge. Правила выбранной программы в нём не участвуют. Для SOCKS5 отдельно проверь результат этапа `UDP ASSOCIATE`.
3. Открой **Proxy → Proxy Rules → Add** и создай правило. В поле **Action** выбери сервер по имени, `Direct` или `Block`.
4. Создай **новое соединение** из приложения. Если программа использует ранее открытое соединение, перезапусти её.
5. В **Connections** сверь имя процесса, адрес, протокол и действие. **Live Connections** показывает активные соединения через прокси. Короткий запрос может уже завершиться к моменту проверки. Если есть доступ к журналу прокси-сервера, сопоставь время и назначение запроса.

**Как избежать прямого выхода при остановке клиента.** Когда процесс ProxyBridge завершается, ядро Linux снимает привязки eBPF. Новые соединения снова идут обычным путём. Для обязательного запрета прямого выхода нужна отдельная политика межсетевого экрана. Поведение при остановке описано в [руководстве по CLI](https://proxybridge.interceptsuite.com/docs/linux-cli/).

## Установка в Linux и права доступа

По [требованиям проекта](https://proxybridge.interceptsuite.com/docs/installation-linux/) для готовых Linux-сборок нужны ядро 5.11 или новее с поддержкой eBPF и BTF, иерархия cgroup v2 и glibc 2.34+. Для графического клиента нужен GTK 3. WSL разработчики не поддерживают.

- **Debian 12+, Ubuntu 22.04+ и Arch Linux.** В архиве релиза есть установщик для systemd. Служба `proxybridge.service` работает от root, графическое окно запускается от обычного пользователя. На дату проверки в [AUR](https://aur.archlinux.org/rpc/v5/search/proxybridge?by=name) пакеты `proxybridge` и `proxybridge-bin` ещё имели версию 4.2.0-1.
- **Gentoo с OpenRC.** Для собственного ядра проверь наличие `/sys/kernel/btf/vmlinux` и cgroup v2. Штатный [установщик](https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/setup.sh) без systemd пропускает установку службы. Можно отдельно запускать профиль через CLI с правами root. Готового сценария OpenRC в установщике нет.
- **Entware.** Для ARMv7 готовой сборки в релизе нет. Чтобы управлять трафиком программ на компьютере, клиент устанавливают на этот компьютер.

> **Профили содержат пароли.** В Linux поля `Username` и `Password` [записываются](https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/profile/pb_profile.c) в [файл профиля](https://proxybridge.interceptsuite.com/docs/linux-profiles/) открытым текстом. Перед передачей файла удали из копии учётные данные. Члены группы `proxybridge` могут менять маршрутизацию и читать пароли прокси. Ограничь состав группы.

## 🔗 Связанные заметки

- [SSH — динамическая переадресация и локальный SOCKS-прокси](SSH/SSH-%D0%9F%D1%80%D0%BE%D0%B4%D0%B2%D0%B8%D0%BD%D1%83%D1%82%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE.md)
- [socat — соединение TCP и UDP, работа с прокси](socat%20%E2%80%94%20TCP-UDP%2C%20Unix-%D1%81%D0%BE%D0%BA%D0%B5%D1%82%D1%8B%2C%20TLS%20%D0%B8%20TUN.md)
- [tcpdump — диагностика трафика на сетевом интерфейсе](../Linux/Commands/tcpdump.md)

## 🔗 Источники и границы проверки

- [Пост Open Source Friend](https://t.me/open_source_friend/5921) · [репозиторий ProxyBridge](https://github.com/InterceptSuite/ProxyBridge) · [документация проекта](https://proxybridge.interceptsuite.com/docs/).
- На исходниках ProxyBridge 4.2.1 для Linux локально прошли штатные тесты [правил](https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/src/tests/rules_test.c) и [разбора DNS](https://github.com/InterceptSuite/ProxyBridge/blob/v4.2.1_Linux/Linux/src/tests/dns_test.c). Для примера с `report-client` проверены шесть случаев выбора правил, включая изменение порядка строк.
- Проверка выполнялась без загрузки eBPF и без перенаправления реального трафика. Сведения о других платформах взяты из документации и описаний выпусков.

#Network #ProxyBridge #Proxy #SOCKS5 #HTTP #TCP #UDP #Linux #OpenSource
