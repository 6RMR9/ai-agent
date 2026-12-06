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
- `python-dotenv` 1.0.1;
- транзитивные зависимости `httpx`, `pydantic`, `pydantic-settings`.

## Проверка

```bash
python -m pip check
python -m pip show gigachat
```

Результат `pip check`: `No broken requirements found.`

## Ошибки и их причины

При первом запуске агента API вернул `404 No such model` для модели `GigaChat`. Модель с таким именем в текущем доступе отсутствует. Команда `python list_models.py` показала доступные модели, после чего в `.env` указана `GigaChat-2`. Повторный запуск прошёл успешно.

## Что удалось исправить

- имя модели изменено на `GigaChat-2`;
- сертификат Russian Trusted Root CA подключён через `GIGACHAT_CA_BUNDLE_FILE`;
- ключ хранится только в `.env` с правами `600`.
