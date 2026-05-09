"""Exercise 10: guardrails with retry and call limits.

Goal:
Make an agent more production-like by adding retry and call limits.

APIs to practice:
- ToolRetryMiddleware
- ToolCallLimitMiddleware
- ModelCallLimitMiddleware

Task:
1. Create a flaky tool that fails once, then succeeds.
2. Add ToolRetryMiddleware for that tool.
3. Add model and tool call limits to prevent runaway loops.
"""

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
    # TODO:
    # Increment ATTEMPTS and raise RuntimeError on first call.
    # Return a stock string on later calls.
    raise NotImplementedError


def build_agent():
    model = init_chat_model(MODEL_NAME)

    # TODO:
    # Add ToolRetryMiddleware(max_retries=2, tools=["unstable_inventory"]).
    # Add ToolCallLimitMiddleware(run_limit=3, exit_behavior="continue").
    # Add ModelCallLimitMiddleware(run_limit=5, exit_behavior="end").
    raise NotImplementedError


if __name__ == "__main__":
    agent = build_agent()
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": "查一下 course-agent 的库存。"}
        ]
    })
    print(result["messages"][-1].content)
