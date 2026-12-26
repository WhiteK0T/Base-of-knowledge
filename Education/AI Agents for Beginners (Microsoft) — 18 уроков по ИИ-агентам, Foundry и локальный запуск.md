---
создал заметку: 2026-12-27T01:20:08
author: WhiteK0T
tags:
  - Обучение
  - Курсы
  - AI
  - Агенты
  - Microsoft
  - Python
  - Azure
Источник:
  - https://t.me/bugnotfeature/29581
  - https://github.com/microsoft/ai-agents-for-beginners
  - https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/README.md
  - https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/STUDY_GUIDE.md
  - https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/00-course-setup/README.md
  - https://docs.github.com/en/github-models
---

# AI Agents for Beginners — курс Microsoft по разработке ИИ-агентов

[AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) — открытый курс Microsoft с примерами на Python и C#. Начинаешь с туристического помощника, который вызывает функции для поиска рейсов. Дальше разбираешь, как дать агенту доступ к документам, сохранить контекст разговора, разделить работу между несколькими агентами и запросить подтверждение перед действием.

**С чего начать.** Открой [русское оглавление](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/translations/ru/README.md) и [путеводитель по курсу](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/translations/ru/STUDY_GUIDE.md). Для первой практики с Azure подойдут уроки 01 и 04. Если хочешь запустить модель на своём компьютере, посмотри требования [урока 17](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/17-creating-local-ai-agents/README.md) до настройки облака.

## Что входит в курс

В [посте «Не баг, а фича»](https://t.me/bugnotfeature/29581) упомянуты 11 уроков. В [версии Microsoft от 18 декабря 2026 года](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/README.md) уже **18 уроков** и отдельный раздел [00 — настройка окружения](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/00-course-setup/README.md).

- У каждого урока есть текст, примеры кода и русская версия README. Перевод машинный, поэтому названия пакетов и параметры подключения лучше сверять с оригиналом.
- В каталогах уроков 01–18 лежат **38 ноутбуков Jupyter**. В одном уроке может быть несколько вариантов одной задачи, например на Python и C#.
- В английском и русском оглавлениях **13 ссылок на видео** для уроков 01–13. Уроки 14–18 можно пройти по тексту и коду. В начале урока 18 вместо идентификатора ролика пока стоит заглушка.

| Уроки | Что разбирают |
| --- | --- |
| [01](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/01-intro-to-ai-agents/README.md) · [02](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/02-explore-agentic-frameworks/README.md) · [03](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/03-agentic-design-patterns/README.md) | Когда нужен агент, как выбрать фреймворк и как устроены основные шаблоны проектирования. |
| [04](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/04-tool-use/README.md) · [05](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/05-agentic-rag/README.md) · [06](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/06-building-trustworthy-agents/README.md) | Вызов функций, поиск по документам (Agentic RAG), ограничения и участие человека в принятии решений. |
| [07](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/07-planning-design/README.md) · [08](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/08-multi-agent/README.md) · [09](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/09-metacognition/README.md) | Как составить план, распределить шаги между агентами и дать агенту проверить собственное решение. |
| [10](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/10-ai-agents-production/README.md) · [11](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/11-agentic-protocols/README.md) | Как наблюдать за работой агента в приложении и подключать внешние инструменты и других агентов через MCP, A2A и NLWeb. |
| [12](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/12-context-engineering/README.md) · [13](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/13-agent-memory/README.md) | Что передать модели в текущем запросе, как сократить длинную переписку и что запомнить между сессиями. |
| [14](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/14-microsoft-agent-framework/README.md) · [15](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/15-browser-use/README.md) · [16](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/16-deploying-scalable-agents/README.md) | Рабочие процессы в Microsoft Agent Framework, управление браузером и развёртывание агентов. |
| [17](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/17-creating-local-ai-agents/README.md) · [18](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/18-securing-ai-agents/README.md) | Локальный помощник с Qwen и журнал действий агента с цифровыми подписями. |

## Первая практика — поиск и бронирование рейса

В [ноутбуке урока 04](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/04-tool-use/code_samples/04-python-agent-framework.ipynb) данные о рейсах заданы прямо в Python. Можно разобраться в работе инструментов, даже если пока нет доступа к модели. В ячейке с функциями найди список направлений, таблицу доступности и расписание, затем сравни их с результатами вызовов.

| Действие | Что вернули учебные функции |
| --- | --- |
| Получить направления через `get_destinations` | Шесть городов, в том числе Берлин и Барселона. |
| Проверить места через `check_availability` | В Берлине мест нет, в Барселоне осталось три. |
| Найти рейс через `get_flight_info` | Из Лондона в Барселону (`LHR–BCN`) есть рейс BA 2042 за $350. Для `LHR–BER` прямого рейса в таблице нет. |

Эти три функции я запустил отдельно от декораторов фреймворка и без обращения к модели. В самом ноутбуке агент получает их как доступные инструменты.

Обрати внимание на последнюю ячейку. У `book_flight` задано `approval_mode="always_require"`, но авторы только выводят имя инструмента и режим подтверждения. В список инструментов агента он не включён. Даже при прямом вызове функция лишь сформирует строку с учебным номером брони.

**Задание для самопроверки.** Попроси агента найти поездку из Лондона в Берлин и предложить запасной вариант. Посмотри, проверил ли он отдельно доступность мест и наличие рейса. Если агент сообщил об успешной брони, найди в журнале вызов инструмента, который мог её создать.

## Как запустить примеры

### Через Microsoft Foundry

[GitHub Models закрыт с 30 июля 2026 года](https://docs.github.com/en/github-models). В [примере из урока 08](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/08-multi-agent/code_samples/workflows-agent-framework/python/01.python-agent-framework-workflow-ghmodel-basic.ipynb) сохранилось `ghmodel` в имени файла, но код уже использует `FoundryChatClient` и учётную запись Azure CLI.

Для основных облачных ноутбуков на Python порядок такой.

1. По [инструкции Microsoft](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/00-course-setup/README.md) подготовь Python 3.12+, Jupyter и Azure CLI. Установи зависимости из [requirements.txt](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/requirements.txt) и выбери то же окружение в качестве ядра ноутбука. Для отдельных примеров на C# нужен .NET SDK 10 или новее.
2. В подписке Azure выбери проект Microsoft Foundry с развёрнутой моделью. Для работы с готовым развёртыванием нужна роль `Foundry User` на проекте или эквивалентные права. Проверь [тарифы на модель и дополнительные сервисы](https://azure.microsoft.com/en-us/pricing/details/microsoft-foundry/).
3. Войди через `az login`. Скопируй [.env.example](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/.env.example) в `.env`. В `AZURE_AI_PROJECT_ENDPOINT` укажи адрес проекта, а в `AZURE_AI_MODEL_DEPLOYMENT_NAME` — имя развёртывания из своего проекта. Оно может отличаться от названия модели.
4. Открой [первый ноутбук](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/01-intro-to-ai-agents/code_samples/01-python-agent-framework.ipynb) и последовательно выполни ячейки. Код агента и его инструменты работают в ядре Jupyter, а запросы к модели уходят в Foundry через Responses API. Сам запуск ноутбука не создаёт постоянного агента в облаке.

### На своём компьютере без подписки Azure

Для [урока 17](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/17-creating-local-ai-agents/README.md) авторы рекомендуют сначала разобраться с инструментами (04), RAG (05), MCP (11) и Microsoft Agent Framework (14). Можно прочитать эти главы и перейти прямо к [локальному ноутбуку](https://github.com/microsoft/ai-agents-for-beginners/blob/f0de570ad689264df1af32b379bc1c1fce498363/17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb).

- **Окружение.** В уроке указаны Python 3.12+, от 8 ГБ оперативной памяти, комфортнее от 16 ГБ. Доступен запуск на CPU. Для первой загрузки модели и компонентов нужен интернет.
- **Модель.** Ноутбук через Foundry Local SDK 2.x загружает `qwen2.5-7b` и запускает локальный сервис. Клиент OpenAI обращается к нему через Chat Completions. У облачных примеров другой API, поэтому для первого локального запуска удобнее взять готовый ноутбук 17.
- **Практика.** Агент читает файлы учебного проекта, ищет по документам через Chroma и считает функции и пометки TODO. Последняя ячейка пропускает демонстрацию MCP, если не задана переменная `LOCAL_MCP_COMMAND`.

Облачный запуск и загрузку Qwen я не выполнял. Состав курса, настройки и пути к примерам сверены по [ревизии `f0de570`](https://github.com/microsoft/ai-agents-for-beginners/commit/f0de570ad689264df1af32b379bc1c1fce498363).

## 🔗 Связанные заметки

- [ИИ-агент и харнесс — собственный цикл агента на шести языках](Youtube/%D0%90%D1%80%D1%82%D1%91%D0%BC%20%D0%A8%D1%83%D0%BC%D0%B5%D0%B9%D0%BA%D0%BE/%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%20vs%20%D1%85%D0%B0%D1%80%D0%BD%D0%B5%D1%81%D1%81%20%E2%80%94%20%D0%B2%20%D1%87%D1%91%D0%BC%20%D1%80%D0%B0%D0%B7%D0%BD%D0%B8%D1%86%D0%B0%20%D0%B8%20%D1%81%D0%B2%D0%BE%D0%B9%20%D1%85%D0%B0%D1%80%D0%BD%D0%B5%D1%81%D1%81%20%D0%BD%D0%B0%206%20%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0%D1%85%20%28LLM%2C%20tools%2C%20%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BD%D1%8B%D0%B9%20%D1%86%D0%B8%D0%BA%D0%BB%3B%20Agentic%20OS%2C%20%D1%81%D0%B0%D0%BC%D0%BE%D0%BE%D0%B1%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%2C%20RLM%2C%20%D0%BF%D0%BE%D0%B4%D0%BF%D0%B8%D1%81%D0%BA%D0%B8%2C%20prompt%20injection%29.md) — как устроен вызов инструментов без готового фреймворка.
- [Визуальное руководство по обвязкам ИИ-агентов](../AI/Agents/%D0%92%D0%B8%D0%B7%D1%83%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE%20%D0%BF%D0%BE%20%D0%BE%D0%B1%D0%B2%D1%8F%D0%B7%D0%BA%D0%B0%D0%BC%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%E2%80%94%20Pi%2C%20OpenCode%2C%20Hermes%20%D0%B8%20OpenClaw.md) — как Pi, OpenCode, Hermes и OpenClaw работают с контекстом, памятью и субагентами.
- [Claude Academy](Claude%20Academy%20%28Anthropic%29%20%E2%80%94%20%D0%B1%D0%B5%D1%81%D0%BF%D0%BB%D0%B0%D1%82%D0%BD%D0%B0%D1%8F%20%D0%B0%D0%BA%D0%B0%D0%B4%D0%B5%D0%BC%D0%B8%D1%8F%20%D0%BF%D0%BE%20Claude%20%2824%20%D0%BA%D1%83%D1%80%D1%81%D0%B0%20%D0%B8%20293%20%D0%BC%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B0%2C%20%D0%BD%D0%BE%20%D1%83%D1%80%D0%BE%D0%B2%D0%BD%D0%B5%D0%B9%20%D1%82%D1%80%D0%B8%2C%20%D0%B0%20%D0%BD%D0%B5%20%D1%88%D0%B5%D1%81%D1%82%D1%8C%3B%20%D1%81%D0%B5%D1%80%D1%82%D0%B8%D1%84%D0%B8%D0%BA%D0%B0%D1%82%D0%BE%D0%B2%20%D0%BF%D1%8F%D1%82%D1%8C%29.md) — курсы Anthropic по Claude и работе с API.

#Обучение #Курсы #AI #Агенты #Microsoft #Python #Azure
