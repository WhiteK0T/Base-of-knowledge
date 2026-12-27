---
создал заметку: 2026-12-27T17:20:40
author: WhiteK0T
tags:
  - AI
  - Аудио
  - Шумоподавление
  - ONNX
  - Python
  - OpenSource
Источник:
  - https://t.me/bugnotfeature/29681
  - https://github.com/suyash-singh101/fast-dpdfnet
  - https://huggingface.co/Ceva-IP/DPDFNet
  - https://github.com/k2-fsa/sherpa-onnx/releases/tag/speech-enhancement-models
---

# fast-dpdfnet — шумоподавление речи на CPU с ONNX

**[fast-dpdfnet](https://github.com/suyash-singh101/fast-dpdfnet)** — библиотека Python и консольная утилита для локальной очистки речи. Suyash Singh оптимизировал вычисления уже обученной модели [DPDFNet от Ceva](https://huggingface.co/Ceva-IP/DPDFNet) под процессоры. Код и исходные веса доступны по Apache-2.0.

Утилита обрабатывает WAV-файлы. Для звонков библиотеку нужно встроить в приложение, которое получает звук с микрофона и передаёт очищенный сигнал дальше. Виртуальный микрофон при установке не появляется.

В [демозаписях](https://github.com/suyash-singh101/fast-dpdfnet#audio-samples) можно сравнить оригинал, исходную модель и два ускоренных варианта. В первой записи послушай фоновые разговоры с 4,5 до 6,75 с, во второй — автомобильные гудки около 5 и 7,8 с. Модель может ослабить речь на фоне. Указать, чей именно голос сохранить при одновременном разговоре, в этом API нельзя.

## Когда получается ускорение в 6,4 раза

Исходный граф ONNX обрабатывает один поток с шагом 10 мс. Оптимизатор объединяет мелкие операции, а потоковая версия позволяет за один вызов обработать сразу несколько шагов и несколько независимых записей. Так процессор повторно использует одни и те же веса.

| Режим | Размер блока | Ускорение у автора | Три локальных запуска |
| --- | ---: | ---: | ---: |
| Исходная модель | 10 мс | 1× | 1× |
| Совместимый граф T=1, FP32 | 10 мс | 1,3× | 1,23–1,29× |
| Совместимый граф T=1, INT8 | 10 мс | 1,6× | 1,38–1,45× |
| Один поток, FP32 | 40 мс | — | 2,02–2,28× |
| Один поток, FP32 | 100 мс | 3,1× | 2,58–3,00× |
| Восемь потоков, FP32 | 40 мс | — | 3,19–3,64× |
| Восемь потоков, FP32 | 100 мс | 5,6× | 3,82–4,23× |
| Восемь потоков, INT8 | 100 мс | 6,4× | 5,16–5,87× |

[Автор](https://github.com/suyash-singh101/fast-dpdfnet#benchmarks-1-cpu-core) измерял скорость на одном потоке AMD EPYC Rome. Для локального сравнения трижды запустили [встроенный бенчмарк](https://github.com/suyash-singh101/fast-dpdfnet/blob/87b4d587038bf1c64cc5473da5c1af39cd970329/src/fast_dpdfnet/cli.py) на x86-64 с одним потоком ONNX Runtime. Он берёт 8 секунд синтетического сигнала с шумом, для пакета повторяет запись восемь раз и считает медиану трёх прогонов после прогрева. Оба столбца показывают выигрыш во времени обработки на поток относительно исходной модели в своём окружении.

**Для звонка** важна ещё и задержка. При 16 кГц блок 40 мс содержит 640 отсчётов, блок 100 мс — 1600. Чтобы отправить большой блок в обработку, придётся накопить ещё 60 мс звука. Для одного микрофона разумно начать с FP32 и 40 мс. Пакет из восьми потоков полезен серверу, который одновременно обслуживает несколько разговоров.

## Как запустить на Linux

> [!important] Для версии 0.1.0 важен конкретный файл весов
> В ревизии [`87b4d58`](https://github.com/suyash-singh101/fast-dpdfnet/tree/87b4d587038bf1c64cc5473da5c1af39cd970329) автоматическая загрузка `dpdfnet_baseline.onnx` с Hugging Face [возвращает HTTP 404](https://github.com/suyash-singh101/fast-dpdfnet/issues/4). У [Ceva](https://huggingface.co/Ceva-IP/DPDFNet/tree/main/onnx) есть `baseline.onnx`, но при экспорте потокового варианта с ним получен `KeyError: 'onnx::Conv_1436'`. [Экспортёр](https://github.com/suyash-singh101/fast-dpdfnet/blob/87b4d587038bf1c64cc5473da5c1af39cd970329/src/fast_dpdfnet/batched_export.py#L95) обращается к весам по внутренним именам. Переименование файла проблему не решает.

1. Скачай и распакуй [проверенную ревизию проекта](https://github.com/suyash-singh101/fast-dpdfnet/archive/87b4d587038bf1c64cc5473da5c1af39cd970329.zip). Открой каталог, где лежит `pyproject.toml`.
2. В виртуальном окружении Python 3.10+ установи [PyTorch для CPU](https://pytorch.org/get-started/locally/) и выполни `python -m pip install ".[convert]"`. Для экспорта нужны PyTorch, ONNX и ONNX Script. Для обработки готовой потоковой модели достаточно базовой установки `python -m pip install .` с NumPy и ONNX Runtime.
3. Сохрани [`dpdfnet_baseline.onnx` из релиза sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx/releases/download/speech-enhancement-models/dpdfnet_baseline.onnx) рядом с `pyproject.toml`. В примере используется Bash для вызова готовой утилиты. Команды проверяют SHA-256 файла, экспортируют модели, очищают первую демозапись и измеряют скорость.

<details><summary>Bash — запуск консольной утилиты fast-dpdfnet из корня проекта</summary>

```bash
set -eu
printf '%s  %s\n' \
  debaf0e8893479fca91b8b4c1eae8db195aa8980ccc9012f5809fde2b738151a \
  dpdfnet_baseline.onnx | sha256sum --check
fast-dpdfnet optimize --model ./dpdfnet_baseline.onnx --output-dir ./models
fast-dpdfnet enhance docs/audio/scenario1_voices_1_noisy.wav clean.wav \
  --model ./models/dpdfnet_baseline_bt_fp32.onnx
fast-dpdfnet benchmark --model ./dpdfnet_baseline.onnx
```

</details>

Сравни `clean.wav` с исходником из `docs/audio/`. Для своей записи замени путь к входному файлу. Встроенный считыватель принимает **16-битный PCM WAV с частотой 8 или 16 кГц** и сводит каналы в моно. Голосовое сообщение в Opus или запись с частотой 48 кГц сначала нужно преобразовать.

### Как выбрать файл из models

- **`*_t1_fp32.onnx` и `*_t1_qint8.onnx`** сохраняют интерфейс исходной модели для [sherpa-onnx](https://k2-fsa.github.io/sherpa/onnx/speech-enhancement/dpdfnet.html). Этот режим подходит и для оптимизации `dpdfnet2`, `dpdfnet4` и `dpdfnet8`.
- **`*_bt_fp32.onnx`** подходит для `enhance` и [потокового API](https://github.com/suyash-singh101/fast-dpdfnet/blob/87b4d587038bf1c64cc5473da5c1af39cd970329/src/fast_dpdfnet/streamer.py). Для каждого разговора создай отдельное состояние через `create_stream()`. Передавай его между вызовами `process_chunk()` или вместе с другими состояниями в `process_batch()`. Длина блока кратна 10 мс.
- **`*_bt_t10_qint8.onnx`** занимает около 2,9 МиБ вместо 8,3 МиБ у потоковой FP32. Часть весов хранится в INT8. Для потокового API длина блока должна быть кратна 100 мс. Размер задаётся при экспорте.

## Что проверено на записях

27 декабря 2026 года на Python 3.14, PyTorch 2.16.0 CPU и ONNX Runtime 1.32.0 удалось экспортировать все четыре варианта и обработать обе демозаписи в FP32. В записи с улицей на участке 4,8–5,2 с среднеквадратичный уровень сигнала снизился с −16,0 до −45,5 dBFS. В расчёт попали все звуки на этом участке, в том числе возможная речь.

Из девяти [тестов проекта](https://github.com/suyash-singh101/fast-dpdfnet/tree/87b4d587038bf1c64cc5473da5c1af39cd970329/tests) прошли восемь, включая проверку независимости потоков. В тесте на 8 кГц с блоками 40 мс отношение мощности сигнала FP32 к мощности разницы между FP32 и INT8 составило **19 дБ при требовании выше 25 дБ**. Для телефонной речи стоит сравнить оба варианта на своих записях.

Автор оценивал качество на [DPDFNet EvalSet](https://huggingface.co/datasets/Ceva-IP/DPDFNet_EvalSet) с девятью типами шума. По данным автора, при переходе на INT8 оценка качества речи WB-PESQ снизилась с 2,87 до 2,85, показатель разборчивости STOI остался 0,914. Встроенный бенчмарк эти оценки не воспроизводит. Если цель — расшифровка, сравни число ошибок распознавания до и после очистки на одном наборе фраз, особенно в именах и числах.

## 🔗 Ссылки

- [Пост «Не баг, а фича» от 9 декабря 2026 года](https://t.me/bugnotfeature/29681) · [Исходный проект Ceva](https://github.com/ceva-ip/DPDFNet) · [Оптимизации графа ONNX](https://github.com/suyash-singh101/fast-dpdfnet/blob/main/MODIFICATIONS.md)
- [GigaAM Multilingual и GigaChat Audio — распознавание речи и оценка ошибок](../GigaAM%20Multilingual%20%D0%B8%20GigaChat%20Audio%20%28%D0%A1%D0%B1%D0%B5%D1%80%29%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B5%20%D0%B0%D1%83%D0%B4%D0%B8%D0%BE%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D0%B8%20%D0%B4%D0%BB%D1%8F%20%D0%A1%D0%9D%D0%93%20%28ASR%20%2B%20audio-native%20LLM%29%2C%20%D1%84%D0%B0%D0%BA%D1%82%D1%8B%20%D0%BF%D1%80%D0%BE%D1%82%D0%B8%D0%B2%20%D1%85%D0%B0%D0%B9%D0%BF%D0%B0.md)
- [Nemotron VoiceChat — голосовой диалог в реальном времени](../Nemotron%20VoiceChat%20%28NVIDIA%29%20%E2%80%94%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D0%B0%D1%8F%20full-duplex%20%D0%B3%D0%BE%D0%BB%D0%BE%D1%81%D0%BE%D0%B2%D0%B0%D1%8F%20%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D1%8C%2011B%20%28%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%E2%80%94%20GPU%2080%20%D0%93%D0%91%2C%20%D1%82%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%B0%D0%BD%D0%B3%D0%BB%D0%B8%D0%B9%D1%81%D0%BA%D0%B8%D0%B9%2C%20%D0%BE%D0%B4%D0%B8%D0%BD%20%D0%B3%D0%BE%D0%BB%D0%BE%D1%81%2C%20%D0%BF%D1%80%D0%B8%D0%B7%D0%BD%D0%B0%D0%BD%D0%B8%D1%8F%20NVIDIA%29.md)

#AI #Аудио #Шумоподавление #ONNX #Python #OpenSource
