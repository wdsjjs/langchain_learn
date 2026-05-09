"""Answer 02: prompt + parser classifier."""

import os

from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")
LABELS = "refund, invoice, technical, membership, other"


def build_classifier():
    model = init_chat_model(MODEL_NAME)
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            f"Classify the user message into exactly one label: {LABELS}. Return only the label.",
        ),
        ("human", "{message}"),
    ])
    return prompt | model | StrOutputParser()


if __name__ == "__main__":
    classifier = build_classifier()
    print(classifier.invoke({"message": "我想给上个月的订单开发票"}))
