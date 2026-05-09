"""Exercise 12: advanced support copilot mini project.

Goal:
Combine memory, policy search, structured output, approval, and limits.

Requirements:
1. Use company_kb.md as the policy source.
2. Add search_policy(query) for policy lookup.
3. Add refund_order(order_id, amount), but require human approval.
4. Use checkpointer so the same thread keeps conversation state.
5. Use structured output with answer, category, need_human, used_tools.
6. Add model/tool call limits.

This is the first exercise that feels close to a real agent backend.
"""

import os
import re
from pathlib import Path
from typing import Literal

from langchain.agents import create_agent
from langchain.agents.middleware import (
    HumanInTheLoopMiddleware,
    ModelCallLimitMiddleware,
    ToolCallLimitMiddleware,
)
from langchain.chat_models import init_chat_model
from langchain_core.documents import Document
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from pydantic import BaseModel, Field


ROOT = Path(__file__).resolve().parents[1]
KB_PATH = ROOT / "data" / "company_kb.md"
MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


class CopilotAnswer(BaseModel):
    # TODO: Add answer, category, need_human, used_tools.
    pass


def load_documents() -> list[Document]:
    # TODO: Load markdown sections from KB_PATH as Documents.
    raise NotImplementedError


def tokenize(text: str) -> set[str]:
    # TODO: Return simple keyword tokens.
    raise NotImplementedError


def keyword_search(query: str, docs: list[Document], limit: int = 2) -> list[Document]:
    # TODO: Rank docs by token overlap.
    raise NotImplementedError


@tool
def search_policy(query: str) -> str:
    """Search company policy knowledge base by user query."""
    # TODO: Return relevant policy text.
    raise NotImplementedError


@tool
def refund_order(order_id: str, amount: float) -> str:
    """Refund an order. Must be approved by a human before execution."""
    # TODO: Return a confirmation string.
    raise NotImplementedError


def build_agent():
    model = init_chat_model(MODEL_NAME)

    # TODO:
    # Combine:
    # - HumanInTheLoopMiddleware for refund_order
    # - ToolCallLimitMiddleware
    # - ModelCallLimitMiddleware
    # - response_format=CopilotAnswer
    # - checkpointer=InMemorySaver()
    raise NotImplementedError


if __name__ == "__main__":
    agent = build_agent()
    config = {"configurable": {"thread_id": "advanced-copilot-demo"}}
    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": "我买了个人版课程 3 天，只看了 10%，能退款吗？"}
            ]
        },
        config=config,
    )
    print(result["structured_response"])
