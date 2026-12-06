import os
from pathlib import Path

from dotenv import load_dotenv
from gigachat import GigaChat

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


def load_text(path):
    # Читаем текстовый файл целиком
    with open(path, "r", encoding="utf-8") as file:
        return file.read().strip()


def ask_gigachat(client, question, system_prompt):
    # Отправляем вопрос в GigaChat вместе с базой знаний
    response = client.chat.create({
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ],
        "temperature": 0.0,
    })
    return response.messages[0].content[0].text


def main():
    if CREDENTIALS == "":
        print("Ошибка: не задан GIGACHAT_CREDENTIALS в файле .env")
        return

    system_prompt = load_text(BASE_DIR / "prompts" / "system.txt")
    knowledge = load_text(BASE_DIR / "data" / "knowledge.txt")
    full_prompt = system_prompt + "\n\nБаза знаний:\n" + knowledge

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
                answer = ask_gigachat(client, question, full_prompt)
                print("Агент: " + answer)
            except Exception as error:
                print("Агент: ошибка GigaChat: " + str(error))


if __name__ == "__main__":
    main()
