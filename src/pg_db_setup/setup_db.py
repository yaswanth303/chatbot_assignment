import os
import psycopg2

PG_HOST = os.getenv("PG_HOST", "localhost")
PG_PORT = os.getenv("PG_PORT", "5432")
PG_DB = os.getenv("PG_DB", "vectordb")
PG_USER = os.getenv("PG_USER", "pguser")
PG_PASS = os.getenv("PG_PASS", "pgpass")
DB_URL = os.getenv("DATABASE_URL", "postgresql://pguser:pgpass@localhost:5432/vectordb")
conn = psycopg2.connect(
    dbname="postgres",
    host=PG_HOST,
    password=PG_PASS,
    port=PG_PORT,
    user=PG_USER,
)
conn.autocommit = True

with conn.cursor() as c:
    c.execute(f"DROP DATABASE IF EXISTS {PG_DB}")
    c.execute(f"CREATE DATABASE {PG_DB}")