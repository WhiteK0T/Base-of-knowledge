#!/usr/bin/env python3
"""Генератор постера-шпаргалки Hermes Agent (2560x1440) для заметки
AI/Agents/Hermes/Hermes Agent — шпаргалка команд.md.

Оформление — как у постеров claude-code-poster и codex-cli-poster:
цветные шапки блоков, светлые подложки, клавиши «кнопками».
Содержимое (BLOCKS) правится вручную по заметке-шпаргалке.

Запуск:  python3 Tools/hermes-poster/poster.py            # собрать PNG в Cache/
         python3 Tools/hermes-poster/poster.py --size 19 # кегль меньше, если не влезает
Нужно:   Firefox или Chromium (headless-скриншот); Pillow — по желанию (сжатие и проверка высоты).
Шрифты Inter и JetBrains Mono скачиваются один раз в ~/.cache/bok-poster-fonts/.
"""
import argparse, html, io, os, shutil, subprocess, sys, tempfile, urllib.request, zipfile
from datetime import date
from pathlib import Path

# Палитра снята с оригинала (медианы пикселей шапок и подложек)
C = {
    "blue":    ("#035f98", "#eaf5f8"),
    "purple":  ("#61449e", "#f3f2f9"),
    "teal":    ("#03767b", "#e1f3f4"),
    "amber":   ("#a06402", "#f2eddd"),
    "red":     ("#b53b37", "#f9efee"),
    "magenta": ("#8b4286", "#faeffb"),
    "orange":  ("#b45005", "#f4eee3"),
    "green":   ("#03723d", "#e6f4ec"),
    "slate":   ("#3e4b57", "#f4f8fc"),
}

def K(*keys):
    return ("keys", keys)

NEW = "new"
PREVIEW = "preview"

BLOCKS = [
 ("ГОРЯЧИЕ КЛАВИШИ", "⌨️", "blue", [
  ("Управление сессией", [
   (K("Enter"), "отправить сообщение"),
   (K("Alt", "Enter"), "/ Ctrl J / ⇧Enter — новая строка"),
   (K("Ctrl", "C"), "стереть черновик; пусто — прервать"),
   (K("Ctrl", "C"), "дважды за 2 с — выход"),
   (K("Ctrl", "D"), "выйти (на пустой строке)"),
   (K("Ctrl", "Z"), "приостановить (Unix); назад — fg"),
   (K("Esc", "Esc"), "к прошлому промпту (= /rewind)"),
   (K("Ctrl", "S"), "спрятать / вернуть черновик"),
  ]),
  ("Пока агент работает", [
   (K("Ctrl", "T"), "/ F6 — монитор агентов и процессов"),
   (K("Ctrl", "R"), "/ F7 — док в одну строку и назад"),
   (K("Tab"), "подсказка; в modern — в очередь"),
   (K("Ctrl", "B"), "запись голоса (voice mode)"),
  ]),
  ("Ввод", [
   (K("!"), "shell-команда без модели"),
   (K("/"), "слэш-команда или скилл"),
   (K("\\"), "+ Enter — перенести строку"),
   (K("Ctrl", "G"), "промпт в $EDITOR (Ctrl X Ctrl E)"),
   (K("Ctrl", "V"), "вставка текста или картинки"),
   (K("Ctrl", "P"), "палитра команд (/palette)"),
  ]),
  ("Только в TUI (hermes --tui)", [
   (K("Ctrl", "P"), "развернуть свёрнутую вставку"),
   (K("Ctrl", "X"), "переключатель живых сессий"),
   (K("Ctrl", "N"), "новая сессия · Ctrl D — закрыть"),
  ]),
 ]),
 ("СЛЭШ-КОМАНДЫ: СЕССИЯ", "📋", "purple", [
  ("Диалог", [
   ("/new [имя]", "новая сессия (/reset)"),
   ("/resume [id|имя]", "вернуться к сессии"),
   ("/title <имя>", "назвать сессию"),
   ("/history", "история сообщений"),
   ("/undo", "убрать последний обмен"),
   ("/retry", "повторить последнее сообщение"),
   ("/compress [here [N]]", "сжать контекст"),
   ("/save <json|md|html>", "экспорт [redact]"),
   ("/rewind [N | fork N]", "вернуться к промпту"),
   ("/branch [имя]", "ответвить сессию (/fork)"),
   ("/clear", "очистить экран, новая сессия"),
  ]),
  ("Пока идёт работа", [
   ("/stop", "прервать ход и фон"),
   ("/steer <текст>", "правка после инструмента"),
   ("/queue <промпт>", "в очередь; list · rm · edit"),
   ("/busy queue|steer", "ввод при работе агента"),
   ("/btw <вопрос>", "вопрос, не прерывая диалог"),
   ("/bg <промпт>", "фоновая сессия"),
   ("/agents", "агенты и задачи (/tasks)"),
  ]),
 ]),
 ("АВТОНОМНАЯ РАБОТА", "🧭", "teal", [
  ("Цель и циклы", [
   ("/goal <цель>", "работать до «готово»"),
   ("/goal status", "pause · resume · clear"),
   ("/loop 5m <промпт>", "повторять в этой сессии"),
   ("  --times N", "лимит запусков"),
   ("  --forever", "без лимита запусков"),
   ("  --later", "первый запуск — позже"),
   ("  --until <условие>", "стоп по условию"),
   ("/review", "субагент-ревьюер для этой работы"),
   ("/moa <промпт>", "Mixture of Agents, один раз"),
  ]),
  ("По расписанию", [
   ("/cron", "list · add · edit · pause · resume"),
   ("/suggestions", "предложенные автоматизации"),
   ("/blueprint", "автоматизация по шаблону"),
   ("/kanban <действие>", "доска задач агентов"),
  ]),
 ]),
 ("СКИЛЛЫ И ИНСТРУМЕНТЫ", "🧩", "amber", [
  ("Скиллы", [
   ("/skills", "поиск · установка · ревью записей"),
   ("/learn <из чего>", "свой скилл из источника"),
   ("/<имя-скилла>", "вызвать установленный скилл"),
   ("/bundles", "наборы скиллов на одну команду"),
   ("/reload skills", "пересканировать скиллы"),
   ("/curator status|run|pin", "чистка скиллов"),
  ]),
  ("Память и обучение", [
   ("/memory pending", "approve · reject · approval"),
   ("/refine [фокус]", "самообучение сейчас"),
   ("/journey", "таймлайн навыков и памяти"),
  ]),
  ("Инструменты", [
   ("/tools", "list · disable · enable"),
   ("/toolsets", "наборы инструментов"),
   ("/mcp", "пикер MCP-серверов"),
   ("/reload mcp", "переподключить MCP"),
   ("/reload", "перечитать .env без рестарта"),
   ("/init", "AGENTS.md по репозиторию [заметки]"),
  ]),
 ]),
 ("ОДОБРЕНИЯ И ОТКАТ", "🛡️", "red", [
  ("approvals.mode", [
   ("smart", "умолчание: риск оценивает модель"),
   ("manual", "спрашивать всегда"),
   ("off", "без вопросов (= --yolo)"),
   ("hardline-блоклист", "действует даже в YOLO"),
   ("approvals.deny", "свои запреты, glob-шаблоны"),
  ]),
  ("Без человека", [
   ("/approvals <режим>", "сменить режим на ходу"),
   ("/yolo", "переключить автосогласие"),
   ("/pause [причина | off]", "аварийный стоп"),
   ("cron_mode: deny", "опасное в cron — блок"),
  ]),
  ("Откат", [
   ("/rollback [N]", "чекпоинты файлов"),
   ("/rollback diff <N>", "предпросмотр различий"),
   ("/diff [staged|all|…]", "что изменено в git"),
   ("--checkpoints", "включить (по умолч. выкл.)"),
  ]),
 ]),
 ("МОДЕЛЬ И КОНТЕКСТ", "🧠", "magenta", [
  ("Модель и вывод", [
   ("/model [модель]", "сменить модель"),
   ("/model … --global", "сохранить в config.yaml"),
   ("/model provider:model", "другой провайдер"),
   ("/reasoning <уровень>", "none … ultra"),
   ("/reasoning show · hide", "показывать ли рассуждения"),
   ("/statusbar", "статус-бар вкл/выкл (/sb)"),
   ("/fast fast|auto|cold", "Fast Mode провайдера"),
   ("/verbose [off|new|all]", "детализация хода"),
   ("/verbose focus on|off", "режим фокуса"),
   ("/personality <имя>", "личность; none — снять"),
   ("/skin", "тема интерфейса"),
  ]),
  ("Контекст и расход", [
   ("/context [all]", "чем занято окно (/ctx)"),
   ("/status", "модель, сессия, токены + recap"),
   ("/usage", "токены, стоимость, лимиты"),
   ("/insights", "статистика за 30 дней"),
   ("/copy [N]", "ответ — в буфер обмена"),
   ("/paste · /image", "прикрепить картинку"),
  ]),
 ]),
 ("ФАЙЛЫ И ШЛЮЗ", "📁", "green", [
  ("Файлы Hermes", [
   ("~/.hermes/config.yaml", "настройки"),
   ("~/.hermes/.env", "ключи и токены"),
   ("~/.hermes/SOUL.md", "личность агента"),
   ("~/.hermes/memories/", "MEMORY.md · USER.md"),
   ("~/.hermes/skills/<имя>/", "скиллы (SKILL.md)"),
   ("~/.hermes/state.db", "сессии (SQLite)"),
   ("AGENTS.md · .hermes.md", "инструкции проекта"),
   ("CLAUDE.md · .cursorrules", "тоже читаются"),
  ]),
  ("Шлюз (мессенджеры)", [
   ("hermes gateway setup", "мастер платформ"),
   ("hermes gateway install", "фоновая служба"),
   ("hermes gateway restart", "мягкий перезапуск"),
   ("hermes send", "сообщение в чат из скрипта"),
   ("/handoff <платформа>", "сессию в чат"),
   ("/platforms list", "статус адаптеров"),
  ]),
 ]),
 ("CLI И ФЛАГИ", "💻", "slate", [
  ("Команды", [
   ("hermes", "интерактивно (классический CLI)"),
   ("hermes --tui", "современный TUI"),
   ('hermes chat -q "…"', "один вопрос"),
   ('hermes -z "…"', "только ответ, для скриптов"),
   ("hermes -c", "продолжить последнюю сессию"),
   ("hermes -r <id|имя>", "возобновить сессию"),
   ("hermes model", "провайдеры, ключи, OAuth"),
   ("hermes setup", "мастер настройки"),
   ("hermes doctor", "диагностика; --fix — чинить"),
   ("hermes sessions", "список и поиск сессий"),
   ("hermes update", "обновить; --check — проверить"),
  ]),
  ("Запуск", [
   ("--model · --provider", "модель · провайдер"),
   ("--reasoning", "усилие модели"),
   ("--toolsets", "наборы инструментов"),
   ("--skills (-s) <список>", "скиллы на старт"),
   ("--in <каталог>", "рабочий каталог сессии"),
   ("-w · --worktree", "изолированный git-worktree"),
   ("--profile (-p) <имя>", "другой агент"),
  ]),
  ("Права и изоляция", [
   ("--yolo", "без вопросов об опасном"),
   ("--checkpoints", "снапшоты перед правками"),
   ("--ignore-rules", "без AGENTS.md и SOUL.md"),
   ("--ignore-user-config", "без config.yaml"),
   ("--safe-mode", "без настроек; нужен --model"),
  ]),
  ("Автоматизация", [
   ("--query-file <файл|->", "промпт из файла"),
   ("--format stream-json", "события JSONL"),
   ("--quiet (-Q)", "без оформления"),
   ("--oneshot", "ответить и выйти"),
   ("--max-turns <N>", "лимит итераций за ход"),
   ("--usage-file <файл>", "отчёт о расходе"),
   ("--base-url · --api-key", "свой OpenAI-API"),
  ]),
 ]),
 ("СТАТУС-БАР", "📊", "orange", [
  ("Значки в строке состояния", [
   ("⏱ 12s/3m 45s", "время хода / время сессии"),
   ("🗜️ N", "число автосжатий контекста"),
   ("▶ N", "фоновые задачи /bg в работе"),
   ("⛓ N", "активные субагенты"),
   ("⚠ YOLO", "автосогласие включено"),
   ("📌 N", "спрятанные черновики"),
   ("◉ focus", "режим фокуса (меньше вывода)"),
   ("cmp N", "то же, что 🗜️ N, в TUI"),
   ("⏲ 32s", "таймер после завершения хода"),
   ("● REC", "идёт запись голоса"),
  ]),
 ]),
]

COLUMNS = [[0, 8], [1, 4], [5, 2], [6, 3], [7]]


def keycaps(keys):
    out = []
    for k in keys:
        out.append(f'<span class="kbd">{html.escape(k)}</span>')
    return "".join(out)


def row(r):
    badge = r[2] if len(r) > 2 else None
    left, desc = r[0], r[1]
    if isinstance(left, tuple) and left[0] == "keys":
        l = f'<span class="keys">{keycaps(left[1])}</span>'
    else:
        l = f'<code>{html.escape(left)}</code>'
    b = ""
    if badge == NEW:
        b = ' <span class="badge new">NEW</span>'
    elif badge == PREVIEW:
        b = ' <span class="badge preview">PREVIEW</span>'
    return f'<div class="row">{l}<span class="desc">{html.escape(desc)}{b}</span></div>'


def block(i):
    title, icon, col, sections = BLOCKS[i]
    hdr, body = C[col]
    parts = [f'<section class="card" style="--hdr:{hdr};--body:{body}">',
             f'<h2><span class="ico">{icon}</span>{html.escape(title)}</h2><div class="inner">']
    for sub, rows in sections:
        parts.append(f'<h3>{html.escape(sub)}</h3>')
        parts += [row(r) for r in rows]
    parts.append('</div></section>')
    return "\n".join(parts)



HERE = Path(__file__).resolve().parent
VAULT = HERE.parent.parent
DEFAULT_OUT = VAULT / "Cache" / "Hermes" / "hermes-cheatsheet-2560x1440.png"
FONT_DIR = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "bok-poster-fonts"
JBM_URL = "https://github.com/JetBrains/JetBrainsMono/raw/master/fonts/ttf/{}.ttf"
INTER_ZIP = "https://github.com/rsms/inter/releases/download/v4.1/Inter-4.1.zip"
INTER_FILES = ["Inter-Regular", "Inter-SemiBold", "Inter-Bold", "Inter-ExtraBold", "Inter-BoldItalic"]
JBM_FILES = ["JetBrainsMono-Regular", "JetBrainsMono-Bold"]
W, H = 2560, 1440


def ensure_fonts():
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    for name in JBM_FILES:
        p = FONT_DIR / f"{name}.ttf"
        if not p.exists():
            print(f"скачиваю {name}…")
            urllib.request.urlretrieve(JBM_URL.format(name), p)
    if not all((FONT_DIR / f"{n}.ttf").exists() for n in INTER_FILES):
        print("скачиваю Inter…")
        data = urllib.request.urlopen(INTER_ZIP).read()
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for n in z.namelist():
                base = n.rsplit("/", 1)[-1]
                if n.startswith("extras/ttf/") and base[:-4] in INTER_FILES:
                    (FONT_DIR / base).write_bytes(z.read(n))


def build_html(BASE, stamp):
    FONT = FONT_DIR.as_uri()
    css = f"""
    @font-face {{ font-family: Inter; src: url({FONT}/Inter-Regular.ttf); font-weight: 400; }}
    @font-face {{ font-family: Inter; src: url({FONT}/Inter-SemiBold.ttf); font-weight: 600; }}
    @font-face {{ font-family: Inter; src: url({FONT}/Inter-Bold.ttf); font-weight: 700; }}
    @font-face {{ font-family: Inter; src: url({FONT}/Inter-ExtraBold.ttf); font-weight: 800; }}
    @font-face {{ font-family: Inter; src: url({FONT}/Inter-BoldItalic.ttf); font-weight: 700; font-style: italic; }}
    @font-face {{ font-family: JBM; src: url({FONT}/JetBrainsMono-Bold.ttf); font-weight: 700; }}
    @font-face {{ font-family: JBM; src: url({FONT}/JetBrainsMono-Regular.ttf); font-weight: 400; }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{ width: 2560px; height: 1440px; background: #fffffd; overflow: hidden; }}
    body {{ font-family: Inter, sans-serif; font-size: {BASE}px; color: #5b6168; padding: 22px 22px 0; }}
    .grid {{ display: flex; gap: 18px; align-items: flex-start; }}
    .col {{ flex: 1 1 0; display: flex; flex-direction: column; gap: 16px; min-width: 0; }}
    .card {{ background: var(--body); border: 1.5px solid color-mix(in srgb, var(--hdr) 28%, transparent); border-radius: 9px; overflow: hidden; }}
    .card h2 {{ background: var(--hdr); color: #fff; font-weight: 800; font-size: {BASE*1.25:.1f}px; letter-spacing: .04em; padding: 9px 14px 8px; display: flex; align-items: center; gap: 9px; }}
    .card h2 .ico {{ font-family: 'Noto Color Emoji'; font-size: {BASE*1.05:.1f}px; filter: saturate(.55); }}
    .inner {{ padding: 6px 14px 11px; }}
    h3 {{ font-style: italic; font-weight: 700; color: #2b2f33; font-size: {BASE*1.0:.1f}px; margin: 7px 0 5px; padding-bottom: 3px; border-bottom: 1px solid rgba(60,70,80,.18); }}
    .row {{ display: grid; grid-template-columns: auto 1fr; align-items: baseline; column-gap: 8px; line-height: 1.32; margin: 2.5px 0; }}
    code {{ font-family: JBM, monospace; font-weight: 700; color: #22272b; white-space: pre; font-size: {BASE*0.97:.1f}px; flex: none; }}
    .desc {{ color: #5f656c; flex: 1 1 auto; min-width: 0; text-align: left; }}
    .keys {{ display: inline-flex; gap: 4px; flex: none; }}
    .kbd {{ font-family: JBM, monospace; font-weight: 700; font-size: {BASE*0.82:.1f}px; color: #4a5059; background: #eef0f3; border: 1px solid #c3c8cf; border-bottom-width: 2px; border-radius: 4px; padding: 0 6px; min-width: 22px; text-align: center; line-height: 1.45; }}
    .badge {{ white-space: nowrap; font-family: Inter, sans-serif; font-weight: 800; font-size: {BASE*0.66:.1f}px; letter-spacing: .05em; border-radius: 4px; padding: 1px 6px; vertical-align: 1px; margin-left: 3px; }}
    .badge.new {{ background: #d9363e; color: #fff; }}
    .badge.preview {{ background: #e8f2fc; color: #2b6cb0; border: 1px solid #6aa3d8; }}
    .foot {{ position: absolute; right: 26px; bottom: 10px; font-size: {BASE*0.8:.1f}px; color: #9aa0a6; }}
    """

    cols_html = "".join('<div class="col">' + "".join(block(i) for i in col) + '</div>' for col in COLUMNS)
    return (f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>Hermes Agent — шпаргалка</title><style>{css}</style></head>
<body><div class="grid">{cols_html}</div>
<div class="foot">Hermes Agent — шпаргалка · по документации из репозитория NousResearch/hermes-agent (коммит 5654c0e, v1.0.2) на {stamp}</div></body></html>""")


def screenshot(html_path, png_path):
    ff = shutil.which("firefox")
    if ff:
        with tempfile.TemporaryDirectory() as prof:
            subprocess.run([ff, "--headless", "--no-remote", "--profile", prof, f"--window-size={W},{H}",
                            "--screenshot", str(png_path), html_path.as_uri()],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        return
    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable"):
        ch = shutil.which(name)
        if ch:
            subprocess.run([ch, "--headless", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H}",
                            f"--screenshot={png_path}", html_path.as_uri()],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
            return
    sys.exit("Нужен Firefox или Chromium для скриншота")


def check_and_compress(png_path):
    try:
        from PIL import Image
    except ImportError:
        print("Pillow не найден: проверка высоты и сжатие пропущены")
        return
    im = Image.open(png_path).convert("RGB")
    colw = (W - 44 - 4 * 18) / 5
    bottoms = []
    for c in range(5):
        x0 = int(22 + c * (colw + 18))
        xs = range(x0 + 10, int(x0 + colw - 10), 6)
        last = 0
        for y in range(H - 40):
            if any(sum(im.getpixel((x, y))) < 700 for x in xs):
                last = y
        bottoms.append(last)
    print("низ колонок, px:", bottoms)
    if max(bottoms) >= H - 45:
        print("⚠ колонка упирается в низ — уменьшите --size или перераспределите COLUMNS")
    im.save(png_path, optimize=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--size", type=float, default=20, help="базовый кегль, px (по умолчанию 20)")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT, help="куда положить PNG")
    ap.add_argument("--date", default=date.today().strftime("%d.%m.%Y"), help="дата сверки с документацией")
    ap.add_argument("--html", type=Path, help="сохранить и промежуточный HTML")
    a = ap.parse_args()
    ensure_fonts()
    page = build_html(a.size, a.date)
    with tempfile.TemporaryDirectory() as tmp:
        hp = Path(a.html) if a.html else Path(tmp) / "poster.html"
        hp.write_text(page, encoding="utf-8")
        a.out.parent.mkdir(parents=True, exist_ok=True)
        screenshot(hp.resolve(), a.out.resolve())
    if not a.out.exists():
        sys.exit("скриншот не получился")
    check_and_compress(a.out)
    print("готово:", a.out)


if __name__ == "__main__":
    main()
