---
создал заметку: 2027-01-01T22:49:53
author: WhiteK0T
tags:
  - Electronics
  - ESP32
  - Микроконтроллеры
  - I2C
  - SPI
  - UART
  - OpenSource
Источник:
  - https://t.me/open_source_friend/5924
  - https://github.com/geo-tp/ESP32-Bit-Pirate
  - https://github.com/geo-tp/ESP32-Bit-Pirate/releases/tag/v1.9
  - https://geo-tp.github.io/ESP32-Bit-Pirate/
  - https://github.com/geo-tp/ESP32-Bit-Pirate/blob/v1.9/platformio.ini
  - https://github.com/geo-tp/ESP32-Bit-Pirate/blob/v1.9/partitions/app3840K_spiffs_192K_4MB.csv
  - https://geo-tp.github.io/ESP32-Bit-Pirate/webflasher/
  - https://geo-tp.github.io/ESP32-Bit-Pirate/boards/esp32-s3-devkit/
  - https://geo-tp.github.io/ESP32-Bit-Pirate/boards/esp32-s3-super-mini/
  - https://geo-tp.github.io/ESP32-Bit-Pirate/modules/
  - https://geo-tp.github.io/ESP32-Bit-Pirate/web-tools/web-serial-terminal/
  - https://github.com/geo-tp/ESP32-Bit-Pirate/wiki/99-Serial
  - https://github.com/geo-tp/ESP32-Bit-Pirate/wiki/00-Terminal
  - https://geo-tp.github.io/ESP32-Bit-Pirate/web-tools/python-lab/
  - https://geo-tp.github.io/ESP32-Bit-Pirate/web-tools/logic-analyzer/
  - https://github.com/geo-tp/ESP32-Bit-Pirate/wiki/05-I2C
  - https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bme280-ds002.pdf
  - https://docs.espressif.com/projects/esp-idf/en/release-v5.3/esp32s3/api-reference/peripherals/i2c.html
  - https://docs.espressif.com/projects/esp-faq/en/latest/hardware-related/hardware-design.html
  - https://github.com/geo-tp/ESP32-Bit-Pirate/wiki/02-1WIRE
---

# 🔌 ESP32 Bit Pirate — анализ цифровых шин на ESP32-S3 и выбор платы

[ESP32 Bit Pirate](https://github.com/geo-tp/ESP32-Bit-Pirate) — открытая прошивка для ESP32-S3, с которой можно опросить датчик, прочитать журнал загрузки другой платы по UART или посмотреть, когда меняются уровни на цифровых линиях. Автор взял за образец Bus Pirate. Для разовой проверки достаточно ввести команды в терминале без написания отдельного скетча.

Например, метеостанция перестала видеть датчик влажности. Если подключить его отдельно к Bit Pirate, можно проверить, отвечает ли модуль, по какому адресу и какой идентификатор возвращает. Это поможет решить, что проверять дальше — монтаж или настройки драйвера в метеостанции.

## Какую плату выбрать

**Для первых опытов с датчиками подойдёт [ESP32-S3 DevKit](https://geo-tp.github.io/ESP32-Bit-Pirate/boards/esp32-s3-devkit/) с 8 МБ флеш-памяти.** У неё много доступных GPIO, а для обычной сборки PSRAM необязательна. Если плата уже есть, сначала сверь маркировку модуля и распиновку. Обычная ESP32 DevKit V1 с ESP32-WROOM-32 для этих образов не подходит.

В [релизе v1.9](https://github.com/geo-tp/ESP32-Bit-Pirate/releases/tag/v1.9) от 19 декабря 2026 года опубликовано 17 готовых образов. Для трёх распространённых вариантов [Web Flasher](https://geo-tp.github.io/ESP32-Bit-Pirate/webflasher/) выбирает следующие файлы.

| Плата | Флеш-память | Файл v1.9 |
| :--- | :--- | :--- |
| [ESP32-S3 Super Mini / Zero](https://geo-tp.github.io/ESP32-Bit-Pirate/boards/esp32-s3-super-mini/) на ESP32-S3FH4R2 | 4 МБ | `bit_pirate_19_s3-supermini.bin` |
| ESP32-S3 DevKit N8, N8R2 или N8R8 | 8 МБ | `bit_pirate_19_s3-devkit.bin` |
| ESP32-S3 DevKit N16R8 | 16 МБ | `bit_pirate_19_s3-devkit-n16-r8.bin` |

В [ответах на частые вопросы](https://geo-tp.github.io/ESP32-Bit-Pirate/) автор указывает 8 МБ как достаточный объём для любой платы на ESP32-S3. Для Super Mini / Zero в v1.9 предусмотрены [отдельная сборка](https://github.com/geo-tp/ESP32-Bit-Pirate/blob/v1.9/platformio.ini) и [разметка флеш-памяти на 4 МБ](https://github.com/geo-tp/ESP32-Bit-Pirate/blob/v1.9/partitions/app3840K_spiffs_192K_4MB.csv). Если в прошивальщике есть точная модель твоей платы, выбирай её. Распиновка, экран и кнопки у плат с одинаковым объёмом памяти могут различаться.

Для работы без компьютера удобны **M5Stack Cardputer и Cardputer ADV** со встроенными экраном и клавиатурой. Пункты ESP32-C5 и ESP32-C6 в прошивальщике относятся к отдельному устройству **Bus Expander**, которое расширяет возможности основной платы.

## Что можно проверить

| Интерфейс | Пример задачи |
| :--- | :--- |
| I²C | Найти адрес датчика и прочитать регистр с идентификатором |
| UART | Прочитать сообщения при включении контроллера и подобрать скорость порта |
| SPI | Считать данные из внешней памяти на отдельном стенде |
| [1-Wire](https://github.com/geo-tp/ESP32-Bit-Pirate/wiki/02-1WIRE) | Узнать уникальные номера датчиков DS18B20 на общей линии |
| GPIO и ШИМ | Проверить состояние кнопки или подать управляющие импульсы на вход драйвера |

Wi-Fi и Bluetooth LE уже есть в ESP32-S3. Для работы в диапазоне Sub-GHz к обычной DevKit нужен радиомодуль, например CC1101, а для совместимых бесконтактных меток — считыватель PN532. Оба модуля встроены в LILYGO T-Embed CC1101 и CC1101 Plus. Перед покупкой сверь [список поддерживаемых модулей](https://geo-tp.github.io/ESP32-Bit-Pirate/modules/) и доступные выводы платы.

Если важна длительность импульсов, переведи Bit Pirate в режим SUMP и открой [Logic Analyzer](https://geo-tp.github.io/ESP32-Bit-Pirate/web-tools/logic-analyzer/). В браузере можно сравнить фронты сигналов на нескольких линиях и сохранить запись в VCD или CSV. На такой диаграмме видны логические нули и единицы. Для измерения напряжения и формы фронта нужен осциллограф.

## Прошивка и первое подключение

Запись образа заменит прежнюю прошивку. Заранее сохрани нужные данные и копию программы. Подключи плату к компьютеру USB-кабелем с передачей данных. Закрой монитор порта в IDE и другие программы, которые держат порт открытым.

В настольном Chrome или Edge открой [Web Flasher](https://geo-tp.github.io/ESP32-Bit-Pirate/webflasher/), выбери модель и разреши браузеру доступ к последовательному порту платы. В Linux нужны права на соответствующее устройство, обычно `/dev/ttyACM0` или `/dev/ttyUSB0`. Дождись завершения записи и отключись от порта в прошивальщике.

- **По USB.** Открой [Web Serial Terminal](https://geo-tp.github.io/ESP32-Bit-Pirate/web-tools/web-serial-terminal/) или GNU Screen. [Параметры консоли](https://github.com/geo-tp/ESP32-Bit-Pirate/wiki/99-Serial) — **115200 бод, 8N1**. Если приветствия нет, нажми любую клавишу. Скорость UART второй платы задаётся отдельно.
- **По Wi-Fi.** Встроенный [Web CLI](https://github.com/geo-tp/ESP32-Bit-Pirate/wiki/00-Terminal) открывается по сетевому адресу платы. Можно подключить её к своей сети или включить на ней точку доступа и зайти с телефона.
- **Для повторяющихся проверок.** [Python Scripting Lab](https://geo-tp.github.io/ESP32-Bit-Pirate/web-tools/python-lab/) выполняет Python в браузере через Pyodide и передаёт команды на плату по Web Serial. Устанавливать MicroPython на ESP32-S3 не требуется.

## Пример по документации — проверка BME280 по I²C

Для проверки подойдёт модуль BME280 с питанием и логикой 3,3 В. Обесточь метеостанцию и отсоедини модуль от её контроллера. Для этого примера Bit Pirate будет единственным ведущим на шине.

> **Проверь напряжение до подключения.** GPIO ESP32-S3 работают с логикой 3,3 В. [Espressif указывает предел 3,6 В](https://docs.espressif.com/projects/esp-faq/en/latest/hardware-related/hardware-design.html). Вывод питания 5 В на DevKit не делает её входы устойчивыми к 5 В. Проверь, к какому напряжению на модуле [подтянуты SDA и SCL](https://docs.espressif.com/projects/esp-idf/en/release-v5.3/esp32s3/api-reference/peripherals/i2c.html). Для шины с подтяжкой к 5 В нужен двунаправленный преобразователь уровней I²C.

1. **Соедини платы при выключенном питании.** В [профиле `s3-devkit` версии 1.9](https://github.com/geo-tp/ESP32-Bit-Pirate/blob/v1.9/platformio.ini) линия SDA по умолчанию выведена на **GPIO6**, SCL — на **GPIO7**. Соедини GND обеих плат, подключи SDA и SCL к соответствующим выводам датчика, а питание модуля — к 3,3 В.
2. **Проверь выбор интерфейса.** У BME280 для I²C вывод CSB должен быть соединён с VDDIO. Уровень SDO задаёт семибитный адрес — `0x76` при подключении к GND или `0x77` при подключении к VDDIO. На готовом модуле эти соединения могут быть выполнены на самой плате.
3. **Включи питание и проверь адрес.** Выбери [режим I²C](https://github.com/geo-tp/ESP32-Bit-Pirate/wiki/05-I2C). В `config` сверь номера выводов и частоту 100 кГц. Запусти `scan`. Появление адреса означает, что устройство ответило на запрос сигналом подтверждения (ACK).
4. **Прочитай идентификатор.** В `read` укажи найденный адрес устройства и регистр `0xD0`. По [документации Bosch, разделы 5.4.1 и 6.1–6.2](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bme280-ds002.pdf), у BME280 значение `chip_id` равно **`0x60`**.

Если список адресов пуст, проверь питание, общий провод, назначение SDA и SCL и наличие подтягивающих резисторов. Если адрес есть, но идентификатор другой, сверь маркировку микросхемы. Например, BMP280 тоже может отвечать по адресу `0x77`. Если BME280 вернул `0x60`, укажи найденный адрес в настройках драйвера метеостанции. Точность измерений проверяют отдельно.

## 🔗 Связанные заметки

- [ESP32 — обзор и выбор варианта](ESP32%20%E2%80%94%20%D0%BE%D0%B1%D0%B7%D0%BE%D1%80%20%D0%B8%20%D0%B2%D1%8B%D0%B1%D0%BE%D1%80%20%D0%B2%D0%B0%D1%80%D0%B8%D0%B0%D0%BD%D1%82%D0%B0%20%282026%29.md) — различия между ESP32, S3 и другими семействами.
- [RoverKit — сборка и симулятор робота](RoverKit%20%E2%80%94%20%D1%81%D0%B1%D0%BE%D1%80%D0%BA%D0%B0%20%D0%B8%20%D1%81%D0%B8%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80%20%D1%80%D0%BE%D0%B1%D0%BE%D1%82%D0%B0%20%D0%BD%D0%B0%20Arduino%20UNO%20%D0%B8%20ESP32.md) — подключение датчика расстояния и согласование уровней сигнала Echo.
- [GNU Screen](../Terminal/screen%20%E2%80%94%20%D1%82%D0%B5%D1%80%D0%BC%D0%B8%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%BC%D1%83%D0%BB%D1%8C%D1%82%D0%B8%D0%BF%D0%BB%D0%B5%D0%BA%D1%81%D0%BE%D1%80%20GNU%20Screen%20%28%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8%2C%20%D0%BE%D0%BA%D0%BD%D0%B0%2C%20%D0%BE%D0%B1%D0%BB%D0%B0%D1%81%D1%82%D0%B8%29.md) — управление терминальной сессией в Linux.

## Источники

Тема из [поста канала «Open Source»](https://t.me/open_source_friend/5924). Исходный код на C++ доступен [на GitHub по лицензии MIT](https://github.com/geo-tp/ESP32-Bit-Pirate). Образы и параметры сборки сверены 1 января 2027 года по [релизу v1.9](https://github.com/geo-tp/ESP32-Bit-Pirate/releases/tag/v1.9) и [конфигурации PlatformIO](https://github.com/geo-tp/ESP32-Bit-Pirate/blob/v1.9/platformio.ini). Пример с датчиком составлен по документации без проверки на физическом стенде.

#Electronics #ESP32 #Микроконтроллеры #I2C #SPI #UART #OpenSource
