import json
import math
import re

from rag import ask, rag_answer


def remaining(a, b):
    return round(float(a) - float(b), 2)


def parse_json(text):
    text = text.strip()
    if text.startswith("```"):
        parts = text.split("```")
        if len(parts) >= 2:
            text = parts[1]
        if text.startswith("json"):
            text = text[4:]
    return json.loads(text.strip())


def run_agent(client, question, messages):
    numbers = [float(value) for value in re.findall(r"-?\d+(?:\.\d+)?", question)]
    rules = (
        "Выбери инструмент. Если явно просят посчитать остаток свободного места "
        "и даны оба числа, верни {\"tool\":\"remaining\",\"a\":1000,\"b\":300} "
        "с числами пользователя. Иначе верни {\"tool\":\"search\"}. "
        "Только JSON без Markdown."
    )
    call = parse_json(ask(client, rules, question))

    if not isinstance(call, dict):
        raise ValueError("Ожидался объект JSON")

    tool = call.get("tool")

    if tool == "search":
        answer, sources = rag_answer(client, question, messages)
        return "search", answer, sources

    if tool == "remaining":
        if len(numbers) >= 2:
            a, b = numbers[0], numbers[1]
        else:
            a, b = call.get("a"), call.get("b")
        if any(
            type(value) not in (int, float)
            or not math.isfinite(value)
            or not 0 <= value <= 1e9
            for value in (a, b)
        ):
            raise ValueError("Некорректные числа")
        return "remaining", str(remaining(a, b)), []

    raise ValueError("Неизвестный инструмент")
