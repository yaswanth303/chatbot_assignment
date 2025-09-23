import psycopg2
import os

DB_URL = os.getenv("DATABASE_URL", "postgresql://pguser:pgpass@localhost:5432/vectordb")

def list_tables():
    conn = psycopg2.connect(DB_URL)
    cur = conn.cursor()
    cur.execute("""
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
        ORDER BY table_name;
    """)
    tables = cur.fetchall()
    cur.close()
    conn.close()
    return [t[0] for t in tables]

if __name__ == "__main__":
    print("Tables in DB:", list_tables())
