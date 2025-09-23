import json
import logging
from src.utils import identify_the_question_type, chat_summary
from src.tracer_setup import tracer
# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Load summarization data
SUMMARY_FILE_PATH = "./src/data/summarization/summarization.json"

try:
    with open(SUMMARY_FILE_PATH, "r", encoding="utf-8") as f:
        summary_data = json.load(f)
    logger.info("Loaded summarization data from %s", SUMMARY_FILE_PATH)
except FileNotFoundError:
    logger.error("Summarization file not found at %s", SUMMARY_FILE_PATH)
    summary_data = {}
except json.JSONDecodeError as e:
    logger.error("Error decoding JSON summarization file: %s", e)
    summary_data = {}

@tracer.chain
def build_context_from_chat_history(question, messages):
    """
    Build context for answering a user question by analyzing its type 
    and preparing relevant conversation history.

    Args:
        question (str): The current user question.
        messages (list): List of previous chat messages (history).

    Returns:
        dict: A dictionary containing:
            - "question": The user question.
            - "question_type": Classification of the question 
                               ("general" or "specific").
            - "conversation_context": Relevant context from chat history 
                                      or summary to assist the agent.
    """
    logger.info("Building context for question: %s", question)

    # Classify the question type (e.g., general vs. specific to document context)
    question_type = identify_the_question_type(summary_data, question)
    logger.info("Identified question type: %s", question_type)

    # Initialize result payload
    result = {"question": question, "question_type": question_type}

    # Determine conversation context based on chat history length
    if len(messages) <= 10:
        logger.info("Short chat history (%d messages). Using raw history.", len(messages))
        result["conversation_context"] = messages[:-1]
    else:
        logger.info("Long chat history (%d messages). Summarizing history.", len(messages))
        result["conversation_context"] = chat_summary(messages[:-1])

    return result


# WIP: Handle cases where 10 < len(messages) < 25 to focus on relative turns in conversation
