import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "knowledge_base.db"
KNOWLEDGE = ROOT / "knowledge"
MODEL = "tf-idf-v1"
CHUNK_SIZE = 300
OVERLAP = 50
MIN_LENGTH = 100


def split_text(text, chunk_size=CHUNK_SIZE, overlap=OVERLAP):
    if chunk_size <= 0:
        raise ValueError("chunk_size должен быть больше нуля")
    if overlap < 0:
        raise ValueError("overlap не может быть отрицательным")
    if overlap >= chunk_size:
        raise ValueError("overlap должен быть меньше chunk_size")

    step = chunk_size - overlap
    chunks = []

    for start in range(0, len(text), step):
        chunk = text[start:start + chunk_size].strip()
        if chunk == "":
            continue
        if len(chunk) < MIN_LENGTH and start > 0:
            continue
        chunks.append(chunk)
        if start + chunk_size >= len(text):
            break

    return chunks


def build():
    files = sorted(KNOWLEDGE.glob("*.txt"))
    rows = []

    for path in files:
        text = path.read_text(encoding="utf-8")
        chunks = split_text(text)
        for chunk_id, chunk in enumerate(chunks, start=1):
            rows.append((path.name, chunk_id, chunk, MODEL))
        print(path.name, "чанков:", len(chunks))

    if not rows:
        raise ValueError("Нет документов в папке knowledge")

    with sqlite3.connect(str(DB)) as db:
        db.execute("DROP TABLE IF EXISTS chunks")
        db.execute(
            "CREATE TABLE IF NOT EXISTS chunks ("
            "id INTEGER PRIMARY KEY, "
            "source TEXT NOT NULL, "
            "chunk_id INTEGER NOT NULL, "
            "content TEXT NOT NULL, "
            "model TEXT NOT NULL, "
            "UNIQUE(source, chunk_id))"
        )
        db.execute("DELETE FROM chunks")
        db.executemany(
            "INSERT INTO chunks (source, chunk_id, content, model) VALUES (?, ?, ?, ?)",
            rows,
        )

    with open(ROOT / "chunks_summary.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["source", "chunk_id", "length"])
        for source, chunk_id, content, model in rows:
            writer.writerow([source, chunk_id, len(content)])

    print("Документов:", len(files))
    print("Записано фрагментов:", len(rows))
    print("Сводка сохранена в chunks_summary.csv")


if __name__ == "__main__":
    build()
