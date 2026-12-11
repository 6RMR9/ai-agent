import sqlite3
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parent
DB = ROOT / "knowledge_base.db"


def load_chunks():
    if not DB.exists():
        raise ValueError("База не создана. Запустите python store.py")

    try:
        with sqlite3.connect(str(DB)) as db:
            rows = db.execute(
                "SELECT source, chunk_id, content FROM chunks"
            ).fetchall()
    except sqlite3.OperationalError as error:
        raise ValueError("Нет таблицы chunks. Запустите python store.py") from error

    if not rows:
        raise ValueError("База пуста. Запустите python store.py")

    return [
        {"source": source, "chunk_id": str(chunk_id), "text": content}
        for source, chunk_id, content in rows
    ]


def search(question, k=3):
    chunks = load_chunks()
    texts = [chunk["text"] for chunk in chunks]
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(texts)
    question_vector = vectorizer.transform([question])
    scores = cosine_similarity(question_vector, matrix)[0]

    indexes = sorted(range(len(scores)), key=lambda index: scores[index], reverse=True)
    results = []

    for index in indexes[:k]:
        if scores[index] <= 0:
            continue
        chunk = chunks[index]
        results.append({
            "score": float(scores[index]),
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "text": chunk["text"],
        })

    return results
