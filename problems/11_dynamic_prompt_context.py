"""Exercise 11: dynamic prompt with runtime context.

Goal:
Make the same agent behave differently for standard and pro users.

APIs to practice:
- dynamic_prompt
- ModelRequest
- create_agent(context_schema=...)
- agent.invoke(..., context=...)

Task:
1. Define a context schema with user_name and plan.
2. Write a dynamic prompt that changes tone and entitlement by plan.
3. Invoke the same agent twice with different context.
"""

import os
from typing import Literal, TypedDict

from langchain.agents import create_agent
from langchain.agents.middleware import ModelRequest, dynamic_prompt
from langchain.chat_models import init_chat_model


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


class UserContext(TypedDict):
    user_name: str
    plan: Literal["standard", "pro"]


@dynamic_prompt
def user_aware_prompt(request: ModelRequest) -> str:
    # TODO:
    # Read user_name and plan from request.runtime.context.
    # Return a system prompt customized for that user.
    raise NotImplementedError


def build_agent():
    model = init_chat_model(MODEL_NAME)

    # TODO:
    # Create an agent with middleware=[user_aware_prompt] and context_schema=UserContext.
    raise NotImplementedError


if __name__ == "__main__":
    agent = build_agent()
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "我可以获得什么学习建议？"}]},
        context={"user_name": "小林", "plan": "pro"},
    )
    print(result["messages"][-1].content)
