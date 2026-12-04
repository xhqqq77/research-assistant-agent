from agent.tool_registry import (
    execute_tool,
    register_tool,
    list_tools
)
result = execute_tool(
    "count_words",
    {"text": "Agent Memory is important"}
)

print(result)
#尝试断言测试结果
assert result == 4

# List all tools
tools = list_tools()
print(tools)

#工具不存在、重复注册工具和错误参数测试

#execute_tool("non_existent_tool", {})

#register_tool("count_words", "non_existent_module")

#execute_tool("count_words", {"text": 123})
