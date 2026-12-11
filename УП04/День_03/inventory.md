# Инвентаризация ИИ-агента

## 1. Паспорт проекта

- **Название:** ИИ-помощник по Python, Git и Pandas.
- **Назначение:** отвечать на вопросы по Python, Git и Pandas.
- **Основные функции:** приём вопроса, поиск top-3 чанков в SQLite, RAG-запрос к GigaChat, вывод ответа и источников, история, команды, Tool remaining.
- **Файл запуска:** `main.py`.
- **Язык и версия Python:** Python 3.12.3.
- **Дата проверки:** 06.12.2026.

## 2. ИИ-компоненты

- **Модель и поставщик:** GigaChat-2, поставщик — Сбер (GigaChat).
- **API или локальная модель:** внешний HTTP API `https://api.giga.chat`, scope `GIGACHAT_API_PERS`.
- **Библиотека подключения:** `gigachat` 0.2.4.
- **Файл вызова модели:** `rag.py` (`rag_answer`), `tools.py` (`run_agent`).
- **Промпты и инструменты:** промпт `prompts/system.txt`, база `knowledge/*.txt`, Tool `remaining`.

## 3. Реестр компонентов

| № | Компонент | Тип | Назначение | Версия | Расположение |
|---|---|---|---|---|---|
| 1 | Python | Среда выполнения | Запуск агента | 3.12.3 | `/usr/bin/python3` |
| 2 | gigachat | Библиотека | Работа с API GigaChat | 0.2.4 | `.venv` |
| 3 | python-dotenv | Библиотека | Чтение `.env` | 1.2.4 | `.venv` |
| 4 | httpx | Библиотека (зависимость) | HTTP-запросы | из состава gigachat | `.venv` |
| 5 | pydantic | Библиотека (зависимость) | Проверка данных | из состава gigachat | `.venv` |
| 6 | russian_trusted_root_ca.pem | Сертификат | Проверка TLS GigaChat | — | `certs` |
| 7 | knowledge/*.txt | Данные | Python, Git и Pandas | — | `knowledge` |
| 8 | prompts/system.txt | Промпт | Инструкция для GigaChat | — | `prompts` |
| 9 | main.py | Код | Точка входа, история и команды | — | `AI-Agent` |
| 10 | scikit-learn | Библиотека | TF-IDF и косинусное сходство | 1.10.0 | `.venv` |
| 11 | numpy | Библиотека | Массивы и расчёты | 2.5.5 | `.venv` |
| 12 | scipy | Библиотека | Разреженные матрицы | 1.18.1 | `.venv` |
| 13 | store.py | Код | Сборка SQLite из knowledge | — | `AI-Agent` |
| 14 | search.py | Код | TF-IDF-поиск top-3 | — | `AI-Agent` |
| 15 | rag.py | Код | RAG-запрос к GigaChat | — | `AI-Agent` |
| 16 | tools.py | Код | Выбор инструмента и remaining | — | `AI-Agent` |

## 4. Реестр файлов

| Файл / папка | Для чего нужен | С чем связан |
|---|---|---|
| `main.py` | Запуск, история, команды, вывод ответа | `tools.py`, `prompts/system.txt`, `.env` |
| `store.py` | Сборка SQLite из `knowledge/*.txt` | `knowledge/*.txt`, `knowledge_base.db` |
| `search.py` | TF-IDF-поиск top-3 | `knowledge_base.db` |
| `rag.py` | RAG-запрос к GigaChat | `search.py`, `prompts/system.txt` |
| `tools.py` | Выбор инструмента и `remaining` | `rag.py` |
| `knowledge_base.db` | SQLite-база чанков (не в Git) | `store.py`, `search.py` |
| `list_models.py` | Выводит список доступных моделей GigaChat | `main.py`, `.env` |
| `requirements.txt` | Список библиотек | `main.py` |
| `README.md` | Инструкция по установке и запуску | Весь проект |
| `.env.example` | Пример настроек без секретов | `main.py` |
| `.gitignore` | Исключение `.env`, `.venv`, кэша | Git |
| `certs/russian_trusted_root_ca.pem` | Корневой сертификат для HTTPS | `main.py` |
| `knowledge/*.txt` | Тексты для контекста GigaChat | `main.py` |
| `prompts/system.txt` | Системная инструкция модели | `main.py` |

## 5. Внешние сервисы и настройки

Агент использует GigaChat API. Настройки хранятся в `.env`:

- `GIGACHAT_CREDENTIALS` — ключ авторизации;
- `GIGACHAT_SCOPE` — версия API, `GIGACHAT_API_PERS`;
- `GIGACHAT_MODEL` — `GigaChat-2`;
- `GIGACHAT_CA_BUNDLE_FILE` — путь к сертификату.

Файл `.env` не публикуется. В репозитории есть только `.env.example` с пустым ключом.

## 6. Неустановленные сведения

- Точный тариф и лимиты запросов GigaChat не определены.
- Стоимость запросов не измерялась.
- История хранится в памяти до трёх пар; между запусками она не сохраняется, поэтому статистика по сессиям не собирается.

## Проверка безопасности

- Ключ хранится только в `.env` с правами `600`.
- `.env` исключён через `.gitignore`.
- В коде и README нет действующих ключей.
- Сертификат публичный, его можно хранить в репозитории.
- Остающийся риск: при случайной публикации ключа его нужно отозвать и заменить.

## Итог инвентаризации

Обнаружено 16 компонентов: среда Python, библиотека GigaChat, две вспомогательные библиотеки, сертификат, база знаний, промпт, основной код и файл зависимостей. Агент работает строго через GigaChat-2.
