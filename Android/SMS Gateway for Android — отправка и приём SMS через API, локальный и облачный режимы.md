---
создал заметку: 2027-01-01T23:23:28
author: WhiteK0T
tags:
  - Android
  - SMS
  - API
  - Webhooks
  - Автоматизация
  - SelfHosted
  - OpenSource
Источник:
  - https://t.me/open_source_friend/5926
  - https://github.com/capcom6/android-sms-gateway
  - https://github.com/capcom6/android-sms-gateway/releases/tag/v1.81.1
  - https://docs.sms-gate.app/getting-started/
  - https://docs.sms-gate.app/installation/
  - https://docs.sms-gate.app/getting-started/local-server/
  - https://docs.sms-gate.app/getting-started/public-cloud-server/
  - https://docs.sms-gate.app/getting-started/private-server/
  - https://docs.sms-gate.app/features/private-server/
  - https://docs.sms-gate.app/faq/local-server/
  - https://docs.sms-gate.app/features/sending-messages/
  - https://docs.sms-gate.app/features/status-tracking/
  - https://docs.sms-gate.app/features/webhooks/
  - https://docs.sms-gate.app/getting-started/webhooks/
  - https://docs.sms-gate.app/features/multi-sim/
  - https://docs.sms-gate.app/privacy/encryption/
  - https://docs.sms-gate.app/integration/authentication/
  - https://docs.sms-gate.app/integration/api/
  - https://developer.android.com/tools/releases/platforms
  - https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/README.md
  - https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/app/build.gradle
  - https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/app/src/main/java/me/capcom/smsgateway/modules/localserver/WebService.kt
  - https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/app/src/main/java/me/capcom/smsgateway/modules/gateway/inbox/InboxUploadService.kt
  - https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/app/src/main/assets/api/swagger.json
  - https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/app/src/main/java/me/capcom/smsgateway/modules/localserver/routes/MessagesRoutes.kt
---

# 📱 SMS Gateway for Android — отправка и приём SMS через API, локальный и облачный режимы

[SMS Gateway for Android](https://github.com/capcom6/android-sms-gateway) превращает смартфон с SIM-картой в SMS-шлюз. Приложение принимает задание по HTTP API, а телефон отправляет обычное SMS через мобильного оператора. В обратную сторону шлюз может передать на твой сервер входящее сообщение или отчёт о доставке.

Например, домашний сервер заметил, что пропал доступ в интернет. Если локальная сеть, телефон и сотовая связь продолжают работать, сервер может обратиться к шлюзу по Wi-Fi и отправить тебе SMS. Для такого оповещения достаточно локального режима. Стоимость отправки и ограничения зависят от тарифа SIM-карты.

## Какой режим выбрать

В приложении есть два переключателя — **Local Server** и **Cloud Server**. Во втором случае можно использовать сервер проекта или развернуть свой. Поэтому в [документации](https://docs.sms-gate.app/getting-started/) описаны три варианта подключения.

| Вариант | Куда обращается твоя программа | Когда подходит |
| :--- | :--- | :--- |
| [Local Server](https://docs.sms-gate.app/getting-started/local-server/) | Прямо на телефон. Встроенный сервер Ktor по умолчанию слушает порт `8080` | Мониторинг или домашняя автоматизация в той же сети. Для отправки SMS через локальный API доступ в интернет не требуется |
| [Public Cloud](https://docs.sms-gate.app/getting-started/public-cloud-server/) | На `https://api.sms-gate.app/3rdparty/v1` | Задания приходят с внешнего сервера, а у телефона динамический или серый IP |
| [Private Server](https://docs.sms-gate.app/getting-started/private-server/) | На свой сервер по HTTPS с префиксом `/api/3rdparty/v1` | Нужен контроль над очередью сообщений и инфраструктурой. Для стандартного развёртывания понадобятся сервер, MySQL или MariaDB и обратный прокси |

**За CGNAT шлюз работает.** В пределах локальной сети внешний адрес не нужен. Если мониторинг работает на VPS, при CGNAT публичный IPv4 из приложения не даст прямого доступа к телефону. В облачном режиме телефон сам соединяется с сервером. Входящий порт на телефоне открывать не нужно. Другой вариант — связать VPS и телефон через VPN.

Для публичного сервера включи **Cloud Server** и нажми **Start Service**. При первом запуске выбери **Sign Up** для новой учётной записи или **Sign In** для существующей.

В режиме `Auto` приложение использует Firebase Cloud Messaging (FCM), а при его недоступности переходит на Server-Sent Events (SSE). На телефоне без сервисов Google можно выбрать `Settings → Cloud Server → Notification Channel → SSE Only`. Постоянное соединение может увеличить расход батареи.

У [своего сервера](https://docs.sms-gate.app/features/private-server/) различаются адреса для телефона и внешних приложений. В настройках **телефона** указывают путь `/api/mobile/v1`, а в **программе отправки** — `/api/3rdparty/v1`. В типовой конфигурации для push-уведомлений может использоваться публичный сервер проекта. При работе через SSE проверь, что обратный прокси пропускает события без буферизации.

## Первая проверка в локальной сети

1. Установи **`app-release.apk`** из [релиза v1.81.1](https://github.com/capcom6/android-sms-gateway/releases/tag/v1.81.1). Для этой сборки нужен [Android 6.0 или новее](https://developer.android.com/tools/releases/platforms#6.0). На [странице установки](https://docs.sms-gate.app/installation/) ещё указан Android 5.0, но в [конфигурации сборки](https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/app/build.gradle#L15-L20) и манифесте APK минимальный уровень API — `23`.
2. Разреши отправку SMS (`SEND_SMS`). Для выбора SIM-карты приложение использует `READ_PHONE_STATE`. Доступ к истории SMS для отправки оповещений не нужен. Назначение остальных разрешений указано в [README релиза](https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/README.md#L150-L158).
3. В разделе **Home** включи **Local Server** и нажми **Start Service**. Возьми локальный адрес, порт и данные для входа с экрана приложения. Для постоянной работы удобно закрепить адрес телефона на роутере.
4. На компьютере в той же доверенной сети открой `http://<IP-телефона>:8080/docs` и войди в Swagger UI. В списке **Servers** выбери **`/` (Local server)**. Перед отправкой проверь, что выбран адрес телефона. В [спецификации внутри APK](https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/app/src/main/assets/api/swagger.json) есть и публичный сервер.
5. Открой `POST /messages` и нажми **Try it out**. Для первого теста оставь в шаблоне только `phoneNumbers` с одним своим номером в международном формате и `textMessage` с коротким текстом в поле `text`. Если нужна [вторая SIM-карта](https://docs.sms-gate.app/features/multi-sim/), укажи `2` в `simNumber`. Для оповещения, которое устареет через пять минут, задай [срок действия](https://docs.sms-gate.app/features/sending-messages/) `ttl` в 300 секунд. Нажми **Execute**. Это отправит настоящее SMS.
6. Сохрани `id` из ответа и запроси состояние через `GET /messages/{id}`. Повтори проверку после блокировки экрана. Если шлюз перестал отвечать, проверь [ограничения фоновой работы](https://docs.sms-gate.app/faq/local-server/) и доступность телефона по Wi-Fi.

## Как понять, дошло ли SMS

[Ответ `202 Accepted`](https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/app/src/main/java/me/capcom/smsgateway/modules/localserver/routes/MessagesRoutes.kt#L211-L226) означает, что шлюз принял задание в очередь. Дальше ориентируйся на [состояние сообщения](https://docs.sms-gate.app/features/status-tracking/).

| Состояние | Что известно |
| :--- | :--- |
| `Pending` | Задание ждёт обработки |
| `Processed` | Приложение передало SMS в Android. Результат отправки пока неизвестен |
| `Sent` | Android подтвердил отправку через SMS-центр оператора |
| `Delivered` | Пришёл отчёт о доставке. Он не подтверждает, что человек прочитал текст |
| `Failed` | При обработке, отправке или доставке произошла ошибка |

Чтобы получать отчёты, включи `withDeliveryReport`. Доставка отчётов зависит от оператора. Если сообщение надолго осталось в `Processed`, проверь журнал телефона перед повторной отправкой. При потере подтверждения SMS могло уже уйти, а повторный запрос приведёт к дублированию.

Длинное SMS телефон делит на части. В [вебхуках](https://docs.sms-gate.app/features/webhooks/) событие `message:sent` приходит для всего сообщения, а `message:delivered` — для каждой части. Для контроля полной доставки группируй события по `messageId`, исключай повторы по `id` события и сверяй число подтверждений с `partsCount`.

## Входящие сообщения и защита доступа

> **Для постоянного шлюза лучше выделить отдельный телефон и SIM-карту.** Не подключай к автоматической пересылке личный номер, на который приходят банковские уведомления и коды входа.

- **Локальный API.** Он работает по HTTP. Не публикуй порт `8080` в интернете. Для удалённой работы используй защищённый канал. В v1.81.1 [локальный сервер](https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/app/src/main/java/me/capcom/smsgateway/modules/localserver/WebService.kt#L74-L105) поддерживает Basic и JWT. Для сервиса оповещений ограничь [права токена](https://docs.sms-gate.app/integration/authentication/) разрешением `messages:send`. Для запроса статуса добавь `messages:read`.
- **Вебхук.** Для события `sms:received` требуется `RECEIVE_SMS`. Телефон сам отправляет запрос обработчику, поэтому проверять доступность адреса нужно именно с телефона. Используй свой [HTTPS-адрес](https://docs.sms-gate.app/getting-started/webhooks/), проверяй подпись `X-Signature` и время `X-Timestamp`. Если нужны только отчёты о доставке, на получение текста входящих SMS подписываться не нужно.
- **Облачная копия входящих.** Это отдельный механизм. При включённом Cloud Server и заданной [парольной фразе](https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/README.md#L292-L295) приложение загружает полученные сообщения на сервер в зашифрованном виде, даже если ты не настраивал вебхук. Без фразы [загрузка пропускается](https://github.com/capcom6/android-sms-gateway/blob/v1.81.1/app/src/main/java/me/capcom/smsgateway/modules/gateway/inbox/InboxUploadService.kt#L45-L71). Настройка находится в `Settings → Encryption → Passphrase`.
- **Исходящие через облако.** Для защиты номеров и текста [сквозное шифрование](https://docs.sms-gate.app/privacy/encryption/) настраивают на стороне отправляющей программы. Оно действует на участке до смартфона. Дальше текст идёт через сеть оператора как обычное SMS.

## 🔗 Связанные заметки

- [SMS2Email](SMS2Email%20%E2%80%94%20%D0%BF%D0%B5%D1%80%D0%B5%D1%81%D1%8B%D0%BB%D0%BA%D0%B0%20%D0%B2%D1%85%D0%BE%D0%B4%D1%8F%D1%89%D0%B8%D1%85%20SMS%20%D0%BD%D0%B0%20email%20%D1%87%D0%B5%D1%80%D0%B5%D0%B7%20%D1%81%D0%B2%D0%BE%D0%B9%20SMTP%20%28Android%2C%20%D0%BE%D0%BF%D0%B5%D0%BD%D1%81%D0%BE%D1%80%D1%81%29%2C%20%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%B0%20%D0%B8%20%D0%B1%D0%B5%D0%B7%D0%BE%D0%BF%D0%B0%D1%81%D0%BD%D0%BE%D1%81%D1%82%D1%8C.md) — пересылка входящих SMS на почту через свой SMTP.
- [Homedroid](Homedroid%20%E2%80%94%20%D0%B4%D0%BE%D0%BC%D0%B0%D1%88%D0%BD%D0%B8%D0%B9%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BD%D0%B0%20Android%20%D0%B1%D0%B5%D0%B7%20root.md) — домашние сервисы и автоматизация на Android.
- [Frosty](Frosty%20%28Drsexo%29%20%E2%80%94%20root-%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8C%20%D0%B4%D0%BB%D1%8F%20%D1%8D%D0%BA%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D0%B8%20%D0%B1%D0%B0%D1%82%D0%B0%D1%80%D0%B5%D0%B8%20Android%20%28%D0%B7%D0%B0%D0%BC%D0%BE%D1%80%D0%BE%D0%B7%D0%BA%D0%B0%20GMS%2C%20Deep%20Doze%2C%20screen-off%29%2C%20%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%B0%20%D0%B8%20%D0%BA%D0%BE%D0%BC%D0%BF%D1%80%D0%BE%D0%BC%D0%B8%D1%81%D1%81%D1%8B.md) — как глубокий сон и ограничения сервисов Google влияют на уведомления.

## Источники и границы проверки

Тема из [поста канала «Open Source»](https://t.me/open_source_friend/5926). Код на Kotlin опубликован под лицензией Apache-2.0. 1 января 2027 года проверены [релиз v1.81.1](https://github.com/capcom6/android-sms-gateway/releases/tag/v1.81.1), его исходники и [документация API](https://docs.sms-gate.app/integration/api/). Контрольная сумма SHA-256 файла `app-release.apk` совпала с указанной на GitHub. Спецификация API внутри APK совпала с файлом из тега v1.81.1. Проверка проводилась без установки приложения на телефон и отправки SMS.

#Android #SMS #API #Webhooks #Автоматизация #SelfHosted #OpenSource
