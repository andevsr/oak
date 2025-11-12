import sqlite3
from datetime import datetime
import numpy as np
from sentence_transformers import SentenceTransformer

class Memory:
    def __init__(self, db_path="data/thoughts.db"):
        self.conn = sqlite3.connect(db_path)
        self._create_table()
        self.model = SentenceTransformer("all-MiniLM-L6-v2")  # small, fast embedding model

    def _create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS thoughts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            embedding BLOB,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    def _embed(self, text: str):
        """Convert text into a numerical vector (embedding)."""
        vector = self.model.encode([text])[0]
        return vector.tobytes()

    def add_thought(self, text: str):
        embedding = self._embed(text)
        query = "INSERT INTO thoughts (text, embedding, created_at) VALUES (?, ?, ?)"
        self.conn.execute(query, (text, embedding, datetime.now()))
        self.conn.commit()

    def get_all_thoughts(self):
        cursor = self.conn.execute("SELECT id, text, created_at FROM thoughts ORDER BY created_at DESC")
        return cursor.fetchall()

    def search_semantic(self, query_text: str, top_k=3):
        """Find most semantically similar thoughts."""
        query_vec = self.model.encode([query_text])[0]
        cursor = self.conn.execute("SELECT id, text, embedding FROM thoughts")
        results = []
        for id_, text, emb_blob in cursor.fetchall():
            emb = np.frombuffer(emb_blob, dtype=np.float32)
            similarity = np.dot(query_vec, emb) / (np.linalg.norm(query_vec) * np.linalg.norm(emb))
            results.append((similarity, text))
        results.sort(reverse=True, key=lambda x: x[0])
        return results[:top_k]
