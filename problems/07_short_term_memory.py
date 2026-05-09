"""Exercise 07: short-term memory with checkpointer.

Goal:
Make an agent remember facts across multiple invoke calls in the same thread.

APIs to practice:
- InMemorySaver
- create_agent(checkpointer=...)
- config={"configurable": {"thread_id": "..."}}

Task:
1. Build an agent with a checkpointer.
2. Invoke it once to tell it your name and learning goal.
3. Invoke it again in the same thread and ask what it remembers.
4. Try changing thread_id and observe that memory changes.
"""

import os

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


def build_agent():
    model = init_chat_model(MODEL_NAME)

    # TODO:
    # Return a create_agent(...) result with checkpointer=InMemorySaver().
    raise NotImplementedError


def run_demo() -> str:
    agent = build_agent()
    config = {"configurable": {"thread_id": "memory-demo"}}

    # TODO:
    # 1. First invoke: tell the agent "我叫小林，我在进阶学习 LangChain Agent".
    # 2. Second invoke: ask "我叫什么？我正在学什么？".
    # 3. Return the final assistant message content.
    raise NotImplementedError


if __name__ == "__main__":
    print(run_demo())
