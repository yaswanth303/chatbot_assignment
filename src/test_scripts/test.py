# import re
# import json
# import pandas as pd
# # def extract_headers_and_text(md_file: str, output_json: str = None):
# from utils import extract_headers_and_text
# result = extract_headers_and_text("./ref.md")
# df = dict_to_dataframe_with_splits(result)
# df.to_excel('./ref_test.xlsx')

# # ingest.py
# import os
# import glob
# import json
# import psycopg2
# from sentence_transformers import SentenceTransformer
# from tqdm import tqdm

# DB_URL = os.getenv("DATABASE_URL", "postgresql://pguser:pgpass@localhost:5432/vectordb")
# EMBED_MODEL = os.getenv("EMBED_MODEL", "all-mpnet-base-v2")
# CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 300))  # chars ~ chunk size
# CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 50))

# # Connect and insert
# def connect_db():
#     return psycopg2.connect(DB_URL)

# def simple_chunk_text(text, chunk_size=300, overlap=50):
#     text = text.strip()
#     if len(text) <= chunk_size:
#         return [text]
#     chunks = []
#     start = 0
#     while start < len(text):
#         end = start + chunk_size
#         chunk = text[start:end].strip()
#         if chunk:
#             chunks.append(chunk)
#         start = end - overlap
#     return chunks

# def ingest_files(path_pattern="docs/*.md"):
#     model = SentenceTransformer(EMBED_MODEL)
#     conn = connect_db()
#     cur = conn.cursor()

#     files = glob.glob(path_pattern)
#     if not files:
#         print("No files matched", path_pattern)
#         return

#     for f in files:
#         with open(f, "r", encoding="utf-8") as fh:
#             raw = fh.read()

#         # Optionally: run your cleaning/strip functions here
#         chunks = simple_chunk_text(raw, CHUNK_SIZE, CHUNK_OVERLAP)

#         for chunk in tqdm(chunks, desc=f"Ingesting {f}"):
#             emb = model.encode(chunk).tolist()  # float list

#             # Insert into DB (use parameterized query)
#             cur.execute(
#                 "INSERT INTO documents (header, content, metadata, embedding) VALUES (%s, %s, %s, %s)",
#                 (os.path.basename(f), chunk, json.dumps({"source": f}), emb)
#             )
#         conn.commit()

#     cur.close()
#     conn.close()
#     print("Ingest completed.")

# if __name__ == "__main__":
#     ingest_files("docs/*.md")  # change path as needed

# from llama_index.core import SimpleDirectoryReader
# documents = SimpleDirectoryReader("./data/processed_documents").load_data()
# print(documents)
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-mpnet-base-v2")

import psycopg2

db_name = "vectordb"
host = "localhost"
password = "pgpass"
port = "5432"
user = "pguser"
# conn = psycopg2.connect(connection_string)


from sqlalchemy import make_url
from llama_index.vector_stores.postgres import PGVectorStore

vector_store = PGVectorStore.from_params(
    database=db_name,
    host=host,
    password=password,
    port=port,
    user=user,
    table_name="test4",
    embed_dim=768,  # openai embedding dimension
)

from llama_index.core.schema import TextNode
from llama_index.core.node_parser import SentenceSplitter
import glob
import os
import json
from typing import List, Dict
folder = "./data/processed_documents"
splitter = SentenceSplitter(chunk_size=250, chunk_overlap=30)
nodes = []
files = glob.glob(os.path.join(folder, "*.json"))
for file_path in files:
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    doc_name = os.path.basename(file_path)
    count = 0
    for header, content in data.items():
        if not content or len(content.strip()) <= 1:
            continue

        # clean header
        header_clean = header.replace("##", "").strip()

        # chunk content
        chunks = splitter.split_text(content)

        for i, chunk in enumerate(chunks, start=1):
            count += 1
            metadata: Dict[str, str] = {
                "document_name": doc_name,
                "header": header_clean,
                "chunk_id": i,
                "total_chunks": len(chunks),
            }
            node = TextNode(text=chunk,)
            node.metadata = metadata
            nodes.append(node)

for node in nodes:
    node_embedding = embed_model.get_text_embedding(
        node.get_content(metadata_mode="all")
    )
    node.embedding = node_embedding
vector_store.add(nodes)

query_str = "3.	Based on the introduction and scope, what is the primary purpose of the Abu Dhabi Procurement Standards, and how does it aim to achieve it?"
query_embedding = embed_model.get_query_embedding(query_str)
from llama_index.core.vector_stores import VectorStoreQuery

query_mode = "default"
# query_mode = "sparse"
# query_mode = "hybrid"

vector_store_query = VectorStoreQuery(
    query_embedding=query_embedding, similarity_top_k=2, mode=query_mode
)
query_result = vector_store.query(vector_store_query)
print(query_result.nodes[0].get_content())