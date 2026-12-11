import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import ChatMessage

from prompts import SYSTEM_PROMPT
from tools import run_agent

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

CREDENTIALS = os.getenv("GIGACHAT_CREDENTIALS", "")
SCOPE = os.getenv("GIGACHAT_SCOPE", "GIGACHAT_API_PERS")
MODEL = os.getenv("GIGACHAT_MODEL", "GigaChat-2")
CA_SETTING = os.getenv("GIGACHAT_CA_BUNDLE_FILE", "certs/russian_trusted_root_ca.pem")
if os.path.isabs(CA_SETTING):
    CA_FILE = CA_SETTING
else:
    CA_FILE = str(BASE_DIR / CA_SETTING)

logging.basicConfig(
    filename=str(BASE_DIR / "agent.log"),
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    encoding="utf-8",
)


def main():
    if CREDENTIALS == "":
        print("Ошибка: не задан GIGACHAT_CREDENTIALS в файле .env")
        return

    messages = [ChatMessage(role="system", content=SYSTEM_PROMPT)]
    max_pairs = 3
    exchange_count = 0

    print("ИИ-помощник по Python, Git и Pandas на GigaChat")
    print("Модель:", MODEL)
    print("Команды: история, очистить, выход")

    with open(BASE_DIR / "chat_history.txt", "a", encoding="utf-8") as log:
        log.write("\n=== Новый запуск ===\n")

    logging.info("Запуск помощника")

    with GigaChat(
        credentials=CREDENTIALS,
        scope=SCOPE,
        model=MODEL,
        ca_bundle_file=CA_FILE,
        timeout=180,
    ) as client:
        while True:
            try:
                text = input("\nВы: ").replace("\ufeff", "").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nДо свидания.")
                break

            command = text.lower()

            if command in {"/exit", "exit", "/quit", "quit", "выход"}:
                print("До свидания.")
                break

            if text == "":
                print("Агент: ошибка, пустой запрос. Введите вопрос.")
                logging.warning("Пустой ввод")
                continue

            if command == "история":
                print("Сообщений в истории:", len(messages))
                for message in messages:
                    print(message.role)
                continue

            if command == "очистить":
                messages = [messages[0]]
                with open(BASE_DIR / "chat_history.txt", "a", encoding="utf-8") as log:
                    log.write("История текущего диалога очищена\n")
                print("История очищена.")
                continue

            try:
                tool, answer, sources = run_agent(client, text, messages)
                print("Инструмент:", tool)
                print(answer)
                print("Найденные источники:", sources)

                messages.append(ChatMessage(role="user", content=text))
                messages.append(ChatMessage(role="assistant", content=answer))
                exchange_count = exchange_count + 1

                if len(messages) > 1 + 2 * max_pairs:
                    messages = [messages[0]] + messages[-2 * max_pairs:]

                with open(BASE_DIR / "chat_history.txt", "a", encoding="utf-8") as log:
                    log.write("Пользователь: " + text + "\n")
                    log.write("Помощник: " + answer + "\n\n")

                print("Сообщений в истории:", len(messages))
                logging.info("Успех: %s", tool)
            except ValueError as error:
                logging.error("Сбой: %s", type(error).__name__)
                print("Ошибка:", error)
                continue
            except Exception as error:
                logging.error("Сбой: %s", type(error).__name__)
                print("Ошибка запроса. Проверьте настройки и сеть.")
                continue

    print("Успешных обменов за запуск:", exchange_count)


if __name__ == "__main__":
    main()
