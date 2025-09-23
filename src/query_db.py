import json
import os
import logging

from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.postgres import PGVectorStore
from llama_index.core.vector_stores import VectorStoreQuery
from .tracer_setup import tracer
from dotenv import load_dotenv
load_dotenv(dotenv_path="./.env")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Embedding model
embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-mpnet-base-v2")

# Database configuration
DB_NAME = os.getenv("DB_NAME", "vectordb")
HOST = os.getenv("DB_HOST", "localhost")
PASSWORD = os.getenv("DB_PASSWORD", "pgpass")
PORT = os.getenv("DB_PORT", "5432")
USER = os.getenv("DB_USER", "pguser")
TABLE_NAME = os.getenv("TABLE_NAME","test5")
logger.info(f"TABLE_NAME: {TABLE_NAME}")
@tracer.chain
def retrieve_similar_context(query_str):
    """
    Retrieve similar context from the Postgres vector store using embeddings.

    Args:
        query_str (str): The query string to search for.

    Returns:
        list[dict]: A list of metadata dictionaries with context information.
    """
    logger.info("Initializing vector store connection...")
    vector_store = PGVectorStore.from_params(
        database=DB_NAME,
        host=HOST,
        password=PASSWORD,
        port=PORT,
        user=USER,
        table_name=TABLE_NAME,
        embed_dim=768,  # embedding dimension
    )

    logger.info("Generating query embedding...")
    query_embedding = embed_model.get_query_embedding(query_str)

    vector_store_query = VectorStoreQuery(
        query_embedding=query_embedding,
        similarity_top_k=2,
        mode="default"
    )

    logger.info("Querying vector store...")
    query_result = vector_store.query(vector_store_query)

    result = []
    for node in query_result.nodes:
        metadata = node.metadata
        metadata["document_name"] = metadata.get("document_name", "").replace(".json", "").strip()
        metadata["context"] = node.text
        result.append(metadata)

    logger.info("Retrieved %d similar contexts.", len(result))
    return result
