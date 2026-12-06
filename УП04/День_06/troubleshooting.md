# Диагностика ошибок

## Ошибки при выполнении работы

Критических ошибок не было. Docker установился, служба запустилась, hello-world и nginx отработали.

Единственное замечание — предупреждение `apt`:

```text
N: Missing Signed-By in the sources.list(s) entry for 'http://ru.archive.ubuntu.com/ubuntu'
```

Это предупреждение относится к стандартным репозиториям Ubuntu, а не к Docker. Репозиторий Docker подключён с ключом `/etc/apt/keyrings/docker.asc`, пакеты `docker-ce` и плагины установились. Исправление не требуется.

## Типичные ошибки и действия

| Симптом | Что проверить | Действие |
|---|---|---|
| `docker: command not found` | `docker --version` | Повторить установку Docker по официальной инструкции |
| `Cannot connect to the Docker daemon` | `sudo systemctl status docker --no-pager` | Запустить службу: `sudo systemctl start docker` |
| `permission denied` на docker.sock | Права пользователя | Использовать `sudo docker`, не менять права сокета |
| `pull access denied` или timeout | Интернет, DNS, имя образа | Проверить `getent hosts download.docker.com`, `curl -I https://download.docker.com` |
| `port is already allocated` | `sudo docker ps` | Не останавливать чужие сервисы, сообщить преподавателю |
| `Conflict. The container name is already in use` | `sudo docker ps -a` | Использовать существующий контейнер или удалить только свой |
| `curl: connection refused` | `sudo docker ps`, `sudo docker logs up04-web` | Проверить статус контейнера и проброс порта |

## Вывод

Среда Docker исправна. Предупреждение apt не влияет на работу контейнеров.
