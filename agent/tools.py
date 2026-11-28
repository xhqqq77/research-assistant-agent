
# agent/tools.py

# 模拟论文数据库
PAPERS = [
    "Memory-R1",
    "LightMem",
    "RecMem",
    "Retrieval-Driven Memory Reconsolidation",
    "Attention Is All You Need"
]


# 工具1：加法
def add(a: float, b: float) -> float:
    """
    计算两个数字的和
    """
    return a + b


# 工具2：统计单词数量
def count_words(text: str) -> int:
    """
    统计文本中的单词数量
    """
    return len(text.split())


# 工具3：根据关键词搜索论文
def search_papers(keyword: str) -> list:
    """
    根据关键词搜索论文标题
    不区分大小写，支持部分匹配
    """
    results = []

    for paper in PAPERS:
        if keyword.lower() in paper.lower():
            results.append(paper)

    return results
# 工具4：减法
def subtract(a: float, b: float) -> float:
    """
    计算两个数字的差
    """
    return a - b


# 工具注册表
TOOLS = {
    "add": add,
    "count_words": count_words,
    "search_papers": search_papers,
    "substract": subtract
}


# 工具执行器
def execute_tool(name: str, arguments: dict):
    """
    根据工具名称找到对应函数，
    并传入参数执行
    """

    # 检查工具是否存在
    if name not in TOOLS:
        raise ValueError(f"Unknown tool: {name}")

    # 获取对应的函数
    func = TOOLS[name]

    # 执行函数并返回结果
    return func(**arguments)
