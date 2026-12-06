from dotenv import load_dotenv
from gigachat import GigaChat

load_dotenv(override=True)

with GigaChat() as client:
    for model in client.get_models().data:
        print(model.id_)
