"""Exercise 04: mini RAG without vector database.

Goal:
Answer customer questions using local company knowledge in data/company_kb.md.

APIs to practice:
- Document
- RunnableLambda
- RunnablePassthrough
- ChatPromptTemplate
- StrOutputParser

Why no vector database here?
This exercise teaches the RAG flow first. After you understand the flow,
replace keyword retrieval with embeddings and a vector store.
"""

import os
from pathlib import Path

from langchain.chat_models import init_chat_model
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnablePassthrough


ROOT = Path(__file__).resolve().parents[1]
KB_PATH = ROOT / "data" / "company_kb.md"
MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


def load_documents() -> list[Document]:
    # TODO:
    # 1. Read KB_PATH.
    # 2. Split it by "## ".
    # 3. Return a list of Document objects.
    raise NotImplementedError


def retrieve(question: str, docs: list[Document], limit: int = 2) -> list[Document]:
    # TODO:
    # 1. Implement a simple keyword score.
    # 2. Return top documents.
    raise NotImplementedError


def format_docs(docs: list[Document]) -> str:
    # TODO: Join page_content with separators.
    raise NotImplementedError


def build_rag_chain():
    docs = load_documents()
    model = init_chat_model(MODEL_NAME)
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Use only the context to answer. If the context is insufficient, say you do not know.\n\nContext:\n{context}",
        ),
        ("human", "{question}"),
    ])

    # TODO:
    # Build a chain that passes:
    # - "context": retrieved and formatted docs
    # - "question": original question
    raise NotImplementedError


if __name__ == "__main__":
    chain = build_rag_chain()
    print(chain.invoke("Pro 会员有什么权益？"))
