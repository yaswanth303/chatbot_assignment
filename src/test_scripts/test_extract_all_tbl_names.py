import psycopg2

conn = psycopg2.connect(
    dbname="vectordb",
    user="pguser",
    password="pgpass",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

cur.execute("""
SELECT table_schema, table_name
FROM information_schema.tables
WHERE table_type = 'BASE TABLE'
  AND table_schema NOT IN ('pg_catalog', 'information_schema');
""")

tables = cur.fetchall()
for schema, table in tables:
    print(f"{schema}.{table}")

cur.close()
conn.close()
