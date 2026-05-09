"""Exercise 03: structured output.

Goal:
Extract a support ticket from a user message.

APIs to practice:
- pydantic BaseModel
- create_agent
- response_format
- agent.invoke

Expected fields:
- category: refund | invoice | technical | membership | other
- priority: low | medium | high
- summary: one sentence
"""

import os
from typing import Literal

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


class SupportTicket(BaseModel):
    # TODO: Add category, priority, and summary fields.
    pass


def build_agent():
    model = init_chat_model(MODEL_NAME)

    # TODO:
    # 1. Create an agent with no tools.
    # 2. Pass response_format=SupportTicket.
    # 3. Add a short system prompt.
    raise NotImplementedError


if __name__ == "__main__":
    agent = build_agent()
    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": "我的课程一直打不开，换了浏览器也不行，今天必须解决。",
            }
        ]
    })
    print(result["structured_response"])
