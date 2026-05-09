"""Exercise 06: final mini project.

Goal:
Build a small customer support agent.

Requirements:
1. Use local company knowledge from data/company_kb.md.
2. Provide a `search_policy` tool.
3. Use structured output to return:
   - answer
   - category
   - need_human
4. The agent should answer in Chinese.

APIs to practice:
- Document
- @tool
- create_agent
- response_format
- agent.invoke
"""

import os
import re
from pathlib import Path
from typing import Literal

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.documents import Document
from langchain_core.tools import tool
from pydantic import BaseModel, Field


ROOT = Path(__file__).resolve().parents[1]
KB_PATH = ROOT / "data" / "company_kb.md"
MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


class SupportAnswer(BaseModel):
    # TODO: Add answer, category, and need_human fields.
    pass


def load_documents() -> list[Document]:
    # TODO: Reuse your idea from exercise 04.
    raise NotImplementedError


def keyword_search(query: str, docs: list[Document], limit: int = 2) -> list[Document]:
    # TODO: Implement keyword search.
    raise NotImplementedError


@tool
def search_policy(query: str) -> str:
    """Search company policy knowledge base by user query."""
    # TODO: Return relevant policy text.
    raise NotImplementedError


def build_agent():
    model = init_chat_model(MODEL_NAME)

    # TODO:
    # Create an agent with search_policy and response_format=SupportAnswer.
    raise NotImplementedError


if __name__ == "__main__":
    agent = build_agent()
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": "我买了个人版课程 3 天，只看了 10%，可以退款吗？"}
        ]
    })
    print(result["structured_response"])
