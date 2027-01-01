---
создал заметку: 2026-06-09T12:00:00
author: WhiteK0T
tags:
  - LiteLLM
  - LLM
  - Proxy
  - Gateway
  - AI
Источник:
  - https://www.litellm.ai/
  - https://github.com/BerriAI/litellm
  - https://docs.litellm.ai/
---

# 🔀 LiteLLM — единый шлюз (proxy) к 100+ LLM

[**LiteLLM**](https://github.com/BerriAI/litellm) (BerriAI, лицензия **MIT**, ~49.7k★) — open-source **AI-шлюз (LLM Gateway)**, который даёт доступ к **100+ провайдерам LLM** (OpenAI, Anthropic, Azure, Bedrock, Gemini, а также локальным — Ollama, **LM Studio**, vLLM) через **единый OpenAI-совместимый API**. Любой запрос приводится к формату OpenAI, поэтому клиенту не нужно знать, какой провайдер стоит за моделью.

Поставляется в двух видах:

| Форма | Что это | Когда |
| :--- | :--- | :--- |
| **Python SDK** (`pip install litellm`) | библиотека `litellm.completion(...)` прямо в коде | один скрипт/приложение |
| **Proxy Server / Gateway** (Docker) | отдельный сервис с `config.yaml`, слушает порт `4000` | команда/несколько клиентов, общий учёт и ключи |

## ✨ Зачем нужен (proxy)

- **Единая точка входа.** Один URL и формат OpenAI на все модели — меняешь бэкенд, не трогая клиентов.
- **Виртуальные ключи** (`virtual keys`) — выдаёшь ключи пользователям/командам, не светя реальные API-ключи провайдеров.
- **Учёт расходов и бюджеты** (spend tracking) с привязкой к ключу/юзеру/команде; лимиты **RPM/TPM**.
- **Надёжность:** балансировка нагрузки, ретраи, **fallback** между провайдерами при сбоях.
- **Observability:** логирование в Langfuse, MLflow, Arize Phoenix, Langsmith, OpenTelemetry.
- **Guardrails**, а в Enterprise — SSO/JWT/Audit Logs.

Среди пользователей OSS: Stripe, Netflix, Google ADK. Заявленная производительность proxy — `8ms P95 @ 1k RPS`.

## 🎛️ Подмена имён моделей (ключевой приём)

Главная фишка `config.yaml` — поле `model_name` это **публичный псевдоним**, который видит клиент, а `litellm_params.model` — реальный бэкенд. Это позволяет, например, **подсунуть локальную модель из LM Studio под именем `claude-haiku-4-5`** — и любой клиент, который умеет ходить в Claude/OpenAI-совместимый эндпоинт (Claude Code, IDE-плагины и т.п.), будет работать с локальной моделью, думая, что это облако.

> [!note] Префикс провайдера
> `model: lm_studio/<id-модели-в-LM-Studio>` — префикс `lm_studio/` говорит LiteLLM, как формировать запрос; `api_base` указывает на локальный сервер LM Studio (`/v1`). Для запроса из Docker-контейнера к хосту используется `host.docker.internal`.

> [!tip] `drop_params: true`
> Молча **выкидывает параметры, которые локальная модель не поддерживает** (вместо ошибки 400). Полезно, когда клиент шлёт OpenAI-специфичные поля, а LM Studio-модель их не понимает.

## ⚙️ Мой конфиг (`litellm-config.yaml`)

Два псевдонима: `claude-haiku-4-5` и `glm-5-turbo` — оба ведут на локальные модели в LM Studio. Закомментированный блок — запасной маппинг `glm-5-turbo` на другую модель.

```yaml
model_list:
  - model_name: claude-haiku-4-5
    litellm_params:
      model: lm_studio/google/gemma-4-26b-a4b
      api_base: http://host.docker.internal:1234/v1
      api_key: "os.environ/LM_STUDIO_API_KEY"

#  - model_name: glm-5-turbo
#    litellm_params:
#      model: lm_studio/google/gemma-4-26b-a4b
#      api_base: http://host.docker.internal:1234/v1
#      api_key: "os.environ/LM_STUDIO_API_KEY"
#      drop_params: true

  - model_name: glm-5-turbo
    litellm_params:
      model: lm_studio/qwen/qwen3.6-27b
      api_base: http://host.docker.internal:1234/v1
      api_key: "os.environ/LM_STUDIO_API_KEY"
      drop_params: true
```

> [!warning] Ключи в конфиге
> Создай вне репозитория файл `/root/proxy/litellm.env` со строкой `LM_STUDIO_API_KEY=<токен LM Studio>` и ограничь доступ к нему через `chmod 600 /root/proxy/litellm.env`. Значение `os.environ/LM_STUDIO_API_KEY` LiteLLM прочитает из окружения контейнера. Клиентам выдавай виртуальные ключи LiteLLM.

## 🚀 Скрипт запуска (`run-litellm-proxy.sh`)

Поднимает proxy в Docker, монтирует конфиг только на чтение, публикует порт **только на localhost** (`127.0.0.1:4000`) и прокидывает `host.docker.internal` на адрес docker-моста, чтобы из контейнера достучаться до LM Studio на хосте.

```bash
#!/bin/bash

docker run -d \
  --name litellm-proxy \
  --env-file /root/proxy/litellm.env \
  -v "/root/proxy/litellm-config.yaml:/app/config.yaml:ro" \
  -p 127.0.0.1:4000:4000 \
  --add-host=host.docker.internal:172.17.0.1 \
  ghcr.io/berriai/litellm:latest \
  --config /app/config.yaml
```

Разбор флагов:

| Флаг | Зачем |
| :--- | :--- |
| `-d` | запуск в фоне (detached) |
| `--name litellm-proxy` | имя контейнера |
| `--env-file` | передать контейнеру токен LM Studio и, при необходимости, настройки ключей и БД |
| `-v ...:/app/config.yaml:ro` | монтируем конфиг внутрь, **read-only** |
| `-p 127.0.0.1:4000:4000` | порт наружу только на localhost (не торчит в сеть) |
| `--add-host=host.docker.internal:172.17.0.1` | алиас на хост (стандартный адрес docker0-моста) для доступа к LM Studio |
| `ghcr.io/berriai/litellm:latest` | официальный образ |
| `--config /app/config.yaml` | путь к смонтированному конфигу |

### Проверка и обслуживание

```bash
docker logs -f litellm-proxy          # смотреть логи
curl http://127.0.0.1:4000/v1/models  # список доступных моделей
docker restart litellm-proxy          # после правки конфига
docker rm -f litellm-proxy            # снести контейнер
```

## 🔌 Как обращаться

После старта эндпоинт OpenAI-совместимый — `http://127.0.0.1:4000`. Запрашиваешь модель по её псевдониму (`model_name`):

```bash
curl http://127.0.0.1:4000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-haiku-4-5",
    "messages": [{"role": "user", "content": "Привет!"}]
  }'
```

## 🔑 Виртуальные ключи

Выдай IDE, боту и CI по отдельному ключу. Если токен бота утёк, его можно заблокировать отдельно. IDE и CI продолжат работать.

| Ключ | Кто его использует | Для чего |
| :--- | :--- | :--- |
| `LM_STUDIO_API_KEY` | LiteLLM → LM Studio | Доступ к локальному серверу моделей |
| `LITELLM_MASTER_KEY` | Администратор → LiteLLM | Управление ключами, пользователями и командами |
| Виртуальный ключ | IDE, бот или CI → LiteLLM | Доступ к разрешённым псевдонимам в пределах лимитов ключа |

### Как включить в Docker

Для [виртуальных ключей](https://docs.litellm.ai/docs/proxy/virtual_keys) и учёта расходов нужен PostgreSQL. В `/root/proxy/litellm.env` к токену LM Studio добавь следующие строки. Значения в угловых скобках замени своими.

```dotenv
DATABASE_URL=postgresql://litellm:<пароль>@postgres:5432/litellm
LITELLM_MASTER_KEY=sk-<случайная строка>
LITELLM_SALT_KEY=sk-<другая случайная строка>
```

- `postgres` — имя сервера БД, доступное **из контейнера**. Если PostgreSQL работает в соседнем контейнере с именем `postgres`, подключи оба к одной пользовательской сети Docker через `--network`. Для БД на хосте укажи `host.docker.internal` и разреши подключение из сети контейнера. База и пользователь должны существовать.
- Для каждой случайной строки отдельно выполни `openssl rand -hex 32`. Сохрани префикс `sk-`. [`LITELLM_SALT_KEY`](https://docs.litellm.ai/docs/proxy/docker_quick_start) используется для шифрования учётных данных провайдеров, добавленных через UI. Сохрани его при обновлениях.
- После изменения `--env-file` или его содержимого **пересоздай контейнер**. Обычный `docker restart` сохраняет старое окружение. После включения авторизации к запросам `/v1/models` и `/v1/chat/completions` выше добавляй `Authorization: Bearer <виртуальный ключ>`.

### Как выдать ключ для IDE и проверить доступ

В [панели LiteLLM](http://127.0.0.1:4000/ui) ключи доступны в разделе **Virtual Keys**. Через API можно сделать то же самое. В примере ниже нужны Bash, `curl` и `jq`. Мастер-ключ вводится в терминале администратора, а выданный ключ сохраняется в переменной текущей оболочки.

```bash
PROXY=http://127.0.0.1:4000
read -rsp 'Мастер-ключ LiteLLM: ' LITELLM_MASTER_KEY
printf '\n'
IDE_KEY=$(
  printf 'Authorization: Bearer %s\n' "$LITELLM_MASTER_KEY" |
    curl -fsS "$PROXY/key/generate" -H @- -H 'Content-Type: application/json' \
      -d '{
        "key_alias": "ide-local",
        "models": ["glm-5-turbo"],
        "duration": "90d",
        "max_budget": 10,
        "budget_duration": "30d",
        "rpm_limit": 30,
        "tpm_limit": 60000,
        "max_parallel_requests": 3
      }' | jq -er '.key // empty'
)
unset LITELLM_MASTER_KEY
if [[ -n "$IDE_KEY" ]]; then
  printf 'Ключ ide-local получен и сохранён в переменной IDE_KEY.\n'
fi
```

Поле `key_alias` помогает найти ключ в панели. В `models` указываются **публичные имена** из `model_list`. Этот ключ даёт доступ только к `glm-5-turbo`. Чтобы связать расход с существующей командой или пользователем, при создании добавь в JSON поле `team_id` или `user_id` с соответствующим идентификатором.

Для подключения IDE укажи базовый URL `http://127.0.0.1:4000/v1` и сохрани значение `IDE_KEY` в хранилище секретов клиента до закрытия терминала. Для проверки денежного лимита на локальной модели сначала задай цены из раздела ниже.

```bash
printf 'Authorization: Bearer %s\n' "${IDE_KEY:?Ключ не получен}" |
  curl -sS -i "$PROXY/v1/chat/completions" -H @- -H 'Content-Type: application/json' \
    -d '{"model":"glm-5-turbo","messages":[{"role":"user","content":"Привет!"}]}'
```

Для проверки ограничения повтори запрос с `claude-haiku-4-5`. Шлюз должен отказать в доступе. Если ключ скомпрометирован, заблокируй его через панель или `POST /key/block` и выдай новый. Лимиты существующего ключа можно менять через `POST /key/update`.

## 💰 Учёт расходов и бюджеты

У ключа `ide-local` есть два независимых срока. Через **90 дней** он истечёт (`duration`). Каждые **30 дней** будет обновляться бюджет в **10 USD** (`budget_duration` и `max_budget`). Если деньги закончились на пятый день, следующие платные запросы по умолчанию получат `422 budget_exceeded` до сброса или увеличения бюджета.

| Что ограничиваем | Параметр | Как работает в примере |
| :--- | :--- | :--- |
| Расход за период | `max_budget` | 10 USD за 30 дней |
| Запросы в минуту | `rpm_limit` | До 30 запросов |
| Токены в минуту | `tpm_limit` | До 60 000 токенов, по умолчанию вход и выход вместе |
| Одновременные запросы | `max_parallel_requests` | Пока выполняются три запроса, четвёртый получает `429` |

[Бюджет](https://docs.litellm.ai/docs/proxy/budgets) можно задать ключу, пользователю или команде. Например, у команды общий лимит 25 USD, а у трёх её ключей — по 10 USD. Если первые два израсходовали по 10 USD, третьему доступно ещё 5 USD. Учитываются все применимые ограничения. Стоимость параллельных запросов может уточняться уже после их завершения, поэтому итоговая сумма может превысить лимит.

### Как считать стоимость локальной модели

Для известных платных моделей LiteLLM использует данные провайдера или таблицу цен. Для `glm-5-turbo` из примера запрос фактически обрабатывает локальная Qwen. Чтобы вести внутренний учёт в USD, можно задать [собственные цены](https://docs.litellm.ai/docs/proxy/custom_pricing). Добавь `model_info` в запись `glm-5-turbo` на одном уровне с `litellm_params` и перезапусти proxy.

```yaml
model_info:
  input_cost_per_token: 0.000001
  output_cost_per_token: 0.000003
```

Это условные **1 USD за миллион входных** и **3 USD за миллион выходных токенов**. Запрос с 2 000 токенов на входе и 500 на выходе обойдётся в `2 000 × 0,000001 + 500 × 0,000003 = 0,0035 USD`. При 1 000 таких запросов расход составит 3,50 USD, при 3 000 — 10,50 USD. Бюджета в 10 USD на весь второй объём уже не хватит. Эти цены служат для внутреннего учёта. LM Studio по ним денег не списывает.

Если явно поставить **обе цены в ноль**, LiteLLM пропустит проверку денежного бюджета для этой модели. Для защиты локальной видеокарты от перегрузки используй [лимиты RPM, TPM и параллельности](https://docs.litellm.ai/docs/proxy/rate_limits). При их превышении проверь причину `429` и заголовок `Retry-After`.

### Где смотреть расход

В ответе на тестовый запрос с флагом `-i` ищи заголовок `x-litellm-response-cost`. Для проверки накопленного расхода выполни в той же оболочке запрос с виртуальным ключом.

```bash
printf 'Authorization: Bearer %s\n' "${IDE_KEY:?Ключ не получен}" |
  curl -fsS "$PROXY/key/info" -H @- |
  jq '.info | {key_alias, spend, max_budget, budget_reset_at, expires}'
```

`spend` — расход за текущий период, `budget_reset_at` — дата сброса, `expires` — срок действия ключа. Для разбора по запросам и моделям есть раздел **Usage** в панели и [журнал расходов](https://docs.litellm.ai/docs/proxy/cost_tracking) (`GET /spend/logs/v2`).

## 📈 Что делать, если нагрузка выросла втрое

Допустим, один агент отправляет 10 запросов в минуту по 2 000 токенов каждый. Три таких агента дадут **30 RPM и 60 000 TPM**. Это весь минутный лимит `ide-local`, если они делят один ключ.

При среднем времени ответа 12 секунд для такого потока нужно в среднем `30 × 12 / 60 = 6` одновременных запросов. С лимитом в три запроса получится обслужить около `3 × 60 / 12 = 15` запросов в минуту. Если сервер справляется с шестью запросами одновременно, можно поднять `max_parallel_requests` через `/key/update`. Если время ответа резко растёт, ограничь параллельность на клиенте и поставь остальные задачи в очередь.

### Откуда берутся лишние запросы

Одна задача агента может включать несколько обращений к модели. Например, на чтение кода, выбор инструмента и разбор результата могут уйти три запроса. При сбоях нагрузку дополнительно умножают повторы. Если клиент делает до двух повторов, а LiteLLM ещё до двух на каждое обращение, то при ошибке, допускающей повтор, возможны **3 × 3 = 9 попыток** на один исходный запрос без учёта fallback. Проверь логи клиента и бэкенда за один интервал. Задай повторы на одном уровне и учитывай `Retry-After`.

### Как распределить запросы между серверами

В моём конфиге выше два псевдонима ведут на один сервер LM Studio. Если обе модели используют одну видеокарту, добавление новых ключей или псевдонимов не увеличит её производительность.

Если доступны три независимых сервера с одной и той же моделью, объедини их под одним `model_name`. Ниже пример замены записи `glm-5-turbo` в `model_list`. Вторая и третья машины должны быть доступны из контейнера по указанным именам. Для каждой задай собственный токен в `litellm.env` и пересоздай контейнер.

```yaml
model_list:
  - model_name: glm-5-turbo
    litellm_params:
      model: lm_studio/qwen/qwen3.6-27b
      api_base: http://host.docker.internal:1234/v1
      api_key: os.environ/LM_STUDIO_API_KEY
      drop_params: true
  - model_name: glm-5-turbo
    litellm_params:
      model: lm_studio/qwen/qwen3.6-27b
      api_base: http://lm-studio-2:1234/v1
      api_key: os.environ/LM_STUDIO_API_KEY_2
      drop_params: true
  - model_name: glm-5-turbo
    litellm_params:
      model: lm_studio/qwen/qwen3.6-27b
      api_base: http://lm-studio-3:1234/v1
      api_key: os.environ/LM_STUDIO_API_KEY_3
      drop_params: true

router_settings:
  routing_strategy: least-busy
  num_retries: 0
```

Сохрани остальные записи `model_list`. Если настроил внутренние цены, добавь одинаковый `model_info` всем трём копиям. [`least-busy`](https://docs.litellm.ai/docs/proxy/load_balancing) направляет запрос на сервер с наименьшим числом активных запросов. Клиент продолжает вызывать `glm-5-turbo`. Три независимые GPU могут обслужить больше клиентов одновременно, но одиночный ответ от этого втрое быстрее не станет.

### Что проверить при росте нагрузки

- **Модель.** Подай 10, 20 и 30 RPM на одном наборе промптов с одинаковым лимитом ответа. Для проверки мощности серверов выдели тестовый ключ с запасом по всем трём лимитам. Запиши успешные запросы в минуту, суммарные токены в секунду, время до первого токена, p95 времени ответа и число `429` и `5xx`. Если очередь растёт на стороне LM Studio, проверь загрузку GPU и запас VRAM.
- **Шлюз.** Если модели свободны, а CPU proxy загружен, проверь дополнительные воркеры или несколько экземпляров LiteLLM за балансировщиком. Для общих счётчиков лимитов нужен Redis. Без него три воркера могут независимо разрешить по 30 RPM одному ключу, то есть до 90 RPM суммарно.
- **PostgreSQL.** Все экземпляры должны работать с одной базой. При трёх экземплярах, двух воркерах на каждом и пуле из 10 соединений на воркер потребуется до 60 соединений. Оставь запас для остальных клиентов БД. [Рекомендации по масштабированию](https://docs.litellm.ai/docs/proxy/prod).

## 🔗 См. также

- [Amazon Ergo 1.0 — подключение Claude Code к Bedrock через LiteLLM](../Model/Amazon%20Ergo%201.0%20%E2%80%94%20MoE-%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D1%8C%20%D0%B4%D0%BB%D1%8F%20%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%20%D0%B8%20%D0%98%D0%98-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%281%2C1T-A55B%29.md)
- [MCP — серверы Model Context Protocol](../MCP/MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20Model%20Context%20Protocol.md)
- [AIUsage — как сопоставить токены Claude Code и Codex с расходами на API](../Monitoring/AIUsage%20%E2%80%94%20%D0%BA%D0%B2%D0%BE%D1%82%D1%8B%2C%20%D1%82%D0%BE%D0%BA%D0%B5%D0%BD%D1%8B%20%D0%B8%20%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B4%D1%8B%20Claude%20Code%20%D0%B8%20Codex%20%D0%BD%D0%B0%20macOS.md)
- [Сводная таблица AI-агентов для программирования (октябрь 2026)](../Agents/%D0%A1%D0%B2%D0%BE%D0%B4%D0%BD%D0%B0%D1%8F%20%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0%20AI-%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%20%D0%B4%D0%BB%D1%8F%20%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%20%28%D0%BE%D0%BA%D1%82%D1%8F%D0%B1%D1%80%D1%8C%202026%29.md)
- [Claude Code — гайд](../Agents/Claude/Claude%20Code%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md)
- [Basalt — локальный сервер с API OpenAI и Anthropic](../Local-LLM/Basalt%20%E2%80%94%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20%D0%BF%D0%BE%D0%B4%20NVIDIA%20Blackwell%20%28NVFP4%2C%20Qwen4-35B-A3B%2C%20OpenAI%20%D0%B8%20Anthropic%20API%29.md)

#LiteLLM #LLM #Proxy #Gateway #AI
