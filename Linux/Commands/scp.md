---
создал заметку: 2026-02-22T21:38:00
author: WhiteK0T
tags:
  - SCP
  - Linux
---
### Что такое SCP

**SCP** (Secure Copy) — утилита командной строки для **безопасного копирования файлов** между машинами через **SSH**. Шифрует данные и использует SSH-аутентификацию.

### Основной синтаксис

```
scp [опции] источник назначение
```

**Формат путей:**

- Локальный: `/path/to/file`
- Удалённый: `user@host:path`

### Основные опции

| Опция      | Описание                      |
| :--------- | :---------------------------- |
| `-r`       | Рекурсивно (папки)            |
| `-P порт`  | SSH порт (по умолчанию 22)    |
| `-p`       | Сохранить время/права         |
| `-C`       | Сжатие                        |
| `-v`       | Подробный вывод               |
| `-l лимит` | Ограничение скорости (Кбит/с) |
| `-i ключ`  | SSH ключ                      |

### Примеры копирования

#### Локальный → Удалённый

```bash
# Файл
scp file.txt user@192.168.1.100:/home/user/

# Папка
scp -r myfolder/ user@server:/backup/

# С портом и сжатием
scp -P 2222 -C bigfile.iso user@server:/mnt/

# Сохранить права/время
scp -p config.conf root@vps:/etc/
```


#### Удалённый → Локальный

```bash
# Скачать файл
scp user@server:/var/log/syslog ./syslog.backup

# Скачать папку
scp -r user@server:/home/backup/ ./local_backup/
```

#### Между удалёнными серверами

```bash
scp user1@server1:/file.txt user2@server2:/destination/
```

### Продвинутые примеры

```bash
# Ограничить скорость (100 Кбит/с)
scp -l 100 bigfile.iso user@server:/tmp/

# С конкретным SSH ключом
scp -i ~/.ssh/id_rsa_work file.txt user@server:/home/

# Через Jump host
scp -o "ProxyJump=user@jump.host" file.txt user@target:/path/

# Verbose + прогресс + сжатие
scp -vCp file.tar.gz user@server:/backup/
```

### Практические сценарии

```bash
# Резервное копирование сайта
scp -rC /var/www/html/ user@backup:/backups/site-$(date +%Y%m%d)/

# Скачать все логи
scp -r user@server:/var/log/*.log ./logs/

# Перенести домашнюю папку
scp -rpC ~/* newuser@newserver:~/
```

### Сравнение с другими инструментами

| Команда | Шифрование | Рекурсия | Дельта | Скорость |
| :------ | :--------- | :------- | :----- | :------- |
| `cp`    | Нет        | Да       | Нет    | Локально |
| `scp`   | SSH        | `-r`     | Нет    | Средняя  |
| `rsync` | SSH        | `-r`     | Да     | Быстрая  |

### Полезные советы

- ✅ **Всегда проверяй**: `ssh user@host ls -la путь`
- ✅ **Для больших файлов**: используй `-C` (сжатие)
- ✅ **SSH ключи**: ускоряют работу без паролей
- ❌ **Для частых передач**: лучше `rsync -avz`

**SCP** — идеально для **одноразовых** безопасных передач файлов.

[AlterSend и открытые аналоги — передача файлов, если оба устройства за CGNAT и нет доступа по SSH](../../Apps/AlterSend%20%E2%80%94%20%D0%BF%D0%B5%D1%80%D0%B5%D0%B4%D0%B0%D1%87%D0%B0%20%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%20%D0%B7%D0%B0%20NAT%20%D0%B8%20CGNAT%2C%20%D1%80%D0%B5%D1%82%D1%80%D0%B0%D0%BD%D1%81%D0%BB%D1%8F%D1%82%D0%BE%D1%80%D1%8B%20%D0%B8%20%D0%BE%D1%82%D0%BA%D1%80%D1%8B%D1%82%D1%8B%D0%B5%20%D0%B0%D0%BD%D0%B0%D0%BB%D0%BE%D0%B3%D0%B8.md).

#Linux 
#SCP 