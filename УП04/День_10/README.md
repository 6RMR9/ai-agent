# День 10. Диагностика и испытания

## Четыре испытания

| № | Проверка | Ожидание | Факт | Статус |
|---|---|---|---|---|
| 1 | Основной запрос `Что делает git commit?` | Ответ по теме | Ответ про git commit | Пройден |
| 2 | Некорректный ввод: пустая строка | Понятное сообщение, программа продолжает работу | «Агент: ошибка, пустой запрос. Введите вопрос.» | Пройден |
| 3 | Повторный запуск `sudo docker compose run --rm agent` | Новый контейнер снова отвечает | Ответ на вопрос про venv получен | Пройден |
| 4 | Ошибка YAML: `build: [ . ]` | `config --quiet` отклоняет файл | `services.agent.build must be a string` | Пройден |

## Проверка ошибочной конфигурации

```bash
cp compose.yaml compose.test.yaml
```

В тестовой копии строка `build: .` заменена на `build: [ . ]`.

```bash
sudo docker compose -f compose.test.yaml config --quiet
```

Фактическая ошибка:

```text
validating /home/fear/projects/ai-agent/УП01/AI-Agent/compose.test.yaml:
services.agent.build must be a string
```

Тестовая копия удалена, исходный `compose.yaml` снова проходит проверку:

```bash
rm compose.test.yaml
sudo docker compose config --quiet
```

## Python и зависимости в образе

```bash
sudo docker compose run --rm --no-deps --entrypoint python agent --version
sudo docker compose run --rm --no-deps --entrypoint python agent -m pip check
```

Результат:

```text
Python 3.12.16
No broken requirements found.
```

## Обнаруженные проблемы и исправления

- На Дне 7–8 первая версия `CMD` в Dockerfile была с потерей кавычки, контейнер завершался с `/bin/sh: 1: [python,: not found`. Исправлено на `CMD ["python","main.py"]`, образ пересобран.
- При `docker compose run --rm` список `compose ps -a` пуст — это ожидаемое поведение, контейнер удаляется после выхода.
- Ошибка YAML воспроизведена намеренно и не затрагивает рабочий `compose.yaml`.

## Вывод

Агент готов к эксплуатации в контейнере: Compose собирает и запускает сервис, GigaChat-2 отвечает, пустой ввод обрабатывается, конфигурация проверяется до запуска. Секреты передаются через `.env` и не публикуются.
