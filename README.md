# Учебная практика УП.04

Материалы по настройке Ubuntu Server, контейнеризации и эксплуатации ИИ-агента на GigaChat.
Практика охватывает 16 дней: от первого входа в Linux до полного комплекта документации для сопровождения агента.

## Стек

- Ubuntu Server 24.04.1 LTS;
- Python 3.12.3 (в образе — 3.12.16);
- Docker Engine 29.10.1, Docker Compose v5.8.1;
- GigaChat-2, scope `GIGACHAT_API_PERS`;
- библиотеки `gigachat` 0.2.4 и `python-dotenv` 1.2.4;
- Git 2.43.0.

## Структура

```text
УП01/
└── AI-Agent/              # агент на GigaChat-2, Dockerfile, compose.yaml
УП04/
├── День_01/               # Ubuntu Server, DOCX-отчёт
├── День_02/               # сеть и HTTP-сервис, DOCX и report.txt
├── День_03/               # инвентаризация и аудит документации
├── День_04/               # приёмка и передача агента
├── День_05/               # развёртывание агента в Ubuntu
├── День_06/               # Docker: установка и контейнеры
├── День_07/               # Dockerfile агента
├── День_08/               # запуск и испытания в контейнере
├── День_09/               # Docker Compose
├── День_10/               # диагностика и испытания
├── День_11/               # резервная копия и восстановление
├── День_12/               # эксплуатационная документация
├── День_13/               # техническое описание и администрирование
├── День_14/               # пользователь и сопровождение
├── День_15/               # исходные версии и обновление
└── День_16/               # испытания и откат
```

## Дни и результаты

| День | Тема | Результат |
|---|---|---|
| 1 | Первый запуск Ubuntu Server | [DOCX-отчёт](УП04/День_01/Баулин_УП04_Практика1.docx), 71 скриншот |
| 2 | Сеть, Python и HTTP-сервис | [DOCX-отчёт](УП04/День_02/Баулин_УП04_Практика2.docx), [report.txt](УП04/День_02/report.txt) |
| 3 | Инвентаризация ИИ-агента | [inventory](УП04/День_03/inventory.md), [dependencies](УП04/День_03/dependencies.md), [audit](УП04/День_03/documentation_audit.md), [tests](УП04/День_03/test_results.md), [conclusion](УП04/День_03/conclusion.md) |
| 4 | Приёмка и передача | [environment](УП04/День_04/environment_check.md), [tests](УП04/День_04/acceptance_tests.md), [defects](УП04/День_04/defect_register.md), [handover](УП04/День_04/handover.md), [act](УП04/День_04/acceptance_act.md) |
| 5 | Развёртывание в Ubuntu | [environment](УП04/День_05/environment.md), [installation](УП04/День_05/installation.md), [deployment](УП04/День_05/deployment.md), [GPU](УП04/День_05/gpu_check.md), [conclusion](УП04/День_05/conclusion.md) |
| 6 | Docker: установка и контейнеры | [environment](УП04/День_06/environment.md), [installation](УП04/День_06/docker_installation.md), [containers](УП04/День_06/containers.md), [troubleshooting](УП04/День_06/troubleshooting.md), [conclusion](УП04/День_06/conclusion.md) |
| 7 | Dockerfile агента | [README](УП04/День_07/README.md), [Dockerfile](УП01/AI-Agent/Dockerfile) |
| 8 | Запуск и испытания | [README](УП04/День_08/README.md) |
| 9 | Docker Compose | [README](УП04/День_09/README.md), [compose.yaml](УП01/AI-Agent/compose.yaml) |
| 10 | Диагностика и испытания | [README](УП04/День_10/README.md) |
| 11 | Резервная копия и восстановление | [README](УП04/День_11/README.md) |
| 12 | Эксплуатационная документация | [passport](УП04/День_12/passport.md), [operation](УП04/День_12/operation.md), [recovery](УП04/День_12/recovery.md), [troubleshooting](УП04/День_12/troubleshooting.md) |
| 13 | Техническое описание и администрирование | [technical](УП04/День_13/technical.md), [admin](УП04/День_13/admin.md) |
| 14 | Пользователь и сопровождение | [user](УП04/День_14/user.md), [maintenance](УП04/День_14/maintenance.md), [verification](УП04/День_14/verification.md) |
| 15 | Исходные версии и обновление | [README](УП04/День_15/README.md), [report](УП04/День_15/report.md), [versions-before](УП04/День_15/versions-before.txt) |
| 16 | Испытания и откат | [README](УП04/День_16/README.md), [versions-after](УП04/День_16/versions-after.txt), [diff](УП04/День_16/versions.diff) |

## Агент

**AI-агент «База знаний Ubuntu»** отвечает на вопросы об Ubuntu Server, сети и Python-окружении.

- **Модель:** GigaChat-2, поставщик — Сбер.
- **API:** `api.giga.chat`, scope `GIGACHAT_API_PERS`.
- **Библиотека:** `gigachat` 0.2.4, `python-dotenv` 1.2.4.
- **Сертификат:** `certs/russian_trusted_root_ca.pem`.
- **Точка входа:** `main.py`.
- **Контейнер:** `Dockerfile`, `.dockerignore`, `compose.yaml`.
- **Подробная инструкция:** [README агента](УП01/AI-Agent/README.md).

### Локальный запуск

```bash
cd УП01/AI-Agent
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
nano .env
python main.py
```

### Запуск в Docker

```bash
sudo docker build -t my-ai-agent:1.0 .
touch knowledge_base.db
sudo docker run -it --name my-ai-run --env-file .env \
  -v "$PWD/knowledge_base.db:/app/knowledge_base.db" \
  my-ai-agent:1.0
```

### Запуск через Compose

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

- `main` — финальная версия;
- `update-test` — обновление `python-dotenv` 1.0.1 → 1.2.4 и испытания;
- `final-practice` — рабочая версия до обновления.

Ссылки: [main](https://github.com/6RMR9/ai-agent/tree/main), [update-test](https://github.com/6RMR9/ai-agent/tree/update-test), [final-practice](https://github.com/6RMR9/ai-agent/tree/final-practice).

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
- Публичный сертификат Russian Trusted Root CA хранится в `certs/` и не является секретом.
- Архивы с секретами не публикуются.
- При случайной публикации ключа его нужно отозвать и заменить.
- `docker compose down -v` и массовая очистка Docker не используются.

## Ограничения

- Без ключа GigaChat агент не запускается.
- История диалога не сохраняется между запусками.
- Ответы модели могут содержать неточности, команды нужно проверять.
- GPU не требуется: модель работает через API.
- Внешний API зависит от сети и срока действия ключа.
