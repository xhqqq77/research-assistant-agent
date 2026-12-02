#接收用户问题，构造消息格式，保存message，调用模型，保存assistant回复，返回回复

from agent.llm_client import mock_llm, call_llm

# 第一步：初始化 messages
messages = [
    {
        "role": "system",
        "content": "你是一名科研助手，请准确、简洁地回答问题。"
    }
]
# 第二步：定义 chat 函数
def chat(user_input: str, llm_func) -> str:

    # 1：构造 user_message 字典
    user_message = {
        "role": "user",
        "content": user_input
    }
    # 2：将 user_message 添加到 messages
    messages.append(user_message)
    try:
        # 3：调用 llm_func(messages)，获得 answer
        answer = llm_func(messages)
        # 4：构造 assistant_message 字典
        assistant_message = {
            "role": "assistant",
            "content": answer
        }
        # 5：将 assistant_message 添加到 messages
        messages.append(assistant_message)
        # 6：返回 answer
        return answer

    except Exception:
        # 7：处理异常，模型调用失败时撤销用户消息
        messages.pop()
        raise
        
