# AI-агент «База знаний Ubuntu» на GigaChat

Учебный ИИ-агент, который отвечает на вопросы об Ubuntu Server.
Агент ищет нужные фрагменты в локальной базе SQLite, передаёт их GigaChat и возвращает ответ с источниками.

## Как работает

1. Пользователь вводит вопрос.
2. `store.py` заранее строит базу `knowledge_base.db` из текстов `knowledge/*.txt`.
3. Вопрос превращается в TF-IDF-вектор, в SQLite ищутся три ближайших фрагмента.
4. Найденный контекст и вопрос отправляются в GigaChat-2.
5. Агент печатает ответ, список источников и название инструмента.

Дополнительно агент умеет выбирать инструмент `remaining` — посчитать остаток свободного места по двум числам.

## Требования

- Python 3.10 или новее (проверено на 3.12.3);
- библиотеки `gigachat` 0.2.4 и `python-dotenv` 1.2.4;
- модуль `sqlite3` (входит в стандартную библиотеку Python);
- ключ авторизации GigaChat (`GIGACHAT_CREDENTIALS`);
- интернет для обращения к API;
- сертификат Russian Trusted Root CA в `certs/`.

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

Файл `.env` не публикуется. В репозитории есть только `.env.example` с пустым ключом.

## Сборка базы знаний

```bash
python store.py
```

Скрипт читает `knowledge/*.txt`, делит текст на фрагменты по 80 слов с шагом 60,
считает веса TF-IDF и записывает их в `knowledge_base.db`.
Ожидаемый результат: `Записано фрагментов: N`, затем поиск по введённому вопросу.

Пример:

```text
Записано фрагментов: 7
Вопрос: Что такое DNS?
0.103 network.txt#1 IP-адрес — это числовой адрес...
```

База `knowledge_base.db` не входит в Git: её можно создать заново из текстов.

## Запуск

```bash
python main.py
```

Пример:

```text
ИИ-агент «База знаний Ubuntu» на GigaChat
Модель: GigaChat-2
Введите вопрос или «выход» для выхода.

Вы: Есть ли в Ubuntu Server графический рабочий стол?
Инструмент: search
Нет, в Ubuntu Server 24.04 по умолчанию нет графического рабочего стола...
Найденные источники: ['ubuntu_server.txt#2', 'ubuntu_server.txt#1']

Вы: На диске всего 1000 ГБ, занято 300 ГБ. Сколько свободно?
Инструмент: remaining
700.0
Найденные источники: []
```

Выход: `/exit`, `exit`, `quit`, `выход`.

## Инструмент remaining

Модель выбирает инструмент и возвращает JSON. Код проверяет имя инструмента и числа:

- `remaining(a, b)` — возвращает `a - b`, округлённое до двух знаков;
- отрицательные числа и значения больше 1e9 отклоняются;
- при ошибке агент пишет «Ошибка запроса. Проверьте настройки и сеть.» и продолжает работу.

## Запуск в Docker

Сборка:

```bash
sudo docker build -t my-ai-agent:1.0 .
```

Запуск с переменными из `.env` (файл не копируется в образ):

```bash
sudo docker run -it --name my-ai-run --env-file .env my-ai-agent:1.0
```

Для работы с базой смонтируйте её в контейнер:

```bash
sudo docker run -it --name my-ai-run \
  --env-file .env \
  -v "$PWD/knowledge_base.db:/app/knowledge_base.db" \
  my-ai-agent:1.0
```

Первый запуск базы внутри контейнера:

```bash
sudo docker run --rm --entrypoint python \
  -v "$PWD/knowledge_base.db:/app/knowledge_base.db" \
  my-ai-agent:1.0 store.py
```

Сертификат `certs/russian_trusted_root_ca.pem` включён в образ, `.env` исключён через `.dockerignore`.

## Запуск через Docker Compose

```bash
sudo docker compose build
sudo docker compose run --rm --entrypoint python agent store.py
sudo docker compose run --rm agent
```

Остановка и удаление контейнеров и сети проекта:

```bash
sudo docker compose down
```

`compose.yaml` монтирует `knowledge_base.db` в `/app/knowledge_base.db`, поэтому база сохраняется между запусками.

## Ограничения

- TF-IDF ищет по словам, а не по смыслу; синонимы могут не совпасть.
- Без ключа `GIGACHAT_CREDENTIALS` агент не запускается.
- Ответ зависит от доступности GigaChat API.
- История диалога не сохраняется между запусками.
- Модель может ошибаться, ответы нужно проверять по источникам.
- GPU не требуется.

## Файлы проекта

- `main.py` — CLI и цикл обработки вопросов;
- `store.py` — построение базы SQLite и TF-IDF-поиск;
- `rag.py` — поиск + запрос к GigaChat;
- `tools.py` — выбор инструмента и `remaining`;
- `prompts.py` — загрузка системного промпта;
- `list_models.py` — список доступных моделей;
- `requirements.txt` — библиотеки;
- `knowledge/` — три текстовых документа;
- `data/knowledge.txt` — старый текстовый контекст;
- `prompts/system.txt` — инструкция для GigaChat;
- `certs/russian_trusted_root_ca.pem` — корневой сертификат;
- `Dockerfile`, `.dockerignore`, `compose.yaml` — контейнеризация;
- `.env.example` — пример настроек.
