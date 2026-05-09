# LangChain 常用 API 速查

这份速查只保留做 Agent 小项目最常用的 API。先把这些写熟，比继续扩展 API 面更有效。

## 1. 初始化模型

```python
from langchain.chat_models import init_chat_model

model = init_chat_model("openai:gpt-4.1-mini-free")
```

AIHubMix 使用 OpenAI 兼容接口，先设置环境变量：

```powershell
$env:OPENAI_API_KEY="你的 AIHubMix key"
$env:OPENAI_BASE_URL="https://aihubmix.com/v1"
$env:LANGCHAIN_MODEL="openai:gpt-4.1-mini-free"
```

真实项目里建议从环境变量读取模型名：

```python
import os

model_name = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4.1-mini-free")
model = init_chat_model(model_name)
```

不要把真实 API key 写进代码或提交到 GitHub。

## 2. Prompt 模板

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{question}"),
])
```

`system` 负责约束角色和规则，`human` 负责接收用户输入。

## 3. LCEL 链式组合

```python
from langchain_core.output_parsers import StrOutputParser

chain = prompt | model | StrOutputParser()
answer = chain.invoke({"question": "What is LangChain?"})
```

你可以先把 LCEL 理解成 Unix 管道：前一步输出，传给下一步。

## 4. Runnable 常用方法

```python
chain.invoke(input_data)   # 单次调用
chain.batch(list_inputs)   # 批量调用
chain.stream(input_data)   # 流式返回
```

做题时优先掌握 `invoke()`，等你需要实时显示模型输出时再使用 `stream()`。

## 5. 工具 Tool

```python
from langchain_core.tools import tool

@tool
def get_price(product_id: str) -> str:
    """Look up product price by product id."""
    return "199"
```

类型注解会变成工具参数 schema，docstring 会变成工具说明。Agent 靠这些信息判断要不要调用工具。

## 6. Agent

```python
from langchain.agents import create_agent

agent = create_agent(
    model=model,
    tools=[get_price],
    system_prompt="You are a shopping assistant.",
)

result = agent.invoke({
    "messages": [{"role": "user", "content": "A100 多少钱？"}]
})
```

先把 `create_agent()`、`tools`、`invoke()` 写熟。底层 LangGraph 的 `StateGraph` 可以晚一点学。

## 7. 结构化输出

```python
from typing import Literal
from pydantic import BaseModel, Field

class Ticket(BaseModel):
    category: Literal["billing", "technical", "account", "other"]
    priority: Literal["low", "medium", "high"]
    summary: str = Field(description="One sentence summary")

agent = create_agent(model=model, tools=[], response_format=Ticket)
result = agent.invoke({"messages": [{"role": "user", "content": "I cannot log in."}]})
ticket = result["structured_response"]
```

这个 API 很实用：分类、抽取字段、生成稳定 JSON 都用它。

## 8. 最小 RAG

RAG 的本质是三步：

1. 把外部资料读成 `Document`。
2. 根据用户问题检索相关片段。
3. 把片段放进 `{context}`，再让模型回答。

```python
from langchain_core.documents import Document

docs = [Document(page_content="退款规则：7 天内可退款。", metadata={"source": "policy"})]
```

一开始可以用关键词检索练习流程，等流程熟了再换向量库。

## 9. 短期记忆

Agent 默认只处理你传入的消息。要让它跨多次调用记住同一个会话，需要 `checkpointer` 和稳定的 `thread_id`。

```python
from langgraph.checkpoint.memory import InMemorySaver

agent = create_agent(
    model=model,
    tools=[],
    checkpointer=InMemorySaver(),
)

config = {"configurable": {"thread_id": "user-001"}}
agent.invoke({"messages": [{"role": "user", "content": "我叫小林"}]}, config=config)
agent.invoke({"messages": [{"role": "user", "content": "我叫什么？"}]}, config=config)
```

同一个 `thread_id` 会复用对话状态；不同 `thread_id` 是不同会话。

## 10. 流式观察

`stream_mode` 决定你想看什么：

```python
for chunk in agent.stream(input_data, stream_mode="updates"):
    print(chunk)
```

常用模式：

- `updates`：观察 agent 每一步状态变化，适合调试工具调用。
- `messages`：观察 token/message 流，适合做前端打字机效果。
- `values`：观察完整状态值。

## 11. Human-in-the-loop

危险工具不要直接执行，比如退款、删除、付款、发邮件。用 `HumanInTheLoopMiddleware` 拦截工具调用，让人审批。

```python
from langchain.agents.middleware import HumanInTheLoopMiddleware

middleware = [
    HumanInTheLoopMiddleware(
        interrupt_on={
            "refund_order": {
                "allowed_decisions": ["approve", "reject"],
                "description": "Review refund before execution.",
            }
        }
    )
]
```

这个能力依赖 checkpointer，因为中断后需要恢复同一个运行状态。

## 12. 生产保护

Agent 进生产后最常见的问题不是不会回答，而是工具不稳定、循环调用、成本失控。先学这几个 middleware：

```python
from langchain.agents.middleware import (
    ModelCallLimitMiddleware,
    ToolCallLimitMiddleware,
    ToolRetryMiddleware,
)
```

- `ToolRetryMiddleware`：工具临时失败时自动重试。
- `ToolCallLimitMiddleware`：限制工具调用次数。
- `ModelCallLimitMiddleware`：限制模型调用次数。

## 13. 动态 Prompt

不同用户、不同场景可以使用不同系统提示词。

```python
from langchain.agents.middleware import ModelRequest, dynamic_prompt

@dynamic_prompt
def user_aware_prompt(request: ModelRequest) -> str:
    user_role = request.runtime.context.get("user_role", "standard")
    return f"You are helping a {user_role} user."
```

调用时通过 `context` 传入运行时上下文。
