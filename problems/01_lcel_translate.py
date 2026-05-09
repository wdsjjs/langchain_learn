"""Exercise 01: LCEL translator.

Goal:
Build a chain that translates English text into Chinese.

APIs to practice:
- init_chat_model
- ChatPromptTemplate.from_messages
- LCEL pipe operator |
- StrOutputParser
- invoke
"""

import os

from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate


MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


def build_chain():
    """Return a runnable chain."""
    model = init_chat_model(MODEL_NAME)

    # TODO:
    # 1. Create a ChatPromptTemplate with system and human messages.
    simple_prompt=ChatPromptTemplate.from_messgae([
        ("system","你是一个翻译家主要是在中英文之间翻译"),
        ("human","{human_question}")
    ])
    
    # 2. Tell the model to translate the user's English text into natural Chinese.
    simple_prompt.format_messages(human_question="Learning a small set of APIs is better than memorizing everything.")
    # 3. Compose prompt | model | StrOutputParser().
    return simple_prompt|model|StrOutputParser()
    raise NotImplementedError


if __name__ == "__main__":
    chain = build_chain()
    result = chain.invoke({"text": "Learning a small set of APIs is better than memorizing everything."})
    print(result)
