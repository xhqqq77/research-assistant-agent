import json
from agent.prompts import build_paper_prompt

def parse_paper_response(response: str) -> dict:
    # 1：将 JSON 字符串转换为 Python 对象
    try:
        data = json.loads(response)
    # 2：处理 JSONDecodeError
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON response")
    # 3：检查解析结果是否为字典
    if not isinstance(data, dict):
        raise ValueError("解析结果不是字典")
    # 4：检查六个必要字段是否存在
    #title，research_problem,method,benchmark,conclusion,keywords
    required_fields = ["title", "research_problem","method", "benchmark", "conclusion", "keywords"]
    for field in required_fields:
        if field not in data:
            raise ValueError(f"缺少字段：{field}")

        if field == "keywords":
            if not isinstance(data[field], list):
                raise ValueError("keywords 必须是列表")

            for keyword in data[field]:
                if not isinstance(keyword, str):
                    raise ValueError(
                        f"关键词 {keyword} 不是字符串"
                    )

        else:
            if not isinstance(data[field], str) and data[field] is not None:
                raise ValueError(f"字段 {field} 不是字符串")


        
    # 5：返回字典
    return data
    


def extract_paper(abstract: str, llm_func) -> dict:
    # 1：检查 abstract 是否为空
    if not abstract:
        raise ValueError("abstract 不能为空")

    # 2：调用 build_paper_prompt()
    prompt = build_paper_prompt(abstract)

    # 3：构造 system 和 user messages
    messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": f"请提取以下论文摘要的信息：\n {abstract}"}
    ]
    # 4：调用 llm_func(messages)
    response = llm_func(messages)
    # 5：调用 parse_paper_response()
    data = parse_paper_response(response)
    # 6：返回解析后的字典
    return data

'''
# 测试非法 JSON
parse_paper_response("hello")

# 测试字段类型错误
parse_paper_response('''
{
    "title": 123,
    "research_problem": null,
    "method": null,
    "benchmark": null,
    "conclusion": null,
    "keywords": []
}
''')'''