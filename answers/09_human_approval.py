"""Answer 09: human approval before risky tools."""

import os
from pprint import pprint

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
    return f"已为订单 {order_id} 退款 {amount:.2f} 元。"


def build_agent():
    model = init_chat_model(MODEL_NAME)
    approval = HumanInTheLoopMiddleware(
        interrupt_on={
            "refund_order": {
                "allowed_decisions": ["approve", "reject"],
                "description": "请审核这次退款操作。",
            }
        }
    )
    return create_agent(
        model=model,
        tools=[refund_order],
        middleware=[approval],
        system_prompt="You are a refund support assistant. Answer in Chinese.",
        checkpointer=InMemorySaver(),
    )


def run_demo() -> None:
    agent = build_agent()
    config = {"configurable": {"thread_id": "hitl-demo"}}
    inputs = {
        "messages": [
            {"role": "user", "content": "帮我给订单 ORD-9 退款 199 元。"}
        ]
    }

    for chunk in agent.stream(inputs, config=config, stream_mode="updates"):
        pprint(chunk)

    decision = {"decisions": [{"type": "approve"}]}
    for chunk in agent.stream(Command(resume=decision), config=config, stream_mode="updates"):
        pprint(chunk)


if __name__ == "__main__":
    run_demo()
