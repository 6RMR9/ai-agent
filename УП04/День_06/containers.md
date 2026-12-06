# Контейнеры: hello-world и nginx

## Проверочный контейнер hello-world

```bash
sudo docker run hello-world
```

Результат:

```text
Hello from Docker!
This message shows that your installation appears to be working correctly.
```

Docker скачал образ `hello-world:latest`, создал контейнер, вывел сообщение и завершил его.

```bash
sudo docker images
sudo docker ps
sudo docker ps -a
```

- `docker images`: в списке появился `hello-world:latest`.
- `docker ps`: сначала пусто, потому что контейнер уже завершился.
- `docker ps -a`: контейнер `awesome_hawking` со статусом `Exited (0)`.

## Веб-сервер nginx

```bash
sudo docker run -d --name up04-web -p 127.0.0.1:8080:80 nginx:alpine
```

Команда вывела идентификатор контейнера `ec99da3936bf...`.

```bash
sudo docker ps
curl -I http://127.0.0.1:8080
```

Результат `docker ps`: контейнер `up04-web`, образ `nginx:alpine`, статус `Up`, порты `127.0.0.1:8080->80/tcp`.

Результат `curl`:

```text
HTTP/1.1 200 OK
Server: nginx/1.31.10
Content-Type: text/html
```

## Журналы

```bash
sudo docker logs up04-web
sudo docker logs --tail 10 up04-web
```

В журнале видны запуск nginx и запрос `HEAD / HTTP/1.1" 200` от curl.

## Остановка и повторный запуск

```bash
sudo docker stop up04-web
sudo docker ps -a
sudo docker start up04-web
curl -I http://127.0.0.1:8080
```

После `stop` статус `Exited (0)`, контейнер сохранился. После `start` контейнер снова `Up`, curl вернул `200 OK`.

## Подробные сведения

```bash
sudo docker inspect up04-web
```

В выводе найдены поля `Name` (`/up04-web`), `State` (`running`) и `HostConfig` (порт 8080, привязка 127.0.0.1).

## Самостоятельное исследование

```bash
sudo docker ps
sudo docker ps -a
sudo docker images
sudo docker stats --no-stream
sudo docker logs --tail 5 up04-web
```

`docker stats` показал для up04-web загрузку CPU 0,00% и память около 1,9 MiB.

| Вопрос | Ответ |
|---|---|
| Чем образ отличается от контейнера? | Образ — готовый шаблон с файлами и настройками. Контейнер — запущенный экземпляр этого образа. |
| Почему hello-world завершился, а nginx продолжает работать? | hello-world выполняет одну команду и выходит. nginx запускается в foreground-режиме и постоянно слушает порт. |
| Что означает `-d`? | Запуск в фоне (detached), терминал не блокируется. |
| Что означает `--name up04-web`? | Задаёт контейнеру понятное имя вместо случайного. |
| Зачем нужен порт `8080:80`? | Пробрасывает порт 8080 хоста на порт 80 внутри контейнера. |
| Почему указан адрес `127.0.0.1`? | Сервис доступен только с самой Ubuntu, не из внешней сети. |
| Как увидеть логи контейнера? | `sudo docker logs up04-web`, при необходимости `--tail 10`. |
| Чем `stop` отличается от `rm`? | `stop` останавливает контейнер, но сохраняет его. `rm` удаляет остановленный контейнер. |

## Завершение

```bash
sudo docker stop up04-web
sudo docker rm up04-web
sudo docker ps -a
sudo docker images
```

Контейнер `up04-web` удалён. В `docker ps -a` остался только учебный `hello-world`. Образы `hello-world` и `nginx:alpine` оставлены для следующих занятий. Массовая очистка не применялась.
