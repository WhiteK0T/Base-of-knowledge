---
создал заметку: 2026-12-05T05:53:55
author: WhiteK0T
tags:
  - CVE
  - PHP
  - Security
Источник:
  - https://t.me/bugnotfeature/29194
  - https://www.bleepingcomputer.com/news/security/php-security-updates-fix-18-flaws-including-critical-rce-bugs/
  - https://www.php.net/ChangeLog-8.php
  - https://www.php.net/archive/2026.php#2026-10-21-5
---

# PHP — обновления безопасности 19 ноября 2026 и связанные уязвимости PHP2Shell

В [публикации Telegram](https://t.me/bugnotfeature/29194) выделены семь проблем; [BleepingComputer](https://www.bleepingcomputer.com/news/security/php-security-updates-fix-18-flaws-including-critical-rce-bugs/) называет семь идентификаторов и описывает выпуск из **18 CVE**. Это разные срезы: семь упомянутых в статье идентификаторов не образуют семь оценок 9.2. Сверка [официального changelog](https://www.php.net/ChangeLog-8.php#8.5.13) даёт **18 уникальных CVE** для ноябрьской серии; в разных ветках состав отличается. Две октябрьские PHP2Shell вынесены ниже отдельно, поскольку они упомянуты в связанной публикации и бюллетене.

| Upstream PHP | Ноябрьский выпуск | CVE в его changelog |
| :--- | :--- | ---: |
| 8.5 | [`8.5.13`](https://www.php.net/ChangeLog-8.php#8.5.13) | 18 |
| 8.4 | [`8.4.28`](https://www.php.net/ChangeLog-8.php#8.4.28) | 14 |
| 8.3 | [`8.3.37`](https://www.php.net/ChangeLog-8.php#8.3.37) | 13 |
| 8.2 | [`8.2.36`](https://www.php.net/ChangeLog-8.php#8.2.36) | 12 |

**Приоритет для администратора:** сверить версию веб-runtime, настройки PHP-FPM/FastCGI и границы доверия, затем обновить все активные экземпляры. Временная мера для одного пути (например, отключение повторного использования backend-соединений) не закрывает остальные уязвимости. Для PHP 8.1 и старше проверяй бэкпорт конкретного поставщика или переходи на поддерживаемую ветку; не ориентируйся только на базовый номер версии.

## 19 ноября 2026 — критические оценки CNA

- [CVE-2026-129289 — PHP-FPM — рассинхронизация FastCGI при повторном использовании соединений](CVE-2026-129289%20%E2%80%94%20PHP-FPM%20%E2%80%94%20%D1%80%D0%B0%D1%81%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%20FastCGI%20%D0%BF%D1%80%D0%B8%20%D0%BF%D0%BE%D0%B2%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%BC%20%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B8%20%D1%81%D0%BE%D0%B5%D0%B4%D0%B8%D0%BD%D0%B5%D0%BD%D0%B8%D0%B9.md)
- [CVE-2026-129474 — PHP Zend — use-after-free в backtrace магических методов](CVE-2026-129474%20%E2%80%94%20PHP%20Zend%20%E2%80%94%20use-after-free%20%D0%B2%20backtrace%20%D0%BC%D0%B0%D0%B3%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D1%85%20%D0%BC%D0%B5%D1%82%D0%BE%D0%B4%D0%BE%D0%B2.md)
- [CVE-2026-129496 — PHP date — use-after-free кеша часового пояса](CVE-2026-129496%20%E2%80%94%20PHP%20date%20%E2%80%94%20use-after-free%20%D0%BA%D0%B5%D1%88%D0%B0%20%D1%87%D0%B0%D1%81%D0%BE%D0%B2%D0%BE%D0%B3%D0%BE%20%D0%BF%D0%BE%D1%8F%D1%81%D0%B0.md)
- [CVE-2026-126714 — PHP sessions — неполная перезапись файловой сессии](CVE-2026-126714%20%E2%80%94%20PHP%20sessions%20%E2%80%94%20%D0%BD%D0%B5%D0%BF%D0%BE%D0%BB%D0%BD%D0%B0%D1%8F%20%D0%BF%D0%B5%D1%80%D0%B5%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C%20%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%BE%D0%B9%20%D1%81%D0%B5%D1%81%D1%81%D0%B8%D0%B8.md)
- [CVE-2026-115560 — PHP sessions — несовместимые сериализаторы одного хранилища](CVE-2026-115560%20%E2%80%94%20PHP%20sessions%20%E2%80%94%20%D0%BD%D0%B5%D1%81%D0%BE%D0%B2%D0%BC%D0%B5%D1%81%D1%82%D0%B8%D0%BC%D1%8B%D0%B5%20%D1%81%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%82%D0%BE%D1%80%D1%8B%20%D0%BE%D0%B4%D0%BD%D0%BE%D0%B3%D0%BE%20%D1%85%D1%80%D0%B0%D0%BD%D0%B8%D0%BB%D0%B8%D1%89%D0%B0.md)
- [CVE-2026-129182 — PHP Zend — устаревший backtrace после завершения запроса](CVE-2026-129182%20%E2%80%94%20PHP%20Zend%20%E2%80%94%20%D1%83%D1%81%D1%82%D0%B0%D1%80%D0%B5%D0%B2%D1%88%D0%B8%D0%B9%20backtrace%20%D0%BF%D0%BE%D1%81%D0%BB%D0%B5%20%D0%B7%D0%B0%D0%B2%D0%B5%D1%80%D1%88%D0%B5%D0%BD%D0%B8%D1%8F%20%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81%D0%B0.md)
- [CVE-2026-129481 — PHP sessions — use-after-free после прерванной очистки](CVE-2026-129481%20%E2%80%94%20PHP%20sessions%20%E2%80%94%20use-after-free%20%D0%BF%D0%BE%D1%81%D0%BB%D0%B5%20%D0%BF%D1%80%D0%B5%D1%80%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9%20%D0%BE%D1%87%D0%B8%D1%81%D1%82%D0%BA%D0%B8.md)

## 19 ноября 2026 — остальные исправления

- [CVE-2026-129291 — PHP-FPM epoll — use-after-free и локальное повышение привилегий](CVE-2026-129291%20%E2%80%94%20PHP-FPM%20epoll%20%E2%80%94%20use-after-free%20%D0%B8%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5%20%D0%BF%D0%BE%D0%B2%D1%8B%D1%88%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%BF%D1%80%D0%B8%D0%B2%D0%B8%D0%BB%D0%B5%D0%B3%D0%B8%D0%B9.md)
- [CVE-2026-128090 — PHP Phar — обход проверки подписи OpenSSL](CVE-2026-128090%20%E2%80%94%20PHP%20Phar%20%E2%80%94%20%D0%BE%D0%B1%D1%85%D0%BE%D0%B4%20%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B8%20%D0%BF%D0%BE%D0%B4%D0%BF%D0%B8%D1%81%D0%B8%20OpenSSL.md)
- [CVE-2026-127960 — PHP HTTP streams — чрезмерная нагрузка при разборе заголовков ответа](CVE-2026-127960%20%E2%80%94%20PHP%20HTTP%20streams%20%E2%80%94%20%D1%87%D1%80%D0%B5%D0%B7%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F%20%D0%BD%D0%B0%D0%B3%D1%80%D1%83%D0%B7%D0%BA%D0%B0%20%D0%BF%D1%80%D0%B8%20%D1%80%D0%B0%D0%B7%D0%B1%D0%BE%D1%80%D0%B5%20%D0%B7%D0%B0%D0%B3%D0%BE%D0%BB%D0%BE%D0%B2%D0%BA%D0%BE%D0%B2%20%D0%BE%D1%82%D0%B2%D0%B5%D1%82%D0%B0.md)
- [CVE-2026-128064 — PHP HTTP и FTP streams — потеря TLS при разборе схемы URL](CVE-2026-128064%20%E2%80%94%20PHP%20HTTP%20%D0%B8%20FTP%20streams%20%E2%80%94%20%D0%BF%D0%BE%D1%82%D0%B5%D1%80%D1%8F%20TLS%20%D0%BF%D1%80%D0%B8%20%D1%80%D0%B0%D0%B7%D0%B1%D0%BE%D1%80%D0%B5%20%D1%81%D1%85%D0%B5%D0%BC%D1%8B%20URL.md)
- [CVE-2026-129292 — PHP-FPM status — XSS и нарушение форматов вывода](CVE-2026-129292%20%E2%80%94%20PHP-FPM%20status%20%E2%80%94%20XSS%20%D0%B8%20%D0%BD%D0%B0%D1%80%D1%83%D1%88%D0%B5%D0%BD%D0%B8%D0%B5%20%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%BE%D0%B2%20%D0%B2%D1%8B%D0%B2%D0%BE%D0%B4%D0%B0.md)
- [CVE-2026-129438 — PHP Uri RFC 3986 — некорректная сериализация больших URI](CVE-2026-129438%20%E2%80%94%20PHP%20Uri%20RFC%203986%20%E2%80%94%20%D0%BD%D0%B5%D0%BA%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F%20%D1%81%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%20%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D1%85%20URI.md)
- [CVE-2026-129501 — PHP DOM — двойное освобождение при XML-сериализации](CVE-2026-129501%20%E2%80%94%20PHP%20DOM%20%E2%80%94%20%D0%B4%D0%B2%D0%BE%D0%B9%D0%BD%D0%BE%D0%B5%20%D0%BE%D1%81%D0%B2%D0%BE%D0%B1%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%BF%D1%80%D0%B8%20XML-%D1%81%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D0%B8.md)
- [CVE-2026-129506 — PHP SOAP — use-after-free при работе с DTD](CVE-2026-129506%20%E2%80%94%20PHP%20SOAP%20%E2%80%94%20use-after-free%20%D0%BF%D1%80%D0%B8%20%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%B5%20%D1%81%20DTD.md)
- [CVE-2026-129538 — PHP-CGI — доступ за границами при обработке PATH_INFO](CVE-2026-129538%20%E2%80%94%20PHP-CGI%20%E2%80%94%20%D0%B4%D0%BE%D1%81%D1%82%D1%83%D0%BF%20%D0%B7%D0%B0%20%D0%B3%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D0%B0%D0%BC%D0%B8%20%D0%BF%D1%80%D0%B8%20%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B5%20PATH_INFO.md)
- [CVE-2026-15353 — PHP SOAP — раскрытие памяти при декодировании размеров массива](CVE-2026-15353%20%E2%80%94%20PHP%20SOAP%20%E2%80%94%20%D1%80%D0%B0%D1%81%D0%BA%D1%80%D1%8B%D1%82%D0%B8%D0%B5%20%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8%20%D0%BF%D1%80%D0%B8%20%D0%B4%D0%B5%D0%BA%D0%BE%D0%B4%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B8%20%D1%80%D0%B0%D0%B7%D0%BC%D0%B5%D1%80%D0%BE%D0%B2%20%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2%D0%B0.md)
- [CVE-2026-48841 — uriparser в PHP — переполнение целого при составлении query](CVE-2026-48841%20%E2%80%94%20uriparser%20%D0%B2%20PHP%20%E2%80%94%20%D0%BF%D0%B5%D1%80%D0%B5%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5%20%D1%86%D0%B5%D0%BB%D0%BE%D0%B3%D0%BE%20%D0%BF%D1%80%D0%B8%20%D1%81%D0%BE%D1%81%D1%82%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B8%20query.md)

## 21 октября 2026 — связанные PHP2Shell, не часть ноябрьских 18

- [CVE-2026-109618 — PHP Zend — повреждение памяти при аварийном завершении из-за OOM](CVE-2026-109618%20%E2%80%94%20PHP%20Zend%20%E2%80%94%20%D0%BF%D0%BE%D0%B2%D1%80%D0%B5%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8%20%D0%BF%D1%80%D0%B8%20%D0%B0%D0%B2%D0%B0%D1%80%D0%B8%D0%B9%D0%BD%D0%BE%D0%BC%20%D0%B7%D0%B0%D0%B2%D0%B5%D1%80%D1%88%D0%B5%D0%BD%D0%B8%D0%B8%20%D0%B8%D0%B7-%D0%B7%D0%B0%20OOM.md)
- [CVE-2026-109619 — PHP Zend — use-after-free из-за состояния между запросами](CVE-2026-109619%20%E2%80%94%20PHP%20Zend%20%E2%80%94%20use-after-free%20%D0%B8%D0%B7-%D0%B7%D0%B0%20%D1%81%D0%BE%D1%81%D1%82%D0%BE%D1%8F%D0%BD%D0%B8%D1%8F%20%D0%BC%D0%B5%D0%B6%D0%B4%D1%83%20%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81%D0%B0%D0%BC%D0%B8.md)

#CVE #PHP #Security
