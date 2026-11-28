
# from agent.tools import execute_tool


# if __name__ == "__main__":

#     # 测试加法
#     result1 = execute_tool(
#         "add",
#         {"a": 3, "b": 5}
#     )
#     print("加法结果：", result1)


#     # 测试单词统计
#     result2 = execute_tool(
#         "count_words",
#         {"text": "Agent memory research"}
#     )
#     print("单词数量：", result2)


#     # 测试论文搜索
#     result3 = execute_tool(
#         "search_papers",
#         {"keyword": "memory"}
#     )
#     print("搜索结果：", result3)

#     #测试函数参数个数
#     result4 = execute_tool(
#         "add",
#         {"a": 3}
#     )
#     print("加法结果：", result4) 


#HTTP get post
from agent.api_client import get_data, post_data, extract_title

# GET
result = get_data(
    "https://jsonplaceholder.typicode.com/posts/1"
)
print("GET 结果：", result)

# POST
data = {
    "title": "Research Assistant",
    "body": "My first API client",
    "userId": 1
}

# result = post_data(
#     "https://jsonplaceholder.typicode.com/posts",
#     data
# )
# print("POST 结果：", result)

data1 = {
    "title": "",
    "year": 2025,
    "authors": ["Alice", "Bob"]
}
print(extract_title(data1))