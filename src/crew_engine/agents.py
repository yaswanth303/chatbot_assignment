import os
from crewai import Agent, LLM
from dotenv import load_dotenv
load_dotenv()

ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

ollama_llm = LLM(
    model="ollama/llama3.2:1b",  # Using a larger model for better context understanding
    base_url=ollama_base_url,
    temperature=0.5,
    timeout=3000,
    verbose=True,  # Enable verbose logging for debugging
    # Maximum token configuration for gemma3:4b
    max_tokens=131072,  # Use maximum context length available
    num_ctx=131072,     # Context window size
)


ContextRetrievalAgent = Agent(
    role="Context Retrieval Specialist",
    goal="Retrieve the  relevant information or context from the given valid contexts for given query",
    backstory="You are a meticulous researcher who excels at finding precise and relevant information quickly to support any query",
    llm = ollama_llm,
    verbose=True  # Enable logging for debugging
)
ContextualAnswerAgent = Agent(
    role="Contextual AnswerSpecialist",
    goal="Answer the Question based on given repsone from ContextRetrievalAgent and chat history.",
    backstory="Provide the answer consiely and cite the document and header name",
    llm = ollama_llm,
    verbose=True  # Enable logging for debugging
)