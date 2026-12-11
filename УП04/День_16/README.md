# День 16. Испытания и откат

## Версии после обновления

Файл `versions-after.txt`: `gigachat==0.2.4`, `python-dotenv==1.2.4`, `httpx==0.29.0`, `pydantic==2.14.4` и транзитивные пакеты. Отличается только строка `python-dotenv` (было 1.0.1). Полный diff — `versions.diff`.

## Пять испытаний

| № | Проверка | Ожидание | Факт | Статус |
|---|---|---|---|---|
| 1 | Обычный запрос `Что делает git commit?` | Ответ по теме | Ответ про git commit, источник `git_base.txt#1` | Пройден |
| 2 | Уточняющий запрос про venv | Ответ с командой | `python3 -m venv .venv`, активация | Пройден |
| 3 | Некорректный ввод: пустая строка | Сообщение, без падения | «Агент: ошибка, пустой запрос. Введите вопрос.» | Пройден |
| 4 | Повторный запуск после пересборки | Агент снова отвечает | Ответ на git commit, venv и groupby получен, база сохранилась | Пройден |
| 5 | `pip check` в образе | Нет конфликтов | `No broken requirements found.` | Пройден |

Дополнительно проверены RAG-ответ с источниками и Tool `remaining` → `700.0`.

## Проверка отката

- Старый образ: `my-ai-agent:before-update` (`python-dotenv` 1.0.1, ID `c8c40e2c97b0`).
- Новый образ: `my-ai-agent:after-update` (`python-dotenv` 1.2.4, ID `0759dc775202`).

```bash
sudo docker image tag my-ai-agent:1.0 my-ai-agent:after-update
sudo docker image tag my-ai-agent:before-update my-ai-agent:1.0
sudo docker compose run -T --rm agent < questions.txt
sudo docker image tag my-ai-agent:after-update my-ai-agent:1.0
sudo docker compose run -T --rm agent < questions.txt
sudo docker images my-ai-agent
```

Результат: старый образ ответил на git commit, venv и groupby; новый образ после возврата тега также ответил. Итоговый тег `my-ai-agent:1.0` указывает на `after-update` (ID `0759dc775202`).

## Ошибки и исправления

- Первая попытка обновления была ошибочной: `gigachat` 0.2.4 понижалась до 0.2.3, хотя 0.2.4 — последняя версия. Ошибка исправлена: `gigachat` возвращён на 0.2.4, обновлена `python-dotenv` до 1.2.4.
- `unknown flag: --no-build` — в Docker Compose v5.8.1 у `run` нет этого флага. Вместо него тег `my-ai-agent:1.0` переключался на нужный образ, затем выполнялся `run`.
- Первая папка резервной копии через `mktemp` не находилась; использована `~/up04-backup-day15`.
- При проверке модели GigaChat-3-Lightning ответила; для финальной версии оставлена GigaChat-2.

## Итоговая рабочая версия

- `gigachat` 0.2.4.
- `python-dotenv` 1.2.4.
- Модель GigaChat-2.
- Образ `my-ai-agent:1.0` = `after-update` (`0759dc775202`).
- RAG, Tool, пустой ввод, отрицательное число и сбой API проверены.
- Резервная копия `~/up04-backup-day15` сохранена.

## Публикация

- `main` — финальная версия: https://github.com/6RMR9/ai-agent/tree/main
- `update-test` — ветка обновления: https://github.com/6RMR9/ai-agent/tree/update-test
- `final-practice` — рабочая версия до обновления: https://github.com/6RMR9/ai-agent/tree/final-practice

## Вывод

Обновление `python-dotenv` выполнено и проверено. Откат на прежний образ работает. Финальная версия — `gigachat` 0.2.4 и `python-dotenv` 1.2.4 с моделью GigaChat-2; документация обновлена.
