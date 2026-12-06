import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from gigachat import GigaChat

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
)


def main():
    if CREDENTIALS == "":
        print("Ошибка: не задан GIGACHAT_CREDENTIALS в файле .env")
        return

    print("ИИ-агент «База знаний Ubuntu» на GigaChat")
    print("Модель: " + MODEL)
    print("Введите вопрос или «выход» для выхода.")

    with GigaChat(
        credentials=CREDENTIALS,
        scope=SCOPE,
        model=MODEL,
        ca_bundle_file=CA_FILE,
        timeout=60,
    ) as client:
        while True:
            try:
                question = input("\nВы: ").replace("\ufeff", "").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nДо свидания.")
                break

            if question.lower() in {"/exit", "exit", "/quit", "quit", "выход"}:
                print("До свидания.")
                break
            if question == "":
                print("Агент: ошибка, пустой запрос. Введите вопрос.")
                continue

            try:
                tool, answer, sources = run_agent(client, question)
                print("Инструмент:", tool)
                print(answer)
                print("Найденные источники:", sources)
                logging.info("Успех: %s", tool)
            except Exception as error:
                logging.error("Сбой: %s", type(error).__name__)
                print("Ошибка запроса. Проверьте настройки и сеть.")
                continue


if __name__ == "__main__":
    main()
