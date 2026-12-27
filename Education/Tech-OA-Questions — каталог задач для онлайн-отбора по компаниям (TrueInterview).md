---
создал заметку: 2026-12-27T16:27:46
author: WhiteK0T
tags:
  - Обучение
  - Собеседования
  - Карьера
  - Алгоритмы
  - SQL
Источник:
  - https://t.me/bugnotfeature/29637
  - https://github.com/kevin-2023-code/Tech-OA-Questions
  - https://github.com/kevin-2023-code/Tech-OA-Questions/blob/main/CONTRIBUTING.md
  - https://trueinterview.io/
---

# Tech-OA-Questions — каталог задач для онлайн-отбора по компаниям

**[Tech-OA-Questions](https://github.com/kevin-2023-code/Tech-OA-Questions)** собирает сведения о заданиях, которые кандидаты встречали на дистанционном этапе отбора (Online Assessment, OA). Можно выбрать компанию, уровень позиции и сложность, а затем составить список для тренировки. На GitHub опубликованы названия, метаданные и ссылки на TrueInterview. **Тексты заданий, тесты и решения в выгрузку не входят.**

Для начала открой таблицу нужной компании, например [Amazon](https://github.com/kevin-2023-code/Tech-OA-Questions/tree/main/companies/amazon), [Google](https://github.com/kevin-2023-code/Tech-OA-Questions/tree/main/companies/google) или [Microsoft](https://github.com/kevin-2023-code/Tech-OA-Questions/tree/main/companies/microsoft). В ней видны сложность, роль и платформа тестирования. Для подготовки к телефонному интервью, очным раундам и домашним заданиям у автора есть более широкий каталог [Tech-Interview-Questions](https://github.com/kevin-2023-code/Tech-Interview-Questions).

## Что есть в каталоге

[GitHub Actions](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/main/.github/workflows/sync.yml) каждый час запускает синхронизацию с TrueInterview. Цифры в [посте от 8 декабря](https://t.me/bugnotfeature/29637) соответствуют выгрузке на эту дату. Для каждой версии посчитаны уникальные ссылки на задания и названия компаний. Данные в CSV и JSONL совпадают.

| Версия каталога | Задания | Компании | Последнее упоминание OA |
| --- | ---: | ---: | --- |
| [8 декабря 2026](https://github.com/kevin-2023-code/Tech-OA-Questions/tree/8928b647cb82046fd504cc449b47819b9566d73d/data) | 886 | 117 | ноябрь 2026 |
| [27 декабря 2026](https://github.com/kevin-2023-code/Tech-OA-Questions/tree/8c8a07ef3dfd4d08a5c0d24e81e6713b8791a5fd/data) | 2 240 | 258 | 18 декабря 2026 |

На программирование приходится около 87% заданий. Ссылки ниже ведут в обновляемые разделы.

| Формат | Заданий на 27.12.2026 |
| --- | ---: |
| [Программирование (Coding)](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/main/formats/coding.md) | 1 940 |
| [Объектно-ориентированное и низкоуровневое проектирование (OOD / LLD)](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/main/formats/ood-lld.md) | 97 |
| [SQL](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/main/formats/sql.md) | 80 |
| [Программирование с ИИ (AI coding)](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/main/formats/ai-coding.md) | 24 |
| [Системный дизайн](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/main/formats/system-design.md) | 13 |
| Остальные семь форматов, включая теорию вероятностей, статистику и отладку | 86 |

**Одна задача может встречаться у нескольких компаний.** На 27 декабря таких записей 229. Если сложить строки всех файлов `oa.csv`, получится 2 565 упоминаний. Для подсчёта разных задач бери общий файл и поле `link`. У 2 240 записей всего 2 230 разных заголовков, поэтому при удалении дублей по названию часть ссылок потеряется.

## Как читать даты и поля

- **[CSV](https://raw.githubusercontent.com/kevin-2023-code/Tech-OA-Questions/main/data/questions.csv)** удобно открыть в LibreOffice Calc. Выбери UTF-8, запятую как разделитель столбцов и двойную кавычку как ограничитель текста. Несколько компаний, уровней или ролей внутри ячейки разделены точкой с запятой.
- **[JSONL](https://raw.githubusercontent.com/kevin-2023-code/Tech-OA-Questions/main/data/questions.jsonl)** содержит по одному объекту на строку. Поля `company`, `level` и `role` — массивы. Удобно отбирать задачи по вхождению значения в список и передавать выборку ИИ-агенту.
- **Last Reported** — когда о задании в последний раз сообщили применительно к онлайн-отбору. В общем файле берут самую позднюю дату среди компаний. Для конкретного работодателя смотри его `oa.csv`. Например, у *Select Least Resource Tasks* в [Amazon](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/8c8a07ef3dfd4d08a5c0d24e81e6713b8791a5fd/companies/amazon/oa.csv) стоит 4 августа, а в [NVIDIA](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/8c8a07ef3dfd4d08a5c0d24e81e6713b8791a5fd/companies/nvidia/oa.csv) и общей таблице — 25 октября 2026 года.
- Дата вида `2026-11` означает, что известен только месяц. В 78 строках даты нет. Роль не указана в 1 227 строках, платформа — в 1 664. Жёсткий фильтр по этим полям может исключить подходящие задания.

## Пример отбора для Amazon, уровень Mid

Открой [файл Amazon за 27 декабря](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/8c8a07ef3dfd4d08a5c0d24e81e6713b8791a5fd/companies/amazon/oa.csv), скачай его через **Download raw file** и включи автофильтр в таблице. Применяй условия по порядку.

| Условие | Осталось строк |
| --- | ---: |
| Все онлайн-задания Amazon | 141 |
| `Format` равен `Coding` | 124 |
| `Difficulty` равна `Medium` | 67 |
| `Level` содержит `Mid` | 36 |
| `Role` содержит `Software Engineer` | 31 |

На шаге с уровнем точное совпадение `Level = Mid` оставит только 7 строк из 67. Например, *Merge Two Interval Lists* отмечена сразу для Mid и Senior. Для тренировки начни с 36 задач, а роль используй для расстановки приоритетов. В самом каталоге к [Mid](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/main/levels/mid.md) относят в том числе L4, E4 и SDE II.

### Промпт для тренировки с ИИ

Скопируй только видимые строки вместе с заголовками в отдельный CSV и приложи к запросу. Так в выборку не попадут скрытые строки исходной таблицы.

> Я готовлюсь к онлайн-отбору на позицию Software Engineer уровня Mid. У меня пять дней по 45 минут, пишу на Java. Используй приложенный CSV. Выбери пять заданий на разные темы, по одному на день. Для каждого сохрани исходные Title и Link. Если тему можно только предположить по заголовку, отметь это.
>
> Начни с первого дня. Если в файле нет условия, придумай самостоятельную задачу на похожую тему и пометь её как тренировочную. Дай ограничения и два примера входа и выхода. Дождись моего решения, прежде чем давать подсказки. Затем проверь корректность, пограничные случаи и сложность по времени и памяти. В конце предложи один тест, на котором моя реализация может ошибиться.

Названия и даты помогают выбрать темы для практики. По ним нельзя определить, с какой вероятностью задание попадётся на следующем отборе.

## 🔗 Ссылки

- [Как собираются и проверяются сообщения кандидатов](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/main/CONTRIBUTING.md) · [Лицензия MIT на скрипты и индекс](https://github.com/kevin-2023-code/Tech-OA-Questions/blob/main/LICENSE). Для материалов по внешним ссылкам действуют условия TrueInterview.
- [Tech-OA-Interview-Questions — отдельный каталог FastPrep](Tech-OA-Interview-Questions%20%E2%80%94%20%D0%B1%D0%B0%D0%BD%D0%BA%20%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%20%D1%81%20%D0%BE%D0%BD%D0%BB%D0%B0%D0%B9%D0%BD-%D0%BE%D1%86%D0%B5%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D1%81%D0%BE%D0%B1%D0%B5%D1%81%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B9%20%285%20767%20%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%2C%20547%20%D0%BA%D0%BE%D0%BC%D0%BF%D0%B0%D0%BD%D0%B8%D0%B9%3B%20%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B8%D1%80%D1%83%D0%B5%D1%82%D1%81%D1%8F%20%D1%81%20FastPrep%29.md)
- [19 паттернов алгоритмических задач для собеседований](../Programming/Algorithm/19%20%D0%BF%D0%B0%D1%82%D1%82%D0%B5%D1%80%D0%BD%D0%BE%D0%B2%20%D0%B0%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D1%85%20%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%20%D0%B4%D0%BB%D1%8F%20%D1%81%D0%BE%D0%B1%D0%B5%D1%81%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B9%20%28ByteByteGo%20Coding%20Patterns%29%20%E2%80%94%20%D1%87%D1%82%D0%BE%20%D1%83%D1%87%D0%B8%D1%82%D1%8C%20%D0%B8%20%D0%B3%D0%B4%D0%B5%20%D0%B1%D0%B5%D1%81%D0%BF%D0%BB%D0%B0%D1%82%D0%BD%D0%BE.md)
- [Designed to Scale — практика системного дизайна](../Programming/System-Design/Designed%20to%20Scale%20%E2%80%94%20%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9%20%D0%BA%D1%83%D1%80%D1%81%20%D0%BF%D0%BE%20System%20Design%20%2840%20%D1%83%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%29.md)

#Обучение #Собеседования #Карьера #Алгоритмы #SQL
