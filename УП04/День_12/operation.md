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

Ввести вопрос, например `Что делает git commit?`. Ожидаемый результат: ответ GigaChat-2 на русском языке. Выход — `/exit`, `exit` или `выход`.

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

## 11. Собрать базу знаний и запустить RAG

Рабочая папка: `~/projects/ai-agent/УП01/AI-Agent`.

```bash
python store.py
```

Ожидаемый результат: `Записано фрагментов: 17`, затем поиск по введённому вопросу и источники.

В Docker:

```bash
touch knowledge_base.db
sudo docker compose run -T --rm --entrypoint python agent store.py
sudo docker compose run -T --rm agent < questions_rag.txt
```

`touch` создаёт пустой файл. Без него Docker может создать на месте базы каталог, и SQLite выдаст ошибку.

Ожидаемый результат: ответы с источниками `python_base.txt#…`, `python_lang.txt#…`, `git_base.txt#…`, `pandas_base.txt#…`; Tool `remaining` возвращает 700.0 на вопросе про 1000 и 300 ГБ.

## 12. База в Docker

`compose.yaml` монтирует `./knowledge_base.db` в `/app/knowledge_base.db`:

```yaml
volumes:
  - ./knowledge_base.db:/app/knowledge_base.db
```

Файл `knowledge_base.db` не входит в Git и Docker-образ. После изменения `knowledge/*.txt` выполните `python store.py` или команду `store.py` в контейнере, чтобы пересобрать базу.

## 13. Ограничения RAG

- TF-IDF ищет по словам, а не по смыслу.
- При отсутствии базы `store.py` нужно запустить заново.
- Ответы модели проверяйте по списку источников.
