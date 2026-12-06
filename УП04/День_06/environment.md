# Среда выполнения

- **ОС:** Ubuntu Server 24.04.1 LTS.
- **Архитектура:** x86_64.
- **Пользователь:** fear.
- **Сеть:** интерфейс enp0s3, IPv4 10.0.2.15/24, шлюз 10.0.2.2.
- **DNS и HTTPS:** работают, `getent hosts download.docker.com` и `curl -I https://download.docker.com` успешны.
- **Права sudo:** есть.
- **Docker до начала работы:** не установлен.

## Проверки перед установкой

```bash
cat /etc/os-release
whoami
uname -m
getent hosts download.docker.com
curl -I https://download.docker.com
sudo -v
```

Все проверки пройдены: версия Ubuntu 24.04.1, пользователь fear, архитектура x86_64, сеть и права администратора доступны.

## Дата

06.12.2026.
