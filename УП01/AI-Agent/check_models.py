import os
from pathlib import Path

from dotenv import load_dotenv
from gigachat import GigaChat

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

CA_SETTING = os.getenv("GIGACHAT_CA_BUNDLE_FILE", "certs/russian_trusted_root_ca.pem")
if os.path.isabs(CA_SETTING):
    CA_FILE = CA_SETTING
else:
    CA_FILE = str(BASE_DIR / CA_SETTING)

try:
    with GigaChat(
        credentials=os.getenv("GIGACHAT_CREDENTIALS"),
        scope=os.getenv("GIGACHAT_SCOPE"),
        ca_bundle_file=CA_FILE,
    ) as client:
        for model in client.get_models().data:
            print(model.id_)
except Exception as error:
    print("Ошибка:", type(error).__name__)
