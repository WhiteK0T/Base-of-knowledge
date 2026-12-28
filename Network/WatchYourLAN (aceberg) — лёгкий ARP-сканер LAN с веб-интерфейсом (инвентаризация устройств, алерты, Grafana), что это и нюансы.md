---
создал заметку: 2026-07-25T04:25:00
author: WhiteK0T
tags:
  - Сеть
  - Мониторинг
  - LAN
  - ARP
  - SelfHosted
  - Go
  - Безопасность
  - Инструменты
Источник:
  - https://t.me/open_source_friend/5786
  - https://github.com/aceberg/WatchYourLAN
  - https://github.com/aceberg/WatchYourLAN/releases/tag/2.1.4
  - https://docs.docker.com/engine/network/drivers/host/
---

# 🛰️ WatchYourLAN — лёгкий сканер устройств в локальной сети с веб-GUI

**[WatchYourLAN](https://github.com/aceberg/WatchYourLAN)** (WYL) — лёгкий сканер на Go для инвентаризации собственной локальной сети. Веб-интерфейс показывает IP- и MAC-адреса, имя, производителя сетевого адаптера и время последнего обнаружения. WYL ведёт историю присутствия, уведомляет о новых устройствах и отдаёт данные для Grafana через Prometheus или InfluxDB 2. Лицензия MIT.

На 28 декабря 2026 года последний [релиз 2.1.4](https://github.com/aceberg/WatchYourLAN/releases/tag/2.1.4) вышел 10 сентября 2025 года. В нём появились документация Swagger по адресу `/swagger/index.html`, ручной повторный опрос, групповое удаление записей и Wake-on-LAN.

## Как читать список устройств

WYL периодически запускает [arp-scan](https://manpages.debian.org/trixie/arp-scan/arp-scan.1.en.html) и сопоставляет ответы **по MAC-адресу**. ARP работает в пределах канального сегмента сети IPv4. Для гостевой сети или отдельной VLAN нужен доступ к соответствующему сегменту на уровне L2. Одного маршрута к подсети недостаточно. Несколько доступных интерфейсов указываются в `IFACES` через пробел. [Примеры для VLAN](https://github.com/aceberg/WatchYourLAN/blob/2.1.4/docs/VLAN_ARP_SCAN.md) есть у автора.

| Что произошло | Что покажет WYL |
| :--- | :--- |
| Впервые появился MAC, которого нет в базе | Создаст карточку, запишет предупреждение в журнал и при настроенном канале отправит уведомление |
| DHCP выдал тому же MAC новый IP | Обновит адрес в существующей карточке |
| Устройство пропустило опрос | Отметит его как offline. Время последнего обнаружения сохранится |
| Устройство снова ответило с прежним MAC | Вернёт статус online без повторного уведомления о новом устройстве |

> [!tip] Как проверить незнакомый MAC
> Сверь время появления и адрес со списком клиентов точки доступа и арендой DHCP на роутере. У телефона может измениться [частный адрес Wi-Fi](https://support.apple.com/en-us/102509). Один физический компьютер с Ethernet и Wi-Fi тоже может иметь две карточки. Если сразу пропала целая группа устройств, сначала проверь интерфейс и ошибки `arp-scan` в журнале.

## ⚙️ Быстрый старт с Docker Compose

**У панели и API нет встроенной аутентификации.** По умолчанию WYL слушает `0.0.0.0:8840`. В [сетевом режиме host](https://docs.docker.com/engine/network/drivers/host/) контейнер использует сеть хоста, поэтому настройка `ports` не ограничит доступ. В примере сам WYL привязан к `127.0.0.1`.

<details><summary>compose.yaml для Docker Engine на Linux</summary>

```yaml
services:
  wyl:
    image: aceberg/watchyourlan:2.1.4
    network_mode: host
    restart: unless-stopped
    environment:
      HOST: "127.0.0.1"
      PORT: "8840"
      IFACES: "enp3s0"
      TZ: "Etc/UTC"
    volumes:
      - ./wyl-data:/data/WatchYourLAN
```

</details>

1. Сохрани файл как `compose.yaml` в отдельном каталоге. Замени `enp3s0` на имя интерфейса своей LAN и при необходимости `Etc/UTC` на местный часовой пояс.
2. Проверь конфигурацию командой `docker compose config` и запусти сервис через `docker compose up -d`. В журнале `docker compose logs wyl` проверь адрес панели и отсутствие ошибок доступа к интерфейсу.
3. Открой [панель на этом компьютере](http://127.0.0.1:8840). Для удалённого сервера используй [локальный проброс порта через SSH](SSH/SSH-%D0%92%D0%B8%D0%B7%D1%83%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE%20%D0%BF%D0%BE%20%D1%82%D1%83%D0%BD%D0%BD%D0%B5%D0%BB%D1%8F%D0%BC.md). Если панель нужна нескольким пользователям, у автора есть [пример с ForAuth](https://github.com/aceberg/WatchYourLAN/blob/2.1.4/docker-compose-auth.yml). При такой схеме закрой прямой доступ к порту WYL в обход авторизации.
4. Дождись первого опроса и подпиши знакомые устройства. Затем настрой уведомления. На пустой базе каждый обнаруженный MAC считается новым.

В каталоге `./wyl-data` сохраняются настройки `config_v2.yaml` и база SQLite `scan.db`. Если потерять базу и начать заново, все устройства опять будут новыми. Для простой резервной копии останови сервис, скопируй весь каталог и запусти сервис снова. Не публикуй этот каталог — в нём могут быть адреса устройств и токены уведомлений.

## Настройки, история и уведомления

Настройки можно менять через интерфейс, YAML или переменные окружения. В YAML имена пишутся строчными буквами. При запуске [переменные окружения имеют приоритет](https://github.com/aceberg/WatchYourLAN/blob/2.1.4/backend/internal/conf/read.go) над одноимёнными значениями файла. Если после перезапуска вернулось старое имя интерфейса, проверь `IFACES` в Compose.

| Параметр | По умолчанию | Назначение |
| :--- | :--- | :--- |
| `TIMEOUT` | 120 секунд | Пауза между опросами. [Планировщик](https://github.com/aceberg/WatchYourLAN/blob/2.1.4/backend/internal/routines/scan-routine.go) проверяет время раз в минуту, поэтому значение 10 не даст опрос каждые 10 секунд |
| `TRIM_HIST` | 48 часов | Срок хранения истории. [Очистка](https://github.com/aceberg/WatchYourLAN/blob/2.1.4/backend/internal/routines/trim-history.go) запускается раз в час и оставляет карточки устройств |
| `USE_DB` | `sqlite` | Для PostgreSQL выбери `postgres` и задай `PG_CONNECT`. При ошибке подключения WYL [переключается на SQLite](https://github.com/aceberg/WatchYourLAN/blob/2.1.4/backend/internal/gdb/start.go), поэтому проверь журнал |
| `SHOUTRRR_URL` | Пусто | Адрес доставки уведомлений через [Shoutrrr](https://nicholas-fedor.github.io/shoutrrr/) в Telegram, Discord, Ntfy, Gotify, Matrix, почту или вебхук |
| `PROMETHEUS_ENABLE` | `false` | Включает `/metrics`. При выключенной интеграции этот адрес возвращает HTTP 404 |
| `INFLUX_ENABLE` | `false` | Включает отправку в InfluxDB 2. Нужны адрес, организация, bucket и токен |

С версии [2.1.3](https://github.com/aceberg/WatchYourLAN/blob/2.1.4/CHANGELOG.md) история всегда хранится в базе. Старый параметр `HIST_IN_DB` больше не нужен.

**Почему в Grafana пока нет нового устройства.** При первом обнаружении WYL создаёт карточку. Историю и [метрику `watch_your_lan_up`](https://github.com/aceberg/WatchYourLAN/blob/2.1.4/backend/internal/prometheus/prometheus.go) он записывает при следующем сравнении с базой. Значение `1` означает, что устройство ответило, `0` — что его не было в результатах опроса. Для повторной проверки можно сохранить настройки в **Config → Scan settings**.

**Что уходит во внешний сервис.** [Уведомление](https://github.com/aceberg/WatchYourLAN/blob/2.1.4/backend/internal/notify/shout.go) включает имя машины с WYL, DNS-имя обнаруженного устройства, IP, MAC, производителя и интерфейс. Если эти сведения должны оставаться в сети, выбери локальный получатель. В метках Prometheus тоже есть IP и MAC.

## 🖥️ Установка без Docker

В [релизе](https://github.com/aceberg/WatchYourLAN/releases/tag/2.1.4) есть пакеты DEB, RPM, APK для Alpine Linux и архивы `.tar.gz`. Для запуска нужны `arp-scan`, данные часовых поясов и право отправлять сырые сетевые пакеты. Сервис из архива для systemd использует каталог `/etc/watchyourlan/`. Перед первым запуском ограничь адрес прослушивания панели.

| Система | Вариант установки |
| :--- | :--- |
| Debian / Ubuntu | Пакет `.deb` из релиза, зависимости `arp-scan` и `tzdata` через APT. Для службы используется systemd |
| Gentoo | Архив под архитектуру хоста, [net-analyzer/arp-scan](https://packages.gentoo.org/packages/net-analyzer/arp-scan) и `sys-libs/timezone-data` через Portage. Для OpenRC понадобится отдельный сценарий запуска |
| Arch Linux | Архив из релиза, [arp-scan](https://archlinux.org/packages/extra/x86_64/arp-scan/) и `tzdata` через pacman. В архиве есть служба systemd |
| Entware | В основных индексах [armv7sf-k3.2](https://bin.entware.net/armv7sf-k3.2/) и [aarch64-k3.10](https://bin.entware.net/aarch64-k3.10/) на 28.12.2026 есть `arp-scan`, `arp-scan-database` и `zoneinfo-all`. Пакета WatchYourLAN в них нет. Наличие ARM-архива у автора ещё не подтверждает совместимость с прошивкой роутера |
| Windows | Для наблюдения за LAN удобнее выделить Linux-хост в нужном сегменте и открывать панель из браузера |

## Что проверено

Бинарник Linux amd64 из релиза 2.1.4 запущен с временной SQLite и заглушкой `arp-scan`. Два разных MAC дали два предупреждения в журнале. Возвращение устройства после пропущенного опроса сохранило его карточку без нового предупреждения. Проверены сохранение базы при перезапуске, история, Swagger и включение `/metrics`. Файл Compose проверен через `docker compose config`. Контейнер и установка на роутер не тестировались, реальная сеть не опрашивалась, внешние уведомления не отправлялись.

## 🔗 Связанные заметки

- [NetWatch — анализ сетевого трафика в терминале](NetWatch.md)
- [Portpal — какие процессы слушают локальные порты](Portpal%20%28wisher567%29%20%E2%80%94%20GUI-%D0%B4%D1%8D%D1%88%D0%B1%D0%BE%D1%80%D0%B4%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D1%85%20%D0%BF%D0%BE%D1%80%D1%82%D0%BE%D0%B2%20%D1%81%20kill%20%D0%B2%20%D0%BE%D0%B4%D0%B8%D0%BD%20%D0%BA%D0%BB%D0%B8%D0%BA%20%28Tauri%29%2C%20%D1%87%D1%82%D0%BE%20%D1%8D%D1%82%D0%BE%20%D0%B8%20%D0%BF%D0%BE%D1%87%D0%B5%D0%BC%D1%83%20%D1%81%20%D0%BE%D0%B3%D0%BE%D0%B2%D0%BE%D1%80%D0%BA%D0%B0%D0%BC%D0%B8.md)
- [IPTables — ограничение доступа к веб-интерфейсу](IPTables.md)

## 🔗 Ссылки

- [Репозиторий WatchYourLAN](https://github.com/aceberg/WatchYourLAN) · [Образ на Docker Hub](https://hub.docker.com/r/aceberg/watchyourlan) · [Справочник API](https://github.com/aceberg/WatchYourLAN/blob/2.1.4/docs/API.md)
- [Исходный пост @open_source_friend](https://t.me/open_source_friend/5786)

#Сеть #Мониторинг #LAN #ARP #SelfHosted #Go #Безопасность #Инструменты
