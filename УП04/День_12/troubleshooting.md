# Диагностика неисправностей

| Симптом | Причина | Команда проверки | Действие | Результат |
|---|---|---|---|---|
| `Cannot connect to the Docker daemon` | Служба Docker не запущена | `sudo systemctl status docker --no-pager` | `sudo systemctl start docker` | Служба `active (running)`, контейнер запускается |
| `env file not found` или агент пишет «не задан GIGACHAT_CREDENTIALS» | Нет локального `.env` | `ls -la .env` | `cp .env.example .env`, заполнить ключ, `chmod 600 .env` | Агент авторизуется в GigaChat |
| `SSL certificate verify failed` | Сертификат отсутствует или путь неверный | `ls -la certs/russian_trusted_root_ca.pem`, `grep GIGACHAT_CA_BUNDLE_FILE .env` | Вернуть сертификат в `certs/`, проверить путь, пересобрать образ | TLS-проверка проходит, SSL не отключать |
| `401 Unauthorized` | Неверный ключ или scope | Проверить имена переменных в `.env`, не выводя значения | Исправить `GIGACHAT_CREDENTIALS` и `GIGACHAT_SCOPE`, перезапустить | Запрос к GigaChat успешен |
| `404 No such model` | Неверное имя модели | `python list_models.py` | Указать `GIGACHAT_MODEL=GigaChat-2` | Модель отвечает |
| `ModuleNotFoundError` | Не установлена библиотека | `sudo docker compose run --rm --no-deps --entrypoint python agent -m pip check` | Проверить `requirements.txt`, пересобрать образ | `No broken requirements found` |
| `services.agent.build must be a string` | Ошибка YAML в тестовой копии | `sudo docker compose -f compose.test.yaml config --quiet` | Вернуть `build: .`, удалить тестовую копию | Исходный `compose.yaml` проходит проверку |
| `Conflict. The container name is already in use` | Контейнер с таким именем уже есть | `sudo docker ps -a` | Использовать `start` или удалить только свой остановленный контейнер | Контейнер запускается |

## Порядок действий при сбое

1. Зафиксировать точный текст ошибки и команду.
2. Проверить Docker, `.env`, сертификат и зависимости.
3. Найти подходящий случай в таблице.
4. Устранить причину, не отключая SSL и не публикуя ключи.
5. Повторить запуск и записать результат.

## Фактические случаи из работы

- `404 No such model` для модели `GigaChat` — исправлено на `GigaChat-2`.
- `/bin/sh: 1: [python,: not found` из-за потерянной кавычки в `CMD` — исправлено на `CMD ["python","main.py"]`.
- Пустой архив при pathspec с кириллицей — путь получен через `git ls-tree` в переменную.
