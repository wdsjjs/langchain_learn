# 00 API 快问快答

先不写代码，检查你是否理解最常用 API。

## 题目

1. `init_chat_model()` 解决什么问题？
2. `ChatPromptTemplate.from_messages()` 为什么比直接拼字符串更适合做项目？
3. `prompt | model | StrOutputParser()` 这三个部分分别负责什么？
4. `invoke()`、`batch()`、`stream()` 的区别是什么？
5. `@tool` 里的函数类型注解和 docstring 分别有什么用？
6. `create_agent()` 最少需要哪两个核心信息？
7. Agent 输入里的 `messages` 为什么要用列表？
8. 什么情况下应该用 `response_format`？
9. RAG 的核心三步是什么？
10. 为什么新手不建议一开始就学 `StateGraph`？

## 自测标准

- 能用自己的话回答 8 题以上：可以开始做代码题。
- 只能回答 5 题左右：先读根目录的 `API_GUIDE.md`。
- 低于 5 题：先把 `01_lcel_translate.py` 手敲两遍。
