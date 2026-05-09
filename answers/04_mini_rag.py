"""Answer 04: mini RAG without vector database."""

import os
import re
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
    text = KB_PATH.read_text(encoding="utf-8")
    sections = [section.strip() for section in text.split("## ") if section.strip()]
    docs: list[Document] = []
    for section in sections:
        title, _, body = section.partition("\n")
        docs.append(
            Document(
                page_content=f"{title.strip()}\n{body.strip()}",
                metadata={"source": KB_PATH.name, "title": title.strip()},
            )
        )
    return docs


def tokenize(text: str) -> set[str]:
    return set(re.findall(r"[\w\u4e00-\u9fff]+", text.lower()))


def retrieve(question: str, docs: list[Document], limit: int = 2) -> list[Document]:
    question_tokens = tokenize(question)
    scored = []
    for doc in docs:
        doc_tokens = tokenize(doc.page_content)
        score = len(question_tokens & doc_tokens)
        scored.append((score, doc))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [doc for score, doc in scored[:limit] if score > 0]


def format_docs(docs: list[Document]) -> str:
    return "\n\n---\n\n".join(doc.page_content for doc in docs)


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

    context_chain = RunnableLambda(lambda question: format_docs(retrieve(question, docs)))
    chain = {
        "context": context_chain,
        "question": RunnablePassthrough(),
    } | prompt | model | StrOutputParser()
    return chain


if __name__ == "__main__":
    chain = build_rag_chain()
    print(chain.invoke("Pro 会员有什么权益？"))
