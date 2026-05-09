"""Answer 07: short-term memory with checkpointer."""

import os

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


def build_agent():
    model = init_chat_model(MODEL_NAME)
    return create_agent(
        model=model,
        tools=[],
        system_prompt="You are a concise learning coach. Answer in Chinese.",
        checkpointer=InMemorySaver(),
    )


def run_demo() -> str:
    agent = build_agent()
    config = {"configurable": {"thread_id": "memory-demo"}}

    agent.invoke(
        {
            "messages": [
                {"role": "user", "content": "我叫小林，我在进阶学习 LangChain Agent。"}
            ]
        },
        config=config,
    )
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "我叫什么？我正在学什么？"}]},
        config=config,
    )
    return result["messages"][-1].content


if __name__ == "__main__":
    print(run_demo())
