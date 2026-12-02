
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


# #HTTP get post
# from agent.api_client import get_data, post_data, extract_title

# # GET
# result = get_data(
#     "https://jsonplaceholder.typicode.com/posts/1"
# )
# print("GET 结果：", result)

# # POST
# data = {
#     "title": "Research Assistant",
#     "body": "My first API client",
#     "userId": 1
# }

# result = post_data(
#     "https://jsonplaceholder.typicode.com/posts",
#     data
# )
# print("POST 结果：", result)

# data1 = {
#     "title": "",
#     "year": 2025,
#     "authors": ["Alice", "Bob"]
# }
# print(extract_title(data1))

#
from agent.chatbot import chat
from agent.llm_client import call_llm
from agent.chatbot import messages


def main():
    # 1. 打印欢迎信息
    print("欢迎使用科研助手！")
    # 2. 创建 while 循环
    while True:
        # 3. 获取用户输入
        user_input = input("请输入命令：").strip()
        # 4. 判断退出命令
        if user_input == "exit":
            print("感谢使用科研助手，再见！")
            break
        # 5. 判断是否为空输入
        if user_input.strip() == "":
            print("请输入有效的命令！")
            continue
        # 6. 调用 chat()
        try:
            result = chat(user_input,call_llm)
            # 7. 打印回答
            print("回答：", result)
        except Exception as e:
            print("模型调用失败：", e)
    print("\n========== 对话历史 ==========")
    print("当前历史消息数量：", len(messages))
    print(messages)
if __name__ == "__main__":
    main()