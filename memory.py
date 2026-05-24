import sqlite3
import json
from datetime import datetime


class Memory:
    def __init__(self, db_path="memory.db"):
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self._create_tables()

    def _create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS job_searches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                jd_hash TEXT,
                jd_text TEXT,
                timestamp TEXT
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS candidate_evaluations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                jd_hash TEXT,
                candidate_name TEXT,
                fit_score REAL,
                strengths TEXT,
                weaknesses TEXT,
                suggested_role TEXT,
                redirect_used INTEGER DEFAULT 0
            )
        """)
        self.conn.commit()

    def store_search(self, jd_text):
        import hashlib
        jd_hash = hashlib.md5(jd_text.encode()).hexdigest()
        self.cursor.execute("INSERT INTO job_searches (jd_hash, jd_text, timestamp) VALUES (?, ?, ?)",
                            (jd_hash, jd_text, datetime.now().isoformat()))
        self.conn.commit()
        return jd_hash

    def store_evaluation(self, jd_hash, candidate_name, fit_score, strengths, weaknesses, suggested_role):
        self.cursor.execute("""
            INSERT INTO candidate_evaluations (jd_hash, candidate_name, fit_score, strengths, weaknesses, suggested_role)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (jd_hash, candidate_name, fit_score, strengths, weaknesses, suggested_role))
        self.conn.commit()

    def get_similar_past_jds(self, jd_text, threshold=0.7):
        # Simple TF-IDF similarity (or use embeddings for better)
        # For hackathon, we'll return empty list to keep simple; can be enhanced
        return []
