from agent.llm_client import call_llm


messages = [
    {
        "role": "system",
        "content": "你是一名科研助手，请简洁回答。"
    },
    {
        "role": "user",
        "content": "请用三句话介绍什么是 Agent Memory。"
    }
]

answer = call_llm(messages)

print("DeepSeek 回答：")
print(answer)