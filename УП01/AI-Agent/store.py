import json
import math
import re
import sqlite3
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "knowledge_base.db"
MODEL = "tf-idf-v1"


def words(text):
    return re.findall(r"\w+", text.lower())


def weights(texts):
    counts = Counter()
    for text in texts:
        counts.update(set(words(text)))
    return {
        word: 1 + math.log((1 + len(texts)) / (1 + count))
        for word, count in counts.items()
    }


def vector(text, idf):
    counts = Counter(words(text))
    return {word: count * idf[word] for word, count in counts.items() if word in idf}


def build():
    parts = []
    for path in sorted((ROOT / "knowledge").glob("*.txt")):
        tokens = path.read_text(encoding="utf-8").split()
        for start in range(0, len(tokens), 60):
            text = " ".join(tokens[start:start + 80])
            parts.append((f"{path.name}#{start // 60 + 1}", text))
    if not parts:
        raise ValueError("Нет документов")
    idf = weights([text for source, text in parts])
    rows = [
        (source, text, json.dumps(vector(text, idf), ensure_ascii=False), MODEL)
        for source, text in parts
    ]
    with sqlite3.connect(str(DB)) as db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS chunks ("
            "id INTEGER PRIMARY KEY, source TEXT NOT NULL UNIQUE, "
            "content TEXT NOT NULL, embedding TEXT NOT NULL, "
            "model TEXT NOT NULL)"
        )
        db.execute("DELETE FROM chunks")
        db.executemany(
            "INSERT INTO chunks (source, content, embedding, model) VALUES (?, ?, ?, ?)",
            rows,
        )
    print("Записано фрагментов:", len(rows))


def cosine(a, b):
    norm = math.sqrt(sum(x * x for x in a.values()) * sum(y * y for y in b.values()))
    return sum(x * b.get(word, 0) for word, x in a.items()) / norm if norm else 0.0


def search(question, k=3):
    if not DB.exists():
        raise ValueError("База не создана. Запустите python store.py")
    try:
        with sqlite3.connect(str(DB)) as db:
            rows = db.execute(
                "SELECT source, content, embedding FROM chunks WHERE model=?", (MODEL,)
            ).fetchall()
    except sqlite3.OperationalError as error:
        raise ValueError("Нет таблицы chunks. Запустите python store.py") from error
    q = vector(question, weights([text for source, text, embedding in rows]))
    hits = [(cosine(q, json.loads(embedding)), source, text) for source, text, embedding in rows]
    return sorted([hit for hit in hits if hit[0] > 0], reverse=True)[:k]


if __name__ == "__main__":
    build()
    for score, source, text in search(input("Вопрос: ")):
        print(round(score, 3), source, text[:120])
