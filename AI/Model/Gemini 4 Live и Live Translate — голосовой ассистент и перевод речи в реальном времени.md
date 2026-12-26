---
создал заметку: 2026-12-26T23:53:32
author: WhiteK0T
tags:
  - AI
  - Google
  - Gemini
  - Аудио
  - Голос
  - Перевод
  - API
Источник:
  - https://t.me/bugnotfeature/29520
  - https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/
  - https://deepmind.google/models/model-cards/gemini-4-audio/
  - https://deepmind.google/models/evals-methodology/gemini-4-live/
  - https://deepmind.google/models/evals-methodology/gemini-4-live-translate/
  - https://aistudio.google.com/docs/live-api/live-translate
  - https://aistudio.google.com/docs/voice-replication
---

# 🎙️ Gemini 4 Live и Live Translate — голосовой ассистент и перевод речи в реальном времени

[2 декабря 2026 года Google представила две аудиомодели](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/). Проще всего понять разницу на примере вопроса «Когда отправляется следующий поезд?». **Gemini 4 Live** может уточнить маршрут и проверить расписание через подключённый инструмент. **Gemini 4 Live Translate** озвучит сам вопрос на языке собеседника.

| Задача | Что открыть |
|---|---|
| Обсудить увиденное через камеру или задать вопрос голосом | Gemini Live в приложении Gemini или [Gemini 4 Live в AI Studio](https://aistudio.google.com/live?model=gemini-4-live) |
| Слушать перевод лекции или поговорить с человеком на другом языке | «Мгновенный перевод» в приложении Google Переводчик |
| Встроить перевод в своё приложение | [Gemini 4 Live Translate в AI Studio](https://aistudio.google.com/live?model=gemini-4-live-translate) и [руководство по Live API](https://aistudio.google.com/docs/live-api/live-translate) |

## Как слушать перевод в обычных наушниках

Модель поддерживает более 70 языков. Русский есть в списке Google Переводчика для [Android](https://support.google.com/translate/answer/6142474?co=GENIE.Platform%3DAndroid&hl=ru) и [iPhone и iPad](https://support.google.com/translate/answer/6142474?co=GENIE.Platform%3DiOS&hl=ru). Подойдут обычные наушники, совместимые с телефоном. Перевод выполняет приложение.

1. Обнови Google Переводчик, подключи наушники и разреши приложению доступ к микрофону.
2. Внизу экрана нажми **«Мгновенный перевод»** и выбери языки.
3. Для лекции выбери **«Прослушивание»**. Без наушников можно поднести телефон к уху.
4. Для диалога выбери **«Разговор»** и говори с собеседником по очереди. Звук можно вывести через динамик телефона. Если озвучка мешает, переключись на **«Только текст»**.

Для первой пробы попроси собеседника назвать время отправления, номер платформы и затем исправить одну из цифр. Проследи, когда прозвучит первая часть перевода и когда ты услышишь исправление. Это два разных показателя задержки.

## Откуда взялись 0,39 и 1,83 секунды

**Голосовой ассистент.** В [тесте Big Bench Audio](https://deepmind.google/models/evals-methodology/gemini-4-live/) время до первого звука ответа (Time to First Audio) составило 0,39 с у Gemini 4 Live в режиме High и 1,18 с у Gemini 3.8 Live. Ассистент может сразу подтвердить, что услышал задачу, пока инструмент ещё ищет нужные сведения.

**Перевод речи.** В [отчёте Google DeepMind](https://deepmind.google/models/evals-methodology/gemini-4-live-translate/) измеряли отдельно начало перевода и отставание во время речи. Для каждой модели использовали 1 500 фрагментов в 12 языковых направлениях. Среди них был перевод с русского на английский. Обратное направление в эту выборку не входило.

| Модель | До начала перевода, с ↓ | Отставание по словам, с ↓ | Качество перевода, AutoMQM ↑ |
|---|---:|---:|---:|
| Gemini 4 Live Translate | **1,83** | 4,81 | 0,64 |
| Gemini 3.5 Live Translate | 3,20 | **4,00** | 0,54 |
| Qwen 3.8 LiveTranslate | 3,41 | 6,96 | **0,66** |
| GPT-Live-1 | 6,23 | 7,24 | 0,63 |
| GPT-Realtime-Translate | 2,72 | 4,43 | 0,53 |

- **Start Offset** — время от начала речи до первых слов перевода.
- **S2S YAAL** — средний интервал между окончанием слова в исходной речи и началом соответствующего слова в переводе.
- **S2S AutoMQM** — автоматическая оценка точности и связности перевода по шкале от 0 до 1.

По сравнению с Gemini 3.5 перевод начался на **1,37 с раньше**, а среднее отставание по словам **выросло на 0,81 с**. Для короткой реплики важен быстрый старт. Для длинного доклада полезно оценить, насколько далеко успевает уйти вперёд выступающий. Значения из таблицы усреднены по тестовой выборке. Задержка конкретного разговора может отличаться.

## Готовые голоса, сохранение тембра и клонирование

| Возможность | Как работает |
|---|---|
| Библиотека голосов | В AI Studio и Live API разработчикам доступны более 2 000 готовых голосов для обеих моделей. В приложении Gemini свой список. |
| Сохранение голоса при переводе | По умолчанию Live Translate старается передать темп, высоту голоса и интонацию каждого говорящего. Для постоянной озвучки можно выбрать готовый голос. |
| Создание копии своего голоса | Для Gemini 4 Live эта функция доступна проектам Gemini API уровня **Paid Tier 3**. Нужны образец речи длительностью 10–30 секунд и отдельная запись согласия того же совершеннолетнего человека. [Google публикует обязательные фразы согласия](https://aistudio.google.com/docs/voice-replication#consent-phrases-by-language), в том числе на русском. |

[Gemini 4 Live Translate](https://aistudio.google.com/docs/models/gemini-4-live-translate) не принимает сохранённые пользовательские голоса из Voices API. Сходство с говорящим во время разговора не даёт готового голосового профиля для других записей. По данным Google, обе модели добавляют в аудиопоток неслышимую метку SynthID.

## Что доступно разработчику

**[Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live)** (`gemini-4-live`) принимает текст, звук, изображения и видео. В режиме **Proactive Video** модель может сама заговорить, когда на экране или в кадре произойдёт нужное событие. Например, в AI Studio можно включить этот режим, показать окно сборки проекта и попросить озвучить первую ошибку. Для реакции на каждое событие повторять вопрос не нужно.

**[Gemini 4 Live Translate](https://aistudio.google.com/docs/live-api/live-translate)** (`gemini-4-live-translate`) принимает поток аудио через WebSocket. Язык перевода задаётся параметром `target_language_code`. Вызов инструментов не поддерживается.

| Параметр потока Live Translate | Значение |
|---|---|
| Аудио на входе | PCM 16 бит, моно, little-endian, 16 кГц |
| Аудио на выходе | PCM 16 бит, моно, little-endian, 24 кГц |
| Рекомендуемая порция входного звука | 100 мс, или 3 200 байт без заголовков |

Если переведённый голос звучит замедленно и ниже обычного, проверь частоту воспроизведения. При выводе потока 24 кГц на скорости 16 кГц секунда звука растянется до полутора секунд.

## 🔗 Ссылки

- [Карточка Gemini 4 Audio](https://deepmind.google/models/model-cards/gemini-4-audio/) · [Изменения Gemini API от 2 декабря](https://aistudio.google.com/docs/changelog#12-02-2026) · [Исходный пост](https://t.me/bugnotfeature/29520)
- [Nemotron VoiceChat](../Nemotron%20VoiceChat%20%28NVIDIA%29%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D0%B0%D1%8F%20full-duplex%20%D0%B3%D0%BE%D0%BB%D0%BE%D1%81%D0%BE%D0%B2%D0%B0%D1%8F%20%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D1%8C%2011B%20%28%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%E2%80%94%20GPU%2080%20%D0%93%D0%91%2C%20%D1%82%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B0%D0%BD%D0%B3%D0%BB%D0%B8%D0%B9%D1%81%D0%BA%D0%B8%D0%B9%2C%20%D0%BE%D0%B4%D0%B8%D0%BD%20%D0%B3%D0%BE%D0%BB%D0%BE%D1%81%2C%20%D0%BF%D1%80%D0%B8%D0%B7%D0%BD%D0%B0%D0%BD%D0%B8%D1%8F%20NVIDIA%29.md) — голосовой диалог с локальной моделью NVIDIA.
- [GigaAM Multilingual и GigaChat Audio](../GigaAM%20Multilingual%20%D0%B8%20GigaChat%20Audio%20%28%D0%A1%D0%B1%D0%B5%D1%80%29%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B5%20%D0%B0%D1%83%D0%B4%D0%B8%D0%BE%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D0%B8%20%D0%B4%D0%BB%D1%8F%20%D0%A1%D0%9D%D0%93%20%28ASR%20%2B%20audio-native%20LLM%29%2C%20%D1%84%D0%B0%D0%BA%D1%82%D1%8B%20%D0%BF%D1%80%D0%BE%D1%82%D0%B8%D0%B2%20%D1%85%D0%B0%D0%B9%D0%BF%D0%B0.md) — распознавание речи и работа с аудио на русском языке.

#AI #Google #Gemini #Аудио #Голос #Перевод #API
