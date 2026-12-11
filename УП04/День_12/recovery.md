# Резервирование и восстановление

## Что входит в архив Git

- исходный код `main.py`, `list_models.py`, `check_models.py`;
- `requirements.txt`, `README.md`;
- `Dockerfile`, `.dockerignore`, `compose.yaml`;
- публичный сертификат `certs/russian_trusted_root_ca.pem`;
- база знаний `knowledge/*.txt`;
- системный промпт `prompts/system.txt`.

## Что не входит

- `.env` с ключом GigaChat;
- `.venv` (создаётся заново);
- журналы, история диалогов, кэш;
- приватные ключи и пароли.

## Создать архив

```bash
cd ~/agent
ROOT=$(git rev-parse --show-toplevel)
mkdir -p ~/up04-backup
chmod 700 ~/up04-backup
AGENT=$(git -c core.quotepath=false -C "$ROOT" ls-tree -r --name-only HEAD | grep "/AI-Agent/main.py" | head -1 | sed "s|/main.py||")
git -C "$ROOT" archive --format=tar.gz -o ~/up04-backup/agent-day11.tar.gz HEAD "$AGENT"
tar -tzf ~/up04-backup/agent-day11.tar.gz
```

Ожидаемый результат: архив около 7 KB, внутри перечислены файлы агента.

## Восстановить

```bash
RESTORE=$(mktemp -d ~/up04-restore.XXXXXX)
tar -xzf ~/up04-backup/agent-day11.tar.gz -C "$RESTORE"
cd "$RESTORE"/*/AI-Agent
ls -la
cp ~/agent/.env .env
chmod 600 .env
```

`mktemp` создаёт отдельный каталог, исходный проект не изменяется. `.env` копируется только локально из рабочей копии.

## Проверить запуск

```bash
sudo docker compose -p up04-restore config --quiet
sudo docker compose -p up04-restore build
sudo docker compose -p up04-restore run --rm agent
sudo docker compose -p up04-restore down
```

Ожидаемый результат: конфигурация корректна, образ собран, агент отвечает на вопрос, после `down` сеть удалена.

## Если архив пустой

Проверить путь:

```bash
git -c core.quotepath=false -C "$ROOT" ls-tree -r --name-only HEAD | grep "/AI-Agent/main.py"
```

Если путь содержит кириллицу, получить его в переменную `AGENT` и архивировать `HEAD "$AGENT"`, как в командах выше. Прямой pathspec с `*` может не сработать.

## Ограничения

- Архив не заменяет резервную копию ключа: ключ хранится отдельно.
- Восстановленный проект использует тот же тег образа `my-ai-agent:1.0`; для полной изоляции можно изменить тег в тестовой копии.

## База знаний SQLite

`knowledge_base.db` не входит в Git-архив: база воспроизводится из `knowledge/*.txt`.

```bash
cd "$RESTORE"/*/AI-Agent
python store.py
```

Ожидаемый результат: `Записано фрагментов: 17`.

В Docker:

```bash
touch knowledge_base.db
sudo docker compose -p up04-restore run -T --rm --entrypoint python agent store.py
sudo docker compose -p up04-restore run -T --rm agent
```

`compose.yaml` монтирует базу в `/app/knowledge_base.db`. Если база отсутствует, `store.py` создаст таблицу и заполнит её. Не архивируйте `.env`, `knowledge_base.db` и журналы с вопросами.
