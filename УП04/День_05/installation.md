# Установка инструментов

## Git

```bash
sudo apt update
sudo apt install -y git
git --version
```

Результат: `git version 2.43.0`.

## Python и venv

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv
```

Результат: Python 3.12.3, pip 24.0, модуль venv доступен.

## Зависимости проекта

```bash
cd ~/agent
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Установлены:

- `gigachat` 0.2.4;
- `python-dotenv` 1.2.4;
- транзитивные зависимости `httpx`, `pydantic`, `pydantic-settings`.

## Проверка

```bash
python -m pip check
python -m pip show gigachat python-dotenv
```

Результат `pip check`: `No broken requirements found.`

## База знаний и RAG

После установки зависимостей создайте базу и проверьте поиск:

```bash
cd ~/agent
python store.py
python main.py
```

Ожидаемый результат: `Записано фрагментов: 17`; на вопрос по корпусу агент отвечает и печатает источники `git_base.txt#1`, `python_base.txt#2` и т. п.

В Docker база монтируется томом:

```bash
touch knowledge_base.db
sudo docker compose build
sudo docker compose run -T --rm --entrypoint python agent store.py
sudo docker compose run -T --rm agent
```

`touch` нужен, чтобы Docker не создал каталог на месте файла базы. После изменения `knowledge/*.txt` базу нужно пересобрать. Проверить модели генерации можно командой `python check_models.py`.

## Ошибки и их причины

При первом запуске агента API вернул `404 No such model` для модели `GigaChat`. Модель с таким именем в текущем доступе отсутствует. Команда `python check_models.py` показала доступные модели, после чего в `.env` указана `GigaChat-2`. Повторный запуск прошёл успешно.

## Что удалось исправить

- имя модели изменено на `GigaChat-2`;
- сертификат Russian Trusted Root CA подключён через `GIGACHAT_CA_BUNDLE_FILE`;
- ключ хранится только в `.env` с правами `600`.
