
# # agent/tools.py

# # 模拟论文数据库
# PAPERS = [
#     "Memory-R1",
#     "LightMem",
#     "RecMem",
#     "Retrieval-Driven Memory Reconsolidation",
#     "Attention Is All You Need"
# ]


# # 工具1：加法
# def add(a: float, b: float) -> float:
#     """
#     计算两个数字的和
#     """
#     return a + b


# # 工具2：统计单词数量
# def count_words(text: str) -> int:
#     """
#     统计文本中的单词数量
#     """
#     return len(text.split())


# # 工具3：根据关键词搜索论文
# def search_papers(keyword: str) -> list:
#     """
#     根据关键词搜索论文标题
#     不区分大小写，支持部分匹配
#     """
#     results = []

#     for paper in PAPERS:
#         if keyword.lower() in paper.lower():
#             results.append(paper)

#     return results
# # 工具4：减法
# def subtract(a: float, b: float) -> float:
#     """
#     计算两个数字的差
#     """
#     return a - b


# # 工具注册表
# TOOLS = {
#     "add": add,
#     "count_words": count_words,
#     "search_papers": search_papers,
#     "substract": subtract
# }


# # 工具执行器
# def execute_tool(name: str, arguments: dict):
#     """
#     根据工具名称找到对应函数，
#     并传入参数执行
#     """

#     # 检查工具是否存在
#     if name not in TOOLS:
#         raise ValueError(f"Unknown tool: {name}")

#     # 获取对应的函数
#     func = TOOLS[name]

#     # 执行函数并返回结果
#     return func(**arguments)


#  2026.12.4 agent/tools.py

def count_words(text: str) -> int:
    # 1：检查输入是否为字符串
    if not isinstance(text, str):
        raise ValueError("Input must be a string")
    # 2：使用 split() 分割文本
    words = text.split()
    # 3：返回单词数量
    return len(words)

from collections import Counter
def extract_keywords(text: str) -> list[str]:
    # 1：检查输入类型
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    # 2：统一为小写并分割单词
    words = text.lower().split()
    # 3：统计每个单词出现的次数
    word_counts = Counter(words)    
    # 4：返回出现频率最高的三个不同单词
    return [word for word, count in word_counts.most_common(3)]

