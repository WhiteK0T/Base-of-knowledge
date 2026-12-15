---
создал заметку: 2026-12-14T06:34:00
author: WhiteK0T
tags:
  - AI
  - LLM
  - LocalLLM
  - MoE
  - NVIDIA
  - Qwen
  - OpenSource
Источник:
  - https://t.me/johenews/2446
  - https://github.com/jesdga95/basalt
  - https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
---

# 🪨 Basalt — локальный движок инференса под NVIDIA Blackwell (NVFP4, Qwen4-35B-A3B, OpenAI и Anthropic API)

**Basalt** (`jesdga95/basalt`, лицензия **MIT**, форк [Strata](./Strata%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%B4%D0%BB%D1%8F%20Qwen3.8-Flash-Next%20%28125B%20MoE%29%20%D0%BD%D0%B0%20%D0%B8%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%B0%D1%80%D1%82%D0%B5%2012%20%D0%93%D0%91%20%28%2B32%E2%80%9364%20%D0%93%D0%91%20RAM%29%2C%20API%20OpenAI%20%D0%B8%20Anthropic.md)) — локальный сервер инференса LLM с нативной поддержкой **OpenAI** и **Anthropic API**, веб-интерфейсом, continuous batching (до 64 параллельных запросов) и спекулятивным декодированием. В релизе **0.7.0** (декабрь 2026; актуальная ветка уже **0.7.3**) добавлена официальная поддержка [Qwen4-35B-A3B](../Model/Qwen4-35B-A3B%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D0%B0%D1%8F%20%D0%B3%D0%B8%D0%B1%D1%80%D0%B8%D0%B4%D0%BD%D0%B0%D1%8F%20MoE-%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D1%8C%20Alibaba%20%281M%20%D0%BA%D0%BE%D0%BD%D1%82%D0%B5%D0%BA%D1%81%D1%82%2C%20%D1%8D%D0%BD%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B0%2C%20GGUF%29.md) с NVFP4-квантованием экспертов и выносом невместившихся экспертов в ОЗУ.

> [!WARNING]
> **Только NVIDIA Blackwell (`sm_120` / `sm_121`)**
>
> В посте этот момент не упомянут, но Basalt **не работает** на видеокартах предыдущих поколений (RTX 40 / Ada, RTX 30 / Ampere, Hopper, RTX 20, GTX 10) и GPU AMD/Intel. Поддерживаются только **NVIDIA Blackwell**: десктопные RTX 50-й серии и RTX PRO Blackwell (`sm_120`), а также интегрированные Blackwell в **DGX Spark / GB10** и **RTX Spark / N1X** (`sm_121`). Нужен **CUDA Toolkit 13+**.

## 🧬 Характеристики и возможности

| Параметр | Значение |
| :--- | :--- |
| Репозиторий / лицензия | [jesdga95/basalt](https://github.com/jesdga95/basalt) · **MIT** (~6,8k звёзд) |
| Актуальная версия | **0.7.3** (после 0.7.0 вышли 0.7.1 с фиксом обрезки длинных промптов и 0.7.2 с MXFP8 и peer multi-GPU) |
| Железо | NVIDIA Blackwell (`sm_120` / `sm_121`), CUDA 13+, x86-64 (AVX2) или Arm64 |
| ОС | Linux x64/Arm64, Windows 10 1903+ x64, Windows on Arm (RTX Spark, CUDA 13.4+) |
| Формат моделей | Самодостаточные пакеты **`.basalt`** (веса, токенизатор, vision tower, драфтеры в одном файле) |
| API | **OpenAI-совместимый** (`/v1/chat/completions`) и **Anthropic-совместимый** + встроенный Web UI |
| Батчинг | Continuous batching до **64 одновременных запросов** (один запрос при этом получает весь контекст) |
| Поддерживаемые модели | `Qwen4-35B-A3B`, `Qwen3.8-Flash-Next`, `Qwen3.8-27B`, `Qwen3.6-35B-A3B`, `DeepSeek-V4.1-Flash`, `Hy4-flash`, `Inkling 2 Mini`, `ERNIE-5.5-Flash`, `Gemma 4` (26B/31B), `GLM-5.3-Flash` |
| Мультимодальность | Изображения и документы (PDF/текст); видео для `Qwen4-35B-A3B`, `Qwen3.8-Flash-Next` и `Qwen3.8-27B` (`--vision` + FFmpeg) |

## 🔬 Как устроен пакет `Qwen4-35B-A3B` в Basalt

Пакет `jesdga/Qwen4-35B-A3B-Basalt` собран в двух вариантах:

| Файл | Размер | Эксперты | Плотные слои | Энграмма (PLE) | Для каких карт |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`Qwen4-35B-A3B-NVFP4.basalt`** | **34,4 ГБ** | NVFP4 (GPTQ-калибровка) | `int8` / `FP8` | `IQ4_NL` (~11 ГиБ) | RTX 5090 32 ГБ (все эксперты в VRAM), RTX 5060 Ti / 5070 Ti / 5080 16 ГБ (часть в ОЗУ) |
| **`Qwen4-35B-A3B-MXFP8.basalt`** *(0.7.2+)* | **61,9 ГБ** | MXFP8 (E4M3) | `Q8_0` / `int8` | `Q8_0` (~20 ГиБ) | Карты на 96 ГБ (или 32 ГБ с частичным оффлоадом) |

Ключевые инженерные решения в NVFP4-пакете:

- **16-битные активации на декодировании:** 4-битные активации (`W4A4`) используются только на `prefill`. На декодировании переход к `W4A4` ухудшал KLD до `0,107` и срезал ~1,5 п.п. top-1, поэтому декодирование идёт с 16-битными активациями.
- **Энграмма (n-gram таблица) в `IQ4_NL`:** по умолчанию читается прямо с SSD, а с флагом `--ple-io ram` загружается в системную ОЗУ (~11 ГиБ) ради ускорения выборок.
- **Два встроенных драфтера:** на одной видеокарте по умолчанию работает блочный **DFlash 2** (`RadixArk/Qwen4-35B-A3B-Dflash2`, черновик на 7 токенов за проход), а в мульти-GPU режимах — родной **MTP** (выбирается вручную через `--drafter mtp`, отключается через `--spec 0`). Черновые токены верифицируются основной моделью, поэтому greedy-вывод побитово совпадает с режимом без драфтера.
- **Быстрый старт:** в 0.7.0 время готовности `basalt serve` сократили с ~13 с до **0,13–0,16 с**.

## 📊 Скорость и качество (`Qwen4-35B-A3B`)

### Скорость декодирования (RTX 5090 @ 400 Вт, `--kv int8 --ple-io ram`)

| Сценарий | Без драфтера (`--spec 0`) | MTP (`--drafter mtp`)¹ | DFlash 2 (по умолчанию) |
| :--- | :---: | :---: | :---: |
| Обычный текст (prose) | 312 ток/с | 385–437 ток/с | 346–410 ток/с |
| Чат (conversation) | 312 ток/с | 433–529 ток/с | 469–531 ток/с |
| Структурированный вывод | 313 ток/с | 593–1 052 ток/с | **1 060–1 099 ток/с** |

¹ Верхние значения MTP получены с обновлёнными весами MTP от Qwen (07.12.2026).

На предсказуемом структурированном выводе скорость с DFlash 2 достигает **1 099 ток/с**. Без драфтера скорость составляет около **312 ток/с**.

- **Prefill (32K контекст):** ~31 173–31 466 ток/с.
- **Continuous batching (структурированный вывод):** до **4 351 ток/с** на 8 запросах и **5 585–6 740 ток/с** на 32 одновременных запросах.
- **16 ГБ VRAM (RTX 5060 Ti с оффлоадом экспертов в ОЗУ):** до 334 ток/с на структурированном выводе и ~172 ток/с в чате.
- **2×RTX 5060 Ti в `--gpu-mode peer` (0.7.2+):** ~300 ток/с при 500K контекста и `--kv int8`.

### Качество против эталона BF16 в vLLM (417 диалогов, 205 459 токенов)

| Пакет | Средний KLD | Top-1 общий | Top-1 код | Top-1 ризонинг | Top-1 чат / мультиязык |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **NVFP4 (`IQ4_NL` PLE)** | **0,0711** | **93,67%** | **97,62%** | **97,79%** | 91,36% / 91,19% |
| **MXFP8 (`Q8_0` PLE)** | **0,0390** | **95,37%** | **98,28%** | **98,23%** | 93,65% / 93,72% |

## 🚀 Установка и запуск

В [релизах на GitHub](https://github.com/jesdga95/basalt/releases) есть готовые архивы для Linux и Windows (`x64` и `Arm64`), а также `Dockerfile`. *(Entware на роутере не рассматривается — требуется NVIDIA Blackwell и CUDA 13+.)*

> [!NOTE]
> **Требования готовых Linux-бинарников**
>
> Пресобранные архивы требуют **glibc ≥ 2.38** и `libstdc++` с `GLIBCXX_3.4.32` (GCC 13+). На **Ubuntu 22.04** (`glibc 2.35`) они не запустятся — там собирай из исходников или используй Docker-образ. На **Debian 13 / Ubuntu 24.04+**, **Arch** и актуальном **Gentoo** бинарники работают напрямую.

### Зависимости для сборки из исходников

```bash
# Gentoo (CUDA 13 из dev-util/nvidia-cuda-toolkit, GCC 13+)
emerge --ask dev-build/cmake dev-build/ninja dev-vcs/git dev-lang/python:3.12

# Debian 13 / Ubuntu 24.04+
sudo apt update && sudo apt install -y git cmake ninja-build g++ python3 python3-venv

# Arch Linux
sudo pacman -S git cmake ninja gcc python cuda
```

Сборка из исходников (можно собрать только нужную модель через `-DBASALT_MODELS=qwen4exp`, чтобы ускорить компиляцию):

```bash
git clone https://github.com/jesdga95/basalt && cd basalt
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DBASALT_MODELS=all
cmake --build build
# Итоговые бинарники: bin/basalt, bin/basalt-bench, bin/basalt-vision
```

### Скачивание модели и запуск сервера

```bash
# Скачать NVFP4-пакет Qwen4-35B-A3B (34,4 ГБ)
hf download jesdga/Qwen4-35B-A3B-Basalt Qwen4-35B-A3B-NVFP4.basalt --local-dir models

# Быстрый запуск из CLI (энграмма в ОЗУ, KV-кэш в int8, контекст 131K)
./bin/basalt serve models/Qwen4-35B-A3B-NVFP4.basalt \
  --kv int8 --ple-io ram --max-context 131072 --port 8080
```

Либо через конфиг `basalt_config.json` (версия схемы 2):

```json
{
  "version": 2,
  "models": [
    {
      "model": "models/Qwen4-35B-A3B-NVFP4.basalt",
      "alias": "qwen4",
      "gpu": 0,
      "kv": "int8",
      "max-context": 262144
    }
  ],
  "server": {
    "port": 8080
  }
}
```

```bash
./bin/basalt serve --config basalt_config.json
```

После запуска сервера проверь его готовность в другом терминале.

```bash
curl -s http://127.0.0.1:8080/health
```

> [!TIP]
> **Не забудь про `max_tokens` в клиенте**
>
> В Basalt по умолчанию на рассуждения (thinking) выделяется **3/4 от `max_tokens`** (при лимите 16K это ~12K на мысли). Qwen рекомендует до **262K токенов** на thinking для сложных агентских задач, поэтому в клиенте (Claude Code, Open WebUI и т.п.) нужно поднимать `max_tokens` либо задавать фиксированный резерв под финальный ответ параметром `answer-room` в конфиге.

### Подключение к инструментам

Сервер слушает `127.0.0.1:8080` и отдаёт одновременно **OpenAI API** (`/v1/chat/completions`) и **Anthropic API** (`/v1/messages`). Его можно подключать напрямую к Claude Code / Codex CLI или завести в общий стек через [LiteLLM](../ProxyLLM/LiteLLM%20%E2%80%94%20%D0%B5%D0%B4%D0%B8%D0%BD%D1%8B%D0%B9%20%D1%88%D0%BB%D1%8E%D0%B7%20%28proxy%29%20%D0%BA%20100%2B%20LLM.md).

## 💡 Когда стоит использовать

- **Да**, если есть видеокарта **NVIDIA RTX 50-й серии** (от 5060 Ti 16 ГБ до 5090 32 ГБ) или **DGX / RTX Spark**: по скорости генерации, continuous batching и качеству NVFP4 на Blackwell Basalt заметно обходит универсальный `llama.cpp`.
- **Нет**, если стоит RTX 40/30/20, GTX 10 или GPU AMD/Apple — движок просто не запустится; на таком железе используй [llama.cpp](./llama.cpp%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B3%D0%BE%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20GGUF.md), [Strata](./Strata%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%B4%D0%BB%D1%8F%20Qwen3.8-Flash-Next%20%28125B%20MoE%29%20%D0%BD%D0%B0%20%D0%B8%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%B0%D1%80%D1%82%D0%B5%2012%20%D0%93%D0%91%20%28%2B32%E2%80%9364%20%D0%93%D0%91%20RAM%29%2C%20API%20OpenAI%20%D0%B8%20Anthropic.md) или [Magnitude](./Magnitude%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%2C%20%D1%80%D0%B0%D1%81%D0%BA%D0%BB%D0%B0%D0%B4%D1%8B%D0%B2%D0%B0%D1%8E%D1%89%D0%B8%D0%B9%20MoE-%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D1%8C%20%D0%BF%D0%BE%20GPU%2C%20%D0%9E%D0%97%D0%A3%20%D0%B8%20SSD%3A%20Qwen3.8-Flash-Next%20180B%20%D0%BD%D0%B0%20Mac%20%D0%B8%20RTX%203060%2C%20%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B0%2C%20Docker%2C%20API.md).
- Если нужна модель вне списка 10 поддерживаемых архитектур Basalt — формат `.basalt` специфичен для движка, универсальным остаётся GGUF.

## 🔗 Ссылки

- Репозиторий: [github.com/jesdga95/basalt](https://github.com/jesdga95/basalt) · Сайт: [basaltllm.com](https://basaltllm.com)
- Пакет Qwen4-35B-A3B: [huggingface.co/jesdga/Qwen4-35B-A3B-Basalt](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt)
- Источник новости: [@johenews/2446](https://t.me/johenews/2446)
- Связанные: [Qwen4-35B-A3B — открытая гибридная MoE-модель](../Model/Qwen4-35B-A3B%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D0%B0%D1%8F%20%D0%B3%D0%B8%D0%B1%D1%80%D0%B8%D0%B4%D0%BD%D0%B0%D1%8F%20MoE-%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D1%8C%20Alibaba%20%281M%20%D0%BA%D0%BE%D0%BD%D1%82%D0%B5%D0%BA%D1%81%D1%82%2C%20%D1%8D%D0%BD%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B0%2C%20GGUF%29.md) · [Strata — движок для Qwen MoE](./Strata%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%B4%D0%BB%D1%8F%20Qwen3.8-Flash-Next%20%28125B%20MoE%29%20%D0%BD%D0%B0%20%D0%B8%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%B0%D1%80%D1%82%D0%B5%2012%20%D0%93%D0%91%20%28%2B32%E2%80%9364%20%D0%93%D0%91%20RAM%29%2C%20API%20OpenAI%20%D0%B8%20Anthropic.md) · [llama.cpp](./llama.cpp%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B3%D0%BE%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20GGUF.md) · [LiteLLM](../ProxyLLM/LiteLLM%20%E2%80%94%20%D0%B5%D0%B4%D0%B8%D0%BD%D1%8B%D0%B9%20%D1%88%D0%BB%D1%8E%D0%B7%20%28proxy%29%20%D0%BA%20100%2B%20LLM.md) · [Unsloth — локальный запуск и дообучение моделей](Unsloth%20%E2%80%94%20%D0%B4%D0%B5%D1%81%D0%BA%D1%82%D0%BE%D0%BF-%D0%BF%D1%80%D0%B8%D0%BB%D0%BE%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%B4%D0%BB%D1%8F%20%D0%B7%D0%B0%D0%BF%D1%83%D1%81%D0%BA%D0%B0%20%D0%B8%20%D0%BE%D0%B1%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM%20%28Desktop%2C%20Studio%2C%20Core%2C%20Unsloth%20Start%2C%20GGUF%20%D0%B8%20NVFP4%29.md)

#AI #LLM #LocalLLM #MoE #NVIDIA #Qwen #OpenSource
