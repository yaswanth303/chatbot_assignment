import os
import glob
import json
from typing import List, Dict

from llama_index.core import Document, VectorStoreIndex, StorageContext
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from sqlalchemy import make_url
from llama_index.vector_stores.postgres import PGVectorStore
from llama_index.core.schema import TextNode
from llama_index.core.node_parser import SentenceSplitter

# ----------------------------
# Config
# ----------------------------
PG_HOST = os.getenv("PG_HOST", "localhost")
PG_PORT = os.getenv("PG_PORT", "5432")
PG_DB = os.getenv("PG_DB", "vectordb")
PG_USER = os.getenv("PG_USER", "pguser")
PG_PASS = os.getenv("PG_PASS", "pgpass")
DB_URL = os.getenv("DATABASE_URL", "postgresql://pguser:pgpass@localhost:5432/vectordb")

EMBED_MODEL = os.getenv("EMBED_MODEL", "sentence-transformers/all-mpnet-base-v2")
TABLE_NAME = "test_6"

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 250))   # tokens per chunk
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 25))  # overlap tokens
splitter = SentenceSplitter(chunk_size=250, chunk_overlap=30)

# ----------------------------
# Convert JSON to Document objects
# ----------------------------
def build_documents_from_json(file_path: str) -> List[Document]:
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    nodes = []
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
            chunk = 'This content is from the document {}, under the section titled{}. '.format(doc_name,header_clean) + chunk
            node = TextNode(text=chunk,)
            node.metadata = metadata
            nodes.append(node)

    return nodes

# ----------------------------
# Ingest all JSON files in folder
# ----------------------------
def ingest_json_folder(folder: str = "json_docs"):
    all_docs: List[Document] = []
    files = glob.glob(os.path.join(folder, "*.json"))
    if not files:
        print(f"No JSON files found in {folder}")
        return

    for file_path in files:
        docs = build_documents_from_json(file_path)
        all_docs.extend(docs)

    print(f"Prepared {len(all_docs)} chunks from {len(files)} JSON files.")

    # Embedding model
    embed_model = HuggingFaceEmbedding(model_name=EMBED_MODEL)

    # PGVector store
    vector_store = PGVectorStore.from_params(
        database=PG_DB,
        host=PG_HOST,
        password=PG_PASS,
        port=PG_PORT,
        user=PG_USER,
        table_name=TABLE_NAME,
        embed_dim=768,  # openai embedding dimension
    )

    #create embeddings
    for node in all_docs:
        node_embedding = embed_model.get_text_embedding(
            node.get_content(metadata_mode="all")
        )
        node.embedding = node_embedding
    #Ingestion
    vector_store.add(all_docs)
    print(f"Ingestion is completed for {TABLE_NAME}")
    
# ----------------------------
if __name__ == "__main__":
    ingest_json_folder("./data/processed_documents")
