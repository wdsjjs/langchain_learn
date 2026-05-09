"""Answer 11: dynamic prompt with runtime context."""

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
    context = request.runtime.context
    user_name = context.get("user_name", "同学")
    plan = context.get("plan", "standard")

    if plan == "pro":
        return (
            f"You are helping {user_name}, a Pro learner. "
            "Give direct, advanced, project-oriented advice in Chinese."
        )
    return (
        f"You are helping {user_name}, a standard learner. "
        "Give concise beginner-friendly advice in Chinese."
    )


def build_agent():
    model = init_chat_model(MODEL_NAME)
    return create_agent(
        model=model,
        tools=[],
        middleware=[user_aware_prompt],
        context_schema=UserContext,
    )


if __name__ == "__main__":
    agent = build_agent()
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "我可以获得什么学习建议？"}]},
        context={"user_name": "小林", "plan": "pro"},
    )
    print(result["messages"][-1].content)
