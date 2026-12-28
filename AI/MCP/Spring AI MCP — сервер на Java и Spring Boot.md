---
создал заметку: 2026-12-28T23:19:41
author: WhiteK0T
tags:
  - AI
  - MCP
  - Java
  - Spring_Boot
  - Spring_AI
Источник:
  - https://docs.spring.io/spring-ai/reference/getting-started.html
  - https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html
  - https://docs.spring.io/spring-ai/reference/api/mcp/mcp-annotations-server.html
  - https://docs.spring.io/spring-ai/reference/mcp/server/modern.html
---

# Spring AI MCP — сервер на Java и Spring Boot

Если логика уже есть в Spring-сервисе, можно открыть агенту несколько методов через [MCP](MCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20Model%20Context%20Protocol.md). Spring AI находит аннотации в компонентах, строит схему аргументов и обслуживает JSON-RPC. Для сервера с обычной Java-логикой ключ LLM не нужен.

Возьмём `lookup` из [практикума по stdio](MCP%20%E2%80%94%20%D1%81%D0%B2%D0%BE%D0%B9%20stdio-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BD%D0%B0%20%D1%88%D0%B5%D1%81%D1%82%D0%B8%20%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0%D1%85.md). Словарь хранится в памяти, сервер запускается как дочерний процесс клиента. Сетевой порт и база данных не нужны.

## Версии и зависимости

В примере используются **Spring AI 2.1.1**, **Spring Boot 4.2.1**, Maven и Java 21. [Ветка Spring AI 2.1.x](https://docs.spring.io/spring-ai/reference/getting-started.html) рассчитана на Boot 4.2.x и Java 17+. В этом проекте компилятор нацелен на Java 21, поэтому для сборки понадобится JDK 21 или новее. Проверено на JDK 25 и Maven 3.9.16.

Создай три файла в пустом каталоге. Версия единственного стартера Spring AI задана прямо в зависимости. Если добавишь другие модули Spring AI, их версии удобно согласовать через `spring-ai-bom`.

<details><summary>pom.xml · стартер MCP и сборка исполняемого JAR</summary>

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <parent>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-parent</artifactId>
    <version>4.2.1</version>
    <relativePath/>
  </parent>
  <groupId>demo</groupId>
  <artifactId>glossary</artifactId>
  <version>1.0.0</version>
  <properties>
    <java.version>21</java.version>
  </properties>
  <dependencies>
    <dependency>
      <groupId>org.springframework.ai</groupId>
      <artifactId>spring-ai-starter-mcp-server</artifactId>
      <version>2.1.1</version>
    </dependency>
  </dependencies>
  <build>
    <plugins>
      <plugin>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-maven-plugin</artifactId>
      </plugin>
    </plugins>
  </build>
</project>
```

</details>

<details><summary>src/main/java/demo/Glossary.java · приложение и инструмент lookup</summary>

```java
package demo;

import java.util.Map;
import org.springframework.ai.mcp.annotation.McpTool;
import org.springframework.ai.mcp.annotation.McpToolParam;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.stereotype.Component;

@SpringBootApplication
public class Glossary {
    public static void main(String[] args) {
        SpringApplication.run(Glossary.class, args);
    }
}

@Component
class DictionaryTools {
    private static final Map<String, String> TERMS = Map.of(
        "stdio", "Обмен сообщениями через стандартные потоки процесса.",
        "tool", "Функция, которую сервер предоставляет клиенту.",
        "ресурс", "Данные, доступные по URI."
    );

    @McpTool(name = "lookup", description = "Найти определение термина MCP",
            annotations = @McpTool.McpAnnotations(
                    readOnlyHint = true, destructiveHint = false,
                    idempotentHint = true, openWorldHint = false))
    public String lookup(
            @McpToolParam(description = "Термин, например stdio", required = true)
            String term) {
        if (term == null || term.isBlank()) {
            throw new IllegalArgumentException("Нужен непустой термин");
        }
        if (!TERMS.containsKey(term)) {
            throw new IllegalArgumentException("Нет в словаре");
        }
        return TERMS.get(term);
    }
}
```

</details>

<details><summary>src/main/resources/application.properties · stdio и протокол 2026-07-28</summary>

```properties
spring.main.banner-mode=off
logging.level.root=OFF
spring.ai.mcp.server.name=glossary
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.stdio=true
spring.ai.mcp.server.protocol=MODERN
spring.ai.mcp.server.type=SYNC
```

</details>

`@McpTool` задаёт публичное имя и описание операции. `@McpToolParam` делает `term` обязательным. В `tools/list` клиент увидит строковое поле `term` в `inputSchema.required`. Аннотация `readOnlyHint` сообщает клиенту о характере операции. Безопасность обеспечивают сам обработчик и его права на источник данных.

Важно сохранить имена параметров Java. Здесь это обеспечивает сборка со Spring Boot Parent. В собственном проекте проверь флаг компилятора `-parameters` и посмотри фактические имена аргументов в `tools/list`.

## Запуск и проверка

1. В корне проекта выполни `mvn package`. Дождись появления `target/glossary-1.0.0.jar`.
2. Для ручного запуска используй `java -jar target/glossary-1.0.0.jar`. Тишина в терминале ожидаема. Процесс ждёт строку JSON в stdin. Перед следующим шагом заверши его.
3. Для автоматической проверки сохрани блок ниже как `check.sh` рядом с `pom.xml` и запусти `bash check.sh`. Нужны Bash с `coproc` и jq. Скрипт запускает свою копию сервера, передаёт один запрос и сверяет ответ.

<details><summary>check.sh · вызов tools/call без модели и проверка ответа</summary>

```bash
#!/usr/bin/env bash
set -eu
coproc SERVER { exec java -jar target/glossary-1.0.0.jar; }
pid=$SERVER_PID
trap 'kill "$pid" 2>/dev/null || true' EXIT

request=$(jq -nc '{
  jsonrpc: "2.0", id: 3, method: "tools/call",
  params: {
    name: "lookup", arguments: {term: "stdio"},
    _meta: {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": {name: "check", version: "1.0"}
    }
  }
}')
printf '%s\n' "$request" >&"${SERVER[1]}"
IFS= read -r -t 30 reply <&"${SERVER[0]}"
jq -er 'select(.id == 3 and .result.resultType == "complete"
    and .result.isError != true) | .result.content[0].text
    | select(. == "Обмен сообщениями через стандартные потоки процесса.")' <<<"$reply"
```

</details>

Ожидаемый вывод — «Обмен сообщениями через стандартные потоки процесса». Здесь клиент знает имя и схему инструмента, поэтому сразу вызывает `tools/call`. Это допустимо в [редакции 2026-07-28](MCP%20%E2%80%94%20%D0%B0%D1%80%D1%85%D0%B8%D1%82%D0%B5%D0%BA%D1%82%D1%83%D1%80%D0%B0%20%D0%B8%20%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%20JSON-RPC.md).

Для [Claude Code или Codex CLI](MCP%20%E2%80%94%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0%20Claude%20Code%20%D0%B8%20Codex%20CLI.md) укажи команду `java` и два аргумента — `-jar` и абсолютный путь к JAR. Запуск через Maven может добавить в stdout сообщения сборки и испортить поток JSON-RPC.

## Результаты проверки

| Что передали | Что вернул сервер |
| --- | --- |
| `server/discover` | В `supportedVersions` указана `2026-07-28` |
| `tools/list` | Один инструмент `lookup`, обязательная строка `term` |
| `stdio` или `ресурс` | Определение в `content[0].text`, `isError` равен `false` |
| Неизвестный термин или строка пробелов | Обработчик сообщил об ошибке, `isError` равен `true` |
| Пустой объект аргументов | Валидация схемы сообщила об отсутствии `term` |

В этой сборке текст исключения обработчика дублировался в ответе. При автоматической проверке ориентируйся на `isError` и причину ошибки. Исключения внешних сервисов лучше преобразовывать в короткие сообщения без SQL, токенов и внутренних адресов.

## Что изменить в реальном приложении

- **Если клиент начинает с initialize.** Проверь совместимость редакций. В приведённом профиле `MODERN` сервер объявил только 2026-07-28. Для старого клиента подбери режим по [таблице стартеров](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).
- **Если нужна диагностика.** В учебном профиле отключены баннер и корневой логгер. В рабочем приложении направь журналы в stderr или файл, оставив stdout для протокола.
- **Если доступ нужен по сети.** У Spring AI есть отдельные стартеры WebMVC и WebFlux. До публикации HTTP-адреса настрой аутентификацию и проверку доступа к данным в каждом инструменте. Отдельно ограничь число записей в ответе и время запроса к хранилищу.

Здесь показан Java API Spring AI. Bash используется для проверки. Реализации протокола на Python, JavaScript, Go, Rust и Bash есть в [общем практикуме](MCP%20%E2%80%94%20%D1%81%D0%B2%D0%BE%D0%B9%20stdio-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%BD%D0%B0%20%D1%88%D0%B5%D1%81%D1%82%D0%B8%20%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0%D1%85.md).

## 🔗 Ссылки

- [Тот же инструмент на Python FastMCP](Python%20FastMCP%20%E2%80%94%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%B8%20%D1%82%D0%B5%D1%81%D1%82%D1%8B%20%D1%87%D0%B5%D1%80%D0%B5%D0%B7%20Client.md)
- [Аннотации MCP-сервера](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-annotations-server.html) · [Режим MODERN](https://docs.spring.io/spring-ai/reference/mcp/server/modern.html)
- [Настройка клиентов](MCP%20%E2%80%94%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0%20Claude%20Code%20%D0%B8%20Codex%20CLI.md) · [Проверка через MCP Inspector в CI](../../VCS/Trackers/Jira/07%20%E2%80%94%20CI-CD%20%D0%B4%D0%BB%D1%8F%20%D0%BF%D1%80%D0%BE%D0%B5%D0%BA%D1%82%D0%BE%D0%B2%20%D0%BF%D1%80%D0%BE%20Claude%20%E2%80%94%20%D1%81%D0%BA%D0%B8%D0%BB%D0%BB%D1%8B%2C%20%D0%BF%D0%BB%D0%B0%D0%B3%D0%B8%D0%BD%D1%8B%2C%20MCP-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%20%28validate%2C%20eval%2C%20%D1%80%D0%B5%D0%BB%D0%B8%D0%B7%D1%8B%29.md)

#AI #MCP #Java #Spring_Boot #Spring_AI
