# Техническое описание ИИ-агента

## 1. Название и назначение

- **Название:** ИИ-помощник по Python, Git и Pandas.
- **Назначение:** отвечать на вопросы по Python, Git и Pandas.
- **Тип:** консольный агент, работающий в Docker-контейнере.

## 2. Версия проекта

- Локальная версия Git: `ae14c7f` (включает Dockerfile, `.dockerignore`, `compose.yaml`).
- Репозиторий: https://github.com/6RMR9/ai-agent

## 3. Испытанная среда

| Параметр | Значение |
|---|---|
| ОС | Ubuntu Server 24.04.1 LTS |
| Python в Ubuntu | 3.12.3 |
| Python в образе | 3.12.16 |
| Docker Engine | 29.10.1 |
| Docker Compose | v5.8.1 |
| Память | 1,9 GiB всего, 1,5 GiB доступно |
| Диск | 25 GB, занято 3,8 GB (17%), свободно 20 GB |
| Образ агента | `my-ai-agent:1.0`, контент 51,8 MB, диск 212 MB |

Это параметры испытанной среды, а не доказанные минимальные требования.

## 4. Модель и поставщик API

- **Модель:** GigaChat-2.
- **Поставщик:** Сбер (GigaChat).
- **Scope:** `GIGACHAT_API_PERS`.
- **Библиотека:** `gigachat` 0.2.4, `python-dotenv` 1.2.4.
- **Сертификат:** `certs/russian_trusted_root_ca.pem` (Russian Trusted Root CA).

## 5. Компоненты

| Компонент | Назначение |
|---|---|
| `main.py` | Точка входа, чтение вопроса, запрос к GigaChat, вывод ответа |
| `check_models.py` | Вывод доступных моделей GigaChat с проверкой сертификата |
| `list_models.py` | Старый упрощённый вывод моделей |
| `requirements.txt` | Зависимости: gigachat, python-dotenv |
| `knowledge/*.txt` | База знаний, передаётся в системный промпт |
| `prompts/system.txt` | Инструкция для модели |
| `certs/russian_trusted_root_ca.pem` | Проверка TLS GigaChat |
| `Dockerfile` | Сборка образа с Python и зависимостями |
| `.dockerignore` | Исключение `.env`, `.venv`, кэша; сертификат оставлен |
| `compose.yaml` | Сервис `agent`, передача `.env`, TTY |
| `.env.example` | Шаблон переменных без ключа |

## 6. Входные и выходные данные

- **Вход:** текст вопроса в терминале.
- **Выход:** текст ответа GigaChat-2.
- **Пустой ввод:** сообщение «Агент: ошибка, пустой запрос. Введите вопрос.» и повторное приглашение.
- **Выход из программы:** `/exit`, `exit`, `quit`, `/quit`, `выход`.
- **История:** не сохраняется на диск.

## 7. Сетевые зависимости

- `api.giga.chat` — запросы к модели, HTTPS 443.
- `ngw.devices.sberbank.ru` — авторизация OAuth, HTTPS 9443.
- `raw.githubusercontent.com`, `github.com` — получение проекта и документации.
- `registry-1.docker.io` — загрузка базового образа `python:3.12-slim` и пакетов.

## 8. Ограничения и хранение данных

- Без ключа `GIGACHAT_CREDENTIALS` агент не работает.
- Ответы зависят от доступности API и качества модели.
- `.env` хранится только локально, права `600`, в Git не входит.
- Журналы контейнера могут содержать вопросы; публиковать их без проверки нельзя.
- GPU не требуется.
- Персональные данные и секреты в запросы не передавать.

## 9. Схема взаимодействия

```text
Пользователь
   │ вопрос
   ▼
Терминал / Docker-контейнер my-ai-agent:1.0
   │ main.py → tools.run_agent
   ├── инструмент remaining → числовой ответ
   └── RAG: search.search (TF-IDF, SQLite)
          │ top-3 фрагмента
          ▼
       GigaChat API (GigaChat-2) + prompts/system.txt
          │ ответ
          ▼
       ответ + список источников
```

Локальная база `knowledge_base.db` хранит чанки; TF-IDF считается в search.py. `prompts/system.txt` задаёт правила ответа, сертификат используется для TLS, ключ передаётся через переменные окружения.

## 10. База знаний SQLite и RAG

- **Файл:** `knowledge_base.db` (не в Git).
- **Таблица:** `chunks(id INTEGER PRIMARY KEY, source TEXT, chunk_id INTEGER, content TEXT, model TEXT, UNIQUE(source, chunk_id))`.
- **Корпус:** `knowledge/python_base.txt`, `python_lang.txt`, `git_base.txt`, `git_remote.txt`, `pandas_base.txt`, `pandas_analysis.txt` (66–117 слов).
- **Фрагменты:** 300 символов, перекрытие 50, всего 17 записей.
- **Модель векторов:** `tf-idf-v1`.
- **Поиск:** косинусное сходство, top-3.
- **Модули:** `store.py` (база), `search.py` (поиск), `rag.py` (RAG), `tools.py` (выбор инструмента), `prompts.py`.
- **Docker:** том `./knowledge_base.db:/app/knowledge_base.db`.

Схема таблицы создаётся в `store.py`; при изменении корпуса базу нужно пересобрать. `remaining(a, b)` проверяет числа 0…1e9 и отклоняет отрицательные.
