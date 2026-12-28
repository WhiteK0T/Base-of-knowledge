---
создал заметку: 2026-12-28T22:48:20
author: WhiteK0T
tags:
  - AI
  - MCP
  - Java
  - Python
  - JavaScript
  - Go
  - Rust
  - Bash
Источник:
  - https://modelcontextprotocol.io/docs/develop/build-server
  - https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio
  - https://modelcontextprotocol.io/specification/2026-07-28/server/discover
  - https://modelcontextprotocol.io/specification/2026-07-28/server/tools
  - https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching
  - https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle
---

# MCP — свой stdio-сервер на шести языках

Напишем локальный [MCP-сервер](MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20Model%20Context%20Protocol.md) со словарём терминов. У него один инструмент `lookup`. Клиент передаёт строку `term`, а сервер возвращает определение. Словарь читается при запуске из одного файла. Сетевой доступ, токены и модель для работы сервера не нужны.

**Самый короткий путь** — сохранить `book.json`, `server.py` и `modern.jsonl` в одном каталоге, затем выполнить строку для Python из блока запуска. Для сравнения можно заменить Python любой из пяти других реализаций. Запросы и данные общие.

## Контракт инструмента

Схема `inputSchema` требует ровно одно поле `term` с непустой строкой. Регистр имеет значение. Аргумент выбирает ключ в словаре, путь к файлу задаётся только при запуске. Инструмент не выполняет команды и не меняет данные.

<details><summary>book.json · словарь, описание инструмента и параметры двух версий MCP</summary>

```json
{
  "initialize": {
    "protocolVersion": "2025-11-25",
    "serverInfo": {"name": "glossary", "version": "1.0.0"},
    "capabilities": {"tools": {}}
  },
  "server/discover": {
    "ttlMs": 0, "cacheScope": "private",
    "supportedVersions": ["2026-07-28", "2025-11-25"],
    "capabilities": {"tools": {}}
  },
  "tools/list": {
    "ttlMs": 0, "cacheScope": "private",
    "tools": [{
      "name": "lookup",
      "description": "Получить определение термина MCP. Пример термина — stdio.",
      "inputSchema": {
        "type": "object",
        "properties": {"term": {"type": "string", "minLength": 1}},
        "required": ["term"],
        "additionalProperties": false
      },
      "annotations": {"readOnlyHint": true}
    }]
  },
  "terms": {
    "stdio": "Обмен сообщениями через стандартные потоки процесса.",
    "tool": "Функция, которую сервер предоставляет клиенту.",
    "ресурс": "Данные, доступные по URI."
  }
}
```

</details>

Для простоты секции названы по методам JSON-RPC. Сервер отдаёт только явно разрешённые секции. Обращение по произвольному имени метода могло бы открыть весь словарь через запрос с именем `terms`.

В ответах `server/discover` и `tools/list` указаны [параметры кэширования](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching). `ttlMs` равен нулю, поэтому клиент может сразу запросить данные заново. `cacheScope` равен `private`. При проверке версия Codex CLI 0.180.0 отклонила ответ без `ttlMs` ещё до получения инструментов, хотя Claude Code 2.1.358 прочитал такой каталог.

## Как устроен обработчик

1. Читаем по одной строке JSON из stdin. Уведомления без `id` пропускаем. У запроса `id` может быть числом 0 или строкой.
2. Если клиент начинает с `initialize`, отвечаем по редакции 2025-11-25. Для запросов 2026-07-28 проверяем метаданные каждый раз. Подробности есть в [разборе JSON-RPC](MCP%20%E2%80%94%20%D0%B0%D1%80%D1%85%D0%B8%D1%82%D0%B5%D0%BA%D1%82%D1%83%D1%80%D0%B0%20%D0%B8%20%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%20JSON-RPC.md).
3. Через `tools/list` публикуем схему. При `tools/call` сами проверяем имя и аргументы. Клиент может вызвать инструмент сразу, без предварительного просмотра каталога.
4. Возвращаем ровно одну строку JSON с тем же `id`. Для новой редакции добавляем `resultType` и сведения о сервере. Сразу отправляем ответ, иначе клиент будет ждать, пока заполнится буфер.

## Шесть реализаций

Выбери один вариант и сохрани исходник рядом с `book.json`. Команды рассчитаны на Bash в Linux. Для Java нужен JDK и [Gson 2.14.0](https://central.sonatype.com/artifact/com.google.code.gson/gson/2.14.0) в файле `gson-2.14.0.jar` рядом с исходником. Для Python, JavaScript и Go хватает стандартных библиотек. Rust использует Cargo и `serde_json`, Bash передаёт поток сообщений одному процессу `jq`.

<details><summary>Java · Glossary.java · диспетчер методов, разбор JSON через Gson и явный UTF-8</summary>

```java
import com.google.gson.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

public class Glossary {
    static final String NS = "io.modelcontextprotocol/";
    static final String MODERN = "2026-07-28";
    static final Gson JSON = new Gson();
    final JsonObject book;

    Glossary(Path file) throws IOException {
        book = JsonParser.parseString(Files.readString(file)).getAsJsonObject();
    }

    static String string(JsonElement e) {
        return e instanceof JsonPrimitive p && p.isString() ? p.getAsString() : "";
    }

    static JsonObject object(JsonElement e) {
        return e instanceof JsonObject o ? o : new JsonObject();
    }

    static JsonObject error(int code, String message) {
        return JSON.toJsonTree(Map.of("error", Map.of("code", code, "message", message)))
                   .getAsJsonObject();
    }

    JsonObject reply(JsonObject request, boolean legacy) {
        var method = string(request.get("method"));
        var params = object(request.get("params"));
        var meta = object(params.get("_meta"));
        if (!legacy) {
            var v = string(meta.get(NS + "protocolVersion"));
            if (v.isEmpty() || !(meta.get(NS + "clientCapabilities") instanceof JsonObject))
                return error(-32602, "Missing MCP metadata");
            if (!MODERN.equals(v)) {
                var out = error(-32022, "Unsupported version");
                var data = Map.of("supported", List.of(MODERN), "requested", v);
                out.getAsJsonObject("error").add("data", JSON.toJsonTree(data));
                return out;
            }
        }

        var result = new JsonObject();
        switch (method) {
            case "initialize", "server/discover", "tools/list" ->
                result = book.getAsJsonObject(method).deepCopy();
            case "ping" -> {}
            case "tools/call" -> {
                if (!"lookup".equals(string(params.get("name"))) ||
                    (params.has("arguments") && !params.get("arguments").isJsonObject()))
                    return error(-32602, "Expected lookup and arguments");
                var args = object(params.get("arguments"));
                var term = string(args.get("term"));
                var terms = book.getAsJsonObject("terms");
                boolean valid = args.size() == 1 && !term.isEmpty();
                boolean found = valid && terms.has(term);
                String text = !valid ? "Нужна строка term" :
                    found ? string(terms.get(term)) : "Нет в словаре";
                result.add("content", JSON.toJsonTree(List.of(Map.of("type", "text", "text", text))));
                result.addProperty("isError", !found);
            }
            default -> { return error(-32601, "Unknown method"); }
        }
        if (!legacy) {
            result.addProperty("resultType", "complete");
            var info = book.getAsJsonObject("initialize").get("serverInfo");
            result.add("_meta", JSON.toJsonTree(Map.of(NS + "serverInfo", info)));
        }
        var out = new JsonObject();
        out.add("result", result);
        return out;
    }

    public static void main(String[] args) throws IOException {
        var server = new Glossary(Path.of(args[0]));
        var in = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        var out = new PrintWriter(System.out, true, StandardCharsets.UTF_8);
        boolean legacy = false;
        for (String line; (line = in.readLine()) != null;) {
            var q = JsonParser.parseString(line).getAsJsonObject();
            if (!q.has("id")) continue;
            legacy |= "initialize".equals(string(q.get("method")));
            var response = server.reply(q, legacy);
            response.addProperty("jsonrpc", "2.0");
            response.add("id", q.get("id"));
            out.println(JSON.toJson(response));
        }
    }
}
```

</details>

<details><summary>Python · server.py · стандартный модуль json</summary>

```python
import json
import sys

with open(sys.argv[1], encoding="utf-8") as f:
    book = json.load(f)
ns = "io.modelcontextprotocol/"
modern = book["server/discover"]["supportedVersions"][0]

def reply(q, legacy):
    method = q["method"]
    p = q.get("params", {})
    meta = p.get("_meta", {})
    version = meta.get(ns + "protocolVersion")
    if method == "initialize":
        return {"result": book["initialize"]}
    if not legacy:
        if not version or not isinstance(version, str) or not isinstance(meta.get(ns + "clientCapabilities"), dict):
            return {"error": {"code": -32602, "message": "Missing MCP metadata"}}
        if version != modern:
            return {"error": {"code": -32022, "message": "Unsupported version",
                              "data": {"supported": [modern], "requested": version}}}
    if method in ("server/discover", "tools/list"):
        result = book[method].copy()
    elif method == "ping":
        result = {}
    elif method == "tools/call":
        args = p.get("arguments", {})
        if p.get("name") != "lookup" or not isinstance(args, dict):
            return {"error": {"code": -32602, "message": "Expected lookup and arguments"}}
        term = args.get("term")
        valid = len(args) == 1 and isinstance(term, str) and term != ""
        text = book["terms"].get(term, "Нет в словаре") if valid else "Нужна строка term"
        result = {"content": [{"type": "text", "text": text}],
                  "isError": not valid or term not in book["terms"]}
    else:
        return {"error": {"code": -32601, "message": "Unknown method"}}
    if not legacy:
        result.update(resultType="complete", _meta={ns + "serverInfo": book["initialize"]["serverInfo"]})
    return {"result": result}

legacy = False
for line in sys.stdin:
    q = json.loads(line)
    if "id" not in q:
        continue
    legacy = legacy or q["method"] == "initialize"
    out = {"jsonrpc": "2.0", "id": q["id"], **reply(q, legacy)}
    print(json.dumps(out, ensure_ascii=False), flush=True)
```

</details>

<details><summary>JavaScript · server.mjs · Node.js и readline</summary>

```javascript
import { readFileSync } from "node:fs";
import { createInterface } from "node:readline";

const book = JSON.parse(readFileSync(process.argv[2], "utf8"));
const ns = "io.modelcontextprotocol/";
const modern = book["server/discover"].supportedVersions[0];
const object = x => x !== null && typeof x === "object" && !Array.isArray(x);
const fail = (code, message, data) => ({ error: { code, message, data } });

function reply({method, params: p = {}}, legacy) {
  if (method === "initialize") return {result: book.initialize};
  const meta = p._meta ?? {};
  const v = meta[ns + "protocolVersion"];
  if (!legacy) {
    if (typeof v !== "string" || !v || !object(meta[ns + "clientCapabilities"]))
      return fail(-32602, "Missing MCP metadata");
    if (v !== modern)
      return fail(-32022, "Unsupported version", {supported: [modern], requested: v});
  }
  let result = {};
  if (method === "tools/list" || method === "server/discover") {
    result = {...book[method]};
  } else if (method === "tools/call") {
    const a = Object.hasOwn(p, "arguments") ? p.arguments : {};
    if (p.name !== "lookup" || !object(a))
      return fail(-32602, "Expected lookup and arguments");
    const ok = Object.keys(a).length === 1 && typeof a.term === "string" && a.term !== "";
    const found = ok && Object.hasOwn(book.terms, a.term);
    const text = found ? book.terms[a.term] : ok ? "Нет в словаре" : "Нужна строка term";
    result = {content: [{type: "text", text}], isError: !found};
  } else if (method !== "ping") return fail(-32601, "Unknown method");
  if (!legacy) {
    result.resultType = "complete";
    result._meta = {[ns + "serverInfo"]: book.initialize.serverInfo};
  }
  return {result};
}

let legacy = false;
for await (const line of createInterface({input: process.stdin})) {
  const q = JSON.parse(line);
  if (!Object.hasOwn(q, "id")) continue;
  legacy ||= q.method === "initialize";
  console.log(JSON.stringify({jsonrpc: "2.0", id: q.id, ...reply(q, legacy)}));
}
```

</details>

<details><summary>Go · server.go · encoding/json и построчное чтение</summary>

```go
package main

import (
	"bufio"
	"bytes"
	"encoding/json"
	"os"
)

type Obj = map[string]any

const ns = "io.modelcontextprotocol/"
const modern = "2026-07-28"

func obj(x any) Obj { v, _ := x.(Obj); return v }
func fail(code int, msg string) Obj {
	return Obj{"error": Obj{"code": code, "message": msg}}
}
func reply(q, book Obj, legacy bool) Obj {
	m, _ := q["method"].(string)
	p := obj(q["params"])
	if !legacy {
		meta := obj(p["_meta"])
		v, _ := meta[ns+"protocolVersion"].(string)
		if v == "" || obj(meta[ns+"clientCapabilities"]) == nil {
			return fail(-32602, "Missing MCP metadata")
		}
		if v != modern {
			out := fail(-32022, "Unsupported version")
			obj(out["error"])["data"] = Obj{"supported": []string{modern}, "requested": v}
			return out
		}
	}
	r := Obj{}
	switch m {
	case "initialize", "server/discover", "tools/list":
		for k, v := range obj(book[m]) {
			r[k] = v
		}
	case "ping":
	case "tools/call":
		raw, given := p["arguments"]
		a := obj(raw)
		if p["name"] != "lookup" || (given && a == nil) {
			return fail(-32602, "Expected lookup and arguments")
		}
		term, _ := a["term"].(string)
		text, found := obj(book["terms"])[term]
		if term == "" || len(a) != 1 {
			text, found = "Нужна строка term", false
		} else if !found {
			text = "Нет в словаре"
		}
		r["content"] = []Obj{{"type": "text", "text": text}}
		r["isError"] = !found
	default:
		return fail(-32601, "Unknown method")
	}
	if !legacy {
		r["resultType"] = "complete"
		r["_meta"] = Obj{ns + "serverInfo": obj(book["initialize"])["serverInfo"]}
	}
	return Obj{"result": r}
}
func main() {
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		panic(err)
	}
	var book Obj
	if err = json.Unmarshal(data, &book); err != nil {
		panic(err)
	}
	in := bufio.NewScanner(os.Stdin)
	in.Buffer(make([]byte, 4096), 1<<20)
	out := json.NewEncoder(os.Stdout)
	legacy := false
	for in.Scan() {
		var q Obj
		dec := json.NewDecoder(bytes.NewReader(in.Bytes()))
		dec.UseNumber()
		if err := dec.Decode(&q); err != nil {
			panic(err)
		}
		if _, ok := q["id"]; !ok {
			continue
		}
		legacy = legacy || q["method"] == "initialize"
		r := reply(q, book, legacy)
		r["id"], r["jsonrpc"] = q["id"], "2.0"
		if err := out.Encode(r); err != nil {
			panic(err)
		}
	}
	if err := in.Err(); err != nil {
		panic(err)
	}
}
```

</details>

<details><summary>Rust · Cargo.toml и server.rs · положи оба файла в один каталог</summary>

```toml
[package]
name = "glossary"
version = "1.0.0"
edition = "2021"

[[bin]]
name = "glossary"
path = "server.rs"

[dependencies]
serde_json = "=1.0.157"
```

```rust
use serde_json::{json, Value};
use std::io::{self, BufRead, Write};

fn reply(q: &Value, book: &Value, legacy: bool) -> Value {
    let fail = |code: i32, msg: &str| json!({"error":{"code":code, "message":msg}});
    let p = &q["params"];
    if !legacy {
        let meta = &p["_meta"];
        let v = meta["io.modelcontextprotocol/protocolVersion"].as_str().unwrap_or("");
        if v.is_empty() || !meta["io.modelcontextprotocol/clientCapabilities"].is_object() {
            return fail(-32602, "Missing MCP metadata");
        }
        if v != "2026-07-28" {
            return json!({"error":{"code":-32022, "message":"Unsupported version",
                "data":{"supported":["2026-07-28"],"requested":v}}});
        }
    }
    let method = q["method"].as_str().unwrap_or("");
    let mut r = match method {
        "initialize" | "server/discover" | "tools/list" => book[method].clone(),
        "ping" => json!({}),
        "tools/call" => {
            let a = &p["arguments"];
            if p["name"] != "lookup" || (p.get("arguments").is_some() && !a.is_object()) {
                return fail(-32602, "Expected lookup and arguments");
            }
            let term = a["term"].as_str().unwrap_or("");
            let valid = !term.is_empty() && a.as_object().is_some_and(|o| o.len() == 1);
            let (text, error) = if !valid {
                ("Нужна строка term", true)
            } else if let Some(s) = book["terms"][term].as_str() {
                (s, false)
            } else {
                ("Нет в словаре", true)
            };
            json!({"content":[{"type":"text","text":text}],"isError":error})
        }
        _ => return fail(-32601, "Unknown method"),
    };
    if !legacy {
        r["resultType"] = json!("complete");
        r["_meta"] = json!({"io.modelcontextprotocol/serverInfo":book["initialize"]["serverInfo"]});
    }
    json!({"result":r})
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let file = std::env::args().nth(1).ok_or("missing book.json")?;
    let book: Value = serde_json::from_slice(&std::fs::read(file)?)?;
    let mut legacy = false;
    let mut out = io::stdout().lock();
    for line in io::stdin().lock().lines() {
        let q: Value = serde_json::from_str(&line?)?;
        if q.get("id").is_none() { continue; }
        legacy |= q["method"] == "initialize";
        let mut r = reply(&q, &book, legacy);
        r["jsonrpc"] = json!("2.0");
        r["id"] = q["id"].clone();
        writeln!(out, "{r}")?;
        out.flush()?;
    }
    Ok(())
}
```

</details>

<details><summary>Bash · server.sh · нужен jq с поддержкой --unbuffered</summary>

```bash
#!/usr/bin/env bash
set -eu
exec jq -nc --unbuffered --slurpfile book "$1" '
  def fail($code; $msg): {error:{code:$code,message:$msg}};
  def reply($q; $b; $legacy):
    $q.method as $m | ($q.params // {}) as $p |
    $p._meta["io.modelcontextprotocol/protocolVersion"] as $v |
    $p._meta["io.modelcontextprotocol/clientCapabilities"] as $caps |
    if ($legacy|not) and (($v|type)!="string" or $v=="" or ($caps|type)!="object") then
      fail(-32602; "Missing MCP metadata")
    elif ($legacy|not) and $v!="2026-07-28" then
      fail(-32022; "Unsupported version") |
      .error.data = {supported:["2026-07-28"],requested:$v}
    elif $m=="initialize" or $m=="server/discover" or $m=="tools/list" then
      {result:$b[$m]}
    elif $m=="ping" then {result:{}}
    elif $m=="tools/call" then
      $p.arguments as $a |
      if $p.name!="lookup" or (($p|has("arguments")) and ($a|type)!="object") then
        fail(-32602; "Expected lookup and arguments")
      else
        (if ($a|length)!=1 or ($a.term|type)!="string" or $a.term=="" then
           ["Нужна строка term",true]
         elif ($b.terms|has($a.term)) then [$b.terms[$a.term],false]
         else ["Нет в словаре",true] end) as [$text,$err] |
        {result:{content:[{type:"text",text:$text}],isError:$err}}
      end
    else fail(-32601; "Unknown method") end |
    if has("result") and ($legacy|not) then
      .result.resultType="complete" |
      .result._meta={"io.modelcontextprotocol/serverInfo":$b.initialize.serverInfo}
    else . end;
  foreach (inputs | select(has("id"))) as $q
    (false; . or ($q.method=="initialize");
     {jsonrpc:"2.0",id:$q.id} + reply($q; $book[0]; .))
'
```

</details>

## Запуск без агента

Сохрани запросы как JSON Lines. Каждое сообщение должно занимать одну физическую строку. Файл `modern.jsonl` содержит три запроса. В `legacy.jsonl` есть ещё уведомление о готовности клиента, ответа на него не будет.

<details><summary>modern.jsonl · версия 2026-07-28, запрос возможностей, каталог и вызов</summary>

```jsonl
{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"check","version":"1.0"}}}}
{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"check","version":"1.0"}}}}
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"lookup","arguments":{"term":"stdio"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"check","version":"1.0"}}}}
```

</details>

<details><summary>legacy.jsonl · версия 2025-11-25, инициализация, каталог и вызов</summary>

```jsonl
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","clientInfo":{"name":"check","version":"1.0"},"capabilities":{}}}
{"jsonrpc":"2.0","method":"notifications/initialized"}
{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"lookup","arguments":{"term":"stdio"}}}
```

</details>

<details><summary>Сборка · для Java, Go или Rust выполни строку соответствующего компилятора</summary>

```bash
set -eu
javac -cp gson-2.14.0.jar Glossary.java
go build -o glossary-go server.go
cargo build
```

</details>

<details><summary>Запуск · выбери строку для своего языка. Замени modern.jsonl на legacy.jsonl для сравнения</summary>

```bash
set -eu
java -cp .:gson-2.14.0.jar Glossary book.json < modern.jsonl
python3 server.py book.json < modern.jsonl
node server.mjs book.json < modern.jsonl
./glossary-go book.json < modern.jsonl
target/debug/glossary book.json < modern.jsonl
bash server.sh book.json < modern.jsonl
python3 server.py book.json < legacy.jsonl
```

</details>

**Ожидаемый результат одного запуска** — три строки с идентификаторами 1, 2 и 3. В первой объявлена возможность `tools`, во второй есть описание `lookup`, в третьей `isError` равен `false`, а в `content[0].text` находится «Обмен сообщениями через стандартные потоки процесса». Для старой версии первым придёт ответ на `initialize`.

При [подключении к Claude Code или Codex CLI](MCP%20%E2%80%94%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0%20Claude%20Code%20%D0%B8%20Codex%20CLI.md) убери перенаправление из файла. Клиент сам запустит процесс и будет писать запросы в stdin. Укажи абсолютные пути к файлам, включая оба элемента classpath у Java. Рабочий каталог дочернего процесса может отличаться от каталога, где ты регистрировал сервер.

## Что изменить для эксперимента

| Изменение в запросе | Ожидаемое поведение |
| --- | --- |
| Передай `ресурс` вместо `stdio` | Вернётся определение на русском, без потери кириллицы |
| Передай неизвестное слово | Результат с `isError: true` и текстом «Нет в словаре» |
| Передай число вместо строки или добавь второй аргумент | Результат с `isError: true` и подсказкой о формате |
| Замени название инструмента `lookup` на `search` | Ошибка JSON-RPC `-32602` |
| Укажи неизвестный метод вместо `tools/call` | Ошибка JSON-RPC `-32601` |
| Оставь в `modern.jsonl` только последнюю строку | Вызов с ID 3 сработает без предварительного согласования |
| Укажи неизвестную версию в метаданных нового запроса | Ошибка `-32022` со списком поддерживаемых версий для прямого вызова |

Для проверки использовались JDK 25, Python 3.14, Node.js 26, Go 1.27, Rust 1.99 и jq 1.8. На каждую реализацию пришлось 14 запросов нового формата и 12 старого. Сравнивались разобранные ответы, включая идентификаторы, ошибки и текст. Дополнительно проверен прямой вызов в новом процессе. Все шесть вариантов подключились к Claude Code 2.1.358, а Codex CLI 0.180.0 получил каталог с инструментом `lookup` у каждого из них.

## Границы примера

Это учебный сервер для локальной работы с корректными сообщениями JSON-RPC. Выбирай один режим обмена на процесс. Для наглядности реализованы только словарь, каталог инструментов, базовое согласование версии и `ping`. Нет полной проверки входных сообщений, контроля порядка старого рукопожатия, обработки отмены и защиты от чрезмерно больших запросов. Повреждённая строка JSON может завершить процесс.

Для сервиса с реальными данными возьми [SDK с поддержкой нужной редакции протокола](https://modelcontextprotocol.io/docs/develop/build-server), вынеси проверку прав в обработчик и добавь ограничения времени и размера ответа. Затем проверь контракт через [MCP Inspector в CI](../../VCS/Trackers/Jira/07%20%E2%80%94%20CI-CD%20%D0%B4%D0%BB%D1%8F%20%D0%BF%D1%80%D0%BE%D0%B5%D0%BA%D1%82%D0%BE%D0%B2%20%D0%BF%D1%80%D0%BE%20Claude%20%E2%80%94%20%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D1%8B%2C%20%D0%BF%D0%BB%D0%B0%D0%B3%D0%B8%D0%BD%D1%8B%2C%20MCP-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20%28validate%2C%20eval%2C%20%D1%80%D0%B5%D0%BB%D0%B8%D0%B7%D1%8B%29.md) и клиент, с которым будет работать пользователь.

## 🔗 Ссылки

- [Тот же словарь на Spring AI MCP](Spring%20AI%20MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BD%D0%B0%20Java%20%D0%B8%20Spring%20Boot.md) · [Вариант на Python FastMCP](Python%20FastMCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%B8%20%D1%82%D0%B5%D1%81%D1%82%D1%8B%20%D1%87%D0%B5%D1%80%D0%B5%D0%B7%20Client.md)
- [Стандартные потоки](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio) · [Обнаружение возможностей](https://modelcontextprotocol.io/specification/2026-07-28/server/discover) · [Схемы и ошибки инструментов](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Обзор MCP](MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20Model%20Context%20Protocol.md) · [Доступ к инструментам через mcpfs](../Agents/Tooling/mcpfs%20%28OpenAI%29%20%E2%80%94%20MCP-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20%D0%BA%D0%B0%D0%BA%20%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F%20%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%20Linux%20%28FUSE%2C%20virtio-fs%29.md)

#AI #MCP #Java #Python #JavaScript #Go #Rust #Bash
