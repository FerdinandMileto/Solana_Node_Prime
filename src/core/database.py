import psycopg2
from loguru import logger
import os

class DatabaseManager:
    def __init__(self):
        self.config = {
            "dbname": os.getenv("DB_NAME", "solana_history"),
            "user": os.getenv("DB_USER", "admin"),
            "password": os.getenv("DB_PASS", "alpha_prime_2025"),
            "host": os.getenv("DB_HOST", "localhost"),
            "port": os.getenv("DB_PORT", "5432")
        }
        self.conn = None

    def get_connection(self):
        try:
            if not self.conn or self.conn.closed:
                self.conn = psycopg2.connect(**self.config)
            return self.conn
        except Exception as e:
            logger.error(f"Critical Database Connection Error: {e}")
            return None

    def execute_query(self, query, params=None):
        conn = self.get_connection()
        if not conn: return
        try:
            with conn.cursor() as cur:
                cur.execute(query, params)
                conn.commit()
        except Exception as e:
            logger.error(f"Query Execution Error: {e}")
            conn.rollback()
