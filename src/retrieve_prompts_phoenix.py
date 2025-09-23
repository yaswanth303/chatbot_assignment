"""Phoenix prompt retrieval with logging."""
import os
import logging
from phoenix.client import Client
from phoenix.client.types import PromptVersion
import phoenix as px
from .tracer_setup import tracer
from dotenv import load_dotenv
load_dotenv(dotenv_path="./.env")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)
base_url = os.getenv("PHOENIX_URL", "http://localhost:6006")
# Initialize Phoenix client
client = Client(base_url=base_url)
logger.info("Phoenix client initialized with base URL: %s", base_url)

@tracer.chain
def retrieve_prompt(prompt_name: str):
    """
    Retrieve and format a prompt from Phoenix by name.

    Args:
        prompt_name (str): The identifier of the prompt in Phoenix.

    Returns:
        str: The formatted prompt with default variables.
    """
    logger.info("Retrieving prompt: %s", prompt_name)
    try:
        prompt = client.prompts.get(prompt_identifier=prompt_name)
        formatted_prompt = prompt.format(variables={"variable": "value"})
        logger.info("Prompt '%s' retrieved and formatted successfully", prompt_name)
        return formatted_prompt
    except Exception as e:
        logger.error("Error retrieving prompt '%s': %s", prompt_name, str(e))
        raise
