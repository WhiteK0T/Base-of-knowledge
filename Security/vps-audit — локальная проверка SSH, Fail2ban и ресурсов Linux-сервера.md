---
создал заметку: 2027-01-02T01:45:12
author: WhiteK0T
tags:
  - Security
  - Linux
  - SSH
  - Fail2ban
  - Bash
  - Hardening
Источник:
  - https://t.me/open_source_friend/5938
  - https://github.com/nuver-labs/vps-audit
  - https://github.com/nuver-labs/vps-audit/releases/tag/v0.2.0
  - https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh
  - https://man.openbsd.org/sshd
  - https://manpages.debian.org/trixie/fail2ban/jail.conf.5.en.html
  - https://manpages.debian.org/trixie/apt/apt-get.8.en.html
---

# vps-audit — локальная проверка SSH, Fail2ban и ресурсов Linux-сервера

После переноса SSH на другой порт Fail2ban может продолжать регистрировать блокировки, которые действуют только на старом порту. [vps-audit](https://github.com/nuver-labs/vps-audit) от Nuver Labs помогает заметить такое расхождение. Это Bash-скрипт для разовой проверки своего VPS на Debian или Ubuntu. Он читает конфигурацию и журналы, опрашивает системные утилиты и сохраняет текстовый отчёт.

Скрипт также проверяет настройки файрвола, обновления, службы, права и загрузку системы. Он не меняет конфигурацию, не ведёт непрерывный мониторинг и не проверяет доступность сервера из интернета. Метки `PASS`, `WARN` и `FAIL` показывают, как сработали отдельные проверки. Даже при нескольких `FAIL` процесс может завершиться с кодом `0`.

На **2 января 2027 года** проверена [версия 0.2.0](https://github.com/nuver-labs/vps-audit/releases/tag/v0.2.0) от 10 августа 2026 года, лицензия MIT. Ниже разобран [код этой версии](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh).

## Как проверить, что Fail2ban защищает нужный порт

Допустим, SSH слушает TCP-порт `2222`. В секции `[sshd]` у Fail2ban осталось `port = ssh`, а имя службы `ssh` в системе соответствует порту `22`. Если действие блокирует только порты из этого списка, подключение к `2222` останется доступным с заблокированного адреса.

В таком случае в одном отчёте можно увидеть сразу две оценки.

| Строка отчёта | Что произошло |
| --- | --- |
| `[PASS] Intrusion Prevention` | Скрипт обнаружил запущенный Fail2ban или CrowdSec на хосте либо в Docker. |
| `[FAIL] Fail2ban Port Alignment` | Первый порт из вывода `sshd -T` не входит в список портов, который скрипт прочитал для `[sshd]`. В примере это `2222` и `22`. |

[Проверка портов](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L315-L421) выполняется, только если на хосте доступны `fail2ban-client` и каталог `/etc/fail2ban/`. Для Fail2ban в контейнере эта строка может отсутствовать. Скрипт понимает списки вроде `ssh,2222`, диапазоны `2220:2229` и считает действие с `allports` в названии достаточным для любого порта. Если `sshd -T` не вернул порт, скрипт ищет его в конфигурации SSH.

**Дополнение. Как перепроверить результат**

1. Сверить фактические адреса и порты SSH в выводе [ss](https://man7.org/linux/man-pages/man8/ss.8.html) с эффективной конфигурацией [sshd](https://man.openbsd.org/sshd#T). Если портов несколько, проверить каждый.
2. Убедиться через [fail2ban-client](https://manpages.debian.org/trixie/fail2ban/fail2ban-client.1.en.html), что группа правил (jail) `sshd` активна. Сопоставить её [настройки](https://manpages.debian.org/trixie/fail2ban/jail.conf.5.en.html) с действием блокировки и правилами в работающем файрволе. Счётчик блокировок сам по себе не показывает, к каким портам они применяются.
3. Если действие использует список портов, указать в локальных настройках `[sshd]` все нужные порты. После применения изменений проверить правила ещё раз. При изменениях удалённого доступа держать действующий сеанс открытым до успешного входа во втором окне.

Для CrowdSec отдельно проверяют [компонент, применяющий решения о блокировке](https://docs.crowdsec.net/u/troubleshooting/remediation_components/). Статус службы в отчёте этого не показывает.

## Перед запуском

[Авторы ориентируются на Debian и Ubuntu](https://github.com/nuver-labs/vps-audit#requirements). Скрипт рассчитывает на Bash, systemd, APT, dpkg, curl, утилиты из procps и util-linux, а также `netstat` или `ss`. Для чтения закрытых журналов, конфигурации и правил файрвола нужны права root. На Arch с pacman, Gentoo с OpenRC и Portage, а также устройствах с Entware и opkg часть проверок даст неверный результат.

- **Внешний запрос.** Скрипт [обращается к api.ipify.org](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L108-L131), чтобы узнать внешний IP. При NAT это может быть общий адрес выхода. В коде 0.2.0 нет отправки отчёта на этот сервис, но сам запрос раскрывает IP. Если внешние обращения запрещены, пропустить запуск. Отдельного автономного режима нет.
- **Конфиденциальность.** В отчёт попадают имя хоста, внешний IP, версия ядра и порты. Файл `vps-audit-report-YYYYMMDD_HHMMSS.txt` создаётся [в текущем каталоге](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L46-L75). Ограничить доступ к нему и удалить сведения о сервере перед публикацией выдержек.
- **Нагрузка.** При [поиске SUID-файлов](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L570-L584) скрипт обходит дерево от `/` без ограничения одной файловой системой. При наличии больших сетевых томов или множестве файлов лучше выбрать время низкой нагрузки.

## Загрузка и запуск на Debian или Ubuntu

Ниже — команды Bash для запуска самого скрипта. В новом закрытом каталоге обычного пользователя скачать файл из [фиксированного коммита](https://github.com/nuver-labs/vps-audit/commit/57c323d46b48026740f0b35b9bad6cd6127c757b). Команда перезапишет одноимённый файл.

<details><summary>Скачать vps-audit.sh, проверить синтаксис Bash и вывести SHA-256</summary>

```bash
curl -fsSLo vps-audit.sh https://raw.githubusercontent.com/nuver-labs/vps-audit/57c323d46b48026740f0b35b9bad6cd6127c757b/vps-audit.sh &&
bash -n vps-audit.sh &&
sha256sum vps-audit.sh
```

</details>

Для этой копии получен SHA-256 `36484fdfee9855f1d9efb99a9e328552d74e3f498d07feee276a44b098bf6390`. Это контрольная сумма проверенного файла. Она не удостоверяет авторство. Перед запуском прочитать скрипт целиком, особенно обращения к сети и файловой системе. При расхождении суммы остановиться.

<details><summary>Запустить проверенную копию через sudo и сохранить отчёт в отдельном каталоге root</summary>

```bash
sudo bash -c '
  set -eu
  umask 077
  dir=$(mktemp -d /root/vps-audit.XXXXXXXX)
  cd "$dir"
  cat > vps-audit.sh
  echo "36484fdfee9855f1d9efb99a9e328552d74e3f498d07feee276a44b098bf6390  vps-audit.sh" | sha256sum -c -
  printf "Каталог отчёта — %s\n" "$dir"
  LC_ALL=C bash ./vps-audit.sh </dev/null
' < vps-audit.sh
```

</details>

Команда создаёт каталог с правами `0700` в `/root`, повторно сверяет сумму скопированного файла и выводит путь к каталогу отчёта. Благодаря `umask 077` новый отчёт доступен только владельцу (`0600`). Локаль `C` нужна для разбора англоязычного вывода системных утилит. В версии 0.2.0 даже аргумент `--help` не отменяет запуск проверок.

## Как читать остальные результаты

### SSH и сетевой доступ

[Параметры входа по SSH](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L177-L228) скрипт ищет по строкам в файлах. Он может пропустить условия `Match` и часть подключаемых настроек. Для конкретного пользователя и адреса стоит проверить эффективные параметры через `sshd -T` с параметрами подключения `-C`. Значение [PermitRootLogin prohibit-password](https://man.openbsd.org/sshd_config#PermitRootLogin) допускает вход root по ключу, а `PasswordAuthentication no` само по себе не исключает `keyboard-interactive`. Порт 22 получает `WARN`, а нестандартный порт от `net.ipv4.ip_unprivileged_port_start` и выше — `FAIL`. Это критерии автора. Менять порт только ради оценки не стоит.

**Порты.** [Счётчики Total и Public](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L475-L500) вычисляются из одного списка. Скрипт выбирает строки `LISTEN` из вывода `netstat` или `ss`, отбрасывает адреса и оставляет уникальные номера портов. В результате в `Public` попадает и `127.0.0.1:8080`, а обычные UDP-сокеты в состоянии `UNCONN` пропускаются. Установленные интернет-соединения здесь не подсчитываются. Сверить адреса привязки и процессы через `ss -lntup` или [lsof](../Linux/Commands/lsof.md), затем проверить правила хоста и провайдера для IPv4 и IPv6.

**Файрвол.** Скрипт [выбирает первую найденную утилиту](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L230-L259) в порядке UFW, firewalld, iptables, nft. Для [iptables](../Network/IPTables.md) хватает строки `Chain INPUT`, даже если цепочка пуста и политика по умолчанию — `ACCEPT`. У nftables достаточно упоминания таблицы. Проверить, какие правила действительно применяются к входящему трафику.

### Журналы, пакеты и ресурсы

| Проверка | Как понимать результат |
| --- | --- |
| [Failed Logins](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L423-L453) | Считаются строки `Failed password` во всём текущем `/var/log/auth.log`. Только при отсутствии файла и распознанной версии Debian выше 10 берётся журнал службы `ssh` за 24 часа. От 10 совпадений выдаётся `WARN`, от 50 — `FAIL`. Для сравнения двух серверов сначала выровнять интервал. |
| [System Updates](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L454-L464) | [Симуляция APT](https://manpages.debian.org/trixie/apt/apt-get.8.en.html) использует имеющиеся индексы и считает все пакеты, которые обновит `upgrade`. При ошибке или неожиданном формате вывода скрипт подставляет ноль. Проверить свежесть индексов и вывод [APT](../Linux/Package-Manager/APT.md) целиком. |
| [Unattended Upgrades](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L264-L269) | Упоминание пакета в выводе `dpkg -l` даёт `PASS`. Проверить [настройки автообновлений](https://documentation.ubuntu.com/server/how-to/software/automatic-updates/), таймеры и журнал последнего запуска. |
| [Running Services](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L465-L474) | Считаются строки `loaded active running`. От 20 служб выдаётся `WARN`, от 40 — `FAIL`. Состав служб стоит сравнивать с назначением сервера. |
| [Disk / Memory / CPU](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L508-L545) | Для всех трёх показателей пороги одинаковы — 50% и 80%. Проверяется только файловая система `/`, память считается по `free`, а для CPU берётся поле `us` из [top](https://man7.org/linux/man-pages/man1/top.1.html). При высокой загрузке ядра поле `us` может оставаться низким. |
| [Sudo Logging / Password Policy](https://github.com/nuver-labs/vps-audit/blob/v0.2.0/vps-audit.sh#L547-L568) | Скрипт ищет `Defaults…logfile` в основном `/etc/sudoers` и `minlen` от 12 в `/etc/security/pwquality.conf`. Проверить [журналирование sudo через syslog](https://man7.org/linux/man-pages/man5/sudoers.5.html), подключаемые файлы и фактическую конфигурацию PAM. |
| SUID Files | Скрипт исключает ряд системных путей и знакомых имён, затем выводит количество оставшихся файлов. Нулевое значение не гарантирует целостность исполняемых файлов. |

## Дополнение. Что показал тест версии 0.2.0

В пяти изолированных сценариях системные команды, журналы и ответ ipify заменялись тестовыми данными. Сам скрипт выполнялся без изменений и без доступа к сети.

- При работе SSH на `2222` и `port = ssh` скрипт показал `FAIL`. Для списка `ssh,2222`, диапазона `2220:2229` и действия с `allports` он выдал `PASS`, для отключённой группы `[sshd]` — `WARN`.
- При двух TCP-сокетах `127.0.0.1:8080` и `0.0.0.0:2222` и одном UDP-сокете `0.0.0.0:123` отчёт показал `Total: 2, Public: 2`. В этом же сценарии четыре строки `FAIL` сопровождались кодом завершения `0`.
- При ошибке `apt-get` с кодом `100` и пустым стандартным выводом проверка обновлений получила `PASS`.

При автоматизации важно отдельно отслеживать ошибки сбора данных и читать сами результаты проверок. По одному коду завершения нельзя решить, всё ли в порядке на сервере.

## Связанные заметки и источники

- [Fail2ban — настройка защиты SSH и диагностика блокировок](../Network/Fail2ban/Fail2ban%20%E2%80%94%20%D0%B7%D0%B0%D1%89%D0%B8%D1%82%D0%B0%20%D1%81%D0%B5%D1%80%D0%B2%D0%B8%D1%81%D0%BE%D0%B2%20%D0%BE%D1%82%20%D0%BF%D0%B5%D1%80%D0%B5%D0%B1%D0%BE%D1%80%D0%B0%20%28SSH%2C%20journald%2C%20%D1%84%D0%B0%D0%B9%D1%80%D0%B2%D0%BE%D0%BB%2C%20%D0%B4%D0%B8%D0%B0%D0%B3%D0%BD%D0%BE%D1%81%D1%82%D0%B8%D0%BA%D0%B0%29.md)
- [ssh-audit — алгоритмы и политика безопасности SSH](../Network/SSH/ssh-audit%20%28jtesta%29%20%E2%80%94%20%D0%B0%D1%83%D0%B4%D0%B8%D1%82%20%D0%B8%20%D1%85%D0%B0%D1%80%D0%B4%D0%BD%D0%B5%D0%BD%D0%B8%D0%BD%D0%B3%20SSH-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D0%B0%20%D0%B8%20%D0%BA%D0%BB%D0%B8%D0%B5%D0%BD%D1%82%D0%B0%20%28%D0%B0%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC%D1%8B%2C%20CVE%2C%20policy-%D1%81%D0%BA%D0%B0%D0%BD%2C%20%D0%B3%D0%B0%D0%B9%D0%B4%D1%8B%29.md)
- [Как защитить Linux-сервер — 10 шагов](../Education/Youtube/%D0%9F%D1%80%D0%BE%D1%81%D1%82%D0%BE%20Devops/%D0%9A%D0%B0%D0%BA%20%D0%B7%D0%B0%D1%89%D0%B8%D1%82%D0%B8%D1%82%D1%8C%20Linux-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%E2%80%94%2010%20%D1%88%D0%B0%D0%B3%D0%BE%D0%B2%20%28%D0%BA%D0%BE%D0%BD%D1%81%D0%BF%D0%B5%D0%BA%D1%82%3A%20SSH%20%D0%BF%D0%BE%20%D0%BA%D0%BB%D1%8E%D1%87%D0%B0%D0%BC%2C%20%D1%84%D0%B0%D0%B9%D1%80%D0%B2%D0%BE%D0%BB%2C%20fail2ban%2C%20%D0%BB%D0%BE%D0%B3%D0%B8%20%D0%B2%20Loki%2C%20%D0%B0%D0%BB%D0%B5%D1%80%D1%82%D1%8B%2C%20%D1%80%D0%B0%D0%B7%D0%B1%D0%BE%D1%80%20%D0%B2%D0%B7%D0%BB%D0%BE%D0%BC%D0%B0%29.md)
- [Linux-команды для ИБ — аудит и разбор инцидентов](Forensics/Linux-%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D1%8B%20%D0%B4%D0%BB%D1%8F%20%D0%98%D0%91%20%E2%80%94%20%D1%88%D0%BF%D0%B0%D1%80%D0%B3%D0%B0%D0%BB%D0%BA%D0%B0%20%28%D0%B0%D1%83%D0%B4%D0%B8%D1%82%2C%20%D1%80%D0%B0%D0%B7%D0%B1%D0%BE%D1%80%20%D0%B8%D0%BD%D1%86%D0%B8%D0%B4%D0%B5%D0%BD%D1%82%D0%BE%D0%B2%2C%20%D0%BF%D0%BE%D0%B8%D1%81%D0%BA%20%D0%BF%D0%B5%D1%80%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BD%D1%82%D0%BD%D0%BE%D1%81%D1%82%D0%B8%29.md)
- [Публикация в Telegram](https://t.me/open_source_friend/5938) · [Репозиторий Nuver Labs](https://github.com/nuver-labs/vps-audit) · [Изменения в 0.2.0](https://github.com/nuver-labs/vps-audit/releases/tag/v0.2.0)

#Security #Linux #SSH #Fail2ban #Bash #Hardening
