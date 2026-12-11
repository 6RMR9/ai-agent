# УП.04 · Учебная практика

> Ubuntu Server · Docker · GigaChat · SQLite / TF-IDF / RAG

![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04_LTS-E95420?logo=ubuntu&logoColor=white&style=flat-square)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white&style=flat-square)
![Docker](https://img.shields.io/badge/Docker-29.10.1-2496ED?logo=docker&logoColor=white&style=flat-square)
![GigaChat](https://img.shields.io/badge/GigaChat-2-1F4E79?style=flat-square)
![Days](https://img.shields.io/badge/16_days-2E75B6?style=flat-square)

Практика от первого входа в Linux до готового ИИ-агента с базой знаний, Docker и полным комплектом эксплуатационной документации.

## Коротко

- **16 дней:** Ubuntu Server, сеть, Docker, Compose, резервирование, документация, обновление и откат.
- **Агент:** 6 документов и 17 чанков в SQLite, TF-IDF, RAG, Tool `remaining` и история чата.
- **Проверено:** ответы с источниками, Tool `700.0`, пустой ввод, отрицательные числа, сбой API, откат образа.
- **Безопасность:** `.env`, ключи, база и журналы в репозиторий не попадают.

## Стек

| Компонент | Версия / значение |
|---|---|
| Ubuntu Server | 24.04.1 LTS |
| Python | 3.12.3, в образе — 3.12.16 |
| Docker Engine | 29.10.1 |
| Docker Compose | v5.8.1 |
| Модель | GigaChat-2, scope `GIGACHAT_API_PERS` |
| Библиотеки | `gigachat` 0.2.4, `python-dotenv` 1.2.4, `scikit-learn` 1.10.0 |
| Git | 2.43.0 |

## Структура

<details>
<summary>Показать структуру репозитория</summary>

```text
УП01/
└── AI-Agent/          # агент: RAG, SQLite, Docker, Compose
УП04/
├── День_01–02/        # DOCX-отчёты со скриншотами
├── День_03–06/        # аудит, приёмка, развёртывание, Docker
├── День_07–10/        # Dockerfile, Compose, испытания
├── День_11–14/        # резервное копирование и документация
└── День_15–16/        # обновление, испытания, откат
```

</details>

## Дни и результаты

| № | Тема | Материалы |
|---|---|---|
| 1 | Первый запуск Ubuntu Server | [DOCX-отчёт](УП04/День_01/Баулин_УП04_Практика1.docx), 71 скриншот |
| 2 | Сеть и HTTP-сервис | [DOCX-отчёт](УП04/День_02/Баулин_УП04_Практика2.docx), [report.txt](УП04/День_02/report.txt) |
| 3 | Инвентаризация агента | [DOCX-отчёт](УП04/День_03/Баулин_УП04_Практика3.docx) · [inventory](УП04/День_03/inventory.md), [dependencies](УП04/День_03/dependencies.md), [audit](УП04/День_03/documentation_audit.md) |
| 4 | Приёмка и передача | [DOCX-отчёт](УП04/День_04/Баулин_УП04_Практика4.docx) · [environment](УП04/День_04/environment_check.md), [tests](УП04/День_04/acceptance_tests.md), [act](УП04/День_04/acceptance_act.md) |
| 5 | Развёртывание в Ubuntu | [DOCX-отчёт](УП04/День_05/Баулин_УП04_Практика5.docx) · [installation](УП04/День_05/installation.md), [deployment](УП04/День_05/deployment.md), [GPU](УП04/День_05/gpu_check.md) |
| 6 | Docker | [DOCX-отчёт](УП04/День_06/Баулин_УП04_Практика6.docx) · [installation](УП04/День_06/docker_installation.md), [containers](УП04/День_06/containers.md), [troubleshooting](УП04/День_06/troubleshooting.md) |
| 7 | Dockerfile агента | [DOCX-отчёт](УП04/День_07/Баулин_УП04_Практика7.docx) · [README](УП04/День_07/README.md), [Dockerfile](УП01/AI-Agent/Dockerfile) |
| 8 | Запуск и испытания | [DOCX-отчёт](УП04/День_08/Баулин_УП04_Практика8.docx) · [README](УП04/День_08/README.md) |
| 9 | Docker Compose | [DOCX-отчёт](УП04/День_09/Баулин_УП04_Практика9.docx) · [README](УП04/День_09/README.md), [compose.yaml](УП01/AI-Agent/compose.yaml) |
| 10 | Диагностика | [DOCX-отчёт](УП04/День_10/Баулин_УП04_Практика10.docx) · [README](УП04/День_10/README.md) |
| 11 | Резервное копирование | [DOCX-отчёт](УП04/День_11/Баулин_УП04_Практика11.docx) · [README](УП04/День_11/README.md) |
| 12 | Эксплуатация | [DOCX-отчёт](УП04/День_12/Баулин_УП04_Практика12.docx) · [passport](УП04/День_12/passport.md), [operation](УП04/День_12/operation.md), [recovery](УП04/День_12/recovery.md), [troubleshooting](УП04/День_12/troubleshooting.md) |
| 13 | Техническое описание | [DOCX-отчёт](УП04/День_13/Баулин_УП04_Практика13.docx) · [technical](УП04/День_13/technical.md), [admin](УП04/День_13/admin.md) |
| 14 | Пользователь и сопровождение | [DOCX-отчёт](УП04/День_14/Баулин_УП04_Практика14.docx) · [user](УП04/День_14/user.md), [maintenance](УП04/День_14/maintenance.md), [verification](УП04/День_14/verification.md) |
| 15 | Обновление | [DOCX-отчёт](УП04/День_15/Баулин_УП04_Практика15.docx) · [README](УП04/День_15/README.md), [report](УП04/День_15/report.md), [versions-before](УП04/День_15/versions-before.txt) |
| 16 | Испытания и откат | [DOCX-отчёт](УП04/День_16/Баулин_УП04_Практика16.docx) · [README](УП04/День_16/README.md), [versions-after](УП04/День_16/versions-after.txt), [diff](УП04/День_16/versions.diff) |

## Агент

**ИИ-помощник по Python, Git и Pandas** отвечает на вопросы по Python, Git и Pandas, ищет фрагменты в SQLite и показывает источники.

| Параметр | Значение |
|---|---|
| Модель | GigaChat-2, поставщик — Сбер |
| API | `api.giga.chat`, scope `GIGACHAT_API_PERS` |
| Библиотеки | `gigachat` 0.2.4, `python-dotenv` 1.2.4, `scikit-learn` 1.10.0 |
| Сертификат | `certs/russian_trusted_root_ca.pem` |
| Точка входа | `main.py` |
| Контейнер | `Dockerfile`, `.dockerignore`, `compose.yaml` |

Ключевые документы: [паспорт](УП04/День_12/passport.md) · [пользователь](УП04/День_14/user.md) · [администратор](УП04/День_13/admin.md) · [сопровождение](УП04/День_14/maintenance.md) · [README агента](УП01/AI-Agent/README.md).

### Локальный запуск

```bash
cd УП01/AI-Agent
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
nano .env
python store.py
python main.py
```

### Docker

```bash
sudo docker build -t my-ai-agent:1.0 .
touch knowledge_base.db
sudo docker run -it --name my-ai-run --env-file .env \
  -v "$PWD/knowledge_base.db:/app/knowledge_base.db" \
  my-ai-agent:1.0
```

### Docker Compose

```bash
touch knowledge_base.db
sudo docker compose build
sudo docker compose run --rm --entrypoint python agent store.py
sudo docker compose run --rm agent
```

Выход из агента: `/exit`, `exit`, `quit`, `выход`.

## Конфигурация

Переменные в `.env`:

- `GIGACHAT_CREDENTIALS` — ключ авторизации;
- `GIGACHAT_SCOPE` — `GIGACHAT_API_PERS`;
- `GIGACHAT_MODEL` — `GigaChat-2`;
- `GIGACHAT_CA_BUNDLE_FILE` — путь к сертификату.

Файл `.env` не публикуется. В репозитории есть только `.env.example` с пустым ключом.

## Ветки

| Ветка | Назначение |
|---|---|
| [`main`](https://github.com/6RMR9/ai-agent/tree/main) | финальная версия |
| [`update-test`](https://github.com/6RMR9/ai-agent/tree/update-test) | обновление `python-dotenv` 1.0.1 → 1.2.4 и испытания |
| [`final-practice`](https://github.com/6RMR9/ai-agent/tree/final-practice) | рабочая версия до обновления |

## Проверки

```bash
python -m pip check
sudo docker compose config --quiet
sudo docker compose run --rm --no-deps --entrypoint python agent -m pip check
sudo docker images my-ai-agent
```

Ожидаемый результат: `No broken requirements found`, конфигурация Compose без ошибок, образ `my-ai-agent:1.0` присутствует.

## Безопасность

- `.env`, `.venv`, ключи и пароли в Git не добавляются.
- Публичный сертификат Russian Trusted Root CA не является секретом.
- Архивы с секретами не публикуются.
- При случайной публикации ключа его нужно отозвать и заменить.
- `docker compose down -v` и массовая очистка Docker не используются.

## Ограничения

- Без ключа GigaChat агент не запускается.
- TF-IDF ищет по словам, а не по смыслу.
- История диалога между запусками не сохраняется.
- Ответы модели нужно проверять по источникам.
- GPU не требуется: модель работает через API.
