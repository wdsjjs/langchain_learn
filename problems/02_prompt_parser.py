"""Exercise 02: prompt + parser classifier.

Goal:
Classify a user message into one of these labels:
- refund
- invoice
- technical
- membership
- other

APIs to practice:
- ChatPromptTemplate.from_messages
- StrOutputParser
- invoke

Constraint:
Return only the label, no explanation.
"""

import os

from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


def build_classifier():
    model = init_chat_model(MODEL_NAME)

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Classify the user's message and return exactly one label: refund, invoice, technical, membership, or other.",
            ),
            ("human", "{message}"),
        ]
    )
    return prompt | model | StrOutputParser()


if __name__ == "__main__":
    classifier = build_classifier()
    print(classifier.invoke({"message": "我想给上个月的订单开发票"}))
