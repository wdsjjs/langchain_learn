"""Answer 10: guardrails with retry and call limits."""

import os

from langchain.agents import create_agent
from langchain.agents.middleware import (
    ModelCallLimitMiddleware,
    ToolCallLimitMiddleware,
    ToolRetryMiddleware,
)
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")
ATTEMPTS = {"unstable_inventory": 0}


@tool
def unstable_inventory(product_id: str) -> str:
    """Look up product inventory. This simulated tool fails once before succeeding."""
    ATTEMPTS["unstable_inventory"] += 1
    if ATTEMPTS["unstable_inventory"] == 1:
        raise RuntimeError("Temporary inventory service error")
    return f"{product_id} 当前库存 42 件。"


def build_agent():
    model = init_chat_model(MODEL_NAME)
    middleware = [
        ToolRetryMiddleware(max_retries=2, tools=["unstable_inventory"], initial_delay=0.1),
        ToolCallLimitMiddleware(run_limit=3, exit_behavior="continue"),
        ModelCallLimitMiddleware(run_limit=5, exit_behavior="end"),
    ]
    return create_agent(
        model=model,
        tools=[unstable_inventory],
        middleware=middleware,
        system_prompt="You are an inventory assistant. Use tools for inventory facts. Answer in Chinese.",
    )


if __name__ == "__main__":
    agent = build_agent()
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": "查一下 course-agent 的库存。"}
        ]
    })
    print(result["messages"][-1].content)
