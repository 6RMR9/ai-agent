# AI-агент «База знаний Ubuntu» на GigaChat

Учебный ИИ-агент, который отвечает на вопросы об Ubuntu Server.
Агент отправляет вопрос и локальную базу знаний в **GigaChat** и показывает ответ модели.

## Как работает

1. Пользователь вводит вопрос.
2. Агент читает системный промпт `prompts/system.txt` и базу знаний `data/knowledge.txt`.
3. Вопрос и база знаний отправляются в GigaChat через официальную библиотеку `gigachat`.
4. Ответ модели выводится в терминале.

Других моделей и локального режима нет: агент работает строго на GigaChat.

## Требования

- Python 3.10 или новее (проверено на Python 3.12.3);
- ключ авторизации GigaChat (`GIGACHAT_CREDENTIALS`);
- доступ в интернет;
- сертификат Russian Trusted Root CA (лежит в `certs/russian_trusted_root_ca.pem`).

## Установка

```bash
cd УП01/AI-Agent
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Windows PowerShell:

```powershell
cd .\УП01\AI-Agent
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Настройка

Скопируйте шаблон и заполните ключ:

```bash
cp .env.example .env
nano .env
```

Переменные:

```dotenv
GIGACHAT_CREDENTIALS=ваш-ключ-авторизации
GIGACHAT_SCOPE=GIGACHAT_API_PERS
GIGACHAT_MODEL=GigaChat-2
GIGACHAT_CA_BUNDLE_FILE=certs/russian_trusted_root_ca.pem
```

Файл `.env` не публикуется в GitHub. В репозитории есть только `.env.example` с пустым ключом.

## Сертификат

Сертификат уже лежит в проекте. При необходимости его можно установить в систему:

```bash
sudo cp certs/russian_trusted_root_ca.pem /usr/local/share/ca-certificates/russian_trusted_root_ca.crt
sudo update-ca-certificates
```

## Запуск

```bash
python main.py
```

Пример:

```
ИИ-агент «База знаний Ubuntu» на GigaChat
Модель: GigaChat-2
Введите вопрос или «выход» для выхода.

Вы: Что такое DNS?
Агент: DNS — это система доменных имён...
```

Выход — команда `/exit`, `exit` или `выход`.

## Запуск в Docker

Сборка образа:

```bash
sudo docker build -t my-ai-agent:1.0 .
```

Запуск с переменными из `.env` (файл не копируется в образ):

```bash
sudo docker run -it --name my-ai-run --env-file .env my-ai-agent:1.0
```

Внутри контейнера работают те же команды: вопрос, `/exit` или `выход`.
Сертификат `certs/russian_trusted_root_ca.pem` включён в образ, `.env` исключён через `.dockerignore`.

## Запуск через Docker Compose

```bash
sudo docker compose build
sudo docker compose run --rm agent
```

Остановка и удаление контейнеров и сети проекта:

```bash
sudo docker compose down
```

## Ограничения

- без ключа `GIGACHAT_CREDENTIALS` агент не запускается;
- ответ зависит от доступности API GigaChat;
- модель может ошибаться, поэтому команды нужно проверять;
- история диалога не сохраняется между запусками.

## Файлы проекта

- `main.py` — код агента;
- `list_models.py` — проверка доступных моделей GigaChat;
- `requirements.txt` — библиотеки;
- `data/knowledge.txt` — база знаний;
- `prompts/system.txt` — инструкция для GigaChat;
- `certs/russian_trusted_root_ca.pem` — корневой сертификат;
- `.env.example` — пример настроек.
