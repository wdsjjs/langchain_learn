"""Exercise 05: agent with tools.

Goal:
Create a shopping assistant that can look up product information and calculate discounts.

APIs to practice:
- @tool
- create_agent
- agent.invoke
- loading local JSON data
"""

import json
import os
from pathlib import Path

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool


ROOT = Path(__file__).resolve().parents[1]
PRODUCTS_PATH = ROOT / "data" / "products.json"
MODEL_NAME = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")


def load_products() -> list[dict]:
    return json.loads(PRODUCTS_PATH.read_text(encoding="utf-8"))


@tool
def lookup_product(product_id: str) -> str:
    """Look up product name, price, stock, and tags by product id."""
    # TODO: Search PRODUCTS_PATH data and return one matching product as JSON text.
    raise NotImplementedError


@tool
def calculate_discount(price: float, discount_rate: float) -> float:
    """Calculate discounted price. discount_rate should be between 0 and 1."""
    # TODO: Return final price after discount.
    raise NotImplementedError


def build_agent():
    model = init_chat_model(MODEL_NAME)

    # TODO:
    # Create an agent with both tools and a short shopping assistant system prompt.
    raise NotImplementedError


if __name__ == "__main__":
    agent = build_agent()
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": "course-agent 这门课库存和价格是多少？打 8 折后多少钱？"}
        ]
    })
    print(result["messages"][-1].content)
