# LangChain Learn

这个目录是一套 LangChain Agent API 自测练习包。目标不是把 LangChain 全部 API 都学完，而是先掌握最常用、最容易做出真实项目的那一小组。

## 建议先学的 API

1. `init_chat_model()`：初始化模型。
2. `ChatPromptTemplate.from_messages()`：组织 system / human 消息。
3. `prompt | model | parser`：LCEL 链式组合。
4. `StrOutputParser()`：把模型消息转成字符串。
5. `@tool`：把 Python 函数暴露给 Agent。
6. `create_agent()`：创建 Agent。
7. `agent.invoke()`：执行一次 Agent 任务。
8. `agent.stream()`：需要观察过程或流式输出时使用。
9. `response_format=YourSchema`：让 Agent 输出结构化结果。
10. `Document` + retriever：做最小 RAG。

## 目录结构

- `problems/`：做题区，只保留 TODO 和提示。
- `answers/`：答案区，包含参考实现。
- `data/`：练习用的小型本地数据。
- `tests/`：本项目结构检查脚本。
- `API_GUIDE.md`：常用 API 速查。

## 安装

建议在本目录下创建虚拟环境，避免污染系统环境。

```powershell
cd E:\agent\open-source\langchain_learn
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

如果你使用 AIHubMix 这类 OpenAI 兼容模型：

```powershell
$env:OPENAI_API_KEY="你的 AIHubMix key"
$env:OPENAI_BASE_URL="https://aihubmix.com/v1"
$env:LANGCHAIN_MODEL="openai:gpt-4.1-mini-free"
```

免费模型通常以 `-free` 结尾。不要把真实 API key 写进代码或提交到 GitHub；本仓库只提交 `.env.example` 里的占位值。

如果你使用别的模型提供商，把 `OPENAI_BASE_URL` 和 `LANGCHAIN_MODEL` 换成对应服务的配置。

## 学习顺序

1. 先读 `API_GUIDE.md`。
2. 先做 `problems/00_api_quiz.md`。
3. 按顺序完成 `problems/01` 到 `problems/06`。
4. 做完再对照 `answers/`。
5. 基础题完成后，继续做 `problems/07` 到 `problems/12`。

运行参考答案示例：

```powershell
python .\answers\01_lcel_translate.py
python .\answers\04_mini_rag.py
python .\answers\05_agent_tools.py
python .\answers\07_short_term_memory.py
python .\answers\08_streaming_observability.py
```

运行结构检查：

```powershell
python .\tests\check_layout.py
```

## 官方参考

- LangChain overview: https://docs.langchain.com/oss/python/langchain/overview
- Agents: https://docs.langchain.com/oss/python/langchain/agents
- Retrieval: https://docs.langchain.com/oss/python/langchain/retrieval
- Structured output: https://docs.langchain.com/oss/python/langchain/structured-output
- Streaming: https://docs.langchain.com/oss/python/langchain/streaming
- Short-term memory: https://docs.langchain.com/oss/python/langchain/short-term-memory
- Human-in-the-loop: https://docs.langchain.com/oss/python/langchain/human-in-the-loop
- LangGraph overview: https://docs.langchain.com/oss/python/langgraph/overview
