---
создал заметку: 2027-01-01T23:06:18
author: WhiteK0T
tags:
  - Network
  - Файлы
  - SelfHosted
  - ClovaLink
  - S3
  - PostgreSQL
  - Docker
  - Бэкап
  - OpenSource
Источник:
  - https://t.me/open_source_friend/5925
  - https://github.com/ClovaLink/ClovaLink
  - https://github.com/ClovaLink/ClovaLink/releases/tag/V0.1.6
  - https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/LICENSE
  - https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/docs/wiki/Admin-Guide.md
  - https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/docs/wiki/Deployment-Guide.md
  - https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/infra/compose.yml
  - https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/backend/crates/api/src/handlers.rs
  - https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/docs/wiki/Virus-Scanning.md
  - https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/backend/crates/core/src/virus_scan.rs
  - https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/backend/crates/core/src/replication.rs
  - https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/docs/wiki/Backup-Restore.md
  - https://docs.docker.com/compose/how-tos/environment-variables/envvars-precedence/
  - https://docs.docker.com/reference/cli/docker/compose/config/
  - https://docs.docker.com/engine/network/port-publishing/
  - https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/backend/crates/api/src/main.rs
---

# 🗂️ ClovaLink — файловый сервис для организаций, обмен по ссылкам и хранение в S3

[ClovaLink](https://github.com/ClovaLink/ClovaLink) — веб-приложение с открытым кодом для хранения документов на своём сервере. На одном сервере можно создать отдельные рабочие пространства для нескольких организаций. У каждой свои пользователи, отделы, роли и настройки доступа. Сотрудники работают в браузере, а администратор может посмотреть в журнале, кто загрузил, удалил или восстановил документ.

Например, бухгалтерская фирма каждый месяц собирает акты у нескольких подрядчиков. Каждому можно выдать отдельную ссылку для загрузки, а папку с полученными документами открыть только для сотрудников нужного отдела. Чтобы отправить подрядчику подписанный акт, сотрудник создаёт другую ссылку — на скачивание.

## Как принять и передать документы

| Задача | Что выбрать в ClovaLink |
| :--- | :--- |
| Собрать документы у подрядчика | В [File Requests](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/docs/wiki/Admin-Guide.md) указать папку назначения, срок действия и при необходимости максимальное число загрузок. Подрядчику достаточно ссылки на форму |
| Отдать готовый документ | Создать [ссылку на скачивание](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/backend/crates/api/src/handlers.rs#L4436-L4450) с датой истечения. Публичный доступ зависит от политики организации |
| Работать внутри отдела | Дать сотрудникам доступ через роли и отделы. Для внутренней ссылки можно сохранить проверку прав на конкретный файл |

Для ежемесячного сбора удобно создавать отдельный запрос на каждый период. После приёма документов запрос можно закрыть вручную. Когда срок ссылки на скачивание истечёт, получить файл по ней снова не получится. Уже скачанная копия останется у получателя.

## Что происходит при загрузке

Серверная часть написана на Rust с Axum, веб-интерфейс — на React и TypeScript. PostgreSQL хранит сведения о пользователях, файлах и правах. В штатную конфигурацию также входит Redis. [Для самих файлов](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/docs/wiki/Deployment-Guide.md) можно выбрать локальный том или S3-совместимое хранилище, например AWS S3, Wasabi, Backblaze B2 или MinIO.

**Дедупликация зависит от содержимого.** При обычной загрузке сервер принимает файл во временное хранилище и вычисляет хеш BLAKE3. Если в той же организации и том же отделе уже есть активный файл с таким содержимым, [обработчик загрузки](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/backend/crates/api/src/handlers.rs#L598-L649) повторно использует существующий объект. Два одинаковых PDF с разными именами займут место одного объекта в постоянном хранилище. По сети оба PDF пройдут целиком.

**Версии зависят от политики.** Если загрузить исправленный `Акт.pdf` в ту же папку, в обычном режиме ClovaLink подберёт свободное имя, например `Акт (1).pdf`. Если политика требует версионирования, например в режиме SOX, [приложение связывает версии](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/backend/crates/api/src/handlers.rs#L625-L681) и защищает предыдущую от изменений.

**Антивирус работает в фоне.** ClovaLink передаёт задания отдельному сервису [ClamAV](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/docs/wiki/Virus-Scanning.md). Администратор задаёт типы и предельный размер файлов, а также действие при обнаружении угрозы. По умолчанию для организации указан лимит 100 МиБ. [Файл сверх лимита](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/backend/crates/core/src/virus_scan.rs#L1015-L1028) получит статус `skipped`. Это означает, что проверку пропустили. Перед раздачей документов стоит проверить результат сканирования.

## Корзина, репликация и резервные копии

> **Документы не входят в экспорт Backup & Restore.** Даже если включить раздел `file_metadata`, [в архив попадут записи о файлах](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/docs/wiki/Backup-Restore.md), ссылках и запросах на загрузку. При восстановлении ClovaLink ищет содержимое по сохранённым путям. Если объекта уже нет, из метаданных получить его нельзя.

| Что случилось | Как подготовиться |
| :--- | :--- |
| Сотрудник по ошибке удалил документ | Пока файл в корзине, его можно восстановить. Для окончательно удалённых файлов нужна отдельная копия |
| Вышло из строя основное хранилище | [Асинхронная репликация](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/backend/crates/core/src/replication.rs) копирует новые объекты во второй S3-бакет. Последние загрузки могут ещё стоять в очереди |
| Файл окончательно удалили и затем заметили ошибку | В режиме `backup` удаление не распространяется на второй бакет. В режиме `mirror` удаление последней копии объекта [также попадает в очередь репликации](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/backend/crates/api/src/handlers.rs#L2977-L3001) |
| Потеряна база PostgreSQL | Потребуется согласованная копия базы и файлов. Экспорт настроек организации и метаданных поможет заново связать записи с сохранившимися объектами |

Репликация копирует объекты в фоне. Переключение приложения на резервное хранилище нужно планировать отдельно.

**Как проверить восстановление.** Загрузи тестовый PDF, сделай резервные копии базы и хранилища, затем восстанови их на отдельном стенде. Проверь, что сотрудник нужного отдела может открыть PDF, а пользователь без прав получает отказ. Если включено [шифрование локальных файлов](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/backend/crates/api/src/main.rs#L109-L138), сохрани ключ отдельно от сервера и проверь, что с ним удалось прочитать восстановленный PDF.

## На что обратить внимание при развёртывании

На сервере с Gentoo, Debian, Ubuntu или Arch Linux при наличии Docker Engine и Compose можно использовать один и тот же [шаблон проекта](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/infra/compose.yml). Он запускает пять сервисов — веб-интерфейс, API, PostgreSQL, Redis и ClamAV. В [руководстве по развёртыванию](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/docs/wiki/Deployment-Guide.md) указаны минимум 4 ГБ оперативной памяти и от 8 ГБ для рабочей установки.

1. **Проверь итоговые настройки.** В шаблоне V0.1.6 параметры `ENVIRONMENT=development`, `CORS_DEV_MODE=true` и `REPLICATION_ENABLED=false` заданы прямо в секции `environment` сервиса `backend`. У неё [выше приоритет](https://docs.docker.com/compose/how-tos/environment-variables/envvars-precedence/), чем у `env_file`. В тесте при изменении только `.env` значение `STORAGE_TYPE` сменилось с `local` на `s3`, но режим разработки остался включённым, а репликация — выключенной. Когда из тестовой копии `compose.yml` убрали дублирующие параметры, Compose применил значения из `.env`.
2. **Ограничь доступ к службам.** Шаблон [публикует порты](https://docs.docker.com/engine/network/port-publishing/) базы данных, Redis и ClamAV на хосте. Если эти сервисы нужны только контейнерам, оставь их во внутренней сети Docker. Для доступа из интернета настрой HTTPS и список разрешённых источников CORS, замени тестовые пароли и ключи. Проверь, что демонстрационные учётные записи отключены.
3. **Зафиксируй версию.** В шаблоне образы интерфейса и API имеют тег `latest`. Поэтому Compose может скачать более новые образы даже при использовании шаблона из релиза V0.1.6. Для повторяемой установки зафиксируй проверенные образы по идентификатору содержимого (`digest`).

## 🔗 Какой файловый сервис выбрать

- [Samba](../Samba.md) — подключить общую папку по SMB в локальной сети.
- [FileBrowser Quantum](../../File-Managers/FileBrowser%20Quantum%20%28gtsteffaniak%29%20%E2%80%94%20self-hosted%20%D0%B2%D0%B5%D0%B1-%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D1%8B%D0%B9%20%D0%BC%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80%20%28%D1%84%D0%BE%D1%80%D0%BA%20filebrowser%2C%20%D0%B8%D0%BD%D0%B4%D0%B5%D0%BA%D1%81%D0%B0%D1%86%D0%B8%D1%8F%2C%20%D1%88%D0%B0%D1%80%D0%B8%D0%BD%D0%B3%2C%20OIDC-LDAP%29%2C%20%D1%87%D1%82%D0%BE%20%D1%8D%D1%82%D0%BE%20%D0%B8%20%D0%BD%D1%8E%D0%B0%D0%BD%D1%81%D1%8B.md) — открыть существующий каталог сервера через браузер.
- [AlterSend](../../Apps/AlterSend%20%E2%80%94%20%D0%BF%D0%B5%D1%80%D0%B5%D0%B4%D0%B0%D1%87%D0%B0%20%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%20%D0%B7%D0%B0%20NAT%20%D0%B8%20CGNAT%2C%20%D1%80%D0%B5%D1%82%D1%80%D0%B0%D0%BD%D1%81%D0%BB%D1%8F%D1%82%D0%BE%D1%80%D1%8B%20%D0%B8%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B5%20%D0%B0%D0%BD%D0%B0%D0%BB%D0%BE%D0%B3%D0%B8.md) — разово передать файл другому человеку, в том числе за CGNAT.
- **ClovaLink** — постоянно принимать и выдавать документы через браузер, разграничивать права отделов и вести журнал операций.

## Источники и границы проверки

Тема из [поста канала «Open Source»](https://t.me/open_source_friend/5925). Исходный код опубликован под [лицензией MIT](https://github.com/ClovaLink/ClovaLink/blob/V0.1.6/LICENSE). На 1 января 2027 года проверены [релиз V0.1.6 от 13 марта 2026 года](https://github.com/ClovaLink/ClovaLink/releases/tag/V0.1.6), его документация и исходники. Итоговые параметры Compose сверены через [`docker compose config`](https://docs.docker.com/reference/cli/docker/compose/config/) без запуска контейнеров. Обмен файлами, сканирование и аварийное восстановление описаны по документации и коду.

#Network #Файлы #SelfHosted #ClovaLink #S3 #PostgreSQL #Docker #Бэкап #OpenSource
