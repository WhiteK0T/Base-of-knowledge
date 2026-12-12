---
создал заметку: 2026-12-12T10:40:00
author: WhiteK0T
tags:
  - cobalt
  - Загрузчики
  - Видео
  - SelfHosted
  - Docker
Источник:
  - https://t.me/bugnotfeature/29316
  - https://github.com/imputnet/cobalt
  - https://cobalt.tools/about/general
  - https://github.com/imputnet/cobalt/blob/main/docs/run-an-instance.md
  - https://github.com/imputnet/cobalt/blob/main/docs/protect-an-instance.md
  - https://github.com/imputnet/cobalt/blob/main/docs/api.md
---

# ⬇️ cobalt — качалка «вставил ссылку — получил файл»

[**cobalt**](https://github.com/imputnet/cobalt) — открытая качалка медиа: вставляешь ссылку и получаешь видео, звук, фото или GIF. Работает в браузере на [cobalt.tools](https://cobalt.tools/) без установки либо на своём инстансе. Ни рекламы, ни трекеров, ни платного доступа — только строка для ссылки. Есть режим «только звук», TikTok без водяного знака, субтитры и очередь из нескольких загрузок. Заметка по посту канала «Не баг, а фича»; факты сверены с репозиторием и официальными страницами проекта.

| | |
| :--- | :--- |
| Лицензия | API — AGPL-3.0; веб-интерфейс — CC-BY-NC-SA-4.0 (некоммерческая) |
| Стек | веб — SvelteKit, API — Node.js (Express), медиа обрабатывает ffmpeg |
| Репозиторий | ≈47,9 тыс. звёзд, создан в июле 2022 |
| Сервисы | 21: YouTube, TikTok, Twitter/X, Instagram, Reddit, VK, Pinterest, Snapchat, SoundCloud, Vimeo, Twitch (клипы), Bluesky, Tumblr, Dailymotion, Loom, Newgrounds, Streamable, Rutube, Bilibili, OK.ru |
| Состояние | версия 11.7 — последний коммит 6 апреля 2026; сайт и публичный инстанс работают |

## 1. Как устроено

cobalt состоит из двух частей:

- **Веб-приложение** — интерфейс: строка для ссылки, настройки, очередь загрузок, вкладка remux.
- **Инстанс** (processing instance) — API, который разбирает ссылку, узнаёт у сервиса адрес файла и передаёт файл вам.

Сервер ничего не пишет на диск: файл идёт через него потоком, как через прокси. По [политике проекта](https://cobalt.tools/about/privacy) сведения о передаче держатся в памяти 90 секунд, зашифрованные ключом, который есть только у вас (он в ссылке), а логов загрузок нет.

Что умеет интерфейс:

- **Обработка в браузере.** С версии 11 склейка видео со звуком, извлечение звука, обложки и субтитры делаются в самом браузере (ffmpeg в WebAssembly), с 11.2 это включено по умолчанию. У файлов правильные заголовки — их открывают Vegas Pro, Logic и мессенджеры, а нагрузка на публичные инстансы меньше. Если устройство не тянет, файл обрабатывает сервер.
- **Очередь.** Можно добавить много ссылок подряд; общий прогресс — в углу экрана, готовые файлы лежат во временном хранилище вкладки до её перезагрузки.
- **Remux.** Перекладывает ваш видеофайл в другой контейнер без перекодирования, можно несколько сразу.
- **Настройки YouTube.** Качество до 8K, кодек h264/av1/vp9, контейнер mp4/webm/mkv, выбор дорожки дубляжа, субтитры.
- **Ссылка сразу на загрузку.** `https://cobalt.tools/#<ссылка на ролик>`.

## 2. Что важно знать до использования

- **YouTube на публичном cobalt.tools то работает, то нет.** YouTube ограничивает инстансы со своей стороны. В [changelog 11.2](https://github.com/imputnet/cobalt/blob/main/web/changelogs/11.2.md) скачивание сначала объявили восстановленным, а затем добавили: «не надолго, YouTube на главном инстансе снова недоступен». Открытый [issue #1356](https://github.com/imputnet/cobalt/issues/1356) — 49 комментариев. Остальные сервисы работают. Обходные пути — свой инстанс (раздел 3) или [yt-dlp](yt-dlp.md).
- **Публичный API не предназначен для сторонних проектов.** `api.cobalt.tools` защищён от ботов (Cloudflare Turnstile); документация просит для своего кода поднимать собственный инстанс или договариваться с владельцем.
- **Развитие замедлилось.** За 2025 год — 806 коммитов, за 2026 — 23, последний в апреле. Из 38 закрытых в 2026 году pull request'ов влито 5, ещё 53 остаются открытыми. Официального заявления о будущем проекта я не нашёл; сайт при этом работает.
- **Только публичный и бесплатный контент.** Проект прямо указывает: cobalt — не инструмент пиратства, платный доступ и DRM он не обходит.
- **Право.** Ответственность за то, что скачано и как использовано, лежит на пользователе: условия площадки и лицензии нарушать нельзя, авторов нужно указывать.

## 3. Свой инстанс

API поставляется образом `ghcr.io/imputnet/cobalt:11`. Из настроек обязательна только `API_URL` — адрес, по которому инстанс доступен снаружи; без него не работает передача файлов. Интерфейс можно оставить официальный: Настройки → «инстансы» → «использовать сторонний инстанс», затем указать домен и ключ доступа.

Минимальный `docker-compose.yml` для личного инстанса с ключом API (по [официальному примеру](https://github.com/imputnet/cobalt/blob/main/docs/examples/docker-compose.example.yml)):

```yaml
services:
    cobalt:
        image: ghcr.io/imputnet/cobalt:11
        init: true
        read_only: true
        restart: unless-stopped
        container_name: cobalt
        labels:
            - com.centurylinklabs.watchtower.scope=cobalt
        ports:
            - 127.0.0.1:9000:9000/tcp   # наружу — только за reverse proxy
        environment:
            API_URL: "https://<API-ДОМЕН>/"
            API_AUTH_REQUIRED: "1"      # без ключа API запросы не принимаются
            API_KEY_URL: "file:///keys.json"
        volumes:
            - ./keys.json:/keys.json:ro

    watchtower:                          # автообновление образа
        image: ghcr.io/containrrr/watchtower
        restart: unless-stopped
        command: --cleanup --scope cobalt --interval 900 --include-restarting
        volumes:
            - /var/run/docker.sock:/var/run/docker.sock
```

`keys.json` лежит рядом с compose-файлом. Ключ — это UUID v4 (`uuidgen` или `cat /proc/sys/kernel/random/uuid`); у каждого можно задать лимит запросов, подсети и список сервисов:

```json
{
    "<UUID-ключа>": {
        "name": "home",
        "limit": 100,
        "ips": ["192.168.1.0/24"],
        "allowedServices": "all"
    }
}
```

```bash
docker compose up -d
docker compose logs -f cobalt
```

Если инстанс открыт другим людям, добавьте защиту от ботов: `TURNSTILE_SITEKEY`, `TURNSTILE_SECRET` и `JWT_SECRET` (случайная строка длиннее 16 символов) — все три сразу. Другие полезные переменные:

| Переменная | Что делает |
| :--- | :--- |
| `DURATION_LIMIT` | максимальная длина медиа в секундах |
| `DISABLED_SERVICES` | сервисы, которые отключить (через запятую) |
| `COOKIE_PATH` | файл `cookies.json` с cookie и токенами сервисов — для контента, требующего входа |
| `FREEBIND_CIDR` | IPv6-префикс, из которого инстанс берёт случайный адрес для каждой загрузки |
| `RATELIMIT_WINDOW`, `RATELIMIT_MAX` | окно в секундах и число запросов с одного адреса |
| `API_LISTEN_ADDRESS` | адрес, на котором API слушает порт (по умолчанию `0.0.0.0`) |

Docker на хосте:

| Система | Установка |
| :--- | :--- |
| **Gentoo** (OpenRC) | `emerge --ask app-containers/docker app-containers/docker-compose` → `rc-update add docker default && rc-service docker start` |
| **Debian / Ubuntu** | `sudo apt install docker.io docker-compose` → `sudo systemctl enable --now docker` |
| **Arch** | `sudo pacman -S docker docker-compose` → `sudo systemctl enable --now docker` |
| **Entware** | не подойдёт: нужен Docker или Node.js с ffmpeg и заметно больше памяти, чем у роутера; там уместнее [yt-dlp](yt-dlp.md) |

Без Docker API запускается из исходников: Node.js 18+, git и pnpm (`npm install -g pnpm`; в Arch есть `pacman -S pnpm`), затем в каталоге `api/` — `pnpm install`, файл `.env` с `API_URL=http://localhost:9000/` и `pnpm start`. В Ubuntu 22.04 дополнительно нужен сервис `nscd`, иначе ffmpeg не разрешает DNS. Свой интерфейс, если он нужен, собирается из `web/` с обязательной переменной сборки `WEB_DEFAULT_API` — адресом вашего инстанса.

## 4. API своего инстанса

| Метод | Назначение |
| :--- | :--- |
| `POST /session` | краткоживущий JWT после решения Turnstile (если он включён) |
| `POST /` | основной запрос: JSON со ссылкой → адрес файла |
| `GET /` | сведения об инстансе: версия, ветка, коммит |
| `GET /tunnel` | передача самого файла |

```bash
API='https://<API-ДОМЕН>'
curl -s -X POST "$API/" \
  -H 'Accept: application/json' -H 'Content-Type: application/json' \
  -H 'Authorization: Api-Key <UUID-ключа>' \
  -d '{"url":"https://www.youtube.com/watch?v=<id>","videoQuality":"1080","downloadMode":"auto"}'
```

В ответе `{"status":"tunnel","url":"…","filename":"…"}`: `url` — адрес, по которому отдаётся файл, `filename` — имя, которое предлагает cobalt. Возможные `status`: `tunnel` (файл передаётся через инстанс), `redirect` (прямой адрес сервиса), `local-processing` (обрабатывает браузер), `picker` (в посте несколько файлов — выбирайте), `error`.

Все ключи запроса, кроме `url`, необязательные:

| Ключ | Значения | По умолчанию |
| :--- | :--- | :--- |
| `url` | ссылка на контент | обязателен |
| `videoQuality` | `max` / `4320` / `2160` / `1440` / `1080` / `720` / `480` / `360` / `240` / `144` | `1080` |
| `downloadMode` | `auto` / `audio` / `mute` | `auto` |
| `audioFormat` | `best` / `mp3` / `ogg` / `wav` / `opus` | `mp3` |
| `audioBitrate` | `320` / `256` / `128` / `96` / `64` / `8` (кбит/с) | `128` |
| `youtubeVideoCodec` | `h264` / `av1` / `vp9` | `h264` |
| `youtubeVideoContainer` | `auto` / `mp4` / `webm` / `mkv` | `auto` |
| `subtitleLang` | код языка ISO 639-1 | нет |

## 5. cobalt или yt-dlp

| | cobalt | [yt-dlp](yt-dlp.md) |
| :--- | :--- | :--- |
| Где работает | браузер: публичный или свой инстанс | командная строка на вашей машине |
| Установка | не нужна | ставится локально |
| Сервисы | 21 | 1000+ |
| YouTube | на публичном инстансе периодически недоступен | обновляется часто, при проверке «вы не бот» помогают cookies |
| Скрипты | только через свой инстанс | да, это его основа |
| Обновления | зависят от инстанса | обновляете сами |

## Связанные заметки

- [Загрузчики видео — какой выбрать](%D0%97%D0%B0%D0%B3%D1%80%D1%83%D0%B7%D1%87%D0%B8%D0%BA%D0%B8%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%20%E2%80%94%20%D0%BA%D0%B0%D0%BA%D0%BE%D0%B9%20%D0%B2%D1%8B%D0%B1%D1%80%D0%B0%D1%82%D1%8C.md) — общая картина и другие оболочки
- [yt-dlp — движок загрузки видео (CLI)](yt-dlp.md) — надёжнее для YouTube и для скриптов
- [Seal](Seal.md) — «вставил ссылку → скачал» на Android
- [Open Video Downloader](Open%20Video%20Downloader.md) — то же, но программой на десктопе

## 🔗 Ссылки

- Пост: https://t.me/bugnotfeature/29316
- Репозиторий: https://github.com/imputnet/cobalt
- Сайт: https://cobalt.tools/
- Что такое cobalt: https://cobalt.tools/about/general
- Политика приватности: https://cobalt.tools/about/privacy
- Как запустить инстанс: https://github.com/imputnet/cobalt/blob/main/docs/run-an-instance.md
- Как защитить инстанс: https://github.com/imputnet/cobalt/blob/main/docs/protect-an-instance.md
- Переменные окружения: https://github.com/imputnet/cobalt/blob/main/docs/api-env-variables.md
- Документация API: https://github.com/imputnet/cobalt/blob/main/docs/api.md

#cobalt #Загрузчики #Видео #SelfHosted #Docker
