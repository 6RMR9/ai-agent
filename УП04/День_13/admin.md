# Руководство администратора

## 1. Получение проекта

Рабочая папка: `~/projects`.

```bash
git clone https://github.com/6RMR9/ai-agent.git
cd ai-agent/УП01/AI-Agent
```

Ожидаемый результат: каталог с `main.py`, `Dockerfile`, `compose.yaml`, `certs/`.

## 2. Проверка Docker и Compose

Рабочая папка: `~/projects/ai-agent/УП01/AI-Agent`.

```bash
docker --version
sudo systemctl status docker --no-pager
sudo docker compose version
```

Ожидаемый результат: Docker 29.x, служба `active (running)`, Compose v5.x.

## 3. Настройка окружения

```bash
cp .env.example .env
nano .env
chmod 600 .env
```

Имена переменных:

- `GIGACHAT_CREDENTIALS` — ключ авторизации;
- `GIGACHAT_SCOPE` — `GIGACHAT_API_PERS`;
- `GIGACHAT_MODEL` — `GigaChat-2`;
- `GIGACHAT_CA_BUNDLE_FILE` — `certs/russian_trusted_root_ca.pem`.

Значения ключа в отчёты и Git не добавлять. Ожидаемый результат: `.env` с правами `600`.

## 4. Сертификат

```bash
ls -la certs/russian_trusted_root_ca.pem
```

Ожидаемый результат: файл существует. SSL-проверку не отключать.

## 5. Сборка

```bash
sudo docker compose config --quiet
sudo docker compose build
```

Ожидаемый результат: проверка без вывода, сборка заканчивается `Image my-ai-agent:1.0 Built`.

## 6. Запуск

```bash
sudo docker compose run --rm agent
```

Введите вопрос, например `Что делает git commit?`. Ожидаемый результат: ответ GigaChat-2. Выход: `/exit`, `exit`, `quit`, `выход`.

## 7. Остановка и повторный запуск

```bash
sudo docker compose down
sudo docker compose ps -a
sudo docker compose run --rm agent
```

`down` удаляет контейнеры и сеть проекта, образ сохраняется. Для консольного агента `up -d` не используется.

## 8. Резервирование и восстановление

См. `../День_12/recovery.md`. Кратко:

```bash
ROOT=$(git rev-parse --show-toplevel)
AGENT=$(git -c core.quotepath=false -C "$ROOT" ls-tree -r --name-only HEAD | grep "/AI-Agent/main.py" | head -1 | sed "s|/main.py||")
git -C "$ROOT" archive --format=tar.gz -o ~/up04-backup/agent-day11.tar.gz HEAD "$AGENT"
```

Восстановление — в отдельный каталог `mktemp`, затем копирование `.env` локально и `docker compose -p up04-restore build/run`.

## 9. Файлы, которых нет в Git

- `.env` — получить у ответственного, не публиковать;
- `.venv` — не нужен, зависимости ставятся в образ;
- журналы и история — не входят в репозиторий;
- архив `agent-day11.tar.gz` — хранится локально, не публикуется.

## 10. Обновление после изменения кода

```bash
sudo docker compose build
sudo docker compose run --rm agent
```

Проверить `pip check`:

```bash
sudo docker compose run --rm --no-deps --entrypoint python agent -m pip check
```

Ожидаемый результат: `No broken requirements found.`

## 11. Ограничения

- Не использовать `docker compose down -v`: можно удалить данные.
- Не добавлять пользователя в группу docker без необходимости: используется `sudo docker`.
- Не публиковать `.env` и журналы с вопросами.

## 12. База знаний SQLite

Файл `knowledge_base.db` создаётся из `knowledge/*.txt` и не входит в Git.

На хосте:

```bash
cd ~/projects/ai-agent/УП01/AI-Agent
python store.py
```

В Docker база монтируется томом `./knowledge_base.db:/app/knowledge_base.db`:

```bash
touch knowledge_base.db
sudo docker compose run -T --rm --entrypoint python agent store.py < questions_rag.txt
sudo docker compose run -T --rm agent < questions_rag.txt
```

`touch` обязателен при первом запуске: иначе Docker создаст каталог с именем `knowledge_base.db`.

Ожидаемый результат: `Записано фрагментов: 17`, ответы с источниками, Tool `remaining` возвращает 700.0. После изменения корпуса базу нужно пересобрать. Проверка:

```bash
sudo docker compose run -T --rm --entrypoint python agent -c "import sqlite3; print(sqlite3.connect('knowledge_base.db').execute('select count(*) from chunks').fetchone())"
```
