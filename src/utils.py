"""Utilities for markdown parsing, LLM chat completion, and question handling with logging."""

import re
import json
import ast
import logging
from typing import Any, List
import os

import pandas as pd
import requests

from .retrieve_prompts_phoenix import retrieve_prompt
from .tracer_setup import tracer

from dotenv import load_dotenv
load_dotenv(dotenv_path="./.env")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

# Default model and API endpoint
model_name = os.getenv("CHAT_MODEL_NAME", "llama3.1:8b")
url = os.getenv("CHAT_URL", "http://localhost:11434/api/chat")

@tracer.chain
def extract_headers_and_text(content: str) -> dict:
    """
    Extract headers (## ...) and their corresponding text from Markdown content.

    Args:
        content (str): Content of the markdown file.

    Returns:
        dict: Dictionary with headers as keys and corresponding text as values.
    """
    logger.info("Extracting headers and text from content")

    pattern = r"(## .+?)\n([\s\S]*?)(?=\n## |\Z)"
    matches = re.findall(pattern, content)

    data = {}
    for header, text in matches:
        header_clean = header.replace("##", "").strip()
        text_clean = clean_md_text(text)
        if text_clean and len(text_clean) > 1:
            data[header_clean] = text_clean
            logger.debug("Extracted header: %s (%d chars)", header_clean, len(text_clean))

    logger.info("Extraction completed with %d headers found", len(data))
    return data

@tracer.chain
def clean_md_text(text: str) -> str:
    """Clean markdown text by removing tables, pipes, dotted lines, and non-ASCII characters."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    text = re.sub(r"[-=]{3,}", "", text)
    text = re.sub(r"\s*\|\s*", " ", text)
    text = re.sub(r"\.{2,}", " ", text)
    text = text.encode("ascii", errors="ignore").decode()
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{2,}", "\n", text)
    return text.strip()

@tracer.chain
def count_tokens_simple(sentence: str) -> int:
    """Count tokens by splitting on whitespace."""
    token_count = len(sentence.split())
    logger.debug("Token count: %d", token_count)
    return token_count

@tracer.chain
def split_text_by_tokens(text: str, max_tokens: int = 500) -> List[str]:
    """Split text into chunks not exceeding max_tokens."""
    tokens = text.split()
    chunks = []
    start = 0
    while start < len(tokens):
        end = start + max_tokens
        chunk = ' '.join(tokens[start:end])
        chunks.append(chunk.strip())
        start = end
    logger.info("Split text into %d chunks (max_tokens=%d)", len(chunks), max_tokens)
    return chunks

@tracer.chain
def dict_to_dataframe_with_splits(data: dict, max_tokens: int = 500) -> pd.DataFrame:
    """
    Convert dict to DataFrame with token-based splitting.
    Adds 'Header', 'Part', and 'Content' columns.
    """
    logger.info("Converting dictionary to DataFrame with max_tokens=%d", max_tokens)
    rows = []

    for k, v in data.items():
        key_clean = k.replace("##", "").strip()
        v = v.strip() if isinstance(v, str) else ""
        if not v:
            continue

        token_count = count_tokens_simple(v)
        if token_count > max_tokens:
            chunks = split_text_by_tokens(v, max_tokens)
            for i, chunk in enumerate(chunks, 1):
                rows.append({"Header": key_clean, "Part": i, "Content": chunk})
        else:
            rows.append({"Header": key_clean, "Part": 1, "Content": v})

    df = pd.DataFrame(rows)
    df = df.dropna(subset=["Content"])
    df = df[df["Content"].str.strip() != ""]
    logger.info("DataFrame created with %d rows", len(df))
    return df

@tracer.chain
def llm_chat_completion(url: str, model_name: str, prompt: str) -> str:
    """
    Send a chat completion request to an Ollama model.

    Args:
        url (str): Ollama API endpoint.
        model_name (str): Name of the LLM model.
        prompt (str): User input prompt.

    Returns:
        str: Generated text from the model.
    """
    logger.info("Sending prompt to LLM (model=%s)", model_name)

    payload = {
        "model": model_name,
        "stream": False,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(url, json=payload)
    response.raise_for_status()
    data = response.json()

    content = data["message"]["content"]
    logger.debug("LLM response length: %d chars", len(content))
    return content

@tracer.chain
def identify_the_question_type(summary_data: Any, question: str) -> str:
    """Identify the type of a question based on the provided summary."""
    logger.info("Identifying question type")
    prompt_template = retrieve_prompt('question_type_identification').messages[0]['content']
    prompt = prompt_template.replace('[summary]', str(summary_data)).replace('[question]', str(question))

    result = llm_chat_completion(url, model_name, prompt)
    question_type = ast.literal_eval(result)["question_type"]
    logger.info("Question type identified: %s", question_type)
    return question_type

@tracer.chain
def chat_summary(messages: List[dict]) -> str:
    """Generate a summary of a chat conversation."""
    logger.info("Generating chat summary")
    prompt_template = retrieve_prompt('chat_summary_prompt').messages[0]['content']
    prompt = prompt_template.replace('[messages]', str(messages[::-1]))

    result = llm_chat_completion(url, model_name, prompt)
    summary = ast.literal_eval(result)["summary"]
    logger.info("Chat summary generated (%d chars)", len(summary))
    return summary

@tracer.chain
def reply_general_question(question: str, chat_history: List[dict]) -> str:
    """Generate a response to a general question based on chat history."""
    logger.info("Replying to general question")
    prompt_template = retrieve_prompt('reply_general_question_prompt').messages[0]['content']
    prompt = prompt_template.replace('[chat_history]', str(chat_history)).replace('[question]', str(question))

    result = llm_chat_completion(url, model_name, prompt)
    response = ast.literal_eval(result)["response"]
    logger.info("Generated response length: %d chars", len(response))
    return response
