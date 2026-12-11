# День 11. Резервная копия и восстановление

## Среда

- Git: 2.43.0.
- Docker: 29.10.1.
- Docker Compose: v5.8.1.
- Корень репозитория: `/home/fear/projects/ai-agent`.
- Версия Git: `ae14c7f` (коммит после добавления Dockerfile, compose.yaml и README).

## Резервная копия

```bash
ROOT=$(git rev-parse --show-toplevel)
mkdir -p ~/up04-backup
chmod 700 ~/up04-backup
git -C "$ROOT" rev-parse --short HEAD
```

Архив создан командой:

```bash
AGENT=$(git -c core.quotepath=false -C "$ROOT" ls-tree -r --name-only HEAD | grep "/AI-Agent/main.py" | head -1 | sed "s|/main.py||")
git -C "$ROOT" archive --format=tar.gz -o ~/up04-backup/agent-day11.tar.gz HEAD "$AGENT"
```

- Архив: `~/up04-backup/agent-day11.tar.gz`, размер 7,0 KB.
- Внутри: `main.py`, `requirements.txt`, `README.md`, `Dockerfile`, `.dockerignore`, `compose.yaml`, `certs/russian_trusted_root_ca.pem`, `knowledge/*.txt`, `prompts/system.txt`, `list_models.py`.
- `.env` в архив не попал: он не отслеживается Git.
- `.venv` в архив не попал.

Проверка:

```bash
tar -tzf ~/up04-backup/agent-day11.tar.gz
```

## Восстановление

```bash
RESTORE=$(mktemp -d ~/up04-restore.XXXXXX)
tar -xzf ~/up04-backup/agent-day11.tar.gz -C "$RESTORE"
cd "$RESTORE"/*/AI-Agent
ls -la
cp ~/agent/.env .env
chmod 600 .env
```

Фактический путь восстановления: `/tmp/up04-restore.gXQnDG/УП01/AI-Agent`.
Файл `.env` скопирован из рабочего проекта локально, права `600`, в Git и отчёт не попал.

## Сборка и запуск восстановленной копии

```bash
sudo docker compose -p up04-restore config --quiet
sudo docker compose -p up04-restore build
sudo docker compose -p up04-restore run --rm agent
```

Проект `up04-restore` отделён от основного, чтобы не пересекаться с контейнерами `ai-agent`.

## Четыре испытания

| № | Проверка | Ожидание | Факт | Статус |
|---|---|---|---|---|
| 1 | Наличие файлов после восстановления | Есть код, Dockerfile, compose.yaml, сертификат | Все файлы на месте, `.env` создан локально | Пройден |
| 2 | Сборка образа | Образ собирается без ошибок | `Image my-ai-agent:1.0 Built` | Пройден |
| 3 | Основной запрос `Что делает git commit?` | Ответ GigaChat | Ответ про git commit | Пройден |
| 4 | Повторный запрос про venv | Агент снова отвечает | Ответ с `python3 -m venv .venv` | Пройден |

После проверки:

```bash
sudo docker compose -p up04-restore down
```

Сеть `up04-restore_default` удалена.

## Ошибки и исправления

- Первая попытка архива с путём `:(glob)*/AI-Agent` создала пустой архив (169 байт). Причина: путь к каталогу с кириллицей не подставился в pathspec. Исправление: путь агента получен командой `git ls-tree` в переменную `AGENT`, затем архив создан по `"$AGENT"`. Архив стал 7,0 KB и содержит все файлы.
- Других ошибок не было.

## Вывод

Версия проекта сохранена в Git-архив, восстановлена в отдельный каталог и успешно запущена через Compose. Секреты в архив и GitHub не попали.
