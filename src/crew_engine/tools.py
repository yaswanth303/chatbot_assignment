from crewai.tools import tool
from typing import List, Dict, Union, Any
from ..query_db import retrieve_similar_context

# @tool("Context Retrieval Tool")  
def context_retrieval_tool(query: str) -> List[str]:
    """
    Retrieves relevant context for a given query.

    Args:
        query: The user query, either as a string or a dict with key 'description'.

    Returns:
        List[str]: A list of relevant context strings.
    """
    print("Inside tool, received:", query)
    print("Type:", type(query))

    result = retrieve_similar_context(query)
    return result


