---
создал заметку: 2027-01-02T02:18:09
author: WhiteK0T
tags:
  - Backup
  - GoBackup
  - Linux
  - SQLite
  - PostgreSQL
  - S3
  - OpenSource
Источник:
  - https://t.me/open_source_friend/5947
  - https://github.com/gobackup/gobackup
  - https://github.com/gobackup/gobackup/releases/tag/v3.1.2
  - https://gobackup.github.io/configuration
  - https://gobackup.github.io/schedule
  - https://gobackup.github.io/configuration/databases/sqlite
  - https://gobackup.github.io/configuration/storages
  - https://github.com/gobackup/gobackup/blob/v3.1.2/model/model.go
  - https://github.com/gobackup/gobackup/blob/v3.1.2/storage/cycler.go
---

# GoBackup — резервное копирование баз данных и файлов по расписанию

[GoBackup](https://github.com/gobackup/gobackup) — утилита на Go для резервного копирования приложений. Например, у интернет-магазина заказы хранятся в базе данных, а счета и фотографии товаров лежат на диске. GoBackup может по расписанию выгрузить базу, собрать выбранные файлы в тот же архив, сохранить копии на диске и в S3 и отправить уведомление.

В конфигурации YAML одно задание называется **моделью** (`model`). У каждой модели свои источники, расписание, формат архива и места хранения. Запустить задание можно вручную, через встроенный планировщик или из веб-интерфейса.

**Главное при проверке копии — восстановить данные в отдельное место.** В тесте с неверным путём к SQLite программа успешно создала архив с пустой базой. Во втором тесте отсутствовал один из каталогов, а задание тоже завершилось успешно. Ниже есть пример, который проверяет строку заказа и содержимое файла после восстановления.

На **2 января 2027 года** проверена [версия 3.1.2](https://github.com/gobackup/gobackup/releases/tag/v3.1.2) от 27 декабря 2026 года. Лицензия — [MIT](https://github.com/gobackup/gobackup/blob/v3.1.2/LICENSE).

## Что попадает в резервную копию

| Часть задания | Что настраивается |
| --- | --- |
| [Базы данных](https://github.com/gobackup/gobackup/blob/v3.1.2/database/base.go#L58-L92) | PostgreSQL, MySQL, MariaDB, SQLite, Redis, MongoDB, SQL Server, InfluxDB 2, etcd и Firebird. Для каждой базы указываются тип и параметры подключения. |
| [Файлы](https://gobackup.github.io/configuration/archive) | `archive.includes` задаёт файлы и каталоги, `archive.excludes` исключает кэш, временные файлы и другие ненужные данные. |
| [Упаковка](https://github.com/gobackup/gobackup/blob/v3.1.2/compressor/base.go) | Внешний архив tar, при необходимости со сжатием gzip, xz, zstd или другим поддерживаемым форматом. Отдельно включаются шифрование и разбиение на части. |
| [Хранилища](https://gobackup.github.io/configuration/storages) | Локальный диск, SFTP, SCP, FTP, WebDAV, Amazon S3, MinIO, Cloudflare R2, Backblaze B2, Google Cloud Storage, Azure Blob, Aliyun OSS и другие. |
| [Уведомления](https://gobackup.github.io/configuration/notifiers) | Можно отдельно уведомлять об успехе и ошибке через почту, Telegram, Slack, Discord, вебхук или Healthchecks. |

[Порядок действий](https://github.com/gobackup/gobackup/blob/v3.1.2/model/model.go#L67-L109) важен для восстановления. Сначала GoBackup выгружает базы, затем собирает файлы во внутренний `archive.tar`, упаковывает результат, при необходимости шифрует его и делит на части. Готовый набор отправляется в хранилища.

За время между выгрузкой базы и чтением файлов приложение может изменить или удалить счёт. В результате в базе останется ссылка на файл, которого нет в архиве. Если эти данные должны соответствовать одному моменту времени, заранее согласовать выгрузку с приложением, например временно приостановить запись. После восстановления проверить несколько связей между записями и файлами.

Для PostgreSQL [логический дамп](https://www.postgresql.org/docs/current/backup-dump.html) отражает состояние базы на начало выгрузки. Для восстановления на конкретную секунду между копиями (PITR) нужны [базовая физическая копия и непрерывный архив WAL](https://www.postgresql.org/docs/current/continuous-archiving.html). Этот сценарий разобран в заметке о [Databasus](Databasus%20%E2%80%94%20self-hosted%20%D0%B1%D1%8D%D0%BA%D0%B0%D0%BF%D1%8B%20PostgreSQL%20%D1%81%20PITR%20%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%BE%D0%B9%20%D0%B2%D0%BE%D1%81%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F%20%28%D0%B0%20%D1%82%D0%B0%D0%BA%D0%B6%D0%B5%20MySQL%2C%20MariaDB%2C%20MongoDB%29.md).

## Подготовка к запуску

В [релизе](https://github.com/gobackup/gobackup/releases/tag/v3.1.2) есть архивы для Linux и macOS под amd64 и arm64. Выбрать сборку под архитектуру системы, сверить SHA-256 по `gobackup_3.1.2_checksums.txt`, распаковать и поместить исполняемый файл `gobackup` в каталог из `PATH`. Есть [вариант с Docker](https://gobackup.github.io/docker).

GoBackup вызывает внешние программы. Для PostgreSQL нужны [pg_dump или pg_dumpall](https://github.com/gobackup/gobackup/blob/v3.1.2/database/postgresql.go#L107-L180), для MySQL — [mysqldump](https://github.com/gobackup/gobackup/blob/v3.1.2/database/mysql.go#L118-L130), для SQLite — [sqlite3](https://github.com/gobackup/gobackup/blob/v3.1.2/database/sqlite.go). Проверить их доступность от имени пользователя, который запускает задание. В контейнере проверить также пути к данным, права на каталоги и версию клиента СУБД.

Для примера ниже нужны Bash, GNU tar, gzip, утилиты coreutils, `cmp` из diffutils и клиент SQLite.

| Система | Пакет с клиентом SQLite | Как запускать по расписанию |
| --- | --- | --- |
| Debian / Ubuntu | [sqlite3](https://packages.debian.org/trixie/sqlite3) через APT | Служба systemd с планировщиком GoBackup или таймер systemd для разового запуска |
| Arch Linux | [sqlite](https://archlinux.org/packages/core/x86_64/sqlite/) через pacman | Служба или таймер systemd |
| Gentoo | [dev-db/sqlite](https://packages.gentoo.org/packages/dev-db/sqlite) через Portage | Служба OpenRC для процесса на переднем плане или отдельное задание cron |

В выпуске нет отдельной сборки для Entware. Для роутера практичный вариант — сохранять нужные данные на доступный сервер и запускать GoBackup там. Для доставки файлов на сервер подойдёт [rsync](../Linux/Commands/rsync.md).

## Практика — копия SQLite и файлов с проверкой восстановления

В примере есть один заказ, текстовый счёт и временный файл. Задание должно сохранить заказ и счёт, пропустить кэш и оставить две последние копии. Для наглядности все данные хранятся во временном каталоге одного компьютера. В рабочей системе хотя бы одна копия должна пережить потерю этого компьютера.

**Шаг 1.** Сохранить следующий YAML в новом каталоге под именем `gobackup.yml`. Оставить `$LAB` как есть. Переменную задаёт блок Bash на втором шаге. Не запускать эту конфигурацию отдельно без `$LAB`. Веб-интерфейс отключён.

<details><summary>gobackup.yml — база shop, каталог uploads и две локальные копии</summary>

```yaml
web:
  enabled: false

models:
  demo:
    schedule:
      cron: "15 2 * * *"
    databases:
      shop:
        type: sqlite
        path: "$LAB/shop.sqlite3"
    archive:
      includes:
        - uploads
      excludes:
        - uploads/cache
    compress_with:
      type: tgz
    storages:
      disk:
        type: local
        path: "$LAB/backups"
        keep: 2
```

</details>

**Шаг 2.** Открыть терминал в каталоге с YAML и выполнить блок целиком от обычного пользователя. Это команды штатного CLI для Linux. Они создают отдельный каталог данных и состояния GoBackup, выполняют одну копию и восстанавливают её в пустой каталог `restore`. Временная база содержит только тестовые данные. В этом опыте нет сетевых хранилищ и паролей.

<details><summary>Bash — создать тестовые данные, выполнить копирование и проверить восстановленную базу и файл</summary>

```bash
(
  set -euo pipefail
  umask 077
  LAB=$(mktemp -d /tmp/gobackup-demo.XXXXXXXX)
  export LAB GOBACKUP_DIR="$LAB/state"
  printf 'Каталог проверки — %s\n' "$LAB"
  cp gobackup.yml "$LAB/"
  cd "$LAB"
  mkdir -p uploads/cache restore
  printf '%s\n' 'Счёт 42' > uploads/invoice.txt
  printf '%s\n' 'cache' > uploads/cache/tmp.txt
  sqlite3 -bail shop.sqlite3 "CREATE TABLE orders(id INTEGER PRIMARY KEY, total INTEGER);
    INSERT INTO orders VALUES(42, 900);"

  test -s shop.sqlite3
  test -s uploads/invoice.txt
  gobackup perform --config "$LAB/gobackup.yml" --model demo

  archives=(backups/*.tar.gz)
  test "${#archives[@]}" -eq 1
  test -s "${archives[0]}"
  tar -xzf "${archives[0]}" -C restore
  tar -xf restore/demo/archive.tar -C restore
  sqlite3 -bail restore/shop.sqlite3 < restore/demo/sqlite/shop/shop.sql

  test "$(sqlite3 restore/shop.sqlite3 'PRAGMA integrity_check;')" = ok
  test "$(sqlite3 restore/shop.sqlite3 'SELECT id, total FROM orders;')" = '42|900'
  cmp uploads/invoice.txt restore/uploads/invoice.txt
  test ! -e restore/uploads/cache/tmp.txt
  printf '%s\n' 'OK — база и файл восстановлены, кэш исключён'
)
```

</details>

При успехе последняя строка — `OK — база и файл восстановлены, кэш исключён`. Путь к временному каталогу выводится в начале. После проверки его можно удалить.

Внешний архив `.tar.gz` содержит два вида данных.

- `demo/sqlite/shop/shop.sql` — SQL-дамп. В пути `demo` обозначает модель, `sqlite` — тип источника, `shop` — имя источника. Имя SQL-файла взято из имени базы. Дамп загружается в новую базу `restore/shop.sqlite3`.
- `demo/archive.tar` — вложенный архив файлов. В примере он распаковывается в тот же `restore`. Для рабочих копий сначала просмотреть состав, особенно если использовались абсолютные пути. Восстанавливать в пустой каталог без прав суперпользователя и без сохранения абсолютных путей.

[PRAGMA integrity_check](https://sqlite.org/pragma.html#pragma_integrity_check) проверяет внутреннюю целостность SQLite. Даже у пустой базы она может быть в порядке. Поэтому пример дополнительно ищет заказ № 42 на сумму 900, сравнивает содержимое счёта через `cmp` и проверяет отсутствие кэша.

## Как добавить второе хранилище S3

Для постоянного задания выбрать отдельные пути для источников, временных файлов и копий. Внутри `models.demo.storages` рядом с `disk` можно добавить блок `remote` с отдельным лимитом копий. Сохранить одинаковый отступ перед `remote` и `disk`.

<details><summary>Фрагмент YAML для второго хранилища — S3-совместимый сервис</summary>

```yaml
remote:
  type: s3
  endpoint: "$S3_ENDPOINT"
  region: "$S3_REGION"
  bucket: "$S3_BUCKET"
  path: demo/
  access_key_id: "$S3_ACCESS_KEY_ID"
  secret_access_key: "$S3_SECRET_ACCESS_KEY"
  keep: 14
```

</details>

[Настройки S3](https://github.com/gobackup/gobackup/blob/v3.1.2/storage/s3.go#L197-L252) зависят от провайдера. Для `S3_ENDPOINT` указать HTTPS-адрес сервиса, для `S3_BUCKET` — имя бакета. Проверить регион и требуемый способ адресации бакета. Для каждого задания удобно выделить собственный префикс, например `demo/`.

GoBackup [подставляет переменные окружения](https://github.com/gobackup/gobackup/blob/v3.1.2/config/config.go#L184-L197) и может читать `.env` рядом с конфигурацией. Секреты хранить вне Git, ограничить доступ к ним пользователем службы. Перед первым запуском проверить, что все переменные заданы. Для испытания использовать отдельный бакет или префикс с тестовыми данными.

При нескольких получателях [GoBackup пробует каждый из них](https://github.com/gobackup/gobackup/blob/v3.1.2/storage/base.go#L170-L194) и возвращает ошибку, если хотя бы одна отправка не удалась. В тесте при отказе S3 с HTTP `403` команда завершилась с кодом `1`, а локальная копия сохранилась. При восстановлении важно проверять дату и содержимое копии именно в том хранилище, которое останется доступно после сбоя.

## Расписание и хранение копий

- **Разовый запуск.** `gobackup perform` выполняет задания сразу. Без выбора модели будут запущены все модели из конфигурации. В примере явно выбраны файл и модель `demo`.
- **Встроенный планировщик.** `gobackup run` остаётся на переднем плане и подходит для запуска под управлением службы. `gobackup start` запускает фоновый процесс. В [расписании](https://gobackup.github.io/schedule) из примера указано 02:15 каждый день по [локальному времени процесса](https://github.com/gobackup/gobackup/blob/v3.1.2/scheduler/scheduler.go#L65-L104). Для контейнера проверить часовой пояс.
- **Внешнее расписание.** Если разовый запуск уже вызывает cron или таймер systemd, второй планировщик для того же задания не нужен.
- **Ротация.** `keep: 2` означает две последние учтённые копии в конкретном хранилище. При ручных запусках они могут быть созданы в один день. [Значение 0](https://github.com/gobackup/gobackup/blob/v3.1.2/storage/cycler.go#L44-L112) отключает удаление по количеству. Для локального хранилища сохранять каталог состояния GoBackup между запусками.
- **Контроль.** Помимо ошибок отслеживать возраст последней копии и отсутствие ожидаемого запуска. Если сервер выключен, отправить своё уведомление об ошибке он не сможет.

При обновлении до [3.1.2](https://github.com/gobackup/gobackup/releases/tag/v3.1.2) учесть изменение ротации. Если удаление старых копий не удалось, программа повторит попытку при следующем запуске. После возврата прав на удаление могут сразу исчезнуть все учтённые копии сверх лимита. Для долгосрочного хранения выделить независимое место с отдельными правилами доступа.

## Веб-интерфейс и шифрование

В режиме `run` веб-интерфейс [по умолчанию включён](https://github.com/gobackup/gobackup/blob/v3.1.2/config/config.go#L227-L236) на `0.0.0.0:2703`. Через него доступны список копий, журнал и запуск задания. Если панель не нужна, оставить `web.enabled` выключенным, как в примере. Для локального доступа ограничить `web.host` адресом `127.0.0.1` и задать **оба** параметра — `web.username` и `web.password`.

С версии 3.1.2 [Basic Auth защищает и маршруты API](https://github.com/gobackup/gobackup/blob/v3.1.2/web/api.go#L90-L131). Адреса `/status` и `/metrics` по-прежнему доступны без пароля. Не выставлять панель в интернет. При удалённом администрировании использовать защищённый канал.

Сжатие `tgz` не скрывает содержимое. [Встроенное шифрование OpenSSL](https://gobackup.github.io/configuration/encryptor/openssl) включается отдельно. В [реализации 3.1.2](https://github.com/gobackup/gobackup/blob/v3.1.2/encryptor/openssl.go) пароль передаётся дочернему процессу в аргументах, а при ошибке команда с аргументами может попасть в журнал и уведомление. [Документация OpenSSL](https://docs.openssl.org/3.5/man1/openssl-passphrase-options/) предупреждает о видимости паролей в списке процессов. Ограничить доступ к журналам, хранить секрет восстановления отдельно от архива и проверить расшифровку на другой машине.

## Что показал тест GoBackup 3.1.2

Официальная сборка Linux amd64 после сверки SHA-256 запускалась в изолированной среде с SQLite 3.54.1 и GNU tar 1.35.

| Сценарий | Результат |
| --- | --- |
| Восстановление тестовой копии | Целостность базы подтверждена, запись заказа и файл совпали, кэш пропущен. |
| Три запуска с разными именами архивов и `keep: 2` | Остались две последние копии. |
| Ошибка в пути к SQLite | [Клиент SQLite](https://www.sqlite.org/cli.html) создал пустую базу. В дампе не было таблиц, код завершения GoBackup — `0`. |
| Один из двух каталогов отсутствует | В архив попал только доступный каталог, код завершения — `0`. С GNU tar GoBackup [использует опцию игнорирования ошибок чтения](https://github.com/gobackup/gobackup/blob/v3.1.2/archive/archive.go#L39-L58). |
| Локальная копия и имитатор S3 | Архивы совпали побайтно. При отказе второго хранилища осталась локальная копия. |
| Планировщик и веб-интерфейс | С сокращённым тестовым интервалом созданы две копии. С заданными логином и паролем панель и API без авторизации вернули `401`, API с авторизацией — `200`. Для статуса и метрик пароль не потребовался. |

Реальные облачные хранилища, шифрование, внешние уведомления и другие СУБД в этом тесте не использовались. В рабочей системе перед запуском стоит проверить доступность источников и наличие ожидаемых таблиц. После запуска периодически восстанавливать контрольные записи и файлы на чистом стенде и измерять время до запуска приложения.

## 🔗 Связанные заметки и источники

- [TeleDrive — резервное копирование файлов в приватный канал Telegram](TeleDrive%20%28Mahmud0808%29%20%E2%80%94%20%D1%80%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D0%BE%D0%B5%20%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%20%D0%B2%20%D0%BF%D1%80%D0%B8%D0%B2%D0%B0%D1%82%D0%BD%D1%8B%D0%B9%20%D0%BA%D0%B0%D0%BD%D0%B0%D0%BB%20Telegram.md)
- [PostgreSQL — устройство, резервное копирование и репликация](../%D0%A1%D0%A3%D0%91%D0%94/Postgres/PostgreSQL%20%E2%80%94%20%D0%BE%D0%BF%D0%BE%D1%80%D0%BD%D0%B0%D1%8F%20%D0%B7%D0%B0%D0%BC%D0%B5%D1%82%D0%BA%D0%B0%20%28%D0%B0%D1%80%D1%85%D0%B8%D1%82%D0%B5%D0%BA%D1%82%D1%83%D1%80%D0%B0%20MVCC-WAL%2C%20%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B0%2C%20%D1%80%D0%BE%D0%BB%D0%B8%2C%20%D1%82%D0%B8%D0%BF%D1%8B%2C%20%D0%B8%D0%BD%D0%B4%D0%B5%D0%BA%D1%81%D1%8B%2C%20EXPLAIN%2C%20%D0%B1%D1%8D%D0%BA%D0%B0%D0%BF%2C%20%D1%80%D0%B5%D0%BF%D0%BB%D0%B8%D0%BA%D0%B0%D1%86%D0%B8%D1%8F%29.md)
- [Btrfs — снимки подтомов и перенос данных](../Linux/Filesystems/Btrfs%20%E2%80%94%20%D1%81%D0%BE%D0%B2%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F%20CoW-%D0%A4%D0%A1%20%28%D0%BF%D0%BE%D0%B4%D1%82%D0%BE%D0%BC%D0%B0%2C%20%D1%81%D0%BD%D0%B0%D0%BF%D1%88%D0%BE%D1%82%D1%8B%2C%20RAID%29%20%E2%80%94%20%D0%BF%D1%80%D0%B0%D0%BA%D1%82%D0%B8%D0%BA%D0%B0%20%D0%B8%20%D1%83%D1%81%D1%82%D1%80%D0%BE%D0%B9%D1%81%D1%82%D0%B2%D0%BE.md)
- [Пост Open Source Friend](https://t.me/open_source_friend/5947) · [Репозиторий GoBackup](https://github.com/gobackup/gobackup) · [Документация](https://gobackup.github.io/configuration) · [Изменения в 3.1.2](https://github.com/gobackup/gobackup/releases/tag/v3.1.2)

#Backup #GoBackup #Linux #SQLite #PostgreSQL #S3 #OpenSource
