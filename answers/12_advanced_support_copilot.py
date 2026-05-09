"""Answer 12: advanced support copilot mini project."""

import os
import re
from pathlib import Path
from typing import Literal

from langchain.agents import create_agent
from langchain.agents.middleware import (
    HumanInTheLoopMiddleware,
    ModelCallLimitMiddleware,
    ToolCallLimitMiddleware,
)
from langchain.chat_models import init_chat_model
from langchain_core.documents import Document
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from pydantic import BaseModel, Field


ROOT = Path(__file__).resolve().parents[1]
KB_PATH = ROOT / "data" / "company_kb.md"
MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


class CopilotAnswer(BaseModel):
    answer: str = Field(description="Chinese answer to the user.")
    category: Literal["refund", "invoice", "technical", "membership", "other"] = Field(
        description="Main support category."
    )
    need_human: bool = Field(description="Whether a human should handle the case.")
    used_tools: list[str] = Field(description="Tool names used to answer.")


def load_documents() -> list[Document]:
    text = KB_PATH.read_text(encoding="utf-8")
    sections = [section.strip() for section in text.split("## ") if section.strip()]
    docs: list[Document] = []
    for section in sections:
        title, _, body = section.partition("\n")
        docs.append(
            Document(
                page_content=f"{title.strip()}\n{body.strip()}",
                metadata={"title": title.strip(), "source": KB_PATH.name},
            )
        )
    return docs


def tokenize(text: str) -> set[str]:
    return set(re.findall(r"[\w\u4e00-\u9fff]+", text.lower()))


def keyword_search(query: str, docs: list[Document], limit: int = 2) -> list[Document]:
    query_tokens = tokenize(query)
    scored = []
    for doc in docs:
        scored.append((len(query_tokens & tokenize(doc.page_content)), doc))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [doc for score, doc in scored[:limit] if score > 0]


@tool
def search_policy(query: str) -> str:
    """Search company policy knowledge base by user query."""
    docs = keyword_search(query, load_documents())
    if not docs:
        return "没有找到相关政策。"
    return "\n\n---\n\n".join(doc.page_content for doc in docs)


@tool
def refund_order(order_id: str, amount: float) -> str:
    """Refund an order. Must be approved by a human before execution."""
    return f"已为订单 {order_id} 退款 {amount:.2f} 元。"


def build_agent():
    model = init_chat_model(MODEL_NAME)
    approval = HumanInTheLoopMiddleware(
        interrupt_on={
            "refund_order": {
                "allowed_decisions": ["approve", "reject"],
                "description": "请审核退款金额、订单号和用户条件是否符合政策。",
            }
        }
    )
    middleware = [
        approval,
        ToolCallLimitMiddleware(run_limit=5, exit_behavior="continue"),
        ModelCallLimitMiddleware(run_limit=8, exit_behavior="end"),
    ]
    return create_agent(
        model=model,
        tools=[search_policy, refund_order],
        middleware=middleware,
        response_format=CopilotAnswer,
        system_prompt=(
            "You are a customer support copilot. Answer in Chinese. "
            "Use search_policy before answering policy questions. "
            "Only call refund_order when the user explicitly asks you to execute a refund. "
            "Set need_human to true when policy is insufficient, the user asks for a refund execution, "
            "or the case requires manual review."
        ),
        checkpointer=InMemorySaver(),
    )


if __name__ == "__main__":
    agent = build_agent()
    config = {"configurable": {"thread_id": "advanced-copilot-demo"}}
    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": "我买了个人版课程 3 天，只看了 10%，能退款吗？"}
            ]
        },
        config=config,
    )
    print(result["structured_response"])
