"""Answer 01: LCEL translator."""

import os

from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


def build_chain():
    model = init_chat_model(MODEL_NAME)
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a precise translator. Translate English into natural Chinese."),
        ("human", "{text}"),
    ])
    return prompt | model | StrOutputParser()


if __name__ == "__main__":
    chain = build_chain()
    result = chain.invoke({"text": "Learning a small set of APIs is better than memorizing everything."})
    print(result)
