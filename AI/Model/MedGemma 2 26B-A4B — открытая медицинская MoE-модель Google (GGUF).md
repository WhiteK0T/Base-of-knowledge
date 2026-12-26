---
создал заметку: 2026-12-14T04:10:00
author: WhiteK0T
tags:
  - AI
  - LLM
  - Gemma
  - LocalLLM
  - GGUF
  - MoE
  - Health
Источник:
  - https://t.me/johenews/2444
  - https://huggingface.co/google/medgemma-2-26B-A4B-it
  - https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/
  - https://developers.google.com/health-ai-developer-foundations/medgemma
---

# 🩺 MedGemma 2 26B-A4B — открытая медицинская MoE-модель Google (GGUF)

Google выпустил **MedGemma 2** (3 декабря 2026) — линейку открытых мультимодальных моделей на базе **Gemma 4**, дообученных на медицинских данных для клинических сценариев, работы с медзаписями (EHR/FHIR), анализа снимков и агентского вызова инструментов. Старший чекпоинт — **`google/medgemma-2-26B-A4B-it`** (Mixture-of-Experts: 25,2B всего параметров, 3,8B активных на токен), младший — **`google/medgemma-2-E4B-it`** (компактная 4,5B эффективных, дополнительно принимает аудио).

> [!WARNING]
> **Ограничения клинического применения**
>
> Модель действительно обучена на медицинских текстах и снимках и спокойно разбирает клиническую терминологию без лишних отказов, но она **не** «расцензурена» и прошла клиническую оценку безопасности. Google прямо указывает: ответы не предназначены для прямой постановки диагноза или назначения лечения и требуют проверки специалистом. Для рабочих задач разработчик должен сам дообучать и валидировать модель.

## 🧬 Характеристики MedGemma 2

| Параметр | MedGemma 2 26B MoE (`26B-A4B-it`) | MedGemma 2 4B (`E4B-it`) |
| :--- | :--- | :--- |
| Базовая архитектура | **Gemma 4 26B MoE (A4B)** без изменений | **Gemma 4 E4B** (dense) |
| Всего параметров | **25,2B** (~25,8B с vision-энкодером) | **~8B** (с per-layer embeddings) |
| Активных / эффективных | **3,8B активных** (8 из 128 экспертов + 1 общий) | **4,5B эффективных** |
| Слоёв | 30 | 42 |
| Контекст | до **256K** по архитектуре, **валидирован на 128K** | **валидирован на 128K** |
| Входные модальности | Текст, изображения, срезы КТ/МРТ, видео | Текст, изображения, объёмы, видео + **аудио** |
| Выход | Текст / tool calls | Текст / tool calls |
| Vision-энкодер | Родной Gemma 4 (~550M, без отдельного мед-претрейна) | Родной Gemma 4 (~150M) + аудио (~300M) |
| Лицензия | **HAI-DEF Terms of Use** (gated на HF) | **HAI-DEF Terms of Use** (gated на HF) |
| Релиз | 03.12.2026 (v2.0.0) | 03.12.2026 (v2.0.0) |

## 🔬 Что умеет и чем отличается от базовой Gemma 4

Пост-тренинг выполнен на сочетании открытых, деидентифицированных и лицензированных медицинских наборов данных. По сравнению с MedGemma 1 / 1.5 и базовой Gemma 4 добавлены:

- **Thinking mode (рассуждения):** включается токеном `<|think|>` в системном промпте (или `enable_thinking=True` в шаблоне чата). В многоходовом диалоге мысли прошлых ходов в историю не добавляются (кроме шагов tool-calling).
- **Нативный tool calling и код:** модель умеет запрашивать данные из EHR через **HL7 FHIR** и **SQL**, вызывать инструменты (включая MCP) и писать **Python-код** для расчёта клинических шкал и формул в песочнице.
- **Grounding (опора на источники):** ответы привязываются к переданным клиническим рекомендациям и литературе с цитированием.
- **Медицинские изображения:** рентген грудной клетки (CXR), дерматология, офтальмология, гистопатология, а также новые модальности — **ЭКГ, маммография, УЗИ** и серии срезов **КТ/МРТ** (с 3-оконной нормализацией единиц Хаунсфилда в RGB).
- **Бюджет визуальных токенов:** `max_soft_tokens` настраивается (70, 140, 280 по умолчанию, 560, 1120). Для одиночных 2D-снимков в оценках Google использовал **1120**, для многосрезовых КТ/МРТ — **70–140** на срез.

### Выборочные бенчмарки (из карточки Google)

| Задача / датасет | Метрика | MedGemma 2 26B | Gemma 4 26B | MedGemma 2 E4B |
| :--- | :--- | :---: | :---: | :---: |
| **MIMIC-CXR** (рентген, топ-5) | Macro F1 | **89,8** | 84,9 | 86,3 |
| **CheXpert CXR** (топ-5) | Macro F1 | **51,2** | 49,3 | 48,8 |
| **PathMCQA** (гистопатология)\* | Accuracy | **68,0** | 49,6 | 63,3 |
| **US-DermMCQA** (дерматология)\* | Accuracy | **77,2** | 70,2 | 68,5 |
| **Chest ImaGenome** (анатом. bbox) | IoU | **54,2** | 34,1 | 53,7 |
| **EHRNoteQA** (медзаписи) | Accuracy | **95,0** | 94,3 | 93,7 |
| **DischargeMe** (выписка) | 0–10 | **7,58** | 7,49 | 7,35 |

\* Внутренние датасеты Google.

На части задач по снимкам младшая E4B уступает старой MedGemma 1.5 4B (у той был отдельный vision-энкодер MedSigLIP), но заметно выигрывает в тексте, EHR и tool calling.

## 📦 Размеры весов и квантизации (GGUF)

Оригинальные BF16-веса `26B-A4B` на Hugging Face занимают **51,6 ГБ** (для инференса через `vLLM` / `SGLang` требуется ~58 ГБ VRAM — уровень A100/H100 80 ГБ). Для локального запуска есть GGUF-сборки от `ggml-org` и `unsloth`, а также официальный тег в Ollama:

| Вариант / квант | Размер весов | Ориентир RAM/VRAM | Когда брать |
| :--- | :--- | :--- | :--- |
| **UD-Q3_K_XL** (Unsloth) | 12,9 ГБ | ~18–24 ГБ | впритык на машины с 24 ГБ памяти |
| **UD-Q4_K_XL** (Unsloth) | 17,0 ГБ | **~24–32 ГБ** | **рекомендуемый минимум** для 26B |
| **Q4_K_M** (`ggml-org` / Ollama) | 17,5–18 ГБ | **~24–32 ГБ** | стандартный 4-бит, готов из коробки в Ollama |
| **Q6_K** (`ggml-org`) | 23,0 ГБ | ~32–48 ГБ | ближе к оригиналу при запасе памяти |
| **Q8_0** (`ggml-org`) / **UD-Q8_K_XL** | 26,9–27,6 ГБ | ~48 ГБ | максимум качества в GGUF |
| **BF16** (оригинал / GGUF) | 50,5–51,6 ГБ | ~58–64+ ГБ | серверный GPU (80 ГБ) или 96+ ГБ unified memory |
| **mmproj-F16 / BF16** (зрение) | **+1,2 ГБ** | — | нужен дополнительно для работы со снимками |

> [!TIP]
> **Оффлоад MoE и младшая E4B**
>
> Поскольку у `26B-A4B` активны всего **3,8B параметров** на токен, модель хорошо работает с выгрузкой экспертов в ОЗУ через `llama.cpp` (`--fit` / `--n-cpu-moe`) — достаточно видеокарты на 8–12 ГБ VRAM + **32 ГБ ОЗУ** (подробнее см. [MoE-оффлоад в llama.cpp](../Local-LLM/MoE-%D0%BE%D1%84%D1%84%D0%BB%D0%BE%D0%B0%D0%B4%20%D0%B2%20llama.cpp%20%28--n-cpu-moe%29%20%E2%80%94%20Qwen3.6-35B%20%D0%BD%D0%B0%2012%20%D0%93%D0%91%20VRAM%20%28%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%D0%BF%D0%BE%D1%81%D1%82%D0%B0%20%E2%80%94%20%D1%82%D1%80%D1%8E%D0%BA%D1%83%20%D0%BF%D0%BE%D0%BB%D1%82%D0%BE%D1%80%D0%B0%20%D0%B3%D0%BE%D0%B4%D0%B0%2C%20--fit%20%D0%B4%D0%B5%D0%BB%D0%B0%D0%B5%D1%82%20%D1%8D%D1%82%D0%BE%20%D1%81%D0%B0%D0%BC%2C%201080%20Ti%20%D0%BF%D0%BE%D0%B4%D1%85%D0%BE%D0%B4%D0%B8%D1%82%29.md)). Если всего 16 ГБ ОЗУ — бери **MedGemma 2 E4B** (`5,1–6,6 ГБ` в Q4 + `~1 ГБ` на `mmproj`).

## 🚀 Как запустить локально

Рекомендуемые Google параметры сэмплинга для Gemma 4 / MedGemma 2: `temperature=1.0`, `top_p=0.95`, `top_k=64`. При мультимодальных запросах картинку лучше подавать **до** текста, а аудио (в E4B) — **после** текста.

Подробно про движки — в заметках [llama.cpp](../Local-LLM/llama.cpp%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B3%D0%BE%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20GGUF.md) · [Ollama](../Local-LLM/Ollama%20%E2%80%94%20%D0%BC%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM.md) · [LM Studio](../Local-LLM/LM%20Studio%20%E2%80%94%20%D0%B4%D0%B5%D1%81%D0%BA%D1%82%D0%BE%D0%BF-GUI%20%D0%B4%D0%BB%D1%8F%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM.md). *(Entware на роутере не рассматривается — для 26B/4B LLM недостаточно памяти.)*

### Ollama (самый быстрый способ)

```bash
# Установка:
# Gentoo: emerge --ask app-misc/ollama        (оверлей ::guru)
# Debian / Ubuntu: curl -fsSL https://ollama.com/install.sh | sh
# Arch: sudo pacman -S ollama                 (или ollama-cuda / ollama-rocm)

# 26B MoE (~18 ГБ, включая mmproj 1,2 ГБ)
ollama run medgemma2:26b

# Компактная E4B (~6,6 ГБ, для 16 ГБ RAM)
ollama run medgemma2:e4b
```

### llama.cpp (с автоподбором MoE-оффлоада)

```bash
# Установка:
# Gentoo: emerge --ask llama-cpp              (при отсутствии — ::guru)
# Arch (AUR): yay -S llama.cpp                (или llama.cpp-cuda / llama.cpp-vulkan)
# Debian / Ubuntu: сборка из исходников (см. заметку про llama.cpp)

# Локальный OpenAI-совместимый сервер (Unsloth UD-Q4_K_XL, ~17 ГБ)
llama-server -hf unsloth/medgemma-2-26B-A4B-it-GGUF:UD-Q4_K_XL \
  --jinja --fit on --ctx-size 16384 \
  --temp 1.0 --top-p 0.95 --top-k 64 --port 8080

# Отключить режим рассуждений (если не нужен thinking; --reasoning-budget 0 не отключает)
llama-server -hf unsloth/medgemma-2-26B-A4B-it-GGUF:UD-Q4_K_XL \
  --jinja --fit on --ctx-size 16384 \
  --chat-template-kwargs '{"enable_thinking":false}' --port 8080
```

> [!NOTE]
> **GGUF и доступ к оригинальным весам**
>
> Оригинальный репозиторий `google/medgemma-2-26B-A4B-it` закрыт гейтом (нужен аккаунт HF и принятие HAI-DEF Terms + токен `HF_TOKEN`). Для `llama.cpp` можно использовать `ggml-org/medgemma-2-26B-A4B-it-GGUF:Q4_K_M` или `unsloth/medgemma-2-26B-A4B-it-GGUF:UD-Q4_K_XL`.

### LM Studio / подключение через прокси

В LM Studio достаточно найти `unsloth/medgemma-2-26B-A4B-it-GGUF` (или `ggml-org/medgemma-2-26B-A4B-it-GGUF`), скачать нужный квант вместе с `mmproj` и поднять локальный сервер. OpenAI-совместимый эндпоинт `/v1/chat/completions` от `llama-server`, Ollama или LM Studio подключается в общий стек через [LiteLLM](../ProxyLLM/LiteLLM%20%E2%80%94%20%D0%B5%D0%B4%D0%B8%D0%BD%D1%8B%D0%B9%20%D1%88%D0%BB%D1%8E%D0%B7%20%28proxy%29%20%D0%BA%20100%2B%20LLM.md).

## ⚖️ Лицензия и ограничения (HAI-DEF)

> [!WARNING]
> **Условия HAI-DEF для весов модели**
>
> Хотя базовая Gemma 4 распространяется под Apache-2.0, веса MedGemma 2 подчиняются **Health AI Developer Foundations (HAI-DEF) Terms of Use** (редакция от 15.11.2024; под Apache-2.0 идёт только код рецептов/инференса).

- **Исследования, личные эксперименты и прототипы:** разрешены, Google не претендует на права на сгенерированный вывод (Output).
- **Запреты (Prohibited Use Policy):** запрещены автоматические клинические решения без участия человека, нелицензированная медицинская практика, потребительские приложения в духе «ИИ-доктор» и любое использование, из-за которого регулятор мог бы признать Google «производителем медицинского изделия».
- **Дистрибуция:** при передаче производных моделей или хостинге по API нужно соблюдать и передавать условия HAI-DEF.

## 💡 Когда стоит использовать

- **Да**, если нужна **приватная локальная модель** (все данные остаются на твоей машине) для разбора медицинских терминов, расшифровки формулировок из выписок/анализов простым языком, подготовки списка вопросов врачу или прототипирования RAG по клиническим гайдлайнам.
- **Нет**, если ожидается «замена врача» или постановка диагноза по фото/снимку без перепроверки: модель может ошибаться в клинической логике и галлюцинировать, особенно на редких случаях и вне английских протоколов.
- Если памяти меньше 24–32 ГБ, начинай с **MedGemma 2 E4B** (`ollama run medgemma2:e4b`).

## 🔗 Ссылки

- Модель 26B MoE: [huggingface.co/google/medgemma-2-26B-A4B-it](https://huggingface.co/google/medgemma-2-26B-A4B-it)
- GGUF (Unsloth): [huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF](https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF) · Ollama: [ollama.com/library/medgemma2:26b](https://ollama.com/library/medgemma2:26b)
- Официальная документация и анонс: [Health AI Developer Foundations — MedGemma](https://developers.google.com/health-ai-developer-foundations/medgemma) · [Google Research Blog](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)
- Лицензия: [HAI-DEF Terms of Use](https://developers.google.com/health-ai-developer-foundations/terms)
- Источник новости: [@johenews/2444](https://t.me/johenews/2444)
- Связанные: [Gemma 4 12B Coder (GGUF)](./Gemma%204%2012B%20Coder%20%E2%80%94%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20%D1%84%D0%B0%D0%B9%D0%BD%D1%82%D1%8E%D0%BD%20%D0%BD%D0%B0%20%D1%80%D0%B8%D0%B7%D0%BE%D0%BD%D0%B8%D0%BD%D0%B3%D0%B5%20Fable%205%20%28GGUF%29.md) · [MoE-оффлоад в llama.cpp](../Local-LLM/MoE-%D0%BE%D1%84%D1%84%D0%BB%D0%BE%D0%B0%D0%B4%20%D0%B2%20llama.cpp%20%28--n-cpu-moe%29%20%E2%80%94%20Qwen3.6-35B%20%D0%BD%D0%B0%2012%20%D0%93%D0%91%20VRAM%20%28%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%D0%BF%D0%BE%D1%81%D1%82%D0%B0%20%E2%80%94%20%D1%82%D1%80%D1%8E%D0%BA%D1%83%20%D0%BF%D0%BE%D0%BB%D1%82%D0%BE%D1%80%D0%B0%20%D0%B3%D0%BE%D0%B4%D0%B0%2C%20--fit%20%D0%B4%D0%B5%D0%BB%D0%B0%D0%B5%D1%82%20%D1%8D%D1%82%D0%BE%20%D1%81%D0%B0%D0%BC%2C%201080%20Ti%20%D0%BF%D0%BE%D0%B4%D1%85%D0%BE%D0%B4%D0%B8%D1%82%29.md) · [llama.cpp](../Local-LLM/llama.cpp%20%E2%80%94%20%D0%B4%D0%B2%D0%B8%D0%B6%D0%BE%D0%BA%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B3%D0%BE%20%D0%B8%D0%BD%D1%84%D0%B5%D1%80%D0%B5%D0%BD%D1%81%D0%B0%20GGUF.md) · [Ollama](../Local-LLM/Ollama%20%E2%80%94%20%D0%BC%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80%20%D0%B8%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85%20LLM.md) · [LiteLLM](../ProxyLLM/LiteLLM%20%E2%80%94%20%D0%B5%D0%B4%D0%B8%D0%BD%D1%8B%D0%B9%20%D1%88%D0%BB%D1%8E%D0%B7%20%28proxy%29%20%D0%BA%20100%2B%20LLM.md) · [LingSante-3.1-flash — медицинские тексты, поиск и работа с инструментами](LingSante-3.1-flash%20%E2%80%94%20%D0%BC%D0%B5%D0%B4%D0%B8%D1%86%D0%B8%D0%BD%D1%81%D0%BA%D0%B0%D1%8F%20MoE-%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D1%8C%20Ant%20Group%20%28560B-A25B%29.md)

#AI #LLM #Gemma #LocalLLM #GGUF #MoE #Health
