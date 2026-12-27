---
создал заметку: 2026-12-14T06:13:00
author: WhiteK0T
tags:
  - AI
  - LLM
  - Qwen
  - LocalLLM
  - GGUF
  - MoE
  - OpenSource
Источник:
  - https://huggingface.co/Qwen/Qwen4-35B-A3B
  - https://unsloth.ai/docs/models/qwen4
  - https://ollama.com/library/qwen4:35b-a3b
---

# 🧠 Qwen4-35B-A3B — открытая гибридная MoE-модель Alibaba (1M контекст, энграмма, GGUF)

Alibaba Qwen Team выпустила **Qwen4-35B-A3B** (4 декабря 2026, лицензия **Apache-2.0**) — первую открытую модель линейки Qwen 4 на серийной гибридной архитектуре, ранее обкатанной в `Qwen3.8-Flash-Next`. Модель нативно мультимодальна (текст, изображения, видео), поддерживает контекст до **1M токенов**, агентский кодинг, встроенный MTP-декодер и вынос таблицы n-gram эмбеддингов (энграммы) на диск.

> [!NOTE]
> **Почему на Hugging Face написано 57B, если модель называется 35B-A3B**
>
> Ядро MoE — **35B параметров** (активны **~3B** на токен). Дополнительно в чекпоинте лежат **20B параметров таблицы n-gram эмбеддингов (PLE / engram)** на 2-м слое и **2B модуля MTP** (Multi-Token Prediction). В сумме получается ~57B, но таблица энграмм не требует вычислений на GPU и может читаться с SSD через `mmap`.

## 🧬 Характеристики

| Параметр | Значение |
| :--- | :--- |
| Разработчик / релиз | Alibaba Qwen Team · 04.12.2026 (MTP обновлён 07.12.2026) |
| Лицензия | **Apache-2.0** (открытые веса, коммерческое использование разрешено) |
| Параметры | **35B** MoE (**3B активных**) + **20B** n-gram embedding + **2B** MTP (~57B всего) |
| Эксперты (MoE) | **256** маршрутизируемых (**8 активных**) + **1 общий**, `intermediate_dim = 512` |
| Слои (40 шт.) | `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))` |
| Контекст | **1 048 576 токенов (1M)** нативно |
| Входные модальности | Текст, изображения, видео (встроенный vision-энкодер) |
| Выход | Текст / tool calls (рекомендуемый лимит: до 262K на мысли + 131K на ответ) |
| Режимы рассуждений | `reasoning_effort`: `xhigh`, `high` (по умолчанию), `low`, `off` + `preserve_thinking` |
| Спекулятивное декодирование | Встроенный 1-слойный **MTP** (ускорение генерации ~1,2–1,35×) |

## 🔬 Архитектурные особенности

1. **Гибридное внимание (3:1):** на каждые три слоя линейного внимания **Gated DeltaNet** (32 головы V, 16 QK) приходится один слой разреженного **Qwen Sparse Attention** (16 Q, 2 KV, бюджет 512 блоков / 2048 токенов). За счёт этого KV-кэш растёт намного медленнее, чем у классических трансформеров, и реально работать с длинным контекстом локально.
2. **Таблица энграмм (PLE, 10M записей):** хранит биграммы и триграммы на 2-м слое. Добавляет «знания» без роста вычислений на токен и без расхода VRAM — при загрузке через `mmap` с SSD экономится **более 30% RAM/VRAM**.
3. **Управление рассуждениями (`reasoning_effort`):** по умолчанию включён `high` и `preserve_thinking=True` (сохранение мыслей между ходами). В многошаговых агентских задачах снижение effort до `low` не всегда ускоряет итог — поверхностный анализ чаще ведёт к ошибкам и повторным итерациям.
4. **Токенизатор:** референсная реализация Qwen4 использует `tiktoken` (`trust_remote_code=True`) и различает управляющие токены на уровне ID. Jinja-шаблон в `tokenizer-compat/` оставлен для совместимости.

## 📊 Бенчмарки: программирование и агентная разработка

### Кодинг и агенты (сравнение с Qwen 3.8, Inkling 2 Mini и Claude Opus 4.8)

Данные из карточки модели Qwen, лидербордов Artificial Analysis и Mercor (полные веса BF16/FP8, режим `high` / `xhigh`):

| Бенчмарк | Что проверяет | Qwen4-35B-A3B | Qwen3.8-Flash-Next (125B) | Qwen3.8-27B | Inkling 2 Mini | Claude Opus 4.8 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **DeepSWE v1.1** | Правки и багфиксы в репозиториях | **61,8** | 58,7 | 42,2 | 48,2 | 59,0 |
| **NL2Repo** | Сборка репозитория по описанию | 51,7 | 48,1 | 42,3 | 41,8 | **69,4** |
| **Terminal-Bench 4.1** | Агент в терминале (`mini-swe-agent`, `xhigh`) | 21,2 | **24,2** | 5,6 | 5,6 | 21,7 |
| **FrontierCode-AA 2.0** | Сложный алгоритмический кодинг | 16,1 | **27,1** | 14,9 | 15,1 | 15,3\* |
| **APEX-Agents v1.1** | Многошаговые агентские задачи (Mercor) | 59,0 | **61,0** | 47,5 | 50,9 | 48,9 |
| **AutomationBench-AA** | Автоматизация рабочих сценариев | **57,9** | 55,9 | 48,2 | 41,8 | 45,6 |
| **LHTB 2.0** (77 задач) | Длинный горизонт в терминале (`pass@0.95`) | **13 / 77** (#1 < 500B) | — | — | — | — |
| **GPQA Diamond** | Научное рассуждение (для ориентира) | 86,9 | 91,7 | 89,2 | 86,9 | **93,6** |

### Независимые лидерборды (агенты и веб-разработка)

| Модель | AA Intelligence Index | Arena Agent (Elo) | Arena WebDev (Elo) | LiveBench 2.0 |
| :--- | :---: | :---: | :---: | :---: |
| **Qwen4-35B-A3B** | **25** (`xhigh`, #1 в классе 4B–40B) | **1 087** (#46) | 1 563 (#56) | **61,1** *(Coding: 77,8)* |
| **Qwen3.8-27B** | 20 (`xhigh`) | 1 031 (#60) | 1 590 (#46) | 54,0 |
| **Inkling 2 Mini** | 20 | 1 003 (#64) | 1 560 (#57) | 54,9 |
| **Qwen3.8-Flash-Next** | 28 | 1 039 (#59) | **1 625** (#33) | — |
| **GPT-6 Luna** | 23–28 (`xhigh` / `max`) | 1 061–1 100 | 1 578 (#53) | 60,4 |
| **Claude Haiku 5.5** | 25–35 (`med`–`xhigh`) | **1 102** (#34) | 1 593 (#45) | **68,9** |

> [!NOTE]
> **Что показывают цифры на практике**
>
> - **Сильная сторона:** чётко поставленные задачи разработки, интеграции с API, вызовы инструментов (100% на блоках API/tool-use в LiveBench Coding), точечные правки в кодовой базе (`DeepSWE v1.1`) и автоматизация. По скорости прохождения задач в Artificial Analysis она почти вдвое быстрее `Qwen3.8-Flash-Next` (14,7 мин против 26,2 мин на задачу).
> - **Где проседает:** тяжёлые алгоритмические задачи (`FrontierCode-AA` 16,1 против 27,1 у `Flash-Next`), генерация крупных репозиториев с нуля против фронтира (`NL2Repo` 51,7 против 69,4 у Opus 4.8), веб-вёрстка (`WebDev Arena` ниже `Qwen3.8-27B`), а также длинные автономные прогоны без контроля (6 баллов на Long-Run / Delegated Operations в AA) и извлечение фактов из сверхдлинного контекста (`MLCR-AA` 6%).
> - **Оговорка для локального запуска:** лидерборды замерены на полных весах (BF16/FP8) при высоком `reasoning_effort` — на 4-битном GGUF реальный результат будет немного ниже.

## 📦 Квантизации GGUF и таблица энграмм

Оригинальные BF16-веса на HF весят ~114 ГБ (в `vLLM` на H200/B200 требуется 72,7 ГБ VRAM в BF16 или 39,7 ГБ в FP8 + RAM под энграмму). Для десктопа основная сборка — **Unsloth Dynamic v3.1** (`unsloth/Qwen4-35B-A3B-GGUF`) и официальные GGUF от `ggml-org` (`ggml-org/Qwen4-35B-A3B-GGUF`). Во все GGUF уже встроен MTP-слой.

| Квант (Unsloth UD v3.1) | Память (RAM + VRAM)¹ | Top-1 vs BF16 | Accuracy (4 бенча)² | Когда брать |
| :--- | :--- | :---: | :---: | :--- |
| **UD-IQ2_XXS / XS** | 12–16 ГБ | 85,4% | 93,8% | минимум для 16 ГБ (ставь `min_p=0.01` и `presence_penalty=1.5`) |
| **UD-Q3_K_XL** | 17–19 ГБ | 91,4% | 94,0% | машины с 16–18 ГБ памяти (RTX 5080 16 ГБ + короткий контекст) |
| **UD-IQ4_XS** | 21–24 ГБ | 91,8% | 95,2% | **старт для 24 ГБ VRAM / Unified Memory** (RTX 4090, RX 7900 XTX) |
| **UD-Q4_K_XL** | 24–25 ГБ | 93,2% | **95,0%** | **оптимум для 32 ГБ** (почти вровень с BF16 — 95,3%) |
| **UD-Q6_K_XL** | 29–31 ГБ | 94,5% | 94,9% | если есть 32–48 ГБ памяти |
| **UD-Q8_K_XL** | ~41 ГБ | 95,5% | 94,8% | максимум качества GGUF (64 ГБ+) |

¹ Оценка RAM + VRAM при выносе таблицы энграмм на SSD. При загрузке целиком в память добавляй размер таблицы энграмм (11,5–21,8 ГБ) и проектора зрения `mmproj-BF16.gguf` (~0,9 ГБ).

² Среднее по GSM8K, MATH-500, CRUXEval-O и MMLU-Pro (BF16 = 95,3%).

### Подмена точности таблицы энграмм (`--ple`)

У Unsloth таблица энграмм вынесена в отдельный файл, поэтому к любому кванту весов можно подцепить более точную таблицу:

| Файл энграммы | Формат | Размер на диске | Mean KLD на `UD-Q4_K_XL` |
| :--- | :---: | :---: | :---: |
| `Qwen4-35B-A3B-engram-IQ4_NL.gguf_file` | IQ4_NL | 11,52 ГБ | 0,0375 (по умолчанию в 1–4-бит квантах) |
| `Qwen4-35B-A3B-engram-Q5_1.gguf_file` | Q5_1 | 15,36 ГБ | 0,0358 |
| `Qwen4-35B-A3B-engram-Q8_0.gguf_file` | **Q8_0** | **21,76 ГБ** | **0,0352** (−6% KLD; оптимум при быстром SSD и 64 ГБ ОЗУ) |
| `Qwen4-35B-A3B-engram-BF16.gguf_file` | BF16 | 40,96 ГБ | 0,0352 (без выигрыша против `Q8_0`) |

> [!TIP]
> **Замена энграммы на `Q8_0`**
>
> Переход с `IQ4_NL` на `Q8_0` даёт бесплатный прирост точности при наличии места на NVMe SSD и достаточного объёма системного файлового кэша (комфортно от 64 ГБ ОЗУ). Брать `BF16` на 41 ГБ смысла нет — метрика KLD идентична `Q8_0`.

## ⚙️ Рекомендуемые параметры сэмплинга

| Параметр | Thinking Mode (по умолчанию) | Non-thinking Mode (`--reasoning off`) |
| :--- | :---: | :---: |
| `temperature` | `1.0` | `0.7` |
| `top_p` | `0.95` | `0.80` |
| `top_k` | `20` | `20` |
| `min_p` | `0.0` (`0.01` для 1–2-бит квантов) | `0.0` |
| `presence_penalty` | `0.0` (`1.5` для 1–2-бит квантов) | `1.5` |
| `repetition_penalty` | `1.0` | `1.0` |

## 🚀 Как запустить локально

Подробно про установку самих движков — в заметках [llama.cpp](../Local-LLM/llama.cpp%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B3%D0%BE%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20GGUF.md) · [Ollama](../Local-LLM/Ollama%20%E2%80%94%20%D0%BC%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM.md) · [LM Studio](../Local-LLM/LM%20Studio%20%E2%80%94%20%D0%B4%D0%B5%D1%81%D0%BA%D1%82%D0%BE%D0%BF-GUI%20%D0%B4%D0%BB%D1%8F%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM.md). *(Entware на роутере не рассматривается — для 35B+ LLM недостаточно памяти.)*

### llama.cpp (основной вариант: SSD-энграмма + MTP + MoE-кэш)

Требуется свежая сборка `llama.cpp` (PR `#33626` от декабря 2026 или новее):

```bash
# Gentoo: emerge --ask llama-cpp              (или свежий live-ebuild / сборка из git)
# Arch (AUR): yay -S llama.cpp-git            (или llama.cpp-cuda / llama.cpp-vulkan)
# Debian / Ubuntu — сборка из master:
sudo apt update && sudo apt install -y build-essential cmake curl libcurl4-openssl-dev pciutils
git clone https://github.com/ggml-org/llama.cpp && cd llama.cpp
cmake -B build -DBUILD_SHARED_LIBS=OFF -DGGML_CUDA=ON   # без CUDA убрать флаг или заменить на -DGGML_VULKAN=ON
cmake --build build --config Release -j --target llama-cli llama-server
```

Запуск сервера с выносом энграммы на SSD и включённым MTP (`--spec-draft-n-max 2` — оптимум по скорости, глубина 3–4 уже медленнее):

```bash
# Thinking mode + MTP + энграмма с диска
llama-server -hf unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_XL \
  --spec-type draft-mtp --spec-draft-n-max 2 \
  --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU \
  --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0 --port 8080

# Non-thinking mode (быстрые ответы)
llama-server -hf unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_XL \
  --reasoning off \
  --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU \
  --temp 0.7 --top-p 0.80 --top-k 20 --min-p 0.0 --presence-penalty 1.5 --port 8080
```

Если веса не помещаются в VRAM целиком, добавляй `--fit on` и `--moe-cache-mib` (подробнее про кэш экспертов — см. [tandem.cpp / --moe-cache-mib](../Local-LLM/tandem.cpp%20%E2%80%94%20%D0%BF%D0%B0%D1%82%D1%87%D0%B8%20llama.cpp%20%D0%B4%D0%BB%D1%8F%20MoE%20%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8%20%28%D0%BA%D1%8D%D1%88%20%D1%8D%D0%BA%D1%81%D0%BF%D0%B5%D1%80%D1%82%D0%BE%D0%B2%20%D0%BD%D0%B0%20GPU%20%D0%B8%20CPU%2C%20Qwen3.8%2097%20%D1%82%D0%BE%D0%BA-%D1%81%20%D0%BD%D0%B0%20RTX%204090%2C%20%D0%B8%D0%B4%D0%B5%D1%8F%20%D1%83%D0%B6%D0%B5%20%D0%B2%20llama.cpp%29.md) и [MoE-оффлоад в llama.cpp](../Local-LLM/MoE-%D0%BE%D1%84%D1%84%D0%BB%D0%BE%D0%B0%D0%B4%20%D0%B2%20llama.cpp%20%28--n-cpu-moe%29%20%E2%80%94%20Qwen3.6-35B%20%D0%BD%D0%B0%2012%20%D0%93%D0%91%20VRAM%20%28%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%D0%BF%D0%BE%D1%81%D1%82%D0%B0%20%E2%80%94%20%D1%82%D1%80%D1%8E%D0%BA%D1%83%20%D0%BF%D0%BE%D0%BB%D1%82%D0%BE%D1%80%D0%B0%20%D0%B3%D0%BE%D0%B4%D0%B0%2C%20--fit%20%D0%B4%D0%B5%D0%BB%D0%B0%D0%B5%D1%82%20%D1%8D%D1%82%D0%BE%20%D1%81%D0%B0%D0%BC%2C%201080%20Ti%20%D0%BF%D0%BE%D0%B4%D1%85%D0%BE%D0%B4%D0%B8%D1%82%29.md)). На RTX с 8–16 ГБ VRAM это ускоряет декодирование почти вдвое (по тестам Unsloth: с 53 до 95 ток/с на 8 ГБ и с 70 до 127 ток/с на 16 ГБ).

Запуск с подменённой таблицей энграмм `Q8_0`:

```bash
hf download unsloth/Qwen4-35B-A3B-GGUF \
  --include "UD-Q4_K_XL/*" "engram/*Q8_0*" \
  --exclude "UD-Q4_K_XL/*-00002-of-00002.gguf" \
  --local-dir unsloth/Qwen4-35B-A3B-GGUF

llama-server \
  --model unsloth/Qwen4-35B-A3B-GGUF/UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf \
  --ple unsloth/Qwen4-35B-A3B-GGUF/engram/Qwen4-35B-A3B-engram-Q8_0.gguf_file \
  --spec-type draft-mtp --spec-draft-n-max 2 \
  --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU \
  --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0 --port 8080
```

### Ollama

```bash
# Gentoo: emerge --ask app-misc/ollama        (оверлей ::guru)
# Debian / Ubuntu: curl -fsSL https://ollama.com/install.sh | sh
# Arch: sudo pacman -S ollama                 (или ollama-cuda / ollama-rocm)

# Официальная сборка (~36 ГБ вместе с mmproj; нужен свежий Ollama)
ollama run qwen4:35b-a3b
```

> [!WARNING]
> **Дефолтный контекст в Ollama**
>
> Ollama по умолчанию режет контекст до 4096 токенов — для агентского кодинга обязательно увеличивай `num_ctx` в настройках сервера/Modelfile.

### Альтернативные движки (Strata, Basalt, Unsloth Desktop)

- **[Unsloth Desktop / CLI](../Local-LLM/Unsloth%20%E2%80%94%20%D0%B4%D0%B5%D1%81%D0%BA%D1%82%D0%BE%D0%BF-%D0%BF%D1%80%D0%B8%D0%BB%D0%BE%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%B4%D0%BB%D1%8F%20%D0%B7%D0%B0%D0%BF%D1%83%D1%81%D0%BA%D0%B0%20%D0%B8%20%D0%BE%D0%B1%D1%83%D1%87%D0%B5%D0%BD%D0%B8%D1%8F%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM%20%28Desktop%2C%20Studio%2C%20Core%2C%20Unsloth%20Start%2C%20GGUF%20%D0%B8%20NVFP4%29.md) (`unsloth run`):** сам выносит энграмму на SSD, включает MTP (глубина 2) и `--moe-cache-mib`, выставляет сэмплинг под выбранный режим.
- **[Basalt](../Local-LLM/Basalt%20%E2%80%94%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20%D0%BF%D0%BE%D0%B4%20NVIDIA%20Blackwell%20%28NVFP4%2C%20Qwen4-35B-A3B%2C%20OpenAI%20%D0%B8%20Anthropic%20API%29.md) (≥ 0.7.0):** на видеокартах NVIDIA Blackwell (RTX 50-й серии) с NVFP4-квантованием экспертов и 16-битными активациями выдаёт в разы более высокую скорость, чем `llama.cpp`.
- **[Strata](../Local-LLM/Strata%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%B4%D0%BB%D1%8F%20Qwen3.8-Flash-Next%20%28125B%20MoE%29%20%D0%BD%D0%B0%20%D0%B8%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%B0%D1%80%D1%82%D0%B5%2012%20%D0%93%D0%91%20%28%2B32%E2%80%9364%20%D0%93%D0%91%20RAM%29%2C%20API%20OpenAI%20%D0%B8%20Anthropic.md):** специализированный движок под семейство Qwen3.8/Qwen4 с динамической подгрузкой энграммы с диска.
- **Общий шлюз:** OpenAI-совместимый `/v1/chat/completions` от любого из движков заводится в [LiteLLM](../ProxyLLM/LiteLLM%20%E2%80%94%20%D0%B5%D0%B4%D0%B8%D0%BD%D1%8B%D0%B9%20%D1%88%D0%BB%D1%8E%D0%B7%20%28proxy%29%20%D0%BA%20100%2B%20LLM.md) для подключения кодинг-агентов.

## 💡 Когда стоит использовать

- **Да**, если нужна сильная **локальная агентская и кодинг-модель** под Apache-2.0, которая реально крутится на десктопе с 8–24 ГБ VRAM + 32–64 ГБ ОЗУ и держит большой контекст без взрывного роста KV-кэша.
- **Да**, если важны зрение/видео, короткие и чёткие цепочки рассуждений (`reasoning_effort`) и высокая скорость генерации за счёт 3B активных параметров + MTP.
- **Ограничения:** на машинах с ≤ 16 ГБ суммарной памяти придётся спускаться до 2–3 бит (с риском зацикливания и просадки логики); 1M контекста — теоретический предел архитектуры, на десктопе реально планируй 32K–128K.

## 🔗 Ссылки

- Модель (BF16): [huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- GGUF и гайд Unsloth: [unsloth.ai/docs/models/qwen4](https://unsloth.ai/docs/models/qwen4) · [huggingface.co/unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Qwen4-35B-A3B Uncensored от Atomic Chat — размеры GGUF, память и тесты отказов](Qwen4-35B-A3B%20Uncensored%20%28Atomic%20Chat%29%20%E2%80%94%20GGUF%2C%20%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C%20%D0%B8%20%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0%20PLE%20%D0%BD%D0%B0%20SSD.md)
- Ollama: [ollama.com/library/qwen4:35b-a3b](https://ollama.com/library/qwen4:35b-a3b)
- [NVIDIA Nemotron-Labs Cascade-3 — сравнение с Qwen4 на NL2Repo, DeepSWE и Terminal-Bench](NVIDIA%20Nemotron-Labs%20Cascade-3%20%E2%80%94%20MoE-%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D1%8C%2030B-A3B%20%D0%B4%D0%BB%D1%8F%20%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%BD%D0%BE%D0%B3%D0%BE%20%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F.md)
- Связанные: [LiveCodeBench v6](./LiveCodeBench%20v6%20%E2%80%94%20%D0%B1%D0%B5%D0%BD%D1%87%D0%BC%D0%B0%D1%80%D0%BA%20%D0%BA%D0%BE%D0%B4%D0%B8%D0%BD%D0%B3%D0%B0%20%D0%B1%D0%B5%D0%B7%20%D1%83%D1%82%D0%B5%D1%87%D0%B5%D0%BA%20%28%D0%BB%D0%B8%D0%B4%D0%B5%D1%80%D0%B1%D0%BE%D1%80%D0%B4%20llm-stats%29.md) · [Strata — движок для Qwen MoE](../Local-LLM/Strata%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%B4%D0%BB%D1%8F%20Qwen3.8-Flash-Next%20%28125B%20MoE%29%20%D0%BD%D0%B0%20%D0%B8%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%B0%D1%80%D1%82%D0%B5%2012%20%D0%93%D0%91%20%28%2B32%E2%80%9364%20%D0%93%D0%91%20RAM%29%2C%20API%20OpenAI%20%D0%B8%20Anthropic.md) · [tandem.cpp и --moe-cache-mib](../Local-LLM/tandem.cpp%20%E2%80%94%20%D0%BF%D0%B0%D1%82%D1%87%D0%B8%20llama.cpp%20%D0%B4%D0%BB%D1%8F%20MoE%20%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8%20%28%D0%BA%D1%8D%D1%88%20%D1%8D%D0%BA%D1%81%D0%BF%D0%B5%D1%80%D1%82%D0%BE%D0%B2%20%D0%BD%D0%B0%20GPU%20%D0%B8%20CPU%2C%20Qwen3.8%2097%20%D1%82%D0%BE%D0%BA-%D1%81%20%D0%BD%D0%B0%20RTX%204090%2C%20%D0%B8%D0%B4%D0%B5%D1%8F%20%D1%83%D0%B6%D0%B5%20%D0%B2%20llama.cpp%29.md) · [MoE-оффлоад в llama.cpp](../Local-LLM/MoE-%D0%BE%D1%84%D1%84%D0%BB%D0%BE%D0%B0%D0%B4%20%D0%B2%20llama.cpp%20%28--n-cpu-moe%29%20%E2%80%94%20Qwen3.6-35B%20%D0%BD%D0%B0%2012%20%D0%93%D0%91%20VRAM%20%28%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%D0%BF%D0%BE%D1%81%D1%82%D0%B0%20%E2%80%94%20%D1%82%D1%80%D1%8E%D0%BA%D1%83%20%D0%BF%D0%BE%D0%BB%D1%82%D0%BE%D1%80%D0%B0%20%D0%B3%D0%BE%D0%B4%D0%B0%2C%20--fit%20%D0%B4%D0%B5%D0%BB%D0%B0%D0%B5%D1%82%20%D1%8D%D1%82%D0%BE%20%D1%81%D0%B0%D0%BC%2C%201080%20Ti%20%D0%BF%D0%BE%D0%B4%D1%85%D0%BE%D0%B4%D0%B8%D1%82%29.md) · [llama.cpp](../Local-LLM/llama.cpp%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B3%D0%BE%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20GGUF.md) · [LiteLLM](../ProxyLLM/LiteLLM%20%E2%80%94%20%D0%B5%D0%B4%D0%B8%D0%BD%D1%8B%D0%B9%20%D1%88%D0%BB%D1%8E%D0%B7%20%28proxy%29%20%D0%BA%20100%2B%20LLM.md)

#AI #LLM #Qwen #LocalLLM #GGUF #MoE #OpenSource
