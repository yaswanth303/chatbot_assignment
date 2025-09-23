"""FastAPI app for custom chat model using orchestrator."""

import os
import json
import logging
from typing import List, Optional

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

from src.orchestrator import orchestrate_query

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

# Custom API endpoint from environment variable or default
CUSTOM_API = os.environ.get("CUSTOM_API", "http://localhost:9000/answer")

# Initialize FastAPI app
app = FastAPI()

# Add CORS middleware to allow all origins and methods
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/v1/models")
def models():
    """Return available models."""
    return {"data": [{"id": "custom-model"}], "object": "list"}


class ChatReq(BaseModel):
    """Request schema for chat completions."""
    model: Optional[str] = "custom-model"
    messages: List[dict]


@app.post("/v1/chat/completions")
async def chat(req: ChatReq):
    """Handle chat completion requests."""
    logger.info("Received request with %d messages", len(req.messages))

    # Extract the last user message
    user_msg = next(
        (m["content"] for m in reversed(req.messages) if m.get("role") == "user"),
        ""
    )
    logger.info("User message extracted: %s", user_msg)

    # Orchestrate the query using custom orchestrator
    ans = orchestrate_query(user_msg, req.messages)
    logger.info("Assistant response generated")

    # Build the response structure
    response = {
        "id": "chat-custom",
        "object": "chat.completion",
        "choices": [
            {
                "index": 0,
                "message": {"role": "assistant", "content": ans},
                "finish_reason": "stop"
            }
        ]
    }
    return response


if __name__ == "__main__":
    # Run the app with uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
