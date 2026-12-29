---
создал заметку: 2026-12-29T17:04:04
author: WhiteK0T
tags:
  - GPU
  - NVIDIA
  - CUDA
  - Hardware
  - UEFI
Источник:
  - https://t.me/prohitec/15974
  - https://github.com/physicsdolphin/nv-uefi-unlocker/releases/tag/v2.3.0-rc6
  - https://github.com/physicsdolphin/nv-uefi-unlocker/blob/main/docs/community-reports.en.md
  - https://github.com/physicsdolphin/nv-uefi-unlocker/blob/main/docs/turing-tpc-unlock-matrix.md
  - https://www.nvidia.com/en-us/geforce/graphics-cards/compare/
  - https://www.computerbase.de/news/grafikkarten/jetzt-auch-fuer-geforce-modder-schalten-bis-zu-20-prozent-mehr-cuda-kerne-frei.101014/
  - https://videocardz.com/newz/modders-successfully-unlock-disabled-cuda-cores-on-nvidia-geforce-rtx-40-gpus
---

# NV UEFI Unlocker — дополнительные CUDA-ядра на GeForce RTX 20 и RTX 40

На отдельных GeForce поколений Turing и Ada Lovelace энтузиастам удалось задействовать вычислительные блоки, отключённые в заводской конфигурации. Самый показательный пример — **две RTX 4080**. На одной проверили работу 9 984 CUDA-ядер под нагрузкой. На другой GPU-Z показал 10 240 ядер, как у RTX 4080 SUPER, но сопоставимых тестов производительности для этого экземпляра нет.

[Pro Hi-Tech](https://t.me/prohitec/15974) собрал результаты нескольких экспериментов. На 29 декабря 2026 года разработчики NV UEFI Unlocker опубликовали [предварительную версию v2.3.0-rc6](https://github.com/physicsdolphin/nv-uefi-unlocker/releases/tag/v2.3.0-rc6). Последним стабильным выпуском оставался v2.2.1. Часть результатов получена с другими версиями и отдельными инструментами участников проекта.

## Откуда берутся дополнительные ядра

У одного кристалла бывают разные заводские конфигурации. Часть блоков отключают при выпуске конкретной модели, часть может иметь аппаратные дефекты. Поэтому у двух карт с одинаковым названием доступный резерв и стабильность могут различаться.

В этих тестах единица изменения — **TPC** (Texture Processing Cluster). В неё входят два потоковых мультипроцессора **SM** (Streaming Multiprocessor). У рассматриваемых RTX 20 на один SM приходится 64 CUDA-ядра, у RTX 40 — 128. Отсюда шаг в 128 или 256 ядер соответственно.

В [GPU Unlock](GPU%20Unlock%20%E2%80%94%20%D0%BF%D0%BE%D0%BB%D0%BD%D0%B0%D1%8F%20%D1%81%D0%BA%D0%BE%D1%80%D0%BE%D1%81%D1%82%D1%8C%20FP16-BF16%20%D1%82%D0%B5%D0%BD%D0%B7%D0%BE%D1%80%D0%BD%D1%8B%D1%85%20%D1%8F%D0%B4%D0%B5%D1%80%20%D0%BD%D0%B0%20GeForce%20RTX%2020-30-40%20%28%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8C%20%D1%8F%D0%B4%D1%80%D0%B0%20Linux%20%D0%B4%D0%BE%20%D0%B4%D1%80%D0%B0%D0%B9%D0%B2%D0%B5%D1%80%D0%B0%20NVIDIA%2C%20%C3%972%20%D0%B2%20GEMM%2C%20%D0%B4%D0%BE%20%2B60%25%20%D0%B2%20ComfyUI%29.md) подробно разобрано другое изменение — повышение скорости матричных операций на уже активных тензорных ядрах. При сравнении замеров важно выяснить, менялось ли одновременно число SM и быстродействие тензорных ядер. Иначе нельзя определить вклад каждого изменения.

## Что удалось на отдельных картах

Штатные конфигурации можно сверить с [таблицей NVIDIA](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/) и [отчётами по Turing](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/turing-tpc-unlock-matrix.md). Проценты в таблице показывают изменение **числа CUDA-ядер** относительно исходной конфигурации каждого экземпляра.

| Видеокарта | SM до → после | CUDA-ядра до → после | Прирост | Что подтверждает отчёт |
| --- | ---: | ---: | ---: | --- |
| [RTX 2060 Mobile, TU106](https://github.com/physicsdolphin/nv-uefi-unlocker/issues/342) | 30 → 36 | 1 920 → 2 304 | 20,0% | Участник использовал собственную реализацию под Windows без этапа UEFI. CUDA задействовала все 36 SM |
| [RTX 2060 Mobile, другой ноутбук](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/evidence/issue359-1f11-dell-g7-tpc/README.md) | 30 → 34 | 1 920 → 2 176 | 13,3% | На Dell G7 7790 после загрузки через UEFI определились 34 SM |
| [RTX 2080 Ti, TU102](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/evidence/issue362-1e07-2080ti-tpc-legacy/README.md) | 68 → 72 | 4 352 → 4 608 | 5,9% | На карте Gigabyte драйвер CUDA увидел 72 SM. В других отчётах встречаются 70 SM и отсутствие прироста |
| [RTX 4050 Laptop, AD107](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/evidence/issue369-4050l-28e1-ad107-ovr-1228/README.md) | 20 → 24 | 2 560 → 3 072 | 20,0% | Снимок GPU-Z, без сравнительного теста и проверки всех SM под нагрузкой |
| [RTX 4070, AD104](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/evidence/issue237-2786-ad104-linux-ovr-1228/README.md) | 46 → 48 | 5 888 → 6 144 | 4,3% | В тесте под Linux вычислительную нагрузку получили все 48 SM |
| [RTX 4070 Ti SUPER, AD102](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/evidence/issue237-2689-gpc8-ovr-race-1228/README.md) | 66 → 68 | 8 448 → 8 704 | 3,0% | Конфигурация подтверждена диагностикой и снимком GPU-Z |
| [RTX 4080, AD103](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/evidence/ad103-4080-ovr-race-1228/README.md) | 76 → 78 | 9 728 → 9 984 | 2,6% | Замер при одинаковых частотах и 100 циклов проверки |
| [RTX 4080, другой экземпляр](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/evidence/d358-2704-4080-ovr-2cut-1228/README.md) | 76 → 80 | 9 728 → 10 240 | 5,3% | GPU-Z показал 10 240 шейдеров. Работа всех 80 SM под нагрузкой не проверена |
| [RTX 4090, AD102](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/evidence/issue237-2684-4090-ovr-gpc1-1228/README.md) | 128 → 130 | 16 384 → 16 640 | 1,6% | По отчёту владельца, за 10 минут вычислений на всех 130 SM ошибок не обнаружено |

**Откуда у RTX 4090 цифра 16 896?** На своём экземпляре [VideoCardz](https://videocardz.com/newz/modders-successfully-unlock-disabled-cuda-cores-on-nvidia-geforce-rtx-40-gpus) обнаружил два потенциально доступных TPC. Расчёт для четырёх дополнительных SM даёт 132 × 128 = 16 896 CUDA-ядер. Редакция карту не модифицировала. В проверенном отчёте о 130 работающих SM фигурирует другой экземпляр.

## Как изменилось быстродействие

- **RTX 4080 с 78 SM.** При одинаковых частотах в [тесте FP32 FMA](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/evidence/ad103-4080-ovr-race-1228/README.md) результат вырос с 39,328 до 40,364 TFLOPS, примерно на 2,6%. Отдельно карта прошла 100 циклов со сменой частот за 18 минут без вычислительных ошибок. Эти данные относятся к конфигурации с 9 984 ядрами.
- **RTX 2060 Mobile с 36 SM.** В [отчёте участника](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/turing-tpc-unlock-matrix.md) при лимите около 88 Вт матричное умножение FP32 ускорилось с 4,0 до 4,5 TFLOPS, то есть примерно на 12,5%. В тесте обучения блока трансформера скорость выросла с 45,0–45,6 до 48,8 итерации в секунду. Для 36 SM приведён один прогон.

При прежнем лимите мощности большее число активных блоков может сопровождаться снижением частоты. В игре результат также зависит от процессора и пропускной способности памяти. Из этих измерений нельзя вывести прибавку к FPS или скорость генерации токенов конкретной модели.

## Как оценить подобное сообщение

1. **Что определилось?** Снимок GPU-Z показывает конфигурацию, которую видит программа. Для сравнения нужны исходные данные именно этой карты.
2. **Что реально работало?** Тест с распределением вычислений по SM и сверкой ответов даёт больше сведений, чем один счётчик шейдеров.
3. **Что ускорилось?** Сравни одну нагрузку до и после при одинаковых частотах, лимите мощности, драйвере и настройках. Отдельно проверь стабильность на длительной нагрузке.

> [!warning] Риски
> Возможны ошибки вычислений без явного сбоя приложения, зависания и проблемы после сна или перезапуска драйвера. В описанном тесте RTX 4080 изменение сбрасывалось после полного отключения питания. Короткий успешный тест не гарантирует корректность длительных вычислений. Для рабочей машины с важными данными разумно сохранить штатную конфигурацию.

## 🔗 Ссылки

- [Исходный пост Pro Hi-Tech](https://t.me/prohitec/15974) · [Обзор ComputerBase](https://www.computerbase.de/news/grafikkarten/jetzt-auch-fuer-geforce-modder-schalten-bis-zu-20-prozent-mehr-cuda-kerne-frei.101014/)
- [Сводка отчётов сообщества](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/community-reports.en.md) · [Различия экземпляров Turing](https://github.com/physicsdolphin/nv-uefi-unlocker/blob/3a2144d24ebd7118f0087cd62a22d58d1f9511b3/docs/turing-tpc-unlock-matrix.md)
- [GPU Unlock — скорость тензорных операций на GeForce](GPU%20Unlock%20%E2%80%94%20%D0%BF%D0%BE%D0%BB%D0%BD%D0%B0%D1%8F%20%D1%81%D0%BA%D0%BE%D1%80%D0%BE%D1%81%D1%82%D1%8C%20FP16-BF16%20%D1%82%D0%B5%D0%BD%D0%B7%D0%BE%D1%80%D0%BD%D1%8B%D1%85%20%D1%8F%D0%B4%D0%B5%D1%80%20%D0%BD%D0%B0%20GeForce%20RTX%2020-30-40%20%28%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8C%20%D1%8F%D0%B4%D1%80%D0%B0%20Linux%20%D0%B4%D0%BE%20%D0%B4%D1%80%D0%B0%D0%B9%D0%B2%D0%B5%D1%80%D0%B0%20NVIDIA%2C%20%C3%972%20%D0%B2%20GEMM%2C%20%D0%B4%D0%BE%20%2B60%25%20%D0%B2%20ComfyUI%29.md)

#GPU #NVIDIA #CUDA #Hardware #UEFI
