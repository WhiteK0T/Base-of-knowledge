---
создал заметку: 2026-12-12T22:20:00
author: WhiteK0T
tags:
  - Tools
  - Hermes
  - Генератор
  - Python
Источник:
  - https://hermes-agent.nousresearch.com/docs/reference/slash-commands
  - https://hermes-agent.nousresearch.com/docs/reference/cli-commands
  - https://hermes-agent.nousresearch.com/docs/user-guide/cli
  - https://hermes-agent.nousresearch.com/docs/user-guide/tui
---

# 🖼️ hermes-poster — генератор постера-шпаргалки Hermes Agent

Скрипт [`poster.py`](poster.py) собирает постер **2560×1440** для заметки [Hermes Agent — шпаргалка команд](../../AI/Agents/Hermes/Hermes%20Agent%20%E2%80%94%20%D1%88%D0%BF%D0%B0%D1%80%D0%B3%D0%B0%D0%BB%D0%BA%D0%B0%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4.md) и кладёт его в `Cache/Hermes/hermes-cheatsheet-2560x1440.png`.

Движок и оформление взяты из [claude-code-poster](../claude-code-poster/README.md) — те же, что у [codex-cli-poster](../codex-cli-poster/README.md):
- цветные шапки блоков с иконками, светлые подложки;
- клавиши нарисованы «кнопками», подзаголовки — курсивом с линией;
- команды — моноширинным жирным;
- шрифты — Inter и JetBrains Mono.

Отличаются содержание и раскладка: девять блоков, включая «Статус-бар» со значками строки состояния. Бейджей нет — у Hermes нет понятия «новое в этой версии шпаргалки», это её первый выпуск.

## Как устроен

1. Содержимое лежит в самом скрипте, в списке `BLOCKS`: блок = заголовок, иконка, цвет и разделы со строками. Строка — это команда и пояснение, или клавиши через `K("Ctrl", "C")`.
2. `COLUMNS` задаёт, какие блоки в какой из пяти колонок.
3. Скрипт собирает HTML и делает headless-скриншот Firefox (или Chromium). Затем через Pillow проверяет, не упёрлась ли какая-то колонка в низ, и сжимает PNG.
4. Шрифты скачиваются один раз в `~/.cache/bok-poster-fonts/` — общий кэш с двумя другими генераторами, в репозиторий они не попадают.

## Запуск

<details><summary>Команды</summary>

```bash
python3 Tools/hermes-poster/poster.py                 # PNG в Cache/, дата сверки — сегодня
python3 Tools/hermes-poster/poster.py --size 19       # кегль меньше, если не влезает (по умолчанию 20)
python3 Tools/hermes-poster/poster.py --date 12.12.2026 --html /tmp/poster.html   # с датой и промежуточным HTML
```

</details>

Скрипт печатает «низ колонок» в пикселях. При кегле 20 самая длинная колонка заканчивается около 1290 из 1440; кегль 21 уже не влезает — две колонки упираются в низ.

## Зависимости по системам

| Система | Что поставить |
| :--- | :--- |
| **Gentoo** | `emerge --ask www-client/firefox dev-python/pillow` (или `www-client/firefox-bin`) |
| **Debian / Ubuntu** | `apt install firefox-esr python3-pil` (Ubuntu: `firefox` из snap или PPA Mozilla) |
| **Arch** | `pacman -S firefox python-pillow` |
| **Entware** | не подходит: нужен полноценный браузер для рендеринга |

Вместо Firefox подойдёт Chromium (`chromium`, `google-chrome`) — скрипт найдёт его сам. Pillow необязателен: без него постер соберётся, но без проверки высоты и сжатия. Для иконок в шапках нужен шрифт Noto Color Emoji.

## Когда пересобирать

После правок заметки-шпаргалки:
1. перенесите изменения в `BLOCKS`;
2. запустите скрипт и проверьте картинку;
3. обновите дату сверки и версию Hermes в описании постера в заметке. Коммит репозитория и версия указаны в подписи внизу постера — они задаются в `build_html`.

#Tools #Hermes #Генератор #Python
