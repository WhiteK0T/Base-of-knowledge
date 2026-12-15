---
создал заметку: 2026-12-15T16:20:00
author: WhiteK0T
tags:
  - AI
  - LLM
  - LocalLLM
  - FineTuning
  - OpenSource
  - Qwen
  - NVIDIA
Источник:
  - https://github.com/unslothai/unsloth
  - https://unsloth.ai/docs
  - https://unsloth.ai/docs/integrations/unsloth-start
  - https://unsloth.ai/docs/get-started/install/docker
  - https://github.com/unslothai/unsloth/releases
---

# 🦥 Unsloth — десктоп-приложение для запуска и обучения локальных LLM (Desktop, Studio, Core, Unsloth Start, GGUF и NVFP4)

[**Unsloth**](https://github.com/unslothai/unsloth) позволяет запустить модель локально, подготовить датасет, дообучить модель и проверить результат в чате. Для работы с кодом можно подключить к той же модели Claude Code или Codex через **Unsloth Start**.

## 🧭 Что выбрать

| Компонент | Для чего подходит | Как начать |
| :--- | :--- | :--- |
| [Desktop](https://unsloth.ai/docs/desktop) (бета) | Чат и обучение в приложении на Windows, macOS или Linux | Установить приложение, выбрать модель и вариант квантизации в Model Hub |
| [Studio](https://unsloth.ai/docs/new/studio) | Веб-интерфейс для локальной машины, рабочего сервера или Docker | Запустить `unsloth studio` и открыть адрес из терминала |
| [Core](https://unsloth.ai/docs/get-started/install/pip-install) | Обучение из Python, собственные скрипты и ноутбуки | Установить пакет `unsloth` в виртуальное окружение |
| [Start](https://unsloth.ai/docs/integrations/unsloth-start) | Запуск агента с локальной моделью | Выполнить `unsloth start` с именем клиента в каталоге проекта |

[Лицензии проекта](https://github.com/unslothai/unsloth#license) зависят от компонента. Для Python-пакета Core действует Apache-2.0, для интерфейса Studio — AGPL-3.0. Условия использования весов смотри в карточке конкретной модели.

## 🧬 Модели, обучение и память

- **Запуск.** В чате можно открыть локальные файлы или скачать модель с Hugging Face. Для [Qwen4-35B-A3B](../Model/Qwen4-35B-A3B%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D0%B0%D1%8F%20%D0%B3%D0%B8%D0%B1%D1%80%D0%B8%D0%B4%D0%BD%D0%B0%D1%8F%20MoE-%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D1%8C%20Alibaba%20%281M%20%D0%BA%D0%BE%D0%BD%D1%82%D0%B5%D0%BA%D1%81%D1%82%2C%20%D1%8D%D0%BD%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B0%2C%20GGUF%29.md) доступны GGUF, MLX и NVFP4. Выбор зависит от оборудования. На Apple Silicon есть MLX, для совместимых GPU доступен Vulkan. У некоторых моделей генерацию ускоряют MTP и DFlash 2.
- **Подготовка данных.** [Data Recipes](https://unsloth.ai/docs/new/studio/data-recipe) помогает собрать датасет из PDF, CSV и DOCX. Перед обучением проверь получившиеся пары вопросов и ответов.
- **Обучение.** В зависимости от архитектуры доступны LoRA, QLoRA, полное дообучение, предварительное обучение, DPO и GRPO. Помимо языковых моделей, проект поддерживает обучение моделей для изображений, синтеза речи и эмбеддингов.
- **Экспорт.** В [Studio](https://unsloth.ai/docs/new/studio/export) можно сохранить адаптер LoRA, объединить его с базовой моделью или конвертировать результат в GGUF. Для адаптера понадобится совместимая базовая модель. Возможность экспорта в FP8 или NVFP4 проверяй для выбранной архитектуры и способа конвертации.

### Сколько памяти нужно

Для чата и Data Recipes можно использовать CPU. Для обучения [разработчики рекомендуют](https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements) GPU NVIDIA, AMD, Intel или Mac с MLX. Ниже приведены **минимальные оценки видеопамяти для дообучения**. Длинный контекст и большой батч повышают расход памяти.

| Размер модели | QLoRA, база 4 бита | LoRA, база 16 бит |
| :--- | ---: | ---: |
| 8B | 6 ГБ | 22 ГБ |
| 14B | 8,5 ГБ | 33 ГБ |
| 32B | 26 ГБ | 76 ГБ |

Для **инференса** учитывай размер весов после квантизации, объём KV-кэша и возможность вынести часть данных на SSD. Например, для [Qwen4 в UD-IQ4_XS](https://unsloth.ai/docs/models/qwen4) авторы ориентируются на 24 ГБ суммарной RAM и VRAM либо объединённой памяти. Таблица n-грамм (Engram) хранится на SSD.

> [!NOTE]
> **Как читать бенчмарки**
>
> Разработчики заявляют ускорение обучения в 2 раза и снижение расхода VRAM на 70%. Это ориентиры для отдельных сравнений. В [тестах Unsloth](https://unsloth.ai/docs/basics/unsloth-benchmarks) зафиксированы оборудование, набор данных, размер батча и ранг LoRA. Для своего проекта сравни время шага, пиковую память и качество на одном и том же проверочном наборе.

## 📥 Установка и запуск

### Desktop

[Скачать установщик](https://unsloth.ai/download) можно для Windows (x64 и ARM64), macOS и Linux. Для Debian и Ubuntu есть `.deb` под x64 и ARM64. Для Gentoo и Arch Linux можно взять AppImage со [страницы проекта](https://github.com/unslothai/unsloth#unsloth-desktop-recommended) или запустить Studio в браузере.

| Система | Установка через пакетный менеджер |
| :--- | :--- |
| Windows | `winget install --id UnslothAI.Unsloth -e` |
| macOS | `brew install --cask unsloth` |

### Studio на Linux, WSL и macOS

[Установщик Studio](https://unsloth.ai/docs/new/studio/install) настраивает веб-интерфейс. На Gentoo, Debian, Ubuntu и Arch Linux можно использовать один и тот же скрипт. Перед запуском скачай его и проверь содержимое.

```bash
curl -fsSL https://unsloth.ai/install.sh -o unsloth-install.sh
less unsloth-install.sh
```

```bash
sh unsloth-install.sh
```

Если установщик уже запустил Studio, открой адрес из терминала. Для последующих запусков только на этом компьютере используй команду ниже.

```bash
unsloth studio -H 127.0.0.1 -p 8888
```

Открой [локальную Studio](http://127.0.0.1:8888) и задай пароль при первом входе. У Desktop свой механизм выбора порта. Если `8888` занят, приложение может выбрать другой порт.

> [!WARNING]
> **Удалённый доступ**
>
> Серверные инструменты по умолчанию включены и могут выполнять команды с правами пользователя, запустившего Studio. Для временного доступа через HTTPS-туннель Cloudflare разработчики рекомендуют отключать их с помощью `unsloth studio --secure --disable-tools`. Пароль администратора задаётся отдельно. Для неинтерактивного запуска предусмотрена переменная `UNSLOTH_STUDIO_PASSWORD`. [Настройки безопасности](https://unsloth.ai/docs/new/studio/security).

<details>
<summary>Docker на Linux с NVIDIA — Studio и JupyterLab</summary>

Понадобятся Docker, драйвер NVIDIA версии 570.26 или новее и [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html). Запускай из каталога проекта. Контейнер получит доступ к нему на запись через `/workspace/host`. Порты в примере привязаны к локальному компьютеру.

```bash
docker run -d --name unsloth --gpus all --ipc=host \
  --ulimit memlock=-1 --ulimit stack=67108864 \
  -p 127.0.0.1:8000:8000 -p 127.0.0.1:8888:8888 \
  -v "$PWD":/workspace/host \
  -v "$HOME/.cache/huggingface":/workspace/.cache/huggingface \
  -v unsloth-studio:/opt/unsloth-studio \
  unsloth/unsloth
docker logs -f unsloth
```

В контейнере **Studio** открывается на [порту 8000](http://127.0.0.1:8000), **JupyterLab** — на [8888](http://127.0.0.1:8888). Если локальная Studio уже занимает `8888`, замени вторую привязку на `127.0.0.1:8889:8888` и открывай JupyterLab на `8889`. Дождись строки **Unsloth container ready**. При первом входе в Studio используй имя `unsloth` и сгенерированный пароль. Не публикуй логи с паролями. Нажми `Ctrl+C`, чтобы закрыть просмотр логов и оставить контейнер запущенным.

Для AMD предусмотрен образ `unsloth/unsloth-rocm` со своими параметрами доступа к GPU. Если нужен только JupyterLab без Studio, используй `unsloth/unsloth:core`. [Инструкции для Docker](https://unsloth.ai/docs/get-started/install/docker).

</details>

<details>
<summary>Core для Python — Linux и WSL</summary>

Для примера с NVIDIA нужны рабочий драйвер и совместимая версия CUDA. Для обучения в Studio [поддерживаются версии Python 3.11–3.13](https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements). Сначала установи `uv` одним из способов.

| Система | Команда |
| :--- | :--- |
| Gentoo | `emerge --ask dev-python/uv` |
| Arch Linux | `sudo pacman -S --needed uv` |
| Debian / Ubuntu / WSL | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |

Открой новый терминал, если `uv` ещё не виден в `PATH`. В [инструкции для Linux](https://unsloth.ai/docs/get-started/install/linux) используется Python 3.13.

```bash
uv venv unsloth_env --python 3.13
source unsloth_env/bin/activate
uv pip install unsloth --torch-backend=auto
python -c 'from importlib.metadata import version; print(version("unsloth"))'
```

Для Windows [разработчики рекомендуют](https://github.com/unslothai/unsloth#unsloth-core-code-based) сначала выполнить `uv pip install torchao`, затем установить `unsloth`. Иначе при автоматическом выборе индекса PyTorch может установиться устаревшая версия Unsloth.

</details>

## 🔌 Локальный API и Unsloth Start

### Как проверить API

Загрузи модель, открой **Settings → API** и создай ключ. Сохрани его сразу, интерфейс покажет ключ только один раз. Для обычной Studio на порту `8888` запрос ниже покажет доступные модели. В Docker замени порт на `8000`. Для Desktop скопируй адрес из приложения.

```bash
read -rsp 'Ключ API Unsloth: ' UNSLOTH_API_KEY
printf '\n'
printf 'Authorization: Bearer %s\n' "$UNSLOTH_API_KEY" |
  curl -fsS -H @- http://127.0.0.1:8888/v1/models
unset UNSLOTH_API_KEY
```

В ответе проверь `id` модели и поле `loaded`. Для клиентов OpenAI доступны `/v1/chat/completions` и `/v1/responses`, для Anthropic — `/v1/messages`. Аудиомодели используют `/v1/audio/*` через опциональный `audio.cpp`. [Справочник API](https://unsloth.ai/docs/basics/api).

### Как подключить агента

[Unsloth Start](https://unsloth.ai/docs/integrations/unsloth-start) подбирает адрес сервера, ключ и параметры модели для запуска клиента. Установи нужный клиент и открой терминал в каталоге проекта. Если модель уже загружена, выбери команду из таблицы.

| Агент | Команда |
| :--- | :--- |
| [Claude Code](../Agents/Claude/Claude%20Code%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md) | `unsloth start claude` |
| [Codex CLI](../Agents/Codex/Codex%20CLI%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md) | `unsloth start codex` |
| Visual Studio Code | `unsloth start vscode` |
| DeepSeek Harness | `unsloth start dsh` |
| OpenCode | `unsloth start opencode` |
| Hermes Agent | `unsloth start hermes` |
| Pi | `unsloth start pi` |
| OpenClaw | `unsloth start openclaw` |

Можно указать модель явно. При стандартном локальном адресе Start запустит временный сервер, если Studio ещё не работает, и остановит его после выхода из агента. Уже запущенная Studio продолжит работать.

```bash
unsloth start claude --model unsloth/Qwen4-35B-A3B-GGUF:UD-IQ4_XS
```

Флаг `--lean` сокращает объём инструкций и набор инструментов. У Claude Code остаются Bash, Read, Edit и Write. В Codex CLI версии 0.147.0 и новее режим отключает дополнительные инструменты веб-поиска, просмотра изображений и делегирования. [Примеры запуска](https://github.com/unslothai/unsloth#-unsloth-start).

## 🎛️ Что изменилось в декабре 2026 года

Цифры ниже взяты из замеров разработчиков. Время шага обучения и скорость генерации измеряют разные операции.

- **[v0.1.933-beta, 11 декабря](https://github.com/unslothai/unsloth/releases/tag/v0.1.933-beta).** Появилась страница **More → Monitor** со скоростью генерации, загрузкой CPU и GPU, памятью и последними запросами. Для обучения Qwen4-35B-A3B в `UD-Q4_K_XL` на двух T4 в Kaggle доступен `offload_layers = "auto"`. В отдельном тесте на GPU с 22 ГБ время шага сократилось с 12,6 до 8,8 с.
- **[v0.1.934-beta, 12 декабря](https://github.com/unslothai/unsloth/releases/tag/v0.1.934-beta).** Исправлены проблемы производительности Qwen4. В серии релизов 0.1.933–0.1.934 разработчики сообщают об ускорении Qwen4 на M3 Max с MLX и DFlash 2 с 96 до 165 ток/с. Для QLoRA на Qwen3-8B с RTX 5090 время шага уменьшилось с 2,06 до 1,25 с.
- **[v0.1.935-beta, 15 декабря](https://github.com/unslothai/unsloth/releases/tag/v0.1.935-beta).** Добавлены поддержка DeepSeek-V4.1-Flash-1214, сохранённые ассистенты и групповой чат с несколькими моделями. По [расчётам для DeepSeek](https://unsloth.ai/docs/models/deepseek-v4.1-flash) вариант `UD-IQ1_S` занимает **233 ГБ** на SSD. Из них **110,6 ГБ** приходится на таблицу Engram, которую движок читает с диска. За счёт кэширования экспертов для запуска этого варианта указано около **64 ГБ RAM + VRAM** либо объединённой памяти. Для `UD-IQ2_XXS` оценка уже около 80 ГБ.

## 💡 Когда стоит использовать

- Для эксперимента с дообучением сравни ответы базовой модели и модели с адаптером на одних и тех же примерах. В Studio весь цикл доступен через интерфейс. Для повторяемых запусков из скрипта подойдёт Core. Ещё один вариант с настройками в YAML — [Soup](Soup%20%E2%80%94%20%D1%84%D0%B0%D0%B9%D0%BD%D1%82%D1%8E%D0%BD%20LLM%20%D0%B8%D0%B7%20%D0%BE%D0%B4%D0%BD%D0%BE%D0%B3%D0%BE%20YAML%20%28%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%E2%80%94%20VRAM-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0%20%D0%B2%D0%B5%D1%80%D0%BD%D0%B0%2C%20%D0%BD%D0%BE%20%D0%BD%D0%B0%20Python%203.13%2B%20pip%20%D1%82%D0%B8%D1%85%D0%BE%20%D1%81%D1%82%D0%B0%D0%B2%D0%B8%D1%82%20%D1%81%D1%82%D0%B0%D1%80%D1%83%D1%8E%200.72.4%29.md).
- Для запуска готового GGUF можно также использовать [llama.cpp](llama.cpp%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B3%D0%BE%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20GGUF.md), [Ollama](Ollama%20%E2%80%94%20%D0%BC%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM.md) или [LM Studio](LM%20Studio%20%E2%80%94%20%D0%B4%D0%B5%D1%81%D0%BA%D1%82%D0%BE%D0%BF-GUI%20%D0%B4%D0%BB%D1%8F%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM.md).
- Для MoE-моделей на NVIDIA Blackwell сравни [Basalt](Basalt%20%E2%80%94%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20%D0%BF%D0%BE%D0%B4%20NVIDIA%20Blackwell%20%28NVFP4%2C%20Qwen4-35B-A3B%2C%20OpenAI%20%D0%B8%20Anthropic%20API%29.md) с Unsloth. Если часть экспертов нужно держать в ОЗУ, посмотри также [Strata](Strata%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%B4%D0%BB%D1%8F%20Qwen3.8-Flash-Next%20%28125B%20MoE%29%20%D0%BD%D0%B0%20%D0%B8%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%B0%D1%80%D1%82%D0%B5%2012%20%D0%93%D0%91%20%28%2B32%E2%80%9364%20%D0%93%D0%91%20RAM%29%2C%20API%20OpenAI%20%D0%B8%20Anthropic.md). Для сравнения скорости зафиксируй модель, квантизацию, длину контекста и тип запроса.

## 🔗 Ссылки

- [Репозиторий Unsloth](https://github.com/unslothai/unsloth) · [Документация](https://unsloth.ai/docs) · [Блог](https://unsloth.ai/blog) · [История релизов](https://github.com/unslothai/unsloth/releases)
- [Руководства по моделям](https://unsloth.ai/docs/models/tutorials) · [Hugging Face](https://huggingface.co/unsloth) · [Docker Hub](https://hub.docker.com/r/unsloth/unsloth)
- [Discord](https://discord.gg/unsloth) · [Reddit](https://reddit.com/r/unsloth)
- Связанные: [Basalt](./Basalt%20%E2%80%94%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20%D0%BF%D0%BE%D0%B4%20NVIDIA%20Blackwell%20%28NVFP4%2C%20Qwen4-35B-A3B%2C%20OpenAI%20%D0%B8%20Anthropic%20API%29.md) · [Strata](./Strata%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%B4%D0%BB%D1%8F%20Qwen3.8-Flash-Next%20%28125B%20MoE%29%20%D0%BD%D0%B0%20%D0%B8%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%B0%D1%80%D1%82%D0%B5%2012%20%D0%93%D0%91%20%28%2B32%E2%80%9364%20%D0%93%D0%91%20RAM%29%2C%20API%20OpenAI%20%D0%B8%20Anthropic.md) · [llama.cpp](./llama.cpp%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B3%D0%BE%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20GGUF.md) · [Ollama](./Ollama%20%E2%80%94%20%D0%BC%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM.md) · [LM Studio](./LM%20Studio%20%E2%80%94%20%D0%B4%D0%B5%D1%81%D0%BA%D1%82%D0%BE%D0%BF-GUI%20%D0%B4%D0%BB%D1%8F%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM.md) · [Qwen4-35B-A3B](../Model/Qwen4-35B-A3B%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D0%B0%D1%8F%20%D0%B3%D0%B8%D0%B1%D1%80%D0%B8%D0%B4%D0%BD%D0%B0%D1%8F%20MoE-%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D1%8C%20Alibaba%20%281M%20%D0%BA%D0%BE%D0%BD%D1%82%D0%B5%D0%BA%D1%81%D1%82%2C%20%D1%8D%D0%BD%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B0%2C%20GGUF%29.md) · [LLMs-local — awesome-каталог](./LLMs-local%20%E2%80%94%20awesome-%D0%BA%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3%20%D0%B2%D1%81%D0%B5%D0%B3%D0%BE%20%D0%B4%D0%BB%D1%8F%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B3%D0%BE%20%D0%B7%D0%B0%D0%BF%D1%83%D1%81%D0%BA%D0%B0%20%D0%98%D0%98%20%28%D0%B4%D0%B2%D0%B8%D0%B6%D0%BA%D0%B8%2C%20UI%2C%20%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D0%B8%2C%20%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D1%8B%2C%20RAG%2C%20%D0%B6%D0%B5%D0%BB%D0%B5%D0%B7%D0%BE%2C%20%D0%B3%D0%B0%D0%B9%D0%B4%D1%8B%29.md)

#AI #LLM #LocalLLM #FineTuning #OpenSource #Qwen #NVIDIA
