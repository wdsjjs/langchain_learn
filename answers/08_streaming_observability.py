"""Answer 08: streaming observability."""

import os
from pprint import pprint

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


@tool
def get_order_status(order_id: str) -> str:
    """Look up the status of an order by order id."""
    if order_id == "ORD-1001":
        return "ORD-1001 已支付，正在打包，预计明天发货。"
    return f"没有找到订单：{order_id}"


def build_agent():
    model = init_chat_model(MODEL_NAME)
    return create_agent(
        model=model,
        tools=[get_order_status],
        system_prompt="You are an order support assistant. Answer in Chinese.",
    )


def run_stream() -> None:
    agent = build_agent()
    inputs = {
        "messages": [
            {"role": "user", "content": "帮我查一下 ORD-1001 的订单状态。"}
        ]
    }

    for chunk in agent.stream(inputs, stream_mode="updates"):
        pprint(chunk)


if __name__ == "__main__":
    run_stream()
