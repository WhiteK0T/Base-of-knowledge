---
создал заметку: 2026-12-14T07:21:00
author: WhiteK0T
tags:
  - System_Design
  - Architecture
  - Programming
  - Backend
  - Education
Источник:
  - https://t.me/bugnotfeature/29461
  - https://designed-to-scale.vercel.app/
---

# 🏗️ Designed to Scale — интерактивный курс по System Design (40 уроков)

[**Designed to Scale**](https://designed-to-scale.vercel.app/) — бесплатный интерактивный курс по проектированию систем от `@DilumSanjaya`. На пошаговых анимированных схемах можно проследить путь запроса от браузера до сервера, увидеть работу DNS, балансировщика, кэша, очередей и реплик БД и разобраться, где возникают задержки.

Работает прямо в браузере без регистрации и оплаты (требуется JavaScript), поддерживает **24 языка** (включая русский), быстрый поиск по темам (`Ctrl+K`) и локальное сохранение прогресса.

## 🧭 Разделы платформы

- **Learn** — **40 уроков в 9 модулях**. На урок приходится около 10 шагов и 10 минут. Для перехода между шагами используй `←` и `→`, для повтора — `R`, для паузы — `Space`.
- **Practice** — практические задания на закрепление.
- **Blueprints** — готовые архитектурные схемы систем.
- **Cheatsheets** — шпаргалки по ключевым метрикам, компромиссам и паттернам.

## 📚 Программа курса (9 модулей, 40 уроков)

| # | Модуль | Уроков | Темы |
| :---: | :--- | :---: | :--- |
| 01 | **Foundations** | 3 | How a Request Travels, Latency & Throughput, Napkin Math |
| 02 | **Scaling** | 5 | Vertical vs Horizontal, Load Balancing, Stateless Services, Caching, Content Delivery (CDN) |
| 03 | **Data & Storage** | 11 | SQL vs NoSQL, Indexes, Storage Engines, Replication, Sharding, Consistent Hashing, Unique IDs at Scale, CAP & Consistency, Consensus & Leaders, Transactions & Isolation, Files & Media |
| 04 | **Communication** | 4 | REST, RPC & GraphQL, Message Queues, Pub/Sub & Events, Real-time Updates |
| 05 | **Reliability** | 4 | Redundancy & Failover, Rate Limiting, Timeouts & Retries, Observability |
| 06 | **Architecture** | 4 | Monolith vs Microservices, Service Discovery, Sagas & Distributed Tx, Batch & Stream Processing |
| 07 | **Security** | 3 | Authentication, Authorization, Encryption & Secrets |
| 08 | **Shipping** | 2 | Testing, CI/CD & Deployments |
| 09 | **Whole Systems** | 4 | HLD & LLD, Design a URL Shortener, Design a News Feed, Design a Chat System |

## ⚠️ Нюансы и ограничения

- **Локальный прогресс.** Браузер хранит отметки о прохождении на устройстве. При очистке данных сайта прогресс сбросится.
- **Исходный код.** На странице курса нет ссылки на официальный репозиторий. Проект `lprakashv/designed-to-scale` со схемами в SVG — сторонняя реализация.
- **Глубина материала.** Для более подробного изучения распределённых систем дополни уроки практикой и чтением *Designing Data-Intensive Applications*.

## 💡 Как заниматься

- **Для изучения основ** начни с пути запроса в первом модуле. Затем посмотри, как меняется схема при добавлении балансировщика и кэша. В модуле Data & Storage обрати внимание на выбор [ключа шардирования](../../%D0%A1%D0%A3%D0%91%D0%94/%D0%A8%D0%B0%D1%80%D0%B4%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%20%D0%91%D0%94%20%E2%80%94%20%D0%B7%D0%B0%D1%87%D0%B5%D0%BC%2C%20shard%20key%2C%20hot%20shard%2C%20cross-shard%20%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81%D1%8B%20%D0%B8%20%D0%BA%D0%B0%D0%BA%20%D0%B2%D0%BA%D0%BB%D1%8E%D1%87%D0%B8%D1%82%D1%8C%20%28Citus%2C%20routing%20layer%29.md).
- **Для подготовки к собеседованию** попробуй самостоятельно спроектировать сокращатель ссылок, ленту новостей или чат. Сравни свою схему с разбором в девятом модуле. Для тренировки на новых задачах подойдёт [банк Tech-OA-Interview-Questions](../../Education/Tech-OA-Interview-Questions%20%E2%80%94%20%D0%B1%D0%B0%D0%BD%D0%BA%20%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%20%D1%81%20%D0%BE%D0%BD%D0%BB%D0%B0%D0%B9%D0%BD-%D0%BE%D1%86%D0%B5%D0%BD%D0%BE%D0%BA%20%D0%B8%20%D1%81%D0%BE%D0%B1%D0%B5%D1%81%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B9%20%285%20767%20%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%2C%20547%20%D0%BA%D0%BE%D0%BC%D0%BF%D0%B0%D0%BD%D0%B8%D0%B9%3B%20%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B8%D1%80%D1%83%D0%B5%D1%82%D1%81%D1%8F%20%D1%81%20FastPrep%29.md).

## 🔗 Ссылки

- Курс: [designed-to-scale.vercel.app](https://designed-to-scale.vercel.app/)
- Источник новости: [@bugnotfeature/29461](https://t.me/bugnotfeature/29461)
- Связанные: [Kafka vs RabbitMQ](../%D0%9E%D1%87%D0%B5%D1%80%D0%B5%D0%B4%D0%B8%20%D1%81%D0%BE%D0%BE%D0%B1%D1%89%D0%B5%D0%BD%D0%B8%D0%B9/Kafka%20vs%20RabbitMQ.md) · [Algo Lab — 86 интерактивных уроков по алгоритмам](../Algorithm/Algo-Lab.md) · [CS Self-learning (CSDIY)](../../Education/CS%20Self-learning%20%28CSDIY%2C%20csdiy.wiki%29%20%E2%80%94%20%D0%B3%D0%B8%D0%B4%20%D0%BF%D0%BE%20%D1%81%D0%B0%D0%BC%D0%BE%D1%81%D1%82%D0%BE%D1%8F%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D0%BC%D1%83%20%D0%B8%D0%B7%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8E%20Computer%20Science%20%D0%BF%D0%BE%20%D0%BA%D1%83%D1%80%D1%81%D0%B0%D0%BC%20%D1%82%D0%BE%D0%BF-%D0%B2%D1%83%D0%B7%D0%BE%D0%B2.md)

#System_Design #Architecture #Programming #Backend #Education
