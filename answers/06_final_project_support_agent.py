"""Answer 06: final mini project."""

import os
import re
from pathlib import Path
from typing import Literal

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.documents import Document
from langchain_core.tools import tool
from pydantic import BaseModel, Field


ROOT = Path(__file__).resolve().parents[1]
KB_PATH = ROOT / "data" / "company_kb.md"
MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


class SupportAnswer(BaseModel):
    answer: str = Field(description="Chinese answer to the user.")
    category: Literal["refund", "invoice", "technical", "membership", "other"] = Field(
        description="Main support category."
    )
    need_human: bool = Field(description="Whether the user should be transferred to human support.")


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
        score = len(query_tokens & tokenize(doc.page_content))
        scored.append((score, doc))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [doc for score, doc in scored[:limit] if score > 0]


@tool
def search_policy(query: str) -> str:
    """Search company policy knowledge base by user query."""
    docs = keyword_search(query, load_documents())
    if not docs:
        return "没有找到相关政策。"
    return "\n\n---\n\n".join(doc.page_content for doc in docs)


def build_agent():
    model = init_chat_model(MODEL_NAME)
    return create_agent(
        model=model,
        tools=[search_policy],
        response_format=SupportAnswer,
        system_prompt=(
            "You are a customer support agent. Always call search_policy before answering "
            "policy questions. Answer in Chinese. If policy is insufficient or the issue "
            "requires manual review, set need_human to true."
        ),
    )


if __name__ == "__main__":
    agent = build_agent()
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": "我买了个人版课程 3 天，只看了 10%，可以退款吗？"}
        ]
    })
    print(result["structured_response"])
