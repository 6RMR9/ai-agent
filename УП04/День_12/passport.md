# Паспорт системы

## Название и назначение

- **Название:** ИИ-помощник по Python, Git и Pandas.
- **Назначение:** отвечать на вопросы по Python, Git и Pandas.
- **Режим работы:** консольный агент, вопрос — ответ.
- **Репозиторий:** https://github.com/6RMR9/ai-agent

## Модель и поставщик

- **Модель:** GigaChat-2.
- **Поставщик:** Сбер (GigaChat).
- **API:** OpenAI-совместимый HTTP API GigaChat, scope `GIGACHAT_API_PERS`.
- **Библиотека:** `gigachat` 0.2.4, `python-dotenv` 1.2.4.
- **Сертификат:** `certs/russian_trusted_root_ca.pem` (Russian Trusted Root CA).

## Версии

- Python в Ubuntu: 3.12.3.
- Python в образе: 3.12.16.
- Docker Engine: 29.10.1.
- Docker Compose: v5.8.1.
- Git: 2.43.0.

## Состав файлов

```text
УП01/AI-Agent/
├── main.py
├── list_models.py
├── check_models.py
├── store.py
├── rag.py
├── tools.py
├── prompts.py
├── requirements.txt
├── README.md
├── Dockerfile
├── .dockerignore
├── compose.yaml
├── .env.example
├── .gitignore
├── knowledge/*.txt
├── knowledge_base.db (не в Git)
├── certs/russian_trusted_root_ca.pem
├── knowledge/*.txt
└── prompts/system.txt
```

## Внешние сервисы

- GigaChat API: авторизация по ключу, запросы к модели.
- GitHub: хранение репозитория.
- Интернет: загрузка образа `python:3.12-slim`, библиотек и обращение к API.

## Требования к сети и ресурсам

- Свободный исходящий HTTPS (443) к `api.giga.chat` и `ngw.devices.sberbank.ru`.
- Около 250 MB диска под образ и контейнер.
- 1 логический процессор и 1,9 GiB RAM достаточно для консольного агента.
- GPU не требуется: модель работает через API.

## Конфигурация без секретов

- `.env.example` — имена переменных и пустой ключ.
- `.env` — локальный файл с ключом, права `600`, в Git не добавляется.
- `GIGACHAT_MODEL=GigaChat-2`, `GIGACHAT_SCOPE=GIGACHAT_API_PERS`.
- Путь к сертификату задаётся `GIGACHAT_CA_BUNDLE_FILE`.

## Ограничения

- Без ключа GigaChat агент не запускается.
- История диалога не сохраняется между запусками.
- Ответы модели могут содержать неточности, команды нужно проверять.

## База знаний и RAG

- **Файл базы:** `knowledge_base.db` (SQLite, не в Git).
- **Таблица:** `chunks(id, source, chunk_id, content, model)`.
- **Корпус:** `knowledge/python_base.txt`, `python_lang.txt`, `git_base.txt`, `git_remote.txt`, `pandas_base.txt`, `pandas_analysis.txt`.
- **Поиск:** TF-IDF, 300 символов на фрагмент, перекрытие 50, 17 чанков, модель `tf-idf-v1`.
- **RAG:** вопрос → TF-IDF → 3 фрагмента из SQLite → GigaChat → ответ с источниками.
- **Сборка базы:** `python store.py`.
- **Модули:** `store.py` (база), `search.py` (поиск), `rag.py` (RAG), `tools.py` (выбор инструмента), `prompts.py` (промпт).
- **Инструмент:** `remaining(a, b)` — остаток свободного места, проверка чисел 0…1e9, отрицательные отклоняются.

## Ограничения RAG

- Поиск по словам, а не по смыслу; синонимы могут не совпасть.
- Базу нужно пересобирать после изменения `knowledge/*.txt`.
- В Docker база подключается томом `./knowledge_base.db:/app/knowledge_base.db`.
