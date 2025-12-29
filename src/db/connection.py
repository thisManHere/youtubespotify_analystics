import os 
import psycopg2
from urllib.parse import urlparse
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def get_conn():
    if not DATABASE_URL:
        raise ValueError("DATABASE_URL is not defined.")

    try:
        conn = psycopg2.connect(DATABASE_URL)
        return conn
    except Exception as e:
        raise ConnectionError(f"Connection failed to connect to PostgresSQL database: {e}")