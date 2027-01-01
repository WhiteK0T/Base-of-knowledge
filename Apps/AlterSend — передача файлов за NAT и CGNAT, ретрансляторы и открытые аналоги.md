---
создал заметку: 2027-01-01T18:47:32
author: WhiteK0T
tags:
  - Приложения
  - Файлы
  - P2P
  - NAT
  - CGNAT
  - OpenSource
  - SelfHosted
  - AlterSend
Источник:
  - https://t.me/open_source_friend/5918
  - https://github.com/denislupookov/altersend
  - https://github.com/denislupookov/altersend/releases/tag/v2.2.0
  - https://altersend.com/
  - https://altersend.com/download
  - https://github.com/denislupookov/altersend/blob/v2.2.0/docs/architecture.md
  - https://github.com/denislupookov/altersend/blob/v2.2.0/packages/domain/src/constants/transfer.ts
  - https://github.com/denislupookov/altersend/blob/v2.2.0/packages/domain/src/relay/relayLimit.ts
  - https://github.com/denislupookov/altersend/blob/v2.2.0/packages/core/src/worklet/transfer/control-validation.ts
  - https://altersend.com/self-host/setup
  - https://altersend.com/self-host
  - https://github.com/denislupookov/altersend/blob/v2.2.0/docs/keep-files-online.md
  - https://www.rfc-editor.org/rfc/rfc6598.html
  - https://www.rfc-editor.org/rfc/rfc1918.html
  - https://www.rfc-editor.org/rfc/rfc6888.html
  - https://github.com/denislupookov/altersend/blob/v2.2.0/packages/locales/src/locales/ru-RU/common.json
  - https://github.com/schlagmichdoch/PairDrop
  - https://github.com/schollz/croc
  - https://github.com/magic-wormhole/magic-wormhole
  - https://magic-wormhole.readthedocs.io/en/latest/welcome.html
  - https://apps.gnome.org/Warp/
  - https://help.gnome.org/warp/details-glossary.html
  - https://github.com/syncthing/syncthing
  - https://docs.syncthing.net/users/relaying.html
  - https://github.com/localsend/localsend
  - https://github.com/holepunchto/hyperdht
  - https://github.com/denislupookov/altersend/blob/v2.2.0/packages/locales/src/locales/ru-RU/send.json
  - https://aur.archlinux.org/packages/altersend-bin
  - https://archlinux.org/packages/extra/x86_64/warp/
---

# AlterSend — передача файлов за NAT и CGNAT, ретрансляторы и открытые аналоги

**AlterSend может передавать файлы, даже если у обоих устройств серые IPv4-адреса и оба провайдера используют CGNAT.** Покупать белый IP у провайдера и пробрасывать порт на домашнем роутере для обычной передачи не нужно. Удастся ли передать файл напрямую, зависит от обеих сетей. Если прямой путь недоступен, приложения могут обмениваться зашифрованными данными через [ретранслятор](https://github.com/denislupookov/altersend/blob/v2.2.0/docs/architecture.md#relay-fallback).

**При прямом соединении между приложениями лимита на размер файла нет.** На бесплатном тарифе для штатного ретранслятора и скачивания в браузере действует [лимит 1 ГБ](https://altersend.com/). Поэтому перед отправкой архива на 5 ГБ стоит проверить, какой путь выбрали устройства.

## Что умеет AlterSend

[AlterSend](https://github.com/denislupookov/altersend) — открытое приложение для разовой передачи файлов, папок и текста. Можно связать собственные устройства или передать получателю код, QR-код либо ссылку. Для обычной отправки регистрация не нужна. Файлы защищены сквозным шифрованием. Владелец ссылки может получить файлы, пока действует раздача, поэтому ссылку и код стоит передавать приватно.

[Пост Open Source Friend](https://t.me/open_source_friend/5918) опубликован 26 августа 2026 года. На **1 января 2027 года** актуален [релиз 2.2.0](https://github.com/denislupookov/altersend/releases/tag/v2.2.0). Код клиентов опубликован под Apache-2.0. Условия использования серверов зависят от выбранного режима.

| Способ получения | Где проходят или хранятся данные | Условия |
| :--- | :--- | :--- |
| В приложении, напрямую | Между устройствами | До конца передачи отправитель должен оставаться в сети. Лимита на объём нет |
| В приложении через ретранслятор AlterSend | Сервер пересылает зашифрованный поток без сохранения файла для последующего скачивания | Бесплатно до 1 ГиБ. Pro снимает это ограничение |
| В приложении через свой ретранслятор | Поток проходит через выбранный сервер, если прямое соединение не удалось | В клиенте нет порога 1 ГиБ для своего сервера. Действуют условия [Self-host](https://altersend.com/self-host) |
| В браузере по ссылке | Через [веб-ретранслятор](https://github.com/denislupookov/altersend/blob/v2.2.0/docs/architecture.md#browser-receiver). Устанавливать приложение получателю не нужно | На бесплатном тарифе до 1 ГиБ. Свой ретранслятор для приложений не меняет лимит веб-ссылки |
| Позже, когда отправитель уже отключился | Функция [Keep files online](https://github.com/denislupookov/altersend/blob/v2.2.0/docs/keep-files-online.md) сохраняет зашифрованную копию в Cloudflare R2 | Опция Pro на 1 или 7 дней. По умолчанию выключена. Перед закрытием приложения дождись окончания загрузки копии |

**Как считается объём.** В интерфейсе написано «1 ГБ». В [коде версии 2.2.0](https://github.com/denislupookov/altersend/blob/v2.2.0/packages/domain/src/constants/transfer.ts) обе границы равны 1 073 741 824 байтам, то есть 1 ГиБ. Для определения лимита клиент учитывает [суммарный размер файлов](https://github.com/denislupookov/altersend/blob/v2.2.0/packages/domain/src/relay/relayLimit.ts) в предложенной передаче. Два файла по 600 МиБ вместе превышают лимит. Отдельно действует [ограничение на количество файлов](https://github.com/denislupookov/altersend/blob/v2.2.0/packages/core/src/worklet/transfer/control-validation.ts) — до 10 000 за передачу.

## Как устанавливается соединение за серым IP

Приложения находят друг друга через распределённую сеть Hyperswarm. [HyperDHT](https://github.com/holepunchto/hyperdht) пытается установить прямое соединение методом UDP hole punching. Оба устройства отправляют исходящие пакеты, чтобы их маршрутизаторы пропустили ответный трафик. В [архитектуре AlterSend](https://github.com/denislupookov/altersend/blob/v2.2.0/docs/architecture.md#relay-fallback) предусмотрена параллельная попытка связи через ретранслятор. Если прямой путь появился позднее, соединение может переключиться на него.

| Ситуация | Чего ожидать |
| :--- | :--- |
| Оба устройства подключены к домашнему Wi-Fi | Серый адрес провайдера сам по себе не мешает обмену внутри сети. Изоляция клиентов в гостевой сети может блокировать прямую связь |
| Компьютер за домашним NAT, телефон в мобильной сети за CGNAT | Прямой путь возможен. Заранее определить результат по одному адресу нельзя |
| Оба провайдера используют CGNAT | Прямой обмен всё ещё возможен. Если оба маршрутизатора назначают разные внешние порты для разных адресатов, устройствам сложнее соединиться. Оставь ретранслятор включённым |
| В сети блокируют исходящий UDP | Могут не работать и поиск устройств, и соединение приложений с ретранслятором. Проверь передачу из другой разрешённой сети |
| Прямое соединение не удалось, ретранслятор выключен или недоступен | Обычная передача между приложениями может не начаться |

### Как понять, где находится NAT

Посмотри **адрес WAN на роутере**. Адрес ноутбука в домашней сети для этой проверки не подходит.

- Диапазон `100.64.0.0–100.127.255.255` (`100.64.0.0/10`) выделен для общего адресного пространства операторов по [RFC 6598](https://www.rfc-editor.org/rfc/rfc6598.html). Такой адрес на WAN обычно указывает на CGNAT.
- Адрес из частных диапазонов `10.0.0.0/8`, `172.16.0.0/12` или `192.168.0.0/16` по [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html) встречается и за вторым домашним роутером, и в сети провайдера.
- Сравни WAN с внешним IPv4 при выходе через тот же роутер без VPN и прокси. Разные адреса указывают на дополнительную трансляцию выше по сети. Уточнить её расположение можно у провайдера.

Обычный проброс порта на домашнем роутере управляет только этим роутером. Правила [операторского NAT](https://www.rfc-editor.org/rfc/rfc6888.html) находятся у провайдера. CGNAT означает совместное использование публичного адреса, а поведение NAT при установке соединения зависит от реализации.

## Как проверить передачу в своих сетях

1. Установи [клиенты](https://altersend.com/download) на оба устройства. Например, оставь компьютер в домашней сети и отключи Wi-Fi на телефоне, чтобы он работал через мобильную сеть.
2. В настройках обоих приложений открой раздел **«Ретранслятор»** и выбери **«Ретранслятор AlterSend»**. Отправь небольшой файл по коду или QR-коду. Для проверки прямого пути принимай его в приложении.
3. На устройстве отправителя посмотри [статус рядом с именем получателя](https://github.com/denislupookov/altersend/blob/v2.2.0/packages/locales/src/locales/ru-RU/send.json). «Подключено напрямую» означает прямой путь. «Подключено через ретранслятор» означает сервер проекта. Для своего сервера есть отдельная [пометка](https://github.com/denislupookov/altersend/blob/v2.2.0/packages/locales/src/locales/ru-RU/common.json) «Подключено через ваш ретранслятор».
4. Если важно убедиться, что передача возможна без ретрансляции данных, выбери **«Без ретранслятора»** на обоих устройствах и начни новый сеанс. После проверки верни прежние настройки.
5. Если напрямую соединиться не получилось, а с ретранслятором файл дошёл, для этой пары сетей есть рабочий запасной путь. При смене сети или новом сеансе проверь статус снова.

**Пример с архивом на 5 ГБ.** При прямом соединении отправляй архив в приложении. Если видишь штатный ретранслятор и остаёшься на бесплатном тарифе, для такого объёма подойдут собственный сервер или один из открытых аналогов ниже. При скачивании в браузере бесплатный лимит останется тем же.

### Когда нужен свой сервер

Для [собственного ретранслятора](https://altersend.com/self-host/setup) нужен доступный из интернета сервер с публичным IP и Docker. На сервере открой входящий **UDP-порт 49737**. Подойдёт обычный VPS. На клиентских устройствах открывать этот порт не требуется. В режиме **«Собственный ретранслятор»** укажи код сервера и проверь доступность. Не публикуй код своего ретранслятора — им сможет воспользоваться любой, кто получит код. Чтобы при отказе своего сервера не переключаться на ретранслятор проекта, выбери **«Только мой ретранслятор»**.

На дату проверки [тариф Personal](https://altersend.com/self-host) разрешает один сервер для личного некоммерческого использования и до четырёх одновременных передач через него. Для коммерческого использования предусмотрена отдельная лицензия. Свой сервер отвечает только за пересылку. Веб-клиент, обнаружение устройств и хранение онлайн-копий продолжают работать через прежнюю инфраструктуру.

## Открытые аналоги

| Приложение и лицензия | Когда выбрать | Если оба устройства за CGNAT |
| :--- | :--- | :--- |
| [PairDrop](https://github.com/schlagmichdoch/PairDrop) · GPL-3.0 | Разовая передача между браузерами. Устройства можно связать в пару или войти во временную комнату | WebRTC пытается соединить участников. Для сложных сетей у публичного сервиса есть TURN. При самостоятельном размещении проверь настройку TURN |
| [croc](https://github.com/schollz/croc) · MIT | Передача файлов и каталогов по коду из терминала, в том числе с сервера без графической оболочки | Поддерживает публичные и собственные TCP-ретрансляторы. Подойдёт, если исходящие подключения к ним разрешены |
| [Magic Wormhole](https://github.com/magic-wormhole/magic-wormhole) · MIT | Разовая передача по короткому коду из командной строки | Сервер помогает участникам найти друг друга. Если прямой связи нет, [Transit Relay](https://magic-wormhole.readthedocs.io/en/latest/welcome.html) пересылает зашифрованные данные |
| [Warp для GNOME](https://apps.gnome.org/Warp/) · [GPL-3.0-or-later](https://archlinux.org/packages/extra/x86_64/warp/) | Графический клиент Linux, совместимый с Magic Wormhole. На другой стороне можно использовать консольный клиент | Поддерживает [прямой путь и ретранслятор Magic Wormhole](https://help.gnome.org/warp/details-glossary.html) |
| [Syncthing](https://github.com/syncthing/syncthing) · MPL-2.0 | Постоянная синхронизация папки между своими устройствами | Поддерживает [публичные и собственные ретрансляторы](https://docs.syncthing.net/users/relaying.html). Периодически повторяет попытку прямого соединения |
| [LocalSend](https://github.com/localsend/localsend) · Apache-2.0 | Передача между соседними устройствами в одной локальной сети, в том числе без интернета | Внутри LAN внешний IPv4 не важен. Для двух разных сетей без маршрута между устройствами встроенного интернет-ретранслятора нет |

**Что выбрать.** Для отправки большого файла между двумя сетями за CGNAT без своего VPS попробуй **Magic Wormhole** или **Warp**. Если доступен только браузер, подойдёт **PairDrop**. Для регулярного обмена содержимым папки удобнее **Syncthing**. У публичных ретрансляторов скорость и доступность зависят от загрузки и правил оператора.

## Где скачать AlterSend

- [Официальная страница загрузки](https://altersend.com/download) — Windows, macOS, Android и iOS. Для Linux в [релизе 2.2.0](https://github.com/denislupookov/altersend/releases/tag/v2.2.0) есть AppImage для x86-64 и ARM64. Этот вариант подходит для Gentoo, Debian, Ubuntu и Arch с графической средой.
- Для Arch есть пакет [altersend-bin в AUR](https://aur.archlinux.org/packages/altersend-bin). В [репозитории](https://github.com/denislupookov/altersend#linux-flatpak) также опубликован манифест для самостоятельной сборки Flatpak.
- Для обычной передачи устанавливать AlterSend на роутер с Entware не требуется. Клиенты работают на конечных устройствах.

## 🔗 Связанные заметки

- [CrossPaste — общий буфер обмена для текста, снимков экрана и файлов в локальной сети](CrossPaste%20%E2%80%94%20%D0%BE%D0%B1%D1%89%D0%B8%D0%B9%20%D0%B1%D1%83%D1%84%D0%B5%D1%80%20%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0%20%D0%BC%D0%B5%D0%B6%D0%B4%D1%83%20%D1%83%D1%81%D1%82%D1%80%D0%BE%D0%B9%D1%81%D1%82%D0%B2%D0%B0%D0%BC%D0%B8%2C%20%D0%B8%D1%81%D1%82%D0%BE%D1%80%D0%B8%D1%8F%20%D0%B8%20OCR.md)
- [PolyUploader — публикация файла на нескольких файлообменниках](PolyUploader%20%28spel987%29%20%E2%80%94%20%D0%B4%D0%B5%D1%81%D0%BA%D1%82%D0%BE%D0%BF-%D0%B7%D0%B0%D0%BB%D0%B8%D0%B2%D0%BA%D0%B0%20%D1%84%D0%B0%D0%B9%D0%BB%D0%B0%20%D1%81%D1%80%D0%B0%D0%B7%D1%83%20%D0%BD%D0%B0%20130%2B%20%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D1%85%D0%BE%D1%81%D1%82%D0%BE%D0%B2%20%28Tauri-Rust%29%2C%20%D1%87%D1%82%D0%BE%20%D1%8D%D1%82%D0%BE%2C%20%D0%B7%D0%B0%D1%87%D0%B5%D0%BC%20%D0%B8%20%D1%80%D0%B0%D0%BC%D0%BA%D0%B8.md)
- [FileBrowser Quantum — раздача файлов со своего сервера через веб-интерфейс](../File-Managers/FileBrowser%20Quantum%20%28gtsteffaniak%29%20%E2%80%94%20self-hosted%20%D0%B2%D0%B5%D0%B1-%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D1%8B%D0%B9%20%D0%BC%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80%20%28%D1%84%D0%BE%D1%80%D0%BA%20filebrowser%2C%20%D0%B8%D0%BD%D0%B4%D0%B5%D0%BA%D1%81%D0%B0%D1%86%D0%B8%D1%8F%2C%20%D1%88%D0%B0%D1%80%D0%B8%D0%BD%D0%B3%2C%20OIDC-LDAP%29%2C%20%D1%87%D1%82%D0%BE%20%D1%8D%D1%82%D0%BE%20%D0%B8%20%D0%BD%D1%8E%D0%B0%D0%BD%D1%81%D1%8B.md)
- [ClovaLink — регулярный приём документов от подрядчиков через ссылки на загрузку](../Network/Storage/ClovaLink%20%E2%80%94%20%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D1%8B%D0%B9%20%D1%81%D0%B5%D1%80%D0%B2%D0%B8%D1%81%20%D0%B4%D0%BB%D1%8F%20%D0%BE%D1%80%D0%B3%D0%B0%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D0%B9%2C%20%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%20%D0%BF%D0%BE%20%D1%81%D1%81%D1%8B%D0%BB%D0%BA%D0%B0%D0%BC%20%D0%B8%20%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%B2%20S3.md)
- [scp — разовое копирование, когда доступ по SSH уже настроен](../Linux/Commands/scp.md)

## 🔗 Источники и границы проверки

- [Пост Open Source Friend](https://t.me/open_source_friend/5918) · [репозиторий AlterSend](https://github.com/denislupookov/altersend) · [релиз 2.2.0](https://github.com/denislupookov/altersend/releases/tag/v2.2.0).
- [Схема соединений](https://github.com/denislupookov/altersend/blob/v2.2.0/docs/architecture.md) · [условия бесплатной передачи](https://altersend.com/) · [свой ретранслятор](https://altersend.com/self-host/setup) · [хранение онлайн-копий](https://github.com/denislupookov/altersend/blob/v2.2.0/docs/keep-files-online.md).
- Локально прошли 14 тестов клиентских ограничений из проекта, адаптированных для запуска через Node.js. Отдельно проверены границы в 1 ГиБ и 10 000 файлов. Вывод о CGNAT основан на документации и коде версии 2.2.0. Передачу между двумя реальными сетями за CGNAT не проверяли.

#Приложения #Файлы #P2P #NAT #CGNAT #OpenSource #SelfHosted #AlterSend
