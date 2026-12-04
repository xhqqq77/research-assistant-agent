
# agent/tool_registry.py

from agent.tools import count_words, extract_keywords
TOOL_REGISTRY = {}
#初始化一个空字典，用于保存工具名称与函数之间的映射，然后实现注册、查询和执行功能

def register_tool(name: str, func) -> None:
    # 1：检查工具名称是否为空
    if not name.strip():
        raise ValueError("工具名称不能为空")
    # 2：检查 func 是否可以调用
    if not callable(func):
        raise TypeError("func 必须是一个可调用的函数")

    # 3：检查工具名称是否已经存在
    if name in TOOL_REGISTRY:
        raise ValueError(f"工具名称 {name} 已经存在")
    # 4：将函数保存到 TOOL_REGISTRY
    TOOL_REGISTRY[name] = func


def execute_tool(name: str, arguments: dict):
    # 1：检查工具是否存在
    if name not in TOOL_REGISTRY:
        raise ValueError(f"工具名称 {name} 不存在")
    # 2：检查 arguments 是否为字典
    if not isinstance(arguments, dict):
        raise TypeError("arguments 必须是一个字典")
    # 3：根据 name 获取函数对象
    func = TOOL_REGISTRY[name]
    # 4：通过 **arguments 调用函数
    result = func(**arguments)
    # 5：返回执行结果
    return result


def list_tools() -> list[str]:
    # 返回所有已经注册的工具名称
    return list(TOOL_REGISTRY.keys())


# 注册 count_words 和 extract_keywords
register_tool("count_words", count_words)
register_tool("extract_keywords", extract_keywords)
