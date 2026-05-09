# 00 API 快问快答参考答案

1. `init_chat_model()` 用统一格式初始化不同模型提供商的聊天模型。
2. `ChatPromptTemplate.from_messages()` 可以明确区分 system、human、assistant 等角色，并且支持变量注入，比手动拼字符串更稳定。
3. `prompt` 负责构造消息，`model` 负责调用大模型，`StrOutputParser()` 负责把模型消息转成字符串。
4. `invoke()` 是单次调用，`batch()` 是批量调用，`stream()` 是流式返回。
5. 类型注解会生成工具参数 schema，docstring 会生成工具描述，帮助模型判断何时调用工具。
6. 最少需要模型和工具列表。没有工具也可以传空列表。
7. `messages` 是对话历史，列表可以保留多轮上下文。
8. 当你需要稳定字段、分类结果、JSON 结构或后续程序继续处理结果时，应该用 `response_format`。
9. RAG 三步：加载外部资料、检索相关片段、把片段作为上下文交给模型回答。
10. `StateGraph` 更适合复杂、可恢复、有状态、多节点工作流。新手先学 `create_agent()` 更快做出完整项目。
