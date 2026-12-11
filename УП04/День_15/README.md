# День 15. Исходное состояние и обновление

## Чек-лист готовности

- [x] Ubuntu Server 24.04, интернет и `sudo` доступны.
- [x] Docker и Compose работают, агент запускается.
- [x] В проекте есть `Dockerfile`, `compose.yaml`, `requirements.txt` и локальный `.env`.
- [x] Документация дней 11–14 подготовлена, ключи не опубликованы.
- [x] Известны модель GigaChat-2 и команда запуска агента.

## Исходные версии

- Python в образе: 3.12.16.
- Docker Engine: 29.10.1.
- Docker Compose: v5.8.1.
- `gigachat`: 0.2.4 (последняя доступная версия).
- `python-dotenv`: 1.0.1.
- Модель: GigaChat-2.
- Git HEAD: `1eabd6d625c4c1a8546b046af9a636c81d4af4cd`.
- Образ до обновления: `my-ai-agent:before-update` (ID `c8c40e2c97b0`).

## Резервирование

```bash
BACKUP=~/up04-backup-day15
chmod 700 "$BACKUP"
cp requirements.txt main.py compose.yaml .env "$BACKUP/"
sudo docker image tag my-ai-agent:1.0 my-ai-agent:before-update
git rev-parse HEAD
```

В резервной папке: `requirements.txt`, `main.py`, `compose.yaml`, `.env` (локально, не в Git). Тег `before-update` позволяет вернуть прежний образ без пересборки.

Первая попытка через `mktemp -d "$HOME/up04-backup.XXXXXX"` создала путь, который затем не находился; использована фиксированная папка `~/up04-backup-day15`.

## Версии до обновления

Файл `versions-before.txt` содержит вывод `pip freeze`: `gigachat==0.2.4`, `python-dotenv==1.0.1`, `httpx==0.29.0`, `pydantic==2.14.4` и транзитивные пакеты.

## Выбор библиотеки

Проверены доступные версии:

```bash
sudo docker compose run -T --rm --entrypoint python agent -m pip index versions gigachat
sudo docker compose run -T --rm --entrypoint python agent -m pip index versions python-dotenv
```

Результат:

- `gigachat`: установлена 0.2.4, последняя доступная — тоже 0.2.4. Обновлять нечего.
- `python-dotenv`: установлена 1.0.1, последняя доступная — 1.2.4.

Для обновления выбрана `python-dotenv`: она используется в `main.py` для загрузки `.env`, обновление реальное, без понижения версии.

## Обновление библиотеки

```bash
sed -i 's/^python-dotenv==.*/python-dotenv==1.2.4/' requirements.txt
cat requirements.txt
sudo docker compose build
sudo docker compose run -T --rm --entrypoint python agent -m pip check
sudo docker compose run -T --rm --entrypoint python agent -m pip show python-dotenv
```

Результат:

- сборка образа завершилась, образ `my-ai-agent:1.0`;
- `pip check`: `No broken requirements found.`;
- `pip show python-dotenv`: Version 1.2.4;
- RAG и Tool проверены на вопросах `questions_rag.txt`: ответ по Python, Git и Pandas с источниками, Tool вернул `700.0`, пустой ввод и отрицательное число обработаны.

## Обновление модели

- Было: `GIGACHAT_MODEL=GigaChat-2`.
- Проверено: `GIGACHAT_MODEL=GigaChat-3-Lightning`.
- Модель доступна ключу: ответила на git commit, venv и groupby, RAG-источники сохранились.
- Для финальной версии возвращено `GigaChat-2`, чтобы агент соответствовал исходному заданию.

## Итог Дня 15

Библиотека `python-dotenv` обновлена 1.0.1 → 1.2.4, сборка и `pip check` успешны, RAG/Tool работают. Модель GigaChat-3-Lightning проверена и возвращена на GigaChat-2. Резервная копия и тег `before-update` сохранены.
