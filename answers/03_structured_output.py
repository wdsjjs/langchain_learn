"""Answer 03: structured output."""

import os
from typing import Literal

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


class SupportTicket(BaseModel):
    category: Literal["refund", "invoice", "technical", "membership", "other"] = Field(
        description="The main type of the support request."
    )
    priority: Literal["low", "medium", "high"] = Field(
        description="Urgency based on user wording and business impact."
    )
    summary: str = Field(description="One sentence summary in Chinese.")


def build_agent():
    model = init_chat_model(MODEL_NAME)
    return create_agent(
        model=model,
        tools=[],
        response_format=SupportTicket,
        system_prompt="Extract a structured support ticket from the user message.",
    )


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
