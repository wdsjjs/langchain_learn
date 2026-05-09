"""Exercise 08: streaming observability.

Goal:
Use stream_mode="updates" to observe an agent's intermediate steps.

APIs to practice:
- agent.stream(...)
- stream_mode="updates"
- @tool

Task:
Build an order assistant with a tool and print each streamed update.
"""

import os

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


@tool
def get_order_status(order_id: str) -> str:
    """Look up the status of an order by order id."""
    # TODO: Return a fixed status string for ORD-1001.
    raise NotImplementedError


def build_agent():
    model = init_chat_model(MODEL_NAME)

    # TODO: Create an agent with get_order_status.
    raise NotImplementedError


def run_stream() -> None:
    agent = build_agent()
    inputs = {
        "messages": [
            {"role": "user", "content": "帮我查一下 ORD-1001 的订单状态。"}
        ]
    }

    # TODO:
    # Iterate agent.stream(inputs, stream_mode="updates") and print each chunk.
    raise NotImplementedError


if __name__ == "__main__":
    run_stream()
