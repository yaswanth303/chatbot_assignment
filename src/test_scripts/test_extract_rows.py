import os
import psycopg2
import pandas as pd

# ----------------------------
# Config
# ----------------------------
# PG_HOST = os.getenv("PG_HOST", "localhost")
# PG_PORT = os.getenv("PG_PORT", "5432")
# PG_DB = os.getenv("PG_DB", "vectordb")
# PG_USER = os.getenv("PG_USER", "pguser")
# PG_PASS = os.getenv("PG_PASS", "pgpass")

# TABLE_NAME = os.getenv("TABLE_NAME", "refvdb")

# def fetch_first_rows(limit=10):
#     conn = psycopg2.connect(
#         dbname=PG_DB,
#         user=PG_USER,
#         password=PG_PASS,
#         host=PG_HOST,
#         port=PG_PORT
#     )
#     query = f"SELECT id, text, metadata FROM {TABLE_NAME} LIMIT {limit};"
#     df = pd.read_sql(query, conn)
#     conn.close()
#     return df

# if __name__ == "__main__":
#     df_preview = fetch_first_rows(10)
#     print(df_preview.head())

import psycopg2

# Connect to Postgres
conn = psycopg2.connect(
    dbname="vectordb",
    user="pguser",
    password="pgpass",
    host="localhost",
    port="5432"
)

# Create a cursor
cur = conn.cursor()

# Execute the pure SQL count query
cur.execute("SELECT COUNT(*) FROM data_test4;")

# Fetch result
row_count = cur.fetchone()[0]
print("Number of rows in test4:", row_count)

# Clean up
cur.close()
conn.close()

