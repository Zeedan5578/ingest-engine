import psycopg
from contextlib import contextmanager
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Database connection configuration
DB_CONFIG = {
    "dbname": os.getenv("DB_NAME", "your_db_name"),
    "user": os.getenv("DB_USER", "your_db_user"),
    "password": os.getenv("DB_PASSWORD", "your_db_password"),
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 5432))
}

@contextmanager
def get_connection():
    """
    Context manager to get a database connection.
    Usage:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
    """
    try:
        conn = psycopg.connect(**DB_CONFIG)
        try:
            yield conn
        finally:
            conn.close()
    except psycopg.OperationalError as e:
        print(f"Could not connect to database: {e}")
        print("Please make sure PostgreSQL is running and credentials are correct.")
        raise
