# День 7. Dockerfile ИИ-агента

## Версия Python

- В Ubuntu Server: Python 3.12.3.
- В образе `python:3.12-slim`: Python 3.12.16.
- Проект: `УП01/AI-Agent`, точка входа `main.py`.

## Dockerfile

```dockerfile
FROM python:3.12-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python","main.py"]
```

Назначение строк:

- `FROM` — базовый образ Python 3.12 без лишних пакетов;
- `WORKDIR` — рабочий каталог `/app` внутри контейнера;
- `ENV` — вывод Python без буферизации;
- `RUN apt-get ...` — установка `libgomp1` (OpenMP-библиотека для NumPy и scikit-learn) и очистка кэша apt;
- `COPY requirements.txt .` — копирование списка зависимостей;
- `RUN pip install ...` — установка `gigachat`, `python-dotenv`, `scikit-learn` и остальных зависимостей при сборке;
- `COPY . .` — копирование кода с учётом `.dockerignore`;
- `CMD` — запуск `python main.py` в JSON-форме.

## .dockerignore

```text
.venv/
venv/
.env
.env.*
!.env.example
.git/
__pycache__/
*.pyc
*.log
chat_history.txt
*.pem
*.key
!certs/russian_trusted_root_ca.pem
knowledge_base.db*
```

Исключены виртуальное окружение, `.env`, Git, кэш, журналы, файлы базы `knowledge_base.db` и приватные ключи. Публичный корневой сертификат GigaChat `certs/russian_trusted_root_ca.pem` оставлен в контексте: он нужен агенту для проверки TLS. Это не секрет.

## Сборка

```bash
sudo docker build -t my-ai-agent:1.0 .
```

Результат:

- образ `my-ai-agent:1.0`;
- размер контента 51,8 MB, дисковый размер 212 MB;
- сборка заняла около 26 секунд;
- проверка Python внутри образа: `Python 3.12.16`.

```bash
sudo docker images my-ai-agent
sudo docker run --rm --entrypoint python my-ai-agent:1.0 --version
```

## Замечание

При первой сборке в строке `CMD` была потеряна кавычка, Docker воспринял команду как shell-форму и контейнер завершался с `/bin/sh: 1: [python,: not found`. Строка исправлена на `CMD ["python","main.py"]`, образ пересобран, проверка `docker image inspect` показывает `["python","main.py"]`.
