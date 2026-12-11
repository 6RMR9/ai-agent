# День 9. Docker Compose

## Версии

- Docker Engine: 29.10.1.
- Docker Compose: v5.8.1.
- Образ агента: `my-ai-agent:1.0`.
- Python в образе: 3.12.16.

## compose.yaml

```yaml
services:
  agent:
    build: .
    image: my-ai-agent:1.0
    env_file:
      - .env
    volumes:
      - ./knowledge_base.db:/app/knowledge_base.db
    stdin_open: true
    tty: true
```

Назначение строк:

- `services` — список сервисов Compose;
- `agent` — имя сервиса;
- `build: .` — сборка из Dockerfile в текущей папке;
- `image: my-ai-agent:1.0` — имя и тег образа;
- `env_file: - .env` — передача переменных из локального `.env` без копирования файла в образ;
- `volumes` — монтирование файла `knowledge_base.db` в контейнер, чтобы база SQLite сохранялась между запусками;
- `stdin_open: true` и `tty: true` — ввод и терминал для консольного агента.

Ключи в `compose.yaml` не записаны.

## Проверка и сборка

```bash
sudo docker compose config --quiet
sudo docker compose build
```

`config --quiet` завершился без вывода — конфигурация корректна. Сборка использовала кэш, образ `my-ai-agent:1.0` собран.

## Запуск

```bash
sudo docker compose run --rm agent
```

Агент запустился, задан вопрос `Что делает git commit?`, получен ответ про git commit. Выход выполнен командой `/exit`.

Повторный запуск:

```bash
sudo docker compose run --rm agent
```

Задан вопрос `How to create a virtual environment in Python?`, получен ответ с командой `python3 -m venv .venv`.

После `run --rm` контейнер удаляется, поэтому `sudo docker compose ps -a` и `sudo docker compose images` могут быть пустыми. Образ `my-ai-agent:1.0` остаётся в `docker images`.

## Управление контейнером

```bash
sudo docker compose run --name up04-check agent
sudo docker compose ps -a
sudo docker logs --tail 10 up04-check
sudo docker rm up04-check
```

Контейнер `up04-check` сохранился после выхода, в `ps -a` имеет статус `Exited (0)`, логи содержат вопрос и ответ. После проверки контейнер удалён.

## Образ и контейнер

Образ — шаблон с Python, библиотеками и кодом агента. Контейнер — запущенный экземпляр образа. Один образ можно запускать несколько раз; контейнеры при этом независимы.

## Остановка

```bash
sudo docker compose down
```

Удалены контейнеры и сеть проекта `ai-agent_default`; образ остался.
