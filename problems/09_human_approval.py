"""Exercise 09: human approval before risky tools.

Goal:
Interrupt before a risky refund tool executes.

APIs to practice:
- HumanInTheLoopMiddleware
- InMemorySaver
- Command(resume=...)

Task:
1. Create a refund tool.
2. Configure HumanInTheLoopMiddleware for that tool.
3. Start a stream and inspect the interrupt request.
4. Resume with an approve decision.
"""

import os

from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


@tool
def refund_order(order_id: str, amount: float) -> str:
    """Refund an order. This is a risky action and must be approved by a human."""
    # TODO: Return a refund confirmation string.
    raise NotImplementedError


def build_agent():
    model = init_chat_model(MODEL_NAME)

    # TODO:
    # Create HumanInTheLoopMiddleware that interrupts refund_order.
    # Use checkpointer=InMemorySaver().
    raise NotImplementedError


def run_demo() -> None:
    agent = build_agent()
    config = {"configurable": {"thread_id": "hitl-demo"}}
    inputs = {
        "messages": [
            {"role": "user", "content": "帮我给订单 ORD-9 退款 199 元。"}
        ]
    }

    # TODO:
    # 1. Stream the first run with stream_mode="updates".
    # 2. Resume with Command(resume={"decisions": [{"type": "approve"}]}).
    raise NotImplementedError


if __name__ == "__main__":
    run_demo()
