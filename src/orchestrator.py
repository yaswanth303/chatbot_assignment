import os
import logging

from src.chat_history_manager import build_context_from_chat_history
from src.utils import reply_general_question
from src.crew_orchestrator import crew_run
from src.tracer_setup import tracer
# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

@tracer.chain
def orchestrate_query(question, messages):
    """
    Orchestrate query processing by determining if the question is general or specific.

    Args:
        question (str): The user's question.
        messages (list): Chat history messages.

    Returns:
        str or dict: The response from the general question handler or Crew agent.
    """
    logger.info("Building chat context from history...")
    question_chat_context = build_context_from_chat_history(question, messages)
    logger.info("Chat context: %s", question_chat_context)

    question_type = question_chat_context.get("question_type", "").lower().strip()

    if question_type == "general":
        logger.info("Detected a general question. Using general reply handler...")
        result = reply_general_question(
            question_chat_context.get("question", ""),
            question_chat_context.get("conversation_context", "")
        )
    else:
        logger.info("Detected a specific question. Using Crew agent...")
        result = crew_run(
            question_chat_context.get("question", ""),
            messages
        )

    logger.info("Query processed successfully.")
    return result
