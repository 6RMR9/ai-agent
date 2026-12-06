# Учебная практика УП.04

Материалы по настройке локальной среды Linux и развёртыванию ИИ-агента на GigaChat.

## Структура

```
УП01/
└── AI-Agent/          # ИИ-агент «База знаний Ubuntu» на GigaChat-2
УП04/
├── День_01/           # отчёт по Ubuntu Server, DOCX
├── День_02/           # сеть и HTTP-сервис, DOCX + report.txt
├── День_03/           # инвентаризация и аудит документации
├── День_04/           # приёмка и передача агента
└── День_05/           # развёртывание агента в Ubuntu Server
```

## Агент

Агент отправляет вопрос и базу знаний в GigaChat-2 и выводит ответ модели. Работает строго на GigaChat, локального режима нет.

- модель: `GigaChat-2`;
- scope: `GIGACHAT_API_PERS`;
- библиотека: `gigachat` 0.2.4;
- сертификат: `certs/russian_trusted_root_ca.pem`.

Инструкция: `УП01/AI-Agent/README.md`.

## Запуск агента

```bash
cd УП01/AI-Agent
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
nano .env
python main.py
```

## Безопасность

Файлы `.env`, `.venv`, ключи и пароли в репозиторий не добавляются. В `.env.example` ключ пустой.
