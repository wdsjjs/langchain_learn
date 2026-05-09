"""Answer 05: agent with tools."""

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
    for product in load_products():
        if product["id"] == product_id:
            return json.dumps(product, ensure_ascii=False)
    return json.dumps({"error": f"Product not found: {product_id}"}, ensure_ascii=False)


@tool
def calculate_discount(price: float, discount_rate: float) -> float:
    """Calculate discounted price. discount_rate should be between 0 and 1."""
    if not 0 <= discount_rate <= 1:
        raise ValueError("discount_rate must be between 0 and 1")
    return round(price * discount_rate, 2)


def build_agent():
    model = init_chat_model(MODEL_NAME)
    return create_agent(
        model=model,
        tools=[lookup_product, calculate_discount],
        system_prompt=(
            "You are a shopping assistant. Use tools for product facts and calculations. "
            "Answer in Chinese."
        ),
    )


if __name__ == "__main__":
    agent = build_agent()
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": "course-agent 这门课库存和价格是多少？打 8 折后多少钱？"}
        ]
    })
    print(result["messages"][-1].content)
