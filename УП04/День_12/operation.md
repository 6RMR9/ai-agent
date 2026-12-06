# Инструкция эксплуатации

Все команды выполняются в Ubuntu Server. Рабочая папка указана для каждого шага.

## 1. Получить проект

```bash
cd ~/projects
git clone https://github.com/6RMR9/ai-agent.git
cd ai-agent/УП01/AI-Agent
pwd
```

Ожидаемый результат: каталог `/home/fear/projects/ai-agent/УП01/AI-Agent`, в нём `main.py`, `Dockerfile`, `compose.yaml`.

## 2. Проверить Docker и Compose

```bash
docker --version
sudo systemctl status docker --no-pager
sudo docker compose version
```

Ожидаемый результат: версия Docker 29.x, служба `active (running)`, Compose v5.x.

## 3. Создать локальный .env

```bash
cp .env.example .env
nano .env
chmod 600 .env
```

Заполнить `GIGACHAT_CREDENTIALS`, оставить `GIGACHAT_SCOPE=GIGACHAT_API_PERS` и `GIGACHAT_MODEL=GigaChat-2`. Файл `.env` не публиковать.

Ожидаемый результат: `.env` существует, права `-rw-------`.

## 4. Проверить сертификат

```bash
ls -la certs/russian_trusted_root_ca.pem
```

Ожидаемый результат: файл существует, путь совпадает с `GIGACHAT_CA_BUNDLE_FILE`.

## 5. Собрать образ

```bash
sudo docker compose config --quiet
sudo docker compose build
```

Ожидаемый результат: `config` без вывода, сборка завершается строкой `Image my-ai-agent:1.0 Built`.

## 6. Запустить агента

```bash
sudo docker compose run --rm agent
```

Ввести вопрос, например `What is DNS?`. Ожидаемый результат: ответ GigaChat-2 на русском языке. Выход — `/exit`, `exit` или `выход`.

## 7. Остановить и удалить контейнеры

```bash
sudo docker compose down
sudo docker compose ps -a
```

Ожидаемый результат: сеть проекта удалена, список контейнеров пуст. Образ сохраняется.

## 8. Пересобрать после изменения кода

```bash
sudo docker compose build
sudo docker compose run --rm agent
```

Ожидаемый результат: новый образ и работающий агент.

## 9. Проверить зависимости

```bash
sudo docker compose run --rm --no-deps --entrypoint python agent -m pip check
```

Ожидаемый результат: `No broken requirements found.`

## 10. Резервная копия и восстановление

См. `recovery.md`. Кратко: `git archive` → `tar -xzf` в отдельный каталог → скопировать `.env` локально → `docker compose -p ... build/run`.
