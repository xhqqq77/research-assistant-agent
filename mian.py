
from agent.tools import execute_tool


if __name__ == "__main__":

    # 测试加法
    result1 = execute_tool(
        "add",
        {"a": 3, "b": 5}
    )
    print("加法结果：", result1)


    # 测试单词统计
    result2 = execute_tool(
        "count_words",
        {"text": "Agent memory research"}
    )
    print("单词数量：", result2)


    # 测试论文搜索
    result3 = execute_tool(
        "search_papers",
        {"keyword": "memory"}
    )
    print("搜索结果：", result3)
