---
создал заметку: 2026-12-27T14:50:21
author: WhiteK0T
tags:
  - Обучение
  - Курсы
  - GitHub
  - Linux
  - DevOps
  - AI
  - Программирование
Источник:
  - https://github.com/justxor
  - https://api.github.com/users/justxor/repos?type=owner&per_page=100&sort=full_name
  - https://github.com/justxor/local-ai-agent-course-ru
  - https://github.com/justxor/agent-harness-course
---

# justxor — курсы, шпаргалки и практикумы на GitHub

У [justxor](https://github.com/justxor) есть русскоязычные материалы по Linux, DevOps, разработке, машинному обучению и ИИ-агентам. Для начала удобно выбрать **одну задачу с проверяемым результатом**. В Linux можно сверить статистику запросов по учебному журналу, в PostgreSQL — сравнить результат запроса с ожидаемыми строками, а в Python — запустить тесты агента без ключа API.

На **27 декабря 2026 года** в [публичном списке GitHub](https://github.com/justxor?tab=repositories) было **50 репозиториев**, включая два форка. В 46 нашлись файлы на основной ветке, ещё четыре пока без коммитов. Ниже приведены все 50 с учётом заготовок.

## Linux, Docker и DevOps

| Задача | Куда идти |
| :--- | :--- |
| Разобраться в Linux с нуля | [linuxfullroadmap](https://github.com/justxor/linuxfullroadmap) — выбор дистрибутива, окружение, терминал и оболочка. [linux-history](https://github.com/justxor/linux-history) — происхождение Unix, GNU и Linux |
| Потренировать команды | [Linux-](https://github.com/justxor/Linux-) — генератор файлов и журнала nginx, 8 сценариев и 28 задач. В [отдельной заметке](../Linux/Linux%20Cheat%20Sheet%20%28justxor%29%20%E2%80%94%20%D1%88%D0%BF%D0%B0%D1%80%D0%B3%D0%B0%D0%BB%D0%BA%D0%B0%20%D0%BF%D0%BE%20Linux%20%D0%B8%20Bash%2C%2028%20%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%20%D1%81%20%D1%80%D0%B5%D1%88%D0%B5%D0%BD%D0%B8%D1%8F%D0%BC%D0%B8.md) есть результаты для самопроверки и опыт с двумя дескрипторами одного файла |
| Найти причину сбоя | [linux-for-devops-ru](https://github.com/justxor/linux-for-devops-ru). В [продвинутой части](https://github.com/justxor/linux-for-devops-ru/blob/main/ADVANCED.md) разобраны открытые удалённые файлы, DNS, HTTP, systemd, память и задержки диска |
| Освоить контейнеры | [Docker](https://github.com/justxor/Docker) — шпаргалка и три главы в `course/`. В [Docker-Roamap-2026](https://github.com/justxor/Docker-Roamap-2026) есть 9 этапов, памятки по Compose и Dockerfile, шаблоны для Kubernetes и Helm |
| Пройти путь от сервиса до развёртывания | [devops-practice-ru](https://github.com/justxor/devops-practice-ru) — Git, контейнеры, CI, Kubernetes и разбор инцидента. Для устной самопроверки — [devops-interview-2026](https://github.com/justxor/devops-interview-2026) |
| Познакомиться с Kali Linux | [Kalilinuxroadmap](https://github.com/justxor/Kalilinuxroadmap) — обзор тем. В [kali-linux-course-2027](https://github.com/justxor/kali-linux-course-2027) есть главы про установку в виртуальной машине, анализ журналов и защиту системы |

**Упражнение на стыке двух курсов.** В задаче 25 из `Linux-` выясни, почему место после удаления файла остаётся занятым. Затем прочитай первую главу `ADVANCED.md` из `linux-for-devops-ru` и объясни, почему две строки [lsof](../Linux/Commands/lsof.md) могут относиться к одному файлу.

## ИИ-агенты и инструменты разработчика

### Как выбрать курс по агентам

| Репозиторий | Что в нём делать |
| :--- | :--- |
| [local-ai-agent-course-ru](https://github.com/justxor/local-ai-agent-course-ru) | Начать с небольшого агента на Python и Ollama. Проследить, как вопрос превращается в поиск по Markdown и как фрагмент заметки возвращается модели |
| [agent-harness-course](https://github.com/justxor/agent-harness-course) | Разобрать реализацию агентного цикла в `harness/`. Есть семь пронумерованных примеров на Python и итоговый проект [мини-репетитора](https://github.com/justxor/agent-harness-course/blob/main/examples/capstone/mini_tutor.py) |
| [Harness_ru](https://github.com/justxor/Harness_ru) | Проверить обвязку уже существующего проекта. В [тестах](https://github.com/justxor/Harness_ru/tree/main/tests) есть два учебных проекта с удачной и проблемной конфигурациями |
| [Aiagentsfullcourse](https://github.com/justxor/Aiagentsfullcourse) | Изучить 14 тематических глав от вызова инструментов и памяти до RAG, оценки качества и эксплуатации. Основной материал — Markdown, отдельный Python-файл с агентом лежит в первой главе |

**Что удалось воспроизвести без модели.** На Python 3.14.10 прошли [4 теста локального агента](https://github.com/justxor/local-ai-agent-course-ru/blob/ae51bf5b64062e082c104a31bcf0d7df941098ce/test_agent.py) и [19 тестов агентной обвязки](https://github.com/justxor/agent-harness-course/blob/0c90ce7bbeef858426abfeeacacbdb438921c078/tests/test_harness.py). В первом проекте тесты проверяют в том числе возврат источника и остановку цикла. Во втором два теста поднимают локальный HTTP-сервер для проверки диалога и потокового ответа. Качество ответов реальной модели эти тесты не измеряют.

Подробнее о роли памяти, контекста и инструментов — в [визуальном руководстве по обвязкам ИИ-агентов](../AI/Agents/%D0%92%D0%B8%D0%B7%D1%83%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE%20%D0%BF%D0%BE%20%D0%BE%D0%B1%D0%B2%D1%8F%D0%B7%D0%BA%D0%B0%D0%BC%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%E2%80%94%20Pi%2C%20OpenCode%2C%20Hermes%20%D0%B8%20OpenClaw.md).

### Как настроить готовые инструменты

- [claude-code-pro-course](https://github.com/justxor/claude-code-pro-course) — 12 модулей, 8 лабораторных и шаблоны проекта. Перед установкой посмотри [разбор starter-kit и хуков](../AI/Agents/Claude/Claude%20Code%20PRO%20%28justxor%29%20%E2%80%94%20%D0%BA%D1%83%D1%80%D1%81%20%D0%BD%D0%B0%20%D1%80%D1%83%D1%81%D1%81%D0%BA%D0%BE%D0%BC%2C%208%20%D0%BB%D0%B0%D0%B1%D0%BE%D1%80%D0%B0%D1%82%D0%BE%D1%80%D0%BD%D1%8B%D1%85%20%D0%B8%20starter-kit.md). [Claudecourse](https://github.com/justxor/Claudecourse) — отдельное руководство по устройству и работе Claude Code.
- [claude-cost-reduce](https://github.com/justxor/claude-cost-reduce) — расчёт расходов на Claude API. Для сравнения двух подходов полезно считать цену всей завершённой задачи, включая повторные запросы.
- [ChatGPT_ru](https://github.com/justxor/ChatGPT_ru) — 13 практических глав. К упражнениям приложены таблица продаж, отзывы и расшифровка встречи.
- [awesome-ai-devtools-ru](https://github.com/justxor/awesome-ai-devtools-ru) — каталог инструментов для разработки. [golang-agent-skills-ru](https://github.com/justxor/golang-agent-skills-ru) — шесть скиллов по Go, включая конкурентность, HTTP, PostgreSQL и тестирование.
- [deepseek-local-guide-ru](https://github.com/justxor/deepseek-local-guide-ru) — локальный запуск DeepSeek. [minimind-llm-from-scratch-ru](https://github.com/justxor/minimind-llm-from-scratch-ru) — учебный разбор обучения небольшой модели на PyTorch с MiniMind.

## Математика и машинное обучение

1. **Освежить математику.** В [math-for-ai-2026](https://github.com/justxor/math-for-ai-2026) есть [вводный справочник](https://github.com/justxor/math-for-ai-2026/blob/main/BASICS.md), 24 файла в `modules/` и 27 блокнотов Jupyter с ячейками кода.
2. **Решать задачи.** В [MachineLearningRoadmap](https://github.com/justxor/MachineLearningRoadmap) есть [10 заданий](https://github.com/justxor/MachineLearningRoadmap/tree/main/practice-tasks) с [отдельными решениями](https://github.com/justxor/MachineLearningRoadmap/tree/main/practice-solutions) и [25 описаний лабораторных](https://github.com/justxor/MachineLearningRoadmap/tree/main/practice-labs). Среди тем — прогноз спроса, поиск аномалий в логах и оценка LLM.
3. **Выбрать язык материала.** У похожего по названию [Machinelearningroadmap2026](https://github.com/justxor/Machinelearningroadmap2026) основной README написан по-английски. Для практики с русскоязычными заданиями удобнее предыдущий репозиторий.

## Языки программирования, базы данных и смежные темы

| Тема | Где искать материал |
| :--- | :--- |
| Python | [Карта курса](https://github.com/justxor/pythonroamap2026/blob/main/course/MAP.md) в [pythonroamap2026](https://github.com/justxor/pythonroamap2026), примеры с тестами в [python-primery-koda-2026](https://github.com/justxor/python-primery-koda-2026). Отдельно про парсинг — [Pythonparsing-](https://github.com/justxor/Pythonparsing-) |
| Go | [Golang](https://github.com/justxor/Golang) и [sobesrazborgoogle](https://github.com/justxor/sobesrazborgoogle) — подготовка к собеседованиям по Go. [golangroadmap2026](https://github.com/justxor/golangroadmap2026) — форк [Develp10/golangroadmap2026](https://github.com/Develp10/golangroadmap2026) |
| C++ и ассемблер | [cpproadmap2026](https://github.com/justxor/cpproadmap2026) — программа обучения. В [cpppracticeru](https://github.com/justxor/cpppracticeru) из отдельных заданий в `tasks/` есть FizzBuzz. В [-ASMLingsru](https://github.com/justxor/-ASMLingsru) — 20 примеров `.asm` |
| Kotlin и C# | [Kotlin-2026-](https://github.com/justxor/Kotlin-2026-) — маршрут по Kotlin. [zero-csharp-ru](https://github.com/justxor/zero-csharp-ru) — форк [OnurGumus/zero-csharp](https://github.com/OnurGumus/zero-csharp) про нативный C# |
| SQL и PostgreSQL | [postgresql-deep-dive-ru](https://github.com/justxor/postgresql-deep-dive-ru) — основы, продвинутые темы и [шесть задач с данными и ответами](https://github.com/justxor/postgresql-deep-dive-ru/blob/main/CHALLENGES.md). Например, как выбрать последнее событие, если время у двух записей совпало. В [PythonRoadmap](https://github.com/justxor/PythonRoadmap) единственный файл — памятка об оптимизации SQL |
| Потоки событий | [KAFKAFREECOURSR](https://github.com/justxor/KAFKAFREECOURSR) — курс по Apache Kafka в README |
| Робототехника | [robotics-roadmap-2026](https://github.com/justxor/robotics-roadmap-2026) — схемы подключения, примеры для Arduino и Python |
| Игры | [awesome-decomp-games-ru](https://github.com/justxor/awesome-decomp-games-ru) — каталог проектов декомпиляции, рекомпиляции и нативных портов |
| Другие материалы | [Itchannelstelegram](https://github.com/justxor/Itchannelstelegram) — список каналов. В [my-first-blog](https://github.com/justxor/my-first-blog) рядом с проектом блога сохранён каталог Python-окружения `env/` |

## Где пока нет курса

- **Без коммитов** на дату проверки — [ai-agents-course-ru](https://github.com/justxor/ai-agents-course-ru), [DevOps_Interview_ru](https://github.com/justxor/DevOps_Interview_ru), [golangparsing](https://github.com/justxor/golangparsing) и [Vibecodingroadmap](https://github.com/justxor/Vibecodingroadmap). Для практики по DevOps ищи `devops-practice-ru`, для подготовки к собеседованию — `devops-interview-2026`.
- **Заготовки** — [computer-from-scratch-ru](https://github.com/justxor/computer-from-scratch-ru) и [claudefullguide](https://github.com/justxor/claudefullguide) содержат только краткое описание. В [Docker-cheat-sheet](https://github.com/justxor/Docker-cheat-sheet) единственный файл состоит из перевода строки. Материалы по контейнерам находятся в `Docker` и `Docker-Roamap-2026`.

Состав проверен по [GitHub API](https://api.github.com/users/justxor/repos?type=owner&per_page=100&sort=full_name) и файлам основных веток. Подробные проверки Linux и Claude Code вынесены в отдельные заметки. Для остальных материалов проверялся состав, без полного прохождения курсов.

#Обучение #Курсы #GitHub #Linux #DevOps #AI #Программирование
