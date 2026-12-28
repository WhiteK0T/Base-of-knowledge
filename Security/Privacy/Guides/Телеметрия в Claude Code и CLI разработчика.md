---
создал заметку: 2026-12-27T18:15:00
author: WhiteK0T
tags:
  - Security
  - Privacy
  - CLI
  - Claude_Code
  - Bash
  - PowerShell
Источник:
  - https://t.me/bugnotfeature/29685
  - https://code.claude.com/docs/en/data-usage
  - https://code.claude.com/docs/en/env-vars
  - https://bun.sh/docs/runtime/environment-variables
  - https://cli.github.com/manual/gh_help_environment
  - https://github.com/cloudflare/workers-sdk/blob/main/packages/wrangler/telemetry.md
  - https://nextjs.org/telemetry
  - https://astro.build/telemetry/
  - https://vercel.com/docs/cli/telemetry
---

# Телеметрия в Claude Code и CLI разработчика

Чтобы отключить в **Claude Code** статистику использования и автоматические отчёты об ошибках, задай `DISABLE_TELEMETRY=1` и `DISABLE_ERROR_REPORTING=1` перед запуском `claude`. Если пользуешься только Claude Code, этих двух переменных достаточно. Остальные переменные из [подборки](https://t.me/bugnotfeature/29685) пригодятся для других инструментов.

Эти настройки управляют диагностикой. Claude Code по-прежнему отправляет запросы и необходимый для ответа контекст провайдеру модели. Отдельно действуют [правила хранения данных и их использования для обучения](https://code.claude.com/docs/en/data-usage).

## Какие переменные выбрать

| Переменная и значение | Где действует | Что отключает |
| --- | --- | --- |
| `DISABLE_TELEMETRY=1` | [Claude Code](https://code.claude.com/docs/en/data-usage#telemetry-services) | Метрики использования, времени ответа и надёжности. Также прекращается загрузка флагов функций, из-за чего может стать недоступен Remote Control |
| `DISABLE_ERROR_REPORTING=1` | [Claude Code](https://code.claude.com/docs/en/env-vars) | Автоматические отчёты о внутренних ошибках и трассировки стека. Пользователь по-прежнему может отправить отчёт через `/feedback` |
| `DO_NOT_TRACK=1` | [Bun](https://bun.sh/docs/runtime/environment-variables), Claude Code, GitHub CLI, Wrangler | У Bun отключает автоматическую отправку отчётов о сбоях на `bun.report`. В Claude Code действует как `DISABLE_TELEMETRY=1` |
| `GH_TELEMETRY=false` | [GitHub CLI](https://cli.github.com/manual/gh_help_environment) | Телеметрию команд `gh`. Значение `GH_TELEMETRY` имеет приоритет над `DO_NOT_TRACK` |
| `WRANGLER_SEND_METRICS=false` | [Cloudflare Wrangler](https://github.com/cloudflare/workers-sdk/blob/main/packages/wrangler/telemetry.md) | Метрики использования Wrangler. Здесь `DO_NOT_TRACK=1` имеет приоритет даже при `WRANGLER_SEND_METRICS=true` |
| `NEXT_TELEMETRY_DISABLED=1` | [Next.js](https://nextjs.org/telemetry) | Статистику использования Next.js при разработке и сборке |
| `ASTRO_TELEMETRY_DISABLED=1` | [Astro](https://astro.build/telemetry/) | События использования Astro CLI |
| `VERCEL_TELEMETRY_DISABLED=1` | [Vercel CLI](https://vercel.com/docs/cli/telemetry) | Телеметрию конкретного запуска `vercel`. Сохранённая настройка остаётся прежней |

> [!tip] Если нужен Remote Control
> При отключении только отчётов об ошибках оставь `DISABLE_ERROR_REPORTING=1`. Проверь, что в окружении нет ни `DISABLE_TELEMETRY`, ни `DO_NOT_TRACK=1`. Даже если ты задал `DO_NOT_TRACK` ради Bun, его унаследует и запущенный из того же терминала Claude Code.

## Как применить

Выбери строки для нужных программ. Команды ниже меняют окружение текущего терминала и запускаемых из него процессов. Уже запущенные инструменты нужно перезапустить.

<details><summary>Linux и macOS — Bash или Zsh</summary>

```bash
export DISABLE_TELEMETRY=1
export DISABLE_ERROR_REPORTING=1
export DO_NOT_TRACK=1
export GH_TELEMETRY=false
export WRANGLER_SEND_METRICS=false
export NEXT_TELEMETRY_DISABLED=1
export ASTRO_TELEMETRY_DISABLED=1
export VERCEL_TELEMETRY_DISABLED=1
```

Для постоянной настройки добавь выбранные строки в `~/.bashrc` для интерактивного [Bash](https://man7.org/linux/man-pages/man1/bash.1.html) или в `~/.zshrc` для [Zsh](https://zsh.sourceforge.io/Doc/Release/Files.html). Если Bash запускается как оболочка входа, проверь, что его профиль загружает `~/.bashrc`. Затем открой новый терминал.

</details>

<details><summary>Windows — PowerShell</summary>

```powershell
$env:DISABLE_TELEMETRY = '1'
$env:DISABLE_ERROR_REPORTING = '1'
$env:DO_NOT_TRACK = '1'
$env:GH_TELEMETRY = 'false'
$env:WRANGLER_SEND_METRICS = 'false'
$env:NEXT_TELEMETRY_DISABLED = '1'
$env:ASTRO_TELEMETRY_DISABLED = '1'
$env:VERCEL_TELEMETRY_DISABLED = '1'
```

Для постоянной настройки открой «Изменение переменных среды текущего пользователя» и добавь выбранные пары из таблицы. В командной строке для этого есть [`setx`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/setx), например `setx DISABLE_TELEMETRY 1`. Он сохраняет значение для будущих процессов. Чтобы изменить и [текущий сеанс PowerShell](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables), выполни соответствующую строку из блока выше.

</details>

**Если программа запускается из IDE или CI**, задай переменные в настройках запуска или окружении задания. Для Claude Code можно поместить `DISABLE_TELEMETRY` и `DISABLE_ERROR_REPORTING` со значением `"1"` в объект `env` файла [`~/.claude/settings.json`](https://code.claude.com/docs/en/env-vars). Так они применятся и при запуске вне терминала.

## Как проверить результат

| Инструмент | Проверка | Как читать результат |
| --- | --- | --- |
| Bash / Zsh | `printenv DISABLE_TELEMETRY` | Значение `1` подтверждает, что переменная передаётся дочернему процессу |
| PowerShell | `$env:DISABLE_TELEMETRY` | Показывает значение в текущем сеансе |
| GitHub CLI | `gh help environment` | Справка установленной версии описывает приоритет переменных. Для просмотра событий без отправки у `GH_TELEMETRY` есть отдельное значение `log` |
| Wrangler | `wrangler telemetry status` | Показывает статус и причину. При полном наборе выше ожидается `Disabled (set by DO_NOT_TRACK)` |
| Next.js | `next telemetry status` | В каталоге проекта ожидается `Status: Disabled` |
| Astro | [`astro telemetry disable`](https://astro.build/telemetry/) | Сохраняет отказ для следующих запусков. В Astro 7.5.3 команды `telemetry status` нет |
| Vercel CLI | `vercel telemetry status` | Читает сохранённое значение из `config.json`. Даже при активном `VERCEL_TELEMETRY_DISABLED=1` может показать `Enabled` |

Для постоянного отказа в Vercel CLI сначала задай `VERCEL_TELEMETRY_DISABLED=1`, затем выполни `vercel telemetry disable`. Так [CLI пропустит последнее событие об отказе](https://vercel.com/docs/cli/telemetry). Теперь `vercel telemetry status` должен показать `Disabled`.

**Как отменить.** Удали выбранные строки из профиля или переменные из настроек пользователя и перезапусти терминал вместе с родительским приложением. В Claude Code для `DISABLE_TELEMETRY` и `DISABLE_ERROR_REPORTING` [любая непустая строка](https://code.claude.com/docs/en/env-vars), включая `0` и `false`, оставляет запрет в силе. Если ты также выполнил `vercel telemetry disable` или `astro telemetry disable`, для возврата к сбору статистики у этих CLI есть команда `telemetry enable`.

## Что проверено

27 декабря 2026 года в Linux проверена передача всех восьми значений дочернему процессу из Bash, Zsh 5.9 и PowerShell 7.7.1. В изолированных профилях проверены приоритеты GitHub CLI 2.108.0 и Wrangler 4.177.0, статусы Next.js 16.5.3 и Vercel CLI 69.10.0, а также признак отключения в модуле телеметрии Astro 7.5.3. Для Claude Code, Bun и постоянных переменных Windows использована документация разработчиков. Сетевой трафик не измерялся.

## 🔗 Ссылки

- [Исходная подборка «Не баг, а фича» от 9 декабря 2026 года](https://t.me/bugnotfeature/29685)
- [LiteLoaderCC — что меняется в settings.json и почему после удаления загрузчика остаются ограничения](../LiteLoaderCC%20%E2%80%94%20%D0%BF%D0%BB%D0%B0%D0%B3%D0%B8%D0%BD%D1%8B%20Claude%20Desktop%20%D0%B8%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B8%20%D0%BF%D1%80%D0%B8%D0%B2%D0%B0%D1%82%D0%BD%D0%BE%D1%81%D1%82%D0%B8%20Claude%20Code.md)
- [Claude Code — гайд](../../../AI/Agents/Claude/Claude%20Code%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4.md)
- [privacy-settings — настройки приватности приложений, сервисов и ОС](../../privacy-settings%20%28StellarSand%29%20%E2%80%94%20%D0%B3%D0%B0%D0%B9%D0%B4%20%D0%BF%D0%BE%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0%D0%BC%20%D0%BF%D1%80%D0%B8%D0%B2%D0%B0%D1%82%D0%BD%D0%BE%D1%81%D1%82%D0%B8%20%D0%B4%D0%BB%D1%8F%2060%2B%20%D0%BF%D1%80%D0%B8%D0%BB%D0%BE%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9%2C%20%D1%81%D0%B5%D1%80%D0%B2%D0%B8%D1%81%D0%BE%D0%B2%20%D0%B8%20%D0%9E%D0%A1.md)

#Security #Privacy #CLI #Claude_Code #Bash #PowerShell
