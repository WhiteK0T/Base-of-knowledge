---
создал заметку: 2026-12-28T23:20:25
author: WhiteK0T
tags:
  - AI
  - MCP
  - Python
  - FastMCP
Источник:
  - https://pypi.org/project/fastmcp/4.2.11/
  - https://gofastmcp.com/docs/getting-started/quickstart
  - https://gofastmcp.com/clients/client
  - https://gofastmcp.com/clients/tools
---

# Python FastMCP — сервер и тесты через Client

[FastMCP](https://gofastmcp.com/docs/getting-started/quickstart) превращает функции Python в инструменты [MCP](MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20Model%20Context%20Protocol.md). Декоратор регистрирует функцию, аннотации типов задают схему аргументов, строка документации объясняет назначение инструмента. Клиент из того же пакета позволяет проверить контракт без модели.

Повторим задачу из [примера на Spring AI](Spring%20AI%20MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BD%D0%B0%20Java%20%D0%B8%20Spring%20Boot.md). Инструмент `lookup` получает термин и возвращает определение из локального словаря. Так удобно сравнить, что именно берёт на себя каждый фреймворк.

## Какой пакет установить

Пример проверен с самостоятельным пакетом [fastmcp 4.2.11](https://pypi.org/project/fastmcp/4.2.11/) на Python 3.14. Пакету нужен Python 3.11 или новее. Встречающийся в других руководствах импорт из `mcp.server.fastmcp` относится к пакету `mcp`. У этого примера иные зависимости и API клиента.

1. В пустом каталоге создай окружение командой `python3 -m venv .venv`. В Debian и Ubuntu модуль окружений может потребовать пакет `python3-venv`.
2. Установи фиксированную версию через `.venv/bin/python -m pip install fastmcp==4.2.11`. В Windows путь к интерпретатору в окружении — `.venv\Scripts\python.exe`.
3. Сохрани рядом два файла ниже. Не называй свой модуль `fastmcp.py`, иначе Python может импортировать его вместо библиотеки.

## Сервер

<details><summary>glossary.py · один инструмент и обработка ошибок</summary>

```python
from fastmcp import FastMCP
from fastmcp.exceptions import ToolError

mcp = FastMCP("glossary")
TERMS = {
    "stdio": "Обмен сообщениями через стандартные потоки процесса.",
    "tool": "Функция, которую сервер предоставляет клиенту.",
    "ресурс": "Данные, доступные по URI.",
}


@mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
def lookup(term: str) -> str:
    """Найти определение термина MCP, например stdio."""
    if not term.strip():
        raise ToolError("Нужен непустой термин")
    if term not in TERMS:
        raise ToolError("Нет в словаре")
    return TERMS[term]


if __name__ == "__main__":
    mcp.run(transport="stdio", show_banner=False)
```

</details>

- **Контракт.** В `tools/list` появится инструмент `lookup` с обязательной строкой `term`. Поиск чувствителен к регистру. Пробелы внутри ключа не удаляются.
- **Ошибки.** Обязательное поле проверяет библиотека. Для пустой строки или неизвестного термина обработчик поднимает `ToolError` с понятным сообщением. Не включай в него секреты или трассировку внутреннего сервиса.
- **Запуск.** Условие `if __name__ == "__main__"` позволяет тесту импортировать объект `mcp` без запуска бесконечного чтения stdin. При обычном запуске `mcp.run` обслуживает стандартные потоки. Логи направляй в stderr.

## Два теста одним клиентом

<details><summary>check.py · каталог, схема, результат и три ошибочных запроса</summary>

```python
import asyncio
from pathlib import Path
from fastmcp import Client
from glossary import mcp


async def check(target):
    async with Client(target) as client:
        tools = await client.list_tools()
        assert [t.name for t in tools] == ["lookup"]
        assert "term" in tools[0].input_schema["required"]
        ok = await client.call_tool("lookup", {"term": "stdio"})
        assert ok.data == "Обмен сообщениями через стандартные потоки процесса."
        print(ok.data)
        for args in ({"term": " "}, {"term": "unknown"}, {}):
            error = await client.call_tool("lookup", args, raise_on_error=False)
            assert error.is_error, args


async def main():
    await check(mcp)
    await check(Path(__file__).with_name("glossary.py"))


asyncio.run(main())
```

</details>

Из каталога с файлами выполни `.venv/bin/python check.py`. Клиент сам запустит сервер для второй проверки. Не используй оптимизацию `-O`, она отключает `assert`.

| Вариант | Что проверяет | Что остаётся за пределами теста |
| --- | --- | --- |
| `Client(mcp)` | Регистрацию функции, схему аргументов, сериализацию и обработку ошибок в одном процессе | Путь к файлу, запуск интерпретатора и обмен через системные потоки |
| Клиент с путём к `glossary.py` | Запуск дочернего процесса, обнаружение инструмента и реальный обмен stdio | Настройки конкретного агента, HTTP и авторизацию |

Успешный прогон печатает «Обмен сообщениями через стандартные потоки процесса.» дважды и завершается с кодом 0. Сообщения в stderr о неверных аргументах ожидаемы. Сценарий специально передаёт пробел, неизвестное слово и пустой объект.

По умолчанию клиент может выбросить исключение при ошибке инструмента. В отрицательных тестах `raise_on_error=False` позволяет проверить `is_error`. Для успешного вызова `data` содержит строку Python, а `content` даёт доступ к блокам результата MCP. В Python API этой версии используй `input_schema`, в сообщении JSON-RPC поле называется `inputSchema`.

## Подключение к агенту

В [конфигурации stdio](MCP%20%E2%80%94%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0%20Claude%20Code%20%D0%B8%20Codex%20CLI.md) укажи абсолютный путь к интерпретатору внутри `.venv` как команду, а абсолютный путь к `glossary.py` как единственный аргумент. Проверь `/mcp` и вызови `lookup` для слова `ресурс`. Ожидается «Данные, доступные по URI.».

Если тест в памяти проходит, а агент не видит инструмент, проверь следующее.

1. Совпадает ли интерпретатор агента с тем, в который установлена библиотека.
2. Запускается ли файл из другого рабочего каталога. Для чтения данных рядом со скриптом вычисляй путь относительно `__file__`.
3. Не печатает ли импортируемый модуль приветствие в stdout. Оно нарушит разбор JSON-RPC.
4. Как клиент начинает обмен. При отдельных запусках этого примера прошли запросы `server/discover` для 2026-07-28 и `initialize` для 2025-11-25. По одному номеру версии пакета нельзя судить о поддержке режима у другого клиента.

Код использует Python API FastMCP. Соответствующие реализации общего примера на Java, JavaScript, Go, Rust и Bash собраны в [практикуме по stdio](MCP%20%E2%80%94%20%D1%81%D0%B2%D0%BE%D0%B9%20stdio-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BD%D0%B0%20%D1%88%D0%B5%D1%81%D1%82%D0%B8%20%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0%D1%85.md).

## 🔗 Ссылки

- [Клиент FastMCP](https://gofastmcp.com/clients/client) · [Список инструментов, вызовы и ошибки](https://gofastmcp.com/clients/tools)
- [Архитектура и версии MCP](MCP%20%E2%80%94%20%D0%B0%D1%80%D1%85%D0%B8%D1%82%D0%B5%D0%BA%D1%82%D1%83%D1%80%D0%B0%20%D0%B8%20%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%20JSON-RPC.md) · [Java и Spring Boot](Spring%20AI%20MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BD%D0%B0%20Java%20%D0%B8%20Spring%20Boot.md)

#AI #MCP #Python #FastMCP
