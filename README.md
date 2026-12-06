# Учебная практика УП.04

Материалы по настройке Linux, контейнеризации и эксплуатации ИИ-агента на GigaChat.

## Структура

```
УП01/
└── AI-Agent/          # агент на GigaChat-2, Dockerfile, compose.yaml
УП04/
├── День_01/           # Ubuntu Server, DOCX-отчёт
├── День_02/           # сеть и HTTP-сервис, DOCX и report.txt
├── День_03/           # инвентаризация и аудит
├── День_04/           # приёмка и передача
├── День_05/           # развёртывание в Ubuntu
├── День_06/           # Docker: установка и контейнеры
├── День_07/           # Dockerfile агента
├── День_08/           # запуск и испытания в контейнере
├── День_09/           # Docker Compose
├── День_10/           # диагностика и испытания
├── День_11/           # резервная копия и восстановление
├── День_12/           # эксплуатационная документация
├── День_13/           # техническое описание и администрирование
└── День_14/           # пользователь и сопровождение
```

## Агент

- модель: `GigaChat-2`, scope `GIGACHAT_API_PERS`;
- библиотека: `gigachat` 0.2.4;
- сертификат: `certs/russian_trusted_root_ca.pem`;
- запуск в Docker: `Dockerfile`, `.dockerignore`, `compose.yaml`.

Инструкция: `УП01/AI-Agent/README.md`.

## Быстрый запуск

```bash
cd УП01/AI-Agent
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
nano .env
python main.py
```

Или в Docker:

```bash
sudo docker compose build
sudo docker compose run --rm agent
```

Выход: `/exit`, `exit`, `quit`, `выход`.

## Безопасность

Файлы `.env`, `.venv`, ключи и пароли в репозиторий не добавляются. В `.env.example` ключ пустой. Архивы с секретами не публикуются.
